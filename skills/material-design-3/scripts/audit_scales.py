#!/usr/bin/env python3
"""Report radius, font size, and spacing values outside the MD3 scales.

The scan is textual and stack-agnostic: it looks at property names such as
border-radius, radius, font-size, fontSize, padding, margin, and gap, then
checks the numbers next to them. Numbers without a unit are read as dp/px.

Scales:
  shape    baseline 0 4 8 12 16 28; expressive adds 20 32 48 (--mode)
  spacing  0 2 4 6 8 10 12 14 16 20 24 32 36 40 48 56 64 72
  type     11 12 14 16 22 24 28 32 36 45 57

Values outside a scale are warnings, because context matters: 14 can be a
spacing token but not a shape token. Percentages, relative units, var()
references, and pill sentinels such as 50% or 999px are not dp values and are
skipped. With --strict, warnings also make the exit code 1. The script only
reports; it never edits code.
"""

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_EXTS = {
    ".css", ".scss", ".sass", ".less", ".html", ".htm", ".js", ".jsx",
    ".ts", ".tsx", ".vue", ".svelte", ".qml", ".py", ".rs", ".kt", ".kts",
    ".java", ".dart", ".swift", ".cs", ".xaml", ".xml", ".slint", ".go",
    ".cpp", ".hpp", ".c", ".h",
}

IGNORE_DIRS = {
    ".git", "node_modules", "target", "build", "dist", "__pycache__",
    ".venv", "venv", ".idea", ".vscode",
}

SHAPE_BASELINE = {0, 4, 8, 12, 16, 28}
SHAPE_EXPRESSIVE = SHAPE_BASELINE | {20, 32, 48}
SPACING = {0, 2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 32, 36, 40, 48, 56, 64, 72}
TYPE_SIZES = {11, 12, 14, 16, 22, 24, 28, 32, 36, 45, 57}

NUMBER = re.compile(r"(-?\d+(?:\.\d+)?)\s*(px|dp|sp|pt|rem|em|vw|vh|%)?(?![\w.])")
VAR_REFERENCE = re.compile(r"var\([^)]*\)")
BLOCK_COMMENT = re.compile(r"/\*.*?\*/")

PROPERTIES = [
    ("shape", re.compile(
        r"(?<![-\w])(?:border-(?:(?:top|bottom)-(?:left|right)-)?radius|"
        r"borderRadius|corner_?radius|cornerRadius|radius|"
        r"--(?:shape|radius)[\w-]*)\s*[:=]\s*([^;,}\n]+)",
        re.IGNORECASE)),
    ("type", re.compile(
        r"(?<![-\w])(?:font-?size|fontSize|textSize|pixelSize|"
        r"--type[\w-]*-size)\s*[:=]\s*([^;,}\n]+)",
        re.IGNORECASE)),
    ("spacing", re.compile(
        r"(?<![-\w])(?:padding|margin|row-gap|column-gap|gap|spacing|"
        r"contentPadding|anchors\.margins|--space[\w-]*)"
        r"(?:-(?:top|bottom|left|right|inline|block)(?:-(?:start|end))?)?"
        r"\s*[:=]\s*([^;,}\n]+)",
        re.IGNORECASE)),
]


def iter_files(root: Path, exts: set[str]):
    if root.is_file():
        yield root
        return
    for path in sorted(root.rglob("*")):
        if any(part in IGNORE_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path.suffix.lower() in exts:
            yield path


def scan(root: Path, exts: set[str], mode: str) -> list[dict]:
    scales = {
        "shape": SHAPE_EXPRESSIVE if mode == "expressive" else SHAPE_BASELINE,
        "spacing": SPACING,
        "type": TYPE_SIZES,
    }
    findings = []
    for path in iter_files(root, exts):
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as exc:
            findings.append({
                "level": "WARN", "rule": "unreadable", "file": str(path),
                "line": 0, "match": str(exc), "value": None,
            })
            continue
        for lineno, line in enumerate(lines, 1):
            for kind, pattern in PROPERTIES:
                for match in pattern.finditer(line):
                    value_text = VAR_REFERENCE.sub("", match.group(1))
                    value_text = BLOCK_COMMENT.sub("", value_text)
                    for num in NUMBER.finditer(value_text):
                        value = float(num.group(1))
                        unit = num.group(2)
                        if unit in {"%", "rem", "em", "vw", "vh", "pt"}:
                            continue
                        if kind == "shape" and value >= 999:
                            continue
                        if value == int(value) and abs(int(value)) in scales[kind]:
                            continue
                        findings.append({
                            "level": "WARN", "rule": f"{kind}-outside-scale",
                            "file": str(path), "line": lineno,
                            "match": match.group(0).strip(), "value": value,
                        })
    return findings


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Report radius, font size, and spacing values outside MD3 scales.")
    parser.add_argument("path", nargs="?", default=".",
                        help="file or directory to scan (default: current directory)")
    parser.add_argument("--mode", choices=("baseline", "expressive"),
                        default="expressive",
                        help="shape scale to check against (default: expressive)")
    parser.add_argument("--strict", action="store_true",
                        help="exit 1 when warnings are found")
    parser.add_argument("--ext", action="append", default=[], metavar="EXT",
                        help="extra file extension to scan, e.g. --ext .txt; repeatable")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    args = parser.parse_args(argv)

    root = Path(args.path)
    if not root.exists():
        print(f"error: path does not exist: {root}", file=sys.stderr)
        return 2

    exts = set(DEFAULT_EXTS)
    for ext in args.ext:
        exts.add(ext if ext.startswith(".") else "." + ext)

    findings = scan(root, exts, args.mode)
    if args.json:
        print(json.dumps({"findings": findings, "warn": len(findings)}, indent=2))
    else:
        for f in findings:
            print(f"{f['level']} {f['rule']} {f['file']}:{f['line']} {f['match']}")
        if findings:
            print(f"\n{len(findings)} WARN")
        else:
            print("PASS all checked values are inside the scales")

    return 1 if findings and args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
