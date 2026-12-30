Layout and density

Principle

Design for the window width in front of you, not the device name. A landscape phone, a half-screen desktop window, and a split-view tablet can present the same width, and the layout must respond to that width. Width decides structure; density decides how much information fits. Mixing the two produces an empty desktop or an unusable dense screen.

Breakpoints

| Class | Window width | Margins | Typical structure |
|---|---|---|---|
| Compact | under 600dp | 16dp | one pane, navigation bar |
| Medium | 600–839dp | 24dp | one pane, or two panes split 50/50 |
| Expanded | 840–1199dp | 24dp | navigation rail, two panes |
| Large | 1200–1599dp | 24dp | fixed pane, 412dp by default |
| Extra-large | 1600dp and wider | 24dp | fixed pane 412dp, side sheet up to 400dp |

The pane spacer at medium width and above is 24dp. These classes describe the window, not the hardware. The same application moves between classes as the user resizes it, so transitions must survive, not just one size.

Questions to ask first

What are the narrowest and widest windows? What is main content, and what supporting content can sit beside it when there is room? Where does navigation live at each width? What hides, collapses, or moves as the window narrows, and in what order? Does content have a maximum readable width, or does it genuinely use the full width? Is the window fixed, resizable, or both? How much data does the user scan at once, and how often?

Decision rules

At compact width use one pane and put primary navigation where the thumb or eye reaches it without covering content. Do not stack two panes vertically and call it responsive. At medium width, add a second pane only if it earns its place: a list with a detail view usually does, a single form usually does not. At expanded width or wider, navigation changes shape; a bottom bar stretched across a 1600dp window is a lost phone layout. Cap text width; a paragraph 1500dp wide is an accident, not a layout. Give a pane with a fixed job, such as conversations or a settings index, a fixed width around 412dp at large sizes and let the flexible pane take the rest. If an element disappears at narrow width, its function must move somewhere reachable, not vanish. Margins follow the breakpoint, 16dp compact and 24dp from medium up; do not invent a third value from one screenshot. Resize is a state: scroll position, selection, and focus should survive a width change.

Density is a separate axis

Density asks how much information the user needs on screen and how precisely they point. Steps are 0, −1, −2, and −3; each step usually reduces vertical padding or component height by 4dp. Choose density from the task: a settings screen visited once a month can breathe, a monitoring table watched all day cannot. Do not apply density automatically because the window got wider; a wide window with dense rows is a choice, not a default. Do not shrink interactive targets below 48×48dp. The visible element may be smaller, but the hit area must not be. If a desktop tool genuinely needs smaller targets, say so plainly and treat it as a deliberate deviation, not MD3. Density changes spacing and height, not color roles, type roles, or state layers. If the user can choose density, apply the choice everywhere; one dense table in an airy screen reads as a bug.

Navigation by width

Compact: three to five destinations in the flexible navigation bar, icon above label, labels always visible. Two destinations do not need a bar; six need a different structure. Medium: destinations can sit horizontally in the flexible bar, icon beside label, or move to a collapsed rail. Expanded and wider: a collapsed rail 96dp wide or an expanded rail 220 to 360dp wide. The navigation drawer is no longer recommended in Expressive; the expanded rail replaces it. Keep a drawer only as baseline legacy or a named deviation. The selected destination keeps its indicator, filled icon, and label emphasis at every width. Tabs are for related views inside one destination, not a substitute for top-level navigation.

Common mistakes

Stretching a mobile column across a desktop window with whitespace at the sides; shrinking the font to fit instead of restructuring; hiding primary actions at narrow width in overflow while secondary actions stay visible; making every breakpoint a scaled copy of compact; applying compact density on a large screen by default, leaving empty space around tiny rows; letting a bottom sheet span a wide window with no maximum width or side margins; designing at one width and never rendering the others.

Bad and good reasoning

Bad: it looks fine on my monitor, and on a phone it will just stack. Good: at compact width this is one pane with a navigation bar; at expanded, the list becomes a fixed pane and detail opens beside it; the primary action stays visible at both widths and the text column caps at a readable width.

Bad: desktop users have a mouse, so rows and targets are 28dp. Good: this dense data tool uses density −2, hit areas stay at least 48dp where a row is interactive, keyboard navigation covers the rest, and any deviation is deliberate and documented.

Check

Render at roughly 360, 700, 1000, 1400, and 1800dp wide. Navigation must match each width; content must not stretch edge to edge on wide windows; primary actions must survive at compact width; margins must match the breakpoint; panes must appear and disappear without losing selection or scroll position; targets must measure at least 48×48dp or the exception must be explicit; long labels and a larger text scale must not break the layout.
