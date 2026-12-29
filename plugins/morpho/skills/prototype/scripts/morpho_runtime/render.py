"""Shared neutral tonal viewer shell renderer and DESIGN.md serializer."""

from __future__ import annotations

import html as _html
import json
import re
from pathlib import Path
from typing import Any

from .color import evaluate_contrast_pair, parse_color
from .tokens import (
    METADATA_EXTENSION_KEY,
    compile_css_variables,
    resolve_token,
)

SHELL_REVISION = "2.0.0"
VALID_VIEWER_KINDS = ("design", "component", "prototype")

OWNED_TOKENS_MARKERS: tuple[str, str] = (
    "<!-- morpho:owned:tokens:start -->",
    "<!-- morpho:owned:tokens:end -->",
)
OWNED_SECTIONS_MARKERS: tuple[str, str] = (
    "<!-- morpho:owned:sections:start -->",
    "<!-- morpho:owned:sections:end -->",
)

_TEMPLATES_DIR = Path(__file__).resolve().parents[2] / "templates"

_DESIGN_NAV_ITEMS: tuple[tuple[str, str], ...] = (
    ("#layer-1-identity", "Specifications"),
    ("#layer-2-color", "Color"),
    ("#layer-3-typography", "Typography"),
    ("#layer-4-spacing", "Spacing"),
    ("#layer-5-shape", "Shape"),
    ("#layer-6-elevation", "Elevation"),
    ("#layer-7-motion", "Motion"),
    ("#layer-8-opacity", "Opacity"),
    ("#layer-9-sizing", "Sizing"),
    ("#layer-10-components", "Components"),
)

_DEFAULT_COMPONENT_TABS: tuple[tuple[str, str], ...] = (
    ("tab-properties", "Properties"),
    ("tab-anatomy", "Anatomy"),
    ("tab-layout", "Layout"),
    ("tab-spacing", "Spacing"),
    ("tab-behaviors", "Behaviors"),
)

_DEFAULT_PROTOTYPE_TABS: tuple[tuple[str, str], ...] = (
    ("tab-interactive", "Interactive"),
    ("tab-states", "States"),
    ("tab-specs", "Specs"),
)

_ALIAS_RE = re.compile(r"^\{([a-zA-Z0-9._-]+)\}$")


def _esc(value: Any) -> str:
    return _html.escape(str(value if value is not None else ""), quote=True)


def _humanize_slug(slug: str) -> str:
    return " ".join(part.capitalize() for part in str(slug).replace("_", "-").split("-") if part) or str(slug)


def _safe_font_family_css(font_family_val: Any) -> str:
    if isinstance(font_family_val, list):
        parts = []
        for item in font_family_val:
            s = str(item).strip().strip('"').strip("'")
            parts.append(f"'{s}'" if " " in s else s)
        return ", ".join(parts)
    return str(font_family_val).replace('"', "'")


def _get_metadata(tokens: dict[str, Any]) -> dict[str, Any]:
    exts = tokens.get("$extensions")
    if isinstance(exts, dict) and isinstance(exts.get(METADATA_EXTENSION_KEY), dict):
        return exts[METADATA_EXTENSION_KEY]
    legacy = tokens.get("$metadata")
    if isinstance(legacy, dict):
        return legacy
    return {}


def _layer_status(layers: dict[str, Any], slug: str, default: str = "missing") -> str:
    state = layers.get(slug)
    if isinstance(state, dict) and isinstance(state.get("status"), str):
        return state["status"]
    return default


def _format_dim(val: Any) -> str:
    if isinstance(val, dict) and "value" in val and "unit" in val:
        num = val["value"]
        num_str = str(int(num)) if isinstance(num, (int, float)) and float(num).is_integer() else str(num)
        return f"{num_str}{val['unit']}"
    return str(val)


def _dim_to_px(val: Any) -> float | None:
    if isinstance(val, dict) and "value" in val:
        try:
            num = float(val["value"])
        except (TypeError, ValueError):
            return None
        unit = str(val.get("unit", "px")).lower()
        if unit == "rem":
            return num * 16.0
        return num
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        return float(val)
    if isinstance(val, str):
        m = re.match(r"^\s*(-?\d+(?:\.\d+)?)\s*(px|rem|ms|s)?\s*$", val)
        if m:
            num = float(m.group(1))
            unit = (m.group(2) or "px").lower()
            if unit == "rem":
                return num * 16.0
            if unit == "s":
                return num * 1000.0
            return num
    return None


def _duration_to_ms(val: Any) -> float | None:
    if isinstance(val, dict) and "value" in val:
        try:
            num = float(val["value"])
        except (TypeError, ValueError):
            return None
        unit = str(val.get("unit", "ms")).lower()
        return num * 1000.0 if unit == "s" else num
    return _dim_to_px(val)


def _pill_number(val: Any) -> str:
    if isinstance(val, dict) and "value" in val:
        num = val["value"]
        unit = str(val.get("unit", "px"))
        num_str = str(int(num)) if isinstance(num, (int, float)) and float(num).is_integer() else str(num)
        return num_str if unit == "px" else f"{num_str}{unit}"
    if isinstance(val, float) and val.is_integer():
        return str(int(val))
    return str(val)


def _extract_alias_leaf(raw_val: Any) -> str | None:
    if isinstance(raw_val, str):
        m = _ALIAS_RE.match(raw_val.strip())
        if m:
            return m.group(1).split(".")[-1]
    return None


def _format_shadow_css(val: Any) -> tuple[str, list[str]]:
    """Format a DTCG shadow dict or list of shadow dicts into CSS box-shadow and spec tags."""
    layers = val if isinstance(val, list) else ([val] if isinstance(val, dict) else [])
    css_parts: list[str] = []
    specs: list[str] = []
    for idx, layer in enumerate(layers):
        if not isinstance(layer, dict):
            continue
        ox = _format_dim(layer.get("offsetX", {"value": 0, "unit": "px"}))
        oy = _format_dim(layer.get("offsetY", {"value": 0, "unit": "px"}))
        blur = _format_dim(layer.get("blur", {"value": 0, "unit": "px"}))
        spread = _format_dim(layer.get("spread", {"value": 0, "unit": "px"}))
        inset = bool(layer.get("inset", False))
        color_raw = layer.get("color", "#000000")
        alpha = 1.0
        r = g = b = 0
        try:
            parsed = parse_color(color_raw)
            r, g, b = parsed["rgb"]
            alpha = float(parsed.get("alpha", 1.0))
            if isinstance(color_raw, dict) and "alpha" in color_raw:
                alpha = float(color_raw["alpha"])
        except (ValueError, KeyError, TypeError):
            if isinstance(color_raw, dict) and "alpha" in color_raw:
                try:
                    alpha = float(color_raw["alpha"])
                except (TypeError, ValueError):
                    alpha = 1.0
        color_css = f"rgba({r}, {g}, {b}, {alpha:g})"
        prefix = "inset " if inset else ""
        css_parts.append(f"{prefix}{ox} {oy} {blur} {spread} {color_css}")
        if idx == 0:
            if ox != "0px":
                specs.append(f"x: {ox}")
            specs.append(f"y: {oy}")
            specs.append(f"blur: {blur}")
            if spread != "0px":
                specs.append(f"spread: {spread}")
            specs.append(f"alpha: {round(alpha * 100)}%")
            if inset:
                specs.append("inset")
    if len(layers) > 1:
        specs.append(f"{len(layers)} layers")
    return (", ".join(css_parts) or "none"), specs


def _classify_bezier(pts: list[float]) -> str:
    x1, y1, x2, y2 = pts
    if abs(x1 - y1) < 1e-3 and abs(x2 - y2) < 1e-3:
        return "Linear (constant velocity)"
    if y1 < 0 or y1 > 1 or y2 < 0 or y2 > 1:
        return "Overshoot (spring-like settle)"
    if x1 <= 0.25 and y1 <= 0.1 and x2 <= 0.45 and y2 >= 0.9:
        return "Decelerate (fast out, gradual settle)"
    if x1 >= 0.35 and y1 <= 0.1 and x2 >= 0.85 and y2 <= 0.9:
        return "Accelerate (gradual start, fast exit)"
    if x1 >= 0.3 and x2 <= 0.7:
        return "Ease-in-out (symmetric)"
    return "Custom cubic-bezier"


def _inactive_layer_html(status: str, label: str = "") -> str:
    if status == "omitted":
        msg = "Omitted (Optional Layer)"
    elif status == "draft":
        msg = "Draft"
    else:
        msg = "Missing (Not Yet Created)"
    suffix = f" {label}" if label else ""
    return f'<div class="subband subband--padded"><p class="section-body-copy">{_esc(msg)}{_esc(suffix)}</p></div>'


def _count_label(n: int, singular: str, plural: str | None = None) -> str:
    p = plural or f"{singular}s"
    return f"{n} {singular if n == 1 else p}"


