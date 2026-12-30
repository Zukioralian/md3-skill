Typography, shape, and spacing

The principle

Type roles rank text, shape tokens express an element's job through its corners, and spacing tokens group elements and give them air. None is taste: a value comes from its scale or is an accident.

A dp here is a logical pixel: CSS px on the web, a logical pixel or point in desktop toolkits, and dp on Android. Font sizes in sp follow the user's text scale where the platform supports it; do not hardcode pixel sizes that ignore that setting.

The type scale

5 roles with 3 sizes each make 15 styles. Role describes the text's job; size describes rank within that job.

| Style | Size | Line height | Weight | Letter spacing |
|---|---:|---:|---:|---:|
| Display Large | 57 | 64 | 400 | -0.25 |
| Display Medium | 45 | 52 | 400 | 0 |
| Display Small | 36 | 44 | 400 | 0 |
| Headline Large | 32 | 40 | 400 | 0 |
| Headline Medium | 28 | 36 | 400 | 0 |
| Headline Small | 24 | 32 | 400 | 0 |
| Title Large | 22 | 28 | 400 | 0 |
| Title Medium | 16 | 24 | 500 | 0.15 |
| Title Small | 14 | 20 | 500 | 0.1 |
| Body Large | 16 | 24 | 400 | 0.5 |
| Body Medium | 14 | 20 | 400 | 0.25 |
| Body Small | 12 | 16 | 400 | 0.4 |
| Label Large | 14 | 20 | 500 | 0.1 |
| Label Medium | 12 | 16 | 500 | 0.5 |
| Label Small | 11 | 16 | 500 | 0.5 |

Display serves short important fragments and large numbers, and a screen gets very little. Headline serves short headings needing real emphasis. Title heads a section or component. Body is short or long reading text. Label lives inside buttons, chips, tabs, captions, and navigation text; buttons use Label Large.

Line height is near 1.2 times size for display, headline, and title, and near 1.5 times for body and label. Reading text needs the extra air; headings do not.

Text defaults to on-surface, secondary text to on-surface-variant. Links on a surface use primary or tertiary plus underline, so they do not depend on color alone.

M3 Expressive adds an emphasized variant of each of the 15 styles. Size and line height stay; weight goes from 400 to 500 and from 500 to 700. Tracking mostly stays, except Display Large emphasized tracks at 0 instead of -0.25 and Body Large emphasized at 0.15 instead of 0.5. Emphasis is a weight change, not a new size, and works because most text is not emphasized. Components do not switch to emphasized styles alone; choose them deliberately.

Choosing the typeface is part of the design, not a platform default left unexamined. The scale ranks text and the family gives that ranking character. For a friendly expressive product, start from a rounded grotesque with real weights from 400 through 800. Verify Cyrillic and every other shipped script in each used weight and size; a missing script falls back to another family and changes the product voice mid-sentence. Emphasized styles use a real heavier weight, never synthetic bold, which thickens stems unevenly and closes counters. Record family, weights, and script coverage in the style table in character-and-style.md.

The shape scale

Baseline scale:

| Token | Corner radius |
|---|---:|
| none | 0dp |
| extra-small | 4dp |
| small | 8dp |
| medium | 12dp |
| large | 16dp |
| extra-large | 28dp |
| full | fully rounded |

Expressive widens the scale to ten steps: none 0, extra-small 4, small 8, medium 12, large 16, large-increased 20, extra-large 28, extra-large-increased 32, extra-extra-large 48, and full. Pick a mode and stay in it. A 20dp radius in a baseline interface signals two systems mixed without a decision.

Typical assignments calibrate rather than prescribe recipes. At 4dp are snackbar, baseline menu, top corners of a baseline filled text field, and inner corners of a segmented list. At 8dp are baseline chips and large badge. At 12dp are cards, Expressive filter and input chips, and legacy small floating action button. At 16dp are regular floating action button, small extended FAB, Expressive text field, Expressive vertical menu, outer and selected corners of a segmented list, and the free edge of a baseline navigation drawer. At 20dp are medium floating action button and medium extended FAB. At 28dp are dialogs, top of a bottom sheet, large floating action button, large extended FAB, and baseline drawer active indicator. Full serves round buttons, switch, search bar, navigation indicator, and selected segment of a connected group. A badge is not full by default: small badge is 6dp with a 3dp radius, and large badge is 16dp tall with an 8dp radius and 34dp maximum width.

Corners may differ within one element, but each comes from the scale. A bottom sheet is extra-large, extra-large, none, none. A surface attached to the window edge rounds only free corners.

Shape carries meaning: pill reads as action or choice, modest radius as container, large radius as modal or expressive surface, and near-square corner as dense utility. One radius everywhere says nothing.

For nesting, inner radius is roughly outer radius minus padding between containers. Equal nested radii make inner corners look wrong even when both values came from the scale.

The spacing scale

The base unit is 8dp. Main layout distances are multiples of 8; 2, 4, 6, and 10dp exist inside components. The official spacing token system is currently scoped to Jetpack Compose, so on other platforms this is a transferred method and vocabulary, not a promise of native tokens.

