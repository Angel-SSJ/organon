"""Platform-gated prototype generation and real component showcase maintenance."""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

from .contracts import (
    VALID_ENVIRONMENTS,
    ArtifactRecord,
    CheckRecord,
    Finding,
    OperationResult,
    PendingWrite,
    project_path,
)
from .registry import (
    REGISTRY_REL_PATH,
    load_registry,
    register_artifact,
    sha256_bytes,
)
from .render import (
    OWNED_SECTIONS_MARKERS,
    OWNED_TOKENS_MARKERS,
    render_design_md,
    render_document,
)
from .system import (
    DESIGN_HTML_REL_PATH,
    DESIGN_MD_REL_PATH,
    TOKENS_REL_PATH,
)
from .tokens import (
    METADATA_EXTENSION_KEY,
    compile_css_variables,
    load_tokens,
    validate_tokens,
)
from .transaction import (
    commit_writes,
    extract_owned_region,
    replace_owned_region,
)

OWNER_EXTENSION_KEY = "com.design-system.owner"

_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

_MANDATORY_LAYERS: tuple[str, ...] = (
    "identity-and-philosophy",
    "color-palette",
    "typography",
    "spacing-layout-zindex",
    "shape-radius-stroke",
    "opacity-and-interaction-state",
    "sizing",
)

_INFERRED_EVIDENCE_PATTERNS: tuple[str, ...] = (
    "inferred",
    "guessed",
    "guess",
    "assumed",
    "auto-detected",
    "autodetected",
    "detected from",
    "viewport",
    "repo clue",
    "repository clue",
    "implicit",
)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _make_finding(
    idx: int,
    *,
    rule_id: str,
    location: str,
    expected: str,
    observed: str,
    remedy: str,
    artifact: str | None = None,
    layer: str | None = None,
    severity: str = "high",
    authority: str = "plugin-policy",
) -> Finding:
    return {
        "id": f"PROTO-{idx:03d}",
        "ruleId": rule_id,
        "authority": authority,
        "artifact": artifact,
        "layer": layer,
        "severity": severity,  # type: ignore[typeddict-item]
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Validate prototype/component contract at {location}"],
        "verification": "failed",
        "classification": "defect",
        "evidence": [
            {
                "path": artifact or "<request>",
                "location": location,
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }


def _make_check(
    rule_id: str,
    method: str,
    status: str,
    path: str,
    detail: str,
) -> CheckRecord:
    return {
        "ruleId": rule_id,
        "method": method,  # type: ignore[typeddict-item]
        "status": status,  # type: ignore[typeddict-item]
        "evidence": [{"path": path, "location": "$", "detail": detail}],
    }


def _is_inferred_evidence(evidence: str) -> bool:
    lowered = evidence.strip().lower()
    if not lowered:
        return True
    return any(pattern in lowered for pattern in _INFERRED_EVIDENCE_PATTERNS)


def _validate_non_empty_items(value: Any, allow_dict: bool = False) -> bool:
    if not isinstance(value, list) or not value:
        return False
    for item in value:
        if isinstance(item, str) and item.strip():
            continue
        if allow_dict and isinstance(item, dict) and len(item) > 0:
            continue
        return False
    return True


def validate_prototype_request(
    registry: dict[str, Any],
    request: dict[str, Any],
) -> list[Finding]:
    """Validate prototype prerequisites and contract completeness against `registry`."""
    findings: list[Finding] = []

    if not isinstance(request, dict):
        findings.append(
            _make_finding(
                1,
                rule_id="P01",
                location="$",
                expected="Prototype request dict",
                observed=type(request).__name__,
                remedy="Provide a PrototypeRequest dictionary.",
            )
        )
        return findings

    # P01: Explicit user-selected environment and non-inferred evidence
    env = request.get("environment")
    if not isinstance(env, str) or env not in VALID_ENVIRONMENTS:
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P01",
                location="$.environment",
                expected="explicit environment in ('web', 'android', 'ios')",
                observed=repr(env),
                remedy="Explicitly ask the user to select 'web', 'android', or 'ios' before generating a prototype.",
            )
        )

    env_evidence = request.get("environmentEvidence")
    if not isinstance(env_evidence, str) or _is_inferred_evidence(env_evidence):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P01",
                location="$.environmentEvidence",
                expected="non-empty explicit user environment selection evidence (not inferred/guessed)",
                observed=repr(env_evidence),
                remedy="Record the user's explicit platform selection; do not infer from repo files or viewport width.",
            )
        )

    # P02: Complete formally declared design system (all 7 mandatory layers current)
    sys_state = registry.get("systemState") if isinstance(registry, dict) else None
    reg_layers = registry.get("layers", {}) if isinstance(registry, dict) else {}
    missing_mandatory = [
        slug
        for slug in _MANDATORY_LAYERS
        if not isinstance(reg_layers.get(slug), dict) or reg_layers[slug].get("status") != "current"
    ]
    if sys_state != "complete" or missing_mandatory:
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P02",
                location="registry.systemState",
                expected="systemState == 'complete' with all 7 mandatory layers 'current'",
                observed=f"systemState={sys_state!r}, non_current_mandatory={missing_mandatory}",
                remedy="Complete all 7 mandatory design system layers before creating prototypes.",
            )
        )

    # P03: Undeclared motion gate
    if bool(request.get("requiresMotion")):
        motion_layer = reg_layers.get("motion-and-animation")
        if not isinstance(motion_layer, dict):
            motion_layer = reg_layers.get("motion")
        motion_status = motion_layer.get("status") if isinstance(motion_layer, dict) else "missing"
        if motion_status != "current":
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="P03",
                    location="$.requiresMotion",
                    expected="motion layer status == 'current' when requiresMotion is True",
                    observed=f"requiresMotion=True with motion layer status={motion_status!r}",
                    remedy="Explicitly enable and generate the motion-and-animation layer instead of inventing undeclared motion vocabulary.",
                    layer="motion-and-animation",
                )
            )

    # P04: Revision drift gate
    req_rev = request.get("systemRevision")
    reg_rev = registry.get("systemRevision") if isinstance(registry, dict) else None
    if not _is_int(req_rev) or req_rev < 1 or req_rev != reg_rev:
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.systemRevision",
                expected=f"integer matching registry.systemRevision ({reg_rev!r})",
                observed=repr(req_rev),
                remedy="Synchronize prototype request systemRevision with the current design system revision.",
            )
        )

    # Contract completeness checks
    name = request.get("name")
    if not isinstance(name, str) or not _SLUG_RE.match(name):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.name",
                expected="kebab-case slug matching ^[a-z0-9][a-z0-9-]*$",
                observed=repr(name),
                remedy="Use a lowercase kebab-case prototype slug.",
            )
        )

    purpose = request.get("purpose")
    if not isinstance(purpose, str) or not purpose.strip():
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.purpose",
                expected="non-empty purpose string",
                observed=repr(purpose),
                remedy="Document the prototype purpose.",
            )
        )

    actors = request.get("actors")
    if not _validate_non_empty_items(actors, allow_dict=False):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.actors",
                expected="non-empty list[str]",
                observed=repr(actors),
                remedy="List at least one actor for the prototype.",
            )
        )

    scenarios = request.get("scenarios")
    if not _validate_non_empty_items(scenarios, allow_dict=True):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.scenarios",
                expected="non-empty list of scenarios",
                observed=repr(scenarios),
                remedy="Define at least one concrete scenario in the prototype request.",
            )
        )

    transitions = request.get("stateTransitions")
    if not _validate_non_empty_items(transitions, allow_dict=True):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.stateTransitions",
                expected="non-empty list of stateTransitions",
                observed=repr(transitions),
                remedy="Define at least one state transition in the prototype request.",
            )
        )

    comp_deps = request.get("componentDependencies")
    if not isinstance(comp_deps, list) or not all(
        isinstance(x, str) and x.strip() for x in comp_deps
    ):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.componentDependencies",
                expected="list[str]",
                observed=repr(comp_deps),
                remedy="Provide componentDependencies as a list of component slugs or artifact IDs.",
            )
        )

    sim_services = request.get("simulatedServices")
    if sim_services is not None and (
        not isinstance(sim_services, list)
        or not all(isinstance(x, str) and x.strip() for x in sim_services)
    ):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="P04",
                location="$.simulatedServices",
                expected="list[str]",
                observed=repr(sim_services),
                remedy="Provide simulatedServices as a list of non-empty strings.",
            )
        )

    return findings


