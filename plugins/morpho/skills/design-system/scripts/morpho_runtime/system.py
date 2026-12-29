"""Design system creation with foundation gates, selected-layer closure, and atomic persistence."""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

from .color import (
    evaluate_contrast_pair,
    generate_harmony_seeds,
    generate_palette_scales,
    parse_color,
)
from .contracts import (
    ArtifactRecord,
    CheckRecord,
    Finding,
    OperationResult,
    PendingWrite,
    project_path,
    validate_record,
)
from .registry import (
    REGISTRY_REL_PATH,
    affected_consumers,
    default_registry,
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
from .tokens import (
    METADATA_EXTENSION_KEY,
    MODES_EXTENSION_KEY,
    compile_css_variables,
    migrate_metadata,
    resolve_token,
    validate_tokens,
)
from .transaction import commit_writes, extract_owned_region, replace_owned_region

_ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"
_LAYERS_PATH = _ASSETS_DIR / "layers.json"

TOKENS_REL_PATH = "docs/morpho/submissions/design-tokens.json"
DESIGN_MD_REL_PATH = "docs/morpho/submissions/DESIGN.md"
DESIGN_HTML_REL_PATH = "docs/morpho/submissions/DESIGN.html"

_HEX_SEED_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
_NAMESPACE_RE = re.compile(r"^[a-z][a-z0-9]*$")


def _load_layers_spec() -> dict[str, Any]:
    return json.loads(_LAYERS_PATH.read_text(encoding="utf-8"))


def _make_finding(
    idx: int,
    *,
    rule_id: str,
    location: str,
    expected: str,
    observed: str,
    remedy: str,
    layer: str | None = None,
) -> Finding:
    return {
        "id": f"SYS-{idx:03d}",
        "ruleId": rule_id,
        "authority": "plugin-policy",
        "artifact": None,
        "layer": layer,
        "severity": "high",
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Call create_design_system() with config field {location}"],
        "verification": "failed",
        "classification": "defect",
        "evidence": [
            {
                "path": "<config>",
                "location": location,
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }


def _make_check(rule_id: str, status: str, path: str, detail: str) -> CheckRecord:
    return {
        "ruleId": rule_id,
        "method": "static",
        "status": status,  # type: ignore[typeddict-item]
        "evidence": [{"path": path, "location": "$", "detail": detail}],
    }


def _pick_step_for_philosophy(philosophy: str, role: str, mode: str) -> str:
    if philosophy == "Tonal Palette":
        mapping = {
            ("canvas", "light"): "99", ("canvas", "dark"): "10",
            ("surface", "light"): "95", ("surface", "dark"): "20",
            ("surface_elevated", "light"): "90", ("surface_elevated", "dark"): "30",
            ("text_primary", "light"): "10", ("text_primary", "dark"): "99",
            ("text_muted", "light"): "20", ("text_muted", "dark"): "95",
            ("action_default", "light"): "40", ("action_default", "dark"): "90",
            ("action_hover", "light"): "30", ("action_hover", "dark"): "95",
            ("action_active", "light"): "20", ("action_active", "dark"): "80",
            ("on_action", "light"): "100", ("on_action", "dark"): "10",
            ("border_subtle", "light"): "70", ("border_subtle", "dark"): "40",
            ("border_focus", "light"): "30", ("border_focus", "dark"): "80",
            ("disabled_bg", "light"): "90", ("disabled_bg", "dark"): "20",
            ("disabled_fg", "light"): "40", ("disabled_fg", "dark"): "70",
        }
        return mapping[(role, mode)]
    if philosophy == "Carbon (IBM)":
        mapping = {
            ("canvas", "light"): "white", ("canvas", "dark"): "100",
            ("surface", "light"): "10", ("surface", "dark"): "90",
            ("surface_elevated", "light"): "20", ("surface_elevated", "dark"): "80",
            ("text_primary", "light"): "100", ("text_primary", "dark"): "white",
            ("text_muted", "light"): "90", ("text_muted", "dark"): "10",
            ("action_default", "light"): "70", ("action_default", "dark"): "20",
            ("action_hover", "light"): "80", ("action_hover", "dark"): "10",
            ("action_active", "light"): "90", ("action_active", "dark"): "30",
            ("on_action", "light"): "white", ("on_action", "dark"): "100",
            ("border_subtle", "light"): "40", ("border_subtle", "dark"): "70",
            ("border_focus", "light"): "80", ("border_focus", "dark"): "30",
            ("disabled_bg", "light"): "20", ("disabled_bg", "dark"): "90",
            ("disabled_fg", "light"): "70", ("disabled_fg", "dark"): "40",
        }
        return mapping[(role, mode)]
    # Radix Colors
    mapping = {
        ("canvas", "light"): "1", ("canvas", "dark"): "dark-1",
        ("surface", "light"): "2", ("surface", "dark"): "dark-2",
        ("surface_elevated", "light"): "3", ("surface_elevated", "dark"): "dark-3",
        ("text_primary", "light"): "12", ("text_primary", "dark"): "dark-12",
        ("text_muted", "light"): "12", ("text_muted", "dark"): "dark-12",
        ("action_default", "light"): "11", ("action_default", "dark"): "dark-11",
        ("action_hover", "light"): "12", ("action_hover", "dark"): "dark-12",
        ("action_active", "light"): "10", ("action_active", "dark"): "dark-10",
        ("on_action", "light"): "1", ("on_action", "dark"): "dark-1",
        ("border_subtle", "light"): "6", ("border_subtle", "dark"): "dark-6",
        ("border_focus", "light"): "8", ("border_focus", "dark"): "dark-9",
        ("disabled_bg", "light"): "3", ("disabled_bg", "dark"): "dark-3",
        ("disabled_fg", "light"): "11", ("disabled_fg", "dark"): "dark-11",
    }
    return mapping[(role, mode)]


def _validate_foundation_gates(
    config: dict[str, Any],
    layers_spec: dict[str, Any],
) -> tuple[dict[str, str], list[Finding], list[str]]:
    gates_spec = layers_spec.get("foundationGates", {})
    resolved: dict[str, str] = {}
    findings: list[Finding] = []
    unresolved: list[str] = []

    for gate_key, gate_def in gates_spec.items():
        legacy_key = gate_def.get("legacyKey")
        allowed = gate_def.get("allowedValues", [])
        rule_id = gate_def.get("ruleId", "D01")
        raw_val = config.get(gate_key)
        if raw_val is None and legacy_key:
            raw_val = config.get(legacy_key)
        if not isinstance(raw_val, str) or raw_val not in allowed:
            unresolved.append(f"invalid-foundation-gate:{gate_key}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id=rule_id,
                    location=f"$.{gate_key}",
                    expected=f"one of {allowed}",
                    observed=repr(raw_val),
                    remedy=f"Provide a valid '{gate_key}' foundation parameter.",
                    layer="identity-and-philosophy",
                )
            )
        else:
            resolved[gate_key] = raw_val

    seed_raw = config.get("seedColor")
    if seed_raw is None:
        seed_raw = config.get("primarySeedHex")
    if seed_raw is None:
        seed_raw = config.get("primarySeed")

    if not isinstance(seed_raw, str) or not _HEX_SEED_RE.match(seed_raw.strip()):
        unresolved.append("invalid-foundation-gate:seedColor")
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D05",
                location="$.seedColor",
                expected="6-digit or 3-digit hex color string (e.g. '#3b82f6')",
                observed=repr(seed_raw),
                remedy="Provide a valid primary seed hex color in config['seedColor'].",
                layer="identity-and-philosophy",
            )
        )
    else:
        resolved["seedColor"] = parse_color(seed_raw.strip())["hex"]

    return resolved, findings, unresolved


def _is_optional_layer_omitted(config: dict[str, Any], slug: str) -> bool:
    omitted_list = config.get("omittedLayers")
    if isinstance(omitted_list, list):
        norm = {str(x).strip().lower() for x in omitted_list}
        if slug in norm:
            return True
        if slug == "elevation-and-shadows" and ("elevation" in norm or "elevationandshadows" in norm):
            return True
        if slug == "motion-and-animation" and ("motion" in norm or "motionandanimation" in norm):
            return True

    opt_cfg = config.get("optionalLayers")
    if isinstance(opt_cfg, dict):
        if slug == "elevation-and-shadows":
            for key in ("elevationAndShadows", "elevation-and-shadows", "elevation"):
                if key in opt_cfg:
                    return not bool(opt_cfg[key])
        if slug == "motion-and-animation":
            for key in ("motionAndAnimation", "motion-and-animation", "motion"):
                if key in opt_cfg:
                    return not bool(opt_cfg[key])
    return False


