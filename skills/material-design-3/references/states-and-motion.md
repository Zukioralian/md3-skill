States and motion

Principle
A component that only looks right at rest is unfinished. It will be hovered, focused from the keyboard, pressed, dragged, selected, disabled, and put into error. Each state needs a designed answer from one mechanism, not hand-picked colors.
State feedback is a translucent layer of the content color over the container. Never invent a hover color. The text and icon color at a fixed opacity works on every role, in both themes, with any seed color. Hand-picked hover hex values drift out of sync with the theme.
Motion needs the same discipline. Name what changes before animating. Position, size, shape, and rotation are spatial and may overshoot slightly. Color and opacity are effects, have no inertia, and must not bounce. Animating everything with one transition and one easing curve causes most bad Material motion.

Questions before designing states
Which states can this element actually enter? Not every element hovers, drags, or selects. What is the content color, and therefore the state layer color? Can the user reach it from the keyboard, and what will they see? If selected, what besides color says so? If disabled, should it remain visible? If it can fail, where does the error text live? What changes during interaction, geometry, color, or both? What happens under reduced motion?

State layers
The state layer is an overlay of the content color on the container, clipped to the container shape.

| State | Opacity |
|---|---:|
| Hover | 8% |
| Focused | 10% |
| Pressed | 10% |
| Dragged | 16% |

The layer color is the same on- role as the text and icon. On primary it comes from on-primary. On secondary-container it comes from on-secondary-container. On a transparent text button it comes from the label color, usually primary.
Only 1 state layer dominates at a time. Hover, focus, and press can coincide, but stacking overlays makes a muddy patch matching no state. Show the strongest layer and let the focus ring carry focus separately.
If you are about to pick a hover color by eye, stop. The layer opacity is the design. If hover and selected look the same, the design is wrong: hover is temporary and weak, selected is persistent and needs a stronger, different signal. If the layer makes text unreadable, the container and content roles are probably mismatched; fix the roles, not the opacity. Dragged has the highest layer opacity and usually also raises elevation. The specification still treats it as lower emphasis; feedback comes from elevation and movement as much as from the layer, so the layer alone is not enough for an object being carried.

Ripple
Ripple is press feedback, not decoration. It answers whether the press landed, and where. It starts at the press point, not the center. It expands as a circle whose final radius is the distance from the press point to the farthest container corner, so it eventually covers the surface. Its color is the content color, or the accent role where the style table calls for an accent ripple, at about 13% opacity for characterful press feedback; the pressed state layer itself remains 10%. Ordinary containers clip it to their shape; spilling past rounded corners looks broken. When the press ends it fades out rather than vanishing in one frame.
For small controls such as checkbox, radio, and switch, ripple is unbounded: the circle grows past the visible glyph but stays inside the 48dp target. Disabled elements and non-interactive cards show no ripple. A clickable card ripples across its whole surface. A fixed-size circle fading in from the center is a generic press animation, not a ripple.

Focus
Keyboard focus needs more than a faint background change. The focused layer at 10% is part of the answer, but alone it is easy to miss on busy surfaces. Add a visible ring-like indicator around or just inside the container edge, with at least 3:1 contrast against neighboring colors. Exactly one element is focused at a time. Focus order matches visual and logical order. Disabled elements never receive focus. Removing the platform focus outline without replacing it is an automatic failure; no design is clean enough to justify invisible focus. Test by putting the mouse away and walking the interface with the keyboard. Losing track of position means focus is under-designed.

Selected
Selection is persistent and must survive more than a glance. Color alone fails for some users, in grayscale, and under strong sunlight. Give it a second signal: a pill indicator behind the navigation icon, a checkmark in a segmented button or filter chip, a filled icon where unselected is outlined, a bolder label, a shape change in expressive toggles, thumb position plus an icon in a switch, or the check itself in a checkbox. If removing all color makes selection unreadable, it is under-designed.

Disabled
Disabled is not the component at 50% opacity. That fades container and content together and makes both unreadable in the wrong way. The Material construction is on-surface at 12% opacity for the container and on-surface at 38% opacity for the content, with no hover, focus, pressed state, or ripple. It is not focusable, pressable, or draggable.
Disabled content need not meet normal contrast requirements, but unavailability must still read clearly. Some elements should not be shown disabled at all: a floating action button whose action is unavailable disappears, because a gray FAB only invites pointless taps. Also ask whether disabled is right. If the user cannot tell why an action is unavailable, an enabled control that explains itself on use, or a short nearby hint, often serves better than a silent gray button.

Error
Error is semantic, not a red outline. For an input field derive the whole set: label or supporting text in the error role, indicator or outline in the error role, supporting text explaining what is wrong and how to fix it, an error icon where it helps scanning, the entered value kept readable, and a programmatic link between error text and field so assistive technology announces them together. Color-only error fails users who cannot see that color, and fails everyone when it does not say what to do next.

Motion, spatial and effects
Classify every animation before choosing its curve.

| Type | What changes | Overshoot |
|---|---|---|
| Spatial | Position, size, shape, rotation | Allowed, often desirable |
| Effects | Color, opacity | Never |

