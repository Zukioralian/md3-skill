#!/usr/bin/env python3
"""Generate an MD3 color scheme from one seed color, in HCT.

The scheme is computed, not eyeballed. The seed is converted to HCT
(hue and chroma from CAM16 under the default Material viewing
conditions, tone from CIE L*), tonal palettes are built per scheme
variant, and roles take fixed tones from those palettes. The HCT
conversion matches material-color-utilities reference values: red
#FF0000 is hue 27.408, chroma 113.358, tone 53.233; green #00FF00 is
142.140, 108.410, 87.737; blue #0000FF is 282.788, 87.231, 32.303.

Variants: tonal-spot (default, calm, seed hue throughout, tertiary
rotated 60 degrees), expressive (primary hue rotated 240 degrees,
secondary and tertiary by the piecewise rotation tables, neutral
shifted 15 degrees), neutral (near-grey palettes). Other Material
variants, contrast levels above standard, and image-derived seeds
need material-color-utilities itself; this script covers the common
seed-to-scheme path with no dependencies.

Spec versions: 2025 (default) puts light on-container roles at tone
30 and dark surface-container-lowest at tone 0. 2021 puts light
on-container at tone 10 and dark surface-container-lowest at tone 4.
Name the spec a project follows; do not mix tones from both.

Usage:
    generate_scheme.py #B4552D
    generate_scheme.py #B4552D --variant expressive --spec 2021
    generate_scheme.py #B4552D --format css
    generate_scheme.py #B4552D --format manifest > scheme.json

The manifest format matches audit_contrast.py, so a generated scheme
can be checked in the same step:
    generate_scheme.py #B4552D --format manifest > scheme.json
    audit_contrast.py scheme.json

Standard contrast only. Always run the contrast audit on the result:
a generated scheme is a starting point with known tones, and custom
seeds at extreme chroma can still push a pair under its threshold.
"""

import argparse
import json
import math
import sys

# sRGB and XYZ, D65. Matrices follow material-color-utilities.
XYZ_FROM_LINEAR = (
    (41.233895, 35.762064, 18.051042),
    (21.26, 71.52, 7.22),
    (1.932141, 11.916382, 95.034478),
)
LINEAR_FROM_XYZ = (
    (0.032406, -0.015372, -0.004986),
    (-0.009689, 0.018758, 0.000416),
    (0.000557, -0.002040, 0.010570),
)
CAM16_FROM_XYZ = (
    (0.401288, 0.650173, -0.051461),
    (-0.250268, 1.204414, 0.045854),
    (-0.002079, 0.048952, 0.953127),
)
XYZ_FROM_CAM16 = (
    (1.86206786, -1.01125463, 0.14918677),
    (0.38752654, 0.62144744, -0.00897398),
    (-0.01584150, -0.03412294, 1.04996444),
)
WHITE_POINT = (95.047, 100.0, 108.883)


def _matvec(matrix, vector):
    return [sum(matrix[i][j] * vector[j] for j in range(3)) for i in range(3)]


def _linearize(channel):
    value = channel / 255.0
    return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4


def _delinearize(value):
    srgb = 12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055
    return srgb * 255.0


def _lstar(y):
    ratio = y / 100.0
    epsilon = 216 / 24389
    kappa = 24389 / 27
    return kappa * ratio if ratio <= epsilon else 116 * ratio ** (1 / 3) - 16


def _y_from_lstar(lstar):
    epsilon = 216 / 24389
    kappa = 24389 / 27
    if lstar <= kappa * epsilon:
        return 100.0 * lstar / kappa
    return 100.0 * ((lstar + 16) / 116) ** 3


