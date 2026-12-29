"""Color conversions, perceptual palettes, and dual-gate contrast evaluation.

Attribution:
- Baseline color math, OKLCH gamut mapping, harmony seed generation, and inspired
  palette step tables are preserved and adapted from the read-only baseline engine:
  `plugins/design-system/skills/design-system-create/scripts/design_system_engine.py`.
- APCA-W3 0.0.98G-4g (apca-w3 0.1.9 beta) constants and Table A font size/weight
  lookup thresholds are loaded from the pinned asset:
  `authoring/assets/apca-lookup-table.json` (copied from the baseline asset).

Note on palette philosophies:
- Generated scales for "Tonal Palette", "Carbon (IBM)", and "Radix Colors" are
  perceptual OKLCH-inspired approximations that preserve the baseline step sets
  and role mappings. They are NOT official branded Material, IBM Carbon, or
  Radix color generation algorithms.
"""

from __future__ import annotations

import json
import math
import re
from functools import lru_cache
from pathlib import Path
from typing import Any, Sequence

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"

ACCEPTED_ACCESSIBILITY_LEVELS = (
    "WCAG 2.2 AA + APCA",
    "WCAG 2.2 AAA",
    "WCAG 2.2 AAA + APCA",
)
_PROFILE_TO_TABLE_KEY = {
    "WCAG 2.2 AA + APCA": "WCAG 2.2 AA + APCA",
    "WCAG 2.2 AAA": "WCAG 2.2 AAA",
    "WCAG 2.2 AAA + APCA": "WCAG 2.2 AAA",
}
ACCEPTED_COLOR_STANDARDS = ("OKLCH", "HEX", "RGB")
ACCEPTED_HARMONY_SCHEMES = (
    "Monochromatic",
    "Analogous",
    "Complementary",
    "Split-Complementary",
    "Triadic",
    "Tetradic",
)
ACCEPTED_PALETTE_PHILOSOPHIES = ("Tonal Palette", "Carbon (IBM)", "Radix Colors")

TEXT_ROLES = frozenset({"body", "content", "large"})
SPOT_ROLES = frozenset({"spot"})
WCAG_NON_TEXT_ROLES = frozenset({"ui", "focus"})
POLICY_ONLY_NON_TEXT_ROLES = frozenset({"divider"})

# APCA-W3 0.0.98G-4g / apca-w3 0.1.9 official constants
APCA_MAIN_TRC = 2.4
APCA_SRCO = 0.2126729
APCA_SGCO = 0.7151522
APCA_SBCO = 0.0721750
APCA_BLK_THRS = 0.022
APCA_BLK_CLMP = 1.414
APCA_DELTA_Y_MIN = 0.0005
APCA_NORM_BG = 0.56
APCA_NORM_TXT = 0.57
APCA_REV_BG = 0.65
APCA_REV_TXT = 0.62
APCA_SCALE = 1.14
APCA_LO_CLIP = 0.1
APCA_LO_OFFSET = 0.027


@lru_cache(maxsize=1)
def load_apca_lookup_table() -> dict[str, Any]:
    """Load the pinned APCA lookup table asset."""
    path = ASSETS_DIR / "apca-lookup-table.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _cbrt(x: float) -> float:
    return math.copysign(abs(x) ** (1.0 / 3.0), x)


def _srgb_channel_to_linear(c: float) -> float:
    if c <= 0.04045:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def _linear_to_srgb_channel(c: float) -> float:
    if c <= 0.0031308:
        return 12.92 * c
    return 1.055 * (c ** (1.0 / 2.4)) - 0.055


def hex_to_srgb(hex_color: str) -> tuple[float, float, float]:
    """Convert 3-digit or 6-digit hex color string to normalized sRGB tuple in [0, 1]."""
    h = hex_color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"Invalid 6-digit hex color: {hex_color}")
    return (
        int(h[0:2], 16) / 255.0,
        int(h[2:4], 16) / 255.0,
        int(h[4:6], 16) / 255.0,
    )


def srgb_to_hex(rgb: Sequence[float]) -> str:
    """Convert normalized sRGB channels in [0, 1] to lowercase #rrggbb hex string."""
    r, g, b = (max(0, min(255, round(float(ch) * 255.0))) for ch in rgb)
    return f"#{r:02x}{g:02x}{b:02x}"


