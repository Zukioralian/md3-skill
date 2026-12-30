Accessibility

Principle

An interface that works only with a mouse, at one text size, in one theme, for a user with perfect vision is not finished. Accessibility is not a layer added at the end. It falls out of the system when roles, states, targets, and semantics are designed from the start, and falls apart when they are not.

Questions to ask first

Can every action be reached and triggered from the keyboard? Is focus visible at all times without a mouse? Does every control have a name a screen reader can announce? Is any meaning carried by color alone? What happens at 200% text scale, and when motion is reduced? Can the user tell where they are, what is selected, and what went wrong without seeing the screen?

Contrast

Normal text needs 4.5:1 against its background. Large text needs 3:1; large means roughly 24dp and up at regular weight, or about 19dp and up bold. Important non-text elements need 3:1, including meaningful icons, field outlines, focus indicators, and selected indicators.

Check real pairs on the screen, not just the token table; a correct theme does not save a component that puts a weak role on the wrong container. Check light and dark themes, because secondary text usually fails first in dark mode. Check text over images, gradients, and blur against the actual background, not the token underneath. A state layer must not push text below the threshold while hovered or pressed. Disabled content is exempt from the usual ratios, but the disabled state must still be recognizable. Use outline for boundaries the user must see and outline-variant for soft dividers; using the soft one where contrast matters is a common quiet failure.

Keyboard and focus

Every interactive element is reachable by keyboard, in an order matching the visual and logical order. Focus shows a state layer and a visible ring-like indicator; a slight background change alone is not enough. Removing the focus outline without replacing it is an automatic failure. Only one element shows focus at a time. Escape closes dialogs, menus, and sheets where the user expects it. A dialog takes focus when it opens and returns focus to the opener when it closes. Focus must not hide behind sticky headers, snackbars, or overlays. Disabled elements do not receive focus and do not react to hover or press. Hover-only actions need a keyboard path: if an action appears on hover, it must also appear on focus.

Names, roles, and states

Every control has an accessible name. Icon-only buttons need a label and, on pointer devices, a tooltip. The role matches the behavior: a button is not a link, a clickable surface is not a dialog, and custom controls announce what they are. Selected, checked, expanded, disabled, and error states are exposed to assistive technology, not only painted. Headings reflect structure, not just font size. Decorative images are hidden from assistive technology; meaningful icons have a text equivalent. Placeholder text is not a label, and a field keeps its label after the user types.

Errors and status

An error is explained in words and tied to its field; a red outline alone does not say what to fix. Error, selected, and success are never carried by color alone when the meaning matters; add text, an icon, an indicator, or a weight change. A snackbar reports status without stealing focus, and if it contains an action it does not auto-dismiss before the user can reach it. Progress has a label and a value when the value is known. Form errors are announced, and focus moves to the first problem or to a summary the user can act on.

Targets

Interactive areas measure at least 48×48dp even when the visible element is smaller; an icon button drawn at 40dp passes if its hit area extends to 48dp. Neighboring targets need enough separation that one does not swallow the other's taps; around 8dp is the usual minimum gap. Density must not shrink targets below the minimum. If a pointer-first desktop tool deliberately goes smaller, name the deviation and make sure keyboard access covers the same actions.

Text scaling

Text follows the user's system text scale where the platform supports it. Layouts survive larger text: labels wrap or truncate gracefully, containers grow, and actions stay reachable. Do not fix heights so tightly that scaled text clips; a button that cuts its label at 130% scale is broken at 100% too, just less visibly. Test with long words and a second language, because interfaces designed around short English labels break first in translation.

Reduced motion

When the user asks for reduced motion, remove spatial animation or replace it with a simple fade; overshoot and shape morphing go away first. Meaning must survive without animation, so if a morphing shape was the only signal of a state change, add a static signal. A loading indicator becomes static or slow, and its meaning is available as text. Nothing essential may depend on catching an animation mid-flight.

Common mistakes

Focus outline removed for looks with nothing in its place; icon buttons with no label or tooltip; selected shown only by color; error shown only by a red border; placeholder used as the only label; a dialog that traps focus with no way out or loses focus to the page behind it; a snackbar that steals focus or vanishes before its action can be used; secondary text that passes in light theme and fails in dark; a layout that clips text as soon as the system font grows.

Bad and good reasoning

Bad: the button turns purple when selected, so selection is clear. Good: selection shows a container, a filled icon, and a bolder label, and the selected state is exposed to assistive technology; color is one signal of three.

Bad: keyboard users can tab through it, I think, and the focus style is subtle. Good: I walked the whole screen with the keyboard; focus is visible on every stop, the order matches the layout, Escape closes the sheet, and focus returns to the button that opened it.

Check

Walk the interface with the keyboard only: every action reachable, focus always visible, no traps. Measure contrast for every text and meaningful icon pair in light and dark. Render in grayscale and confirm selection, error, and hierarchy still read. Raise the text scale and render again; nothing may clip or overlap. Enable reduced motion and confirm state changes still make sense. Check names and roles with the platform accessibility inspector where one exists. Confirm errors are text, tied to fields, and announced.
