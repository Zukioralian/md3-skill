Ready-made component libraries

Principle

Derivation from primitives is the yardstick, not an obligation to rebuild what already works. A good MD3 library is primitives assembled correctly by someone else: semantic roles, state layers, anatomy, and states already solved, so the work left is hierarchy, composition, and audit. A bad library is paint: MD3 colors and larger radii over an older system, or a screenshot that falls apart under a seed change. The skill exists to tell the two apart before adoption, not to forbid libraries and not to bless them.

Judge the implementation, never the name, the star count, the README claim, or the demo screenshot. A library calling itself Material 3 is a claim to verify. Stars measure popularity, not role pairs. Screenshots show one state in one theme with one seed, which is exactly the cell fake MD3 survives in.

When to evaluate

Evaluate before adopting a library for an MD3 interface, before migrating onto one, and when a project already uses one and MD3 compliance is in question. Evaluate the version the project would actually pin, on the platform it would actually ship. A verdict has a date; libraries move, maintenance ends, and Expressive coverage changes, so a verdict older than the current release cycle is a hypothesis to recheck, not a fact to repeat.

Evaluation procedure

First, inventory what the interface needs: components, navigation form, states, density, input methods, and whether baseline or Expressive is the mode. A library is judged against that list, not against the whole catalog in the abstract. Second, read how the library expresses color: role names, scheme generation from a seed, surface container levels, and dark scheme assignment. Third, render or inspect its components in the state matrix, default, hover, focus, pressed, selected, disabled, and error, in light and dark. Fourth, run the exposing tests on the library itself: change the seed to a distant color, render grayscale, and walk it by keyboard. Fifth, list coverage against the inventory and name every gap. Sixth, check maintenance: last release, issue response, whether it tracks specification changes, and what maintenance mode or abandonment would cost the project. Then give one verdict with evidence.

Criteria

| Area | Pass evidence | Reject sign |
|---|---|---|
| Color roles | Semantic roles with on-* pairs, surface container levels, scheme generated from a seed by HCT or equivalent | Palette slots named primary and background only, variants invented by lightening a hex |
| Dynamic color | Seed change recolors surfaces, containers, and states, not only buttons | Seed change needs per-component color edits |
| Dark theme | Separate tone assignment per role, pairs still pass contrast | Light theme inverted, black background, same accents |
| Typography, shape, spacing | 15 type roles, shape scale tokens, spacing scale values | Font sizes and radii chosen per component by eye |
| States | State layers at 8, 10, 10, and 16 percent, ripple from the press point clipped by shape, visible focus | Hand-picked hover colors, ripple from the center, focus removed |
| Expressive, where claimed | Press morph tightens radius, wavy active progress with straight track, morphing loading shapes | Expressive means rounder corners and a spinner arc |
| Accessibility | Names, roles, and states exposed; keyboard reaches everything; targets at least 48 by 48dp or a named desktop exception; reduced motion honored | Click handlers on plain containers, no focus order, meaning by color alone |
| Coverage | Needed components present with correct anatomy, gaps listed honestly | Missing navigation, sheets, or search discovered mid-project |
| Escape hatch | Tokens and component internals can be overridden by role without forking | Theming stops at brand color and radius, everything else is sealed |
| Maintenance | Releases track the specification, issues get answers, license fits | Years without a release, specification drift unanswered |

A theme over an MD2 system fails the first rows by construction. MD2 has no surface container roles, no container and on-container pairs, and different component anatomy, so recoloring it cannot produce MD3 however good the palette is. Presets are not tokens either: a blueprint that sets component props to rounder and flatter values still leaves the project without semantic roles to derive from, and every seed change becomes manual repainting.

Coverage gaps are not automatic rejection. Missing components can be derived from primitives in the same roles and scales, which is what the method is for. What matters is the size and honesty of the gap list. A library missing navigation and sheets but correct in roles and states is a foundation with work attached. A library with every component present but wrong roles is a repainting project wearing a catalog.

