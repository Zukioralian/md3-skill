---
name: md3
description: >-
  Use when designing, implementing, reviewing, migrating, or auditing a GUI in Material Design 3, MD3, Material You, or M3 Expressive, including components, themes, dynamic color, color roles, typography, shape, layout, navigation, motion, progress, loading indicators, scroll fields, date and time pickers, carousels, switches, sliders, and accessibility in any GUI stack.
  Derive the interface from primitives, or evaluate a ready-made component library against the same rules before using it.
  Do not use for general UI work with no MD3 intent, Material Design history, or library API questions that need no design decision.
  Platform-neutral: do not assume Android or Jetpack Compose unless the project uses them.
license: MIT
metadata:
  version: "0.2.0"
---

Material Design 3

This skill teaches a method, not a catalog. It gives the alphabet of Material Design 3, the grammar combining it, and a procedure for deriving an interface from meaning in any stack. It does not provide finished components, screen templates, or code to copy. Pasting a component from memory is failure. Derivation is the yardstick, not an obligation to rebuild what already works: a ready-made library that passes evaluation against the same roles, states, and audit may be used, its gaps filled from primitives, and a fake one rejected with evidence. Success is building MD3 in an unfamiliar stack, assembling a component no library has, choosing a good library over a painted one, and explaining every visual decision by a role or scale. Correctness is the floor: a compliant interface with default type, generic geometry, and no repeated signature device is still characterless. Read references/character-and-style.md when starting a product, restyling one, or diagnosing a result that passes checks but does not feel like Material or like itself.

The boundary

Do not copy ready-made MD3 components, templates, or markup blocks from memory; assume Android, Jetpack Compose, or any single framework; adopt a component library on its name, star count, README claim, or demo screenshot without evaluating it; treat a component library theme as MD3 before that evaluation, since a palette and border radius are not a design system; or pick raw hex values, radii, font sizes, or spacing by eye.

Derive color from semantic roles, form from the shape scale, text from type roles, and spacing from the spacing scale. Assemble components from primitives: container, content, state layer, ripple, focus indicator, selection indicator, and hit target. Design states before calling a component done, and prove the result with an audit instead of declaring it MD3.

Tokens and scales are units and vocabulary, not ready-made solutions. Without them you invent radii and colors; with only them you paint purple cards. The method turns vocabulary into an interface.

Explicit user requirements, platform accessibility rules, and an existing product design system outrank this skill. When they conflict with MD3, follow the higher constraint and name the deviation. Do not redesign unrelated parts of an existing interface to prove the skill was used.

Route the task

Use the smallest path that fits. Do not run a full redesign for a one-component fix or skip the audit for a full screen. A new screen or flow takes the whole procedure. One component or state means inspecting its surroundings, then phases 2 to 9 scoped to that component and the surfaces it touches. Theme or dynamic color only means phases 1, 3, 4, and 9, checking real pairs in light and dark instead of admiring swatches. Audit or review only means inspecting first, reporting evidence and blockers, and not editing unless fixes were requested. Migration from MD2 or a library theme means inventorying what exists, mapping meaning to MD3 roles and states, and rebuilding parts whose anatomy is wrong; rounding corners and changing the palette is not migration. Choosing a ready-made component library means evaluating each candidate by references/component-libraries.md and giving a dated verdict, use as is, use and fill gaps from primitives, or reject and build from primitives, before writing screens on top of it. Design advice without code still names hierarchy, roles, states, layout, and checks rather than hiding behind taste words.

Decide the mode first

Baseline and Expressive are modes, not old and new versions of the whole UI. Baseline structure suits dense, utilitarian, frequently used, data-heavy, or error-critical interfaces. Expressive accents suit hero moments, onboarding, empty states, success, progress, the main action, and selected or pressed states. The default for a new product is calm baseline structure, with expressive only where attention must move or a state change must be seen. Character comes from one signature device on top of MD3 repeated across ordinary screens, not from a different expressive accent invented per occasion.

Expressive works by contrast. If everything is large, round, bright, and animated, nothing is accented. Never mix baseline and expressive silently in one component family. Calm structure does not excuse a replaced variant: in Expressive mode the flexible navigation bar, expanded rail, larger FAB sizes, extra-small buttons instead of assist and suggestion chips, and segmented lists replace their baseline counterparts. Deliberate legacy is named as a deviation, not passed off as current.

Read references/expressive-forms.md before designing loading, progress, shape morphing, or expressive shapes. Baseline progress and a plain spinner are valid in a baseline product; do not add expressive forms merely because the skill mentions them.

