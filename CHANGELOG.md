Changelog

Unreleased

Nothing yet.

0.2.0 - 2027-01-02

Scroll fields, date and time pickers, and connected text fields get a reference with anatomy, measurements, keyboard behavior, and failure modes. Carousel layouts, switch anatomy, and Expressive slider sizes join component derivation with numbers.

Color: scheme variants and a selection rule in color-roles.md, surface tone table, and the 2021 against 2025 spec tone differences named. New script generate_scheme.py computes HCT palettes and role tones from a seed for tonal-spot, expressive, and neutral variants, with tests against material-color-utilities reference values. Its manifest output feeds audit_contrast.py.

Currency: new reference with a dated version baseline, Compose Material3 1.5.0 stable and 1.6.0-alpha03 at check, replaced baseline variants, and a re-check procedure. Component values re-checked against m3.material.io on 2 January 2027.

Evals: scroll field, carousel, and date-time form transfer tasks. Results and method published in skills/md3/evals/RESULTS.md, including the neutral task comparison of 2 January 2027 and the absence of a measured pass rate.

Install: Claude Code plugin and marketplace manifests, Codex and Cursor plugin manifests, and install.sh for manual installs into agent skills directories.

Renamed to md3-skill. The skill directory is skills/md3 and the skill name is md3.

Audit scripts: modern CSS color functions and named colors are caught; CSS id selectors and role definitions no longer false-positive; letter-spacing and pill or circle radii no longer warn; contrast manifests accept CSS hex, rgb(), hsl(), oklch(), and Android 0xAARRGGBB; malformed manifests fail with an error instead of a traceback; a translucent container no longer passes contrast. Script tests in skills/md3/scripts/test_audit_scripts.py. Evals: near-miss cases with expected behavior, more trigger prompts, and neutral task wording so element forms are derived from the skill instead of hinted by the prompt.

0.1.0 - 2026-12-30

First release. Skill material-design-3 teaches a model to build MD3 interfaces from primitives in any GUI stack, without ready components or templates. References cover color roles, typography, shape, spacing, surfaces, states, motion, expressive forms, component derivation, layout, accessibility, anti-patterns, and audit. Checking scripts audit_tokens.py, audit_contrast.py, and audit_scales.py report hardcoded colors, contrast failures, and values outside the MD3 scales; they do not generate code. Evals hold trigger prompts and transfer tasks in stacks the skill gives no templates for.