def _resolve_requested_layers(
    layers: list[str] | None,
    config: dict[str, Any],
    layers_spec: dict[str, Any],
) -> tuple[dict[str, str], list[Finding], list[str]]:
    """Compute per-layer statuses ('current' | 'omitted' | 'missing') with exact prerequisite closure."""
    layer_defs = layers_spec.get("layers", [])
    by_slug: dict[str, dict[str, Any]] = {item["slug"]: item for item in layer_defs}
    alias_to_slug: dict[str, str] = {}
    for item in layer_defs:
        slug = item["slug"]
        alias_to_slug[slug] = slug
        cat = item.get("category")
        if isinstance(cat, str) and cat:
            alias_to_slug[cat] = slug

    findings: list[Finding] = []
    unresolved: list[str] = []

    if layers is None:
        statuses: dict[str, str] = {}
        for item in layer_defs:
            slug = item["slug"]
            if not item.get("required", True) and _is_optional_layer_omitted(config, slug):
                statuses[slug] = "omitted"
            else:
                statuses[slug] = "current"
        return statuses, findings, unresolved

    if not isinstance(layers, list) or not layers:
        unresolved.append("empty-layer-selection")
        findings.append(
            _make_finding(
                1,
                rule_id="D13",
                location="$.layers",
                expected="non-empty list of valid layer slugs/categories or None",
                observed=repr(layers),
                remedy="Pass layers=None for full creation or a non-empty list of valid layer names.",
            )
        )
        return {}, findings, unresolved

    requested_slugs: set[str] = set()
    for raw in layers:
        key = str(raw).strip().lower()
        if key not in alias_to_slug:
            unresolved.append(f"unknown-layer:{raw}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D13",
                    location="$.layers",
                    expected=f"one of {sorted(alias_to_slug.keys())}",
                    observed=repr(raw),
                    remedy="Use canonical layer slugs or category names from layers.json.",
                )
            )
        else:
            requested_slugs.add(alias_to_slug[key])

    if unresolved:
        return {}, findings, unresolved

    # Exact prerequisite closure via dependsOn
    active_slugs: set[str] = set()
    stack = list(requested_slugs)
    while stack:
        curr = stack.pop()
        if curr in active_slugs:
            continue
        active_slugs.add(curr)
        for dep in by_slug[curr].get("dependsOn", []):
            if dep in by_slug and dep not in active_slugs:
                stack.append(dep)

    statuses = {}
    for item in layer_defs:
        slug = item["slug"]
        if slug in active_slugs:
            statuses[slug] = "current"
        elif not item.get("required", True) and _is_optional_layer_omitted(config, slug):
            statuses[slug] = "omitted"
        else:
            statuses[slug] = "missing"
    return statuses, findings, unresolved


def _build_color_tokens(
    ns: str,
    seed_hex: str,
    harmony: str,
    philosophy: str,
    color_std: str,
) -> tuple[dict[str, Any], dict[str, Any]]:
    seeds = generate_harmony_seeds(seed_hex, harmony)
    scales = generate_palette_scales(seeds, philosophy, color_std)

    prim_colors: dict[str, Any] = {"$type": "color"}
    for role_name, steps in scales.items():
        for step_key, tok_obj in steps.items():
            prim_colors[f"{ns}-color-{role_name}-{step_key}"] = tok_obj

    def _sem_color(role_group: str, role_key: str, desc: str) -> dict[str, Any]:
        l_step = _pick_step_for_philosophy(philosophy, role_key, "light")
        d_step = _pick_step_for_philosophy(philosophy, role_key, "dark")
        l_ref = f"{{primitive.color.{ns}-color-{role_group}-{l_step}}}"
        d_ref = f"{{primitive.color.{ns}-color-{role_group}-{d_step}}}"
        return {
            "$value": l_ref,
            "$description": desc,
            "$extensions": {MODES_EXTENSION_KEY: {"light": l_ref, "dark": d_ref}},
        }

    sem_colors: dict[str, Any] = {
        "$type": "color",
        f"{ns}-color-bg-canvas-default": _sem_color("neutral", "canvas", "Default page canvas background"),
        f"{ns}-color-bg-surface-default": _sem_color("neutral", "surface", "Default elevated surface"),
        f"{ns}-color-bg-surface-elevated": _sem_color("neutral", "surface_elevated", "Elevated interactive surface step"),
        f"{ns}-color-text-primary-default": _sem_color("neutral", "text_primary", "Primary high-contrast text"),
        f"{ns}-color-text-muted-default": _sem_color("neutral", "text_muted", "Secondary/muted readable text"),
        f"{ns}-color-text-on-action-default": _sem_color("neutral", "on_action", "Foreground text on solid action fills"),
        f"{ns}-color-action-primary-default": _sem_color("primary", "action_default", "Primary interactive fill"),
        f"{ns}-color-action-primary-hover": _sem_color("primary", "action_hover", "Primary interactive hover fill"),
        f"{ns}-color-action-primary-active": _sem_color("primary", "action_active", "Primary interactive active fill"),
        f"{ns}-color-action-success-default": _sem_color("success", "action_default", "Success interactive fill"),
        f"{ns}-color-action-success-hover": _sem_color("success", "action_hover", "Success interactive hover fill"),
        f"{ns}-color-action-success-active": _sem_color("success", "action_active", "Success interactive active fill"),
        f"{ns}-color-action-danger-default": _sem_color("danger", "action_default", "Destructive action fill"),
        f"{ns}-color-action-danger-hover": _sem_color("danger", "action_hover", "Destructive interactive hover fill"),
        f"{ns}-color-action-danger-active": _sem_color("danger", "action_active", "Destructive interactive active fill"),
        f"{ns}-color-feedback-success-default": _sem_color("success", "action_default", "Success semantic feedback color"),
        f"{ns}-color-feedback-warning-default": _sem_color("warning", "action_default", "Warning semantic feedback color"),
        f"{ns}-color-feedback-danger-default": _sem_color("danger", "action_default", "Error/danger semantic feedback color"),
        f"{ns}-color-feedback-info-default": _sem_color("info", "action_default", "Informational semantic feedback color"),
        f"{ns}-color-border-subtle-default": _sem_color("neutral", "border_subtle", "Subtle container border"),
        f"{ns}-color-border-focus-default": _sem_color("primary", "border_focus", "Keyboard focus ring color"),
        f"{ns}-color-disabled-bg-default": _sem_color("neutral", "disabled_bg", "Solid disabled background (opacity 1)"),
        f"{ns}-color-disabled-fg-default": _sem_color("neutral", "disabled_fg", "Solid disabled foreground (opacity 1)"),
    }
    return prim_colors, sem_colors


def _build_elevation_tokens(ns: str) -> tuple[dict[str, Any], dict[str, Any]]:
    prim_elev = {
        f"{ns}-elevation-shadow-sm": {
            "$type": "shadow",
            "$value": {
                "color": {"colorSpace": "srgb", "components": [0, 0, 0], "alpha": 0.12, "hex": "#000000"},
                "offsetX": {"value": 0, "unit": "px"},
                "offsetY": {"value": 2, "unit": "px"},
                "blur": {"value": 6, "unit": "px"},
                "spread": {"value": 0, "unit": "px"},
                "inset": False,
            },
            "$description": "Subtle elevation shadow",
        }
    }
    sem_elev = {
        f"{ns}-elevation-surface-raised": {
            "$type": "shadow",
            "$value": f"{{primitive.elevation.{ns}-elevation-shadow-sm}}",
            "$description": "Raised surface elevation",
        }
    }
    return prim_elev, sem_elev