Maintenance mode is a cost, not a verdict by itself. Official components in maintenance mode still have correct anatomy today; the risk is specification drift, unfixed accessibility bugs, and platform changes landing on the project. Price that risk against building from primitives, pin the version, and keep the gap components in project code where they can evolve.

Audit the library like own code

Run the same checks on a library as on hand-built components. Run the checking scripts over project code, theme definition, and any library configuration the project owns. Build a contrast manifest from the library role pairs as rendered, light and dark, and measure it. Change the seed to a distant color and confirm surfaces, containers, selected states, and error all follow. Render grayscale and confirm hierarchy, selection, and error still read. Walk the components by keyboard. Inspect the state matrix instead of the demo page. Scripts cannot see inside a compiled library, so where they cannot reach, rendered evidence and the library token definitions carry the verdict, and the report says which parts were verified which way.

Verdicts

| Verdict | When it applies | What happens next |
|---|---|---|
| Use as is | Roles, states, dark theme, accessibility, and needed coverage pass; gaps are absent or trivial | Compose with the method: hierarchy, surfaces, mode, and audit still belong to the project |
| Use and fill gaps | Foundation is real MD3, but named components or Expressive forms are missing | Derive the missing pieces from primitives in the same roles and scales, list them as project-owned, re-audit the seam |
| Reject and build from primitives | MD2 base with a theme, presets instead of tokens, sealed theming, broken states or accessibility, or maintenance risk the project cannot carry | Derive components from primitives; the library may still serve as non-MD3 plumbing only if nobody calls the result MD3 |

Use as is never means skip the audit. The library can be correct and the screen still wrong: competing filled buttons, card soup, primary spread everywhere, and a mobile layout stretched to desktop are composition failures no component library prevents.

Examples checked 2026-12-30

| Library | Finding on 2026-12-30 | Verdict |
|---|---|---|
| Flutter Material 3 | The one non-Android stack with official MD3 built in: semantic color scheme from a seed, surface containers, state layers, dark scheme by tones | Use as is, fill Expressive gaps from primitives where the framework has not caught up |
| Material Web | Official components with correct roles and states, but in maintenance mode, and no navigation bar, rail, or drawer, no bottom sheet, search, card, or snackbar | Use and fill gaps, with the maintenance risk named and the version pinned |
| MUI | Officially Material Design 2; MD3 exists only as third-party themes over MD2 anatomy, without surface container roles or container pairs | Reject as an MD3 foundation; a theme over it is not MD3 |
| Vuetify md3 blueprint | Preset component props, rounder and flatter values, not semantic design tokens or a role scheme | Reject as an MD3 foundation; the token layer would have to be built anyway |
| QML Qt Quick Material style | Built-in Material style closer to MD2 than MD3; roles and anatomy do not match the current specification | Reject as an MD3 foundation; derive tokens and components by hand |

These verdicts are dated evidence, not permanent labels. Recheck the current release before repeating one, and say the date of the check in the report.

Common mistakes

Adopting by star count or README claim; judging from the demo screenshot in one theme and one seed; calling an MD2 theme MD3 because the purple looks right; counting components instead of checking roles, so a full catalog of wrong anatomy beats a smaller correct foundation; discovering missing navigation or sheets after adoption because coverage was never inventoried; mixing a second library to fill gaps, so two role systems fight on one screen; sealing the project into a library whose theming stops at brand color; treating use as is as permission to skip hierarchy, states, and audit; repeating a verdict from memory after the library has moved.

Verification

The evaluation report names the library and version, the date checked, the inventory it was judged against, evidence per criterion, the gap list, maintenance state, and one of the three verdicts. Seed change, grayscale, and keyboard walk were run on the library itself, not only on project code. Contrast was measured on rendered role pairs in both themes. If a check could not be run, the report says which and why. A verdict without evidence is marketing, and marketing is what this procedure exists to replace.
