Component derivation

Principle
This skill teaches building components, not recalling them. Recall fails when the stack lacks a Material library, the needed component is outside the catalog, or the catalog component does not fit a dense desktop layout. Derivation works in all 3 cases. It is also the yardstick for ready-made libraries: a library that already assembles these layers correctly may be used, one with named gaps gets them filled from primitives, and one that only paints an older system is rejected. That evaluation lives in component-libraries.md; this file defines what passing means.
A Material component is a contract between purpose, geometry, color roles, states, and behavior. Name those 5 things and the component can be built in any stack that draws a rounded rectangle, text, an icon, a translucent overlay, a path, and an animation. That is nearly every GUI stack, down to a canvas.
Order matters: name layers first, then draw. Starting with a pretty card usually produces fake Material, the right silhouette with the wrong system.

Universal primitives
A small primitive set covers nearly the whole system.

| Primitive | What it provides | Where it appears |
|---|---|---|
| Rounded rectangle | Container | Buttons, cards, fields, menus, sheets |
| Fill by semantic role | Color without raw values | Every surface and accent |
| 1dp outline | Boundary without fill | Outlined button, field, chip, card |
| Text role | Size, weight, line height, tracking | Labels, titles, body, supporting text |
| Icon, 24dp by default | Standard graphic sign | Buttons, navigation, lists, fields |
| Overlay with opacity | State layer | Hover, focus, pressed, dragged |
| Expanding fading circle | Ripple | Press feedback |
| Pill indicator | Selected state | Navigation, segmented control, tabs |
| 1dp divider | Weak separation | Lists, menus, forms |
| Scrim | Dimming under a modal layer | Dialog, sheet, drawer |
| Shadow or tonal step | Elevation | FAB, dialog, menu, elevated card |
| Stroke with round caps | Linear forms | Progress, slider, switch track |
| Sine stroke | Wavy progress | Expressive progress |
| Closed Bezier path | Expressive shape | Loading indicator, avatar crop |
| Path interpolation | Shape morphing | Loading, toggles, button groups |
| Invisible hit area | Target larger than the visible element | Icon button, chip, checkbox |
| Focus ring | Keyboard visibility | Every interactive element |

Inventory the stack before building. Does it have theming and tokens, ripple and state layers, focus management, springs? How are color roles expressed, and how does dark theme work? If a ready-made library is a candidate, evaluate it against these primitives before adopting it, by component-libraries.md. Assemble whatever is missing, including the named gaps of a good library, from these primitives. The question is which primitives to compose and who already composed them correctly, not which widget name to call.

Anatomy in layers
Most components share one layered structure. The hit area contains the container. Inside are container fill or outline, state layer, ripple clipped to the container shape, leading icon, label or headline or supporting text, trailing icon or action, and an indicator for selected, error, badge, or progress. The focus ring is drawn around or over the container.
Not every component uses every layer. Each layer is a conscious decision: skipping focus because it was forgotten is a bug, omitting ripple because a card is not interactive is a design.
Hit area is the interactive region, at least 48 by 48dp even when the visible container is smaller. Container carries shape, fill or outline, elevation, padding, and clipping for state layer and ripple. It exists for containment, not decoration. Grouping starts with spacing, alignment, typography, and surface roles. A card is justified when content is one self-contained unit, clickable, draggable, or repeated as an item. Content stuffed into cards when spacing would do is the most common fake-Material tell.
State layer is content color over the container at 8, 10, 10, or 16 percent for hover, focus, pressed, and dragged. Ripple starts at the press point, expands to the farthest corner, and is clipped by the shape. Content uses text roles and icons: Label Large for buttons and chips, Label Medium for navigation, Title Medium or Large for component headings, Body Medium or Large for reading text, Body Small for supporting text. Icons come from the real Material icon set on the 24dp grid, tinted by semantic role, 20dp in compact buttons and larger in expressive sizes. Do not hand-draw familiar glyphs; approximations drift in stroke, terminals, optical size, and metaphor. A custom icon is justified only when the set lacks the sign, and then it follows the same grid and stroke logic. Fat filled blobs with heavy strokes read as clip art, not Material, and an active navigation icon differs by fill and indicator, not by becoming a thicker blob. An icon never replaces a label where the action would be unclear without words. Indicator carries selected, error, badge, or progress; selected needs a second signal beside color and error needs text beside color. Focus ring sits around the container and stays visible without a mouse.