def _build_motion_tokens(ns: str) -> tuple[dict[str, Any], dict[str, Any]]:
    prim_mo = {
        f"{ns}-motion-duration-fast": {
            "$type": "duration",
            "$value": {"value": 150, "unit": "ms"},
            "$description": "Fast micro-interaction duration",
        },
        f"{ns}-motion-easing-standard": {
            "$type": "cubicBezier",
            "$value": [0.2, 0.0, 0.0, 1.0],
            "$description": "Standard easing curve",
        },
    }
    sem_mo = {
        f"{ns}-motion-transition-interactive": {
            "$type": "transition",
            "$value": {
                "duration": f"{{primitive.motion.{ns}-motion-duration-fast}}",
                "delay": {"value": 0, "unit": "ms"},
                "timingFunction": f"{{primitive.motion.{ns}-motion-easing-standard}}",
            },
            "$description": "Standard interactive transition",
        }
    }
    return prim_mo, sem_mo


def _build_tokens_for_layers(
    ns: str,
    gates: dict[str, str],
    config: dict[str, Any],
    layer_statuses: dict[str, str],
    system_state: str,
    dtcg_schema_url: str,
) -> dict[str, Any]:
    a11y = gates["accessibilityProfile"]
    philosophy = gates["palettePhilosophy"]
    harmony = gates["colorHarmony"]
    color_std = gates["primaryColorStandard"]
    seed_hex = gates["seedColor"]
    target_min = 44 if a11y == "WCAG 2.2 AAA" else 24

    primitive: dict[str, Any] = {}
    semantic: dict[str, Any] = {}

    if layer_statuses.get("color-palette") == "current":
        prim_c, sem_c = _build_color_tokens(ns, seed_hex, harmony, philosophy, color_std)
        primitive["color"] = prim_c
        semantic["color"] = sem_c

    if layer_statuses.get("typography") == "current":
        primitive["typography"] = {
            f"{ns}-typography-family-sans": {
                "$type": "fontFamily",
                "$value": ["Inter", "system-ui", "sans-serif"],
                "$description": "Primary sans-serif typeface",
            },
            f"{ns}-typography-size-sm": {
                "$type": "dimension",
                "$value": {"value": 14, "unit": "px"},
                "$description": "Small font size",
            },
            f"{ns}-typography-size-md": {
                "$type": "dimension",
                "$value": {"value": 16, "unit": "px"},
                "$description": "Base body font size",
            },
            f"{ns}-typography-size-lg": {
                "$type": "dimension",
                "$value": {"value": 20, "unit": "px"},
                "$description": "Large font size",
            },
            f"{ns}-typography-weight-regular": {
                "$type": "fontWeight",
                "$value": 400,
                "$description": "Regular weight",
            },
            f"{ns}-typography-weight-semibold": {
                "$type": "fontWeight",
                "$value": 600,
                "$description": "Semibold weight",
            },
            f"{ns}-typography-lineheight-base": {
                "$type": "number",
                "$value": 1.5,
                "$description": "Base line-height ratio",
            },
        }
        semantic["typography"] = {
            f"{ns}-typography-body-md": {
                "$type": "typography",
                "$value": {
                    "fontFamily": f"{{primitive.typography.{ns}-typography-family-sans}}",
                    "fontSize": f"{{primitive.typography.{ns}-typography-size-md}}",
                    "fontWeight": f"{{primitive.typography.{ns}-typography-weight-regular}}",
                    "letterSpacing": {"value": 0, "unit": "px"},
                    "lineHeight": f"{{primitive.typography.{ns}-typography-lineheight-base}}",
                },
                "$description": "Default body typography role",
            }
        }

    if layer_statuses.get("spacing-layout-zindex") == "current":
        primitive["spacing"] = {
            f"{ns}-spacing-1": {"$type": "dimension", "$value": {"value": 4, "unit": "px"}, "$description": "4px spacing step"},
            f"{ns}-spacing-2": {"$type": "dimension", "$value": {"value": 8, "unit": "px"}, "$description": "8px spacing step"},
            f"{ns}-spacing-3": {"$type": "dimension", "$value": {"value": 12, "unit": "px"}, "$description": "12px spacing step"},
            f"{ns}-spacing-4": {"$type": "dimension", "$value": {"value": 16, "unit": "px"}, "$description": "16px spacing step"},
            f"{ns}-spacing-5": {"$type": "dimension", "$value": {"value": 24, "unit": "px"}, "$description": "24px spacing step"},
            f"{ns}-spacing-6": {"$type": "dimension", "$value": {"value": 32, "unit": "px"}, "$description": "32px spacing step"},
            f"{ns}-spacing-8": {"$type": "dimension", "$value": {"value": 48, "unit": "px"}, "$description": "48px spacing step"},
            f"{ns}-spacing-zindex-base": {"$type": "number", "$value": 0, "$description": "Base z-index"},
            f"{ns}-spacing-zindex-modal": {"$type": "number", "$value": 1000, "$description": "Modal z-index"},
        }
        semantic["spacing"] = {
            f"{ns}-spacing-layout-gutter": {
                "$type": "dimension",
                "$value": f"{{primitive.spacing.{ns}-spacing-4}}",
                "$description": "Standard layout gutter",
            }
        }

    if layer_statuses.get("shape-radius-stroke") == "current":
        primitive["shape"] = {
            f"{ns}-shape-radius-sm": {"$type": "dimension", "$value": {"value": 4, "unit": "px"}, "$description": "Small radius"},
            f"{ns}-shape-radius-md": {"$type": "dimension", "$value": {"value": 8, "unit": "px"}, "$description": "Medium radius"},
            f"{ns}-shape-radius-full": {"$type": "dimension", "$value": {"value": 9999, "unit": "px"}, "$description": "Pill radius"},
            f"{ns}-shape-stroke-thin": {"$type": "dimension", "$value": {"value": 1, "unit": "px"}, "$description": "Thin stroke width"},
            f"{ns}-shape-stroke-focus": {"$type": "dimension", "$value": {"value": 2, "unit": "px"}, "$description": "Focus ring width"},
        }
        semantic["shape"] = {
            f"{ns}-shape-control-radius-default": {
                "$type": "dimension",
                "$value": f"{{primitive.shape.{ns}-shape-radius-md}}",
                "$description": "Default control corner radius",
            }
        }

    if layer_statuses.get("elevation-and-shadows") == "current":
        prim_el, sem_el = _build_elevation_tokens(ns)
        primitive["elevation"] = prim_el
        semantic["elevation"] = sem_el

    if layer_statuses.get("motion-and-animation") == "current":
        prim_mo, sem_mo = _build_motion_tokens(ns)
        primitive["motion"] = prim_mo
        semantic["motion"] = sem_mo

    if layer_statuses.get("opacity-and-interaction-state") == "current":
        primitive["opacity"] = {
            f"{ns}-opacity-backdrop-50": {"$type": "number", "$value": 0.5, "$description": "Modal backdrop opacity"},
            f"{ns}-opacity-solid-100": {"$type": "number", "$value": 1.0, "$description": "Full opacity for solid disabled controls"},
        }
        semantic["opacity"] = {
            f"{ns}-opacity-overlay-default": {
                "$type": "number",
                "$value": f"{{primitive.opacity.{ns}-opacity-backdrop-50}}",
                "$description": "Default overlay backdrop opacity",
            }
        }

    if layer_statuses.get("sizing") == "current":
        primitive["sizing"] = {
            f"{ns}-sizing-target-min": {
                "$type": "dimension",
                "$value": {"value": target_min, "unit": "px"},
                "$description": "WCAG 2.2 minimum interactive target size",
            },
            f"{ns}-sizing-control-sm": {
                "$type": "dimension",
                "$value": {"value": max(target_min, 32), "unit": "px"},
                "$description": "Small control height",
            },
            f"{ns}-sizing-control-md": {
                "$type": "dimension",
                "$value": {"value": max(target_min, 40), "unit": "px"},
                "$description": "Medium control height",
            },
            f"{ns}-sizing-control-lg": {
                "$type": "dimension",
                "$value": {"value": max(target_min, 48), "unit": "px"},
                "$description": "Large control height",
            },
        }
        semantic["sizing"] = {
            f"{ns}-sizing-control-height-sm": {
                "$type": "dimension",
                "$value": f"{{primitive.sizing.{ns}-sizing-control-sm}}",
                "$description": "Small interactive control height",
            },
            f"{ns}-sizing-control-height-md": {
                "$type": "dimension",
                "$value": f"{{primitive.sizing.{ns}-sizing-control-md}}",
                "$description": "Medium interactive control height",
            },
            f"{ns}-sizing-control-height-lg": {
                "$type": "dimension",
                "$value": f"{{primitive.sizing.{ns}-sizing-control-lg}}",
                "$description": "Large interactive control height",
            },
        }

    name = str(config.get("name") or "Design System")
    metadata = {
        "name": name,
        "namespace": ns,
        "version": str(config.get("version") or "1.0.0"),
        "description": str(config.get("description") or f"{name} accessible design system."),
        "accessibilityProfile": a11y,
        "accessibilityLevel": a11y,
        "palettePhilosophy": philosophy,
        "colorPalettePhilosophy": philosophy,
        "colorHarmony": harmony,
        "colorHarmonyScheme": harmony,
        "primaryColorStandard": color_std,
        "colorStandard": color_std,
        "seedColor": seed_hex,
        "seedOklch": parse_color(seed_hex)["oklch"],
        "themes": ["light", "dark"],
        "optionalLayers": {
            "elevationAndShadows": layer_statuses.get("elevation-and-shadows") == "current",
            "motionAndAnimation": layer_statuses.get("motion-and-animation") == "current",
        },
        "systemRevision": 1,
        "systemState": system_state,
        "components": [],
        "componentSpecs": {},
    }

    return {
        "$schema": dtcg_schema_url,
        "$extensions": {METADATA_EXTENSION_KEY: metadata},
        "primitive": primitive,
        "semantic": semantic,
        "component": {},
    }


