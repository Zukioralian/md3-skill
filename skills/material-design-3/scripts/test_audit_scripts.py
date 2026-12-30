#!/usr/bin/env python3
"""Tests for the audit scripts. Run: python3 -m unittest test_audit_scripts"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).parent


def run(script, *args):
    result = subprocess.run(
        [sys.executable, str(HERE / script), *map(str, args)],
        capture_output=True, text=True)
    return result.returncode, result.stdout + result.stderr


class AuditScriptsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_tokens_catches_fake_md3(self):
        self.write("app.css",
                   ".card { color: #6750a4; background: oklch(50% .1 300);"
                   " border-color: purple; }\n")
        code, out = run("audit_tokens.py", self.root)
        self.assertEqual(code, 1)
        self.assertIn("#6750a4", out)
        self.assertIn("oklch(", out)
        self.assertIn("purple", out)

    def test_tokens_ignores_selectors_and_role_definitions(self):
        self.write("app.css",
                   "#abc { color: var(--on-primary); background: var(--primary); }\n"
                   ":root { --primary: oklch(46% .13 300); --seed: #6750a4; }\n")
        code, out = run("audit_tokens.py", self.root)
        self.assertEqual(code, 0, out)

    def test_tokens_theme_toggle_is_not_a_theme_file(self):
        self.write("theme-toggle.js", 'const c = "#ff0000";\n')
        self.write("app-theme.css", ":root { --brand: #ff0000; }\n")
        code, out = run("audit_tokens.py", self.root)
        self.assertEqual(code, 1)
        self.assertIn("theme-toggle.js", out)
        self.assertNotIn("app-theme.css", out)

    def test_scales_catches_off_scale_values(self):
        path = self.write("app.css",
                          ".card { border-radius: 14px; font-size: 15px;"
                          " padding: 13px; letter-spacing: .5px; }\n")
        code, out = run("audit_scales.py", path)
        self.assertEqual(code, 0)
        self.assertIn("14px", out)
        self.assertIn("15px", out)
        self.assertIn("13px", out)
        self.assertNotIn("letter-spacing", out)
        code, _ = run("audit_scales.py", "--strict", path)
        self.assertEqual(code, 1)

    def test_scales_accepts_pill_circle_and_var(self):
        path = self.write("app.css",
                          ".btn { border-radius: 999px; font-size: 14px;"
                          " padding: 0 var(--space-16); }\n"
                          ".dot { border-radius: 50%; }\n")
        code, out = run("audit_scales.py", "--strict", path)
        self.assertEqual(code, 0, out)

    def manifest(self, data):
        return self.write("manifest.json", json.dumps(data))

    def test_contrast_formats(self):
        path = self.manifest({
            "metadata": {"seed": "violet"},
            "light": {"primary": "oklch(0% 0 0)", "on-primary": "#ffff"},
            "pairs": [["primary", "on-primary", "text"]],
        })
        code, out = run("audit_contrast.py", path)
        self.assertEqual(code, 0, out)
        self.assertIn("21.00:1", out)

    def test_contrast_rejects_malformed_manifest_without_traceback(self):
        for data in ([], {"light": {"primary": "#000"}, "pairs": [["primary"]]},
                     {"light": {"primary": "#000"}, "pairs": []}):
            code, out = run("audit_contrast.py", self.manifest(data))
            self.assertEqual(code, 2, out)
            self.assertNotIn("Traceback", out)

    def test_contrast_translucent_container_fails(self):
        path = self.manifest({
            "light": {"primary": "#00000000", "on-primary": "#ffffff"},
            "pairs": [["primary", "on-primary"]],
        })
        code, out = run("audit_contrast.py", path)
        self.assertEqual(code, 1)
        self.assertIn("translucent container", out)


if __name__ == "__main__":
    unittest.main()