def srgb_to_oklch(
    r_or_rgb: float | Sequence[float],
    g: float | None = None,
    b: float | None = None,
) -> tuple[float, float, float]:
    """Convert sRGB channels to OKLCH (L, C, H).

    Accepts either `(r, g, b)` or a 3-element sequence `rgb` for baseline compatibility.
    """
    if g is None and b is None:
        if not isinstance(r_or_rgb, Sequence) or len(r_or_rgb) != 3:
            raise ValueError("srgb_to_oklch expects (r, g, b) or a 3-element sRGB sequence")
        r_in, g_in, b_in = (float(ch) for ch in r_or_rgb)
    elif g is not None and b is not None and not isinstance(r_or_rgb, Sequence):
        r_in, g_in, b_in = float(r_or_rgb), float(g), float(b)
    else:
        raise ValueError("srgb_to_oklch expects (r, g, b) or a 3-element sRGB sequence")

    r, g_lin, b_lin = (
        _srgb_channel_to_linear(r_in),
        _srgb_channel_to_linear(g_in),
        _srgb_channel_to_linear(b_in),
    )
    l_ = 0.4122214708 * r + 0.5363325363 * g_lin + 0.0514459929 * b_lin
    m_ = 0.2119034982 * r + 0.6806995451 * g_lin + 0.1073969566 * b_lin
    s_ = 0.0883024619 * r + 0.2817188376 * g_lin + 0.6299787005 * b_lin

    l_c = _cbrt(l_)
    m_c = _cbrt(m_)
    s_c = _cbrt(s_)

    L = 0.2104542553 * l_c + 0.7936177850 * m_c - 0.0040720468 * s_c
    a = 1.9779984951 * l_c - 2.4285922050 * m_c + 0.4505937099 * s_c
    b_ok = 0.0259040371 * l_c + 0.7827717662 * m_c - 0.8086757660 * s_c

    C = math.hypot(a, b_ok)
    H = (math.degrees(math.atan2(b_ok, a)) + 360.0) % 360.0 if C > 1e-7 else 0.0
    return (round(max(0.0, min(1.0, L)), 4), round(C, 4), round(H, 2))


def oklch_to_linear_srgb(l: float, c: float, h: float) -> tuple[float, float, float]:
    """Convert OKLCH (L, C, H) to linear sRGB."""
    h_rad = math.radians(h)
    a = c * math.cos(h_rad)
    b = c * math.sin(h_rad)

    l_ = l + 0.3963377774 * a + 0.2158037573 * b
    m_ = l - 0.1055613458 * a - 0.0638541728 * b
    s_ = l - 0.0894841775 * a - 1.2914855480 * b

    l3 = l_ * l_ * l_
    m3 = m_ * m_ * m_
    s3 = s_ * s_ * s_

    r = +4.0767416621 * l3 - 3.3077115913 * m3 + 0.2309699292 * s3
    g = -1.2684380046 * l3 + 2.6097574011 * m3 - 0.3413193965 * s3
    b_lin = -0.0041960863 * l3 - 0.7034186147 * m3 + 1.7076147010 * s3
    return (r, g, b_lin)


def _in_srgb_gamut(lin_rgb: Sequence[float], eps: float = 1e-6) -> bool:
    return all(-eps <= ch <= 1.0 + eps for ch in lin_rgb)


def gamut_map_oklch_to_srgb(
    l: float, c: float, h: float
) -> tuple[float, float, float, list[float], str]:
    """Map OKLCH into sRGB gamut via 32-iteration binary-search chroma reduction at fixed L and H.

    Preserves the baseline 5-tuple return signature: `(L_mapped, C_mapped, H_norm, srgb_list, hex_str)`.
    """
    l_clamped = max(0.0, min(1.0, float(l)))
    h_norm = float(h) % 360.0
    c_val = max(0.0, float(c))

    if l_clamped <= 0.0001:
        return (0.0, 0.0, h_norm, [0.0, 0.0, 0.0], "#000000")
    if l_clamped >= 0.9999:
        return (1.0, 0.0, h_norm, [1.0, 1.0, 1.0], "#ffffff")

    lin = oklch_to_linear_srgb(l_clamped, c_val, h_norm)
    if not _in_srgb_gamut(lin):
        lo, hi = 0.0, c_val
        for _ in range(32):
            mid = (lo + hi) * 0.5
            if _in_srgb_gamut(oklch_to_linear_srgb(l_clamped, mid, h_norm)):
                lo = mid
            else:
                hi = mid
        c_val = lo
        lin = oklch_to_linear_srgb(l_clamped, c_val, h_norm)

    srgb = [
        round(max(0.0, min(1.0, _linear_to_srgb_channel(max(0.0, min(1.0, ch))))), 4)
        for ch in lin
    ]
    hex_val = srgb_to_hex(srgb)
    return (round(l_clamped, 4), round(c_val, 4), round(h_norm, 2), srgb, hex_val)