def _render_spacing_section(tokens: dict[str, Any], ns: str, status: str) -> str:
    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}
    prim_sp = prim.get("spacing", {}) if isinstance(prim.get("spacing"), dict) else {}
    sem_sp = sem.get("spacing", {}) if isinstance(sem.get("spacing"), dict) else {}

    if status != "current" or (not prim_sp and not sem_sp):
        return (
            '<section id="layer-4-spacing" class="band-wrap"><div class="band-inner">'
            '<div class="section-intro"><h2 class="section-title">Spacing, Layout &amp; Z-Index</h2></div>'
            f'{_inactive_layer_html(status)}'
            '</div></section>'
        )

    spacing_dims: list[tuple[float, str, str, Any]] = []
    zindex_nums: list[tuple[float, str, str, Any]] = []
    for k, v in prim_sp.items():
        if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
            continue
        tok_type = v.get("$type", prim_sp.get("$type", ""))
        short = k.replace(f"{ns}-spacing-", "")
        raw_v = v["$value"]
        if tok_type == "number" or "zindex" in k.lower() or "z-index" in k.lower():
            try:
                num = float(raw_v)
            except (TypeError, ValueError):
                num = 0.0
            zindex_nums.append((num, k, short, raw_v))
        else:
            px = _dim_to_px(raw_v)
            spacing_dims.append((px if px is not None else 0.0, k, short, raw_v))

    layout_dims: list[tuple[str, str, Any]] = []
    for k, v in sem_sp.items():
        if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
            continue
        tok_type = v.get("$type", sem_sp.get("$type", ""))
        short = k.replace(f"{ns}-spacing-", "")
        try:
            resolved = resolve_token(tokens, f"semantic.spacing.{k}", mode="light")
        except ValueError:
            resolved = v["$value"]
        if tok_type == "number" or "zindex" in k.lower() or "z-index" in k.lower():
            try:
                num = float(resolved)
            except (TypeError, ValueError):
                num = 0.0
            zindex_nums.append((num, k, short, resolved))
        else:
            layout_dims.append((k, short, resolved))

    spacing_dims.sort(key=lambda item: (item[0], item[2]))
    zindex_nums.sort(key=lambda item: (item[0], item[2]))

    subbands: list[str] = []

    if spacing_dims:
        cells: list[str] = []
        for px, k, short, raw_v in spacing_dims:
            val_txt = _format_dim(raw_v)
            pill_txt = _pill_number(raw_v)
            gap_cls = "sp-gap sp-gap--zero" if px == 0 else "sp-gap"
            label_name = short if short.startswith("spacing-") else f"spacing-{short}"
            cells.append(
                '<div class="specimen">'
                f'<div class="specimen-head"><h4 class="specimen-name">{_esc(label_name)}</h4>'
                f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
                '<div class="spec-stage">'
                '<span class="m-dir-glyph" aria-hidden="true">&#8862;&rarr;</span>'
                '<div class="sp-frame">'
                '<span class="sp-box">A</span>'
                f'<span class="{gap_cls}" style="--specimen-space:var(--{_esc(k)})">'
                '<span class="sp-gap__guide" aria-hidden="true"></span>'
                f'<span class="m-pill m-pill--orange sp-gap__pill">{_esc(pill_txt)}</span>'
                '</span>'
                '<span class="sp-box">B</span>'
                '</div></div></div>'
            )
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            '<h3 class="spec-subband__title">Spacing Scale</h3>'
            f'<span class="spec-subband__meta">{_count_label(len(spacing_dims), "token")}</span>'
            '</div>'
            f'<div class="specimen-grid spacing-grid">{"".join(cells)}</div>'
            '</div>'
        )

    if layout_dims:
        ly_cells: list[str] = []
        for k, short, resolved in layout_dims:
            val_txt = _format_dim(resolved)
            pill_txt = _pill_number(resolved)
            ly_cells.append(
                '<div class="specimen">'
                f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)} (columns)</h4>'
                f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
                '<div class="spec-stage">'
                '<span class="m-dir-glyph" aria-hidden="true">&#8862;&rarr;</span>'
                f'<div class="ly-frame ly-frame--row" style="--specimen-gutter:var(--{_esc(k)})">'
                f'<span class="m-pill m-pill--green ly-pad-tag">{_esc(pill_txt)}</span>'
                f'<span class="m-pill m-pill--green ly-pad-tag ly-pad-tag--right">{_esc(pill_txt)}</span>'
                '<div class="ly-col-box"><span>Col 1</span><span class="ly-col-box__fill">&larr;Fill&rarr;</span></div>'
                f'<div class="ly-gutter-v"><span class="m-pill m-pill--orange">{_esc(pill_txt)}</span></div>'
                '<div class="ly-col-box"><span>Col 2</span><span class="ly-col-box__fill">&larr;Fill&rarr;</span></div>'
                f'<div class="ly-gutter-v"><span class="m-pill m-pill--orange">{_esc(pill_txt)}</span></div>'
                '<div class="ly-col-box"><span>Col 3</span><span class="ly-col-box__fill">&larr;Fill&rarr;</span></div>'
                '</div></div></div>'
                '<div class="specimen">'
                f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)} (stack)</h4>'
                f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
                '<div class="spec-stage">'
                '<span class="m-dir-glyph" aria-hidden="true">&#8862;&darr;</span>'
                f'<div class="ly-frame ly-frame--col" style="--specimen-gutter:var(--{_esc(k)})">'
                f'<span class="m-pill m-pill--green ly-pad-tag">{_esc(pill_txt)}</span>'
                '<div class="ly-row-box"><span>Row 1</span><span class="ly-col-box__fill">&larr;Fill&rarr;</span></div>'
                f'<div class="ly-gutter-h"><span class="m-pill m-pill--orange">{_esc(pill_txt)}</span></div>'
                '<div class="ly-row-box"><span>Row 2</span><span class="ly-col-box__fill">&larr;Fill&rarr;</span></div>'
                f'<div class="ly-gutter-h"><span class="m-pill m-pill--orange">{_esc(pill_txt)}</span></div>'
                '<div class="ly-row-box"><span>Row 3</span><span class="ly-col-box__fill">&larr;Fill&rarr;</span></div>'
                '</div></div></div>'
            )
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            '<h3 class="spec-subband__title">Layout</h3>'
            f'<span class="spec-subband__meta">{_count_label(len(layout_dims), "token")}</span>'
            '</div>'
            f'<div class="specimen-grid layout-grid">{"".join(ly_cells)}</div>'
            '</div>'
        )

    if zindex_nums:
        zi_cells: list[str] = []
        total_z = len(zindex_nums)
        # Render a 3-plane reference stack (or N-plane clamped to 4) highlighting the active stratum
        for idx, (num, k, short, raw_v) in enumerate(zindex_nums):
            val_txt = str(int(num)) if float(num).is_integer() else str(num)
            label_pretty = _humanize_slug(short.replace("zindex-", "").replace("z-index-", ""))
            plane_count = max(3, min(total_z, 4))
            active_slot = 0 if total_z == 1 else round((idx / max(total_z - 1, 1)) * (plane_count - 1))
            planes: list[str] = []
            for p_i in range(plane_count):
                frac = p_i / max(plane_count - 1, 1)
                top_px = round(38 - frac * 34)
                bottom_px = round(4 + frac * 34)
                left_px = round(4 + frac * 68)
                right_px = round(72 - frac * 68)
                is_active = p_i == active_slot
                if is_active:
                    cls = "zi-box zi-box--active-top" if p_i == plane_count - 1 else "zi-box zi-box--active"
                    inner = f'<span>{_esc(label_pretty)} ({_esc(val_txt)})</span><span class="zi-callout">{idx + 1}</span>'
                else:
                    cls = "zi-box zi-box--muted"
                    ref_lbl = "Base" if p_i == 0 else ("Top" if p_i == plane_count - 1 else f"Layer {p_i}")
                    inner = f'<span>{ref_lbl}</span>'
                planes.append(
                    f'<div class="{cls}" style="inset:{top_px}px {right_px}px {bottom_px}px {left_px}px;z-index:{p_i + 1}">{inner}</div>'
                )
            zi_cells.append(
                '<div class="specimen">'
                f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)}</h4>'
                f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
                f'<div class="spec-stage"><div class="zi-stage">{"".join(planes)}</div></div>'
                '</div>'
            )
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            '<h3 class="spec-subband__title">Z-Index</h3>'
            f'<span class="spec-subband__meta">{_count_label(len(zindex_nums), "token")}</span>'
            '</div>'
            f'<div class="specimen-grid zindex-grid">{"".join(zi_cells)}</div>'
            '</div>'
        )

    return (
        '<section id="layer-4-spacing" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Spacing, Layout &amp; Z-Index</h2></div>'
        f'<div class="subband">{"".join(subbands)}</div>'
        '</div></section>'
    )


def _render_shape_section(tokens: dict[str, Any], ns: str, status: str) -> str:
    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}
    prim_sh = prim.get("shape", {}) if isinstance(prim.get("shape"), dict) else {}
    sem_sh = sem.get("shape", {}) if isinstance(sem.get("shape"), dict) else {}

    if status != "current" or (not prim_sh and not sem_sh):
        return (
            '<section id="layer-5-shape" class="band-wrap"><div class="band-inner">'
            '<div class="section-intro"><h2 class="section-title">Shape, Radius &amp; Stroke</h2></div>'
            f'{_inactive_layer_html(status)}'
            '</div></section>'
        )

    radii: list[tuple[int, float, str, str, Any]] = []
    strokes: list[tuple[float, str, str, Any]] = []

    def _ingest(group: dict[str, Any], tier: str, tier_rank: int) -> None:
        for k, v in group.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            short = k.replace(f"{ns}-shape-", "")
            try:
                resolved = resolve_token(tokens, f"{tier}.shape.{k}", mode="light")
            except ValueError:
                resolved = v["$value"]
            px = _dim_to_px(resolved) or 0.0
            lower = short.lower()
            if "stroke" in lower or "border" in lower or "outline" in lower:
                strokes.append((px, k, short, resolved))
            else:
                radii.append((tier_rank, px, k, short, resolved))

    _ingest(prim_sh, "primitive", 0)
    _ingest(sem_sh, "semantic", 1)
    radii.sort(key=lambda item: (item[0], item[1], item[3]))
    strokes.sort(key=lambda item: (item[0], item[2]))

    subbands: list[str] = []
    if radii:
        cells = []
        for _, _, k, short, resolved in radii:
            val_txt = _format_dim(resolved)
            pill_txt = _pill_number(resolved)
            cells.append(
                '<div class="specimen">'
                f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)}</h4>'
                f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
                '<div class="spec-stage"><div class="sh-wrap">'
                f'<div class="sh-box sh-box--radius" style="--specimen-radius:var(--{_esc(k)})"></div>'
                f'<span class="m-pill m-pill--blue sh-corner-tag">{_esc(pill_txt)}</span>'
                '</div></div></div>'
            )
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            '<h3 class="spec-subband__title">Radius</h3>'
            f'<span class="spec-subband__meta">{_count_label(len(radii), "token")}</span>'
            '</div>'
            f'<div class="specimen-grid shape-grid">{"".join(cells)}</div>'
            '</div>'
        )

    if strokes:
        cells = []
        for _, k, short, resolved in strokes:
            val_txt = _format_dim(resolved)
            pill_txt = _pill_number(resolved)
            box_cls = "sh-box sh-box--focus" if "focus" in short.lower() else "sh-box sh-box--stroke"
            cells.append(
                '<div class="specimen">'
                f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)}</h4>'
                f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
                '<div class="spec-stage"><div class="sh-wrap">'
                f'<div class="{box_cls}" style="--specimen-stroke:var(--{_esc(k)})"></div>'
                f'<span class="m-pill m-pill--blue sh-corner-tag">{_esc(pill_txt)}</span>'
                '</div></div></div>'
            )
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            '<h3 class="spec-subband__title">Stroke</h3>'
            f'<span class="spec-subband__meta">{_count_label(len(strokes), "token")}</span>'
            '</div>'
            f'<div class="specimen-grid stroke-grid">{"".join(cells)}</div>'
            '</div>'
        )

    return (
        '<section id="layer-5-shape" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Shape, Radius &amp; Stroke</h2></div>'
        f'<div class="subband">{"".join(subbands)}</div>'
        '</div></section>'
    )


