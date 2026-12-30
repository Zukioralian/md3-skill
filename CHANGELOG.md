Changelog

Unreleased

Renamed to md3-skill. The skill directory is skills/md3 and the skill name is md3.

Audit scripts: modern CSS color functions and named colors are caught; CSS id selectors and role definitions no longer false-positive; letter-spacing and pill or circle radii no longer warn; contrast manifests accept CSS hex, rgb(), hsl(), oklch(), and Android 0xAARRGGBB; malformed manifests fail with an error instead of a traceback; a translucent container no longer passes contrast. Script tests in skills/md3/scripts/test_audit_scripts.py. Evals: near-miss cases with expected behavior, more trigger prompts, and neutral task wording so element forms are derived from the skill instead of hinted by the prompt.

0.1.0 - 2026-12-30

First release. Skill material-design-3 teaches a model to build MD3 interfaces from primitives in any GUI stack, without ready components or templates. References cover color roles, typography, shape, spacing, surfaces, states, motion, expressive forms, component derivation, layout, accessibility, anti-patterns, and audit. Checking scripts audit_tokens.py, audit_contrast.py, and audit_scales.py report hardcoded colors, contrast failures, and values outside the MD3 scales; they do not generate code. Evals hold trigger prompts and transfer tasks in stacks the skill gives no templates for.
