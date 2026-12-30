Expressive forms

Principle
Baseline Material 3 gives rounded rectangles from a shape scale. M3 Expressive adds forms that change: a loading indicator morphs through shapes, a button corner tightens when pressed and springs back on release, progress runs as a wave or snake instead of a straight line, and a selected group item changes silhouette, not just color.
Models often miss this and produce static rectangles with a 16dp radius everywhere. Expressive forms give the system character, and restraint matters most there. They work by contrast with calm surroundings; if every card is a blob, every button morphs, and every divider waves, nothing stands out. Keep calm baseline structure and use expressive accents for hero moments, loading, progress, the main action, selected and pressed states, empty states, and success. Not tables, forms, or every list row.

Character comes from one signature device on top of MD3, repeated across ordinary screens, settings, lists, empty states, and errors, instead of a different expressive accent invented by occasion. Name the device in the style table in character-and-style.md. If it appears only in onboarding or a hero, it is a campaign graphic; if every element performs it at full strength, it stops being a signature and becomes noise.

Questions before using an expressive form
What does the form communicate: identity, state, progress, or nothing? If a plain rounded rectangle replaces it, does meaning disappear? How often will the user see it, given that expressive motion on a screen used 50 times a day becomes noise? Is the element big enough for the form to read, since a wave in a tiny button is invisible mush? Does meaning survive reduced motion? Is the rest of the screen calm enough for the accent to register?

Baseline or expressive
Baseline and expressive are not old and new versions of the whole interface. Expressive extends the same system with bolder shapes, larger sizes, emphasized typography, and spring motion. Choose per product, then distribute accents per screen.
Calm structure is not a licence to keep a replaced variant. Once Expressive is the chosen mode, a superseded baseline variant is legacy, not a quieter option: baseline navigation bar gives way to the flexible navigation bar, navigation drawer to the expanded navigation rail, baseline navigation rail to the collapsed or expanded rail, small FAB and baseline extended FAB to the larger FAB sizes, assist and suggestion chips to extra-small buttons, baseline lists to segmented lists, and divided search to contained search. Some baseline variants, such as the baseline menu and baseline text fields, remain available; available is not the same as current. Name deliberate legacy as a deviation.
Baseline fits dense, utilitarian, frequently used, data-heavy, and error-critical interfaces. Small elements and repeated operations stay baseline; morphing on every settings row would be exhausting. Expressive fits onboarding, empty states, success, progress and loading, the primary action, selected and pressed feedback, and friendly or creative products.
Mixing by accident fails: a square baseline menu, blob cards, wavy progress, huge buttons, and a plain spinner on one screen read as five products. One process and one component family keep one configuration across the product.

Shape library
The Material shape library holds 35 shapes: circle, square, slanted, arch, fan, arrow, semicircle, oval, pill, triangle, diamond, clamshell, pentagon, gem, sunny, very sunny, cookie with 4, 6, 7, 9, and 12 sides, ghostish, clover with 4 and 8 leaves, burst, soft burst, boom, soft boom, flower, puffy, puffy diamond, pixel circle, pixel triangle, bun, and heart.
These are not pictures. Each is a rounded polygon, a closed contour of cubic Bezier segments whose vertices carry radius and smoothing. That construction allows smooth morphing between any two shapes by interpolating the contour, not crossfading.
Library shapes belong in the loading indicator, avatar and profile crops, hero visuals and empty states, badges and decorative seats behind icons, selected toggles and FAB menus, celebratory moments, and image containers where shape carries brand identity. They do not belong on every card or button, in data tables or input forms, in navigation without a reason, or around text inside a complex contour that fights readability.

Shape morphing
Morphing shows change: pressed becomes more square, selected changes silhouette, the active group item grows and reshapes, loading cycles through forms to show work continuing.
Start and end shapes must be related by meaning. A pill tightening into a rounded rectangle on press says pressed; a random jump from heart to triangle says nothing. Interpolate the contour continuously. Crossfading opacity between two images looks like pictures dissolving, not one object changing. Normalize both shapes to the same size and center first. Contours are cubic Bezier chains; where segment counts differ, subdivide long segments and match features, convex corner to convex corner and flat edge to flat edge, so control points correspond. A spring drives morph progress, which may briefly overshoot past the target before settling. Clamping progress to a hard 0 to 1 with linear easing makes mechanical shape swapping. Rotation is a separate transform over the morph. Morphing must not change hit area or push neighboring content; the object changes inside its own space.

Wavy progress
In M3 Expressive, linear progress can run as a wave. The active indicator is a sine wave traveling along the track. It is the most recognizable expressive element and the easiest to get wrong.
Anatomy prevents the common mistake of making everything wavy. The track stays a calm straight line with round caps in secondary-container. The active indicator is the wave in primary. A gap of about 4dp separates the active indicator from the track ahead. A stop indicator, a 4dp dot at the track end, appears when track contrast against the surroundings falls below 3:1. If both lines wave, it is a decorative snake, not progress.