def create_design_system(
    workdir: Path,
    config: dict[str, Any],
    layers: list[str] | None = None,
) -> OperationResult:
    """Create a complete or selected-layer W3C DTCG 2025.10 design system atomically."""
    workdir = Path(workdir)
    layers_spec = _load_layers_spec()

    # 1. Enforce mandatory foundation gates before touching the filesystem
    gates, gate_findings, gate_unresolved = _validate_foundation_gates(config, layers_spec)
    if gate_unresolved:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": gate_findings,
            "checks": [
                _make_check(
                    "D01",
                    "failed",
                    "<config>",
                    f"Foundation gate validation failed ({len(gate_unresolved)} issue(s)).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": gate_unresolved,
        }

    ns_raw = str(config.get("namespace") or "ds").strip().lower()
    if not _NAMESPACE_RE.match(ns_raw):
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [
                _make_finding(
                    1,
                    rule_id="D09",
                    location="$.namespace",
                    expected="lowercase alphanumeric namespace starting with a letter",
                    observed=repr(ns_raw),
                    remedy="Use a lowercase alphanumeric token namespace such as 'ds' or 'aur'.",
                )
            ],
            "checks": [_make_check("D09", "failed", "<config>", "Invalid token namespace.")],
            "affectedConsumers": [],
            "unresolved": ["invalid-namespace"],
        }

    # 2. Resolve layer selection and exact prerequisite closure
    layer_statuses, layer_findings, layer_unresolved = _resolve_requested_layers(
        layers, config, layers_spec
    )
    if layer_unresolved:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": layer_findings,
            "checks": [_make_check("D13", "failed", "<config>", "Invalid layer selection.")],
            "affectedConsumers": [],
            "unresolved": layer_unresolved,
        }

    mandatory_slugs = [
        item["slug"] for item in layers_spec.get("layers", []) if item.get("required", True)
    ]
    optional_slugs = [
        item["slug"] for item in layers_spec.get("layers", []) if not item.get("required", True)
    ]
    all_mandatory_current = all(layer_statuses.get(s) == "current" for s in mandatory_slugs)
    all_optional_resolved = all(
        layer_statuses.get(s) in ("current", "omitted") for s in optional_slugs
    )
    system_state = "complete" if (all_mandatory_current and all_optional_resolved) else "partial"

    # 3. Build DTCG 2025.10 tokens and validate BEFORE persisting
    tokens = _build_tokens_for_layers(
        ns=ns_raw,
        gates=gates,
        config=config,
        layer_statuses=layer_statuses,
        system_state=system_state,
        dtcg_schema_url=str(
            layers_spec.get("dtcgSchema", "https://www.designtokens.org/schemas/2025.10/format.json")
        ),
    )

    token_findings = validate_tokens(tokens)
    defect_findings = [f for f in token_findings if f.get("classification") == "defect"]
    if defect_findings:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": defect_findings,
            "checks": [
                _make_check(
                    "D06",
                    "failed",
                    TOKENS_REL_PATH,
                    f"Generated tokens failed validation ({len(defect_findings)} defect(s)).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in defect_findings],
        }

    # 4. Initialize registry at systemRevision = 1
    registry = default_registry(system_state=system_state)
    registry["systemRevision"] = 1
    for slug, status in layer_statuses.items():
        if slug in registry["layers"]:
            registry["layers"][slug]["status"] = status
            registry["layers"][slug]["revision"] = 1 if status in ("current", "omitted") else 0

    # 5. Serialize deliverables and compute content hashes
    tokens_bytes = (json.dumps(tokens, indent=2) + "\n").encode("utf-8")
    tokens_hash = sha256_bytes(tokens_bytes)

    md_text = render_design_md(tokens, registry)
    md_bytes = md_text.encode("utf-8")
    md_hash = sha256_bytes(md_bytes)

    meta = tokens["$extensions"][METADATA_EXTENSION_KEY]
    html_text = render_document(
        "design",
        {
            "title": meta["name"],
            "namespace": ns_raw,
            "version": meta["version"],
            "description": meta["description"],
            "systemRevision": 1,
            "systemState": system_state,
            "tokenHash": tokens_hash,
            "tokensCss": compile_css_variables(tokens),
            "tokens": tokens,
            "layers": registry["layers"],
            "artifacts": registry.get("artifacts", {}),
        },
    )
    html_bytes = html_text.encode("utf-8")
    html_hash = sha256_bytes(html_bytes)

    active_layer_slugs = [
        item["slug"]
        for item in layers_spec.get("layers", [])
        if layer_statuses.get(item["slug"]) == "current"
    ]
    token_layer_slugs = [
        item["slug"]
        for item in layers_spec.get("layers", [])
        if item.get("mintsTokens") and layer_statuses.get(item["slug"]) == "current"
    ]

    artifacts: list[ArtifactRecord] = [
        {
            "id": "tokens:design-tokens",
            "kind": "tokens",
            "path": TOKENS_REL_PATH,
            "sha256": tokens_hash,
            "environment": None,
            "layers": token_layer_slugs,
            "dependencies": [],
            "systemRevision": 1,
            "verification": "current",
        },
        {
            "id": "design-doc:design-md",
            "kind": "design-doc",
            "path": DESIGN_MD_REL_PATH,
            "sha256": md_hash,
            "environment": None,
            "layers": active_layer_slugs,
            "dependencies": ["tokens:design-tokens"],
            "systemRevision": 1,
            "verification": "current",
        },
        {
            "id": "design-viewer:design-html",
            "kind": "design-viewer",
            "path": DESIGN_HTML_REL_PATH,
            "sha256": html_hash,
            "environment": None,
            "layers": active_layer_slugs,
            "dependencies": ["tokens:design-tokens", "design-doc:design-md"],
            "systemRevision": 1,
            "verification": "current",
        },
    ]
    for art in artifacts:
        registry = register_artifact(registry, art, is_consumer=False)

    reg_findings = validate_record("registry", registry)
    if reg_findings:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": reg_findings,
            "checks": [
                _make_check("D24", "failed", REGISTRY_REL_PATH, "Generated registry failed validation.")
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in reg_findings],
        }

    registry_bytes = (json.dumps(registry, indent=2) + "\n").encode("utf-8")

    # 6. Persist atomically via commit_writes()
    writes: list[PendingWrite] = [
        {
            "path": TOKENS_REL_PATH,
            "content": tokens_bytes,
            "expectedSha256": None,
            "ownerMarkers": None,
        },
        {
            "path": DESIGN_MD_REL_PATH,
            "content": md_bytes,
            "expectedSha256": None,
            "ownerMarkers": None,
        },
        {
            "path": DESIGN_HTML_REL_PATH,
            "content": html_bytes,
            "expectedSha256": None,
            "ownerMarkers": None,
        },
        {
            "path": REGISTRY_REL_PATH,
            "content": registry_bytes,
            "expectedSha256": None,
            "ownerMarkers": None,
        },
    ]
    commit_result = commit_writes(workdir, writes)
    if commit_result["status"] != "applied":
        return commit_result

    return {
        "status": "applied",
        "changedPaths": commit_result["changedPaths"],
        "findings": token_findings,
        "checks": [
            _make_check("D01", "passed", TOKENS_REL_PATH, "Foundation gates validated."),
            _make_check("D06", "passed", TOKENS_REL_PATH, "DTCG 2025.10 token tree validated."),
            *commit_result["checks"],
        ],
        "affectedConsumers": [],
        "unresolved": [],
    }


