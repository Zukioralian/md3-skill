Audit

Principle

The audit is part of the method, not a polite ending. An agent that designs an MD3 interface also proves it is MD3 with rendered screens, measured contrast, checked states, and a keyboard walk. Reviewing the code and declaring it MD3 is not proof; code review does not show a clipped label, an invisible focus ring, or secondary text failing contrast in dark mode.

The audit cycle

Run the cycle in order, fix what it finds, then run the affected steps again.

Inventory the system: seed color; mode, meaning baseline, Expressive, or baseline with Expressive accents; the style table with typeface and script coverage, signature device, radii, gaps, motion durations and bounce, press feedback, and card lift; where color roles are defined; which surface levels, type roles, shape tokens, and spacing values are in use; where raw values are allowed and why; and, if a ready-made component library is used, its name, version, dated evaluation verdict, and named gaps, which are audited at the seam where project-built pieces meet library pieces. Check variant currency: in Expressive mode, flag baseline variants the specification has replaced, namely baseline navigation bar, navigation drawer, small FAB, baseline extended FAB, assist and suggestion chips, baseline lists, divided search, baseline text fields with active indicator, and the baseline 4dp slider with round handle. Deliberate legacy must be named as a deviation. The dated version baseline and re-check procedure live in currency-and-versions.md; a measurement quoted with no date is a finding, not a fact. Check the source statically for hardcoded colors outside the theme definition, radii and font sizes outside the scales, spacing values that belong to no scale, removed focus outlines, and hand-invented hover colors. Render in four variants: light and dark, each with two distant seed colors such as blue and orange, so hardcoded colors and wrong role pairs surface. Render at roughly 360, 700, 1000, 1400, and 1800dp; navigation, panes, margins, and maximum content width must match each breakpoint. Check the state matrix for every interactive component: resting, hover, focused, pressed, dragged where it applies, selected, disabled, error, loading, and empty. State layer opacity is 8% hover, 10% focus, 10% pressed, and 16% dragged. Measure contrast for every real container and content pair in both themes: normal text 4.5:1, large text 3:1, meaningful icons and boundaries 3:1. Walk it with the keyboard: reach every action, watch focus the whole way, close things with Escape, and confirm dialogs return focus. Check larger text, long labels, and reduced motion; nothing may clip and nothing essential may depend on animation. Fix blockers first, then re-render; an audit that lists problems and ships anyway is decoration.

Categories and verdicts

Score each category Pass, Partial, or Fail, with evidence. A verdict without evidence is an opinion.

| Category | Evidence to show |
|---|---|
| Color roles | Table of container/content pairs, light and dark renders |
| Contrast | Measured ratios for text and meaningful icons |
| Typography | Type roles in use, no sizes outside the scale, real weights and script coverage including Cyrillic where shipped |
| Shape and elevation | Radius tokens in use, resting elevation at +3 or below |
| Spacing and density | Spacing values against the scale, density choice stated |
| Component anatomy | Container, content, states, and target for each component |
| States | State matrix renders, including disabled and error |
| Navigation and layout | Renders at compact, medium, expanded, large widths |
| Adaptive behavior | Pane changes, max content width, resize behavior |
| Dark theme and dynamic color | Dark renders, second seed renders |
| Motion | Durations and easing by type, navigation budget, press combination, scroll blur at rest, reduced-motion behavior |
| Character | Style table values traced in components, one signature device repeated on ordinary screens, measured card lift in both themes |
| Accessibility | Keyboard walk notes, names and roles, text scaling render |

Partial means the category mostly holds with named exceptions. Fail means it does not hold. Do not average categories into a score that hides a failure; a beautiful interface with unreadable text has failed whatever the other rows say.

Blockers

Any one of these fails the whole audit regardless of other categories: normal text below 4.5:1 contrast; no visible keyboard focus, or focus removed without replacement; an interactive element unreachable by keyboard, or a dialog that traps focus with no exit; important meaning carried by color alone, including selection, error, and status; hardcoded colors in components that break theme or seed changes; a dark theme that is unreadable or built by inverting the light theme; touch targets well below 48×48dp with no stated desktop exception; layout broken at compact or large width; baseline and Expressive mixed so a component matches neither; a ready-made MD3 library used where the task required building from primitives; a library adopted as MD3 without evaluation, or an MD2 theme or preset blueprint presented as an MD3 foundation.

Three exposing tests

Run these even when everything looks fine. Change the seed for a distant one and switch themes; a real role system holds its hierarchy and paint does not. Remove the color with a grayscale render; hierarchy, selection, and error must still read through surface levels, type, spacing, shape, and indicators. Use only the keyboard, with no mouse for the whole walk; focus order, visible focus, Escape, and arrow keys either work or they do not.

What to hand over

Finish with a short report the next person can verify: the verdict table with one row per category and its evidence; blockers found and fixed, and any that remain with the reason; renders in light and dark, with a second seed, at compact and large widths; the state matrix for interactive components; contrast measurements for the pairs that matter; deliberate deviations named as deviations, with the reason for each. If a check could not be run, say which one and why. An honest gap is useful; a silent one becomes someone else's bug.
