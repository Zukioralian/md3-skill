# md3-skill

![md3-skill](docs/images/banner.svg)

An agent skill for building Material Design 3 interfaces from primitives in any stack. The skill contains no ready components and no screen templates. It defines color roles, scales, component anatomy, state rules, and an audit procedure. The interface is derived for the toolkit used by the target project.

Status: beta.

## Features

- Color roles instead of hardcoded values, with light and dark schemes derived from one seed color.
- Type, shape, and spacing from the MD3 scales. Baseline MD3 and M3 Expressive are separate modes.
- Components derived from container, content, state layer, ripple, focus ring, and hit area, with all states specified.
- Expressive forms with parameters: wavy progress, morphing loading indicator, press morph, spring motion, segmented lists.
- Scroll fields, date and time pickers, connected text fields, carousels, switches, and sliders with anatomy and measurements, derived from primitives in stacks that lack them.
- Scheme generation from a seed color in HCT, tonal-spot, expressive, and neutral variants, with the 2021 and 2025 spec tone differences named.
- A dated version baseline: Compose Material3 stable and alpha, replaced baseline variants, and how to re-check.
- Evaluation of ready-made component libraries by implementation: use as is, use and derive the missing pieces, or reject.
- Audit with pass, partial, and fail per category, plus Python scripts that check hardcoded colors, contrast, and off-scale values.

The skill applies to any stack with rounded rectangles, text, translucent overlays, and animation.

## Install

```sh
npx skills add Zukioralian/md3-skill --skill md3
```

Claude Code, as a plugin marketplace:

```text
/plugin marketplace add Zukioralian/md3-skill
/plugin install md3@md3-skill
```

Codex and Cursor read `.codex-plugin/plugin.json` and `.cursor-plugin/plugin.json` from the repository root.

Manual install from a checkout:

```sh
sh install.sh agents    # .agents/skills/md3 in the current directory
sh install.sh claude    # ~/.claude/skills/md3
sh install.sh codex     # ~/.codex/skills/md3
sh install.sh cursor    # ~/.cursor/skills/md3
```

Or copy `skills/md3/` into the skills directory of the agent in use. `.agents/skills/md3/` applies to most agents.

## Sources

Official documentation: [m3.material.io](https://m3.material.io), Jetpack Compose Material3 tokens and release channels, material-color-utilities, WCAG. Checked on 2 January 2027. Eval sets, method, and the one measured comparison are in [skills/md3/evals/RESULTS.md](skills/md3/evals/RESULTS.md).

Reference living app: [MargyT](https://git.narez.xyz/narezany/MargyT), channel [t.me/margytiktok](https://t.me/margytiktok).

## Limits

The skill defines rules for the model and does not enforce them. Motion requires visual verification. MD3 changes over time, mostly on the Expressive side. Exact component values are dated 2 January 2027; the method is the stable part. The version baseline and re-check procedure live in `skills/md3/references/currency-and-versions.md`.

## License

MIT. This project is not affiliated with Google.

Russian version: [README.ru.md](README.ru.md)