The procedure

Work through 9 phases in order. Do not pick a color before knowing the hierarchy or finish before the audit.

Phase 1: Understand the task

Inspect the existing interface, code, theme, and constraints before inventing anything. Write a short design ledger in working notes. For a small fix, three lines are enough: main action, affected surfaces and roles, and states to check. For a screen, answer who uses it and what job it does; whether it is a work tool, consumer screen, settings, list, form, dashboard, or one-off dialog; the one main action and main content; what happens on error, empty, loading, and no permission; whether it is dense or calm and used daily or rarely; whether input is touch, mouse, keyboard, or all three; whether the window is fixed, resizable, phone, or desktop; whether there is a brand or seed color and a dark theme; and what primitives the stack gives, which ready-made component libraries are candidates, and what must be assembled either way.

If the main action and main content cannot be named, colors and radii are not ready to choose. The ledger is a gate: later choices trace back to it, and changed requirements update it.

For a new product or a restyle, the ledger also holds the style table in one place: typeface with real weights and script coverage, signature device, radii, gaps, navigation durations and bounce, press feedback, card lift, and icon set. Components consume the table; they do not invent local variants. Starting calibrations and the reasoning live in references/character-and-style.md.

Phase 2: Rank the hierarchy

There is one primary action per area. Secondary actions support it, tertiary actions are rare or utilitarian, and destructive actions stand apart without masquerading as primary. Primary content is what the screen exists for; supporting content is metadata, hints, and status. Navigation answers where the user is and where they can go.

Phase 3: Build the surface tree

Draw containment before styling: the background, what lies on it, and what overlaps what. Grouping without lift uses spacing or a surface container role. A temporary surface over content uses elevation and, when modal, a scrim. A boundary the user must notice is outline; a soft divider is outline-variant or no boundary. A card is only for a self-contained, clickable, draggable, or repeated unit. Not every block is a card.

Decide layout with surfaces. Width changes structure, panes, navigation form, margins, and maximum content width; it does not merely widen a phone column. Density is a separate task-driven choice. Read references/surfaces-and-elevation.md before choosing surfaces and references/layout-and-density.md before choosing navigation or panes.

Phase 4: Derive color from roles

Never choose a hex. Choose a role and say why. Primary is scarce: the main action and active states. Container roles carry quieter accents for selected areas, tonal actions, and FAB. secondary-container marks selected navigation and filters. Tertiary is a contrasting extra accent to spend rarely. Error means error or destruction, never decoration. Every fill pairs with its matching content role, usually the corresponding on-* role. The pair is designed to hold contrast, but custom seeds, state layers, images, and translucency can break it, so measure the real pair in the audit. Surface hierarchy comes from surface container roles, not random grays or shadows. A scheme is generated from the seed by variant, tonal spot by default, content for brand fidelity, expressive only as a named style decision, never mixed by eye in HSL. Read references/color-roles.md before choosing colors.

Phase 5: Derive typography, shape, and spacing

Text gets a role first: display, headline, title, body, or label. Size follows role and density; random 15px, 17px, and 19px are not a type scale. Shape signals function: pill for actions and selection, moderate rounding for containers, large rounding for modal and expressive surfaces, and small rounding for dense utility elements. Every radius comes from the shape scale. Spacing comes from the spacing scale, mostly multiples of 8dp. Padding is inside, gap is between neighbors, and margin is outside. Groups read through proximity before borders. Typeface choice is part of the design: for a friendly expressive product start from a rounded grotesque with real weights 400 to 800, verify Cyrillic and every shipped script, and use real heavier weights for emphasized text, never synthetic bold. Read references/typography-shape-spacing.md before choosing sizes.

Phase 6: Assemble components from primitives

Any component, including one no library has, decomposes into 12 layers: a hit target of at least 48×48dp even when the visible element is smaller, with a smaller target allowed only as a named pointer-first dense desktop deviation with keyboard access to the same actions; a container with surface role, shape, outline, elevation, and clipping; content such as text role, icon, image, or value; a state layer for hover, focus, pressed, and dragged; ripple or equivalent press feedback clipped by the container shape; a selection indicator beyond color alone; a focus indicator visible without a mouse; disabled treatment with weakened container and content and no feedback; error or supporting text that explains rather than only reddens; motion that explains change; semantics covering name, role, state, and keyboard behavior; and responsive behavior for narrow windows, long text, and font scaling.

