Surfaces and elevation

The principle

Surface roles answer how an area separates from the area behind it and how much attention it claims. Elevation answers how far it floats above what it overlaps. Material Design 3 separates these questions: surface container roles are not tied to elevation levels, and most separation is tonal rather than shadowed.

Build area hierarchy with surface roles, spacing, and type. Add elevation only where a surface genuinely overlaps another or moves above content. If removing every shadow makes layout unreadable, surface hierarchy was never built.

Surface roles and tones

The base plane is surface. Five container levels sit on it, ordered by separation from surface: surface-container-lowest has least emphasis, then surface-container-low, surface-container as the default contained area on surface, surface-container-high, and surface-container-highest with most emphasis.

Surface-dim and surface-bright adjust a context's overall brightness and are not spare decorative grays. On-surface carries primary content and on-surface-variant secondary content. Outline is a border meant to be noticed; outline-variant is a soft divider. Inverse-surface with inverse-on-surface and inverse-primary builds a temporary contrasting layer, standardly the snackbar. Scrim dims under a modal layer, and shadow is the shadow color role.

Tone mapping for neutral roles:

| Role | Light tone | Dark tone |
|---|---:|---:|
| `surface-dim` | Neutral 87 | Neutral 6 |
| `surface` | Neutral 98 | Neutral 6 |
| `surface-bright` | Neutral 98 | Neutral 24 |
| `surface-container-lowest` | Neutral 100 | Neutral 4 |
| `surface-container-low` | Neutral 96 | Neutral 10 |
| `surface-container` | Neutral 94 | Neutral 12 |
| `surface-container-high` | Neutral 92 | Neutral 17 |
| `surface-container-highest` | Neutral 90 | Neutral 22 |
| `on-surface` | Neutral 10 | Neutral 90 |
| `on-surface-variant` | Neutral variant 30 | Neutral variant 80 |
| `outline` | Neutral variant 50 | Neutral variant 60 |
| `outline-variant` | Neutral variant 80 | Neutral variant 30 |
| `inverse-surface` | Neutral 20 | Neutral 90 |
| `inverse-on-surface` | Neutral 95 | Neutral 20 |
| `inverse-primary` | Primary 80 | Primary 40 |
| `scrim` | Neutral 0 | Neutral 0 |
| `shadow` | Neutral 0 | Neutral 0 |

In light theme, containers step down in tone as emphasis rises: 100, 96, 94, 92, and 90 against surface at 98. In dark theme they step up: 4, 10, 12, 17, and 22 against surface at 6. Ordering survives while direction flips, so dark theme cannot be made by inverting light.

Older interfaces used tonal elevation overlays of primary at 5, 8, or 11 percent over surface and a single surface-variant role. That model is retired. In migration, surface plus 1 maps near surface-container-low, plus 2 near surface-container, plus 3 near surface-container-high, plus 4 and 5 near surface-container-highest, and old surface variant near surface-container-highest. Do not build new surfaces from overlay percentages.

Elevation levels

Six levels exist, and resting surfaces use only the first four.

| Level | Height | Typical use |
|---:|---:|---|
| 0 | 0dp | most components at rest |
| +1 | 1dp | elevated card, button, or chip; modal sheets |
| +2 | 3dp | menu, navigation bar, scrolled app bar, rich tooltip |
| +3 | 6dp | floating action button, dialog, search, date and time pickers |
| +4 | 8dp | interactive states only |
| +5 | 12dp | interactive states only |

Typical uses are calibration defaults, not deductions from level. Default elevation belongs to component, variant, and state; do not reassign it by taste. A FAB rests at +3 and rises to +4 on hover.

Levels +4 and +5 are reserved for hover, dragged, and similar temporary states. A resting surface at +4 spends interaction signal.

Elevation may be shown by shadow, tonal surface difference, or scrim. Current MD3 lets tonal difference do most work. Shadow earns its place over busy backgrounds, when a surface moves over content, or when tonal separation is too weak. Scrim uses the scrim role at 32 percent opacity and means modality: content under it is unreachable until the layer above is dealt with.

Questions before choosing

Ask 7 questions. Establish the screen's base plane and areas on it; each area's parent and required separation from that parent; whether overlapping areas have different roles or share one and rely on shadow; how much nesting content needs and which containers spacing and a heading could replace; whether a surface is temporary and overlapping, like a menu, dialog, or sheet, or permanent layout; whether its border must be noticed through outline or can be outline-variant or nothing; and whether grouping would still read if every shadow disappeared.