def _render_elevation_section(tokens: dict[str, Any], ns: str, status: str) -> str:
    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}
    prim_el = prim.get("elevation", {}) if isinstance(prim.get("elevation"), dict) else {}
    sem_el = sem.get("elevation", {}) if isinstance(sem.get("elevation"), dict) else {}

    if status != "current" or (not prim_el and not sem_el):
        return (
            '<section id="layer-6-elevation" class="band-wrap"><div class="band-inner">'
            '<div class="section-intro"><h2 class="section-title">Elevation &amp; Shadows</h2></div>'
            f'{_inactive_layer_html(status)}'
            '</div></section>'
        )

    # Pair semantic aliases with their primitive target to avoid redundant cards
    sem_by_prim: dict[str, list[str]] = {}
    standalone_sem: list[str] = []
    for sk, sv in sem_el.items():
        if sk.startswith("$") or not isinstance(sv, dict) or "$value" not in sv:
            continue
        leaf = _extract_alias_leaf(sv["$value"])
        if leaf and leaf in prim_el:
            sem_by_prim.setdefault(leaf, []).append(sk)
        else:
            standalone_sem.append(sk)

    entries: list[tuple[str, str, str, Any]] = []
    for pk, pv in prim_el.items():
        if pk.startswith("$") or not isinstance(pv, dict) or "$value" not in pv:
            continue
        p_short = pk.replace(f"{ns}-elevation-", "")
        paired = sem_by_prim.get(pk, [])
        if paired:
            names = [p_short] + [s.replace(f"{ns}-elevation-", "") for s in paired]
            use_key = paired[0]
            card_label = _humanize_slug(paired[0].replace(f"{ns}-elevation-", "").replace("surface-", ""))
        else:
            names = [p_short]
            use_key = pk
            card_label = _humanize_slug(p_short)
        try:
            resolved = resolve_token(tokens, f"primitive.elevation.{pk}", mode="light")
        except ValueError:
            resolved = pv["$value"]
        entries.append((", ".join(names), use_key, card_label, resolved))

    for sk in standalone_sem:
        sv = sem_el[sk]
        s_short = sk.replace(f"{ns}-elevation-", "")
        try:
            resolved = resolve_token(tokens, f"semantic.elevation.{sk}", mode="light")
        except ValueError:
            resolved = sv["$value"]
        entries.append((s_short, sk, _humanize_slug(s_short.replace("surface-", "")), resolved))

    cards: list[str] = []
    for title_str, css_key, card_label, resolved in entries:
        shadow_css, spec_items = _format_shadow_css(resolved)
        specs_html = "".join(f"<span>{_esc(s)}</span>" for s in spec_items)
        cards.append(
            '<div class="specimen">'
            f'<div class="specimen-head"><h3 class="specimen-name">{_esc(title_str)}</h3>'
            f'<code class="specimen-value">{_esc(shadow_css)}</code></div>'
            '<div class="spec-stage"><div class="el-stage">'
            '<div class="el-base" aria-hidden="true"></div>'
            f'<div class="el-card" style="box-shadow:var(--{_esc(css_key)})">{_esc(card_label)}</div>'
            '</div></div>'
            f'<div class="el-specs">{specs_html}</div>'
            '</div>'
        )

    return (
        '<section id="layer-6-elevation" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Elevation &amp; Shadows</h2></div>'
        f'<div class="subband"><div class="specimen-grid elevation-grid">{"".join(cards)}</div></div>'
        '</div></section>'
    )


def _render_motion_section(tokens: dict[str, Any], ns: str, status: str) -> str:
    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}
    prim_mo = prim.get("motion", {}) if isinstance(prim.get("motion"), dict) else {}
    sem_mo = sem.get("motion", {}) if isinstance(sem.get("motion"), dict) else {}

    if status != "current" or (not prim_mo and not sem_mo):
        return (
            '<section id="layer-7-motion" class="band-wrap"><div class="band-inner">'
            '<div class="section-intro"><h2 class="section-title">Motion &amp; Animation</h2></div>'
            f'{_inactive_layer_html(status)}'
            '</div></section>'
        )

    durations: list[tuple[float, str, str, str]] = []
    easings: list[tuple[str, str, list[float], str]] = []
    scales: list[tuple[str, str, float, str]] = []
    transitions: list[tuple[str, str, Any, str]] = []
    other_motion: list[tuple[str, str, str, str]] = []

    def _ingest_motion(group: dict[str, Any], tier: str) -> None:
        for k, v in group.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            tok_type = v.get("$type", group.get("$type", ""))
            short = k.replace(f"{ns}-motion-", "")
            desc = str(v.get("$description") or "")
            try:
                resolved = resolve_token(tokens, f"{tier}.motion.{k}", mode="light")
            except ValueError:
                resolved = v["$value"]

            if tok_type == "duration":
                ms = _duration_to_ms(resolved)
                durations.append((ms if ms is not None else 150.0, k, short, desc))
            elif tok_type == "cubicBezier" and isinstance(resolved, list) and len(resolved) == 4:
                pts = [float(x) for x in resolved]
                easings.append((k, short, pts, desc))
            elif tok_type == "transition":
                transitions.append((k, short, resolved, desc))
            elif tok_type == "number" and isinstance(resolved, (int, float)) and not isinstance(resolved, bool):
                fval = float(resolved)
                if "scale" in short.lower() or (0.5 <= fval <= 1.5 and "stiffness" not in short.lower() and "damping" not in short.lower()):
                    scales.append((k, short, fval, desc))
                else:
                    other_motion.append((k, short, str(resolved), desc))
            else:
                val_txt = _format_dim(resolved) if isinstance(resolved, dict) else str(resolved)
                other_motion.append((k, short, val_txt, desc))

    _ingest_motion(prim_mo, "primitive")
    _ingest_motion(sem_mo, "semantic")
    durations.sort(key=lambda item: (item[0], item[2]))

    primary_bezier = easings[0][2] if easings else [0.0, 0.0, 1.0, 1.0]
    primary_bezier_attr = ",".join(f"{x:g}" for x in primary_bezier)

    subbands: list[str] = []

    if durations:
        max_ms = max(d[0] for d in durations) or 240.0
        rows: list[str] = []
        for ms, k, short, desc in durations:
            pct = max(24, min(95, round((ms / max_ms) * 94)))
            ms_str = f"{int(ms)}ms" if float(ms).is_integer() else f"{ms:g}ms"
            role_html = f'<span class="mt-row__role">{_esc(desc)}</span>' if desc else ""
            rows.append(
                f'<button type="button" class="mt-row" data-motion-row '
                f'data-token="--{_esc(k)}" data-duration-ms="{ms:g}" data-bezier="{_esc(primary_bezier_attr)}" '
                f'aria-label="Replay {_esc(short)} ({_esc(ms_str)})">'
                '<span class="mt-row__meta">'
                f'<span class="mt-row__head"><span class="mt-row__name">{_esc(short)}</span>'
                f'<span class="mt-row__ms">{_esc(ms_str)}</span></span>'
                f'{role_html}'
                '</span>'
                '<span class="mt-track">'
                f'<span class="mt-bar" style="--dur-pct:{pct}%">'
                '<span class="mt-bar-fill" aria-hidden="true"></span>'
                '<span class="mt-bar-dot" aria-hidden="true"></span>'
                '</span></span></button>'
            )
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            '<h3 class="spec-subband__title">Durations</h3>'
            '<div class="mt-controls">'
            '<button type="button" class="spec-replay-btn" id="btn-motion-speed" aria-pressed="false">Speed: 1x</button>'
            '<button type="button" class="spec-replay-btn" id="btn-replay-durations">Replay all</button>'
            '</div></div>'
            f'<div class="mt-list">{"".join(rows)}</div>'
            '</div>'
        )

    if easings:
        easing_rows: list[str] = []
        for k, short, pts, desc in easings:
            x1, y1, x2, y2 = pts
            # Dynamic plot range handles overshoot curves (y < 0 or y > 1) cleanly without clipping
            y_min = min(0.0, y1, y2)
            y_max = max(1.0, y1, y2)
            y_span = (y_max - y_min) or 1.0
            x0, w = 16.0, 140.0
            y_top, h = 16.0, 88.0
            y_bottom = y_top + h

            def _px(nx: float) -> float:
                return x0 + w * nx

            def _py(ny: float) -> float:
                return y_bottom - h * ((ny - y_min) / y_span)

            sx, sy = _px(0.0), _py(0.0)
            ex, ey = _px(1.0), _py(1.0)
            c1x, c1y = _px(x1), _py(y1)
            c2x, c2y = _px(x2), _py(y2)
            bezier_str = f"cubic-bezier({x1:g}, {y1:g}, {x2:g}, {y2:g})"
            bezier_attr = ",".join(f"{x:g}" for x in pts)
            plot_attr = f"{x0:g},{y_bottom:g},{w:g},{h:g},{y_min:g},{y_max:g}"
            profile = _classify_bezier(pts)
            short_legend = short.replace("easing-", "")

            easing_rows.append(
                f'<div class="mt-easing-row" data-easing-block data-bezier="{_esc(bezier_attr)}" data-plot="{_esc(plot_attr)}">'
                '<div class="mt-easing-stage">'
                f'<svg class="mt-bezier-svg" viewBox="0 0 180 120" role="img" aria-label="{_esc(bezier_str)} curve">'
                f'<rect x="{x0:g}" y="{y_top:g}" width="{w:g}" height="{h:g}" fill="none" stroke="var(--shell-hairline-strong)" stroke-width="1"/>'
                f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="var(--shell-hairline-strong)" stroke-width="1" stroke-dasharray="3 3"/>'
                f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{c1x:.1f}" y2="{c1y:.1f}" stroke="var(--spec-callout)" stroke-width="1"/>'
                f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{c2x:.1f}" y2="{c2y:.1f}" stroke="var(--spec-callout)" stroke-width="1"/>'
                f'<path d="M {sx:.1f} {sy:.1f} C {c1x:.1f} {c1y:.1f}, {c2x:.1f} {c2y:.1f}, {ex:.1f} {ey:.1f}" fill="none" stroke="var(--measure-blue)" stroke-width="2.2"/>'
                f'<circle cx="{c1x:.1f}" cy="{c1y:.1f}" r="3" fill="var(--spec-callout)"/>'
                f'<circle cx="{c2x:.1f}" cy="{c2y:.1f}" r="3" fill="var(--spec-callout)"/>'
                f'<circle data-easing-point cx="{sx:.1f}" cy="{sy:.1f}" r="4.5" fill="var(--measure-blue)" stroke="var(--shell-canvas)" stroke-width="1.5"/>'
                '<text x="16" y="116" font-size="9" font-family="var(--shell-font-mono)" fill="var(--shell-muted)">0</text>'
                '<text x="150" y="116" font-size="9" font-family="var(--shell-font-mono)" fill="var(--shell-muted)">1</text>'
                '</svg>'
                '<div class="mt-easing-track">'
                '<span class="mt-easing-dot" data-easing-dot aria-hidden="true"></span>'
                '<span class="mt-easing-dot mt-easing-dot--linear" data-linear-dot aria-hidden="true"></span>'
                '</div>'
                '<div class="mt-track-legend" aria-hidden="true">'
                f'<span><span class="mt-legend-swatch mt-legend-swatch--blue"></span>{_esc(short_legend)}</span>'
                '<span><span class="mt-legend-swatch mt-legend-swatch--linear"></span>linear</span>'
                '</div>'
                '</div>'
                '<div class="mt-easing-detail">'
                f'<div class="mt-kv">Token: <code>--{_esc(k)}</code></div>'
                f'<div class="mt-kv">Function: <code>{_esc(bezier_str)}</code></div>'
                f'<div class="mt-kv">Control points: <code>P1 ({x1:g}, {y1:g}), P2 ({x2:g}, {y2:g})</code></div>'
                f'<div class="mt-kv">Profile: <code>{_esc(profile)}</code></div>'
                '<div><button type="button" class="spec-replay-btn" data-easing-replay>Replay curve</button></div>'
                '</div></div>'
            )

        head_action = (
            '<button type="button" class="spec-replay-btn" id="btn-replay-easings">Replay all</button>'
            if len(easings) > 1
            else f'<span class="spec-subband__meta">{_count_label(len(easings), "curve")}</span>'
        )
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            '<h3 class="spec-subband__title">Easing</h3>'
            f'{head_action}'
            '</div>'
            f'{"".join(easing_rows)}'
            '</div>'
        )

    card_items: list[str] = []
    for k, short, fval, desc in scales:
        mode = "enter" if ("enter" in short.lower() or "exit" in short.lower()) else "press"
        label = f"{fval:g} &rarr; 1.0" if mode == "enter" else f"{fval:g}"
        card_items.append(
            '<div class="specimen">'
            f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)}</h4>'
            f'<code class="specimen-value">{fval:g}</code></div>'
            '<div class="spec-stage">'
            f'<button type="button" class="mt-scale-btn" data-scale-replay="{mode}" '
            f'data-token="--{_esc(k)}" data-scale="{fval:g}" data-bezier="{_esc(primary_bezier_attr)}" '
            f'aria-label="Replay {_esc(short)} {fval:g}">'
            f'<span class="mt-scale-inner">{label}</span>'
            '</button>'
            '<span class="mt-scale-hint" aria-hidden="true">Click</span>'
            '</div></div>'
        )

    for k, short, resolved, desc in transitions:
        if isinstance(resolved, dict):
            d_txt = _format_dim(resolved.get("duration", {"value": 150, "unit": "ms"}))
            tf = resolved.get("timingFunction")
            e_txt = f"cubic-bezier({', '.join(str(x) for x in tf)})" if isinstance(tf, list) else str(tf or "ease")
            summary = f"{d_txt}, {e_txt}"
        else:
            summary = str(resolved)
        card_items.append(
            '<div class="specimen">'
            f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)}</h4>'
            f'<code class="specimen-value">{_esc(summary)}</code></div>'
            '<div class="spec-stage">'
            f'<button type="button" class="mt-interactive-demo" style="--specimen-transition:var(--{_esc(k)})">Hover or Press</button>'
            '</div></div>'
        )

    for k, short, val_txt, desc in other_motion:
        desc_html = f'<div class="el-specs"><span>{_esc(desc)}</span></div>' if desc else ""
        card_items.append(
            '<div class="specimen">'
            f'<div class="specimen-head"><h4 class="specimen-name">{_esc(short)}</h4>'
            f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
            f'<div class="spec-stage"><span class="m-pill m-pill--blue">{_esc(val_txt)}</span></div>'
            f'{desc_html}'
            '</div>'
        )

    if card_items:
        title_text = "Scale and Composite Transitions" if (scales and transitions) else ("Composite Transitions" if transitions else "Scale and Motion Parameters")
        subbands.append(
            '<div class="spec-subband">'
            '<div class="spec-subband__head">'
            f'<h3 class="spec-subband__title">{title_text}</h3>'
            f'<span class="spec-subband__meta">{_count_label(len(card_items), "token")}</span>'
            '</div>'
            f'<div class="specimen-grid motion-card-grid">{"".join(card_items)}</div>'
            '</div>'
        )

    return (
        '<section id="layer-7-motion" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Motion &amp; Animation</h2></div>'
        f'<div class="subband">{"".join(subbands)}</div>'
        '</div></section>'
    )