def parse_color(value: str | dict[str, Any]) -> dict[str, Any]:
    """Parse hex, rgb(...), oklch(...), or DTCG 2025.10 color object into canonical representations."""
    alpha = 1.0
    if isinstance(value, dict):
        cs = value.get("colorSpace", "srgb")
        comps = value.get("components", [0, 0, 0])
        alpha = float(value.get("alpha", 1.0))
        if cs == "oklch":
            l_v, c_v, h_v = (0.0 if x == "none" else float(x) for x in comps[:3])
            l_m, c_m, h_m, srgb, hex_val = gamut_map_oklch_to_srgb(l_v, c_v, h_v)
            oklch = [l_m, c_m, h_m]
        elif cs == "srgb":
            srgb = [
                round(max(0.0, min(1.0, 0.0 if x == "none" else float(x))), 4)
                for x in comps[:3]
            ]
            hex_val = value.get("hex") or srgb_to_hex(srgb)
            oklch = list(srgb_to_oklch(srgb))
        elif "hex" in value:
            srgb = list(hex_to_srgb(str(value["hex"])))
            hex_val = srgb_to_hex(srgb)
            oklch = list(srgb_to_oklch(srgb))
        else:
            raise ValueError(f"Unsupported DTCG color object: {value}")
    elif isinstance(value, str):
        s = value.strip()
        if s.startswith("#"):
            srgb = [round(ch, 4) for ch in hex_to_srgb(s)]
            hex_val = srgb_to_hex(srgb)
            oklch = list(srgb_to_oklch(srgb))
        elif s.lower().startswith("rgb"):
            nums = [float(x) for x in re.findall(r"[\d.]+", s)]
            if len(nums) < 3:
                raise ValueError(f"Invalid rgb() string: {value}")
            srgb = [round(max(0.0, min(1.0, n / 255.0)), 4) for n in nums[:3]]
            if len(nums) >= 4:
                alpha = max(0.0, min(1.0, nums[3]))
            hex_val = srgb_to_hex(srgb)
            oklch = list(srgb_to_oklch(srgb))
        elif s.lower().startswith("oklch"):
            nums = [float(x) for x in re.findall(r"[-+]?[\d.]+", s)]
            if len(nums) < 3:
                raise ValueError(f"Invalid oklch() string: {value}")
            l_in = nums[0] / 100.0 if "%" in s.split()[0] else nums[0]
            l_m, c_m, h_m, srgb, hex_val = gamut_map_oklch_to_srgb(l_in, nums[1], nums[2])
            if len(nums) >= 4:
                alpha = max(0.0, min(1.0, nums[3]))
            oklch = [l_m, c_m, h_m]
        else:
            raise ValueError(f"Unsupported color string: {value}")
    else:
        raise ValueError(f"Unsupported color value type: {type(value)}")

    r8, g8, b8 = (max(0, min(255, round(ch * 255.0))) for ch in srgb)
    return {
        "oklch": oklch,
        "srgb": srgb,
        "hex": hex_val,
        "rgb_css": f"rgb({r8}, {g8}, {b8})",
        "oklch_css": f"oklch({oklch[0]:.4f} {oklch[1]:.4f} {oklch[2]:.2f})",
        "alpha": round(alpha, 4),
    }


def composite_srgb(
    fg_rgb: Sequence[float],
    bg_rgb: Sequence[float],
    alpha: float,
) -> tuple[float, float, float]:
    """Alpha-composite foreground over opaque background in sRGB (Porter-Duff source-over)."""
    a = float(alpha)
    if not (0.0 <= a <= 1.0):
        raise ValueError(f"Alpha must be in [0, 1], got {alpha}")
    return (
        fg_rgb[0] * a + bg_rgb[0] * (1.0 - a),
        fg_rgb[1] * a + bg_rgb[1] * (1.0 - a),
        fg_rgb[2] * a + bg_rgb[2] * (1.0 - a),
    )


def wcag_relative_luminance(hex_str: str) -> float:
    """Compute WCAG 2.2 relative luminance from an sRGB hex string."""
    r, g, b = (_srgb_channel_to_linear(ch) for ch in hex_to_srgb(hex_str))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag_contrast_ratio(hex1: str, hex2: str) -> float:
    """Compute raw unrounded WCAG 2.2 contrast ratio between two hex colors."""
    y1 = wcag_relative_luminance(hex1)
    y2 = wcag_relative_luminance(hex2)
    lighter = max(y1, y2)
    darker = min(y1, y2)
    return (lighter + 0.05) / (darker + 0.05)