Deriving size
Sizes are computed from content, padding from the spacing scale, a component minimum, and the target rule.
Spacing scale: 2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 32, 36, 40, 48, 56, 64, 72dp. Main spacing is a multiple of 8. Small values 2, 4, 6, and 10 are inner component intervals.
Content width is leading icon plus icon-label gap plus label width plus trailing icon plus gaps. Container width is content width plus leading and trailing padding. Container height is the greater of content height plus vertical padding and the component minimum. Hit area is the greater of container size and 48 by 48dp.
An ordinary button shows the derivation. Label Large has a 20dp line height, the icon is 20dp, icon-to-label gap is 8dp, and horizontal padding is 16dp. Container height lands at 40dp, shape is full, and hit area extends to at least 48dp tall. The 40 falls out of label, padding, and minimum; 48 is the separate invisible interactive region.
The same reasoning sizes everything. A chip is 32dp tall with a 48dp hit area, radius 8dp baseline or 12dp for Expressive filter and input chips. A navigation destination carries a pill indicator, 64 by 32dp in the baseline bar and 56 by 32dp for vertical items in the flexible bar and collapsed rail, a 24dp icon, and a Label Medium caption. A baseline list row is 56, 72, or 88dp for one, two, or three lines; Expressive replaces baseline lists with segmented lists. Content, roles, and scales remove the need to keep the catalog open.
Density adjusts the result within limits. Steps 0, minus 1, minus 2, and minus 3 each remove about 4dp of height or vertical padding. Density never pushes the target below 48dp in touch contexts. A dense pointer-first desktop table may use smaller rows, but that is a conscious exception to name, not a silent default.

Deriving radius
Shape scale: none 0, extra-small 4, small 8, medium 12, large 16, large-increased 20, extra-large 28, extra-large-increased 32, extra-extra-large 48, full. Baseline uses 0, 4, 8, 12, 16, 28, and full. Expressive adds 20, 32, and 48.
Radius follows containment type. Pressable pill controls, search, switch track, and navigation indicator are full. Baseline chip is small at 8dp; Expressive filter and input chips are medium at 12dp. Card is medium at 12dp. FAB is regular 56dp at large 16dp, medium 80dp at 20dp, and large 96dp at extra-large 28dp; the 40dp small FAB at 12dp is legacy in Expressive. Dialog and the top of a bottom sheet are extra-large at 28dp. Baseline menu and snackbar are extra-small at 4dp; the Expressive vertical menu container is large at 16dp. Text field baseline radius is 4dp with 12dp side padding; Expressive radius is 16dp with 16dp side padding.
A surface attached to a window edge rounds only free corners. A bottom sheet is extra-large, extra-large, none, none. Asymmetry is fine when each corner comes from the scale. Radius also follows size and state: bigger elements carry bigger radii, pressed expressive buttons tighten radius, and selected items may change shape entirely.
Nested containers need nested radii. With padding between rounded containers, inner radius is roughly outer radius minus padding. Equal radii inside and out make the inner element look too round and the corners fight. Radii such as 10, 14, 18, or 22dp with no scale behind them are eyeballing. If the shape token cannot be named, the radius is wrong.

Deriving color
Color is a role pair, never a value.

| Purpose | Container | Content |
|---|---|---|
| Main action | primary | on-primary |
| Soft accent action | primary-container | on-primary-container |
| Selected navigation | secondary-container | on-secondary-container |
| Ordinary surface | surface | on-surface |
| Secondary text | surface | on-surface-variant |
| Contained area | surface-container | on-surface |
| Error | error-container | on-error-container |
| Snackbar | inverse-surface | inverse-on-surface |

