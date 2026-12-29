"""Portable deterministic CLI for the Morpho plugin runtime."""

from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path
from typing import Any, Callable, Sequence

from .adoption import ADOPTION_BASELINE_REL_PATH, record_adoption
from .audit import audit_design_system
from .contracts import (
    VALID_ENVIRONMENTS,
    CheckRecord,
    Finding,
    OperationResult,
    is_safe_relative_path,
    project_path,
    validate_record,
)
from .prototype import create_or_update_component, write_prototype
from .registry import REGISTRY_REL_PATH, load_registry, sha256_file
from .render import OWNED_SECTIONS_MARKERS, OWNED_TOKENS_MARKERS
from .system import (
    DESIGN_HTML_REL_PATH,
    DESIGN_MD_REL_PATH,
    TOKENS_REL_PATH,
    create_design_system,
    update_design_system,
)
from .tokens import validate_tokens
from .transaction import extract_owned_region

SubcommandRegistrar = Callable[[argparse._SubParsersAction], None]

_MANDATORY_LAYERS: tuple[str, ...] = (
    "identity-and-philosophy",
    "color-palette",
    "typography",
    "spacing-layout-zindex",
    "shape-radius-stroke",
    "opacity-and-interaction-state",
    "sizing",
)


def _make_cli_error(
    rule_id: str,
    location: str,
    expected: str,
    observed: str,
    remedy: str,
    unresolved_key: str,
) -> OperationResult:
    finding: Finding = {
        "id": "CLI-001",
        "ruleId": rule_id,
        "authority": "plugin-policy",
        "artifact": None,
        "layer": None,
        "severity": "high",
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Invoke CLI with input at {location}"],
        "verification": "failed",
        "classification": "defect",
        "evidence": [
            {
                "path": "<cli-input>",
                "location": location,
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }
    check: CheckRecord = {
        "ruleId": rule_id,
        "method": "static",
        "status": "failed",
        "evidence": [{"path": "<cli-input>", "location": location, "detail": observed}],
    }
    return {
        "status": "blocked",
        "changedPaths": [],
        "findings": [finding],
        "checks": [check],
        "affectedConsumers": [],
        "unresolved": [unresolved_key],
    }


def _resolve_input_path(raw_path: str, workdir: Path) -> Path:
    candidate = Path(raw_path)
    if candidate.is_absolute() or candidate.exists():
        return candidate
    in_workdir = workdir / candidate
    if in_workdir.exists():
        return in_workdir
    return candidate


def _load_json_dict(raw_path: str, workdir: Path, flag: str) -> tuple[dict[str, Any] | None, OperationResult | None]:
    resolved = _resolve_input_path(raw_path, workdir)
    if not resolved.is_file():
        return None, _make_cli_error(
            "D32",
            flag,
            "existing readable JSON file",
            f"file not found: {raw_path}",
            f"Pass an existing JSON file path to {flag}.",
            f"missing-input-file:{flag}",
        )
    try:
        parsed = json.loads(resolved.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError, OSError) as exc:
        return None, _make_cli_error(
            "D32",
            flag,
            "valid UTF-8 JSON object",
            f"unreadable or invalid JSON ({raw_path}): {exc}",
            f"Fix JSON syntax in {raw_path}.",
            f"invalid-json:{flag}",
        )
    if not isinstance(parsed, dict):
        return None, _make_cli_error(
            "D32",
            flag,
            "JSON object root",
            f"got {type(parsed).__name__} in {raw_path}",
            f"Wrap the payload in a JSON object in {raw_path}.",
            f"invalid-json-root:{flag}",
        )
    return parsed, None


def _load_text_file(raw_path: str, workdir: Path, flag: str) -> tuple[str | None, OperationResult | None]:
    resolved = _resolve_input_path(raw_path, workdir)
    if not resolved.is_file():
        return None, _make_cli_error(
            "D32",
            flag,
            "existing readable UTF-8 file",
            f"file not found: {raw_path}",
            f"Pass an existing file path to {flag}.",
            f"missing-input-file:{flag}",
        )
    try:
        return resolved.read_text(encoding="utf-8"), None
    except (UnicodeDecodeError, OSError) as exc:
        return None, _make_cli_error(
            "D32",
            flag,
            "valid UTF-8 text file",
            f"cannot read {raw_path}: {exc}",
            f"Ensure {raw_path} is valid UTF-8.",
            f"unreadable-file:{flag}",
        )


def _parse_layers_arg(raw_layers: list[str] | None) -> list[str] | None:
    if raw_layers is None:
        return None
    parsed: list[str] = []
    for entry in raw_layers:
        for part in entry.split(","):
            cleaned = part.strip()
            if cleaned:
                parsed.append(cleaned)
    return parsed


def _val_finding(
    idx: int,
    *,
    rule_id: str,
    authority: str = "plugin-policy",
    severity: str = "high",
    artifact: str | None = None,
    layer: str | None = None,
    location: str = "$",
    expected: str,
    observed: str,
    remedy: str,
) -> Finding:
    ev_path = artifact if (artifact and is_safe_relative_path(artifact)) else "<workspace>"
    return {
        "id": f"VAL-{idx:03d}",
        "ruleId": rule_id,
        "authority": authority,
        "artifact": artifact,
        "layer": layer,
        "severity": severity,  # type: ignore[typeddict-item]
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Run morpho validate on {ev_path} at {location}"],
        "verification": "failed",
        "classification": "defect",
        "evidence": [
            {
                "path": ev_path,
                "location": location,
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }


def _val_check(rule_id: str, status: str, path: str, detail: str) -> CheckRecord:
    ev_path = path if (path.startswith("<") or is_safe_relative_path(path)) else "<workspace>"
    return {
        "ruleId": rule_id,
        "method": "static",
        "status": status,  # type: ignore[typeddict-item]
        "evidence": [{"path": ev_path, "location": "$", "detail": detail}],
    }


def validate_workspace(workdir: Path, scope: str = "all") -> OperationResult:
    """Validate design system and/or prototype workspace integrity strictly read-only."""
    workdir = Path(workdir)
    if scope not in ("system", "prototype", "all"):
        return _make_cli_error(
            "D32",
            "--scope",
            "one of ('system', 'prototype', 'all')",
            repr(scope),
            "Pass --scope system, prototype, or all.",
            "invalid-scope",
        )

    findings: list[Finding] = []
    checks: list[CheckRecord] = []

    try:
        registry = load_registry(workdir)
    except (FileNotFoundError, ValueError) as exc:
        findings.append(
            _val_finding(
                len(findings) + 1,
                rule_id="D24",
                artifact=REGISTRY_REL_PATH,
                expected="existing valid docs/morpho/registry.json",
                observed=str(exc),
                remedy="Create or adopt a design system before running validation.",
            )
        )
        checks.append(_val_check("D24", "failed", REGISTRY_REL_PATH, str(exc)))
        return {
            "status": "reported",
            "changedPaths": [],
            "findings": findings,
            "checks": checks,
            "affectedConsumers": [],
            "unresolved": [],
        }

    checks.append(_val_check("D24", "passed", REGISTRY_REL_PATH, "Registry schema and path containment verified."))
    sys_state = registry.get("systemState")
    sys_rev = registry.get("systemRevision")
    reg_layers = registry.get("layers", {})
    artifacts = registry.get("artifacts", {})
    consumers = registry.get("consumers", {})

    checked_paths: set[str] = set()
    for art_id, rec in artifacts.items():
        kind = rec.get("kind")
        if scope == "prototype" and kind != "prototype":
            continue
        if scope == "system" and kind == "prototype":
            continue
        rel_path = rec["path"]
        checked_paths.add(rel_path)
        resolved = project_path(workdir, rel_path)
        if not resolved.is_file():
            findings.append(
                _val_finding(
                    len(findings) + 1,
                    rule_id="D24",
                    artifact=rel_path,
                    location=f"artifacts['{art_id}']",
                    expected=f"existing file at {rel_path}",
                    observed="file missing on disk",
                    remedy=f"Regenerate or restore {rel_path}.",
                )
            )
            continue
        actual_sha = sha256_file(resolved)
        if actual_sha != rec["sha256"]:
            findings.append(
                _val_finding(
                    len(findings) + 1,
                    rule_id="D24",
                    artifact=rel_path,
                    location=f"artifacts['{art_id}'].sha256",
                    expected=f"sha256 {rec['sha256']}",
                    observed=f"sha256 {actual_sha}",
                    remedy=f"Re-synchronize {rel_path} and registry.json.",
                )
            )
        if rec.get("verification") == "stale":
            findings.append(
                _val_finding(
                    len(findings) + 1,
                    rule_id="D29",
                    artifact=rel_path,
                    location=f"artifacts['{art_id}'].verification",
                    expected="verification != 'stale'",
                    observed="verification == 'stale'",
                    remedy=f"Update or re-verify stale artifact '{art_id}'.",
                )
            )

    if scope in ("system", "all"):
        for cons_id, rec in consumers.items():
            if rec.get("verification") == "stale":
                findings.append(
                    _val_finding(
                        len(findings) + 1,
                        rule_id="D29",
                        artifact=rec["path"],
                        location=f"consumers['{cons_id}'].verification",
                        expected="verification != 'stale'",
                        observed="verification == 'stale'",
                        remedy=f"Re-verify stale consumer '{cons_id}'.",
                    )
                )

        if sys_state == "adopted":
            baseline_path = project_path(workdir, ADOPTION_BASELINE_REL_PATH)
            if not baseline_path.is_file():
                findings.append(
                    _val_finding(
                        len(findings) + 1,
                        rule_id="D24",
                        artifact=ADOPTION_BASELINE_REL_PATH,
                        expected="existing adoption-baseline.md for adopted workspace",
                        observed="adoption-baseline.md not found",
                        remedy="Run 'adopt' to record the adoption baseline.",
                    )
                )
                checks.append(
                    _val_check("D13", "failed", ADOPTION_BASELINE_REL_PATH, "Missing adoption-baseline.md.")
                )
            else:
                checks.append(
                    _val_check(
                        "D13",
                        "passed",
                        ADOPTION_BASELINE_REL_PATH,
                        f"Adopted workspace baseline verified (systemState='adopted', systemRevision={sys_rev}).",
                    )
                )
            tokens_path = project_path(workdir, TOKENS_REL_PATH)
            if tokens_path.is_file():
                _validate_tokens_file(tokens_path, findings, checks)
        else:
            tokens_path = project_path(workdir, TOKENS_REL_PATH)
            if not tokens_path.is_file():
                findings.append(
                    _val_finding(
                        len(findings) + 1,
                        rule_id="D24",
                        artifact=TOKENS_REL_PATH,
                        expected="existing design-tokens.json",
                        observed="design-tokens.json not found",
                        remedy="Run 'create' to generate design-tokens.json.",
                    )
                )
                checks.append(_val_check("D06", "failed", TOKENS_REL_PATH, "Missing design-tokens.json."))
            else:
                _validate_tokens_file(tokens_path, findings, checks)

            md_path = project_path(workdir, DESIGN_MD_REL_PATH)
            if not md_path.is_file():
                findings.append(
                    _val_finding(
                        len(findings) + 1,
                        rule_id="D24",
                        artifact=DESIGN_MD_REL_PATH,
                        expected="existing DESIGN.md",
                        observed="DESIGN.md not found",
                        remedy="Regenerate DESIGN.md.",
                    )
                )

            html_path = project_path(workdir, DESIGN_HTML_REL_PATH)
            if not html_path.is_file():
                findings.append(
                    _val_finding(
                        len(findings) + 1,
                        rule_id="D24",
                        artifact=DESIGN_HTML_REL_PATH,
                        expected="existing DESIGN.html",
                        observed="DESIGN.html not found",
                        remedy="Regenerate DESIGN.html.",
                    )
                )
            else:
                _validate_owned_html_markers(html_path, DESIGN_HTML_REL_PATH, "D29", findings)

            if sys_state == "complete":
                non_current = [
                    slug
                    for slug in _MANDATORY_LAYERS
                    if not isinstance(reg_layers.get(slug), dict)
                    or reg_layers[slug].get("status") != "current"
                ]
                if non_current:
                    findings.append(
                        _val_finding(
                            len(findings) + 1,
                            rule_id="D13",
                            artifact=REGISTRY_REL_PATH,
                            location="$.layers",
                            expected="all 7 mandatory layers current when systemState == 'complete'",
                            observed=f"non-current mandatory layers: {non_current}",
                            remedy="Complete missing mandatory layers or update systemState.",
                        )
                    )
                    checks.append(_val_check("D13", "failed", REGISTRY_REL_PATH, f"Non-current layers: {non_current}."))
                else:
                    checks.append(_val_check("D13", "passed", REGISTRY_REL_PATH, "All 7 mandatory layers current."))
            else:
                checks.append(_val_check("D13", "passed", REGISTRY_REL_PATH, f"Partial systemState={sys_state!r} recorded."))

            for art_id, rec in artifacts.items():
                if rec.get("kind") != "component":
                    continue
                comp_html = project_path(workdir, rec["path"])
                if comp_html.is_file():
                    _validate_owned_html_markers(comp_html, rec["path"], "P05", findings)
                slug = art_id.split(":", 1)[1] if ":" in art_id else art_id
                comp_md_rel = f"docs/morpho/components/{slug}.md"
                if not project_path(workdir, comp_md_rel).is_file():
                    findings.append(
                        _val_finding(
                            len(findings) + 1,
                            rule_id="D28",
                            artifact=comp_md_rel,
                            expected=f"companion markdown doc at {comp_md_rel}",
                            observed="component markdown doc missing",
                            remedy=f"Re-run 'component' for '{slug}' to regenerate {comp_md_rel}.",
                        )
                    )

    if scope in ("prototype", "all"):
        proto_records = [
            (art_id, rec) for art_id, rec in artifacts.items() if rec.get("kind") == "prototype"
        ]
        registered_proto_paths = {rec["path"].replace("\\", "/") for _, rec in proto_records}
        proto_dir = project_path(workdir, "docs/morpho/prototypes")
        disk_proto_htmls: list[str] = []
        if proto_dir.is_dir():
            for item in sorted(proto_dir.glob("*.html")):
                rel = item.relative_to(workdir.resolve()).as_posix()
                disk_proto_htmls.append(rel)
                if rel not in registered_proto_paths:
                    findings.append(
                        _val_finding(
                            len(findings) + 1,
                            rule_id="P03",
                            artifact=rel,
                            expected="prototype HTML registered in registry.json",
                            observed=f"unregistered prototype HTML {rel}",
                            remedy="Register prototypes through 'morpho prototype'.",
                        )
                    )

        if not proto_records and not disk_proto_htmls:
            checks.append(_val_check("P02", "not-applicable", REGISTRY_REL_PATH, "No prototypes present in workspace."))
        else:
            if sys_state != "complete":
                findings.append(
                    _val_finding(
                        len(findings) + 1,
                        rule_id="P02",
                        artifact=REGISTRY_REL_PATH,
                        location="$.systemState",
                        expected="systemState == 'complete' for prototype artifacts",
                        observed=f"systemState={sys_state!r}",
                        remedy="Complete the design system before authoring prototypes.",
                    )
                )
                checks.append(_val_check("P02", "failed", REGISTRY_REL_PATH, f"Prototypes present under systemState={sys_state!r}."))
            else:
                checks.append(_val_check("P02", "passed", REGISTRY_REL_PATH, "Design system complete for prototypes."))

            for art_id, rec in proto_records:
                rel_html = rec["path"]
                if rec.get("systemRevision") != sys_rev:
                    findings.append(
                        _val_finding(
                            len(findings) + 1,
                            rule_id="P04",
                            artifact=rel_html,
                            location=f"artifacts['{art_id}'].systemRevision",
                            expected=f"systemRevision == {sys_rev}",
                            observed=f"systemRevision == {rec.get('systemRevision')!r}",
                            remedy=f"Re-generate prototype '{art_id}' against systemRevision={sys_rev}.",
                        )
                    )
                if rec.get("environment") not in VALID_ENVIRONMENTS:
                    findings.append(
                        _val_finding(
                            len(findings) + 1,
                            rule_id="P01",
                            artifact=rel_html,
                            location=f"artifacts['{art_id}'].environment",
                            expected=f"one of {sorted(VALID_ENVIRONMENTS)}",
                            observed=repr(rec.get("environment")),
                            remedy="Specify an explicit valid target environment.",
                        )
                    )
                proto_html = project_path(workdir, rel_html)
                if proto_html.is_file():
                    _validate_owned_html_markers(proto_html, rel_html, "P05", findings)
                slug = art_id.split(":", 1)[1] if ":" in art_id else art_id
                proto_md_rel = f"docs/morpho/prototypes/{slug}.md"
                if not project_path(workdir, proto_md_rel).is_file():
                    findings.append(
                        _val_finding(
                            len(findings) + 1,
                            rule_id="P04",
                            artifact=proto_md_rel,
                            expected=f"companion prototype contract at {proto_md_rel}",
                            observed="prototype markdown doc missing",
                            remedy=f"Re-run 'prototype' to regenerate {proto_md_rel}.",
                        )
                    )

    return {
        "status": "reported",
        "changedPaths": [],
        "findings": findings,
        "checks": checks,
        "affectedConsumers": [],
        "unresolved": [],
    }


def _validate_tokens_file(
    tokens_path: Path,
    findings: list[Finding],
    checks: list[CheckRecord],
) -> None:
    try:
        tokens = json.loads(tokens_path.read_text(encoding="utf-8"))
        if not isinstance(tokens, dict):
            raise ValueError(f"Expected JSON object root, got {type(tokens).__name__}")
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        findings.append(
            _val_finding(
                len(findings) + 1,
                rule_id="D06",
                authority="DTCG",
                artifact=TOKENS_REL_PATH,
                expected="valid JSON object in design-tokens.json",
                observed=str(exc),
                remedy="Repair design-tokens.json syntax.",
            )
        )
        checks.append(_val_check("D06", "failed", TOKENS_REL_PATH, str(exc)))
        return

    tok_findings = validate_tokens(tokens)
    for tf in tok_findings:
        findings.append(
            {
                **tf,
                "id": f"VAL-{len(findings) + 1:03d}",
                "artifact": TOKENS_REL_PATH,
                "evidence": [
                    {
                        "path": TOKENS_REL_PATH,
                        "location": ev["location"],
                        "detail": ev["detail"],
                    }
                    for ev in tf["evidence"]
                ],
            }
        )
    has_defects = any(f.get("classification") == "defect" for f in tok_findings)
    checks.append(
        _val_check(
            "D06",
            "failed" if has_defects else "passed",
            TOKENS_REL_PATH,
            "Token validation completed." if not has_defects else "Token validation reported defects.",
        )
    )


def _validate_owned_html_markers(
    html_path: Path,
    rel_path: str,
    rule_id: str,
    findings: list[Finding],
) -> None:
    try:
        text = html_path.read_text(encoding="utf-8")
        extract_owned_region(text, OWNED_TOKENS_MARKERS)
        extract_owned_region(text, OWNED_SECTIONS_MARKERS)
    except (UnicodeDecodeError, ValueError) as exc:
        findings.append(
            _val_finding(
                len(findings) + 1,
                rule_id=rule_id,
                artifact=rel_path,
                expected="valid unique morpho:owned:tokens and morpho:owned:sections markers",
                observed=str(exc),
                remedy=f"Restore exact owned-region markers in {rel_path}.",
            )
        )


def _handle_create(args: argparse.Namespace) -> OperationResult:
    workdir = Path(args.workdir)
    config, err = _load_json_dict(args.config, workdir, "--config")
    if err is not None:
        return err
    layers = _parse_layers_arg(args.layers)
    return create_design_system(workdir, config, layers=layers)


def _handle_update(args: argparse.Namespace) -> OperationResult:
    workdir = Path(args.workdir)
    changes, err = _load_json_dict(args.changes, workdir, "--changes")
    if err is not None:
        return err
    layers = _parse_layers_arg(args.layers)
    return update_design_system(workdir, changes, layers=layers)


def _handle_audit(args: argparse.Namespace) -> OperationResult:
    workdir = Path(args.workdir)
    layers = _parse_layers_arg(args.layers)
    eff_date = args.date or datetime.date.today().isoformat()
    return audit_design_system(
        workdir,
        mode=args.mode,
        layers=layers,
        fmt=args.format,
        date_str=eff_date,
    )


def _handle_component(args: argparse.Namespace) -> OperationResult:
    workdir = Path(args.workdir)
    spec, err = _load_json_dict(args.spec, workdir, "--spec")
    if err is not None:
        return err
    content, err_txt = _load_text_file(args.content, workdir, "--content")
    if err_txt is not None:
        return err_txt
    matrix_edit = None
    if args.matrix_edit:
        matrix_edit, matrix_err = _load_json_dict(args.matrix_edit, workdir, "--matrix-edit")
        if matrix_err is not None:
            return matrix_err
    return create_or_update_component(workdir, args.name, spec, content or "", matrix_edit=matrix_edit)


def _handle_prototype(args: argparse.Namespace) -> OperationResult:
    workdir = Path(args.workdir)
    req, err = _load_json_dict(args.request, workdir, "--request")
    if err is not None:
        return err
    content, err_txt = _load_text_file(args.content, workdir, "--content")
    if err_txt is not None:
        return err_txt
    return write_prototype(workdir, req, content or "")


def _handle_adopt(args: argparse.Namespace) -> OperationResult:
    workdir = Path(args.workdir)
    observations, err = _load_json_dict(args.observations, workdir, "--observations")
    if err is not None:
        return err
    return record_adoption(workdir, observations)


def _handle_validate(args: argparse.Namespace) -> OperationResult:
    return validate_workspace(Path(args.workdir), scope=args.scope)


def _register_create(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("create", help="Create a new W3C DTCG 2025.10 design system.")
    p.add_argument("--workdir", required=True, help="Target project workspace root.")
    p.add_argument("--config", required=True, help="Path to system config JSON.")
    p.add_argument(
        "--layers",
        action="append",
        default=None,
        help="Optional layer slugs/categories (comma-separated or repeated).",
    )
    p.set_defaults(handler=_handle_create)


def _register_update(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("update", help="Update an existing design system surgically or globally.")
    p.add_argument("--workdir", required=True, help="Target project workspace root.")
    p.add_argument("--changes", required=True, help="Path to changes JSON.")
    p.add_argument(
        "--layers",
        action="append",
        default=None,
        help="Optional scoped layer slugs/categories (comma-separated or repeated).",
    )
    p.set_defaults(handler=_handle_update)


def _register_audit(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("audit", help="Run a read-only design system or accessibility audit.")
    p.add_argument("--workdir", required=True, help="Target project workspace root.")
    p.add_argument("--mode", choices=("full", "accessibility"), default="full", help="Audit mode.")
    p.add_argument(
        "--layers",
        action="append",
        default=None,
        help="Optional scoped layer slugs/categories (comma-separated or repeated).",
    )
    p.add_argument("--format", choices=("md", "html", "both"), default="md", help="Report format.")
    p.add_argument(
        "--date",
        default=None,
        help="Audit date YYYY-MM-DD (defaults to machine local date if omitted).",
    )
    p.set_defaults(handler=_handle_audit)


def _register_component(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("component", help="Create or update a token-bound component showcase.")
    p.add_argument("--workdir", required=True, help="Target project workspace root.")
    p.add_argument("--name", required=True, help="Kebab-case component slug.")
    p.add_argument("--spec", required=True, help="Path to component spec JSON.")
    p.add_argument("--content", required=True, help="Path to component HTML content fragment.")
    p.add_argument("--matrix-edit", help="JSON with startMarker, endMarker, content and expectedSha256 for a staged authored matrix replacement.")
    p.set_defaults(handler=_handle_component)


def _register_prototype(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("prototype", help="Create or update a platform-gated HTML prototype.")
    p.add_argument("--workdir", required=True, help="Target project workspace root.")
    p.add_argument("--request", required=True, help="Path to PrototypeRequest JSON.")
    p.add_argument("--content", required=True, help="Path to prototype HTML content fragment.")
    p.set_defaults(handler=_handle_prototype)


def _register_adopt(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("adopt", help="Record observed conventions of an existing project.")
    p.add_argument("--workdir", required=True, help="Target project workspace root.")
    p.add_argument("--observations", required=True, help="Path to adoption observations JSON.")
    p.set_defaults(handler=_handle_adopt)


def _register_validate(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("validate", help="Validate design system and prototype workspace contracts.")
    p.add_argument("--workdir", required=True, help="Target project workspace root.")
    p.add_argument(
        "--scope",
        choices=("system", "prototype", "all"),
        default="all",
        help="Validation scope.",
    )
    p.set_defaults(handler=_handle_validate)


def _handle_ux(args: argparse.Namespace) -> OperationResult:
    from .ux import write_ux_work
    workdir = Path(args.workdir)
    request, error = _load_json_dict(args.request, workdir, "--request")
    if error: return error
    documents, error = _load_json_dict(args.documents, workdir, "--documents")
    if error: return error
    return write_ux_work(workdir, request, documents)


def _register_ux(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("ux", help="Write scoped UX documents")
    p.add_argument("--workdir", required=True)
    p.add_argument("--request", required=True)
    p.add_argument("--documents", required=True)
    p.set_defaults(handler=_handle_ux)


def _handle_lint_copy(args: argparse.Namespace) -> OperationResult:
    from .copy_lint import lint_copy_file

    workdir = Path(args.workdir) if args.workdir else None
    return lint_copy_file(
        Path(args.file),
        workdir=workdir,
        brand_words=args.brand_word or [],
    )


def _register_lint_copy(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("lint-copy", help="Read-only anti-slop copy linter for HTML, Markdown, or text.")
    p.add_argument("--file", required=True, help="Target HTML, Markdown, or text file to inspect.")
    p.add_argument("--workdir", default=None, help="Optional workspace root for path containment.")
    p.add_argument(
        "--brand-word",
        action="append",
        default=[],
        help="Repeatable literal client brand or trade word to allowlist.",
    )
    p.set_defaults(handler=_handle_lint_copy)


SUBCOMMAND_REGISTRARS: list[SubcommandRegistrar] = [
    _register_ux,
    _register_lint_copy,
    _register_create,
    _register_update,
    _register_audit,
    _register_component,
    _register_prototype,
    _register_adopt,
    _register_validate,
]


def register_subcommand(registrar: SubcommandRegistrar) -> None:
    """Register an additional subcommand builder onto the CLI parser."""
    if registrar not in SUBCOMMAND_REGISTRARS:
        SUBCOMMAND_REGISTRARS.append(registrar)


def build_parser(extra_registrars: Sequence[SubcommandRegistrar] = ()) -> argparse.ArgumentParser:
    """Build the top-level portable runtime ArgumentParser."""
    parser = argparse.ArgumentParser(
        prog="morpho",
        description="Deterministic runtime CLI for the Morpho plugin.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True, metavar="<subcommand>")
    for registrar in [*SUBCOMMAND_REGISTRARS, *extra_registrars]:
        registrar(subparsers)
    return parser


def _exit_code(command: str, result: OperationResult) -> int:
    if result.get("status") not in ("applied", "reported"):
        return 2
    if result.get("unresolved"):
        return 2
    if command == "validate":
        has_high_defect = any(
            f.get("classification") == "defect" and f.get("severity") == "high"
            for f in result.get("findings", [])
        )
        if has_high_defect:
            return 2
    return 0


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint returning process exit code (0 on success, 2 on block/error)."""
    parser = build_parser()
    args = parser.parse_args(argv)
    handler = getattr(args, "handler", None)
    if handler is None:
        parser.print_help()
        return 2

    result: OperationResult = handler(args)
    if validate_record("operation", dict(result)):
        # Defensive guard: keep stdout strictly contract-conforming even on unexpected errors.
        result = _make_cli_error(
            "D32",
            args.command,
            "valid OperationResult payload",
            "runtime returned non-conforming OperationResult",
            "Inspect runtime operation result structure.",
            "invalid-operation-result",
        )

    print(json.dumps(result, indent=2))
    return _exit_code(args.command, result)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
