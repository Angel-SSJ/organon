"""DTCG 2025.10 token loading, validation, lossless legacy metadata migration, resolution, and CSS compilation."""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

from .color import parse_color
from .contracts import Finding

METADATA_EXTENSION_KEY = "com.design-system.metadata"
MODES_EXTENSION_KEY = "com.design-system.modes"
COLOR_EXTENSION_KEY = "com.design-system.color"

RESERVED_KEYS = frozenset(
    {
        "$schema",
        "$type",
        "$value",
        "$description",
        "$extensions",
        "$deprecated",
        "$root",
        "$extends",
        "$ref",
    }
)

VALID_COLOR_SPACES = frozenset(
    {
        "srgb",
        "srgb-linear",
        "hsl",
        "hwb",
        "lab",
        "lch",
        "oklab",
        "oklch",
        "display-p3",
        "a98-rgb",
        "prophoto-rgb",
        "rec2020",
        "xyz-d65",
        "xyz-d50",
    }
)

VALID_FONT_WEIGHT_KEYWORDS = frozenset(
    {
        "thin",
        "hairline",
        "extra-light",
        "ultra-light",
        "light",
        "normal",
        "regular",
        "book",
        "medium",
        "semi-bold",
        "demi-bold",
        "bold",
        "extra-bold",
        "ultra-bold",
        "black",
        "heavy",
        "extra-black",
        "ultra-black",
    }
)

VALID_STROKE_STYLES = frozenset(
    {"solid", "dashed", "dotted", "double", "groove", "ridge", "outset", "inset"}
)
VALID_LINE_CAPS = frozenset({"round", "butt", "square"})
TIERS = ("primitive", "semantic", "component")