Size is derived, not remembered: content plus padding gives the container, and the container plus the 48dp minimum gives the target. Icons come from the real Material icon set on the 24dp grid, tinted by role; do not hand-draw familiar glyphs. A segmented list row is a tile: 2dp gaps, 24dp outer corners, 4dp inner corners, 16dp padding, 24dp icon, 16sp headline, and 16dp icon to text. Read references/component-derivation.md before building a component, and references/pickers-and-scroll-fields.md before building a scroll field, a date or time picker, or connected text fields. A component taken from an evaluated library is held to the same 12 layers; the library assembling them correctly is the reason it passed, and any layer it skips is a gap to fill or a reason to reject.

Phase 7: Design the states

A component is a matrix of states, not one screenshot. Account for default, hover, focus, pressed, selected, disabled, error, loading, and empty where they apply, plus dark theme, narrow window, long text, and reduced motion.

State layers are one mechanism everywhere: a translucent overlay of the content color over the container, 8% hover, 10% focus, 10% pressed, and 16% dragged. Do not invent hover colors. Press feedback combines scale to 0.985 over 110ms down and 140ms up, ripple accent near 13% from the press point, and press morph where shape supports it. Navigation leaves in 110ms with a 28dp shift and enters over 340ms from 36dp emphasized, with no per-row delays. Fast scroll may blur in proportion to velocity and direction, gone at rest and under reduced motion. Selected differs by more than color, error says what is wrong, and focus is visible from the keyboard. Read references/states-and-motion.md before implementing interaction and references/accessibility.md before settling focus, names, roles, error handling, or target size. Accessibility is part of anatomy, not a final coat.

Phase 8: Translate into the stack

Ask what the stack provides: theme tokens, ripple, focus handling, spring animation, dark theme, and dynamic color. If a ready-made component library is a candidate, evaluate it now by references/component-libraries.md, before screens depend on it: semantic roles and dynamic color rather than a theme over MD2, state layers, ripple, press morph and expressive forms where claimed, dark theme by tones, accessibility and keyboard, coverage with honest gaps, and maintenance activity. The verdict is use as is, use and fill the named gaps from primitives, or reject and build from primitives. Assemble missing primitives from surface, overlay, opacity, clipping, path, and animation. No ready widget never cancels the method, and a ready widget never replaces it.

Phase 9: Audit and prove

Finish with evidence, not adjectives. Render light and dark, narrow and wide. Check contrast of actual container and content pairs on screen. Search for hardcoded colors, radii, and sizes outside the scales. Walk the interface by keyboard only. Change the seed color; a real system survives and paint does not. Inspect grayscale; hierarchy must survive without color. Trace style table values in the result, find the signature device on an ordinary screen, render shipped scripts in real weights, and measure card lift against its parent in both themes, about 4.5 percentage points as the starting calibration. A ready-made library is audited the same way, scripts over project code and theme, contrast measured on its rendered role pairs, seed change and grayscale run on its components, not trusted from its demo.

Read references/audit.md before declaring work done. Fix blockers and re-render. If the stack cannot be rendered in the current environment, run static checks, build a state matrix from code, and state which visual checks remain unverified. Never claim a screenshot, keyboard walk, or contrast measurement that did not happen.

Decision rules

If an action is the one main action of its area, it may be filled primary. If several compete, demote the rest to tonal, outlined, or text. If an element is selected, show a container, indicator, icon fill, or weight; color alone is not selection. If a surface is temporary and overlaps content, consider elevation, scrim, and closing. If it only groups content, start with spacing and a surface container. If text is long, body role and line height matter more than container shape. If the interface is dense and professional, reduce decoration first; focus visibility and readability are not density savings, and a target below 48dp is a named pointer-first deviation, never a silent default. If a component does not exist in the stack, decompose and assemble it rather than painting the nearest similar widget. If you want a hex, name the role first. If you want a radius by eye, name the shape token and reason. If you want a hover color, use a state layer. If an error is only red, add text and, where it fits, an icon.

If loading lasts under 200ms, show nothing. From 200ms to about 5s, use a loading indicator. Longer, use a progress indicator. Known percentage means determinate; unknown means indeterminate. If a progress bar is expressive, the active part is the wave and the track stays a calm straight line; a wavy track is decoration, not MD3.