Pairs are not mixable. Primary text on secondary-container, or white text on a purple gradient, breaks the contrast contract roles exist to keep.
Surface hierarchy is tonal before shadowed. The ladder runs surface, surface-container-lowest, low, surface-container, high, highest. Ask what the screen background is, what the contained area is, what lies on it, and what is a temporary layer above everything. Shadow is reserved for real overlap: FAB, dialog, menu, modal sheet, and dragged elements. A shadow on every card is noise pretending to be hierarchy.
Accent level is part of derivation. One main filled action per area; secondary actions step down to tonal, outlined, or text. A destructive action does not dress as the main action without warning. A FAB is the single most frequent action of the screen, not a decorative circle. Primary spread across headings, icons, cards, and links stops meaning important within one screen.

Question algorithm
Answer 12 questions in order before implementing. A missing answer means the component is imagined, not designed.
Purpose: action, selection, input, navigation, containment, feedback, or progress? Accent: main, secondary, quiet, or destructive? Container: is one needed, or do spacing and surface roles already group this? Color: which container and content role pair? Content: which text roles, which icon, and is a label required? Geometry: padding, gaps, height, and radius, each from its scale? Target: hit area at least 48 by 48dp? States: hover, focus, pressed, dragged, selected, disabled, and error as applicable? Feedback: state layer, ripple, shape morph, or elevation change? Motion: spatial or effects, spring or plain easing, interruptible? Accessibility: name, role, keyboard behavior, contrast, and reduced motion? Verification: light and dark, narrow and wide, long text, empty, loading, and error?
Questions 7, 9, and 11, target, feedback, and accessibility, are common omission points. The same algorithm audits finished work. Run it backwards and every unanswered question is a defect with an address.

Deriving familiar components
These are worked derivations, not templates. Watch layers and scales produce each component.
Button: hit area 48dp tall, pill container 40dp, state layer and ripple inside, optional 20dp icon, Label Large text. Variants are accent levels. Filled is primary with on-primary; tonal is secondary-container; elevated is surface-container-low with primary content at elevation level 1; outlined is transparent with an outline and primary content; text is transparent with less padding. Expressive press tightens radius from full toward 8dp.
Icon button: hit area 48 by 48, container 40 by 40, icon 24dp. A toggle changes more than color: outlined icon unselected, filled icon selected, and container role and shape may shift in expressive mode. Icon-only actions always carry an accessible label and, with a pointer, a tooltip.
Chip: container 32dp tall, hit area at least 48dp, baseline radius 8dp. Expressive filter and input chips take 12dp radius and 4dp between elements, while people input chips stay fully rounded. It carries a leading icon or avatar, label, and optional trailing close icon. Filter and input chips carry the semantics in Expressive; assist and suggestion chips are no longer recommended there and give way to extra-small buttons. Chips are not generic small buttons. A selected filter chip shows a checkmark and secondary-container fill.
Card and list item: a card is a 12dp radius container with media, headline, supporting text, and actions, justified when the unit is self-contained. A baseline list item is a 56, 72, or 88dp row with leading element, headline, supporting text, and trailing element. Expressive replaces it with the segmented list: each row is a tile, rows sit 2dp apart, the group takes 24dp outer corners and 4dp inner corners, and a standalone or selected row takes 24dp all around. Content padding is 16dp, the leading icon is 24dp, the headline is 16sp, and icon to text spacing is 16dp. A row with title and chevron is a list item, not a card. Wrapping every row in a shadowed card makes scanning heavy. A clickable card gets state layer, ripple, and focus; a static card does not pretend to be a button.
Text field: container 56dp. Baseline radius is 4dp with 12dp side padding. Expressive radius is 16dp with 16dp side padding, and supporting text inset is 16dp instead of 12dp. It carries leading icon, floating label, input text, trailing icon, indicator or outline, and supporting text below. Focus thickens the indicator and moves it to primary. Error moves indicator, label, and supporting text to error and explains itself in words. Disabled uses the 12 and 38 percent construction. Filled and outlined fields do not mix in one form without a reason.
Navigation destination: target with a pill indicator when selected, 24dp icon, and Label Medium caption. The baseline bar is 80dp tall with a 64 by 32dp indicator. The Expressive flexible bar is 64dp tall, vertical items carrying a 56 by 32dp indicator and horizontal items a 40dp tall indicator with a 4dp icon-to-label gap. Selection speaks three times: secondary-container indicator, filled icon, and bolder label. Three to five destinations on compact width make a navigation bar. On wide windows the same destinations re-derive into a collapsed rail 96dp wide or an expanded rail 220 to 360dp wide; the navigation drawer is baseline legacy in Expressive. Stretching a bottom bar across a desktop is recall without thought.
Dialog and sheet: scrim under a 28dp radius container with 24dp padding, optional icon, headline, supporting text, and actions. A bottom sheet rounds only top corners at 28dp and carries a 32 by 4dp drag handle. Modal layers take focus on open, return it on close, and close predictably. Visual shape without focus management is half a component.