| Parameter | Determinate | Indeterminate |
|---|---:|---:|
| Wavelength | 40dp | 20dp |
| Amplitude | 0 at progress up to 10% and from 95%, otherwise 1 | 1 |
| Wave speed | One wavelength per second | One wavelength per second |
| Stroke | 4dp | 4dp |
| Track gap | About 4dp | About 4dp |

Amplitude is normalized from 0 to 1: 0 is straight, 1 is maximum wave height inside the container. Determinate waves flatten at both ends deliberately. Below 10% the active segment is too short to hold a wave and reads as a short line. Above 95% it settles flat so completion looks stable.
Derive the wave from parameters: position along the track, wavelength, speed, time, phase, physical amplitude, and stroke width. The center line follows a sine, with height varying by position minus speed times time, over wavelength, plus phase. Physical amplitude is amplitude times container height minus stroke, divided by two, so the wave never clips against its container. The stroke has round caps. Clip the active path to current progress length. Phase moves continuously; restarting on every progress update makes it jump. Progress value animates as spatial motion on a spring, not linear stepping. In indeterminate mode the segment grows, shrinks, and travels while wave phase continues inside it. In right-to-left layouts progress direction and phase mirror together. Reserve container height before the wave appears so layout does not jump. Under reduced motion the wave flattens or holds still; flat progress is always a valid fallback.
Circular progress uses the same idea around a circle. Wavelength is about 15dp, the number of waves around the circumference rounds to a whole number so the wave closes without a seam, and actual wavelength adjusts slightly to fit. Determinate amplitude flattens near 0% and 100%, as in linear progress.
Use the wave when product tone is expressive, the indicator is wide and tall enough to read, and loading is a noticeable part of the scenario. Flat progress stays correct for dense utility interfaces, small buttons, and anywhere the wave would be invisible.

Morphing loading indicator
For short waits, the expressive answer is a filled shape morphing through a fixed sequence with spring overshoot and rotation, not a spinning arc.
The container is 48 by 48dp and the active shape is 38dp inside it. The ratio holds when scaled from 24 to 240dp. The uncontained variant is primary with no background. The contained variant places a primary-container circle behind an on-primary-container shape; use it over content where the bare shape lacks contrast. Pull-to-refresh uses the contained form.
The indeterminate sequence is seven shapes: soft burst, cookie 9-sided, pentagon, pill, sunny, cookie 4-sided, oval, then back to soft burst. Alternating complex and simple contours makes rhythm rather than jitter. Do not invent a random blob order; the alternation is the design.
Treat the reference timing and physics as behaviour to reproduce, not a promise that every stack ships it.

| Parameter | Value |
|---|---:|
| Morph interval | 650ms |
| Spring damping ratio | 0.6 |
| Spring stiffness | 200 |
| Overshoot | About 9.5% |
| Rotation per morph | Plus 90 degrees |
| Global rotation | 360 degrees over 4666ms |

The underdamped spring lets morph progress run past the target shape to about 1.095 and settle back. That overshoot is the organic feel; a linear crossfade loses it. The determinate variant does not cycle seven shapes. It morphs from circle to soft burst as progress goes from 0 to 1, rotating about minus 180 degrees across the range, so shape expresses completion.
Under reduced motion, morphing stops or slows drastically, overshoot disappears, a static shape or slow rotation remains, and text still announces the wait to assistive technology. The indicator is never the only carrier of information.

Press morph
Expressive buttons and toggles change shape when pressed. Button heights run extra-small 32dp, small 40dp, medium 56dp, large 96dp, and extra-large 136dp. A round button rests as a full pill. Pressed, corner radius tightens to 8dp at extra-small and small, 12dp at medium, and 16dp at large and extra-large; the same pressed radii apply to icon buttons. A square button rests at 12dp for extra-small and small, 16dp for medium, or 28dp for large and extra-large, and tightens to the same pressed values. On release a spring returns the resting shape.
This is not scaling the whole button as the only feedback. Corner radius morphs so the label does not jump and layout does not shift, and characterful press feedback combines that morph with a small scale to 0.985, 110ms down and 140ms up, plus ripple accent near 13% from the press point. Scale alone is the generic shortcut; the combination is the physical press.
Selection morphs too. Unselected round can become selected square, or the reverse. A toggle icon button changes container shape with icon fill. A navigation indicator grows from the center into its pill. Shape is the second signal of selection, beside color and icon.