def _render_opacity_section(tokens: dict[str, Any], ns: str, status: str) -> str:
    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}
    prim_op = prim.get("opacity", {}) if isinstance(prim.get("opacity"), dict) else {}
    sem_op = sem.get("opacity", {}) if isinstance(sem.get("opacity"), dict) else {}

    if status != "current" or (not prim_op and not sem_op):
        return (
            '<section id="layer-8-opacity" class="band-wrap"><div class="band-inner">'
            '<div class="section-intro"><h2 class="section-title">Opacity &amp; Interaction States</h2></div>'
            f'{_inactive_layer_html(status)}'
            '</div></section>'
        )

    sem_by_prim: dict[str, list[str]] = {}
    standalone_sem: list[str] = []
    for sk, sv in sem_op.items():
        if sk.startswith("$") or not isinstance(sv, dict) or "$value" not in sv:
            continue
        leaf = _extract_alias_leaf(sv["$value"])
        if leaf and leaf in prim_op:
            sem_by_prim.setdefault(leaf, []).append(sk)
        else:
            standalone_sem.append(sk)

    entries: list[tuple[str, str, float]] = []
    for pk, pv in prim_op.items():
        if pk.startswith("$") or not isinstance(pv, dict) or "$value" not in pv:
            continue
        p_short = pk.replace(f"{ns}-opacity-", "")
        paired = sem_by_prim.get(pk, [])
        names = [p_short] + [s.replace(f"{ns}-opacity-", "") for s in paired]
        use_key = paired[0] if paired else pk
        try:
            fval = float(pv["$value"])
        except (TypeError, ValueError):
            fval = 1.0
        entries.append((", ".join(names), use_key, fval))

    for sk in standalone_sem:
        sv = sem_op[sk]
        s_short = sk.replace(f"{ns}-opacity-", "")
        try:
            resolved = resolve_token(tokens, f"semantic.opacity.{sk}", mode="light")
            fval = float(resolved)
        except (ValueError, TypeError):
            fval = 1.0
        entries.append((s_short, sk, fval))

    cards: list[str] = []
    for name_str, css_key, fval in entries:
        val_txt = f"{fval:.1f}" if fval in (0.0, 1.0) else f"{fval:g}"
        lower = name_str.lower()
        if any(w in lower for w in ("overlay", "backdrop", "scrim")) and fval < 1.0:
            visual = (
                '<div class="op-backdrop-frame">'
                '<div class="op-backdrop-bg-lines" aria-hidden="true"><span></span><span></span><span></span></div>'
                f'<span class="op-backdrop-scrim" style="--specimen-opacity:var(--{_esc(css_key)})" aria-hidden="true"></span>'
                '<span class="op-backdrop-sheet">Modal</span>'
                f'<span class="m-pill m-pill--blue op-pill-corner">{_esc(val_txt)}</span>'
                '</div>'
            )
        elif fval >= 1.0 or "solid" in lower or "disabled" in lower:
            visual = (
                '<div class="op-check-strip">'
                f'<span class="op-btn op-btn--solid" style="--specimen-opacity:var(--{_esc(css_key)})">Disabled</span>'
                f'<span class="m-pill m-pill--blue op-pill-corner">{_esc(val_txt)}</span>'
                '</div>'
            )
        else:
            lbl = _humanize_slug(name_str.split(",")[0].split("-")[0])
            visual = (
                '<div class="op-check-strip">'
                f'<span class="op-btn op-btn--translucent" style="--specimen-opacity:var(--{_esc(css_key)})">{_esc(lbl)}</span>'
                f'<span class="m-pill m-pill--blue op-pill-corner">{_esc(val_txt)}</span>'
                '</div>'
            )
        cards.append(
            '<div class="specimen">'
            f'<div class="specimen-head"><h3 class="specimen-name">{_esc(name_str)}</h3>'
            f'<code class="specimen-value">opacity: {_esc(val_txt)}</code></div>'
            f'<div class="spec-stage">{visual}</div>'
            '</div>'
        )

    return (
        '<section id="layer-8-opacity" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Opacity &amp; Interaction States</h2></div>'
        f'<div class="subband"><div class="specimen-grid opacity-grid">{"".join(cards)}</div></div>'
        '</div></section>'
    )


