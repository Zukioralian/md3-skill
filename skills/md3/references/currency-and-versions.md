Currency and versions

Principle
Material Design 3 changes under a skill that does not. Component values in this skill are calibrations with a date, and the date is part of the value. This file records what was current at the last check, which variants the specification has replaced, and how to re-check before pinning a version or calling a component current. A version number copied from memory is the same failure as a hex value copied from memory.

Checked on 2 January 2027 against m3.material.io, the AndroidX release channels, and material-color-utilities. Re-check when a project pins versions, when a component looks unfamiliar, or when this date is more than a quarter old.

Version baseline

| Stack | Current stable at check | Pre-release at check | Notes |
|---|---|---|---|
| Jetpack Compose Material3 | 1.5.0, stable 18 November 2026 | 1.6.0-alpha03, 16 December 2026 | Expressive APIs graduated to stable in 1.5.0. Alpha is for trying, not shipping. |
| Compose BOM | 2026.12.00 | alpha BOM 2026.12.01 | BOM 2026.12.00 maps Material3 1.5.0 and Compose core 1.13.1. |
| Compose Material3 Adaptive | 1.3.0 | 1.4.0-alpha03 | Pane scaffolds and navigation suite. |
| Color spec | 2025 | none | Light on-container tone 30, dark surface-container-lowest tone 0. The 2021 spec used 10 and 4. |
| Scroll field | Expressive, in Compose | Android Views unavailable at check | Guidelines list medium minimum width 144dp; some implementations ship 120dp. Name the one in use. |

Production work pins stable. An alpha component is a named deviation with a fallback, the same as any other deviation. When a library evaluation in component-libraries.md dates its verdict, it records the version evaluated, because a verdict about 1.4 says nothing about 1.5.

What the Expressive update replaced
In Expressive mode these baseline variants are legacy. Using one is a deliberate deviation to name, not a neutral choice.

| Baseline variant | Expressive replacement |
|---|---|
| Navigation bar | Flexible navigation bar |
| Navigation drawer | Expanded navigation rail |
| Small FAB, baseline extended FAB | Medium and large FAB sizes, small extended FAB |
| Assist and suggestion chips | Extra-small buttons |
| Baseline lists | Segmented lists |
| Baseline text field, 4dp corners with active indicator | Expressive text field, 16dp corners, no active indicator |
| Baseline slider, 4dp track with round handle | Sized sliders XS to XL with bar handle |
| Divided search | Search bar and search view without the divider |

Filter and input chips keep their semantics in Expressive with 12dp corners. Baseline mode remains a legitimate choice for dense utilitarian products; mixing generations inside one component family without naming it is the failure, in either direction.

Newer components an older memory misses
Scroll field, the Expressive discrete value input with scroll and typed modes, is covered in pickers-and-scroll-fields.md with date and time pickers. Carousel layouts, multi-browse, hero, center-aligned hero, uncontained, and full-screen, plus switch and slider anatomy with numbers, are in component-derivation.md. Connected text fields group three or fewer related fields at 2dp gaps with 16dp outer and 4dp inner corners. If a task names a component this skill does not mention, check m3.material.io before deriving from first principles; derivation is for stacks and gaps, not for ignoring a published anatomy.

How to re-check
Read the component page on m3.material.io for anatomy, measurements, and availability per platform; availability differs, and a component can be stable in Compose and absent in Views or web. Read the AndroidX stable and alpha channels for version numbers instead of trusting a blog table. Read material-color-utilities release notes for scheme and tone changes, since tone moves arrive there first. Then update this file with the new date in the same commit as any value that changed, so the next reader knows which numbers moved together.

Failure modes: pinning an alpha because a search result ranked it first; calling a baseline variant current in an Expressive product; quoting a component measurement with no date; evaluating a library once and reusing the verdict across major versions; treating a guideline dimension and an implementation dimension as interchangeable when they differ, as with the scroll field medium width.