def _resolve_update_scope(
    layers: list[str] | None,
    layers_spec: dict[str, Any],
) -> tuple[set[str], list[Finding], list[str]]:
    """Resolve `layers` into canonical layer slugs for surgical updates, or all slugs for global."""
    layer_defs = layers_spec.get("layers", [])
    all_slugs = {item["slug"] for item in layer_defs}
    if layers is None:
        return all_slugs, [], []

    if not isinstance(layers, list) or not layers:
        return (
            set(),
            [
                _make_finding(
                    1,
                    rule_id="D13",
                    location="$.layers",
                    expected="non-empty list of valid layer slugs/categories or None",
                    observed=repr(layers),
                    remedy="Pass layers=None for global updates or a non-empty list of valid layer names.",
                )
            ],
            ["empty-layer-selection"],
        )

    alias_to_slug: dict[str, str] = {}
    for item in layer_defs:
        slug = item["slug"]
        alias_to_slug[slug] = slug
        cat = item.get("category")
        if isinstance(cat, str) and cat:
            alias_to_slug[cat] = slug

    scoped: set[str] = set()
    findings: list[Finding] = []
    unresolved: list[str] = []
    for raw in layers:
        key = str(raw).strip().lower()
        if key not in alias_to_slug:
            unresolved.append(f"unknown-layer:{raw}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D13",
                    location="$.layers",
                    expected=f"one of {sorted(alias_to_slug.keys())}",
                    observed=repr(raw),
                    remedy="Pass valid layer slugs or categories from layers.json.",
                )
            )
        else:
            scoped.add(alias_to_slug[key])
    return scoped, findings, unresolved


def _evaluate_system_contrast(tokens: dict[str, Any]) -> list[Finding]:
    """Evaluate all semantic color contrast pairs across light and dark modes (WCAG + APCA)."""
    findings: list[Finding] = []
    sem_c = tokens.get("semantic", {}).get("color")
    if not isinstance(sem_c, dict) or not sem_c:
        return findings

    meta = tokens.get("$extensions", {}).get(METADATA_EXTENSION_KEY, {})
    ns = str(meta.get("namespace") or "ds")
    level = str(meta.get("accessibilityProfile") or meta.get("accessibilityLevel") or "WCAG 2.2 AA + APCA")

    body_px = 16.0
    sem_t = tokens.get("semantic", {}).get("typography")
    body_key = f"{ns}-typography-body-md"
    if isinstance(sem_t, dict) and body_key in sem_t:
        try:
            body_val = resolve_token(tokens, f"semantic.typography.{body_key}", mode="light")
            if isinstance(body_val, dict) and isinstance(body_val.get("fontSize"), dict):
                body_px = float(body_val["fontSize"].get("value", 16.0))
        except ValueError:
            pass

    pairs = [
        ("D16", "Primary Text on Canvas", f"{ns}-color-text-primary-default", f"{ns}-color-bg-canvas-default", "body", body_px, 400),
        ("D16", "Muted Text on Canvas", f"{ns}-color-text-muted-default", f"{ns}-color-bg-canvas-default", "content", body_px, 400),
        ("D16", "On-Action on Primary CTA", f"{ns}-color-text-on-action-default", f"{ns}-color-action-primary-default", "content", body_px, 600),
        ("D16", "On-Action on Success CTA", f"{ns}-color-text-on-action-default", f"{ns}-color-action-success-default", "content", body_px, 600),
        ("D16", "On-Action on Danger CTA", f"{ns}-color-text-on-action-default", f"{ns}-color-action-danger-default", "content", body_px, 600),
        ("D18", "Focus Ring on Canvas", f"{ns}-color-border-focus-default", f"{ns}-color-bg-canvas-default", "focus", body_px, 400),
    ]

    for rule_id, label, fg_k, bg_k, role, fpx, fwt in pairs:
        if fg_k not in sem_c or bg_k not in sem_c:
            continue
        for mode in ("light", "dark"):
            try:
                fg_hex = parse_color(resolve_token(tokens, f"semantic.color.{fg_k}", mode=mode))["hex"]
                bg_hex = parse_color(resolve_token(tokens, f"semantic.color.{bg_k}", mode=mode))["hex"]
                ev = evaluate_contrast_pair(
                    fg_hex, bg_hex, role=role, level=level, font_px=fpx, font_weight=fwt
                )
            except ValueError as exc:
                findings.append(
                    {
                        "id": f"UPD-{len(findings) + 1:03d}",
                        "ruleId": rule_id,
                        "authority": "WCAG",
                        "artifact": TOKENS_REL_PATH,
                        "layer": "color-palette",
                        "severity": "high",
                        "expected": f"resolvable semantic color pair for {label}",
                        "observed": str(exc),
                        "remedy": "Fix semantic color alias reference before committing update.",
                        "reproduction": [f"Resolve {fg_k} on {bg_k} in {mode} mode"],
                        "verification": "failed",
                        "classification": "defect",
                        "evidence": [
                            {
                                "path": TOKENS_REL_PATH,
                                "location": f"semantic.color.{fg_k}",
                                "detail": str(exc),
                            }
                        ],
                    }
                )
                continue

            if ev["status"] != "passed":
                auth = "WCAG" if ev["wcagPassed"] is False else "APCA"
                findings.append(
                    {
                        "id": f"UPD-{len(findings) + 1:03d}",
                        "ruleId": rule_id,
                        "authority": auth,
                        "artifact": TOKENS_REL_PATH,
                        "layer": "color-palette",
                        "severity": "high",
                        "expected": f"{label} ({mode}) passes {level} dual-gate contrast",
                        "observed": (
                            f"{fg_hex} on {bg_hex}: WCAG={ev['wcagRatio']} "
                            f"(pass={ev['wcagPassed']}), APCA Lc={ev['apcaLc']} "
                            f"(pass={ev['apcaPassed']}, lookupEligible={ev['lookupEligible']})"
                        ),
                        "remedy": f"Adjust '{fg_k}' or '{bg_k}' in {mode} mode to pass WCAG + APCA thresholds.",
                        "reproduction": [f"Evaluate contrast for {fg_k} on {bg_k} in {mode} mode"],
                        "verification": "failed",
                        "classification": "defect",
                        "evidence": [
                            {
                                "path": TOKENS_REL_PATH,
                                "location": f"semantic.color.{fg_k} ({mode})",
                                "detail": f"Contrast regression: WCAG={ev['wcagRatio']}, APCA Lc={ev['apcaLc']}",
                            }
                        ],
                    }
                )
    return findings


def _apply_owned_html_regions(existing_bytes: bytes, rendered_bytes: bytes) -> bytes:
    """Validate and update BOTH tokens and sections owned regions while preserving manual bytes."""
    try:
        existing_text = existing_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Existing HTML file is not valid UTF-8: {exc}") from exc

    extract_owned_region(existing_text, OWNED_TOKENS_MARKERS)
    extract_owned_region(existing_text, OWNED_SECTIONS_MARKERS)

    updated = replace_owned_region(existing_bytes, rendered_bytes, OWNED_TOKENS_MARKERS)
    updated = replace_owned_region(updated, rendered_bytes, OWNED_SECTIONS_MARKERS)
    return updated