def _apca_screen_luminance(hex_str: str) -> float:
    r, g, b = hex_to_srgb(hex_str)
    ys = (
        APCA_SRCO * (r ** APCA_MAIN_TRC)
        + APCA_SGCO * (g ** APCA_MAIN_TRC)
        + APCA_SBCO * (b ** APCA_MAIN_TRC)
    )
    if ys < 0.0:
        return 0.0
    if ys <= APCA_BLK_THRS:
        return ys + ((APCA_BLK_THRS - ys) ** APCA_BLK_CLMP)
    return ys


def apca_contrast_lc(text_hex: str, bg_hex: str) -> float:
    """Compute raw unrounded signed APCA-W3 0.0.98G-4g Lightness Contrast (Lc).

    Positive Lc indicates dark text on light background (BoW).
    Negative Lc indicates light text on dark background (WoB).
    """
    y_txt = _apca_screen_luminance(text_hex)
    y_bg = _apca_screen_luminance(bg_hex)

    if abs(y_bg - y_txt) < APCA_DELTA_Y_MIN:
        return 0.0

    if y_bg > y_txt:
        sapc = ((y_bg ** APCA_NORM_BG) - (y_txt ** APCA_NORM_TXT)) * APCA_SCALE
        if sapc < APCA_LO_CLIP:
            return 0.0
        return (sapc - APCA_LO_OFFSET) * 100.0

    sapc = ((y_bg ** APCA_REV_BG) - (y_txt ** APCA_REV_TXT)) * APCA_SCALE
    if sapc > -APCA_LO_CLIP:
        return 0.0
    return (sapc + APCA_LO_OFFSET) * 100.0


def meets_wcag_threshold(raw_ratio: float, threshold: float) -> bool:
    """Compare raw unrounded WCAG contrast ratio against threshold before any display rounding."""
    return float(raw_ratio) >= float(threshold)


def meets_apca_threshold(raw_lc: float, threshold: float) -> bool:
    """Compare raw unrounded signed APCA Lc magnitude against threshold before any display rounding."""
    return abs(float(raw_lc)) >= float(threshold)


def lookup_apca_floor(
    font_px: float,
    font_weight: int,
    role: str = "body",
    table: dict[str, Any] | None = None,
) -> tuple[float | None, bool, str | None]:
    """Resolve APCA Table A minimum |Lc| floor for a text role at `(font_px, font_weight)`.

    Returns `(floor, cell_eligible, reason)`.
    For non-text roles, returns `(None, True, 'non_text_role')`.
    """
    if role not in TEXT_ROLES and role not in SPOT_ROLES:
        return (None, True, "non_text_role")

    tbl = table if table is not None else load_apca_lookup_table()
    table_a = tbl["table_a_min_lc"]
    weights: list[int] = [int(w) for w in table_a["weights"]]
    rows: dict[str, list[Any]] = table_a["rows"]

    sorted_sizes = sorted(int(sz) for sz in rows.keys())
    f_px = float(font_px)
    if f_px < sorted_sizes[0]:
        return (None, False, "font_size_below_table_min")

    # Conservative floor: select the largest table size <= font_px
    selected_size = sorted_sizes[0]
    for sz in sorted_sizes:
        if sz <= f_px:
            selected_size = sz
        else:
            break

    # Conservative weight mapping: largest supported weight <= clamped font_weight
    fw = max(weights[0], min(weights[-1], int(font_weight)))
    weight_idx = 0
    for idx, w in enumerate(weights):
        if w <= fw:
            weight_idx = idx
        else:
            break

    cell = rows[str(selected_size)][weight_idx]
    if cell is None:
        return (None, False, "font_size_weight_ineligible")
    if cell == "spot":
        if role in SPOT_ROLES:
            return (None, True, "spot_only_cell")
        return (None, False, "spot_only_for_text_role")
    return (float(cell), True, None)