_ALIAS_RE = re.compile(r"^\{([^{}]+)\}$")
_HEX6_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
_INVALID_KEY_CHARS = frozenset({"{", "}", "."})


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _make_finding(
    idx: int,
    *,
    rule_id: str,
    authority: str,
    location: str,
    severity: str,
    expected: str,
    observed: str,
    remedy: str,
    verification: str = "failed",
    classification: str = "defect",
    layer: str | None = "tokens",
    artifact: str | None = None,
) -> Finding:
    return {
        "id": f"TOK-{idx:03d}",
        "ruleId": rule_id,
        "authority": authority,
        "artifact": artifact,
        "layer": layer,
        "severity": severity,  # type: ignore[typeddict-item]
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Validate token tree at {location}"],
        "verification": verification,  # type: ignore[typeddict-item]
        "classification": classification,  # type: ignore[typeddict-item]
        "evidence": [
            {
                "path": artifact or "<in-memory>",
                "location": location,
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }


def load_tokens(path: Path | str) -> dict[str, Any]:
    """Load a DTCG JSON token document from disk."""
    file_path = Path(path)
    data = json.loads(file_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Token document root must be a JSON object, got {type(data).__name__}")
    return data


def _diff_metadata(root_meta: Any, ext_meta: Any) -> list[str]:
    """Return sorted list of conflicting keys between root $metadata and extension metadata."""
    if isinstance(root_meta, dict) and isinstance(ext_meta, dict):
        conflicts: list[str] = []
        for key in sorted(set(root_meta.keys()) & set(ext_meta.keys())):
            if root_meta[key] != ext_meta[key]:
                conflicts.append(key)
        return conflicts
    if root_meta != ext_meta:
        return ["$metadata"]
    return []


def migrate_metadata(tokens: dict[str, Any]) -> tuple[dict[str, Any], list[Finding]]:
    """Losslessly migrate legacy root `$metadata` into `$extensions['com.design-system.metadata']`.

    - Never mutates `tokens`.
    - Identical mirrors and non-conflicting metadata migrate automatically and remove root `$metadata`.
    - Unknown vendor extensions and unknown metadata fields are preserved untouched.
    - Conflicting values between root `$metadata` and `$extensions['com.design-system.metadata']`
      return the unchanged input (deep copy equal to input) plus D05 defect Findings identifying
      each conflicting key.
    """
    result = copy.deepcopy(tokens)
    if "$metadata" not in result:
        return (result, [])

    root_meta = result["$metadata"]
    extensions = result.get("$extensions")
    ext_meta = (
        extensions.get(METADATA_EXTENSION_KEY)
        if isinstance(extensions, dict) and METADATA_EXTENSION_KEY in extensions
        else None
    )

    if ext_meta is not None:
        conflicts = _diff_metadata(root_meta, ext_meta)
        if conflicts:
            findings: list[Finding] = []
            for key in conflicts:
                root_val = root_meta.get(key) if isinstance(root_meta, dict) else root_meta
                ext_val = ext_meta.get(key) if isinstance(ext_meta, dict) else ext_meta
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id="D05",
                        authority="plugin-policy",
                        location=f"$.$metadata.{key}" if key != "$metadata" else "$.$metadata",
                        severity="high",
                        expected=(
                            f"Matching metadata value for key '{key}' between root $metadata "
                            f"and $extensions['{METADATA_EXTENSION_KEY}']"
                        ),
                        observed=(
                            f"Conflicting metadata key '{key}': root $metadata has {root_val!r}, "
                            f"$extensions['{METADATA_EXTENSION_KEY}'] has {ext_val!r}"
                        ),
                        remedy=(
                            f"Reconcile conflicting metadata key '{key}' manually before removing "
                            "root $metadata."
                        ),
                        verification="failed",
                        classification="defect",
                    )
                )
            return (copy.deepcopy(tokens), findings)

        # Identical mirror or non-conflicting dict merge
        if isinstance(root_meta, dict) and isinstance(ext_meta, dict):
            merged = copy.deepcopy(ext_meta)
            for k, v in root_meta.items():
                if k not in merged:
                    merged[k] = copy.deepcopy(v)
            result["$extensions"][METADATA_EXTENSION_KEY] = merged
        del result["$metadata"]
        return (result, [])

    # No extension metadata yet: move root $metadata into $extensions losslessly
    if not isinstance(extensions, dict):
        result["$extensions"] = {}
    result["$extensions"][METADATA_EXTENSION_KEY] = copy.deepcopy(root_meta)
    del result["$metadata"]
    return (result, [])


def _decode_json_pointer(pointer: str) -> list[str]:
    """Decode an internal RFC 6901 JSON Pointer ('#/a/b/c' or '/a/b/c') into path segments."""
    raw = pointer[1:] if pointer.startswith("#") else pointer
    if raw == "":
        return []
    if not raw.startswith("/"):
        raise ValueError(f"Invalid JSON Pointer: {pointer!r}")
    parts = raw[1:].split("/")
    return [part.replace("~1", "/").replace("~0", "~") for part in parts]


def _parse_pointer_to_segments(pointer: str) -> tuple[list[str], bool]:
    """Parse a dot-path, curly-brace alias, or JSON pointer into (segments, trailing_value_key)."""
    s = pointer.strip()
    if not s:
        raise ValueError("Empty token pointer")
    m = _ALIAS_RE.match(s)
    if m:
        s = m.group(1).strip()
        return ([p for p in s.split(".") if p], False)
    if s.startswith("#/") or s.startswith("/"):
        segs = _decode_json_pointer(s)
        if segs and segs[-1] == "$value":
            return (segs[:-1], True)
        return (segs, False)
    return ([p for p in s.split(".") if p], False)


def _lookup_node(tokens: dict[str, Any], segments: list[str]) -> Any:
    current: Any = tokens
    for seg in segments:
        if not isinstance(current, dict) or seg not in current:
            return None
        current = current[seg]
    return current


def _is_token_node(node: Any) -> bool:
    return isinstance(node, dict) and "$value" in node


def _extract_mode_value(node: dict[str, Any], mode: str) -> Any:
    """Select the raw token value for `mode`, checking mode extensions before falling back to `$value`."""
    exts = node.get("$extensions")
    if isinstance(exts, dict):
        modes_ext = exts.get(MODES_EXTENSION_KEY)
        if isinstance(modes_ext, dict) and mode in modes_ext:
            return modes_ext[mode]
        color_ext = exts.get(COLOR_EXTENSION_KEY)
        if isinstance(color_ext, dict):
            nested_modes = color_ext.get("modes")
            if isinstance(nested_modes, dict) and mode in nested_modes:
                return nested_modes[mode]
            if mode in color_ext and isinstance(color_ext[mode], (str, dict)):
                return color_ext[mode]
    return node["$value"]


def _resolve_value(
    tokens: dict[str, Any],
    raw_value: Any,
    mode: str,
    visited: set[tuple[str, ...]],
) -> Any:
    if isinstance(raw_value, str):
        m = _ALIAS_RE.match(raw_value.strip())
        if m:
            target_segs = m.group(1).strip().split(".")
            return _resolve_segments(tokens, target_segs, mode, visited)
        return raw_value

    if isinstance(raw_value, dict):
        if "$ref" in raw_value and isinstance(raw_value["$ref"], str):
            ref_str = raw_value["$ref"].strip()
            if not (ref_str.startswith("#/") or ref_str.startswith("/")):
                raise ValueError(f"Unsupported external $ref pointer: {ref_str!r}")
            target_segs, _ = _parse_pointer_to_segments(ref_str)
            return _resolve_segments(tokens, target_segs, mode, visited)
        return {k: _resolve_value(tokens, v, mode, visited) for k, v in raw_value.items()}

    if isinstance(raw_value, list):
        return [_resolve_value(tokens, item, mode, visited) for item in raw_value]

    return copy.deepcopy(raw_value)


def _resolve_segments(
    tokens: dict[str, Any],
    segments: list[str],
    mode: str,
    visited: set[tuple[str, ...]],
) -> Any:
    key = tuple(segments)
    dot_path = ".".join(segments)
    if key in visited:
        raise ValueError(f"Circular token alias cycle detected at {dot_path!r}")
    node = _lookup_node(tokens, segments)
    if node is None:
        raise ValueError(f"Token target not found: {dot_path!r}")
    if not _is_token_node(node):
        raise ValueError(f"Alias target is a group, not a token: {dot_path!r}")

    next_visited = visited | {key}
    raw_val = _extract_mode_value(node, mode)
    return copy.deepcopy(_resolve_value(tokens, raw_val, mode, next_visited))


def resolve_token(tokens: dict[str, Any], pointer: str, mode: str = "light") -> object:
    """Resolve a dot-path, curly-brace alias, or JSON Pointer token reference for `mode`.

    Raises `ValueError` on missing targets, group targets, unsupported external `$ref`, or cycles.
    """
    segments, _ = _parse_pointer_to_segments(pointer)
    if not segments:
        raise ValueError(f"Invalid empty token pointer: {pointer!r}")
    return _resolve_segments(tokens, segments, mode, set())


def _collect_tree(
    node: dict[str, Any],
    path: list[str],
    inherited_type: str | None,
    token_map: dict[tuple[str, ...], dict[str, Any]],
    group_paths: set[tuple[str, ...]],
    findings: list[Finding],
) -> None:
    if path:
        group_paths.add(tuple(path))

    current_type = node.get("$type") if isinstance(node.get("$type"), str) else inherited_type

    for key, child in node.items():
        if key == "$extensions":
            # Unknown vendor extensions are preserved without error
            continue
        if key == "$metadata" and not path:
            # Handled explicitly by D05 at root
            continue
        if key == "$root":
            loc = ".".join([*path, "$root"]) if path else "$root"
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D06",
                    authority="DTCG",
                    location=loc,
                    severity="info",
                    expected="Supported DTCG 2025.10 group/token member",
                    observed="DTCG 2025.10 $root token construct preserved without silent coercion",
                    remedy="Keep $root preserved or expand explicitly if downstream tools require flat tokens.",
                    verification="unverified",
                    classification="unknown",
                )
            )
            continue
        if key == "$extends":
            loc = ".".join([*path, "$extends"]) if path else "$extends"
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D06",
                    authority="DTCG",
                    location=loc,
                    severity="info",
                    expected="Supported DTCG 2025.10 group/token member",
                    observed=f"DTCG 2025.10 $extends construct ({child!r}) preserved without silent coercion",
                    remedy="Keep $extends preserved or resolve group inheritance explicitly before downstream export.",
                    verification="unverified",
                    classification="unknown",
                )
            )
            continue
        if key.startswith("$"):
            if key not in RESERVED_KEYS:
                loc = ".".join([*path, key]) if path else key
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id="D06",
                        authority="DTCG",
                        location=loc,
                        severity="high",
                        expected="Valid DTCG reserved property or non-$-prefixed token/group key",
                        observed=f"Unrecognized $-prefixed key {key!r}",
                        remedy=f"Move custom metadata {key!r} into $extensions.",
                    )
                )
            continue

        # Regular token or group key syntax validation
        loc = ".".join([*path, key])
        if any(ch in _INVALID_KEY_CHARS for ch in key):
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D06",
                    authority="DTCG",
                    location=loc,
                    severity="high",
                    expected="Token/group name without '{', '}', or '.' characters",
                    observed=f"Invalid DTCG key name {key!r}",
                    remedy="Rename the token/group key to remove forbidden DTCG characters.",
                )
            )

        if not isinstance(child, dict):
            continue

        child_path = [*path, key]
        has_value = "$value" in child
        non_dollar_children = [k for k in child.keys() if not k.startswith("$")]

        if has_value and non_dollar_children:
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D06",
                    authority="DTCG",
                    location=loc,
                    severity="high",
                    expected="Node is exclusively a token ($value) OR a group (child keys), never both",
                    observed=f"Node contains both $value and child keys {non_dollar_children}",
                    remedy="Separate token $value and child tokens into distinct nodes.",
                )
            )

        if has_value:
            eff_type = child.get("$type") if isinstance(child.get("$type"), str) else current_type
            tier = child_path[0] if child_path and child_path[0] in TIERS else None
            token_map[tuple(child_path)] = {
                "path": tuple(child_path),
                "dotPath": loc,
                "tier": tier,
                "type": eff_type,
                "node": child,
            }
        else:
            _collect_tree(child, child_path, current_type, token_map, group_paths, findings)