class ViewingConditions:
    """Default Material viewing conditions: D65, background L* 50,
    adapting luminance from 200 lux, average surround."""

    def __init__(self):
        la = 200.0 / math.pi * _y_from_lstar(50.0) / 100.0
        surround = 2.0
        f = 0.8 + surround / 10.0
        self.c = 0.69
        self.nc = f
        d = f * (1.0 - (1.0 / 3.6) * math.exp((-la - 42.0) / 92.0))
        d = max(0.0, min(1.0, d))
        rgb_w = _matvec(CAM16_FROM_XYZ, WHITE_POINT)
        self.rgb_d = [d * (100.0 / rgb_w[i]) + 1.0 - d for i in range(3)]
        k = 1.0 / (5.0 * la + 1.0)
        k4 = k ** 4
        self.fl = k4 * la + 0.1 * (1.0 - k4) ** 2 * (5.0 * la) ** (1 / 3)
        self.n = _y_from_lstar(50.0) / WHITE_POINT[1]
        self.z = 1.48 + math.sqrt(self.n)
        self.nbb = 0.725 / self.n ** 0.2
        self.ncb = self.nbb
        rgb_a = [self._adapt(self.rgb_d[i] * rgb_w[i]) for i in range(3)]
        self.aw = (2.0 * rgb_a[0] + rgb_a[1] + 0.05 * rgb_a[2]) * self.nbb

    def _adapt(self, component):
        af = (self.fl * abs(component) / 100.0) ** 0.42
        return math.copysign(400.0 * af / (af + 27.13), component)

    def _adapt_inverse(self, component):
        magnitude = abs(component)
        return math.copysign(
            100.0 / self.fl * (27.13 * magnitude / (400.0 - magnitude)) ** (1 / 0.42),
            component,
        )


VC = ViewingConditions()


def cam16_from_xyz(xyz):
    """Return (J, chroma, hue) for an XYZ color on the 0..100 scale."""
    rgb = _matvec(CAM16_FROM_XYZ, xyz)
    r, g, b = (VC._adapt(VC.rgb_d[i] * rgb[i]) for i in range(3))
    a = (11 * r - 12 * g + b) / 11
    bb = (r + g - 2 * b) / 9
    u = (20 * r + 20 * g + 21 * b) / 20
    p2 = (40 * r + 20 * g + b) / 20
    hue = math.degrees(math.atan2(bb, a)) % 360
    et = 0.25 * (math.cos(math.radians(hue) + 2) + 3.8)
    ac = p2 * VC.nbb
    j = 100 * (ac / VC.aw) ** (VC.c * VC.z) if ac > 0 else 0.0
    t = (50000 / 13 * VC.nc * VC.ncb * et * math.hypot(a, bb)) / (u + 0.305)
    alpha = t ** 0.9 * (1.64 - 0.29 ** VC.n) ** 0.73
    chroma = alpha * math.sqrt(j / 100) if j > 0 else 0.0
    return j, chroma, hue


def xyz_from_cam16(j, chroma, hue):
    if j <= 0:
        return (0.0, 0.0, 0.0)
    alpha = chroma / math.sqrt(j / 100) if chroma > 0 else 0.0
    t = (alpha / (1.64 - 0.29 ** VC.n) ** 0.73) ** (1 / 0.9) if alpha > 0 else 0.0
    et = 0.25 * (math.cos(math.radians(hue) + 2) + 3.8)
    ac = VC.aw * (j / 100) ** (1 / (VC.c * VC.z))
    p1 = et * 50000 / 13 * VC.nc * VC.ncb
    p2 = ac / VC.nbb
    hs = math.sin(math.radians(hue))
    hc = math.cos(math.radians(hue))
    gamma = 23 * (p2 + 0.305) * t / (23 * p1 + 11 * t * hc + 108 * t * hs) if t > 0 else 0.0
    a = gamma * hc
    b = gamma * hs
    r = (460 * p2 + 451 * a + 288 * b) / 1403
    g = (460 * p2 - 891 * a - 261 * b) / 1403
    bb = (460 * p2 - 220 * a - 6300 * b) / 1403
    rgb_d = [VC._adapt_inverse(value) for value in (r, g, bb)]
    rgb = [rgb_d[i] / VC.rgb_d[i] for i in range(3)]
    return tuple(_matvec(XYZ_FROM_CAM16, rgb))