def evaluate_contrast_pair(
    text_hex: str,
    bg_hex: str,
    role: str = "body",
    level: str = "WCAG 2.2 AA + APCA",
    font_px: float = 16,
    font_weight: int = 400,
    text_alpha: float = 1,
    bg_alpha: float = 1,
    backdrop_hex: str | None = None,
) -> dict[str, Any]:
    """Evaluate a color pair under WCAG 2.2, APCA 0.0.98G-4g, and plugin policy rules.

    - Compares raw unrounded WCAG ratios and signed APCA Lc values against thresholds.
    - Enforces both profile role floors and `apca-lookup-table.json` font size/weight
      lookup floors for text roles.
    - Returns `status='unverified'` with `None` pass booleans when `bg_alpha < 1`
      and no opaque `backdrop_hex` is supplied.
    - Keeps non-text plugin policies distinct from WCAG text readability criteria.
    """
    if level not in _PROFILE_TO_TABLE_KEY:
        raise ValueError(f"Unsupported accessibility level: {level}")
    if not (0.0 <= float(text_alpha) <= 1.0):
        raise ValueError(f"text_alpha must be in [0, 1], got {text_alpha}")
    if not (0.0 <= float(bg_alpha) <= 1.0):
        raise ValueError(f"bg_alpha must be in [0, 1], got {bg_alpha}")

    table = load_apca_lookup_table()
    table_key = _PROFILE_TO_TABLE_KEY[level]
    profile_thresholds = table["dual_gate_thresholds"][table_key]
    if role not in profile_thresholds or not isinstance(profile_thresholds[role], dict):
        raise ValueError(f"Unsupported contrast role: {role}")
    thresholds = profile_thresholds[role]

    is_text_role = role in TEXT_ROLES
    is_spot_role = role in SPOT_ROLES
    is_wcag_non_text = role in WCAG_NON_TEXT_ROLES
    is_policy_only = role in POLICY_ONLY_NON_TEXT_ROLES

    wcag_threshold: float | None = (
        float(thresholds["wcag_min"]) if (is_text_role or is_wcag_non_text) else None
    )
    apca_role_floor: float = float(thresholds["apca_min"])

    if is_text_role or is_spot_role:
        apca_lookup_floor, cell_eligible, lookup_reason = lookup_apca_floor(
            font_px=font_px,
            font_weight=font_weight,
            role=role,
            table=table,
        )
    else:
        apca_lookup_floor, cell_eligible, lookup_reason = (None, True, None)

    # Unverified when background is translucent and no opaque backdrop is provided
    if float(bg_alpha) < 1.0 and backdrop_hex is None:
        return {
            "textHex": text_hex,
            "bgHex": bg_hex,
            "role": role,
            "level": level,
            "fontPx": float(font_px),
            "fontWeight": int(font_weight),
            "textAlpha": float(text_alpha),
            "bgAlpha": float(bg_alpha),
            "backdropHex": backdrop_hex,
            "effectiveTextHex": None,
            "effectiveBgHex": None,
            "wcagRatio": None,
            "apcaLc": None,
            "wcagThreshold": wcag_threshold,
            "apcaRoleFloor": apca_role_floor,
            "apcaLookupFloor": apca_lookup_floor,
            "wcagPassed": None,
            "apcaPassed": None,
            "policyPassed": None,
            "lookupEligible": None,
            "glareWarning": False,
            "status": "unverified",
            "reason": "transparent_background_without_backdrop",
        }

    # Resolve effective alpha-composited colors
    bg_rgb = hex_to_srgb(bg_hex)
    if float(bg_alpha) < 1.0:
        backdrop_rgb = hex_to_srgb(backdrop_hex)  # type: ignore[arg-type]
        effective_bg_rgb = composite_srgb(bg_rgb, backdrop_rgb, float(bg_alpha))
    else:
        effective_bg_rgb = bg_rgb
    effective_bg_hex = srgb_to_hex(effective_bg_rgb)

    text_rgb = hex_to_srgb(text_hex)
    if float(text_alpha) < 1.0:
        effective_text_rgb = composite_srgb(text_rgb, effective_bg_rgb, float(text_alpha))
    else:
        effective_text_rgb = text_rgb
    effective_text_hex = srgb_to_hex(effective_text_rgb)

    raw_wcag = wcag_contrast_ratio(effective_text_hex, effective_bg_hex)
    raw_apca = apca_contrast_lc(effective_text_hex, effective_bg_hex)

    wcag_passed: bool | None
    apca_passed: bool
    lookup_eligible: bool | None
    policy_passed: bool
    glare_warning = False
    reason = lookup_reason

    if is_text_role:
        wcag_passed = meets_wcag_threshold(raw_wcag, wcag_threshold)  # type: ignore[arg-type]
        if not cell_eligible or apca_lookup_floor is None:
            lookup_eligible = False
            apca_passed = False
        else:
            lookup_eligible = meets_apca_threshold(raw_apca, apca_lookup_floor)
            apca_passed = meets_apca_threshold(raw_apca, apca_role_floor) and lookup_eligible
        glare_warning = (
            role == "large"
            and float(font_px) > 36.0
            and int(font_weight) >= 700
            and abs(raw_apca) > float(thresholds.get("apca_max_glare", 90.0))
        )
        policy_passed = bool(wcag_passed and apca_passed and not glare_warning)
    elif is_spot_role:
        wcag_passed = None
        if not cell_eligible:
            lookup_eligible = False
            apca_passed = False
        else:
            effective_floor = apca_lookup_floor if apca_lookup_floor is not None else apca_role_floor
            lookup_eligible = meets_apca_threshold(raw_apca, effective_floor)
            apca_passed = meets_apca_threshold(raw_apca, apca_role_floor) and lookup_eligible
        policy_passed = apca_passed
    elif is_wcag_non_text:
        wcag_passed = meets_wcag_threshold(raw_wcag, wcag_threshold)  # type: ignore[arg-type]
        lookup_eligible = None
        apca_passed = meets_apca_threshold(raw_apca, apca_role_floor)
        policy_passed = bool(wcag_passed and apca_passed)
    else:  # is_policy_only (e.g. divider)
        wcag_passed = None
        lookup_eligible = None
        apca_passed = meets_apca_threshold(raw_apca, apca_role_floor)
        policy_passed = apca_passed

    return {
        "textHex": text_hex,
        "bgHex": bg_hex,
        "role": role,
        "level": level,
        "fontPx": float(font_px),
        "fontWeight": int(font_weight),
        "textAlpha": float(text_alpha),
        "bgAlpha": float(bg_alpha),
        "backdropHex": backdrop_hex,
        "effectiveTextHex": effective_text_hex,
        "effectiveBgHex": effective_bg_hex,
        "wcagRatio": raw_wcag,
        "apcaLc": raw_apca,
        "wcagThreshold": wcag_threshold,
        "apcaRoleFloor": apca_role_floor,
        "apcaLookupFloor": apca_lookup_floor,
        "wcagPassed": wcag_passed,
        "apcaPassed": apca_passed,
        "policyPassed": policy_passed,
        "lookupEligible": lookup_eligible,
        "glareWarning": glare_warning,
        "status": "passed" if policy_passed else "failed",
        "reason": reason,
    }