def _render_sizing_section(tokens: dict[str, Any], ns: str, status: str) -> str:
    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}
    prim_sz = prim.get("sizing", {}) if isinstance(prim.get("sizing"), dict) else {}
    sem_sz = sem.get("sizing", {}) if isinstance(sem.get("sizing"), dict) else {}

    if status != "current" or (not prim_sz and not sem_sz):
        return (
            '<section id="layer-9-sizing" class="band-wrap"><div class="band-inner">'
            '<div class="section-intro"><h2 class="section-title">Sizing</h2></div>'
            f'{_inactive_layer_html(status)}'
            '</div></section>'
        )

    # Detect declared minimum target size if present
    target_min_key: str | None = None
    target_min_px = 48.0
    for k, v in prim_sz.items():
        if not k.startswith("$") and isinstance(v, dict) and "target" in k.lower():
            target_min_key = k
            px = _dim_to_px(v.get("$value"))
            if px is not None:
                target_min_px = px
            break

    sem_by_prim: dict[str, list[str]] = {}
    standalone_sem: list[str] = []
    for sk, sv in sem_sz.items():
        if sk.startswith("$") or not isinstance(sv, dict) or "$value" not in sv:
            continue
        leaf = _extract_alias_leaf(sv["$value"])
        if leaf and leaf in prim_sz:
            sem_by_prim.setdefault(leaf, []).append(sk)
        else:
            standalone_sem.append(sk)

    entries: list[tuple[str, str, Any, bool]] = []
    for pk, pv in prim_sz.items():
        if pk.startswith("$") or not isinstance(pv, dict) or "$value" not in pv:
            continue
        p_short = pk.replace(f"{ns}-sizing-", "")
        paired = sem_by_prim.get(pk, [])
        names = [p_short] + [s.replace(f"{ns}-sizing-", "") for s in paired]
        use_key = paired[0] if paired else pk
        is_square = "target" in p_short.lower() or "icon" in p_short.lower()
        entries.append((", ".join(names), use_key, pv["$value"], is_square))

    for sk in standalone_sem:
        sv = sem_sz[sk]
        s_short = sk.replace(f"{ns}-sizing-", "")
        try:
            resolved = resolve_token(tokens, f"semantic.sizing.{sk}", mode="light")
        except ValueError:
            resolved = sv["$value"]
        is_square = "target" in s_short.lower() or "icon" in s_short.lower()
        entries.append((s_short, sk, resolved, is_square))

    cards: list[str] = []
    min_css = f"var(--{target_min_key})" if target_min_key else f"{int(target_min_px)}px"
    for name_str, css_key, raw_v, is_square in entries:
        val_txt = _format_dim(raw_v)
        pill_txt = _pill_number(raw_v)
        if is_square:
            visual = (
                '<div class="sz-wrap">'
                f'<div class="sz-envelope sz-envelope--square" style="--specimen-min:{_esc(min_css)}">'
                f'<div class="sz-control" style="--specimen-w:var(--{_esc(css_key)});--specimen-h:var(--{_esc(css_key)})">'
                f'<span class="sz-ruler-v" aria-hidden="true"><span class="m-pill m-pill--blue">{_esc(pill_txt)}</span></span>'
                f'<span class="sz-ruler-h" aria-hidden="true"><span class="m-pill m-pill--blue">{_esc(pill_txt)}</span></span>'
                f'<span>{_esc(pill_txt)}</span>'
                '</div></div></div>'
            )
        else:
            inner_lbl = _humanize_slug(name_str.split(",")[0].replace("control-height-", "").replace("control-", ""))
            visual = (
                '<div class="sz-wrap">'
                f'<div class="sz-envelope" style="--specimen-min:{_esc(min_css)}">'
                f'<div class="sz-control" style="--specimen-h:var(--{_esc(css_key)})">'
                f'<span class="sz-ruler-v" aria-hidden="true"><span class="m-pill m-pill--blue">{_esc(pill_txt)}</span></span>'
                f'<span>{_esc(inner_lbl)}</span>'
                '</div></div></div>'
            )
        cards.append(
            '<div class="specimen">'
            f'<div class="specimen-head"><h3 class="specimen-name">{_esc(name_str)}</h3>'
            f'<code class="specimen-value">{_esc(val_txt)}</code></div>'
            f'<div class="spec-stage">{visual}</div>'
            '</div>'
        )

    return (
        '<section id="layer-9-sizing" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Sizing</h2></div>'
        f'<div class="subband"><div class="specimen-grid sizing-grid">{"".join(cards)}</div></div>'
        '</div></section>'
    )


def _render_design_sections(model: dict[str, Any]) -> str:
    tokens: dict[str, Any] = model.get("tokens") if isinstance(model.get("tokens"), dict) else {}
    meta = _get_metadata(tokens) if tokens else {}
    layers: dict[str, Any] = model.get("layers") if isinstance(model.get("layers"), dict) else {}

    title = str(model.get("title") or meta.get("name") or "Design System")
    ns = str(model.get("namespace") or meta.get("namespace") or "ds")
    version = str(model.get("version") or meta.get("version") or "1.0.0")
    description = str(model.get("description") or meta.get("description") or "").strip()
    a11y = str(meta.get("accessibilityProfile") or meta.get("accessibilityLevel") or "")
    philosophy = str(meta.get("palettePhilosophy") or meta.get("colorPalettePhilosophy") or "")
    harmony = str(meta.get("colorHarmony") or meta.get("colorHarmonyScheme") or "")
    color_std = str(meta.get("primaryColorStandard") or meta.get("colorStandard") or "")
    seed_color = str(meta.get("seedColor") or "")
    themes_raw = meta.get("themes")
    themes_str = (
        " and ".join(str(t).capitalize() for t in themes_raw)
        if isinstance(themes_raw, list) and themes_raw
        else "Light and Dark"
    )

    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}

    # 1. Specifications
    spec_items: list[tuple[str, str]] = [
        ("System", title),
        ("Version", version),
        ("Namespace", f"--{ns}-*"),
        ("Token format", "W3C DTCG 2025.10"),
        ("Methodology", "Primitive and semantic tokens"),
    ]
    if a11y:
        spec_items.append(("Validation", a11y))
    if philosophy:
        spec_items.append(("Palette", philosophy))
    if harmony:
        spec_items.append(("Harmony", harmony))
    if color_std:
        spec_items.append(("Color standard", color_std))
    if seed_color:
        spec_items.append(("Seed color", seed_color))
    spec_items.append(("Theme modes", themes_str))
    if description:
        spec_items.append(("Description", description))

    spec_cells = "".join(
        f'<div class="swatch-cell"><span class="swatch-name">{_esc(k)}</span>'
        f'<span class="swatch-value">{_esc(v)}</span></div>'
        for k, v in spec_items
    )
    sec1 = (
        '<section id="layer-1-identity" class="band-wrap">'
        '<div class="band-inner">'
        '<div class="section-intro"><h1 class="section-title">Specifications</h1></div>'
        f'<div class="subband"><div class="swatch-grid specification-grid">{spec_cells}</div></div>'
        '</div></section>'
    )

    # 2. Color Palette
    color_status = _layer_status(layers, "color-palette", "missing")
    sem_c = sem.get("color", {}) if isinstance(sem.get("color"), dict) else {}
    prim_c = prim.get("color", {}) if isinstance(prim.get("color"), dict) else {}
    if color_status == "current" and (sem_c or prim_c):
        swatches = []
        for k, v in sem_c.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            try:
                l_hex = parse_color(resolve_token(tokens, f"semantic.color.{k}", mode="light"))["hex"]
                d_hex = parse_color(resolve_token(tokens, f"semantic.color.{k}", mode="dark"))["hex"]
            except ValueError:
                l_hex, d_hex = "#000000", "#ffffff"
            short = k.replace(f"{ns}-color-", "")
            swatches.append(
                f'<div class="swatch-cell" title="--{_esc(k)}">'
                f'<div class="swatch-chip" style="background:var(--{_esc(k)});"></div>'
                f'<div class="swatch-info">'
                f'<span class="swatch-name">{_esc(short)}</span>'
                f'<span class="swatch-value" data-hex-light="{_esc(l_hex)}" data-hex-dark="{_esc(d_hex)}">{_esc(l_hex)}</span>'
                '</div></div>'
            )
        prim_count = len([k for k in prim_c if not k.startswith("$")])
        color_body = (
            '<div class="subband"><div class="subband__head">'
            '<h3 class="subband__title">Semantic Roles</h3>'
            f'<span class="subband__meta">{_count_label(len(swatches), "role")}, {_count_label(prim_count, "primitive")}</span>'
            f'</div><div class="swatch-grid">{"".join(swatches)}</div></div>'
        )
    else:
        color_body = _inactive_layer_html(color_status)
    sec2 = (
        '<section id="layer-2-color" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Color Palette</h2></div>'
        f'{color_body}</div></section>'
    )

    # 3. Typography
    typo_status = _layer_status(layers, "typography", "missing")
    sem_t = sem.get("typography", {}) if isinstance(sem.get("typography"), dict) else {}
    if typo_status == "current" and sem_t:
        t_rows = []
        for k, v in sem_t.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            try:
                resolved = resolve_token(tokens, f"semantic.typography.{k}", mode="light")
            except ValueError:
                resolved = v.get("$value", {})
            if isinstance(resolved, dict):
                ff = _safe_font_family_css(resolved.get("fontFamily", "sans-serif"))
                fs_raw = resolved.get("fontSize", {"value": 16, "unit": "px"})
                fs = _format_dim(fs_raw)
                fw = resolved.get("fontWeight", 400)
                lh = resolved.get("lineHeight", 1.5)
                ls = _format_dim(resolved.get("letterSpacing", {"value": 0, "unit": "px"}))
                style_str = f"font-family:{ff};font-size:{fs};font-weight:{fw};line-height:{lh};letter-spacing:{ls};"
                short = k.replace(f"{ns}-typography-", "")
                fs_px = _dim_to_px(fs_raw)
                if isinstance(lh, (int, float)) and not isinstance(lh, bool) and fs_px is not None:
                    box_label = f"{round(fs_px * float(lh))}px box"
                else:
                    box_label = f"{_format_dim(lh)} box"
                t_rows.append(
                    '<div class="type-row">'
                    '<div class="type-row__meta">'
                    '<span class="type-row__head"><span class="type-glyph" aria-hidden="true">T</span>'
                    f'<span class="type-row__name">{_esc(short)}</span></span>'
                    f'<span class="type-row__specs">{_esc(fs)}, weight {_esc(fw)}, lh {_esc(lh)}, tracking {_esc(ls)}</span>'
                    '</div>'
                    '<div class="type-sample-wrap">'
                    f'<p class="type-row__sample" style="{_esc(style_str)}">The quick brown fox jumps over the lazy dog</p>'
                    f'<span class="type-lh-pill">{_esc(box_label)}</span>'
                    '</div></div>'
                )
        typo_body = f'<div class="type-list">{"".join(t_rows)}</div>'
    else:
        typo_body = _inactive_layer_html(typo_status)
    sec3 = (
        '<section id="layer-3-typography" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Typography</h2></div>'
        f'{typo_body}</div></section>'
    )

    # 4-9. Visualized token layers
    sec4 = _render_spacing_section(tokens, ns, _layer_status(layers, "spacing-layout-zindex", "missing"))
    sec5 = _render_shape_section(tokens, ns, _layer_status(layers, "shape-radius-stroke", "missing"))
    sec6 = _render_elevation_section(tokens, ns, _layer_status(layers, "elevation-and-shadows", "missing"))
    sec7 = _render_motion_section(tokens, ns, _layer_status(layers, "motion-and-animation", "missing"))
    sec8 = _render_opacity_section(tokens, ns, _layer_status(layers, "opacity-and-interaction-state", "missing"))
    sec9 = _render_sizing_section(tokens, ns, _layer_status(layers, "sizing", "missing"))

    # 10. Components & Prototypes
    components = [str(c) for c in meta.get("components", [])] if isinstance(meta.get("components"), list) else []
    artifacts = model.get("artifacts") if isinstance(model.get("artifacts"), dict) else {}
    proto_records = [
        rec for rec in artifacts.values()
        if isinstance(rec, dict) and rec.get("kind") == "prototype" and isinstance(rec.get("id"), str)
    ]

    link_cells: list[str] = []
    matched_protos: set[str] = set()
    for comp_slug in components:
        links = [f'<a href="../components/{_esc(comp_slug)}.html">Component Spec</a>']
        for prec in proto_records:
            p_slug = prec["id"].split(":", 1)[-1]
            deps = prec.get("dependencies", [])
            if f"component:{comp_slug}" in deps and len([d for d in deps if str(d).startswith("component:")]) == 1:
                env_lbl = str(prec.get("environment") or "").upper() or "Interactive"
                env_lbl = "iOS" if env_lbl == "IOS" else env_lbl.capitalize()
                links.append(f'<a href="../prototypes/{_esc(p_slug)}.html">{_esc(env_lbl)} Prototype</a>')
                matched_protos.add(prec["id"])
        link_cells.append(
            f'<div class="comp-link-cell" data-component-slug="{_esc(comp_slug)}">'
            f'<span class="comp-link-cell__title">{_esc(_humanize_slug(comp_slug))}</span>'
            f'<div class="comp-link-cell__links">{"".join(links)}</div>'
            '</div>'
        )

    for prec in proto_records:
        if prec["id"] in matched_protos:
            continue
        p_slug = prec["id"].split(":", 1)[-1]
        env_raw = str(prec.get("environment") or "")
        env_lbl = "iOS" if env_raw.lower() == "ios" else (env_raw.capitalize() if env_raw else "Interactive")
        link_cells.append(
            f'<div class="comp-link-cell" data-prototype-slug="{_esc(p_slug)}">'
            f'<span class="comp-link-cell__title">{_esc(_humanize_slug(p_slug))}</span>'
            f'<div class="comp-link-cell__links"><a href="../prototypes/{_esc(p_slug)}.html">{_esc(env_lbl)} Prototype</a></div>'
            '</div>'
        )

    if link_cells:
        comp_body = f'<div class="subband"><div class="comp-link-grid">{"".join(link_cells)}</div></div>'
    else:
        comp_body = '<div class="subband subband--padded"><p class="section-body-copy">No components registered yet.</p></div>'

    sec10 = (
        '<section id="layer-10-components" class="band-wrap"><div class="band-inner">'
        '<div class="section-intro"><h2 class="section-title">Components</h2></div>'
        f'{comp_body}</div></section>'
    )

    return "\n".join([sec1, sec2, sec3, sec4, sec5, sec6, sec7, sec8, sec9, sec10])


