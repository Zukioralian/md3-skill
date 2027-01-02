#!/usr/bin/env python3
"""Tests for generate_scheme.py. Run: python3 test_generate_scheme.py"""

import unittest

import generate_scheme as gs


class HctReferenceTest(unittest.TestCase):
    def test_reference_colors(self):
        cases = [
            ((255, 0, 0), (27.408, 113.358, 53.233)),
            ((0, 255, 0), (142.140, 108.410, 87.737)),
            ((0, 0, 255), (282.788, 87.231, 32.303)),
            ((255, 255, 255), (209.492, 2.869, 100.0)),
        ]
        for rgb, expected in cases:
            hue, chroma, tone = gs.hct_from_rgb(rgb)
            self.assertAlmostEqual(hue, expected[0], places=2)
            self.assertAlmostEqual(chroma, expected[1], places=2)
            self.assertAlmostEqual(tone, expected[2], places=2)

    def test_round_trip(self):
        for rgb in [(103, 80, 164), (180, 85, 45), (30, 200, 120), (12, 34, 56)]:
            hue, chroma, tone = gs.hct_from_rgb(rgb)
            back = gs.rgb_from_hct(hue, chroma, tone)
            for got, want in zip(back, rgb):
                self.assertLessEqual(abs(got - want), 2)

    def test_gamut_reduces_chroma(self):
        rgb = gs.rgb_from_hct(27.408, 200, 53.233)
        self.assertTrue(all(0 <= channel <= 255 for channel in rgb))
        _, chroma, tone = gs.hct_from_rgb(rgb)
        self.assertLess(chroma, 200)
        self.assertAlmostEqual(tone, 53.233, delta=1.0)


class SchemeTest(unittest.TestCase):
    def test_tonal_spot_palettes(self):
        palettes = gs.palettes(300, "tonal-spot")
        self.assertEqual(palettes["primary"], (300, 36))
        self.assertEqual(palettes["secondary"], (300, 16))
        self.assertEqual(palettes["tertiary"], (0, 24))
        self.assertEqual(palettes["neutral"], (300, 6))
        self.assertEqual(palettes["neutral-variant"], (300, 8))
        self.assertEqual(palettes["error"], (25, 84))

    def test_expressive_rotates_primary(self):
        palettes = gs.palettes(40, "expressive")
        self.assertEqual(palettes["primary"], (280, 40))
        self.assertEqual(palettes["neutral"], (55, 8))

    def test_spec_tones(self):
        roles_2025 = gs.role_tones("2025")
        roles_2021 = gs.role_tones("2021")
        self.assertEqual(roles_2025["on-primary-container"][1], 30)
        self.assertEqual(roles_2021["on-primary-container"][1], 10)
        self.assertEqual(roles_2025["surface-container-lowest"][2], 0)
        self.assertEqual(roles_2021["surface-container-lowest"][2], 4)
        self.assertEqual(roles_2025["primary"], ("primary", 40, 80))
        self.assertEqual(roles_2025["surface"], ("neutral", 98, 6))

    def test_generate_covers_roles(self):
        metadata, scheme = gs.generate((180, 85, 45))
        self.assertEqual(metadata["seed"], "#b4552d")
        for theme in ("light", "dark"):
            for role in ("primary", "on-primary", "primary-container",
                         "surface", "on-surface", "outline", "error",
                         "surface-container-highest", "inverse-surface"):
                self.assertRegex(scheme[theme][role], r"^#[0-9a-f]{6}$")
        self.assertNotEqual(scheme["light"]["surface"], scheme["dark"]["surface"])

    def test_parse_seed(self):
        self.assertEqual(gs.parse_seed("#B4552D"), (180, 85, 45))
        self.assertEqual(gs.parse_seed("b45"), (187, 68, 85))
        with self.assertRaises(ValueError):
            gs.parse_seed("not-a-color")


if __name__ == "__main__":
    unittest.main()