Components that do not exist yet
The real test is a component the catalog never shipped: dense data table, tree view, property inspector, custom mode switch, or timeline scrubber. The algorithm does not change.
For a dense table, purpose is scanning and comparing data with selection. Accent is quiet because data is the content. Use one contained area, not a card per row. Rows use surface or surface-container-low, on-surface text, on-surface-variant metadata, and selected rows in secondary-container with a checkbox or indicator as the second signal. Row height comes from density, spacing from the scale, and dividers are outline-variant hairlines or shape-separated groups. States include hover layer on rows, focus ring on the active cell or row, selected distinct from hover, and disabled rows at disabled opacities. Keyboard arrows move, space selects, and focus is always visible. Every decision came from purpose, roles, and scales, not a catalog.

Common mistakes
Drawing first and naming layers never; a card around everything, cards inside cards, and a card per list row; raw color values inside components; mismatched container and content roles; radius and spacing from no scale; visible container confused with hit area and targets under 48dp; chips as generic buttons and tabs as top-level navigation; several FABs or filled buttons competing as the main action; icon buttons without label or tooltip; switch where a checkbox belongs and checkbox where a switch belongs; snackbar carrying several actions; dialog for a confirmation that could be inline; static components with no hover, focus, pressed, or disabled design; mobile layout stretched across a wide window instead of re-derived; a row of chips wider than the window compressed by the layout below measured width, squeezing outline and padding, instead of scrolling or wrapping; label measured in a different font or weight than it is drawn in, so real text eats the side padding; an outline drawn on fractional pixel coordinates, so antialiasing thins and pales the straight runs near the center while corners look normal, instead of aligning stroke thickness and outer edges to whole pixels with the center line half the stroke inside; hand-drawn glyphs approximating the Material icon set; segmented rows as separate shadowed cards or equal-corner divider rows instead of 2dp-separated tiles with 24dp outer and 4dp inner corners.

Bad and good reasoning
Bad: the stack has no Material navigation rail, so a sidebar gets purple paint and rounded corners. Good: a rail is destinations with pill indicator, icon, label, state layer, focus ring, and 48dp targets on a surface role, all buildable from rectangles, text, icons, and overlays.
Bad: button height 44, radius 14, and padding 18 because it looks about right. Good: Label Large line height 20, padding from the scale, container 40, shape full, hit area 48, so every number has a source.
Bad: each settings row gets a shadowed card as the Material look. Good: rows group by spacing and surface role, cards are for self-contained units, and one contained area holds rows with shape-separated groups where needed.
Bad: no Material component exists for an inspector panel, so Material does not apply. Good: purpose, accent, container, roles, geometry, states, and keyboard derive the panel the same way as everything else.

Verification
Run the question algorithm over the finished component; every question has an answer. No raw color values sit outside theme definition, and every fill has its on- pair. Surfaces separate by container roles, with shadows only at real overlap. Radius, spacing, and type values belong to their scales and each token can be named. Hit areas measure at least 48 by 48dp whatever the visible container size. The state matrix is complete: hover 8, focus 10 with ring, pressed 10 with ripple from the press point, dragged 16, selected with a second signal, disabled at 12 and 38 with no feedback, error with text. There is one main action per area and cards only where containment is real. Light and dark themes, narrow and wide windows, long text, empty, loading, and error are rendered and checked. The component survives a seed color change and grayscale screenshot with hierarchy intact. Outlines hold the same thickness and density on straight runs near the center as at the corners, and rows wider than the window scroll or wrap instead of compressing their components. Icons trace to the real Material set on the 24dp grid, and a segmented group measures 2dp gaps, 24dp outer corners, 4dp inner corners, 16dp padding, 24dp icon, 16sp headline, and 16dp icon to text.