def _render_component_sections(model: dict[str, Any]) -> str:
    title = str(model.get("title") or "Component")
    return (
        '<section class="band-wrap" aria-labelledby="comp-title">'
        '<div class="band-inner">'
        '<div class="section-intro">'
        f'<h1 id="comp-title" class="section-title">{_esc(title)}</h1>'
        '</div></div></section>'
    )


def _render_prototype_sections(model: dict[str, Any]) -> str:
    title = str(model.get("title") or "Prototype")
    return (
        '<section class="band-wrap" aria-labelledby="proto-title">'
        '<div class="band-inner">'
        '<div class="section-intro">'
        f'<h1 id="proto-title" class="section-title">{_esc(title)}</h1>'
        '</div></div></section>'
    )


def _build_topbar_nav(kind: str, model: dict[str, Any], nav_label: str) -> str:
    custom_links = model.get("navLinks")
    if kind == "design":
        links: list[str] = []
        if isinstance(custom_links, list) and custom_links:
            for item in custom_links:
                if isinstance(item, dict) and item.get("href") and item.get("label"):
                    links.append(f'<a href="{_esc(item["href"])}">{_esc(item["label"])}</a>')
        else:
            for href, label in _DESIGN_NAV_ITEMS:
                links.append(f'<a href="{_esc(href)}">{_esc(label)}</a>')
        return f'<nav class="topbar__nav" aria-label="{_esc(nav_label)}">\n        ' + "\n        ".join(links) + "\n      </nav>"

    # Explicit legacy navLinks override (preserves caller/fixture compatibility)
    if isinstance(custom_links, list) and custom_links:
        sys_name = str(model.get("systemName") or "Design System")
        links = [f'<a href="../submissions/DESIGN.html">&#8592; {_esc(sys_name)}</a>']
        for item in custom_links:
            if isinstance(item, dict) and item.get("href") and item.get("label"):
                links.append(f'<a href="{_esc(item["href"])}">{_esc(item["label"])}</a>')
        return f'<nav class="topbar__nav" aria-label="{_esc(nav_label)}">\n        ' + "\n        ".join(links) + "\n      </nav>"

    # Default Philosophy sticky header tablist
    custom_tabs = model.get("navTabs")
    if isinstance(custom_tabs, list) and custom_tabs:
        tabs: list[tuple[str, str]] = [
            (str(t["id"]), str(t["label"]))
            for t in custom_tabs
            if isinstance(t, dict) and t.get("id") and t.get("label")
        ]
    else:
        tabs = list(_DEFAULT_COMPONENT_TABS if kind == "component" else _DEFAULT_PROTOTYPE_TABS)

    buttons: list[str] = []
    for idx, (tab_id, label) in enumerate(tabs):
        if idx == 0:
            buttons.append(
                f'<button type="button" role="tab" id="{_esc(tab_id)}" class="tab-btn" '
                f'aria-selected="true" tabindex="0" focusgroupstart>{_esc(label)}</button>'
            )
        else:
            buttons.append(
                f'<button type="button" role="tab" id="{_esc(tab_id)}" class="tab-btn" '
                f'aria-selected="false" tabindex="-1">{_esc(label)}</button>'
            )
    return (
        f'<div class="topbar__nav topbar__nav--tabs" role="tablist" focusgroup="tablist nomemory" '
        f'aria-label="{_esc(nav_label)}">{"".join(buttons)}</div>'
    )


def render_document(
    kind: str,
    model: dict[str, Any],
    authored_html: str = "",
    *,
    templates_dir: Path | None = None,
) -> str:
    """Render a self-contained offline HTML viewer using the shared neutral tonal shell."""
    if kind not in VALID_VIEWER_KINDS:
        raise ValueError(f"Unsupported viewer kind {kind!r}; expected one of {VALID_VIEWER_KINDS}")

    t_dir = Path(templates_dir) if templates_dir is not None else _TEMPLATES_DIR
    template_html = (t_dir / f"{kind}.html").read_text(encoding="utf-8")
    viewer_css = (t_dir / "viewer.css").read_text(encoding="utf-8")
    viewer_js = (t_dir / "viewer.js").read_text(encoding="utf-8")

    tokens_css = model.get("tokensCss")
    if tokens_css is None:
        tokens = model.get("tokens")
        tokens_css = compile_css_variables(tokens) if isinstance(tokens, dict) and tokens else ""

    title = str(model.get("title") or "Design System")
    header_title = str(model.get("headerTitle") or model.get("systemName") or title)
    default_nav_label = (
        f"{title} specification views" if kind == "component"
        else (f"{title} prototype views" if kind == "prototype" else f"{title} Navigation")
    )
    nav_label = str(model.get("navLabel") or default_nav_label)
    token_hash = str(model.get("tokenHash") or "")
    system_revision = str(model.get("systemRevision", 0))

    if kind == "design":
        owned_sections = _render_design_sections(model)
    elif kind == "component":
        owned_sections = _render_component_sections(model)
    else:
        owned_sections = _render_prototype_sections(model)

    topbar_nav = _build_topbar_nav(kind, model, nav_label)

    replacements = {
        "{{SHELL_REVISION}}": _esc(SHELL_REVISION),
        "{{SYSTEM_REVISION}}": _esc(system_revision),
        "{{TOKEN_HASH}}": _esc(token_hash),
        "{{TITLE}}": _esc(title),
        "{{HEADER_TITLE}}": _esc(header_title),
        "{{NAV_LABEL}}": _esc(nav_label),
        "{{TOPBAR_NAV}}": topbar_nav,
        "{{TOKENS_CSS}}": str(tokens_css),
        "{{VIEWER_CSS}}": viewer_css,
        "{{VIEWER_JS}}": viewer_js,
        "{{OWNED_SECTIONS}}": owned_sections,
        "{{AUTHORED_HTML}}": str(authored_html or ""),
    }

    output = template_html
    for placeholder, value in replacements.items():
        output = output.replace(placeholder, value)
    return output


