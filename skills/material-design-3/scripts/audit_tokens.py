#!/usr/bin/env python3
"""Scan source files for hardcoded colors and a few fake-MD3 patterns.

The script only reports findings. It never edits or generates code.

Hardcoded colors outside theme/token files are blockers (FAIL) because they
break dynamic color, dark theme, and contrast settings. A file counts as a
theme file when its name is a theme/token/color/palette file (for example
theme.css, app-theme.css, design-tokens.json), or when it matches an --allow
glob. Raw values assigned to MD3 role custom properties, such as
--primary: oklch(...), count as theme definition wherever they live.

Exit code: 1 when at least one FAIL is found, otherwise 0.
"""

import argparse
import fnmatch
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

THEME_HINTS = ("theme", "tokens", "colors", "palette", "color-scheme",
               "color_scheme", "colorscheme", "design-tokens")

NAMED_COLORS = (
    "black|white|red|green|blue|yellow|orange|purple|violet|pink|brown|"
    "gray|grey|cyan|magenta|teal|indigo|lime|olive|maroon|navy|aqua|"
    "fuchsia|silver|gold|beige|coral|crimson|khaki|lavender|salmon|tan|"
    "turquoise"
)

PATTERNS = [
    ("hardcoded-color", "FAIL",
     re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})\b")),
    ("hardcoded-color", "FAIL",
     re.compile(r"\b(?:rgb|rgba|hsl|hsla|oklch|oklab|lab|lch|hwb)\s*\(")),
    ("hardcoded-color", "FAIL",
     re.compile(r"\bcolor\s*\(\s*(?:srgb|display-p3|rec2020|a98-rgb|prophoto-rgb|xyz)")),
    ("hardcoded-color", "FAIL",
     re.compile(r"(?<![-\w])(?:color|background(?:-color)?|border(?:-color)?|"
                r"outline-color|fill|stroke|caret-color|text-decoration-color|"
                r"accent-color|shadow-color)\s*[:=]\s*[\"']?(?:"
                + NAMED_COLORS + r")\b", re.IGNORECASE)),
    ("hardcoded-color", "FAIL",
     re.compile(r"\bColors?\.(?:" + NAMED_COLORS + r")\b")),
    ("hardcoded-color", "FAIL",
     re.compile(r"\bColor\s*\(\s*0x[0-9a-fA-F]+")),
    ("hardcoded-color", "FAIL",
     re.compile(r"\bQColor\s*\(\s*[\"'#0-9]")),
    ("hardcoded-color", "FAIL",
     re.compile(r"\bColor\.(?:fromARGB|fromRGBO|rgb|parseColor)\s*\(")),
    ("hsl-manipulation", "WARN",
     re.compile(r"\b(?:lighten|darken)\s*\(")),
    ("focus-removed", "WARN",
     re.compile(r"outline(?:-style)?\s*[:=]\s*[\"']?(?:none|0(?:px)?)\b",
                re.IGNORECASE)),
]

ROLE_PROPERTY = re.compile(
    r"--(?:md-sys-color-)?(?:primary|secondary|tertiary|error|surface|"
    r"on-|inverse-|outline|scrim|shadow|seed)[\w-]*\s*:")


def is_theme_file(path: Path, allow: list[str]) -> bool:
    name = path.name.lower()
    stem = name.rsplit(".", 1)[0]
    if any(stem == hint or stem.endswith("-" + hint) or stem.endswith("_" + hint)
           for hint in THEME_HINTS):
        return True
    posix = path.as_posix()
    return any(fnmatch.fnmatch(posix, pat) or fnmatch.fnmatch(name, pat) for pat in allow)


def is_selector_or_reference(line: str, start: int) -> bool:
    """True for #abc used as a CSS id selector, href, or url fragment."""
    before = line[:start].rstrip().lower()
    if before.endswith(("href=\"", "href='", "href=", "url(", "id=\"", "id='", "id=")):
        return True
    stripped = line.lstrip()
    return start == len(line) - len(stripped) and "{" in line


def iter_files(root: Path, exts: set[str]):
    if root.is_file():
        yield root
        return
    for path in sorted(root.rglob("*")):
        if any(part in IGNORE_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path.suffix.lower() in exts:
            yield path


def scan(root: Path, exts: set[str], allow: list[str]) -> list[dict]:
    findings = []
    for path in iter_files(root, exts):
        theme = is_theme_file(path, allow)
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as exc:
            findings.append({
                "level": "WARN", "rule": "unreadable", "file": str(path),
                "line": 0, "match": str(exc),
            })
            continue
        for lineno, line in enumerate(lines, 1):
            role_definition = bool(ROLE_PROPERTY.search(line))
            seen_spans = []
            for rule, level, pattern in PATTERNS:
                if rule == "hardcoded-color" and (theme or role_definition):
                    continue
                for match in pattern.finditer(line):
                    if match.group(0).startswith("#") and \
                            is_selector_or_reference(line, match.start()):
                        continue
                    if any(match.start() < end and start < match.end()
                           for start, end in seen_spans):
                        continue
                    seen_spans.append(match.span())
                    findings.append({
                        "level": level, "rule": rule, "file": str(path),
                        "line": lineno, "match": match.group(0),
                    })
    return findings


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Report hardcoded colors outside theme files and related patterns.")
    parser.add_argument("path", nargs="?", default=".",
                        help="file or directory to scan (default: current directory)")
    parser.add_argument("--allow", action="append", default=[], metavar="GLOB",
                        help="glob for files where raw colors are allowed; repeatable")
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

    findings = scan(root, exts, args.allow)
    fails = sum(1 for f in findings if f["level"] == "FAIL")
    warns = sum(1 for f in findings if f["level"] == "WARN")

    if args.json:
        print(json.dumps({"findings": findings, "fail": fails, "warn": warns}, indent=2))
    else:
        for f in findings:
            print(f"{f['level']} {f['rule']} {f['file']}:{f['line']} {f['match']}")
        if findings:
            print(f"\n{fails} FAIL, {warns} WARN")
        else:
            print("PASS no hardcoded colors or flagged patterns found")

    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