def _apply_scoped_changes(
    tokens: dict[str, Any],
    registry: dict[str, Any],
    changes: dict[str, Any],
    scoped_layers: set[str],
) -> tuple[dict[str, Any], dict[str, Any], set[str]]:
    """Apply requested changes strictly within `scoped_layers`. Returns (tokens, registry, touched_layers)."""
    updated_tokens = copy.deepcopy(tokens)
    updated_reg = copy.deepcopy(registry)
    meta = updated_tokens.setdefault("$extensions", {}).setdefault(METADATA_EXTENSION_KEY, {})
    ns = str(meta.get("namespace") or "ds")
    prim = updated_tokens.setdefault("primitive", {})
    sem = updated_tokens.setdefault("semantic", {})
    touched: set[str] = set()

    # 1. Identity & metadata updates
    if "identity-and-philosophy" in scoped_layers:
        meta_patch = changes.get("metadata") if isinstance(changes.get("metadata"), dict) else {}
        for k in ("name", "version", "description"):
            val = meta_patch.get(k) if k in meta_patch else changes.get(k)
            if isinstance(val, str) and val.strip():
                meta[k] = val.strip()
                touched.add("identity-and-philosophy")

        a11y_val = (
            meta_patch.get("accessibilityProfile")
            or meta_patch.get("accessibilityLevel")
            or changes.get("accessibilityProfile")
            or changes.get("accessibilityLevel")
        )
        if isinstance(a11y_val, str) and a11y_val:
            meta["accessibilityProfile"] = a11y_val
            meta["accessibilityLevel"] = a11y_val
            touched.add("identity-and-philosophy")

    # 2. Color palette updates
    if "color-palette" in scoped_layers:
        color_patch = changes.get("color") if isinstance(changes.get("color"), dict) else {}
        seed_raw = color_patch.get("seedColor") or changes.get("seedColor")
        phil_raw = (
            color_patch.get("palettePhilosophy")
            or color_patch.get("colorPalettePhilosophy")
            or changes.get("palettePhilosophy")
            or changes.get("colorPalettePhilosophy")
        )
        harm_raw = (
            color_patch.get("colorHarmony")
            or color_patch.get("colorHarmonyScheme")
            or changes.get("colorHarmony")
            or changes.get("colorHarmonyScheme")
        )
        std_raw = (
            color_patch.get("primaryColorStandard")
            or color_patch.get("colorStandard")
            or changes.get("primaryColorStandard")
            or changes.get("colorStandard")
        )

        if any(x is not None for x in (seed_raw, phil_raw, harm_raw, std_raw)):
            seed_hex = parse_color(str(seed_raw or meta.get("seedColor") or "#3b82f6"))["hex"]
            phil = str(phil_raw or meta.get("palettePhilosophy") or "Tonal Palette")
            harm = str(harm_raw or meta.get("colorHarmony") or "Monochromatic")
            cstd = str(std_raw or meta.get("primaryColorStandard") or "OKLCH")
            meta["seedColor"] = seed_hex
            meta["seedOklch"] = parse_color(seed_hex)["oklch"]
            meta["palettePhilosophy"] = phil
            meta["colorPalettePhilosophy"] = phil
            meta["colorHarmony"] = harm
            meta["colorHarmonyScheme"] = harm
            meta["primaryColorStandard"] = cstd
            meta["colorStandard"] = cstd
            prim_c, sem_c = _build_color_tokens(ns, seed_hex, harm, phil, cstd)
            prim["color"] = prim_c
            sem["color"] = sem_c
            touched.add("color-palette")

        sem_overrides = color_patch.get("semantic")
        if isinstance(sem_overrides, dict):
            sem_c = sem.setdefault("color", {"$type": "color"})
            for tok_k, override in sem_overrides.items():
                if isinstance(override, dict) and ("light" in override or "dark" in override):
                    existing = sem_c.get(tok_k, {"$value": "", "$description": f"Updated {tok_k}"})
                    modes = existing.setdefault("$extensions", {}).setdefault(MODES_EXTENSION_KEY, {})
                    if "light" in override:
                        existing["$value"] = override["light"]
                        modes["light"] = override["light"]
                    if "dark" in override:
                        modes["dark"] = override["dark"]
                    sem_c[tok_k] = existing
                else:
                    sem_c[tok_k] = copy.deepcopy(override)
                touched.add("color-palette")

        prim_overrides = color_patch.get("primitive")
        if isinstance(prim_overrides, dict):
            prim_c = prim.setdefault("color", {"$type": "color"})
            for tok_k, override in prim_overrides.items():
                prim_c[tok_k] = copy.deepcopy(override)
                touched.add("color-palette")

    # 3. Typography updates
    if "typography" in scoped_layers and isinstance(changes.get("typography"), dict):
        typo_patch = changes["typography"]
        prim_t = prim.setdefault("typography", {})
        if "fontFamily" in typo_patch:
            fk = f"{ns}-typography-family-sans"
            if fk in prim_t:
                prim_t[fk]["$value"] = copy.deepcopy(typo_patch["fontFamily"])
            else:
                prim_t[fk] = {
                    "$type": "fontFamily",
                    "$value": copy.deepcopy(typo_patch["fontFamily"]),
                    "$description": "Primary sans-serif typeface",
                }
            touched.add("typography")
        if "baseSize" in typo_patch:
            sk = f"{ns}-typography-size-md"
            sz_val = typo_patch["baseSize"]
            dim_val = sz_val if isinstance(sz_val, dict) else {"value": float(sz_val), "unit": "px"}
            if sk in prim_t:
                prim_t[sk]["$value"] = dim_val
            else:
                prim_t[sk] = {"$type": "dimension", "$value": dim_val, "$description": "Base body font size"}
            touched.add("typography")
        if "lineHeight" in typo_patch:
            lk = f"{ns}-typography-lineheight-base"
            if lk in prim_t:
                prim_t[lk]["$value"] = float(typo_patch["lineHeight"])
            else:
                prim_t[lk] = {
                    "$type": "number",
                    "$value": float(typo_patch["lineHeight"]),
                    "$description": "Base line-height ratio",
                }
            touched.add("typography")
        if isinstance(typo_patch.get("primitive"), dict):
            for k, v in typo_patch["primitive"].items():
                prim_t[k] = copy.deepcopy(v)
                touched.add("typography")
        if isinstance(typo_patch.get("semantic"), dict):
            sem_t = sem.setdefault("typography", {})
            for k, v in typo_patch["semantic"].items():
                sem_t[k] = copy.deepcopy(v)
                touched.add("typography")

    # 4. Optional layers toggle (elevation-and-shadows, motion-and-animation)
    opt_cfg = changes.get("optionalLayers") if isinstance(changes.get("optionalLayers"), dict) else {}
    disabled_optional: set[str] = set()
    for slug, cat, opt_key, builder in (
        ("elevation-and-shadows", "elevation", "elevationAndShadows", _build_elevation_tokens),
        ("motion-and-animation", "motion", "motionAndAnimation", _build_motion_tokens),
    ):
        if slug not in scoped_layers:
            continue
        layer_patch = changes.get(cat) if isinstance(changes.get(cat), dict) else {}
        enabled_flag: bool | None = None
        if opt_key in opt_cfg:
            enabled_flag = bool(opt_cfg[opt_key])
        elif "enabled" in layer_patch:
            enabled_flag = bool(layer_patch["enabled"])
        elif "omitted" in layer_patch:
            enabled_flag = not bool(layer_patch["omitted"])

        if enabled_flag is False:
            prim.pop(cat, None)
            sem.pop(cat, None)
            meta.setdefault("optionalLayers", {})[opt_key] = False
            if slug in updated_reg.get("layers", {}):
                updated_reg["layers"][slug]["status"] = "omitted"
            disabled_optional.add(slug)
            touched.add(slug)
        elif enabled_flag is True:
            meta.setdefault("optionalLayers", {})[opt_key] = True
            if slug in updated_reg.get("layers", {}):
                updated_reg["layers"][slug]["status"] = "current"
            default_prim, default_sem = builder(ns)
            if cat not in prim or not prim[cat]:
                prim[cat] = default_prim
            if cat not in sem or not sem[cat]:
                sem[cat] = default_sem
            touched.add(slug)

    # 5. Generic category updates for spacing, shape, elevation, motion, opacity, sizing
    for slug, cat in (
        ("spacing-layout-zindex", "spacing"),
        ("shape-radius-stroke", "shape"),
        ("elevation-and-shadows", "elevation"),
        ("motion-and-animation", "motion"),
        ("opacity-and-interaction-state", "opacity"),
        ("sizing", "sizing"),
    ):
        if slug in disabled_optional:
            continue
        if slug in scoped_layers and isinstance(changes.get(cat), dict):
            patch = changes[cat]
            if isinstance(patch.get("primitive"), dict):
                prim_cat = prim.setdefault(cat, {})
                for k, v in patch["primitive"].items():
                    prim_cat[k] = copy.deepcopy(v)
                    touched.add(slug)
            if isinstance(patch.get("semantic"), dict):
                sem_cat = sem.setdefault(cat, {})
                for k, v in patch["semantic"].items():
                    sem_cat[k] = copy.deepcopy(v)
                    touched.add(slug)
            if cat == "sizing" and "targetMin" in patch:
                tk = f"{ns}-sizing-target-min"
                tv = patch["targetMin"]
                dim_v = tv if isinstance(tv, dict) else {"value": float(tv), "unit": "px"}
                prim.setdefault("sizing", {})[tk] = {
                    "$type": "dimension",
                    "$value": dim_v,
                    "$description": "WCAG 2.2 minimum interactive target size",
                }
                touched.add(slug)

    return updated_tokens, updated_reg, touched


