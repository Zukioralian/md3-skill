#!/usr/bin/env python3
"""Check WCAG contrast for MD3 color role pairs from a JSON manifest.

Manifest shape:

    {
      "light": {"primary": "#6750a4", "on-primary": "#ffffff", ...},
      "dark":  {"primary": "#d0bcff", "on-primary": "#381e72", ...},
      "pairs": [["primary", "on-primary", "text"],
                ["surface", "outline", "non-text"]]
    }

The first role in a pair is the container, the second is the content drawn
on it. Kinds: "text" needs 4.5:1, "large" and "non-text" need 3:1.
When "pairs" is absent, a default set of role pairs is checked for every
theme present in the manifest. Colors may be CSS hex (#rgb, #rgba, #rrggbb,
#rrggbbaa), Android 0xAARRGGBB, rgb()/rgba(), hsl()/hsla(), oklch(), or
oklab(). An alpha channel on the content color is composited over the
container. A translucent container fails: its real background is unknown, so
no honest ratio exists. A top-level "metadata" object is ignored.

Exit code: 1 when any pair fails or a referenced role is missing, else 0.
"""

import argparse
import colorsys
import json
import math
import re
import sys
from pathlib import Path

THRESHOLDS = {"text": 4.5, "large": 3.0, "non-text": 3.0}

DEFAULT_PAIRS = [
    ["primary", "on-primary", "text"],
    ["primary-container", "on-primary-container", "text"],
    ["secondary", "on-secondary", "text"],
    ["secondary-container", "on-secondary-container", "text"],
    ["tertiary", "on-tertiary", "text"],
    ["tertiary-container", "on-tertiary-container", "text"],
    ["error", "on-error", "text"],
    ["error-container", "on-error-container", "text"],
    ["surface", "on-surface", "text"],
    ["surface", "on-surface-variant", "text"],
    ["surface-container", "on-surface", "text"],
    ["surface-container-high", "on-surface-variant", "text"],
    ["inverse-surface", "inverse-on-surface", "text"],
    ["inverse-surface", "inverse-primary", "text"],
    ["surface-container-low", "on-surface", "text"],
    ["surface-container-highest", "on-surface", "text"],
    ["surface-dim", "on-surface", "text"],
    ["surface-bright", "on-surface", "text"],
    ["surface", "outline", "non-text"],
    ["surface", "primary", "non-text"],
]


def _alpha(text: str) -> float:
    text = text.strip()
    value = float(text[:-1]) / 100 if text.endswith("%") else float(text)
    if not 0 <= value <= 1:
        raise ValueError(f"alpha out of range: {text!r}")
    return value


def _channel(text: str) -> float:
    text = text.strip()
    value = float(text[:-1]) / 100 if text.endswith("%") else float(text) / 255
    if not 0 <= value <= 1:
        raise ValueError(f"channel out of range: {text!r}")
    return value


def _oklab_to_srgb(lightness: float, a: float, b: float, alpha: float):
    l_ = lightness + 0.3963377774 * a + 0.2158037573 * b
    m_ = lightness - 0.1055613458 * a - 0.0638541728 * b
    s_ = lightness - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    linear = (
        +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )

    def encode(c: float) -> float:
        c = min(1.0, max(0.0, c))
        return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

    return tuple(encode(c) for c in linear) + (alpha,)