def _iter_references(value: Any, subpath: str = "$value") -> list[tuple[str, str, str]]:
    """Extract all alias/pointer references from a token value.

    Returns list of `(subpath, kind, raw_ref)` where `kind` is `'alias'` or `'ref'`.
    """
    refs: list[tuple[str, str, str]] = []
    if isinstance(value, str):
        m = _ALIAS_RE.match(value.strip())
        if m:
            refs.append((subpath, "alias", m.group(1).strip()))
    elif isinstance(value, dict):
        if "$ref" in value and isinstance(value["$ref"], str):
            refs.append((f"{subpath}.$ref", "ref", value["$ref"].strip()))
        else:
            for k, v in value.items():
                refs.extend(_iter_references(v, f"{subpath}.{k}"))
    elif isinstance(value, list):
        for i, item in enumerate(value):
            refs.extend(_iter_references(item, f"{subpath}[{i}]"))
    return refs


def _is_alias_or_ref(value: Any) -> bool:
    if isinstance(value, str) and _ALIAS_RE.match(value.strip()):
        return True
    if isinstance(value, dict) and "$ref" in value and isinstance(value["$ref"], str):
        return True
    return False


def _validate_dimension_value(val: Any) -> str | None:
    if not isinstance(val, dict):
        return f"Expected structured dimension {{value, unit}}, got {val!r}"
    if not _is_number(val.get("value")):
        return f"Dimension 'value' must be a number, got {val.get('value')!r}"
    if val.get("unit") not in ("px", "rem"):
        return f"Dimension 'unit' must be 'px' or 'rem', got {val.get('unit')!r}"
    return None