def render_design_md(tokens: dict[str, Any], registry: dict[str, Any]) -> str:
    """Render synchronized, slop-free DESIGN.md across all 10 reserved sections."""
    meta = _get_metadata(tokens)
    layers = registry.get("layers", {})
    name = str(meta.get("name", "Design System"))
    ns = str(meta.get("namespace", "ds"))
    version = str(meta.get("version", "1.0.0"))
    description = str(meta.get("description", ""))
    a11y = str(meta.get("accessibilityProfile") or meta.get("accessibilityLevel") or "WCAG 2.2 AA + APCA")
    philosophy = str(meta.get("palettePhilosophy") or meta.get("colorPalettePhilosophy") or "")
    harmony = str(meta.get("colorHarmony") or meta.get("colorHarmonyScheme") or "")
    color_std = str(meta.get("primaryColorStandard") or meta.get("colorStandard") or "OKLCH")
    seed_color = str(meta.get("seedColor", ""))
    seed_oklch = meta.get("seedOklch", [])
    themes = meta.get("themes", ["light", "dark"])
    opt_layers = meta.get("optionalLayers", {})
    system_state = registry.get("systemState", "partial")
    system_rev = registry.get("systemRevision", 1)

    prim = tokens.get("primitive", {}) if isinstance(tokens.get("primitive"), dict) else {}
    sem = tokens.get("semantic", {}) if isinstance(tokens.get("semantic"), dict) else {}

    def _status_text(slug: str) -> str:
        st = _layer_status(layers, slug, "missing")
        if st == "omitted":
            return "Omitted (Optional Layer)"
        if st == "missing":
            return "Missing (Not Yet Created)"
        if st == "draft":
            return "Draft"
        return "Current"

    seed_display = f"`{seed_color}`"
    if isinstance(seed_oklch, list) and len(seed_oklch) == 3:
        seed_display += f" (`oklch({seed_oklch[0]:.4f} {seed_oklch[1]:.4f} {seed_oklch[2]:.2f})`)"

    # Section 2: Color Palette
    color_status = _layer_status(layers, "color-palette", "missing")
    if color_status == "current" and isinstance(sem.get("color"), dict):
        sem_c = sem["color"]
        prim_c = prim.get("color", {}) if isinstance(prim.get("color"), dict) else {}
        lines2: list[str] = ["### Semantic Tokens", "", "| Token | Light | Dark | Usage |", "| :--- | :--- | :--- | :--- |"]
        for k, v in sem_c.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            try:
                l_hex = parse_color(resolve_token(tokens, f"semantic.color.{k}", mode="light"))["hex"]
                d_hex = parse_color(resolve_token(tokens, f"semantic.color.{k}", mode="dark"))["hex"]
            except ValueError:
                l_hex, d_hex = "—", "—"
            desc = str(v.get("$description", "")).replace("|", "\\|")
            lines2.append(f"| `--{k}` | `{l_hex}` | `{d_hex}` | {desc} |")

        if prim_c:
            lines2.extend(["", "### Primitive Scales", "", "| Token | HEX | OKLCH | Notes |", "| :--- | :--- | :--- | :--- |"])
            for k, v in prim_c.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                try:
                    pc = parse_color(v["$value"])
                    hex_v = pc["hex"]
                    l_c, c_c, h_c = pc["oklch"]
                    oklch_v = f"oklch({l_c:.4f} {c_c:.4f} {h_c:.2f})"
                except ValueError:
                    hex_v, oklch_v = str(v["$value"]), "—"
                desc = str(v.get("$description") or "—").replace("|", "\\|")
                lines2.append(f"| `--{k}` | `{hex_v}` | `{oklch_v}` | {desc} |")

        lines2.extend([
            "",
            "### Contrast Verification",
            "",
            "| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        pairs = [
            ("Primary Text on Canvas", f"{ns}-color-text-primary-default", f"{ns}-color-bg-canvas-default", "body", 400),
            ("Muted Text on Canvas", f"{ns}-color-text-muted-default", f"{ns}-color-bg-canvas-default", "content", 400),
            ("On-Action on Primary CTA", f"{ns}-color-text-on-action-default", f"{ns}-color-action-primary-default", "content", 600),
            ("Focus Ring on Canvas", f"{ns}-color-border-focus-default", f"{ns}-color-bg-canvas-default", "focus", 400),
        ]
        for label, fg_k, bg_k, role, weight in pairs:
            if fg_k in sem_c and bg_k in sem_c:
                for mode in ("light", "dark"):
                    fg_hex = parse_color(resolve_token(tokens, f"semantic.color.{fg_k}", mode=mode))["hex"]
                    bg_hex = parse_color(resolve_token(tokens, f"semantic.color.{bg_k}", mode=mode))["hex"]
                    ev = evaluate_contrast_pair(fg_hex, bg_hex, role=role, level=a11y, font_weight=weight)
                    wcag_str = f"{ev['wcagRatio']:.2f}:1" if ev["wcagRatio"] is not None else "—"
                    apca_str = f"Lc {ev['apcaLc']:.1f}" if ev["apcaLc"] is not None else "—"
                    res_lbl = "Pass" if ev["status"].lower() == "pass" else ev["status"].capitalize()
                    lines2.append(f"| {label} | `{mode}` | `{fg_hex}` on `{bg_hex}` | {wcag_str} | {apca_str} | {res_lbl} |")
        sec2_body = "\n".join(lines2)
    else:
        sec2_body = f"- **Status:** {_status_text('color-palette')}"

    # Section 3: Typography
    typo_status = _layer_status(layers, "typography", "missing")
    if typo_status == "current" and isinstance(sem.get("typography"), dict):
        lines3 = [
            "### Semantic Styles",
            "",
            "| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for k, v in sem["typography"].items():
            if k.startswith("$") or not isinstance(v, dict):
                continue
            res = resolve_token(tokens, f"semantic.typography.{k}", mode="light")
            if isinstance(res, dict):
                ff = _safe_font_family_css(res.get("fontFamily", "sans-serif"))
                fs_raw = res.get("fontSize")
                fs = _format_dim(fs_raw)
                fw = res.get("fontWeight", 400)
                lh = res.get("lineHeight", 1.5)
                fs_px = _dim_to_px(fs_raw)
                lh_str = f"`{lh}` (`{round(fs_px * float(lh))}px`)" if isinstance(lh, (int, float)) and fs_px is not None else f"`{_format_dim(lh)}`"
                ls = _format_dim(res.get("letterSpacing", {"value": 0, "unit": "px"}))
                desc = str(v.get("$description", "")).replace("|", "\\|")
                lines3.append(f"| `--{k}` | `{ff}` | `{fs}` | `{fw}` | {lh_str} | `{ls}` | {desc} |")
        prim_t = prim.get("typography", {}) if isinstance(prim.get("typography"), dict) else {}
        if prim_t:
            lines3.extend(["", "### Primitive Scale", "", "| Token | Type | Value |", "| :--- | :--- | :--- |"])
            for k, v in prim_t.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                ttype = str(v.get("$type", "—"))
                val_s = _safe_font_family_css(v["$value"]) if ttype == "fontFamily" else _format_dim(v["$value"])
                lines3.append(f"| `--{k}` | `{ttype}` | `{val_s}` |")
        sec3_body = "\n".join(lines3)
    else:
        sec3_body = f"- **Status:** {_status_text('typography')}"

    # Section 4: Spacing, Layout & Z-Index
    sp_status = _layer_status(layers, "spacing-layout-zindex", "missing")
    if sp_status == "current":
        lines4: list[str] = []
        sem_sp = sem.get("spacing", {}) if isinstance(sem.get("spacing"), dict) else {}
        prim_sp = prim.get("spacing", {}) if isinstance(prim.get("spacing"), dict) else {}
        if sem_sp:
            lines4.extend(["### Semantic Layout", "", "| Token | Value | Reference | Usage |", "| :--- | :--- | :--- | :--- |"])
            for k, v in sem_sp.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                res = resolve_token(tokens, f"semantic.spacing.{k}", mode="light")
                ref = _extract_alias_leaf(v["$value"])
                ref_s = f"`--{ref}`" if ref else "—"
                lines4.append(f"| `--{k}` | `{_format_dim(res)}` | {ref_s} | {v.get('$description', '')} |")
        dims4, z4 = [], []
        for k, v in prim_sp.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            if v.get("$type") == "number" or "zindex" in k.lower():
                z4.append((k, v))
            else:
                dims4.append((k, v))
        if dims4:
            if lines4:
                lines4.append("")
            lines4.extend(["### Primitive Spacing Scale", "", "| Token | Value |", "| :--- | :--- |"])
            for k, v in sorted(dims4, key=lambda item: _dim_to_px(item[1]["$value"]) or 0.0):
                lines4.append(f"| `--{k}` | `{_format_dim(v['$value'])}` |")
        if z4:
            if lines4:
                lines4.append("")
            lines4.extend(["### Z-Index Layers", "", "| Token | Value | Usage |", "| :--- | :--- | :--- |"])
            for k, v in z4:
                lines4.append(f"| `--{k}` | `{v['$value']}` | {v.get('$description', '')} |")
        sec4_body = "\n".join(lines4) or "- **Status:** Current"
    else:
        sec4_body = f"- **Status:** {_status_text('spacing-layout-zindex')}"

    # Section 5: Shape, Radius & Stroke
    sh_status = _layer_status(layers, "shape-radius-stroke", "missing")
    if sh_status == "current":
        lines5: list[str] = []
        sem_sh = sem.get("shape", {}) if isinstance(sem.get("shape"), dict) else {}
        prim_sh = prim.get("shape", {}) if isinstance(prim.get("shape"), dict) else {}
        if sem_sh:
            lines5.extend(["### Semantic Shape", "", "| Token | Value | Reference | Usage |", "| :--- | :--- | :--- | :--- |"])
            for k, v in sem_sh.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                res = resolve_token(tokens, f"semantic.shape.{k}", mode="light")
                ref = _extract_alias_leaf(v["$value"])
                lines5.append(f"| `--{k}` | `{_format_dim(res)}` | {f'`--{ref}`' if ref else '—'} | {v.get('$description', '')} |")
        radii5, strokes5 = [], []
        for k, v in prim_sh.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            if "stroke" in k.lower() or "border" in k.lower():
                strokes5.append((k, v))
            else:
                radii5.append((k, v))
        if radii5:
            if lines5:
                lines5.append("")
            lines5.extend(["### Primitive Radius Scale", "", "| Token | Value |", "| :--- | :--- |"])
            for k, v in sorted(radii5, key=lambda item: _dim_to_px(item[1]["$value"]) or 0.0):
                lines5.append(f"| `--{k}` | `{_format_dim(v['$value'])}` |")
        if strokes5:
            if lines5:
                lines5.append("")
            lines5.extend(["### Primitive Stroke Widths", "", "| Token | Value | Usage |", "| :--- | :--- | :--- |"])
            for k, v in strokes5:
                lines5.append(f"| `--{k}` | `{_format_dim(v['$value'])}` | {v.get('$description', '')} |")
        sec5_body = "\n".join(lines5) or "- **Status:** Current"
    else:
        sec5_body = f"- **Status:** {_status_text('shape-radius-stroke')}"

    # Section 6: Elevation & Shadows
    el_status = _layer_status(layers, "elevation-and-shadows", "missing")
    if el_status == "current":
        lines6: list[str] = []
        sem_el = sem.get("elevation", {}) if isinstance(sem.get("elevation"), dict) else {}
        prim_el = prim.get("elevation", {}) if isinstance(prim.get("elevation"), dict) else {}
        if sem_el:
            lines6.extend(["### Semantic Elevation", "", "| Token | CSS `box-shadow` | Reference | Usage |", "| :--- | :--- | :--- | :--- |"])
            for k, v in sem_el.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                res = resolve_token(tokens, f"semantic.elevation.{k}", mode="light")
                css_s, _ = _format_shadow_css(res)
                ref = _extract_alias_leaf(v["$value"])
                lines6.append(f"| `--{k}` | `{css_s}` | {f'`--{ref}`' if ref else '—'} | {v.get('$description', '')} |")
        if prim_el:
            if lines6:
                lines6.append("")
            lines6.extend(["### Primitive Shadows", "", "| Token | CSS `box-shadow` | Specs | Usage |", "| :--- | :--- | :--- | :--- |"])
            for k, v in prim_el.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                css_s, specs = _format_shadow_css(v["$value"])
                lines6.append(f"| `--{k}` | `{css_s}` | {', '.join(specs)} | {v.get('$description', '')} |")
        sec6_body = "\n".join(lines6) or "- **Status:** Current"
    else:
        sec6_body = f"- **Status:** {_status_text('elevation-and-shadows')}"

    # Section 7: Motion & Animation
    mo_status = _layer_status(layers, "motion-and-animation", "missing")
    if mo_status == "current":
        lines7: list[str] = []
        sem_mo = sem.get("motion", {}) if isinstance(sem.get("motion"), dict) else {}
        prim_mo = prim.get("motion", {}) if isinstance(prim.get("motion"), dict) else {}
        if sem_mo:
            lines7.extend(["### Semantic Transitions", "", "| Token | Duration | Easing | Delay | Usage |", "| :--- | :--- | :--- | :--- | :--- |"])
            for k, v in sem_mo.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                res = resolve_token(tokens, f"semantic.motion.{k}", mode="light")
                if isinstance(res, dict):
                    dur = _format_dim(res.get("duration", {"value": 0, "unit": "ms"}))
                    tf = res.get("timingFunction")
                    ea = f"cubic-bezier({', '.join(str(x) for x in tf)})" if isinstance(tf, list) else str(tf or "—")
                    dl = _format_dim(res.get("delay", {"value": 0, "unit": "ms"}))
                    lines7.append(f"| `--{k}` | `{dur}` | `{ea}` | `{dl}` | {v.get('$description', '')} |")
        durs7, rest7 = [], []
        for k, v in prim_mo.items():
            if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                continue
            if v.get("$type") == "duration":
                durs7.append((k, v))
            else:
                rest7.append((k, v))
        if durs7:
            if lines7:
                lines7.append("")
            lines7.extend(["### Primitive Durations", "", "| Token | Value | Usage |", "| :--- | :--- | :--- |"])
            for k, v in sorted(durs7, key=lambda item: _duration_to_ms(item[1]["$value"]) or 0.0):
                lines7.append(f"| `--{k}` | `{_format_dim(v['$value'])}` | {v.get('$description', '')} |")
        if rest7:
            if lines7:
                lines7.append("")
            lines7.extend(["### Primitive Easing & Scale", "", "| Token | Type | Value | Usage |", "| :--- | :--- | :--- | :--- |"])
            for k, v in rest7:
                tt = str(v.get("$type", "—"))
                rv = v["$value"]
                vs = f"cubic-bezier({', '.join(str(x) for x in rv)})" if isinstance(rv, list) else _format_dim(rv)
                lines7.append(f"| `--{k}` | `{tt}` | `{vs}` | {v.get('$description', '')} |")
        sec7_body = "\n".join(lines7) or "- **Status:** Current"
    else:
        sec7_body = f"- **Status:** {_status_text('motion-and-animation')}"

    # Section 8: Opacity & Interaction State
    op_status = _layer_status(layers, "opacity-and-interaction-state", "missing")
    if op_status == "current":
        lines8: list[str] = []
        sem_op = sem.get("opacity", {}) if isinstance(sem.get("opacity"), dict) else {}
        prim_op = prim.get("opacity", {}) if isinstance(prim.get("opacity"), dict) else {}
        if sem_op:
            lines8.extend(["### Semantic Opacity", "", "| Token | Value | Reference | Usage |", "| :--- | :--- | :--- | :--- |"])
            for k, v in sem_op.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                res = resolve_token(tokens, f"semantic.opacity.{k}", mode="light")
                ref = _extract_alias_leaf(v["$value"])
                lines8.append(f"| `--{k}` | `{res}` | {f'`--{ref}`' if ref else '—'} | {v.get('$description', '')} |")
        if prim_op:
            if lines8:
                lines8.append("")
            lines8.extend(["### Primitive Opacity", "", "| Token | Value | Usage |", "| :--- | :--- | :--- |"])
            for k, v in prim_op.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                lines8.append(f"| `--{k}` | `{v['$value']}` | {v.get('$description', '')} |")
        lines8.extend(["", "> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens."])
        sec8_body = "\n".join(lines8)
    else:
        sec8_body = f"- **Status:** {_status_text('opacity-and-interaction-state')}"

    # Section 9: Sizing
    sz_status = _layer_status(layers, "sizing", "missing")
    if sz_status == "current":
        lines9: list[str] = []
        sem_sz = sem.get("sizing", {}) if isinstance(sem.get("sizing"), dict) else {}
        prim_sz = prim.get("sizing", {}) if isinstance(prim.get("sizing"), dict) else {}
        if sem_sz:
            lines9.extend(["### Semantic Control Heights", "", "| Token | Value | Reference | Usage |", "| :--- | :--- | :--- | :--- |"])
            for k, v in sem_sz.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                res = resolve_token(tokens, f"semantic.sizing.{k}", mode="light")
                ref = _extract_alias_leaf(v["$value"])
                lines9.append(f"| `--{k}` | `{_format_dim(res)}` | {f'`--{ref}`' if ref else '—'} | {v.get('$description', '')} |")
        if prim_sz:
            if lines9:
                lines9.append("")
            lines9.extend(["### Primitive Sizing", "", "| Token | Value | Usage |", "| :--- | :--- | :--- |"])
            for k, v in prim_sz.items():
                if k.startswith("$") or not isinstance(v, dict) or "$value" not in v:
                    continue
                lines9.append(f"| `--{k}` | `{_format_dim(v['$value'])}` | {v.get('$description', '')} |")
        sec9_body = "\n".join(lines9) or "- **Status:** Current"
    else:
        sec9_body = f"- **Status:** {_status_text('sizing')}"

    # Section 10: Components & Prototypes
    components = meta.get("components", []) if isinstance(meta.get("components"), list) else []
    artifacts = registry.get("artifacts", {}) if isinstance(registry.get("artifacts"), dict) else {}
    proto_recs = [
        rec for rec in artifacts.values()
        if isinstance(rec, dict) and rec.get("kind") == "prototype" and isinstance(rec.get("id"), str)
    ]

    comp_rows = "\n".join(
        f"| `{c}` | [`{c}.md`](../components/{c}.md) | [`{c}.html`](../components/{c}.html) |" for c in components
    ) or "| *(none yet)* | — | — |"

    sec10_lines = [
        "| Component | Spec (Markdown) | Interactive Viewer (HTML) |",
        "| :--- | :--- | :--- |",
        comp_rows,
    ]
    if proto_recs:
        sec10_lines.extend([
            "",
            "### Prototypes",
            "",
            "| Prototype | Target | Spec (Markdown) | Interactive Flow (HTML) |",
            "| :--- | :--- | :--- | :--- |",
        ])
        for prec in proto_recs:
            ps = prec["id"].split(":", 1)[-1]
            env = str(prec.get("environment") or "—")
            sec10_lines.append(f"| `{ps}` | `{env}` | [`{ps}.md`](../prototypes/{ps}.md) | [`{ps}.html`](../prototypes/{ps}.html) |")

    sec10_body = "\n".join(sec10_lines)
    themes_txt = ", ".join(str(t) for t in themes) if isinstance(themes, list) else str(themes)
    desc_escaped = description.replace('"', '\\"')

    return f"""---
version: "{version}"
name: "{name}"
namespace: "{ns}"
description: "{desc_escaped}"
systemRevision: {system_rev}
systemState: "{system_state}"
accessibilityProfile: "{a11y}"
palettePhilosophy: "{philosophy}"
colorHarmony: "{harmony}"
primaryColorStandard: "{color_std}"
seedColor: "{seed_color}"
seedOklch: {json.dumps(seed_oklch)}
themes: {json.dumps(themes)}
optionalLayers: {json.dumps(opt_layers)}
---

# {name} — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

{description}

| Property | Value |
| :--- | :--- |
| System Name | {name} |
| Token Namespace | `{ns}` |
| Version / Revision | `{version}` / Revision `{system_rev}` (`{system_state}`) |
| Accessibility Profile | `{a11y}` |
| Palette Philosophy | `{philosophy}` |
| Color Harmony | `{harmony}` |
| Primary Color Standard | `{color_std}` |
| Seed Color | {seed_display} |
| Themes | `{themes_txt}` |

## 2. Color Palette

{sec2_body}

## 3. Typography

{sec3_body}

## 4. Spacing, Layout & Z-Index

{sec4_body}

## 5. Shape, Radius & Stroke

{sec5_body}

## 6. Elevation & Shadows

{sec6_body}

## 7. Motion & Animation

{sec7_body}

## 8. Opacity & Interaction State

{sec8_body}

## 9. Sizing

{sec9_body}

## 10. Components

{sec10_body}
"""
