Color roles

The principle

In Material Design 3 you never pick a color. You pick a role, and the scheme resolves it to a color. A component naming a hex value has left the system: it will not follow a seed change or invert correctly in the dark theme, and its contrast was never checked.

The scheme comes from one source color. Material Color Utilities turns it into 5 key colors, primary, secondary, tertiary, neutral, and neutral variant, builds a tonal palette for each, and assigns specific tones to roles. Error is a separate semantic group and is not repainted to match the seed.

Color lives in HCT space: hue 0 to 360, chroma from 0 to roughly 120, and tone 0 to 100. Tone decides contrast. Tones 50 and 98 give about 3:1; tones 30 and 98 give about 7:1. Whether two colors read against each other is mainly a question of tone distance.

Three contrast levels exist: standard, medium at at least 3:1 for essential elements, and high with essential elements pushed to 7:1. Ordinary working targets are 4.5:1 for small text and 3:1 for large text and important graphics.

The alphabet

4 accent groups follow one pattern: base role, content role on it, container role, and container content role.

| Group | Roles |
|---|---|
| Primary | `primary`, `on-primary`, `primary-container`, `on-primary-container` |
| Secondary | `secondary`, `on-secondary`, `secondary-container`, `on-secondary-container` |
| Tertiary | `tertiary`, `on-tertiary`, `tertiary-container`, `on-tertiary-container` |
| Error | `error`, `on-error`, `error-container`, `on-error-container` |

Primary carries the main action and active states and is scarce; if everything is primary, nothing is. Primary container is the quieter accent fill for a floating action button, tonal button, or selected area that should not shout. Secondary supports, and secondary container is the usual home of selected navigation and filter chips. Tertiary is a contrasting extra accent to spend rarely, on one thing that must differ from primary without competing with it. Error means error, danger, or destructive action, not decorative red.

Primary, secondary, and tertiary also have fixed variants: primary-fixed, primary-fixed-dim, on-primary-fixed, and on-primary-fixed-variant, and the same for the other two groups. Fixed roles keep tone in both themes: fixed at tone 90, fixed-dim at 80, on-fixed at 10, and on-fixed-variant at 30, with the same mapping for primary, secondary, and tertiary. Use them only when an element truly must look identical in light and dark; if the accent should adapt, fixed roles are wrong.

Neutral roles build surfaces and are detailed in surfaces-and-elevation.md, but their names belong in mind while choosing color: surface, surface-dim, surface-bright, the five surface-container levels, on-surface, on-surface-variant, outline, outline-variant, inverse-surface, inverse-on-surface, inverse-primary, scrim, and shadow. Older background, on-background, and surface-variant still appear in existing code; new work uses the surface container set.

Tone mapping

The same four tones repeat across accent groups. Only the palette changes.

| Role | Light tone | Dark tone |
|---|---:|---:|
| base (`primary`) | Primary 40 | Primary 80 |
| on base (`on-primary`) | Primary 100 | Primary 20 |
| container (`primary-container`) | Primary 90 | Primary 30 |
| on container (`on-primary-container`) | Primary 10 | Primary 90 |

A light container is a pale fill with dark text; in dark theme it becomes a dark fill with light text. The pair flips as a pair. Dark theme by inversion therefore fails: inverted pixels do not reproduce these assignments, and containers glow instead of receding.

Tones run 0 to 100, mostly in steps of 10, with extra stops at 95, 98, and 99 near white. Lower tone is darker; tone 0 is black and tone 100 is white.

Questions before choosing

Before naming a color, establish whether the element is a main action, supporting action, selected state, background area, error, or decoration; how much attention it should get beside its neighbors; what sits on it and which on-* role pairs with it; whether color carries meaning or merely fills space, in which case it probably belongs to a surface role; what happens in dark theme and after a seed change; and, for error or selection, whether text, an icon, an indicator, or weight gives a 2nd signal. If the first answer is unknown, return to screen hierarchy.

Decision rules

If an action is the one main action of its area, it gets primary with on-primary because primary signals only while rare. If several actions compete with none outranking the others, none gets filled primary; tonal, outlined, or text treatments avoid saying everything matters equally. If an element is selected or active but should stay calm, use a container role with its on-*-container pair because containers carry accent at lower volume. If a fill needs text or an icon, content takes the matching on-* role and no other because contrast is guaranteed for the pair, not arbitrary combinations. If reaching for hex, a named color, or a lightened seed, stop and name the role because hand-mixed colors break under seed changes and dark theme. If hover or pressed color seems necessary, do not invent one; state layers overlay the content color at fixed opacity, with numbers in the states reference. If red appears outside error or destructive action, it is wrong because decorative error color teaches users to ignore real errors. If tertiary is becoming a second brand color, demote it because competing accents flatten primary hierarchy. If an element must look the same in both themes, fixed roles are allowed; otherwise regular roles let the scheme adapt.

Common model mistakes

Purple paint makes the button, heading, icons, and selected item purple and calls it Material You, although the default seed being purple does not make hue the system. Primary everywhere leaves no hierarchy. Broken pairs include white text on a container role, on-surface text on primary, and primary text on secondary-container; each can look plausible alone and fail contrast or meaning together. Invented hover colors, usually HSL-lightened base colors, ignore tone, drift in contrast, and glow in dark theme. A purple-to-blue gradient carries no roles, so content over it has no guaranteed color. Decorative red badges, prices, and icons make a real error look ordinary. Dark theme by inversion leaves containers pale, loses surface order, and sinks secondary text below readable contrast.

Bad and good reasoning

Bad reasoning says Material Design is purple, so the header, main button, tab icons, and selected row are purple, cards are white with soft shadow, and hover is lighter purple. Good reasoning gives the main action primary and on-primary as the only filled primary, keeps header text on-surface because it is content rather than action, gives the selected row secondary-container with on-secondary-container plus a visible indicator so selection survives seed change and does not rely on 1 signal, color alone, separates cards by surface container level rather than shadow, and uses a content-color state layer for hover in both themes.

Bad dark-theme reasoning inverts light colors and sets the background near black. Good reasoning reassigns tones by role: containers drop to tone 30 with content at tone 90, surfaces sit near tone 6, and on-surface rises to tone 90, preserving hierarchy because roles keep their jobs.

How to check the result

Run 7 checks. Search code for raw color values outside theme definition; every component hit is a defect or needs a written reason. List every fill with its content role and check pairs against the table. Change the seed to a distant hue, such as blue to orange, and render again; hierarchy collapse means colors were painted, not assigned. Render dark theme and confirm dark containers with light content, ordered surfaces, and readable secondary text. Convert a screenshot to grayscale; main action, selection, and error should remain identifiable by position, shape, weight, or indicator. Count filled primary elements per area; more than one needs a spoken justification. Check rendered contrast, including secondary text on containers and text over images, at 4.5:1 for small text and 3:1 for large text and essential graphics.