def _validate_duration_value(val: Any) -> str | None:
    if not isinstance(val, dict):
        return f"Expected structured duration {{value, unit}}, got {val!r}"
    if not _is_number(val.get("value")):
        return f"Duration 'value' must be a number, got {val.get('value')!r}"
    if val.get("unit") not in ("ms", "s"):
        return f"Duration 'unit' must be 'ms' or 's', got {val.get('unit')!r}"
    return None


def _validate_color_value(val: Any) -> tuple[str | None, bool]:
    """Return `(dtcg_error, missing_oklch_hex_fallback)`."""
    if not isinstance(val, dict):
        return (f"Expected structured DTCG color object {{colorSpace, components, ...}}, got {val!r}", False)
    cs = val.get("colorSpace")
    if not isinstance(cs, str) or cs not in VALID_COLOR_SPACES:
        return (f"Invalid or missing colorSpace: {cs!r}", False)
    comps = val.get("components")
    if (
        not isinstance(comps, list)
        or len(comps) != 3
        or not all(_is_number(c) or c == "none" for c in comps)
    ):
        return (f"Color 'components' must be a 3-element list of numbers or 'none', got {comps!r}", False)
    if "alpha" in val:
        alpha = val["alpha"]
        if not _is_number(alpha) or not (0.0 <= float(alpha) <= 1.0):
            return (f"Color 'alpha' must be a number in [0, 1], got {alpha!r}", False)
    hex_val = val.get("hex")
    if hex_val is not None and (not isinstance(hex_val, str) or not _HEX6_RE.match(hex_val)):
        return (f"Color 'hex' must be a 6-digit #rrggbb string, got {hex_val!r}", False)
    missing_oklch_hex = cs == "oklch" and not isinstance(hex_val, str)
    return (None, missing_oklch_hex)


def _validate_cubic_bezier_value(val: Any) -> str | None:
    if not isinstance(val, list) or len(val) != 4 or not all(_is_number(n) for n in val):
        return f"cubicBezier must be a 4-number array, got {val!r}"
    if not (0.0 <= float(val[0]) <= 1.0 and 0.0 <= float(val[2]) <= 1.0):
        return f"cubicBezier x1/x2 control points must be in [0, 1], got {val!r}"
    return None


def _validate_font_family_value(val: Any) -> str | None:
    if isinstance(val, str) and val.strip():
        return None
    if isinstance(val, list) and val and all(isinstance(x, str) and x.strip() for x in val):
        return None
    return f"fontFamily must be a non-empty string or list[str], got {val!r}"


def _validate_font_weight_value(val: Any) -> str | None:
    if _is_int(val) and 1 <= val <= 1000:
        return None
    if isinstance(val, str) and val.lower() in VALID_FONT_WEIGHT_KEYWORDS:
        return None
    return f"fontWeight must be an integer 1..1000 or valid keyword, got {val!r}"


def _validate_stroke_style_value(val: Any) -> str | None:
    if isinstance(val, str) and val in VALID_STROKE_STYLES:
        return None
    if isinstance(val, dict):
        dash = val.get("dashArray")
        cap = val.get("lineCap")
        if (
            isinstance(dash, list)
            and dash
            and all(_is_alias_or_ref(d) or _validate_dimension_value(d) is None for d in dash)
            and cap in VALID_LINE_CAPS
        ):
            return None
    return f"strokeStyle must be a valid keyword or {{dashArray, lineCap}} object, got {val!r}"