def rgb_to_xyz(rgb):
    linear = [_linearize(channel) for channel in rgb]
    return tuple(_matvec(XYZ_FROM_LINEAR, linear))


def xyz_to_rgb(xyz):
    linear = _matvec(LINEAR_FROM_XYZ, xyz)
    return tuple(_delinearize(value) for value in linear)


def hct_from_rgb(rgb):
    xyz = rgb_to_xyz(rgb)
    _, chroma, hue = cam16_from_xyz(xyz)
    return hue, chroma, _lstar(xyz[1])


def _rgb_at(hue, chroma, tone):
    """sRGB floats for an HCT request, before gamut correction.

    J is bisected so the resulting Y matches the requested tone.
    """
    target_y = _y_from_lstar(tone)
    low, high = 0.0, 100.0
    xyz = (0.0, 0.0, 0.0)
    for _ in range(60):
        j = (low + high) / 2
        xyz = xyz_from_cam16(j, chroma, hue)
        if xyz[1] < target_y:
            low = j
        else:
            high = j
    return xyz_to_rgb(xyz)


def rgb_from_hct(hue, chroma, tone):
    """Nearest sRGB color for HCT, reducing chroma to fit the gamut."""
    hue %= 360
    tone = max(0.0, min(100.0, tone))
    if tone <= 0:
        return (0, 0, 0)
    if tone >= 100:
        return (255, 255, 255)
    low, high = 0.0, max(0.0, chroma)
    best = _rgb_at(hue, 0.0, tone)
    for _ in range(40):
        mid = (low + high) / 2
        rgb = _rgb_at(hue, mid, tone)
        if all(-0.5 <= channel <= 255.5 for channel in rgb):
            best = rgb
            low = mid
        else:
            high = mid
    return tuple(max(0, min(255, round(channel))) for channel in best)


def hex_from_rgb(rgb):
    return "#%02x%02x%02x" % rgb


def parse_seed(text):
    value = text.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(char * 2 for char in value)
    if len(value) != 6:
        raise ValueError("seed must be a hex color such as #B4552D")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def _rotated_hue(hue, breakpoints, rotations):
    for index in range(len(breakpoints) - 1):
        if breakpoints[index] <= hue < breakpoints[index + 1]:
            return (hue + rotations[index]) % 360
    return hue


EXPRESSIVE_BREAKPOINTS = [0, 21, 51, 121, 151, 191, 271, 321, 360]
EXPRESSIVE_SECONDARY = [45, 95, 45, 20, 45, 90, 45, 45, 45]
EXPRESSIVE_TERTIARY = [120, 120, 20, 45, 20, 15, 20, 120, 120]


def palettes(seed_hue, variant):
    """Palette name to (hue, chroma), following material-color-utilities."""
    if variant == "tonal-spot":
        return {
            "primary": (seed_hue, 36),
            "secondary": (seed_hue, 16),
            "tertiary": ((seed_hue + 60) % 360, 24),
            "neutral": (seed_hue, 6),
            "neutral-variant": (seed_hue, 8),
            "error": (25, 84),
        }
    if variant == "expressive":
        return {
            "primary": ((seed_hue + 240) % 360, 40),
            "secondary": (
                _rotated_hue(seed_hue, EXPRESSIVE_BREAKPOINTS, EXPRESSIVE_SECONDARY), 24),
            "tertiary": (
                _rotated_hue(seed_hue, EXPRESSIVE_BREAKPOINTS, EXPRESSIVE_TERTIARY), 32),
            "neutral": ((seed_hue + 15) % 360, 8),
            "neutral-variant": ((seed_hue + 15) % 360, 12),
            "error": (25, 84),
        }
    if variant == "neutral":
        return {
            "primary": (seed_hue, 12),
            "secondary": (seed_hue, 8),
            "tertiary": (seed_hue, 16),
            "neutral": (seed_hue, 2),
            "neutral-variant": (seed_hue, 2),
            "error": (25, 84),
        }
    raise ValueError("unknown variant: %s" % variant)


