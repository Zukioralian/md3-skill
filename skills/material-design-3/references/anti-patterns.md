Anti-patterns: fake MD3

How to use this list

Each anti-pattern has a name, a sign, the reason it is wrong, and the reasoning that replaces it. Names matter: an agent that can say "this is card soup" stops and fixes it, while a vague feeling that something looks off usually adds decoration.

Purple paint

Sign: the interface reads as MD3 only because it is purple, with headings, icons, buttons, selected items, and links in the same accent. MD3 color is a role system with a hierarchy of emphasis; primary is a scarce signal for the main action and active states. Spread everywhere it signals nothing, and a seed change collapses the design because the purple was the design. Replace it with one main filled action per area, container roles for softer emphasis, on-surface for ordinary text, and on-surface-variant for secondary text and icons. If removing the accent destroys the hierarchy, the hierarchy was never built.

Card soup

Sign: every block sits in a rounded card with a shadow, cards nest inside cards, and each list row is its own card. A card means a self-contained object the user can act on as a unit; when everything is a card, nothing is, scanning slows, and real objects stop standing out. Group by spacing, alignment, typography, and surface container roles first. Use a card for a distinct, repeatable, often interactive unit. A list row with a title and a chevron is a list item, not a card.

Hex instead of role

Sign: raw color values scattered through components, hover colors picked by hand, a seed lightened or darkened in HSL to invent a variant. Hardcoded colors break dynamic color, dark theme, and contrast settings at once; hand-picked pairs lose the contrast guarantee role pairs carry; HSL manipulation does not produce MD3 tonal relationships. Name the role before touching color. Every fill gets its matching on-* role. Hover, focus, and pressed come from state layers over the container, not new colors. Schemes come from HCT-based generation, whole, not from lightening a hex.

Radius by eye

Sign: corner radii of 10, 14, 18, and 22dp with no pattern, or everything rounded the same, or each component rounded differently for no stated reason. Shape separates actions from containers, containers from modal surfaces, and selected from unselected; random radii erase that signal. Use the shape scale: 0, 4, 8, 12, 16, 28, and full in baseline, with 20, 32, and 48 added in Expressive. Choose by size, function, and state. Nested containers take a smaller radius than their parent, roughly outer radius minus padding.

Shadow instead of surface hierarchy

Sign: every container casts a shadow, hover lifts everything, and menus, cards, buttons, and dialogs float at similar heights. Elevation means physical separation and overlap; when shadow means everything, z-order becomes unreadable. MD3 separates surfaces tonally first. Use surface container levels for grouping and containment, and shadow for surfaces that genuinely overlap or move over content: menus, dialogs, sheets, a dragged element. Resting elevation stays at level +3 or below; +4 and +5 belong to interaction states.

Dark theme by inversion

Sign: dark mode is the light theme flipped, with a black background, white cards, the same accents, and muddy secondary text. Dark theme is a different assignment of tones to the same roles: light containers become dark, their content roles become light, and surface levels compress differently. Inversion preserves none of that and usually breaks contrast both ways. Rebuild the scheme by role, check container and on-*-container pairs swapped correctly, confirm surface hierarchy still separates, and keep error and primary distinct and readable.

Mobile layout stretched to desktop

Sign: a bottom navigation bar across a 1600dp window, one narrow content column with empty sides, or text lines running the full width. Width changes structure, not just scale; a stretched phone layout wastes space that could hold a second pane, persistent navigation, or visible supporting content. Lay out by breakpoint: collapsed or expanded rail instead of a bottom bar at expanded width, with a navigation drawer there as baseline legacy rather than the Expressive answer; panes where content supports them; a maximum text width; margins that follow the breakpoint.

A theme renamed MD3

Sign: an MD2 library, a MUI theme, or a Bootstrap skin with MD3 colors and larger border radii presented as Material Design 3. MD3 is not a palette; without surface container roles, state layers, the type scale, component anatomy, and navigation patterns, the result is an older system in new paint, and calling it MD3 misleads the next maintainer. Be honest about the base, then build the missing pieces from primitives. If the library cannot express a role or state, build that part by hand and say which parts are hand-built. The opposite failure is rebuilding a library that already passes: derivation is the yardstick for judging ready-made components, not a duty to redo correct work. Evaluate first, by component-libraries.md, then use, fill gaps, or reject with evidence.

More named failures

Selected only by color: the chosen item is just tinted. Add an indicator, filled icon, checkmark, or weight change, and expose the state. Error only by red: a red border with no message. Add supporting text that says what is wrong and how to fix it. Hover color invented by hand: a separate hex for hover. Use a state layer, content color at 8% over the container. Focus only by tint: keyboard focus as a faint background shift. Add a visible ring-like indicator. Disabled by overall opacity: the whole component faded to half. Container and content have separate treatments, and disabled takes no focus or feedback. Ripple from the center: a fixed circle growing from the middle regardless of press point, or spilling past the corners. Ripple starts at the press point and is clipped by the container shape. Several main actions: three filled buttons competing on one screen. One is main; the rest step down to tonal, outlined, or text. FAB as decoration: a floating button that is not the screen's most frequent action, or several of them. A FAB is one action, or it is not there. Expressive everywhere: blob shapes on every card, wavy progress in a dense table, bounce on every transition. Expressive works by contrast with a calm baseline. Wave on both lines: wavy active indicator and wavy track. The track stays straight; only the active part waves. Morph replaced by crossfade: two shape images fading into each other. A morph interpolates one contour into another; a crossfade looks like a slideshow. Glass and glow instead of tonal surfaces: blur, gradients, and glow standing in for surface hierarchy. MD3 surfaces are tonal and mostly opaque. Icons from several families: outlined, filled, sharp, and emoji mixed at random sizes, or familiar glyphs redrawn by hand. Use the real Material icon set on the 24dp grid, tinted by role, with filled reserved for active states. Correct but characterless: roles, scales, and states pass, yet default type, generic geometry, instant navigation, and occasional expressive decoration leave no product identity. Record a style table and repeat one signature device on ordinary screens. Placeholder as label: the only label vanishes when typing starts. Labels persist; placeholders hint at format. Snackbar as a toast with buttons: several actions, auto-dismiss while an action waits. One action at most, and it stays until the user can reach it. Dialog as a small page: a long form with many actions in a modal and no focus management. Dialogs are short, focused, and return focus when they close.

Three tests that expose fake MD3

Change the seed and the theme: a real system survives a new seed color, light and dark, and a contrast change; paint falls apart. Remove the color: in a grayscale render, hierarchy, selection, and error should still read through surface levels, typography, spacing, shape, and indicators. Use the keyboard: tab through everything; focus order, visible focus, Escape, and arrow navigation either exist or they do not. Screenshots hide this, keyboards do not.