def _validate_typed_value(
    token_type: str,
    val: Any,
    location: str,
    findings: list[Finding],
) -> None:
    if _is_alias_or_ref(val):
        return

    err: str | None = None
    if token_type == "dimension":
        err = _validate_dimension_value(val)
    elif token_type == "duration":
        err = _validate_duration_value(val)
    elif token_type == "color":
        err, missing_hex = _validate_color_value(val)
        if missing_hex:
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D08",
                    authority="plugin-policy",
                    location=location,
                    severity="high",
                    expected="OKLCH color token with 6-digit #rrggbb hex fallback",
                    observed=f"OKLCH color token at {location} is missing 'hex' fallback",
                    remedy="Add a gamut-mapped 6-digit 'hex' fallback to the OKLCH color $value.",
                )
            )
    elif token_type == "cubicBezier":
        err = _validate_cubic_bezier_value(val)
    elif token_type == "number":
        if not _is_number(val):
            err = f"Expected numeric value, got {val!r}"
    elif token_type == "fontFamily":
        err = _validate_font_family_value(val)
    elif token_type == "fontWeight":
        err = _validate_font_weight_value(val)
    elif token_type == "strokeStyle":
        err = _validate_stroke_style_value(val)
    elif token_type == "typography":
        if not isinstance(val, dict):
            err = f"Expected typography composite object, got {val!r}"
        else:
            sub_specs = {
                "fontFamily": "fontFamily",
                "fontSize": "dimension",
                "fontWeight": "fontWeight",
                "letterSpacing": "dimension",
                "lineHeight": "number",
            }
            missing = [k for k in sub_specs if k not in val]
            if missing:
                err = f"Typography composite missing required keys: {missing}"
            else:
                for sub_key, sub_type in sub_specs.items():
                    _validate_typed_value(sub_type, val[sub_key], f"{location}.{sub_key}", findings)
    elif token_type == "shadow":
        layers = val if isinstance(val, list) else [val]
        if not layers or not all(isinstance(layer, dict) for layer in layers):
            err = f"Expected shadow composite object or non-empty array of shadow objects, got {val!r}"
        else:
            for idx, layer in enumerate(layers):
                layer_loc = f"{location}[{idx}]" if isinstance(val, list) else location
                sub_specs = {
                    "color": "color",
                    "offsetX": "dimension",
                    "offsetY": "dimension",
                    "blur": "dimension",
                    "spread": "dimension",
                }
                missing = [k for k in sub_specs if k not in layer]
                if missing:
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            rule_id="D07",
                            authority="DTCG",
                            location=layer_loc,
                            severity="medium",
                            expected=f"Shadow composite with keys {sorted(sub_specs.keys())}",
                            observed=f"Shadow composite missing required keys: {missing}",
                            remedy="Provide all required shadow composite properties.",
                        )
                    )
                    continue
                if "inset" in layer and not isinstance(layer["inset"], bool):
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            rule_id="D07",
                            authority="DTCG",
                            location=f"{layer_loc}.inset",
                            severity="medium",
                            expected="boolean",
                            observed=repr(layer["inset"]),
                            remedy="Set shadow 'inset' to true or false.",
                        )
                    )
                for sub_key, sub_type in sub_specs.items():
                    _validate_typed_value(sub_type, layer[sub_key], f"{layer_loc}.{sub_key}", findings)
    elif token_type == "border":
        if not isinstance(val, dict):
            err = f"Expected border composite object, got {val!r}"
        else:
            sub_specs = {"color": "color", "width": "dimension", "style": "strokeStyle"}
            missing = [k for k in sub_specs if k not in val]
            if missing:
                err = f"Border composite missing required keys: {missing}"
            else:
                for sub_key, sub_type in sub_specs.items():
                    _validate_typed_value(sub_type, val[sub_key], f"{location}.{sub_key}", findings)
    elif token_type == "transition":
        if not isinstance(val, dict):
            err = f"Expected transition composite object, got {val!r}"
        else:
            sub_specs = {
                "duration": "duration",
                "delay": "duration",
                "timingFunction": "cubicBezier",
            }
            missing = [k for k in sub_specs if k not in val]
            if missing:
                err = f"Transition composite missing required keys: {missing}"
            else:
                for sub_key, sub_type in sub_specs.items():
                    _validate_typed_value(sub_type, val[sub_key], f"{location}.{sub_key}", findings)

    if err is not None:
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D07",
                authority="DTCG",
                location=location,
                severity="medium",
                expected=f"Valid DTCG 2025.10 '{token_type}' value",
                observed=err,
                remedy=f"Update {location} to match the DTCG 2025.10 '{token_type}' value schema.",
            )
        )