def _apply_owned_regions(existing_bytes: bytes, rendered_bytes: bytes) -> bytes:
    """Validate and update BOTH tokens and sections owned regions while preserving authored bytes."""
    try:
        existing_text = existing_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Existing HTML file is not valid UTF-8: {exc}") from exc

    # Fail closed if either owned marker pair is missing, duplicated, or inverted
    extract_owned_region(existing_text, OWNED_TOKENS_MARKERS)
    extract_owned_region(existing_text, OWNED_SECTIONS_MARKERS)

    updated = replace_owned_region(existing_bytes, rendered_bytes, OWNED_TOKENS_MARKERS)
    updated = replace_owned_region(updated, rendered_bytes, OWNED_SECTIONS_MARKERS)
    return updated


def _humanize_slug(slug: str) -> str:
    return " ".join(part.capitalize() for part in str(slug).replace("_", "-").split("-") if part) or str(slug)


def _format_env_label(env: str) -> str:
    low = str(env).strip().lower()
    if low == "ios":
        return "iOS"
    return low.capitalize() if low else "Web"


def _format_item_md(item: Any) -> str:
    if isinstance(item, str):
        return item
    if isinstance(item, dict):
        if "from" in item and "to" in item:
            ev = item.get("event", "trigger")
            return f"`{item['from']}` -> `{item['to']}` ({ev})"
        parts = [f"**{k}**: {v}" for k, v in item.items()]
        return ", ".join(parts)
    return str(item)


def _render_prototype_md(request: dict[str, Any], system_name: str) -> str:
    name = str(request["name"])
    env = str(request["environment"])
    env_label = _format_env_label(env)
    env_evidence = str(request["environmentEvidence"])
    sys_rev = request["systemRevision"]
    purpose = str(request["purpose"])
    entry_cond = str(
        request.get("entryCondition")
        or f"User enters `{name}` on `{env}` at system revision `{sys_rev}`."
    )
    actors = [str(a) for a in request.get("actors", [])]
    scenarios = request.get("scenarios", [])
    transitions = request.get("stateTransitions", [])
    comp_deps = [str(d) for d in request.get("componentDependencies", [])]
    sim_services = [str(s) for s in request.get("simulatedServices") or []]

    comp_links = ", ".join(
        f"[`{d.split(':', 1)[-1]}.html`](../components/{d.split(':', 1)[-1]}.html)"
        for d in comp_deps
    ) or "*(none)*"
    actors_md = ", ".join(f"`{a}`" for a in actors)
    scenarios_md = "\n".join(f"- {_format_item_md(s)}" for s in scenarios)
    transitions_md = "\n".join(f"- {_format_item_md(t)}" for t in transitions)
    sim_md = (
        "\n".join(f"- `{s}` (simulated, non-production mock)" for s in sim_services)
        if sim_services
        else "- Local client-side simulated state only"
    )

    return f"""# {_humanize_slug(name)} ({env_label}) (`prototype:{name}`)

- **Prototype:** [`{name}.html`](./{name}.html)
- **Design System:** {system_name}, System Revision `{sys_rev}`
- **Components:** {comp_links}
- **Target:** `{env}` ({env_evidence})
- **Actors:** {actors_md}

## Purpose & Entry

{purpose}

- **Entry:** {entry_cond}

## Scenarios

{scenarios_md}

## Flows and State Transitions

{transitions_md}

## Simulated Services

{sim_md}

## Verification

| Check | Method | Status |
| :--- | :--- | :--- |
| Token bindings, zero CDN, light/dark, owned markers | `static` | `passed` |
| Interactive transitions, focus routing, keyboard parity | `browser` | `unverified` |
| Native `{env}` rendering, OS gestures, assistive technology (VoiceOver / TalkBack) | `native` | `unverified` |
"""


