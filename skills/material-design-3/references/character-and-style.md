Character and style

Principle
Correctness is the floor, not the finished design. Roles, scales, states, and audit make an interface MD3; character makes it this product rather than any compliant template. Character is not decoration added after correctness. It is a small set of repeated decisions about typeface, geometry, press feedback, motion timing, tonal lift, icons, and one signature device, recorded once and reused everywhere.

Choose one signature device on top of MD3 and repeat it across the product instead of scattering expressive accents by occasion. It may be a shape treatment, a motion rhythm, a container geometry, a loading form, or another recognizable behavior, but it must survive ordinary screens, settings, lists, empty states, and errors. If the device appears only in onboarding or a hero, it is a campaign graphic, not character. Restraint still applies: the signature repeats, everything else stays calm enough for it to read.

The style table
Record the product style in one place before building screens. Components consume these decisions; they do not invent local variants. The values below are a starting calibration from a live expressive product, not a claim that every MD3 product must copy them. Change a value deliberately in the table, then let the whole product follow.

| Decision | Starting calibration | Rule |
|---|---|---|
| Typeface | Rounded grotesque, real weights 400 to 800 | Check every script the product ships, including Cyrillic, in every used weight |
| Signature device | One named device | Repeat it on ordinary screens, not only in expressive moments |
| Segmented list radius | Outer corners 24dp, inner corners 4dp | First and last rows open the group; rows between them stay nearly joined |
| Segmented list gap | 2dp | The gap separates tiles without turning the group into separate cards |
| Navigation motion | Exit 110ms and 28dp shift; enter 340ms and 36dp shift, emphasized | Leaving is quick and short; arriving carries the character |
| Bounce | Named spatial spring and overshoot; effects overshoot 0 | Position, size, and shape may overshoot; color and opacity never do |
| Press feedback | Scale 0.985, 110ms down and 140ms up; ripple accent about 13%; press morph where shape supports it | The three signals land together and release together |
| Card lift | About 4.5 percentage points of tonal separation from the page | Measure the rendered container against its parent in light and dark themes |
| Icons | Real Material icon set on the 24dp grid, tinted by role | Do not hand-draw glyphs to approximate a set that already exists |

Typeface as design
The type scale ranks text; the typeface gives that ranking a voice. For a friendly expressive product, start from a rounded grotesque with real weights from 400 through 800, so regular, medium, semibold, bold, and extra-bold emphasis are drawn forms rather than browser or toolkit synthesis. Verify Cyrillic and every other shipped script at the actual weights and sizes used, including tabular figures if data needs them. A missing script silently falls back to another family and the product changes character mid-sentence. Emphasized type uses the real heavier weight. Synthetic bold thickens stems unevenly, closes counters, and reads as a rendering accident, especially in Cyrillic.

Segmented list geometry
A segmented list row is a tile, not a divider row and not a floating card. Rows sit 2dp apart. The outer corners of the group take 24dp and the inner corners between rows take 4dp; a standalone or selected row may take 24dp on all corners. Content padding is 16dp, the leading icon is 24dp, the headline is 16sp, and icon to text spacing is 16dp. Keep the hit target at least 48dp tall. The geometry is the signature of grouping: large outer corners say one object, small inner corners and the 2dp gap say separate rows inside it.

Press, navigation, and scroll motion
Press feedback is a combination, not a single trick. The element scales to 0.985 over 110ms on press and returns over 140ms on release, the ripple carries an accent near 13% opacity from the press point, and expressive shapes also tighten their corner radius by press morph. Scale alone is generic; morph alone can be too subtle on a tile; ripple alone says where, not that the object yielded. Together they read as one physical press. Layout, hit area, and neighboring content do not move.

Navigation has a time budget. The outgoing screen leaves in 110ms with a 28dp shift. The incoming screen enters over 340ms from a 36dp shift on emphasized easing or the equivalent spatial spring. Direction follows navigation meaning and reverses on back. Do not stagger list rows with per-row delays during navigation; the screen arrives as one object, and row-by-row choreography makes a daily tool feel slow and theatrical. Content that loads later may fade in as a group when it is ready.

Fast scrolling may carry motion blur proportional to scroll velocity and aligned with scroll direction. Blur rises only while content is actually moving fast, decays as velocity falls, and is gone at rest so text is never left smeared. It is a speed cue, not a frosted-glass effect. Reduced motion removes blur, overshoot, and large shifts while preserving order and state.

Icons and lift
Use the real Material icon set at its 24dp grid and tint icons by semantic role. Do not redraw familiar glyphs by hand; hand-drawn approximations drift in stroke, terminals, optical size, and metaphor from screen to screen. A custom icon is justified only when the set has no suitable sign, and then it is drawn on the same grid and stroke logic and reused as part of the set. Filled and outlined variants mark state, not decoration.

Card lift is a number. A contained card or tile separates from its page by roughly 4.5 percentage points of tonal lightness, achieved through surface container roles before shadow. Measure the rendered pair, not the token names. Check dark theme separately, because tonal steps compress differently there and a lift that reads in light theme can vanish or turn muddy in dark. Shadow remains for real overlap; it does not substitute for the tonal step.

Common mistakes
A correct but characterless interface with default type, generic radii, instant navigation, and expressive shapes pasted onto loading only; a different accent invented per screen instead of one signature device repeated; synthetic bold and missing Cyrillic discovered after release; segmented rows built as separate shadowed cards or divider rows with equal corners; press feedback as scale alone, ripple alone, or morph alone; per-row entrance delays on every navigation; scroll blur left visible at rest or applied as decoration; hand-drawn icons approximating Material glyphs; card lift chosen by token name and never measured against the page in dark theme; style values copied into components until no single table can change the product.

Verification
Name the signature device and find it on an ordinary list or settings screen, not only in a hero. Read the style table and trace radius, gap, duration, bounce, press, and lift values in components back to it. Render Cyrillic and every shipped script in regular and emphasized weights and confirm no synthetic bold or fallback family appears. Measure a segmented group: 2dp gaps, 24dp outer corners, 4dp inner corners, 16dp padding, 24dp icon, 16sp headline, 16dp icon to text. Press and hold tiles and buttons: scale, ripple, and morph agree, then release cleanly. Navigate forward and back against the 110ms exit and 340ms enter budget, with no per-row delays. Scroll fast and stop: blur follows velocity and direction, then disappears at rest. Measure card against page in both themes near the recorded lift. Turn on reduced motion: character remains in type, geometry, and signature, while bounce, blur, and large shifts calm down.