def validate_tokens(tokens: dict[str, Any]) -> list[Finding]:
    """Validate a DTCG 2025.10 token tree without mutating `tokens`."""
    findings: list[Finding] = []
    if not isinstance(tokens, dict):
        findings.append(
            _make_finding(
                1,
                rule_id="D06",
                authority="DTCG",
                location="$",
                severity="high",
                expected="JSON object root",
                observed=type(tokens).__name__,
                remedy="Provide a JSON object as the root of design-tokens.json.",
            )
        )
        return findings

    # 1. Root $metadata check (D05) without mutating input
    if "$metadata" in tokens:
        findings.append(
            _make_finding(
                len(findings) + 1,
                rule_id="D05",
                authority="plugin-policy",
                location="$.$metadata",
                severity="high",
                expected=f"Metadata stored under $extensions['{METADATA_EXTENSION_KEY}'] without root $metadata",
                observed="Legacy root $metadata property present (rejected by DTCG 2025.10 format schema)",
                remedy="Migrate root $metadata into $extensions['com.design-system.metadata'] using migrate_metadata().",
            )
        )
        exts = tokens.get("$extensions")
        if isinstance(exts, dict) and METADATA_EXTENSION_KEY in exts:
            for conflict_key in _diff_metadata(tokens["$metadata"], exts[METADATA_EXTENSION_KEY]):
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id="D05",
                        authority="plugin-policy",
                        location=f"$.$metadata.{conflict_key}",
                        severity="high",
                        expected=f"Consistent metadata value for '{conflict_key}'",
                        observed=f"Conflicting metadata key '{conflict_key}' between root $metadata and $extensions['{METADATA_EXTENSION_KEY}']",
                        remedy=f"Reconcile conflicting metadata key '{conflict_key}' before migrating.",
                    )
                )

    # 2. Collect tokens and groups, checking key syntax, node exclusivity, $root, $extends
    token_map: dict[tuple[str, ...], dict[str, Any]] = {}
    group_paths: set[tuple[str, ...]] = set()
    _collect_tree(tokens, [], None, token_map, group_paths, findings)

    # Build direct alias adjacency for cycle detection and type inference
    adjacency: dict[tuple[str, ...], list[tuple[str, tuple[str, ...]]]] = {
        t_path: [] for t_path in token_map
    }

    # 3. Validate references (aliases, $ref, mode overrides) and three-tier policy
    for t_path, info in token_map.items():
        node = info["node"]
        dot_path = info["dotPath"]
        src_tier = info["tier"]

        refs = _iter_references(node["$value"], "$value")
        modes_ext = (
            node.get("$extensions", {}).get(MODES_EXTENSION_KEY)
            if isinstance(node.get("$extensions"), dict)
            else None
        )
        if isinstance(modes_ext, dict):
            for mode_name, mode_val in modes_ext.items():
                refs.extend(_iter_references(mode_val, f"$extensions.{MODES_EXTENSION_KEY}.{mode_name}"))

        for subpath, ref_kind, raw_ref in refs:
            ref_loc = f"{dot_path}.{subpath}"
            if ref_kind == "ref":
                if not (raw_ref.startswith("#/") or raw_ref.startswith("/")):
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            rule_id="D12",
                            authority="DTCG",
                            location=ref_loc,
                            severity="info",
                            expected="Internal JSON Pointer reference (#/...)",
                            observed=f"External $ref pointer {raw_ref!r} preserved without silent coercion",
                            remedy="Resolve external $ref pointers explicitly before downstream export.",
                            verification="unverified",
                            classification="unknown",
                        )
                    )
                    continue
                try:
                    target_segs, _ = _parse_pointer_to_segments(raw_ref)
                except ValueError as exc:
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            rule_id="D12",
                            authority="DTCG",
                            location=ref_loc,
                            severity="high",
                            expected="Valid JSON Pointer syntax",
                            observed=str(exc),
                            remedy="Fix malformed JSON Pointer in $ref.",
                        )
                    )
                    continue
            else:
                target_segs = [p for p in raw_ref.split(".") if p]

            target_tuple = tuple(target_segs)
            if target_tuple not in token_map:
                if target_tuple in group_paths:
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            rule_id="D12",
                            authority="DTCG",
                            location=ref_loc,
                            severity="high",
                            expected="Alias pointing to a token node with $value",
                            observed=f"Alias {raw_ref!r} targets a group rather than a token",
                            remedy="Point the alias to a concrete token leaf node.",
                        )
                    )
                else:
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            rule_id="D12",
                            authority="DTCG",
                            location=ref_loc,
                            severity="high",
                            expected="Alias pointing to an existing token",
                            observed=f"Dangling/missing alias target {raw_ref!r}",
                            remedy="Update the alias to reference an existing token path.",
                        )
                    )
                continue

            adjacency[t_path].append((ref_loc, target_tuple))

            # Three-tier unidirectional policy (plugin-policy, D11)
            dst_tier = token_map[target_tuple]["tier"]
            if src_tier == "primitive":
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id="D11",
                        authority="plugin-policy",
                        location=ref_loc,
                        severity="high",
                        expected="Tier 1 primitive token holding a raw value without aliases",
                        observed=f"Tier 1 primitive token {dot_path} references {raw_ref!r}",
                        remedy="Replace Tier 1 alias with a raw primitive value.",
                    )
                )
            elif src_tier == "semantic" and dst_tier == "component":
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id="D11",
                        authority="plugin-policy",
                        location=ref_loc,
                        severity="high",
                        expected="Tier 2 semantic token referencing primitive or semantic tokens only",
                        observed=f"Tier 2 semantic token {dot_path} references Tier 3 component token {raw_ref!r}",
                        remedy="Point semantic tokens to Tier 1 primitive or Tier 2 semantic tokens.",
                    )
                )
            elif src_tier == "component" and dst_tier == "primitive":
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        rule_id="D11",
                        authority="plugin-policy",
                        location=ref_loc,
                        severity="high",
                        expected="Tier 3 component token referencing Tier 2 semantic tokens",
                        observed=f"Tier 3 component token {dot_path} bypasses semantic tier to reference primitive {raw_ref!r}",
                        remedy="Reference a Tier 2 semantic token instead of a Tier 1 primitive token.",
                    )
                )

    # 4. Cycle detection across alias graph (D12)
    reported_cycles: set[tuple[tuple[str, ...], ...]] = set()
    state: dict[tuple[str, ...], int] = {}  # 0=unvisited, 1=visiting, 2=done

    def _dfs_cycle(curr: tuple[str, ...], stack: list[tuple[str, ...]]) -> None:
        state[curr] = 1
        for ref_loc, nxt in adjacency.get(curr, []):
            nxt_state = state.get(nxt, 0)
            if nxt_state == 1:
                cycle_start = stack.index(nxt)
                cycle_nodes = stack[cycle_start:]
                canonical = tuple(sorted(cycle_nodes))
                if canonical not in reported_cycles:
                    reported_cycles.add(canonical)
                    chain = " -> ".join(".".join(p) for p in [*cycle_nodes, nxt])
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            rule_id="D12",
                            authority="DTCG",
                            location=ref_loc,
                            severity="high",
                            expected="Acyclic token alias graph",
                            observed=f"Circular alias cycle detected: {chain}",
                            remedy="Break the circular alias cycle so all references terminate at a concrete token.",
                        )
                    )
            elif nxt_state == 0:
                _dfs_cycle(nxt, [*stack, nxt])
        state[curr] = 2

    for t_path in token_map:
        if state.get(t_path, 0) == 0:
            _dfs_cycle(t_path, [t_path])

    # 5. Effective $type and structured value validation
    def _infer_type(t_path: tuple[str, ...], seen: set[tuple[str, ...]]) -> str | None:
        eff = token_map[t_path]["type"]
        if eff is not None:
            return eff
        if t_path in seen:
            return None
        val = token_map[t_path]["node"]["$value"]
        if _is_alias_or_ref(val):
            raw_ref = val["$ref"] if isinstance(val, dict) else val
            try:
                target_segs, _ = _parse_pointer_to_segments(raw_ref)
            except ValueError:
                return None
            target_tuple = tuple(target_segs)
            if target_tuple in token_map:
                return _infer_type(target_tuple, seen | {t_path})
        return None

    for t_path, info in token_map.items():
        eff_type = _infer_type(t_path, set())
        dot_path = info["dotPath"]
        if eff_type is None:
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    rule_id="D07",
                    authority="DTCG",
                    location=dot_path,
                    severity="medium",
                    expected="Explicit or inherited $type on token",
                    observed=f"Token {dot_path} has no explicit or inherited $type",
                    remedy="Add $type to the token or an ancestor group.",
                )
            )
            continue

        _validate_typed_value(eff_type, info["node"]["$value"], f"{dot_path}.$value", findings)

    return findings