Decision rules

An area merely grouping related content starts with spacing and a surface container level because grouping is tonal and proximity work, not floating. A contained area on surface without special emphasis defaults to surface-container because the scale is calibrated around it and other levels are deliberate emphasis steps. Overlapping areas take different surface roles because same-role overlap forces shadow into separation work it does badly in dark theme. A temporary surface covering content needs elevation, scrim where modal, and clear dismissal so it reads as a layer above the screen. Resting elements stay from 0 to +3 because +4 and +5 are hover and drag vocabulary.

Before adding a card, ask whether content is one self-contained object, clickable, draggable, or repeated as a unit. If none holds, spacing, a heading, or a divider probably serves better because card soup is the most common fake MD3 surface. A meaningful border, such as an input edge or selected region, uses outline because outline-variant is too soft to guarantee the 3:1 meaningful boundaries need. Over a photo or busy content, shadow plus a solid surface role is justified because tonal difference against an unpredictable background cannot be trusted alone. Surface-dim and surface-bright are not random grays; they set a whole context's brightness, and local borrowing breaks ordering.

Card lift is measured, not assumed from a token name. As a starting calibration, a contained card or tile separates from its page by about 4.5 percentage points of tonal lightness through surface container roles, before any shadow. Record the intended lift in the style table and measure the rendered container against its actual parent. Check dark theme separately: tonal steps compress differently there, so a lift that reads in light theme can vanish or turn muddy in dark.

Common model mistakes

White cards on white with shadow everywhere ask shadow to mean grouping, importance, and interactivity because tonal hierarchy is missing. Card soup nests sections in cards in cards and gives each list row its own card, raising depth while lowering density and scannability. Same-role parent and child, such as a surface-container panel holding surface-container rows, makes the light-theme boundary vanish and invites compensating shadow or border. Five random gray hex values can look ordered in light theme and collapse or invert wrongly in dark theme because they lack role tone assignments. The old overlay model copies MD2-era primary opacity examples. Resting at +4 leaves hover and drag no headroom. Scrim as decoration dims under non-modal elements, while a modal dialog without scrim or focus handling reads as page content. Glass and glow substitute blur, translucency, and colored glow for hierarchy, leaving text over blur without guaranteed pairing and contrast as a guess. Card lift chosen by token name and never measured against the page leaves containers floating invisibly in one theme and shouting in the other. A rectangular shadow behind a rounded container, visible as gray square corners under a FAB or card, means elevation was applied to the bounding box instead of the container shape; the shadow silhouette must follow the same rounded contour as the surface casting it.

Bad and good reasoning

Bad reasoning uses white cards with radius 16 and soft shadow on light gray, a slightly darker gray sidebar, and a white dialog card with bigger shadow. Good reasoning sets the base to surface, gives sidebar and content panels container levels separating them from base and each other with the main-task panel one emphasis step higher, groups panel rows with spacing and outline-variant dividers rather than individual cards, and makes the dialog a temporary layer with higher surface role, elevation +3, scrim at 32 percent, and focus moved into it. Removing shadows leaves hierarchy readable because tone carries it.

Bad dark reasoning makes the background black, cards dark gray, and keeps the same shadows. Good reasoning puts surface at neutral tone 6, containers climbing from 4 to 22 as emphasis rises, on-surface at tone 90, and secondary text as on-surface-variant at tone 80. Panels keep relative order and shadows matter less because tonal steps separate areas.

How to check the result

Write every screen area with its surface role and parent; an area without a role is painted, not assigned. Disable shadows and render again; grouping and overlap should read from tone alone. Check touching or covering neighbors for different roles in both themes. List resting elevations; anything above +3 at rest is a defect. Render dark theme and confirm lowest-to-highest container emphasis still reads in sequence against surface. Count cards and ask what makes each a unit; individually carded list rows usually fail. Confirm meaningful borders use outline and clear 3:1 against surroundings, while outline-variant dividers carry no meaning alone. Confirm modal layers have scrim at 32 percent where modality is intended and no scrim where the layer is not modal. Inspect shadow corners at large size; no square shadow corners may show under rounded containers. Measure card or tile lift against its parent in both themes and compare it with the recorded value, about 4.5 percentage points as the starting calibration.