def write_prototype(
    workdir: Path,
    request: dict[str, Any],
    authored_html: str,
) -> OperationResult:
    """Validate prerequisites and atomically write a platform-gated HTML prototype and companion doc."""
    workdir = Path(workdir)
    try:
        registry = load_registry(workdir)
    except (FileNotFoundError, ValueError) as exc:
        finding = _make_finding(
            1,
            rule_id="P02",
            location=REGISTRY_REL_PATH,
            expected="valid docs/morpho/registry.json for a complete design system",
            observed=str(exc),
            remedy="Create a complete design system before generating prototypes.",
            artifact=REGISTRY_REL_PATH,
        )
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [finding],
            "checks": [
                _make_check("P02", "static", "failed", REGISTRY_REL_PATH, str(exc))
            ],
            "affectedConsumers": [],
            "unresolved": [finding["id"]],
        }

    findings = validate_prototype_request(registry, request)
    defects = [f for f in findings if f.get("classification") == "defect"]
    if defects:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": defects,
            "checks": [
                _make_check(
                    defects[0]["ruleId"],
                    "static",
                    "failed",
                    REGISTRY_REL_PATH,
                    f"Prototype request blocked by {len(defects)} prerequisite defect(s).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in defects],
        }

    tokens_path = project_path(workdir, TOKENS_REL_PATH)
    if not tokens_path.is_file():
        finding = _make_finding(
            1,
            rule_id="P02",
            location=TOKENS_REL_PATH,
            expected="existing design-tokens.json",
            observed="design-tokens.json not found",
            remedy="Generate design-tokens.json as part of a complete design system.",
            artifact=TOKENS_REL_PATH,
        )
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [finding],
            "checks": [
                _make_check("P02", "static", "failed", TOKENS_REL_PATH, "Missing design-tokens.json.")
            ],
            "affectedConsumers": [],
            "unresolved": [finding["id"]],
        }

    tokens_raw_bytes = tokens_path.read_bytes()
    token_hash = sha256_bytes(tokens_raw_bytes)
    tokens = load_tokens(tokens_path)
    meta = (
        tokens.get("$extensions", {}).get(METADATA_EXTENSION_KEY, {})
        if isinstance(tokens.get("$extensions"), dict)
        else {}
    )
    system_name = str(meta.get("name") or "Design System")

    name = str(request["name"])
    env = str(request["environment"])
    sys_rev = int(request["systemRevision"])

    proto_html_rel = f"docs/morpho/prototypes/{name}.html"
    proto_md_rel = f"docs/morpho/prototypes/{name}.md"
    proto_html_path = project_path(workdir, proto_html_rel)

    rendered_html = render_document(
        "prototype",
        {
            "title": f"{_humanize_slug(name)} ({_format_env_label(env)})",
            "headerTitle": system_name,
            "systemName": system_name,
            "purpose": request["purpose"],
            "environment": env,
            "environmentEvidence": request["environmentEvidence"],
            "systemRevision": sys_rev,
            "tokenHash": token_hash,
            "tokensCss": compile_css_variables(tokens),
        },
        authored_html=authored_html,
    )
    rendered_bytes = rendered_html.encode("utf-8")

    expected_html_sha: str | None = None
    if proto_html_path.is_file():
        existing_bytes = proto_html_path.read_bytes()
        expected_html_sha = sha256_bytes(existing_bytes)
        try:
            final_html_bytes = _apply_owned_regions(existing_bytes, rendered_bytes)
        except ValueError as exc:
            finding = _make_finding(
                1,
                rule_id="P05",
                location=proto_html_rel,
                expected="valid unique owned-region markers for tokens and sections",
                observed=str(exc),
                remedy="Restore exact morpho:owned:tokens and morpho:owned:sections markers before updating.",
                artifact=proto_html_rel,
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [finding],
                "checks": [
                    _make_check("P05", "static", "failed", proto_html_rel, str(exc))
                ],
                "affectedConsumers": [],
                "unresolved": [f"invalid-owner-markers:{proto_html_rel}"],
            }
    else:
        final_html_bytes = rendered_bytes

    final_html_sha = sha256_bytes(final_html_bytes)
    proto_md_bytes = _render_prototype_md(request, system_name).encode("utf-8")

    comp_dep_ids = [
        dep if ":" in dep else f"component:{dep}"
        for dep in request.get("componentDependencies", [])
    ]
    dependencies = ["tokens:design-tokens", *comp_dep_ids]
    active_layers = [
        slug
        for slug, state in registry.get("layers", {}).items()
        if isinstance(state, dict) and state.get("status") == "current"
    ]

    artifact: ArtifactRecord = {
        "id": f"prototype:{name}",
        "kind": "prototype",
        "path": proto_html_rel,
        "sha256": final_html_sha,
        "environment": env,  # type: ignore[typeddict-item]
        "layers": active_layers,
        "dependencies": dependencies,
        "systemRevision": sys_rev,
        "verification": "current",
    }
    updated_registry = register_artifact(registry, artifact, is_consumer=False)
    reg_bytes = (json.dumps(updated_registry, indent=2) + "\n").encode("utf-8")

    pending: list[PendingWrite] = [
        {
            "path": proto_html_rel,
            "content": final_html_bytes,
            "expectedSha256": expected_html_sha,
            "ownerMarkers": None,
        },
        {
            "path": proto_md_rel,
            "content": proto_md_bytes,
            "expectedSha256": None,
            "ownerMarkers": None,
        },
        {
            "path": REGISTRY_REL_PATH,
            "content": reg_bytes,
            "expectedSha256": None,
            "ownerMarkers": None,
        },
    ]

    tx_result = commit_writes(workdir, pending)
    if tx_result["status"] != "applied":
        return tx_result

    checks: list[CheckRecord] = [
        _make_check(
            "P01",
            "static",
            "passed",
            proto_html_rel,
            f"Explicit environment '{env}' verified with user selection evidence.",
        ),
        _make_check(
            "P02",
            "static",
            "passed",
            REGISTRY_REL_PATH,
            "Complete design system with all 7 mandatory layers current.",
        ),
        _make_check(
            "P03",
            "static",
            "passed",
            proto_html_rel,
            f"Distinct prototype artifact registered at {proto_html_rel}.",
        ),
        _make_check(
            "P04",
            "static",
            "passed",
            proto_md_rel,
            f"Prototype contract synchronized with systemRevision={sys_rev}.",
        ),
        _make_check(
            "P05",
            "static",
            "passed",
            proto_html_rel,
            "Owned-region markers validated.",
        ),
        _make_check(
            "P06",
            "native",
            "unverified",
            proto_html_rel,
            (
                f"HTML preview for '{env}' cannot verify native device, VoiceOver/TalkBack, "
                "or OS gesture behavior; native verification remains unverified."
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


def _pick_semantic_color_ref(
    sem_colors: dict[str, Any],
    ns: str,
    candidates: list[str],
) -> str | None:
    for suffix in candidates:
        key = f"{ns}-color-{suffix}"
        if key in sem_colors:
            return f"{{semantic.color.{key}}}"
    for key in sem_colors:
        if not key.startswith("$"):
            return f"{{semantic.color.{key}}}"
    return None


def _build_owned_component_tokens(
    tokens: dict[str, Any],
    ns: str,
    name: str,
    sizes: list[str],
    variants: list[str],
    states: list[str],
) -> dict[str, dict[str, Any]]:
    """Build Tier 3 owned component tokens referencing Tier 2 semantic tokens only."""
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}
    sem_colors = sem.get("color", {}) if isinstance(sem.get("color"), dict) else {}
    sem_sizing = sem.get("sizing", {}) if isinstance(sem.get("sizing"), dict) else {}
    sem_shape = sem.get("shape", {}) if isinstance(sem.get("shape"), dict) else {}
    sem_spacing = sem.get("spacing", {}) if isinstance(sem.get("spacing"), dict) else {}
    sem_typo = sem.get("typography", {}) if isinstance(sem.get("typography"), dict) else {}

    owner_ext = {OWNER_EXTENSION_KEY: {"component": name, "managed": True}}
    minted: dict[str, dict[str, Any]] = {}

    # Always mint focus-visible token (never pruned)
    focus_ref = _pick_semantic_color_ref(
        sem_colors, ns, ["border-focus-default", "action-primary-default"]
    )
    if focus_ref:
        minted[f"{ns}-color-{name}-border-focus-visible"] = {
            "$type": "color",
            "$value": focus_ref,
            "$description": f"Keyboard focus-visible ring color for {name}",
            "$extensions": copy.deepcopy(owner_ext),
        }

    # Variant x State color tokens
    for variant in variants:
        v_slug = variant.strip().lower()
        for state in states:
            s_slug = state.strip().lower()
            if s_slug == "focus-visible":
                continue

            if s_slug == "disabled":
                bg_ref = _pick_semantic_color_ref(sem_colors, ns, ["disabled-bg-default", "bg-surface-default"])
                fg_ref = _pick_semantic_color_ref(sem_colors, ns, ["disabled-fg-default", "text-muted-default"])
            elif v_slug == "danger":
                bg_ref = _pick_semantic_color_ref(
                    sem_colors,
                    ns,
                    [f"action-danger-{s_slug}", "action-danger-default", "feedback-danger-default"],
                )
                fg_ref = _pick_semantic_color_ref(sem_colors, ns, ["text-on-action-default", "text-primary-default"])
            elif v_slug == "primary":
                bg_ref = _pick_semantic_color_ref(
                    sem_colors,
                    ns,
                    [f"action-primary-{s_slug}", "action-primary-default"],
                )
                fg_ref = _pick_semantic_color_ref(sem_colors, ns, ["text-on-action-default", "text-primary-default"])
            elif v_slug in ("elevated", "surface"):
                bg_ref = _pick_semantic_color_ref(
                    sem_colors,
                    ns,
                    ["bg-surface-elevated", "bg-surface-default"],
                )
                fg_ref = _pick_semantic_color_ref(sem_colors, ns, ["text-primary-default"])
            else:
                bg_ref = _pick_semantic_color_ref(
                    sem_colors,
                    ns,
                    ["bg-surface-default", "bg-canvas-default"],
                )
                fg_ref = _pick_semantic_color_ref(sem_colors, ns, ["text-primary-default"])

            if bg_ref:
                minted[f"{ns}-color-{name}-bg-{v_slug}-{s_slug}"] = {
                    "$type": "color",
                    "$value": bg_ref,
                    "$description": f"{name} {v_slug} background for {s_slug} state",
                    "$extensions": copy.deepcopy(owner_ext),
                }
            if fg_ref:
                minted[f"{ns}-color-{name}-fg-{v_slug}-{s_slug}"] = {
                    "$type": "color",
                    "$value": fg_ref,
                    "$description": f"{name} {v_slug} foreground for {s_slug} state",
                    "$extensions": copy.deepcopy(owner_ext),
                }

    # Size tokens
    if sem_sizing:
        for size in sizes:
            sz_slug = size.strip().lower()
            mapped = sz_slug if sz_slug in ("sm", "md", "lg") else "md"
            target_key = f"{ns}-sizing-control-height-{mapped}"
            if target_key not in sem_sizing:
                target_key = next((k for k in sem_sizing if not k.startswith("$")), "")
            if target_key:
                minted[f"{ns}-sizing-{name}-height-{sz_slug}"] = {
                    "$type": "dimension",
                    "$value": f"{{semantic.sizing.{target_key}}}",
                    "$description": f"{name} {sz_slug} control height",
                    "$extensions": copy.deepcopy(owner_ext),
                }

    # Base structural semantic tokens
    shape_key = f"{ns}-shape-control-radius-default"
    if shape_key in sem_shape:
        minted[f"{ns}-shape-{name}-radius-default"] = {
            "$type": "dimension",
            "$value": f"{{semantic.shape.{shape_key}}}",
            "$description": f"{name} corner radius",
            "$extensions": copy.deepcopy(owner_ext),
        }

    spacing_key = f"{ns}-spacing-layout-gutter"
    if spacing_key in sem_spacing:
        minted[f"{ns}-spacing-{name}-padding-default"] = {
            "$type": "dimension",
            "$value": f"{{semantic.spacing.{spacing_key}}}",
            "$description": f"{name} default internal padding",
            "$extensions": copy.deepcopy(owner_ext),
        }

    typo_key = f"{ns}-typography-body-md"
    if typo_key in sem_typo:
        minted[f"{ns}-typography-{name}-label-default"] = {
            "$type": "typography",
            "$value": f"{{semantic.typography.{typo_key}}}",
            "$description": f"{name} default label typography",
            "$extensions": copy.deepcopy(owner_ext),
        }

    return minted


def _render_component_md(
    name: str,
    spec: dict[str, Any],
    system_name: str,
    sys_rev: int,
    component_tokens: dict[str, Any],
) -> str:
    env = spec.get("environment")
    scope_line = f"\n- **Target Scope:** `{env}`" if env else ""
    summary = str(spec.get("summary") or f"Token-bound {name} component showcase.")
    sizes = ", ".join(f"`{s}`" for s in spec["sizes"])
    variants = ", ".join(f"`{v}`" for v in spec["variants"])
    states = ", ".join(f"`{s}`" for s in spec["states"])
    themes = ", ".join(f"`{t}`" for t in spec["themes"])

    token_rows = "\n".join(
        f"| `--{k}` | `{v.get('$value', '')}` | {v.get('$description', '')} |"
        for k, v in component_tokens.items()
        if not k.startswith("$") and isinstance(v, dict)
    ) or "| *(none)* | — | — |"

    return f"""# {_humanize_slug(name)} (`component:{name}`)

- **Spec:** [`{name}.html`](./{name}.html)
- **Design System:** {system_name}, System Revision `{sys_rev}`{scope_line}

## Nuance Views

{summary}

- **Properties (Static):** sizes ({sizes}), variants ({variants}).
- **Anatomy (Static):** numbered callout breakdown (`◇`, `⊞`, `T`) for component parts.
- **Layout & Spacing (Static):** resizing rules (`Fixed`, `Hug`, `Fill`), green padding bands, and orange item-spacing gaps.
- **Behaviors (Interactive & State Reference):** states ({states}) across themes ({themes}).

## Token Bindings

| CSS Custom Property | Semantic Alias | Usage |
| :--- | :--- | :--- |
{token_rows}
"""


def create_or_update_component(
    workdir: Path,
    name: str,
    spec: dict[str, Any],
    authored_html: str,
    *,
    matrix_edit: dict[str, str] | None = None,
) -> OperationResult:
    """Create/update a showcase; optionally stage a bounded authored matrix atomically."""
    workdir = Path(workdir)
    findings: list[Finding] = []

    if not isinstance(name, str) or not _SLUG_RE.match(name):
        findings.append(
            _make_finding(
                1,
                rule_id="D28",
                location="$.name",
                expected="kebab-case component slug",
                observed=repr(name),
                remedy="Use a lowercase kebab-case component name.",
            )
        )

    if not isinstance(spec, dict):
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D26",
                location="$",
                expected="component spec dict",
                observed=type(spec).__name__,
                remedy="Provide a component specification dictionary.",
            )
        )
    else:
        env = spec.get("environment")
        if env is not None and env not in VALID_ENVIRONMENTS:
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="P01",
                    location="$.environment",
                    expected="None or one of ('web', 'android', 'ios')",
                    observed=repr(env),
                    remedy="Set environment to None (system-wide) or web/android/ios.",
                )
            )
        for dim in ("sizes", "variants", "states"):
            val = spec.get(dim)
            if not _validate_non_empty_items(val, allow_dict=False):
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id="D26",
                        location=f"$.{dim}",
                        expected=f"non-empty list[str] for {dim}",
                        observed=repr(val),
                        remedy=f"Configure at least one entry in spec['{dim}'].",
                    )
                )
        themes = spec.get("themes", ["light", "dark"])
        if not isinstance(themes, list) or "light" not in themes or "dark" not in themes:
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D26",
                    location="$.themes",
                    expected="list containing both 'light' and 'dark'",
                    observed=repr(themes),
                    remedy="Include both 'light' and 'dark' themes in component showcase spec.",
                )
            )

    if matrix_edit is not None:
        valid = isinstance(matrix_edit, dict) and all(
            isinstance(matrix_edit.get(k), str) and bool(matrix_edit[k])
            for k in ("startMarker", "endMarker", "expectedSha256")
        ) and isinstance(matrix_edit.get("content"), str)
        if not valid or not re.fullmatch(r"[a-fA-F0-9]{64}", matrix_edit.get("expectedSha256", "") if isinstance(matrix_edit, dict) else ""):
            findings.append(_make_finding(len(findings) + 1, rule_id="P05", location="$.matrix_edit", expected="unique matrix markers, replacement content and observed SHA-256", observed=repr(matrix_edit), remedy="Stage the replacement and supply the existing artifact hash and exact markers."))

    if findings:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": findings,
            "checks": [
                _make_check(findings[0]["ruleId"], "static", "failed", "<component-spec>", "Invalid component spec.")
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in findings],
        }

    # Capture every destination before reading inputs. Staged matrix updates require
    # existing preimages, so concurrent creation or modification cannot be overwritten.
    staged_preimages: dict[str, str] = {}
    if matrix_edit is not None:
        target_paths = (TOKENS_REL_PATH, f"docs/morpho/components/{name}.html", f"docs/morpho/components/{name}.md", DESIGN_MD_REL_PATH, DESIGN_HTML_REL_PATH, REGISTRY_REL_PATH)
        for rel in target_paths:
            target = project_path(workdir, rel)
            if not target.is_file():
                finding = _make_finding(1, rule_id="D29", location=rel, expected="existing staged-update preimage", observed="file not found", remedy="Restore the missing artifact before staging a matrix update.", artifact=rel)
                return {"status": "blocked", "changedPaths": [], "findings": [finding], "checks": [_make_check("D29", "static", "failed", rel, "Missing staged-update preimage.")], "affectedConsumers": [], "unresolved": [f"missing-staged-preimage:{rel}"]}
            staged_preimages[rel] = sha256_bytes(target.read_bytes())

    try:
        registry = load_registry(workdir)
    except (FileNotFoundError, ValueError) as exc:
        finding = _make_finding(
            1,
            rule_id="D28",
            location=REGISTRY_REL_PATH,
            expected="existing valid registry.json",
            observed=str(exc),
            remedy="Initialize a design system before managing components.",
            artifact=REGISTRY_REL_PATH,
        )
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [finding],
            "checks": [_make_check("D28", "static", "failed", REGISTRY_REL_PATH, str(exc))],
            "affectedConsumers": [],
            "unresolved": [finding["id"]],
        }

    tokens_path = project_path(workdir, TOKENS_REL_PATH)
    if not tokens_path.is_file():
        finding = _make_finding(
            1,
            rule_id="D24",
            location=TOKENS_REL_PATH,
            expected="existing design-tokens.json",
            observed="design-tokens.json not found",
            remedy="Create design-tokens.json before registering components.",
            artifact=TOKENS_REL_PATH,
        )
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [finding],
            "checks": [_make_check("D24", "static", "failed", TOKENS_REL_PATH, "Missing design-tokens.json.")],
            "affectedConsumers": [],
            "unresolved": [finding["id"]],
        }

    tokens = load_tokens(tokens_path)
    updated_tokens = copy.deepcopy(tokens)
    exts = updated_tokens.setdefault("$extensions", {})
    meta = exts.setdefault(METADATA_EXTENSION_KEY, {})
    ns = str(meta.get("namespace") or "ds")
    system_name = str(meta.get("name") or "Design System")
    sys_rev = int(registry.get("systemRevision", 1))

    norm_spec = {
        "summary": str(spec.get("summary") or f"Token-bound {name} component showcase."),
        "environment": spec.get("environment"),
        "sizes": [str(s).strip() for s in spec["sizes"]],
        "variants": [str(v).strip() for v in spec["variants"]],
        "states": [str(s).strip() for s in spec["states"]],
        "themes": list(spec.get("themes", ["light", "dark"])),
    }

    # Mint new owned Tier 3 tokens and prune ONLY owned obsolete tokens for this component
    comp_tier = updated_tokens.setdefault("component", {})
    existing_comp_group = (
        copy.deepcopy(comp_tier.get(name, {}))
        if isinstance(comp_tier.get(name), dict)
        else {}
    )
    comp_specs_meta = meta.setdefault("componentSpecs", {})
    prev_spec_meta = comp_specs_meta.get(name, {}) if isinstance(comp_specs_meta.get(name), dict) else {}
    prev_owned = set(prev_spec_meta.get("ownedTokens", []))

    new_owned = _build_owned_component_tokens(
        updated_tokens,
        ns=ns,
        name=name,
        sizes=norm_spec["sizes"],
        variants=norm_spec["variants"],
        states=norm_spec["states"],
    )

    merged_comp_group: dict[str, Any] = {}
    for key, val in existing_comp_group.items():
        if key.startswith("$"):
            merged_comp_group[key] = val
            continue
        is_focus_token = "focus-visible" in key
        is_marked_owned = (
            isinstance(val, dict)
            and isinstance(val.get("$extensions"), dict)
            and isinstance(val["$extensions"].get(OWNER_EXTENSION_KEY), dict)
            and val["$extensions"][OWNER_EXTENSION_KEY].get("component") == name
            and bool(val["$extensions"][OWNER_EXTENSION_KEY].get("managed"))
        )
        was_owned = key in prev_owned or is_marked_owned
        if not was_owned:
            # Unrelated / hand-authored token: preserve untouched
            merged_comp_group[key] = val
        elif is_focus_token:
            # Always keep focus-visible tokens intact
            merged_comp_group[key] = val
        # Otherwise, owned obsolete tokens not in new_owned are pruned

    # Overlay freshly minted owned tokens
    for key, val in new_owned.items():
        merged_comp_group[key] = val

    comp_tier[name] = merged_comp_group

    components_list = meta.get("components")
    if not isinstance(components_list, list):
        components_list = []
    if name not in components_list:
        components_list.append(name)
    meta["components"] = components_list

    comp_specs_meta[name] = {
        "sizes": norm_spec["sizes"],
        "variants": norm_spec["variants"],
        "states": norm_spec["states"],
        "themes": norm_spec["themes"],
        "environment": norm_spec["environment"],
        "ownedTokens": sorted(new_owned.keys()),
    }

    # Validate updated tokens BEFORE persisting
    token_findings = validate_tokens(updated_tokens)
    token_defects = [f for f in token_findings if f.get("classification") == "defect"]
    if token_defects:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": token_defects,
            "checks": [
                _make_check(
                    "D11",
                    "static",
                    "failed",
                    TOKENS_REL_PATH,
                    f"Updated component tokens failed validation ({len(token_defects)} defect(s)).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in token_defects],
        }

    tokens_bytes = (json.dumps(updated_tokens, indent=2) + "\n").encode("utf-8")
    tokens_hash = sha256_bytes(tokens_bytes)
    tokens_css = compile_css_variables(updated_tokens)

    # Render component HTML and enforce owned-region markers if updating existing file
    comp_html_rel = f"docs/morpho/components/{name}.html"
    comp_md_rel = f"docs/morpho/components/{name}.md"
    comp_html_path = project_path(workdir, comp_html_rel)

    matrix_summary = (
        f"{norm_spec['summary']} "
        f"(Sizes: {', '.join(norm_spec['sizes'])}; "
        f"Variants: {', '.join(norm_spec['variants'])}; "
        f"States: {', '.join(norm_spec['states'])}; "
        f"Themes: {', '.join(norm_spec['themes'])})"
    )
    rendered_comp_html = render_document(
        "component",
        {
            "title": _humanize_slug(name),
            "headerTitle": system_name,
            "systemName": system_name,
            "summary": matrix_summary,
            "environment": norm_spec["environment"],
            "systemRevision": sys_rev,
            "tokenHash": tokens_hash,
            "tokensCss": tokens_css,
        },
        authored_html=authored_html,
    )
    rendered_comp_bytes = rendered_comp_html.encode("utf-8")

    expected_comp_sha: str | None = None
    if comp_html_path.is_file():
        existing_comp_bytes = comp_html_path.read_bytes()
        expected_comp_sha = sha256_bytes(existing_comp_bytes)
        try:
            if matrix_edit is not None:
                if expected_comp_sha != matrix_edit["expectedSha256"].lower():
                    raise ValueError("Component preimage hash differs from the staged matrix edit; reload before retrying.")
                existing_text = existing_comp_bytes.decode("utf-8")
                markers = (matrix_edit["startMarker"], matrix_edit["endMarker"])
                matrix_start, matrix_end = extract_owned_region(existing_text, markers)
                for owned in (OWNED_TOKENS_MARKERS, OWNED_SECTIONS_MARKERS):
                    owned_start, owned_end = extract_owned_region(existing_text, owned)
                    if matrix_start < owned_end and matrix_end > owned_start:
                        raise ValueError("Matrix region overlaps an engine-owned region.")
            final_comp_bytes = _apply_owned_regions(existing_comp_bytes, rendered_comp_bytes)
            if matrix_edit is not None:
                final_comp_bytes = replace_owned_region(final_comp_bytes, matrix_edit["content"].encode("utf-8"), markers)
                # Replacement is untrusted until the assembled artifact has unique,
                # ordered, non-overlapping engine and authored region markers.
                final_text = final_comp_bytes.decode("utf-8")
                regions = [extract_owned_region(final_text, pair) for pair in (OWNED_TOKENS_MARKERS, OWNED_SECTIONS_MARKERS, markers)]
                for i, (start, end) in enumerate(regions):
                    for other_start, other_end in regions[i + 1:]:
                        if start < other_end and end > other_start:
                            raise ValueError("Final ownership regions overlap.")
        except (ValueError, UnicodeDecodeError) as exc:
            finding = _make_finding(
                1,
                rule_id="P05",
                location=comp_html_rel,
                expected="matching component preimage and unique, non-overlapping owned and staged matrix markers",
                observed=str(exc),
                remedy="Reload the artifact and verify the staged hash and exact markers before retrying.",
                artifact=comp_html_rel,
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [finding],
                "checks": [_make_check("P05", "static", "failed", comp_html_rel, str(exc))],
                "affectedConsumers": [],
                "unresolved": [f"invalid-owner-markers:{comp_html_rel}"],
            }
    else:
        if matrix_edit is not None:
            finding = _make_finding(1, rule_id="P05", location=comp_html_rel, expected="existing component artifact for staged matrix update", observed="file not found", remedy="Create the component first.", artifact=comp_html_rel)
            return {"status": "blocked", "changedPaths": [], "findings": [finding], "checks": [_make_check("P05", "static", "failed", comp_html_rel, "Existing component not found.")], "affectedConsumers": [], "unresolved": ["missing-component-for-matrix"]}
        final_comp_bytes = rendered_comp_bytes

    final_comp_sha = sha256_bytes(final_comp_bytes)
    comp_md_bytes = _render_component_md(
        name, norm_spec, system_name, sys_rev, merged_comp_group
    ).encode("utf-8")

    # Regenerate Section 10 of DESIGN.md and DESIGN.html (via owned regions if existing)
    design_md_bytes = render_design_md(updated_tokens, registry).encode("utf-8")
    design_md_sha = sha256_bytes(design_md_bytes)

    rendered_design_html = render_document(
        "design",
        {
            "title": system_name,
            "namespace": ns,
            "version": str(meta.get("version") or "1.0.0"),
            "description": str(meta.get("description") or ""),
            "systemRevision": sys_rev,
            "systemState": registry.get("systemState", "complete"),
            "tokenHash": tokens_hash,
            "tokensCss": tokens_css,
            "tokens": updated_tokens,
            "layers": registry.get("layers", {}),
            "artifacts": registry.get("artifacts", {}),
        },
    )
    rendered_design_bytes = rendered_design_html.encode("utf-8")

    design_html_path = project_path(workdir, DESIGN_HTML_REL_PATH)
    expected_design_sha: str | None = None
    if design_html_path.is_file():
        existing_design_bytes = design_html_path.read_bytes()
        expected_design_sha = sha256_bytes(existing_design_bytes)
        try:
            final_design_bytes = _apply_owned_regions(existing_design_bytes, rendered_design_bytes)
        except ValueError as exc:
            finding = _make_finding(
                1,
                rule_id="P05",
                location=DESIGN_HTML_REL_PATH,
                expected="valid unique owned-region markers in DESIGN.html",
                observed=str(exc),
                remedy="Restore exact owned-region markers in DESIGN.html before updating.",
                artifact=DESIGN_HTML_REL_PATH,
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [finding],
                "checks": [_make_check("P05", "static", "failed", DESIGN_HTML_REL_PATH, str(exc))],
                "affectedConsumers": [],
                "unresolved": [f"invalid-owner-markers:{DESIGN_HTML_REL_PATH}"],
            }
    else:
        final_design_bytes = rendered_design_bytes

    final_design_sha = sha256_bytes(final_design_bytes)

    # Update registry records
    updated_registry = copy.deepcopy(registry)
    if "tokens:design-tokens" in updated_registry.get("artifacts", {}):
        updated_registry["artifacts"]["tokens:design-tokens"]["sha256"] = tokens_hash
    if "design-doc:design-md" in updated_registry.get("artifacts", {}):
        updated_registry["artifacts"]["design-doc:design-md"]["sha256"] = design_md_sha
    if "design-viewer:design-html" in updated_registry.get("artifacts", {}):
        updated_registry["artifacts"]["design-viewer:design-html"]["sha256"] = final_design_sha

    active_layers = [
        slug
        for slug, state in updated_registry.get("layers", {}).items()
        if isinstance(state, dict) and state.get("status") == "current"
    ]
    comp_artifact: ArtifactRecord = {
        "id": f"component:{name}",
        "kind": "component",
        "path": comp_html_rel,
        "sha256": final_comp_sha,
        "environment": norm_spec["environment"],
        "layers": active_layers,
        "dependencies": ["tokens:design-tokens"],
        "systemRevision": sys_rev,
        "verification": "current",
    }
    updated_registry = register_artifact(updated_registry, comp_artifact, is_consumer=False)
    reg_bytes = (json.dumps(updated_registry, indent=2) + "\n").encode("utf-8")

    pending: list[PendingWrite] = [
        {
            "path": TOKENS_REL_PATH,
            "content": tokens_bytes,
            "expectedSha256": staged_preimages.get(TOKENS_REL_PATH),
            "ownerMarkers": None,
        },
        {
            "path": comp_html_rel,
            "content": final_comp_bytes,
            "expectedSha256": staged_preimages.get(comp_html_rel, expected_comp_sha),
            "ownerMarkers": None,
        },
        {
            "path": comp_md_rel,
            "content": comp_md_bytes,
            "expectedSha256": staged_preimages.get(comp_md_rel),
            "ownerMarkers": None,
        },
        {
            "path": DESIGN_MD_REL_PATH,
            "content": design_md_bytes,
            "expectedSha256": staged_preimages.get(DESIGN_MD_REL_PATH),
            "ownerMarkers": None,
        },
        {
            "path": DESIGN_HTML_REL_PATH,
            "content": final_design_bytes,
            "expectedSha256": staged_preimages.get(DESIGN_HTML_REL_PATH, expected_design_sha),
            "ownerMarkers": None,
        },
        {
            "path": REGISTRY_REL_PATH,
            "content": reg_bytes,
            "expectedSha256": staged_preimages.get(REGISTRY_REL_PATH),
            "ownerMarkers": None,
        },
    ]

    tx_result = commit_writes(workdir, pending)
    if tx_result["status"] != "applied":
        return tx_result

    checks: list[CheckRecord] = [
        _make_check(
            "D11",
            "static",
            "passed",
            TOKENS_REL_PATH,
            f"Tier 3 tokens for component '{name}' validated against semantic tier only.",
        ),
        _make_check(
            "D26",
            "static",
            "unverified",
            comp_html_rel,
            f"Component spec declares {len(norm_spec['sizes'])} sizes, {len(norm_spec['variants'])} variants and {len(norm_spec['states'])} states; authored specimen coverage requires inspection.",
        ),
        _make_check(
            "D28",
            "static",
            "passed",
            REGISTRY_REL_PATH,
            f"Registered component:{name} and synchronized Section 10 of DESIGN.md and DESIGN.html.",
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