def _format_css_value(token_type: str | None, value: Any, color_standard: str) -> str:
    """Format a resolved concrete DTCG token value into a CSS property value string."""
    if token_type == "color" and isinstance(value, (dict, str)):
        parsed = parse_color(value)
        alpha = parsed["alpha"]
        if alpha < 1.0:
            r8, g8, b8 = (max(0, min(255, round(ch * 255.0))) for ch in parsed["srgb"])
            return f"rgba({r8}, {g8}, {b8}, {alpha})"
        if color_standard == "HEX":
            return parsed["hex"]
        if color_standard == "RGB":
            return parsed["rgb_css"]
        return parsed["oklch_css"]

    if token_type in ("dimension", "duration") and isinstance(value, dict):
        return f"{value['value']}{value['unit']}"

    if token_type == "cubicBezier" and isinstance(value, list) and len(value) == 4:
        return f"cubic-bezier({value[0]}, {value[1]}, {value[2]}, {value[3]})"

    if token_type == "fontFamily":
        if isinstance(value, list):
            return ", ".join(f'"{f}"' if " " in f else f for f in value)
        return str(value)

    if token_type == "shadow":
        layers = value if isinstance(value, list) else [value]
        parts: list[str] = []
        for layer in layers:
            if not isinstance(layer, dict):
                continue
            inset = "inset " if layer.get("inset") else ""
            ox = _format_css_value("dimension", layer["offsetX"], color_standard)
            oy = _format_css_value("dimension", layer["offsetY"], color_standard)
            bl = _format_css_value("dimension", layer["blur"], color_standard)
            sp = _format_css_value("dimension", layer["spread"], color_standard)
            col = _format_css_value("color", layer["color"], color_standard)
            parts.append(f"{inset}{ox} {oy} {bl} {sp} {col}")
        return ", ".join(parts)

    if token_type == "border" and isinstance(value, dict):
        width = _format_css_value("dimension", value["width"], color_standard)
        style = value["style"] if isinstance(value["style"], str) else "solid"
        col = _format_css_value("color", value["color"], color_standard)
        return f"{width} {style} {col}"

    if token_type == "transition" and isinstance(value, dict):
        dur = _format_css_value("duration", value["duration"], color_standard)
        timing = _format_css_value("cubicBezier", value["timingFunction"], color_standard)
        delay = _format_css_value("duration", value["delay"], color_standard)
        return f"{dur} {timing} {delay}"

    if token_type == "typography" and isinstance(value, dict):
        weight = value.get("fontWeight", 400)
        size = _format_css_value("dimension", value["fontSize"], color_standard)
        lh = value.get("lineHeight", 1.5)
        fam = _format_css_value("fontFamily", value["fontFamily"], color_standard)
        return f"{weight} {size}/{lh} {fam}"

    if isinstance(value, dict) and "value" in value and "unit" in value:
        return f"{value['value']}{value['unit']}"

    return str(value)


