# material-design-3-skill

![material-design-3-skill](docs/images/banner.svg)

An agent skill for building Material Design 3 interfaces from primitives in any stack. The skill contains no ready components and no screen templates. It defines color roles, scales, component anatomy, state rules, and an audit procedure. The interface is derived for the toolkit used by the target project.

Status: beta.

## Features

- Color roles instead of hardcoded values, with light and dark schemes derived from one seed color.
- Type, shape, and spacing from the MD3 scales. Baseline MD3 and M3 Expressive are separate modes.
- Components derived from container, content, state layer, ripple, focus ring, and hit area, with all states specified.
- Expressive forms with parameters: wavy progress, morphing loading indicator, press morph, spring motion, segmented lists.
- Evaluation of ready-made component libraries by implementation: use as is, use and derive the missing pieces, or reject.
- Audit with pass, partial, and fail per category, plus Python scripts that check hardcoded colors, contrast, and off-scale values.

The skill applies to any stack with rounded rectangles, text, translucent overlays, and animation.

## Install

```sh
npx skills add Zukioralian/material-design-3-skill --skill material-design-3
```

Manual install: copy `skills/material-design-3/` into the skills directory of the agent in use. `.agents/skills/material-design-3/` applies to most agents.

## Sources

Official documentation: [m3.material.io](https://m3.material.io), Jetpack Compose Material3 tokens, material-color-utilities, WCAG. Checked on 30 December 2026.

Reference living app: [MargyT](https://git.narez.xyz/narezany/MargyT), channel [t.me/margytiktok](https://t.me/margytiktok).

## Limits

The skill defines rules for the model and does not enforce them. Motion requires visual verification. MD3 changes over time, mostly on the Expressive side. Exact component values are dated 30 December 2026; the method is the stable part.

## License

MIT. This project is not affiliated with Google.

Russian version: [README.ru.md](README.ru.md)
