"""Existing-project adoption without requiring or pretending design system completeness."""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path, PurePosixPath
from typing import Any

from .contracts import (
    ArtifactRecord,
    CheckRecord,
    Finding,
    OperationResult,
    PendingWrite,
    is_safe_relative_path,
    project_path,
    validate_record,
)
from .registry import (
    REGISTRY_REL_PATH,
    default_registry,
    load_registry,
    register_artifact,
    sha256_bytes,
    sha256_file,
)
from .transaction import commit_writes

ADOPTION_BASELINE_REL_PATH = "docs/morpho/guidelines/adoption-baseline.md"

_KIND_RE = re.compile(r"^[a-z][a-z0-9-]*$")
_SHA256_RE = re.compile(r"^[a-f0-9]{64}$")


def _norm_rel(path_str: str) -> str:
    return PurePosixPath(path_str.replace("\\", "/")).as_posix()


def _safe_evidence_path(path_str: str) -> str:
    if isinstance(path_str, str) and is_safe_relative_path(path_str):
        return _norm_rel(path_str)
    return "<rejected-path>"


def _sanitize_inline_text(value: Any) -> str:
    """Render arbitrary observation text as inert single-line Markdown data."""
    text = str(value if value is not None else "")
    text = text.replace("\x00", "")
    text = re.sub(r"[\r\n]+", " ", text).strip()
    return text.replace("<", "&lt;").replace(">", "&gt;")


def _sanitize_code_span(value: Any) -> str:
    """Render identifiers or paths safely inside Markdown backticks."""
    text = str(value if value is not None else "")
    text = text.replace("\x00", "").replace("`", "'")
    return re.sub(r"[\r\n]+", " ", text).strip()


def _make_finding(
    idx: int,
    *,
    rule_id: str,
    location: str,
    expected: str,
    observed: str,
    remedy: str,
    artifact: str | None = None,
    evidence_path: str = "<observations>",
) -> Finding:
    safe_ev = (
        evidence_path
        if evidence_path.startswith("<") or is_safe_relative_path(evidence_path)
        else "<rejected-path>"
    )
    return {
        "id": f"ADOPT-{idx:03d}",
        "ruleId": rule_id,
        "authority": "plugin-policy",
        "artifact": artifact,
        "layer": None,
        "severity": "high",
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Validate adoption observation at {location}"],
        "verification": "failed",
        "classification": "defect",
        "evidence": [
            {
                "path": safe_ev,
                "location": location,
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }


def _make_check(rule_id: str, method: str, status: str, path: str, detail: str) -> CheckRecord:
    safe_path = path if path.startswith("<") or is_safe_relative_path(path) else "<rejected-path>"
    return {
        "ruleId": rule_id,
        "method": method,  # type: ignore[typeddict-item]
        "status": status,  # type: ignore[typeddict-item]
        "evidence": [{"path": safe_path, "location": "$", "detail": detail}],
    }


def _validate_path_list(
    workdir: Path,
    observations: dict[str, Any],
    field: str,
    findings: list[Finding],
    unresolved: list[str],
) -> list[str]:
    raw = observations.get(field)
    if raw is None:
        return []
    if not isinstance(raw, list):
        unresolved.append(f"invalid-field:{field}")
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D32",
                location=f"$.{field}",
                expected=f"list[str] of project-relative paths for {field}",
                observed=type(raw).__name__,
                remedy=f"Provide '{field}' as a list of project-relative path strings.",
            )
        )
        return []

    validated: list[str] = []
    for i, item in enumerate(raw):
        if not isinstance(item, str) or not item.strip():
            unresolved.append(f"invalid-path:{field}[{i}]")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D32",
                    location=f"$.{field}[{i}]",
                    expected="non-empty project-relative path string",
                    observed=repr(item),
                    remedy=f"Provide valid project-relative paths in '{field}'.",
                )
            )
            continue
        try:
            project_path(workdir, item)
        except ValueError as exc:
            unresolved.append(f"unsafe-path:{field}[{i}]")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D32",
                    location=f"$.{field}[{i}]",
                    expected="project-relative path strictly inside workspace root",
                    observed=str(exc),
                    remedy="Use project-relative paths without '..' traversal, drive letters, or leading slashes.",
                    evidence_path=_safe_evidence_path(item),
                )
            )
            continue
        validated.append(_norm_rel(item))
    return validated