def suggest_accessible_tone(
    text_oklch: Sequence[float],
    bg_hex: str,
    role: str = "body",
    level: str = "WCAG 2.2 AA + APCA",
    font_px: float = 16.0,
    font_weight: int = 400,
) -> dict[str, Any]:
    """Find nearest perceptual OKLCH lightness adjustment that passes dual-gate contrast."""
    bg_l = parse_color(bg_hex)["oklch"][0]
    base_l, base_c, base_h = (float(x) for x in text_oklch)
    prefer_dark = bg_l >= 0.55

    candidates: list[tuple[float, str, list[float], dict[str, Any]]] = []
    for step in range(0, 101):
        cand_l = step / 100.0
        l_m, c_m, h_m, _, cand_hex = gamut_map_oklch_to_srgb(cand_l, base_c, base_h)
        ev = evaluate_contrast_pair(
            cand_hex,
            bg_hex,
            role=role,
            level=level,
            font_px=font_px,
            font_weight=font_weight,
        )
        if ev["status"] == "passed":
            dist = abs(cand_l - base_l) + (
                0.05
                if (prefer_dark and cand_l > bg_l) or (not prefer_dark and cand_l < bg_l)
                else 0.0
            )
            candidates.append((dist, cand_hex, [l_m, c_m, h_m], ev))

    if candidates:
        candidates.sort(key=lambda item: item[0])
        _, best_hex, best_oklch, best_ev = candidates[0]
        return {"hex": best_hex, "oklch": best_oklch, "evaluation": best_ev}

    fallback_hex = "#000000" if prefer_dark else "#ffffff"
    return {
        "hex": fallback_hex,
        "oklch": parse_color(fallback_hex)["oklch"],
        "evaluation": evaluate_contrast_pair(
            fallback_hex,
            bg_hex,
            role=role,
            level=level,
            font_px=font_px,
            font_weight=font_weight,
        ),
    }