If the stack has native MD3 primitives, use them as primitives and still derive hierarchy, roles, states, and layout. If a ready-made library passes evaluation, use it and still derive hierarchy, surfaces, mode, and composition; correct components do not prevent card soup or competing filled buttons. If it passes with named gaps, fill exactly those gaps from primitives in the same roles and scales, and do not mix in a second library with a rival role system. If it is an MD2 base with a theme, presets instead of semantic tokens, sealed theming, or broken states and accessibility, reject it as an MD3 foundation and build from primitives, however popular it is. If the user explicitly requires a component library, follow that requirement, evaluate it anyway, apply the method to composition and theming, fill or name its gaps, and do not claim the library theme alone is the design. If an icon has no label, give it an accessible name and, with a pointer, a tooltip. Use the real Material icon set on the 24dp grid and tint by role; filled icons mark active states, not decoration, and familiar glyphs are not redrawn by hand. If content is data, charts, or imagery, MD3 governs surfaces, labels, selection, and feedback around it; it does not license recoloring data into the seed palette or hiding values behind expressive shapes.

Self-interrogation

Before implementing, identify the main action and content; which surfaces lie on which and why; which color roles are used and what each means; every text role; chosen shape and spacing tokens; required states for every interactive element; keyboard operation; dark theme, narrow width, and long text behavior; what is assembled from primitives versus provided by the stack; if a library is used, its dated verdict and the evidence and gap list behind it; the style table and one signature device; and where fake or characterless MD3 is most likely.

Before finishing, check for hardcoded colors, radii, or sizes outside the scales; primary spread across the screen; matching content roles for every fill; designed hover, focus, pressed, disabled, selected, and error states; visible focus and sufficient contrast; a dark theme built as a role scheme rather than inversion; empty, loading, and error states; and an explanation for every visual decision by role rather than taste. If these cannot be answered, return to the procedure instead of decorating further.

Anti-patterns

Recognize these 12 failures by name. Purple paint MD3 treats purple as Material, although color is a role system, not paint. Card soup puts every block in a white card with shadow instead of grouping by spacing and surface roles. Radius by eye uses 10, 14, and 18dp with no scale. Hex instead of role dies under seed or theme change. A hand-invented hover color ignores state layers. Selection only by color lacks a second signal. Dark theme by inversion lacks its own role tones. A mobile layout stretched to desktop fails to change panes, rail, and max width with width. A component screenshot without states is one matrix cell. A library theme renamed MD3 is only palette plus radius, and a library adopted by star count or demo screenshot is the same failure with better marketing. Expressive decoration without baseline discipline puts wave, blob, and bounce everywhere, leaving accent nowhere. Correct but characterless passes roles and scales with default type, generic geometry, instant navigation, hand-drawn icons, and no signature device repeated on ordinary screens. Read references/anti-patterns.md when a result looks MD3 but feels wrong.

References

Read a reference when its phase arrives, not all at once.

| File | Read it when |
|---|---|
| `references/character-and-style.md` | Product character, style table, signature device, press and navigation budgets |
| `references/layout-and-density.md` | Breakpoints, panes, navigation form, density |
| `references/surfaces-and-elevation.md` | Deciding containment, cards, shadows, scrims |
| `references/color-roles.md` | Choosing any color, theme, or dynamic color |
| `references/typography-shape-spacing.md` | Choosing text sizes, radii, padding, gaps |
| `references/component-derivation.md` | Building any component from primitives, switch, slider, and carousel anatomy |
| `references/pickers-and-scroll-fields.md` | Scroll fields, date and time pickers, connected text fields |
| `references/currency-and-versions.md` | Version baseline, replaced baseline variants, re-checking dated values |
| `references/component-libraries.md` | Evaluating a ready-made component library before using it |
| `references/states-and-motion.md` | Implementing hover, focus, pressed, ripple, animation |
| `references/expressive-forms.md` | Loading, wavy progress, shape morphing, expressive shapes |
| `references/accessibility.md` | Contrast, keyboard, semantics, reduced motion |
| `references/anti-patterns.md` | Diagnosing fake MD3 before or during the audit |
| `references/audit.md` | Final check before declaring done |

Checking scripts live in scripts/. They verify and never generate the interface. Run scripts/audit_tokens.py on changed source; scripts/audit_scales.py --mode baseline or --mode expressive, matching the chosen mode, when sizes were touched; and scripts/audit_contrast.py with a manifest of real light and dark role pairs. When a scheme must be derived from a seed and the stack has no material-color-utilities, scripts/generate_scheme.py computes HCT palettes and role tones for tonal-spot, expressive, and neutral variants, and its manifest output feeds the contrast audit; generating a scheme is arithmetic, not interface generation, and the audit still decides. A script pass is evidence for one category, not a finished audit.