| Token | Value |
|---|---:|
| Space 0 | 0dp |
| Space 25 | 2dp |
| Space 50 | 4dp |
| Space 75 | 6dp |
| Space 100 | 8dp |
| Space 125 | 10dp |
| Space 150 | 12dp |
| Space 175 | 14dp |
| Space 200 | 16dp |
| Space 250 | 20dp |
| Space 300 | 24dp |
| Space 400 | 32dp |
| Space 450 | 36dp |
| Space 500 | 40dp |
| Space 600 | 48dp |
| Space 700 | 56dp |
| Space 800 | 64dp |
| Space 900 | 72dp |

Padding is inside an element, gap is between siblings, and margin is outside. Design padding and gaps first; margins add distance beyond the parent. Using margin to patch wrong padding quietly rots layouts.

Spacing groups before borders or cards: small inside a group, larger between related groups, larger still between sections. Important elements get more air, not only bigger size and brighter color. Uniform gaps flatten hierarchy like uniform color.

The default interactive target is 48 by 48dp even when the visible element is 32 or 40dp; hit area grows without requiring the drawing to grow. Density steps 0, -1, -2, and -3 each shave about 4dp of height or vertical padding. A smaller target is only a deliberate pointer-first deviation with keyboard access to the same actions, never a silent default.

Questions before choosing

Ask 14 questions. For text, establish whether its job is display, headline, title, body, or label; whether it is read at length or scanned; whether it heads screen, section, or component; whether small text is truly secondary or important information shrunk to save space; and whether hierarchy survives on role, weight, and spacing without color. For shape, establish whether the element is action, choice, container, modal surface, or dense utility; whether radius fits its size; whether window-edge attachment means only free corners round; and whether shape changes with pressed or selected state. For spacing, establish group and section membership; whether distance is padding, gap, or margin; whether repeated elements share intervals and alignment lines; whether density fits a calm consumer screen or dense working tool; and whether every interactive element keeps a 48dp target.

Decision rules

Long or carefully read text takes a body role and body line height because comfort comes from line height and measure, not a decorative container. Text inside a control takes a label role because labels stay legible at component scale; buttons specifically take Label Large. A heading needing force moves up in role or uses emphasized weight before inventing a size, because sizes outside the 15 styles break ranking. If everything is bold, nothing is emphasized; return most text to regular weight and spend emphasis on what matters.

An action or selectable choice may take full radius because pill signals pressability. A container takes a scale radius from 8 to 28dp fitting size and rank. A radius of 10, 14, 18, or 22dp was chosen by eye; replace it with the nearest token and check whether the job changed. Nested rounded containers use inner radius near outer radius minus padding because eyes expect concentric corners.

Within a group, gaps are smaller than between groups because proximity is the first grouping signal and borders are the last resort. Layout values of 13, 18, or 27dp came from dragging, not the scale; snap to a token and see what breaks. Dense data-heavy interfaces reduce decoration and padding within the scale while keeping targets, focus visibility, and body line height, because density is a spacing decision, not permission to shrink text below its role. A visible control under 48dp gets a 48dp hit area because the target rule protects fingers, not drawings.

Common model mistakes

Roboto everywhere with sizes 13, 15, 17, 19, and 21 picked per element mistakes family for system; the 15 roles are the system. Display type in dense tables forgets the task. Weight 700 on every heading, label, and value turns emphasis into noise. Radius by eye, such as cards at 18dp, buttons at 14dp, dialogs at 24dp, and chips at 10dp, can look fine separately while belonging to no system. Everything pill or everything 16dp stops shape distinguishing actions, containers, and modals. The same 16dp gap inside groups, between groups, and between sections makes one undifferentiated list. Negative margins and one-off offsets patch padding that was wrong two levels up. Icon buttons drawn and hit-tested at 32dp and chips 32dp tall without expansion copy visible size and forget the target. A default family accepted without a character decision, synthetic bold standing in for emphasized weight, and Cyrillic or another shipped script falling back to a different family make correct roles read as a template.

Bad and good reasoning

Bad reasoning sets title at 20dp bold, subtitle at 15dp, card radius at 18dp, custom 13dp padding, and button radius at 14dp to match. Good reasoning uses Title Large at 22 over 28 for the section heading, Body Medium for support, and Label Large for the button, so roles rank text; medium shape at 12dp and 16dp padding for the card, both from scales; full button radius because it is an action; and 8dp gaps inside the card with larger gaps between cards, so grouping reads before borders.

Bad density reasoning sets body text to 13dp, rows to 40dp, and icon-button targets to 36dp to fit more settings. Good reasoning gains density from spacing steps and smaller component padding, keeps Body Medium and 48dp row targets, and fits more by removing decorative containers and tightening group gaps.

How to check the result

Run 8 checks. Check 1 collects font sizes and match them to the 15 styles; an unroled size is a defect or needs a written reason. Collect corner radii and match them to the chosen baseline or expressive shape scale. Collect padding, gap, and margin values; main layout distances are multiples of 8dp, while 2, 4, 6, and 10dp appear only inside components. Remove color and confirm text ranking survives on role, weight, and spacing. Shrink or squint at the screenshot and confirm groups read by proximity without borders. Measure hit areas rather than drawings; each reaches 48 by 48dp or is a deliberate stated desktop density exception. Check 7 covers nested corners for inner radius near outer radius minus padding. Raise system text scale and confirm labels wrap or truncate gracefully instead of overlapping controls. Render every shipped script, including Cyrillic, in regular and emphasized weights and confirm real weights render with no synthetic bold or fallback family.