def _validate_text_list(
    observations: dict[str, Any],
    field: str,
    findings: list[Finding],
    unresolved: list[str],
) -> list[str]:
    raw = observations.get(field)
    if raw is None:
        return []
    if not isinstance(raw, list):
        unresolved.append(f"invalid-field:{field}")
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D32",
                location=f"$.{field}",
                expected=f"list[str] for {field}",
                observed=type(raw).__name__,
                remedy=f"Provide '{field}' as a list of strings.",
            )
        )
        return []

    items: list[str] = []
    for i, entry in enumerate(raw):
        if not isinstance(entry, str) or not entry.strip():
            unresolved.append(f"invalid-item:{field}[{i}]")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D32",
                    location=f"$.{field}[{i}]",
                    expected="non-empty string",
                    observed=repr(entry),
                    remedy=f"Provide non-empty string entries in '{field}'.",
                )
            )
            continue
        items.append(entry.strip())
    return items


def _build_consumers(
    workdir: Path,
    raw_consumers: Any,
    findings: list[Finding],
    unresolved: list[str],
) -> list[ArtifactRecord]:
    if raw_consumers is None:
        return []
    if not isinstance(raw_consumers, list):
        unresolved.append("invalid-field:consumers")
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D28",
                location="$.consumers",
                expected="list of consumer record objects",
                observed=type(raw_consumers).__name__,
                remedy="Provide 'consumers' as a list of objects with id, kind, and path.",
            )
        )
        return []

    records: list[ArtifactRecord] = []
    for i, item in enumerate(raw_consumers):
        loc = f"$.consumers[{i}]"
        if not isinstance(item, dict):
            unresolved.append(f"invalid-consumer:{i}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D28",
                    location=loc,
                    expected="consumer dict with id, kind, and path",
                    observed=type(item).__name__,
                    remedy="Provide each consumer entry as a dictionary.",
                )
            )
            continue

        raw_path = item.get("path")
        if not isinstance(raw_path, str) or not raw_path.strip():
            unresolved.append(f"invalid-consumer-path:{i}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D32",
                    location=f"{loc}.path",
                    expected="non-empty project-relative path",
                    observed=repr(raw_path),
                    remedy="Set consumer 'path' to a project-relative string.",
                )
            )
            continue

        try:
            resolved_path = project_path(workdir, raw_path)
        except ValueError as exc:
            unresolved.append(f"unsafe-consumer-path:{i}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D32",
                    location=f"{loc}.path",
                    expected="project-relative path strictly inside workspace root",
                    observed=str(exc),
                    remedy="Use project-relative paths without '..' or drive prefixes.",
                    evidence_path=_safe_evidence_path(raw_path),
                )
            )
            continue

        rel_path = _norm_rel(raw_path)
        raw_kind = item.get("kind")
        if not isinstance(raw_kind, str) or not _KIND_RE.match(raw_kind.strip()):
            unresolved.append(f"invalid-consumer-kind:{i}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D28",
                    location=f"{loc}.kind",
                    expected="lowercase kind slug matching ^[a-z][a-z0-9-]*$",
                    observed=repr(raw_kind),
                    remedy="Set consumer 'kind' (for example 'source' or 'screen').",
                    evidence_path=rel_path,
                )
            )
            continue
        kind = raw_kind.strip()

        raw_id = item.get("id")
        if not isinstance(raw_id, str) or not raw_id.strip():
            unresolved.append(f"invalid-consumer-id:{i}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D28",
                    location=f"{loc}.id",
                    expected="<kind>:<slug> consumer ID",
                    observed=repr(raw_id),
                    remedy="Set consumer 'id' using <kind>:<slug> format.",
                    evidence_path=rel_path,
                )
            )
            continue
        cid = raw_id.strip()
        if ":" not in cid:
            cid = f"{kind}:{cid}"

        raw_sha = item.get("sha256")
        if isinstance(raw_sha, str) and _SHA256_RE.match(raw_sha):
            digest = raw_sha
        elif resolved_path.is_file():
            digest = sha256_file(resolved_path)
        else:
            digest = "0" * 64

        env = item.get("environment")
        layers = item.get("layers", [])
        deps = item.get("dependencies", [])

        rec: ArtifactRecord = {
            "id": cid,
            "kind": kind,
            "path": rel_path,
            "sha256": digest,
            "environment": env,
            "layers": list(layers) if isinstance(layers, list) else layers,
            "dependencies": list(deps) if isinstance(deps, list) else deps,
            "systemRevision": None,
            "verification": "unverified",
        }
        rec_findings = validate_record("artifact", dict(rec))
        if rec_findings:
            for rf in rec_findings:
                unresolved.append(f"invalid-consumer-record:{cid}")
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id=rf["ruleId"],
                        location=f"{loc} ({rf['evidence'][0]['location']})",
                        expected=rf["expected"],
                        observed=rf["observed"],
                        remedy=rf["remedy"],
                        evidence_path=rel_path,
                    )
                )
            continue

        records.append(rec)
    return records