def _get_color_standard(tokens: dict[str, Any]) -> str:
    exts = tokens.get("$extensions")
    if isinstance(exts, dict):
        meta = exts.get(METADATA_EXTENSION_KEY)
        if isinstance(meta, dict) and isinstance(meta.get("colorStandard"), str):
            return meta["colorStandard"]
    legacy_meta = tokens.get("$metadata")
    if isinstance(legacy_meta, dict) and isinstance(legacy_meta.get("colorStandard"), str):
        return legacy_meta["colorStandard"]
    return "OKLCH"


def compile_css_variables(tokens: dict[str, Any]) -> str:
    """Compile tokens into `:root` (light) and `[data-theme="dark"]` CSS custom properties.

    Preserves `var(--...)` alias references whenever the target token is compiled.
    """
    color_standard = _get_color_standard(tokens)
    token_map: dict[tuple[str, ...], dict[str, Any]] = {}
    group_paths: set[tuple[str, ...]] = set()
    _collect_tree(tokens, [], None, token_map, group_paths, [])

    # Build CSS custom property names (use --<leaf> when unique, otherwise --<full-path>)
    leaf_counts: dict[str, int] = {}
    ordered_paths: list[tuple[str, ...]] = []
    for tier in TIERS:
        for t_path in token_map:
            if t_path and t_path[0] == tier:
                ordered_paths.append(t_path)
                leaf = t_path[-1]
                leaf_counts[leaf] = leaf_counts.get(leaf, 0) + 1

    var_names: dict[tuple[str, ...], str] = {}
    for t_path in ordered_paths:
        leaf = t_path[-1]
        name = leaf if leaf_counts[leaf] == 1 else "-".join(t_path)
        var_names[t_path] = f"--{name}"

    def _raw_to_css(t_path: tuple[str, ...], raw_val: Any, token_type: str | None, mode: str) -> str:
        if _is_alias_or_ref(raw_val):
            ref_str = raw_val["$ref"] if isinstance(raw_val, dict) else raw_val
            try:
                target_segs, _ = _parse_pointer_to_segments(ref_str)
                target_tuple = tuple(target_segs)
                if target_tuple in var_names:
                    return f"var({var_names[target_tuple]})"
            except ValueError:
                pass
        resolved = resolve_token(tokens, ".".join(t_path), mode=mode)
        return _format_css_value(token_type, resolved, color_standard)

    light_lines: list[str] = []
    dark_lines: list[str] = []

    for t_path in ordered_paths:
        info = token_map[t_path]
        node = info["node"]
        t_type = info["type"]
        css_var = var_names[t_path]

        raw_light = _extract_mode_value(node, "light")
        raw_dark = _extract_mode_value(node, "dark")

        light_css = _raw_to_css(t_path, raw_light, t_type, "light")
        dark_css = _raw_to_css(t_path, raw_dark, t_type, "dark")

        light_lines.append(f"  {css_var}: {light_css};")
        if dark_css != light_css:
            dark_lines.append(f"  {css_var}: {dark_css};")

    return (
        ":root {\n"
        + "\n".join(light_lines)
        + "\n}\n\n[data-theme=\"dark\"] {\n"
        + "\n".join(dark_lines)
        + "\n}\n\n@media (prefers-reduced-motion: reduce) {\n"
        "  *, *::before, *::after {\n"
        "    animation-duration: 0.01ms !important;\n"
        "    animation-iteration-count: 1 !important;\n"
        "    transition-duration: 0.01ms !important;\n"
        "    scroll-behavior: auto !important;\n"
        "  }\n"
        "}\n"
    )