def generate_harmony_seeds(primary_hex: str, harmony: str) -> dict[str, list[float]]:
    """Derive brand/accent seeds in perceptual OKLCH + chroma-harmonized functional status seeds.

    Preserves all six baseline harmony schemes: Monochromatic, Analogous,
    Complementary, Split-Complementary, Triadic, and Tetradic.
    """
    if harmony not in ACCEPTED_HARMONY_SCHEMES:
        raise ValueError(f"Unsupported color harmony scheme: {harmony}")
    parsed = parse_color(primary_hex)
    l0, c0, h0 = parsed["oklch"]
    c_brand = max(0.08, min(0.22, c0 if c0 > 0.04 else 0.14))

    if harmony == "Monochromatic":
        seeds: dict[str, list[float]] = {
            "primary": [l0, c_brand, h0],
            "secondary": [l0, round(c_brand * 0.55, 4), h0],
            "accent": [l0, round(min(0.24, c_brand * 0.85), 4), h0],
        }
    elif harmony == "Analogous":
        seeds = {
            "primary": [l0, c_brand, h0],
            "secondary": [l0, c_brand, round((h0 + 30.0) % 360.0, 2)],
            "accent": [l0, c_brand, round((h0 + 330.0) % 360.0, 2)],
        }
    elif harmony == "Complementary":
        comp = round((h0 + 180.0) % 360.0, 2)
        seeds = {
            "primary": [l0, c_brand, h0],
            "secondary": [l0, round(c_brand * 0.85, 4), comp],
            "accent": [l0, round(min(0.24, c_brand * 1.1), 4), comp],
        }
    elif harmony == "Split-Complementary":
        seeds = {
            "primary": [l0, c_brand, h0],
            "secondary": [l0, c_brand, round((h0 + 150.0) % 360.0, 2)],
            "accent": [l0, c_brand, round((h0 + 210.0) % 360.0, 2)],
        }
    elif harmony == "Triadic":
        seeds = {
            "primary": [l0, c_brand, h0],
            "secondary": [l0, c_brand, round((h0 + 120.0) % 360.0, 2)],
            "accent": [l0, c_brand, round((h0 + 240.0) % 360.0, 2)],
        }
    else:  # Tetradic
        seeds = {
            "primary": [l0, c_brand, h0],
            "secondary": [l0, c_brand, round((h0 + 60.0) % 360.0, 2)],
            "accent": [l0, c_brand, round((h0 + 180.0) % 360.0, 2)],
            "quaternary": [l0, c_brand, round((h0 + 240.0) % 360.0, 2)],
        }

    seeds["neutral"] = [0.55, round(min(0.015, c_brand * 0.12), 4), h0]
    seeds["success"] = [0.60, round(max(0.12, min(0.18, c_brand)), 4), 145.0]
    seeds["warning"] = [0.72, round(max(0.13, min(0.18, c_brand)), 4), 75.0]
    seeds["danger"] = [0.56, round(max(0.15, min(0.21, c_brand)), 4), 25.0]
    seeds["info"] = [0.58, round(max(0.12, min(0.18, c_brand)), 4), 250.0]
    return seeds


def make_dtcg_color_token(
    l: float,
    c: float,
    h: float,
    color_standard: str,
    description: str,
) -> dict[str, Any]:
    """Build a W3C DTCG 2025.10 color token with automatic HEX/sRGB fallback."""
    if color_standard not in ACCEPTED_COLOR_STANDARDS:
        raise ValueError(f"Unsupported color standard: {color_standard}")
    l_m, c_m, h_m, srgb, hex_val = gamut_map_oklch_to_srgb(l, c, h)
    r8, g8, b8 = (max(0, min(255, round(ch * 255.0))) for ch in srgb)
    rgb_css = f"rgb({r8}, {g8}, {b8})"
    oklch_css = f"oklch({l_m:.4f} {c_m:.4f} {h_m:.2f})"

    if color_standard == "OKLCH":
        val_obj: dict[str, Any] = {
            "colorSpace": "oklch",
            "components": [l_m, c_m, h_m],
            "alpha": 1,
            "hex": hex_val,
        }
        primary_css = oklch_css
    else:
        val_obj = {
            "colorSpace": "srgb",
            "components": srgb,
            "alpha": 1,
            "hex": hex_val,
        }
        primary_css = hex_val if color_standard == "HEX" else rgb_css

    return {
        "$type": "color",
        "$value": val_obj,
        "$description": description,
        "$extensions": {
            "com.design-system.color": {
                "primaryStandard": color_standard,
                "css": primary_css,
                "oklch": [l_m, c_m, h_m],
                "srgbHex": hex_val,
                "srgbRgb": rgb_css,
                "srgbComponents": srgb,
            }
        },
    }