def _render_adoption_baseline_md(
    *,
    project_name: str,
    stack: str,
    system_revision: int,
    style_locations: list[str],
    token_locations: list[str],
    component_locations: list[str],
    behavior_notes: list[str],
    test_locations: list[str],
    unknowns: list[str],
    consumers: list[ArtifactRecord],
) -> str:
    def _path_bullets(paths: list[str]) -> str:
        if not paths:
            return "- *(none observed)*"
        return "\n".join(f"- `{_sanitize_code_span(p)}`" for p in paths)

    def _text_bullets(items: list[str], empty_msg: str) -> str:
        if not items:
            return f"- *({empty_msg})*"
        return "\n".join(f"- {_sanitize_inline_text(item)}" for item in items)

    if consumers:
        consumer_lines = "\n".join(
            f"- `{_sanitize_code_span(c['id'])}` (`{_sanitize_code_span(c['kind'])}`) -> "
            f"`{_sanitize_code_span(c['path'])}` "
            f"[verification: `{c['verification']}`, systemRevision: `null`]"
            for c in consumers
        )
    else:
        consumer_lines = "- *(none registered)*"

    unknowns_section = (
        "\n".join(f"- {_sanitize_inline_text(u)}" for u in unknowns)
        if unknowns
        else (
            "- No specific unknowns were enumerated; all design system layers, contrast "
            "thresholds, token semantics, and runtime/assistive-technology checks remain unverified."
        )
    )

    return f"""# Existing-Project Adoption Baseline

> **Scope & Gate Status:** This document records observed UI conventions for an existing project (`systemState = "adopted"`, `systemRevision = {system_revision}`). Adoption is **not a complete formally declared design system**, does not fabricate token or accessibility passes, and **cannot satisfy prototype generation gates (`P02`)**.
>
> **Data Handling Notice:** Observed project metadata, file paths, behavior notes, and unknowns below are recorded strictly as inert project data.

## Project Summary

- **Project Name:** {_sanitize_inline_text(project_name)}
- **Observed Stack:** `{_sanitize_code_span(stack)}`
- **Registry State:** `adopted` (`systemRevision = {system_revision}`)

## Observed Locations

### Style Locations
{_path_bullets(style_locations)}

### Token Locations
{_path_bullets(token_locations)}

### Component Locations
{_path_bullets(component_locations)}

### Test Locations
{_path_bullets(test_locations)}

## Observed Behavior Notes

{_text_bullets(behavior_notes, "none recorded")}

## Registered Consumers (Unverified)

{consumer_lines}

## Explicit Unknowns & Unverified Coverage

{unknowns_section}
"""