def role_tones(spec):
    """Role to (palette, light tone, dark tone) at standard contrast."""
    on_container = 30 if spec == "2025" else 10
    lowest_dark = 0 if spec == "2025" else 4
    roles = {}
    for group in ("primary", "secondary", "tertiary", "error"):
        roles[group] = (group, 40, 80)
        roles["on-" + group] = (group, 100, 20)
        roles[group + "-container"] = (group, 90, 30)
        roles["on-" + group + "-container"] = (group, on_container, 90)
    for group in ("primary", "secondary", "tertiary"):
        roles[group + "-fixed"] = (group, 90, 90)
        roles[group + "-fixed-dim"] = (group, 80, 80)
        roles["on-" + group + "-fixed"] = (group, 10, 10)
        roles["on-" + group + "-fixed-variant"] = (group, 30, 30)
    neutral = {
        "surface-dim": (87, 6),
        "surface": (98, 6),
        "surface-bright": (98, 24),
        "surface-container-lowest": (100, lowest_dark),
        "surface-container-low": (96, 10),
        "surface-container": (94, 12),
        "surface-container-high": (92, 17),
        "surface-container-highest": (90, 22),
        "on-surface": (10, 90),
        "inverse-surface": (20, 90),
        "inverse-on-surface": (95, 20),
        "scrim": (0, 0),
        "shadow": (0, 0),
    }
    for role, (light, dark) in neutral.items():
        roles[role] = ("neutral", light, dark)
    variant = {
        "on-surface-variant": (30, 80),
        "outline": (50, 60),
        "outline-variant": (80, 30),
        "surface-variant": (90, 30),
    }
    for role, (light, dark) in variant.items():
        roles[role] = ("neutral-variant", light, dark)
    roles["inverse-primary"] = ("primary", 80, 40)
    roles["surface-tint"] = ("primary", 40, 80)
    roles["background"] = roles["surface"]
    roles["on-background"] = roles["on-surface"]
    return roles


def generate(seed_rgb, variant="tonal-spot", spec="2025"):
    seed_hue, seed_chroma, seed_tone = hct_from_rgb(seed_rgb)
    palette_map = palettes(seed_hue, variant)
    cache = {}

    def color(palette, tone):
        if (palette, tone) not in cache:
            hue, chroma = palette_map[palette]
            cache[(palette, tone)] = hex_from_rgb(rgb_from_hct(hue, chroma, tone))
        return cache[(palette, tone)]

    scheme = {"light": {}, "dark": {}}
    for role, (palette, light_tone, dark_tone) in role_tones(spec).items():
        scheme["light"][role] = color(palette, light_tone)
        scheme["dark"][role] = color(palette, dark_tone)
    metadata = {
        "seed": hex_from_rgb(seed_rgb),
        "seed-hct": [round(seed_hue, 3), round(seed_chroma, 3), round(seed_tone, 3)],
        "variant": variant,
        "spec": spec,
        "contrast": "standard",
        "palettes": {
            name: [round(hue, 3), chroma] for name, (hue, chroma) in palette_map.items()
        },
    }
    return metadata, scheme


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("seed", help="seed color, such as #B4552D")
    parser.add_argument("--variant", default="tonal-spot",
                        choices=["tonal-spot", "expressive", "neutral"])
    parser.add_argument("--spec", default="2025", choices=["2021", "2025"])
    parser.add_argument("--format", default="json",
                        choices=["json", "css", "manifest"])
    args = parser.parse_args(argv)
    try:
        seed_rgb = parse_seed(args.seed)
    except ValueError as error:
        parser.error(str(error))
    metadata, scheme = generate(seed_rgb, args.variant, args.spec)
    if args.format == "css":
        for theme in ("light", "dark"):
            print(":root[data-theme=\"%s\"] {" % theme)
            for role in sorted(scheme[theme]):
                print("  --md-sys-color-%s: %s;" % (role, scheme[theme][role]))
            print("}")
    elif args.format == "manifest":
        print(json.dumps({"metadata": metadata, **scheme}, indent=2, sort_keys=True))
    else:
        print(json.dumps({"metadata": metadata, **scheme}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
