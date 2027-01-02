#!/bin/sh
# Install the md3 skill into an agent skills directory.
#
# Usage:
#   ./install.sh [target]
#
# Targets:
#   agents   .agents/skills/md3 in the current directory (default)
#   claude   ~/.claude/skills/md3
#   codex    ~/.codex/skills/md3
#   cursor   ~/.cursor/skills/md3
#   opencode ~/.config/opencode/skills/md3
#   <path>   any directory; the skill lands in <path>/md3
#
# The script copies from the checkout it lives in. Clone the
# repository first, or use npx skills add Zukioralian/md3-skill.

set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
source_dir="$script_dir/skills/md3"

if [ ! -f "$source_dir/SKILL.md" ]; then
    echo "error: $source_dir/SKILL.md not found; run from a checkout of md3-skill" >&2
    exit 1
fi

target=${1:-agents}
case "$target" in
    agents)   dest=".agents/skills/md3" ;;
    claude)   dest="$HOME/.claude/skills/md3" ;;
    codex)    dest="$HOME/.codex/skills/md3" ;;
    cursor)   dest="$HOME/.cursor/skills/md3" ;;
    opencode) dest="$HOME/.config/opencode/skills/md3" ;;
    *)        dest="$target/md3" ;;
esac

mkdir -p "$dest"
cp -R "$source_dir/." "$dest/"
echo "installed md3 skill to $dest"