def generate_palette_scales(
    seeds: dict[str, list[float]],
    philosophy: str,
    color_standard: str = "OKLCH",
) -> dict[str, dict[str, dict[str, Any]]]:
    """Generate primitive color scales under Tonal Palette, Carbon (IBM), or Radix Colors.

    These scales are OKLCH-inspired approximations preserving the baseline step sets
    (13-step Tonal, 10-step Carbon + white/black, 12-step light + 12-step dark Radix),
    not official branded Material, IBM Carbon, or Radix generation algorithms.
    """
    if philosophy not in ACCEPTED_PALETTE_PHILOSOPHIES:
        raise ValueError(f"Unsupported color palette philosophy: {philosophy}")

    scales: dict[str, dict[str, dict[str, Any]]] = {}

    if philosophy == "Tonal Palette":
        # 13-step tonal scale (0..100), inspired approximation of M3 tonal progression
        steps = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 99, 100]
        for role_name, (_, base_c, base_h) in seeds.items():
            scales[role_name] = {}
            for step in steps:
                target_l = step / 100.0
                taper = math.sin(math.pi * target_l) ** 0.75 if 0 < step < 100 else 0.0
                c_step = base_c * taper
                scales[role_name][str(step)] = make_dtcg_color_token(
                    target_l,
                    c_step,
                    base_h,
                    color_standard,
                    f"{role_name.title()} tonal-inspired palette step {step}",
                )

    elif philosophy == "Carbon (IBM)":
        # 10-step scale (10..100) + white/black, inspired approximation of Carbon progression
        carbon_lightness = {
            "10": 0.96,
            "20": 0.89,
            "30": 0.80,
            "40": 0.70,
            "50": 0.60,
            "60": 0.50,
            "70": 0.41,
            "80": 0.32,
            "90": 0.23,
            "100": 0.14,
        }
        for role_name, (_, base_c, base_h) in seeds.items():
            scales[role_name] = {}
            for step, target_l in carbon_lightness.items():
                taper = math.sin(math.pi * target_l) ** 0.65
                c_step = base_c * taper
                scales[role_name][step] = make_dtcg_color_token(
                    target_l,
                    c_step,
                    base_h,
                    color_standard,
                    f"{role_name.title()} Carbon-inspired scale step {step}",
                )
        scales["neutral"]["white"] = make_dtcg_color_token(
            1.0, 0.0, 0.0, color_standard, "Carbon-inspired pure white"
        )
        scales["neutral"]["black"] = make_dtcg_color_token(
            0.0, 0.0, 0.0, color_standard, "Carbon-inspired pure black"
        )

    else:  # Radix Colors (12-step light + 12-step dark functional scale, inspired approximation)
        radix_light = [
            (1, 0.99, 0.08),
            (2, 0.97, 0.14),
            (3, 0.94, 0.25),
            (4, 0.90, 0.36),
            (5, 0.85, 0.48),
            (6, 0.80, 0.58),
            (7, 0.73, 0.70),
            (8, 0.64, 0.85),
            (9, 0.54, 1.00),
            (10, 0.48, 0.96),
            (11, 0.42, 0.82),
            (12, 0.22, 0.55),
        ]
        radix_dark = [
            (1, 0.14, 0.12),
            (2, 0.17, 0.18),
            (3, 0.21, 0.30),
            (4, 0.25, 0.42),
            (5, 0.30, 0.52),
            (6, 0.36, 0.62),
            (7, 0.44, 0.74),
            (8, 0.54, 0.86),
            (9, 0.62, 1.00),
            (10, 0.68, 0.95),
            (11, 0.82, 0.78),
            (12, 0.95, 0.35),
        ]
        for role_name, (_, base_c, base_h) in seeds.items():
            scales[role_name] = {}
            for step, target_l, c_mult in radix_light:
                scales[role_name][str(step)] = make_dtcg_color_token(
                    target_l,
                    base_c * c_mult,
                    base_h,
                    color_standard,
                    f"{role_name.title()} Radix-inspired light functional step {step}",
                )
            for step, target_l, c_mult in radix_dark:
                scales[role_name][f"dark-{step}"] = make_dtcg_color_token(
                    target_l,
                    base_c * c_mult,
                    base_h,
                    color_standard,
                    f"{role_name.title()} Radix-inspired dark functional step {step}",
                )

    return scales