def parse_color(value: str) -> tuple[float, float, float, float]:
    if not isinstance(value, str):
        raise ValueError(f"color value is not a string: {value!r}")
    text = value.strip().lower()
    if text.startswith("0x"):
        digits = text[2:]
        if len(digits) == 6:
            digits = "ff" + digits
        if len(digits) != 8:
            raise ValueError(f"unsupported color value: {value!r}")
        alpha, red, green, blue = (int(digits[i:i + 2], 16) / 255
                                    for i in (0, 2, 4, 6))
        return red, green, blue, alpha
    if text.startswith("#"):
        digits = text[1:]
        if len(digits) in (3, 4):
            digits = "".join(ch * 2 for ch in digits)
        if len(digits) == 6:
            digits += "ff"
        if len(digits) != 8:
            raise ValueError(f"unsupported color value: {value!r}")
        red, green, blue, alpha = (int(digits[i:i + 2], 16) / 255
                                    for i in (0, 2, 4, 6))
        return red, green, blue, alpha
    match = re.fullmatch(r"(rgba?|hsla?|oklch|oklab)\((.+)\)", text)
    if not match:
        raise ValueError(f"unsupported color value: {value!r}")
    function, body = match.groups()
    main, _, alpha_text = body.partition("/")
    parts = [part for part in re.split(r"[\s,]+", main.strip()) if part]
    alpha = _alpha(alpha_text) if alpha_text.strip() else 1.0
    if function in ("rgba", "hsla") and len(parts) == 4 and not alpha_text:
        alpha = _alpha(parts.pop())
    if len(parts) != 3:
        raise ValueError(f"unsupported color value: {value!r}")
    if function.startswith("rgb"):
        return tuple(_channel(part) for part in parts) + (alpha,)
    if function.startswith("hsl"):
        hue = float(parts[0].removesuffix("deg")) % 360 / 360
        saturation = _alpha(parts[1])
        lightness = _alpha(parts[2])
        return colorsys.hls_to_rgb(hue, lightness, saturation) + (alpha,)
    lightness = _alpha(parts[0])
    if function == "oklab":
        a = float(parts[1][:-1]) / 100 * 0.4 if parts[1].endswith("%") else float(parts[1])
        b = float(parts[2][:-1]) / 100 * 0.4 if parts[2].endswith("%") else float(parts[2])
    else:
        chroma = float(parts[1][:-1]) / 100 * 0.4 if parts[1].endswith("%") else float(parts[1])
        hue = math.radians(float(parts[2].removesuffix("deg")))
        a, b = chroma * math.cos(hue), chroma * math.sin(hue)
    return _oklab_to_srgb(lightness, a, b, alpha)


def composite_over(fg, bg):
    r, g, b, a = fg
    br, bg_, bb, _ = bg
    return (r * a + br * (1 - a), g * a + bg_ * (1 - a), b * a + bb * (1 - a), 1.0)


def luminance(color) -> float:
    def channel(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b, _ = color
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(container: str, content: str) -> float:
    bg = parse_color(container)
    if bg[3] < 0.999:
        raise ValueError("translucent container: background unknown")
    fg = composite_over(parse_color(content), bg)
    lum_bg, lum_fg = luminance(bg), luminance(fg)
    lighter, darker = max(lum_bg, lum_fg), min(lum_bg, lum_fg)
    return (lighter + 0.05) / (darker + 0.05)


def check(manifest: dict) -> list[dict]:
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be a JSON object")
    if "pairs" in manifest and not manifest["pairs"]:
        raise ValueError("pairs is empty; omit it to use the default pairs")
    pairs = manifest.get("pairs") or DEFAULT_PAIRS
    if not isinstance(pairs, list):
        raise ValueError("pairs must be a list")
    for pair in pairs:
        if (not isinstance(pair, list) or len(pair) not in (2, 3)
                or not all(isinstance(item, str) for item in pair)):
            raise ValueError(f"pair must be [container, content, kind?]: {pair!r}")
    results = []
    themes = {name: roles for name, roles in manifest.items()
              if name not in ("pairs", "metadata") and isinstance(roles, dict)}
    if not themes:
        raise ValueError("manifest has no theme objects with color roles")
    for theme, roles in themes.items():
        for pair in pairs:
            container, content = pair[0], pair[1]
            kind = pair[2] if len(pair) > 2 else "text"
            if kind not in THRESHOLDS:
                raise ValueError(f"unknown pair kind: {kind!r}")
            entry = {"theme": theme, "container": container, "content": content,
                     "kind": kind, "threshold": THRESHOLDS[kind]}
            missing = [r for r in (container, content) if r not in roles]
            if missing:
                entry.update(ratio=None, status="FAIL",
                             note="missing role: " + ", ".join(missing))
            else:
                try:
                    ratio = contrast_ratio(roles[container], roles[content])
                except ValueError as exc:
                    entry.update(ratio=None, status="FAIL", note=str(exc))
                else:
                    entry.update(ratio=round(ratio, 2),
                                 status="PASS" if ratio >= THRESHOLDS[kind] else "FAIL",
                                 note="")
            results.append(entry)
    return results


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Check contrast of MD3 color role pairs from a JSON manifest.")
    parser.add_argument("manifest", help="path to the JSON manifest")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    args = parser.parse_args(argv)

    try:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        results = check(manifest)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    fails = sum(1 for r in results if r["status"] == "FAIL")
    if args.json:
        print(json.dumps({"results": results, "fail": fails}, indent=2))
    else:
        for r in results:
            ratio = f"{r['ratio']:.2f}:1" if r["ratio"] is not None else "n/a"
            line = (f"{r['status']} [{r['theme']}] {r['content']} on {r['container']}"
                    f" ({r['kind']}) {ratio}, needs {r['threshold']}:1")
            if r["note"]:
                line += f" ({r['note']})"
            print(line)
        print(f"\n{len(results) - fails} PASS, {fails} FAIL")

    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
