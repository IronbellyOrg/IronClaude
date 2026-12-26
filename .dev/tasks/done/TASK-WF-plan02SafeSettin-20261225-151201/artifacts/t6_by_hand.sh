#!/usr/bin/env bash
# By-hand check 1 of the source's "Acceptance checks", on a throwaway home.
# Nothing here touches the real home folder: HOME points at the throwaway
# folder and every path passed to the three steps is inside it.
set -u
PS4='$ '
set -x
T=$(mktemp -d); mkdir -p "$T/.claude/skills" "$T/.claude/hooks"
echo '{"keep": 1}' > "$T/.claude/settings.json"; echo mine > "$T/.claude/hooks/mine.sh"
chmod 600 "$T/.claude/settings.json"
HOME="$T" CLAUDE_CONFIG_DIR="$T/.claude" uv run python -c "
from pathlib import Path
from superclaude.cli.install_hooks import install_hooks
from superclaude.cli.install_user_setup import install_rules, apply_settings_defaults
home = Path('$T')
for result in (install_hooks(home / '.claude/settings.json'), install_rules(home), apply_settings_defaults(home)):
    print(result[0], result[1].splitlines()[-1])"
stat -c %a "$T/.claude/settings.json"
ls "$T/.claude" | grep bak; cat "$(ls "$T"/.claude/settings.json.bak.* | head -1)"
stat -c '%a %n' "$T"/.claude/settings.json.bak.*
cat "$T/.claude/hooks/mine.sh"
rm -rf "$T"