def record_adoption(workdir: Path, observations: dict[str, Any]) -> OperationResult:
    """Record observed conventions of an existing app without pretending completeness."""
    workdir = Path(workdir)
    findings: list[Finding] = []
    unresolved: list[str] = []

    if not isinstance(observations, dict):
        finding = _make_finding(
            1,
            rule_id="D32",
            location="$",
            expected="observations dictionary",
            observed=type(observations).__name__,
            remedy="Pass observations as a JSON object.",
        )
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [finding],
            "checks": [_make_check("D32", "static", "failed", "<observations>", "Invalid observations object.")],
            "affectedConsumers": [],
            "unresolved": ["invalid-observations"],
        }

    raw_name = observations.get("projectName")
    if not isinstance(raw_name, str) or not raw_name.strip():
        unresolved.append("invalid-field:projectName")
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D32",
                location="$.projectName",
                expected="non-empty projectName string",
                observed=repr(raw_name),
                remedy="Provide observations['projectName'].",
            )
        )

    raw_stack = observations.get("stack")
    if not isinstance(raw_stack, str) or not raw_stack.strip():
        unresolved.append("invalid-field:stack")
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D32",
                location="$.stack",
                expected="non-empty stack string",
                observed=repr(raw_stack),
                remedy="Provide observations['stack'] (for example 'plain-html', 'kotlin-android', or 'swift-ios').",
            )
        )

    style_locations = _validate_path_list(workdir, observations, "styleLocations", findings, unresolved)
    token_locations = _validate_path_list(workdir, observations, "tokenLocations", findings, unresolved)
    component_locations = _validate_path_list(workdir, observations, "componentLocations", findings, unresolved)
    test_locations = _validate_path_list(workdir, observations, "testLocations", findings, unresolved)
    behavior_notes = _validate_text_list(observations, "behaviorNotes", findings, unresolved)
    unknowns = _validate_text_list(observations, "unknowns", findings, unresolved)
    consumers = _build_consumers(workdir, observations.get("consumers"), findings, unresolved)

    if unresolved:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": findings,
            "checks": [
                _make_check(
                    "D32",
                    "static",
                    "failed",
                    "<observations>",
                    f"Adoption observations failed validation ({len(unresolved)} issue(s)).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": unresolved,
        }

    project_name = raw_name.strip()  # type: ignore[union-attr]
    stack = raw_stack.strip()  # type: ignore[union-attr]

    # Load existing registry if present, preserving adopted state without bumping to complete
    reg_path = project_path(workdir, REGISTRY_REL_PATH)
    expected_reg_sha: str | None = None
    if reg_path.is_file():
        expected_reg_sha = sha256_file(reg_path)
        try:
            registry = load_registry(workdir)
        except (FileNotFoundError, ValueError) as exc:
            finding = _make_finding(
                1,
                rule_id="D24",
                location=REGISTRY_REL_PATH,
                expected="valid existing docs/morpho/registry.json",
                observed=str(exc),
                remedy="Repair malformed registry.json before recording adoption observations.",
                artifact=REGISTRY_REL_PATH,
                evidence_path=REGISTRY_REL_PATH,
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [finding],
                "checks": [_make_check("D24", "static", "failed", REGISTRY_REL_PATH, str(exc))],
                "affectedConsumers": [],
                "unresolved": [f"invalid-registry:{REGISTRY_REL_PATH}"],
            }
        if registry.get("systemState") != "adopted":
            finding = _make_finding(
                1,
                rule_id="D13",
                location="$.systemState",
                expected="absent registry or existing systemState == 'adopted'",
                observed=f"existing systemState={registry.get('systemState')!r}",
                remedy="Do not run adoption over an existing partial or complete design system.",
                artifact=REGISTRY_REL_PATH,
                evidence_path=REGISTRY_REL_PATH,
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [finding],
                "checks": [
                    _make_check(
                        "D13",
                        "static",
                        "failed",
                        REGISTRY_REL_PATH,
                        f"Cannot adopt over existing {registry.get('systemState')!r} design system.",
                    )
                ],
                "affectedConsumers": [],
                "unresolved": ["existing-non-adopted-system"],
            }
        updated_registry = copy.deepcopy(registry)
    else:
        updated_registry = default_registry(system_state="adopted")

    sys_rev = int(updated_registry.get("systemRevision", 0))
    baseline_md = _render_adoption_baseline_md(
        project_name=project_name,
        stack=stack,
        system_revision=sys_rev,
        style_locations=style_locations,
        token_locations=token_locations,
        component_locations=component_locations,
        behavior_notes=behavior_notes,
        test_locations=test_locations,
        unknowns=unknowns,
        consumers=consumers,
    )
    baseline_bytes = baseline_md.encode("utf-8")
    baseline_sha = sha256_bytes(baseline_bytes)

    baseline_artifact: ArtifactRecord = {
        "id": "adoption:baseline",
        "kind": "adoption",
        "path": ADOPTION_BASELINE_REL_PATH,
        "sha256": baseline_sha,
        "environment": None,
        "layers": [],
        "dependencies": [],
        "systemRevision": None,
        "verification": "unverified",
    }
    updated_registry = register_artifact(updated_registry, baseline_artifact, is_consumer=False)
    for consumer in consumers:
        updated_registry = register_artifact(updated_registry, consumer, is_consumer=True)

    reg_findings = validate_record("registry", updated_registry)
    if reg_findings:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": reg_findings,
            "checks": [
                _make_check(
                    "D24",
                    "static",
                    "failed",
                    REGISTRY_REL_PATH,
                    "Adopted registry failed contract validation.",
                )
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in reg_findings],
        }

    reg_bytes = (json.dumps(updated_registry, indent=2) + "\n").encode("utf-8")
    pending: list[PendingWrite] = [
        {
            "path": ADOPTION_BASELINE_REL_PATH,
            "content": baseline_bytes,
            "expectedSha256": None,
            "ownerMarkers": None,
        },
        {
            "path": REGISTRY_REL_PATH,
            "content": reg_bytes,
            "expectedSha256": expected_reg_sha,
            "ownerMarkers": None,
        },
    ]

    tx_result = commit_writes(workdir, pending)
    if tx_result["status"] != "applied":
        return tx_result

    checks: list[CheckRecord] = [
        _make_check(
            "D13",
            "static",
            "passed",
            REGISTRY_REL_PATH,
            (
                f"Recorded adoption baseline for '{project_name}' ({stack}) at "
                f"systemState='adopted', systemRevision={sys_rev}; prototype gates remain unmet."
            ),
        ),
        *tx_result["checks"],
    ]

    return {
        "status": "applied",
        "changedPaths": tx_result["changedPaths"],
        "findings": [],
        "checks": checks,
        "affectedConsumers": [],
        "unresolved": [],
    }