Shape morphing is spatial, so a spring with slight overshoot fits. A state layer fading in is effects, so it eases plainly and stops. Ripple expansion is spatial feedback, but its color does not bounce. Progress value moving is spatial. Wavy progress phase is continuous motion, not a spring retriggered every frame.
If it moves, grows, or changes shape, think spring. If it only changes color or transparency, use plain easing and no overshoot. Entry is usually longer and more expressive than exit; things arrive with intent and leave quickly. Bigger areas move slower than small ones: a switch thumb is fast, a full-screen transition is slow. Animations must be interruptible, so pressing again mid-animation redirects motion instead of waiting or breaking it. Motion preserves spatial relationships; the user can say where an element came from and where it went.

Springs, durations, easing
M3 Expressive motion is spring-based. The expressive scheme has noticeable overshoot and is recommended for key interactions; the standard scheme is calmer for utility motion. Within each scheme, spatial and effects tokens come in fast, default, and slow speeds. Fast covers small components such as switches and buttons. Default covers surfaces partly covering the screen, such as sheets and rails. Slow covers full-screen transitions.
Where springs are unavailable, use the legacy easing and duration pairs.

| Easing | Duration | Use |
|---|---:|---|
| Emphasized | 500ms | Element starts and ends on screen |
| Emphasized decelerate | 400ms | Entering the screen |
| Emphasized accelerate | 200ms | Leaving the screen |
| Standard | 300ms | Small utility transitions |
| Standard decelerate | 250ms | Entering |
| Standard accelerate | 200ms | Leaving |

Linear easing is almost never right for interface motion. It reads as mechanical because nothing physical moves that way.

Press feedback combines signals. Scale the pressed element to 0.985 over 110ms down and back over 140ms up, run the ripple from the press point at about 13% accent opacity, and add press morph where the shape supports it. Scale alone is generic, morph alone can be too subtle on a tile, and ripple alone says where the press landed without the object yielding. Together they read as one physical press. Hit area, layout, and neighbors do not move, and release or cancellation returns the element cleanly.

Navigation motion has a budget: the outgoing screen leaves in 110ms with a 28dp shift, and the incoming screen enters over 340ms from a 36dp shift on emphasized easing or the equivalent spatial spring. Direction follows navigation meaning and reverses on back. Do not stagger rows with per-row delays during navigation; the screen arrives as one object. Fast scrolling may add motion blur proportional to velocity and aligned with direction, decaying as velocity falls and gone at rest. Blur is a speed cue, never a permanent texture over text.

Reduced motion
When the user asks the system for less motion, obey. Reduced motion removes decoration, not meaning. Overshoot and bounce go away. Scroll motion blur goes away, navigation shifts shrink to short fades or instant changes, and shape morphing stops or slows to a plain transition. Wavy progress flattens or holds still. Loading indicators become static shapes or slow, gentle rotation. Enter and exit become short fades or instant changes. Meaning survives: loading still has a label, selection still has its indicator, errors still have text. If removing motion removes information, the information was in the wrong place.

Common mistakes
Separate hex values for hover, focus, and pressed; selected indistinguishable from hover; focus outline removed and replaced by nothing; disabled as whole-component opacity; ripple from the center at a fixed size; ripple spilling outside rounded corners; error as a red border with no explanation; everything animated with one duration and one curve; opacity and color springing with overshoot; linear easing on spatial movement; long animations on micro-interactions; no reduced-motion behavior; a content app with correct colors and shapes but no motion at all, screens swapping instantly, sheets and dialogs appearing without transition, selection and theme changes jumping, which reads as a static mockup where Material is not felt, since motion is part of the system and not decoration added later; press feedback as scale alone, ripple alone, or morph alone; per-row entrance delays on navigation; scroll blur visible at rest or used as decoration.

Bad and good reasoning
Bad: the button looks right, hover will be a slightly darker purple picked by eye. Good: the container is primary, the content is on-primary, so the state layer is on-primary at 8% for hover and 10% for pressed, working in both themes because roles carry it.
Bad: the focus outline clashed, so it was removed and the background change should suffice. Good: focus gets the 10% layer plus a ring with real contrast, verified by walking the screen with the keyboard without losing place.
Bad: the selected tab is purple and the rest are gray, which is clear enough. Good: selected gets the pill indicator, filled icon, and bolder label, so it can be identified in grayscale.
Bad: the dialog spring makes scale, opacity, and color bounce together. Good: scale and movement spring because they are spatial; scrim and dialog opacity fade plainly because they are effects; nothing colored overshoots.

Verification
Walk the interface with the keyboard only: focus is always visible, order is logical, nothing traps you. Check grayscale: selected, focused, pressed, and error remain distinguishable. Check every interactive element against the state matrix: resting, hover, focused, pressed, dragged where relevant, selected where relevant, disabled, error where relevant. Confirm state layer opacities are 8, 10, 10, and 16 percent, and disabled is 12 and 38. Press components at their corners: ripple starts at the press point and stays inside the shape. Interrupt animations halfway: nothing jumps, sticks, or ends in the wrong state. Turn on reduced motion: the interface still explains itself. Switch themes and seed colors: state feedback still reads correctly because it came from roles, not picked colors. Press and hold: scale reaches 0.985 in about 110ms, ripple accent and press morph agree, and release returns in about 140ms. Navigate forward and back against the 110ms exit and 340ms enter budget with no per-row delays. Scroll fast and stop: blur follows velocity and direction, then disappears at rest.