Button groups
Two group kinds behave differently, and mixing their behaviour is a common error.
A standard button group is separate round or square buttons in a row. Pressing one expands it by about 15% while neighbours compress, so total width holds. Inner padding between buttons is 18dp at extra-small, 12dp at small, and 8dp at medium and above.
A connected button group reads as one object with segments, not separate cards. Segments sit with a 2dp gap. In a round group outer corners are full; inner corners are 4dp at extra-small, 8dp at small and medium, 16dp at large, and 20dp at extra-large. A square group uses those same values on its outer corners. The selected segment becomes a pill. Width change is not the default; selection and press change shape, and expansion is opt-in. Layout size stays constant through press and selection.
Segmented lists follow connected logic. Rows are tiles 2dp apart; the group takes 24dp outer corners and 4dp inner corners, and a standalone or selected row takes 24dp on all corners. Padding is 16dp, the leading icon is 24dp, the headline is 16sp, and icon to text spacing is 16dp. Baseline lists are no longer recommended in Expressive. Shape and spacing replace dividers.
Split buttons are the two-part version: a main action segment and trailing menu segment, visually joined, with separate hit areas and labels. The trailing part is a toggle; pressed, its corners morph; open, it can become full; the chevron rotates.

Choosing the right indicator
Loading feedback depends on time and knowledge, not which indicator looks fun.

| Situation | Answer |
|---|---|
| Wait under about 200ms | Nothing. An indicator would only flicker |
| Short wait, roughly 200ms to 5s | Loading indicator |
| Long process, over about 5s | Progress indicator |
| Percentage known | Determinate progress |
| Percentage unknown | Indeterminate |
| Percentage becomes known mid-process | Switch from indeterminate to determinate |

Use one indicator per group, where content will appear or where the user waits. A spinner on every loading row is noise. Fake percentages are worse than honest indeterminate motion. A morphing loading indicator on a minute-long download withholds information the user deserves.

Common mistakes
Wavy track as well as wavy active indicator; amplitude chosen by eye and clipping; determinate wave still wobbling at 99%; phase restarting on every update; loading as a rotating arc; morph replaced by opacity crossfade; linear easing with progress clamped hard at the target; press feedback as whole-button scale alone, or morph alone where the tile barely changes; a different expressive accent per screen instead of one signature device repeated; expressive shapes on every card and button; blob forms in dense data interfaces; baseline and expressive mixed by accident; several indicators for one loading group; loading shown for sub-200ms operations; no reduced-motion fallback for wave or morph; petal shapes drawn as sharp stars with many small teeth and deep valleys instead of broad rounded lobes with shallow valleys, where soft burst and sunny turn into suns with rays; the opposite overcorrection, valleys so shallow that petal shapes read as plain circles and ovals and the sequence loses its rhythm; morph timed so fast that each shape is gone before it can be read; a dwell pause inserted between morphs, especially with global rotation stopped, which reads as the indicator freezing rather than resting, where the reference cycle is continuous morph plus continuous rotation and readability comes from the correct spring, not from stopping; intermediate morph frames turning square or rectangular because shapes use different constructions, a superellipse pill with flat sides, or a polygon with straight edges, instead of one rounded construction interpolated and smoothed through overshoot.

Bad and good reasoning
Bad: progress made expressive with two wavy gradient lines. Good: track straight in secondary-container, active wave at wavelength 40dp and one wavelength per second, flattening below 10% and above 95%, with a 4dp gap and stop dot if track contrast is weak.
Bad: a rotating circle arc called the Material spinner. Good: a short wait gets a morphing loading indicator, seven shapes in sequence, 650ms per morph, spring overshoot, quarter turn each step, slow global rotation, contained over content.
Bad: dead-feeling buttons scaled to 0.97 on press with nothing else. Good: scale settles at 0.985 in 110ms, ripple accent spreads from the press point, radius tightens from full to about 8dp, and release returns over 140ms while the label and layout stay put.
Bad: expressive interpreted as cookie cards, heart badges, and wavy dividers everywhere. Good: a dense settings list keeps baseline structure, with expressive loading and selected states where they signal something.

Verification
Watch the wave at 5%, 50%, and 98% progress: flat at the ends, full wave in the middle, phase never jumps. Confirm only the active indicator waves, the track is straight, and gap and stop dot are present. Watch a full loading cycle: seven shapes, rhythm rather than jitter, visible overshoot, accumulating rotation. Inspect intermediate morph frames, including overshoot past the target, for square or rectangular silhouettes and for petal shapes turning into sharp many-toothed stars. Press and hold buttons: radius tightens, label does not move, release springs back. In a standard group, one segment expands, neighbours compress, and total width holds; in a connected group, shape and selection change without assuming width change. Remove color mentally: selection and progress still read through shape and position. Turn on reduced motion: wave flattens, morph calms, meaning survives. Check timing against the wait: nothing under 200ms, loading indicator for short waits, progress for long ones, determinate when percentage is known. Scan expressive density: accents stand out because surroundings are calm. Name the one signature device and find it repeated on an ordinary screen.