def update_design_system(
    workdir: Path,
    changes: dict[str, Any],
    layers: list[str] | None = None,
) -> OperationResult:
    """Update an existing design system surgically or globally with contrast, cascade, and transactional safety."""
    workdir = Path(workdir)
    layers_spec = _load_layers_spec()

    # 1. Resolve update scope
    scoped_layers, scope_findings, scope_unresolved = _resolve_update_scope(layers, layers_spec)
    if scope_unresolved:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": scope_findings,
            "checks": [_make_check("D13", "failed", "<update>", "Invalid layer scope.")],
            "affectedConsumers": [],
            "unresolved": scope_unresolved,
        }

    is_global = layers is None or bool(changes.get("global"))

    # 2. Read authoritative artifacts & record current hashes before mutating
    tokens_path = project_path(workdir, TOKENS_REL_PATH)
    md_path = project_path(workdir, DESIGN_MD_REL_PATH)
    html_path = project_path(workdir, DESIGN_HTML_REL_PATH)
    reg_path = project_path(workdir, REGISTRY_REL_PATH)

    if not tokens_path.is_file() or not reg_path.is_file():
        missing_path = TOKENS_REL_PATH if not tokens_path.is_file() else REGISTRY_REL_PATH
        f = _make_finding(
            1,
            rule_id="D24",
            location=missing_path,
            expected="existing design-tokens.json and registry.json",
            observed=f"missing {missing_path}",
            remedy="Create a design system before running update_design_system().",
        )
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [f],
            "checks": [_make_check("D24", "failed", missing_path, "Authoritative artifact missing.")],
            "affectedConsumers": [],
            "unresolved": [f"missing-artifact:{missing_path}"],
        }

    tokens_pre_bytes = tokens_path.read_bytes()
    tokens_pre_sha = sha256_bytes(tokens_pre_bytes)
    reg_pre_bytes = reg_path.read_bytes()
    reg_pre_sha = sha256_bytes(reg_pre_bytes)

    md_pre_bytes = md_path.read_bytes() if md_path.is_file() else None
    md_pre_sha = sha256_bytes(md_pre_bytes) if md_pre_bytes is not None else None
    html_pre_bytes = html_path.read_bytes() if html_path.is_file() else None
    html_pre_sha = sha256_bytes(html_pre_bytes) if html_pre_bytes is not None else None

    try:
        tokens = json.loads(tokens_pre_bytes.decode("utf-8"))
        if not isinstance(tokens, dict):
            raise ValueError("design-tokens.json root must be an object.")
        registry = load_registry(workdir)
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        f = _make_finding(
            1,
            rule_id="D06",
            location=TOKENS_REL_PATH,
            expected="valid design-tokens.json and registry.json",
            observed=str(exc),
            remedy="Repair malformed JSON before updating.",
        )
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [f],
            "checks": [_make_check("D06", "failed", TOKENS_REL_PATH, str(exc))],
            "affectedConsumers": [],
            "unresolved": ["malformed-authoritative-artifact"],
        }

    # 3. Legacy root $metadata lossless migration (block on conflicts)
    if "$metadata" in tokens:
        migrated_tokens, mig_findings = migrate_metadata(tokens)
        if mig_findings:
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": mig_findings,
                "checks": [
                    _make_check(
                        "D05",
                        "failed",
                        TOKENS_REL_PATH,
                        f"Conflicting legacy root $metadata blocked update ({len(mig_findings)} conflict(s)).",
                    )
                ],
                "affectedConsumers": [],
                "unresolved": [f["id"] for f in mig_findings],
            }
        tokens = migrated_tokens

    # 4. Apply scoped changes
    updated_tokens, updated_reg, touched_layers = _apply_scoped_changes(
        tokens, registry, changes, scoped_layers
    )
    if not touched_layers:
        touched_layers = set(scoped_layers)

    # 5. Validate DTCG tokens & contrast pairs BEFORE writing any file
    token_findings = validate_tokens(updated_tokens)
    token_defects = [f for f in token_findings if f.get("classification") == "defect"]
    if token_defects:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": token_defects,
            "checks": [
                _make_check("D06", "failed", TOKENS_REL_PATH, f"Updated tokens failed validation ({len(token_defects)} defect(s)).")
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in token_defects],
        }

    contrast_findings = _evaluate_system_contrast(updated_tokens)
    if contrast_findings:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": contrast_findings,
            "checks": [
                _make_check(
                    "D16",
                    "failed",
                    TOKENS_REL_PATH,
                    f"Contrast regression blocked update ({len(contrast_findings)} failing pair(s)).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": [f["id"] for f in contrast_findings],
        }

    # 6. Compute dependency closure
    changed_ids: set[str] = {"tokens:design-tokens", *touched_layers}
    affected_records = affected_consumers(updated_reg, changed_ids)
    core_ids = {"tokens:design-tokens", "design-doc:design-md", "design-viewer:design-html"}
    downstream_records = [rec for rec in affected_records if rec["id"] not in core_ids]

    # Partition downstream records into owned component showcases vs external/un-updated consumers
    owned_components: list[ArtifactRecord] = []
    unupdated_consumers: list[ArtifactRecord] = []
    for rec in downstream_records:
        if rec["id"] in updated_reg.get("artifacts", {}) and rec.get("kind") == "component":
            owned_components.append(rec)
        else:
            unupdated_consumers.append(rec)

    affected_consumer_ids = sorted(rec["id"] for rec in downstream_records)
    unupdated_consumer_ids = sorted(rec["id"] for rec in unupdated_consumers)

    # Global update MUST NOT falsely claim completion if registered consumers remain unresolved
    if is_global and unupdated_consumer_ids:
        blocking_findings: list[Finding] = [
            {
                "id": f"UPD-{i + 1:03d}",
                "ruleId": "D29",
                "authority": "plugin-policy",
                "artifact": rec["path"],
                "layer": None,
                "severity": "high",
                "expected": "all affected consumers updated or verified before global update completes",
                "observed": f"Consumer '{rec['id']}' ({rec['path']}) cannot be automatically updated in a global update",
                "remedy": f"Update/verify '{rec['id']}' or run a surgical layer-scoped update first.",
                "reproduction": [f"Run global update_design_system() while '{rec['id']}' is registered"],
                "verification": "failed",
                "classification": "defect",
                "evidence": [
                    {
                        "path": rec["path"],
                        "location": "$",
                        "detail": f"Unresolved downstream consumer '{rec['id']}'",
                    }
                ],
            }
            for i, rec in enumerate(unupdated_consumers)
        ]
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": blocking_findings,
            "checks": [
                _make_check(
                    "D29",
                    "failed",
                    REGISTRY_REL_PATH,
                    f"Global update blocked by {len(unupdated_consumer_ids)} unresolved consumer(s).",
                )
            ],
            "affectedConsumers": affected_consumer_ids,
            "unresolved": unupdated_consumer_ids,
        }

    # 7. Increment revision & render deliverables
    next_rev = int(updated_reg.get("systemRevision", 0)) + 1
    updated_reg["systemRevision"] = next_rev
    updated_tokens["$extensions"][METADATA_EXTENSION_KEY]["systemRevision"] = next_rev
    for slug in touched_layers:
        if slug in updated_reg.get("layers", {}):
            updated_reg["layers"][slug]["revision"] = next_rev

    tokens_bytes = (json.dumps(updated_tokens, indent=2) + "\n").encode("utf-8")
    tokens_hash = sha256_bytes(tokens_bytes)
    css_vars = compile_css_variables(updated_tokens)

    # Render DESIGN.md (preserving outside owned markers if markers exist)
    rendered_md_bytes = render_design_md(updated_tokens, updated_reg).encode("utf-8")
    if md_pre_bytes is not None and OWNED_SECTIONS_MARKERS[0] in md_pre_bytes.decode("utf-8", errors="replace"):
        try:
            final_md_bytes = replace_owned_region(md_pre_bytes, rendered_md_bytes, OWNED_SECTIONS_MARKERS)
        except ValueError as exc:
            f = _make_finding(
                1,
                rule_id="D29",
                location=DESIGN_MD_REL_PATH,
                expected="valid owned-region markers in DESIGN.md",
                observed=str(exc),
                remedy="Restore exact morpho:owned:sections markers in DESIGN.md.",
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [f],
                "checks": [_make_check("D29", "failed", DESIGN_MD_REL_PATH, str(exc))],
                "affectedConsumers": affected_consumer_ids,
                "unresolved": [f"invalid-owner-markers:{DESIGN_MD_REL_PATH}"],
            }
    else:
        final_md_bytes = rendered_md_bytes
    md_hash = sha256_bytes(final_md_bytes)

    # Render DESIGN.html (preserving manual/authored content outside owned markers; missing markers block safely)
    meta = updated_tokens["$extensions"][METADATA_EXTENSION_KEY]
    ns = str(meta.get("namespace") or "ds")
    rendered_html_bytes = render_document(
        "design",
        {
            "title": meta.get("name", "Design System"),
            "namespace": ns,
            "version": meta.get("version", "1.0.0"),
            "description": meta.get("description", ""),
            "systemRevision": next_rev,
            "systemState": updated_reg["systemState"],
            "tokenHash": tokens_hash,
            "tokensCss": css_vars,
            "tokens": updated_tokens,
            "layers": updated_reg["layers"],
            "artifacts": updated_reg.get("artifacts", {}),
        },
    ).encode("utf-8")

    if html_pre_bytes is not None:
        try:
            final_html_bytes = _apply_owned_html_regions(html_pre_bytes, rendered_html_bytes)
        except ValueError as exc:
            f = _make_finding(
                1,
                rule_id="D29",
                location=DESIGN_HTML_REL_PATH,
                expected="valid unique owned-region markers for tokens and sections in DESIGN.html",
                observed=str(exc),
                remedy="Restore exact morpho:owned:tokens and morpho:owned:sections markers before updating.",
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [f],
                "checks": [_make_check("D29", "failed", DESIGN_HTML_REL_PATH, str(exc))],
                "affectedConsumers": affected_consumer_ids,
                "unresolved": [f"invalid-owner-markers:{DESIGN_HTML_REL_PATH}"],
            }
    else:
        final_html_bytes = rendered_html_bytes
    html_hash = sha256_bytes(final_html_bytes)

    # Update affected owned component showcases' token blocks
    pending: list[PendingWrite] = [
        {
            "path": TOKENS_REL_PATH,
            "content": tokens_bytes,
            "expectedSha256": tokens_pre_sha,
            "ownerMarkers": None,
        },
        {
            "path": DESIGN_MD_REL_PATH,
            "content": final_md_bytes,
            "expectedSha256": md_pre_sha,
            "ownerMarkers": None,
        },
        {
            "path": DESIGN_HTML_REL_PATH,
            "content": final_html_bytes,
            "expectedSha256": html_pre_sha,
            "ownerMarkers": None,
        },
    ]

    for comp_rec in owned_components:
        comp_path = project_path(workdir, comp_rec["path"])
        if not comp_path.is_file():
            continue
        comp_pre_bytes = comp_path.read_bytes()
        comp_pre_sha = sha256_bytes(comp_pre_bytes)
        new_tokens_block = f'\n  <style id="design-tokens-root">\n{css_vars}\n  </style>\n'.encode("utf-8")
        try:
            comp_final_bytes = replace_owned_region(comp_pre_bytes, new_tokens_block, OWNED_TOKENS_MARKERS)
        except ValueError as exc:
            f = _make_finding(
                1,
                rule_id="D29",
                location=comp_rec["path"],
                expected="valid owned tokens markers in component showcase",
                observed=str(exc),
                remedy="Restore exact morpho:owned:tokens markers in component showcase.",
            )
            return {
                "status": "blocked",
                "changedPaths": [],
                "findings": [f],
                "checks": [_make_check("D29", "failed", comp_rec["path"], str(exc))],
                "affectedConsumers": affected_consumer_ids,
                "unresolved": [f"invalid-owner-markers:{comp_rec['path']}"],
            }
        pending.append(
            {
                "path": comp_rec["path"],
                "content": comp_final_bytes,
                "expectedSha256": comp_pre_sha,
                "ownerMarkers": None,
            }
        )
        updated_reg["artifacts"][comp_rec["id"]]["sha256"] = sha256_bytes(comp_final_bytes)
        updated_reg["artifacts"][comp_rec["id"]]["systemRevision"] = next_rev
        updated_reg["artifacts"][comp_rec["id"]]["verification"] = "current"

    # Update core artifacts in registry
    if "tokens:design-tokens" in updated_reg.get("artifacts", {}):
        updated_reg["artifacts"]["tokens:design-tokens"]["sha256"] = tokens_hash
        updated_reg["artifacts"]["tokens:design-tokens"]["systemRevision"] = next_rev
        updated_reg["artifacts"]["tokens:design-tokens"]["verification"] = "current"
    if "design-doc:design-md" in updated_reg.get("artifacts", {}):
        updated_reg["artifacts"]["design-doc:design-md"]["sha256"] = md_hash
        updated_reg["artifacts"]["design-doc:design-md"]["systemRevision"] = next_rev
        updated_reg["artifacts"]["design-doc:design-md"]["verification"] = "current"
    if "design-viewer:design-html" in updated_reg.get("artifacts", {}):
        updated_reg["artifacts"]["design-viewer:design-html"]["sha256"] = html_hash
        updated_reg["artifacts"]["design-viewer:design-html"]["systemRevision"] = next_rev
        updated_reg["artifacts"]["design-viewer:design-html"]["verification"] = "current"

    # Mark un-updated affected consumers (prototypes, external source consumers) as stale
    for rid in unupdated_consumer_ids:
        if rid in updated_reg.get("artifacts", {}):
            updated_reg["artifacts"][rid]["verification"] = "stale"
        if rid in updated_reg.get("consumers", {}):
            updated_reg["consumers"][rid]["verification"] = "stale"

    reg_bytes = (json.dumps(updated_reg, indent=2) + "\n").encode("utf-8")
    pending.append(
        {
            "path": REGISTRY_REL_PATH,
            "content": reg_bytes,
            "expectedSha256": reg_pre_sha,
            "ownerMarkers": None,
        }
    )

    commit_result = commit_writes(workdir, pending)
    if commit_result["status"] != "applied":
        return commit_result

    return {
        "status": "applied",
        "changedPaths": commit_result["changedPaths"],
        "findings": token_findings,
        "checks": [
            _make_check("D06", "passed", TOKENS_REL_PATH, "Updated DTCG tokens validated."),
            _make_check("D16", "passed", TOKENS_REL_PATH, "Dual-gate contrast pairs passed across light & dark modes."),
            _make_check("D29", "passed", REGISTRY_REL_PATH, f"Committed systemRevision={next_rev} cleanly."),
            *commit_result["checks"],
        ],
        "affectedConsumers": affected_consumer_ids,
        "unresolved": [],
    }
