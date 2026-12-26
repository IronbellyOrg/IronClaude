#!/bin/bash
# Read-only checks of the design file against the hook files. Prints to stdout.
# usage: hookcheck.sh registered|exist|rows
cd /home/coder/workspaces/worktrees/IronClaude/issue-322 || exit 1
D=docs/designs/worktree-write-boundary.md
known() {
    if [ -f "src/superclaude/hooks/scripts/$1" ]; then echo "src/superclaude/hooks/scripts/$1"; return; fi
    case $1 in
    session-init.sh) echo src/superclaude/scripts/session-init.sh ;;
    session-start.sh | session-name.sh) echo "src/superclaude/skills/ccsession-tag/hooks/$1" ;;
    *) return 1 ;;
    esac
}
table() { awk '/^### Hooks that exist today/{on=1; next} on && /^#/{on=0} on && /^\| `/' "$D"; }
case $1 in
registered)
    echo "# file name taken from each command entry of src/superclaude/hooks/hooks.json, and whether the hook table has its row"
    jq -r '.hooks[][] | .hooks[] | .command' src/superclaude/hooks/hooks.json | while IFS= read -r cmd; do
        name=$(printf '%s' "$cmd" | grep -oE '[A-Za-z0-9_-]+\.(sh|js)\b' | head -n 1)
        if table | grep -q "^| \`$name\`"; then echo "command=$cmd name=$name row=yes"; else echo "command=$cmd name=$name row=MISSING"; fi
    done
    ;;
exist)
    echo "# every name ending in .sh or .js in $D, and the existence check of its source path"
    bad=0
    for name in $(grep -oE '[A-Za-z0-9_-]+\.(sh|js)\b' "$D" | sort -u); do
        if p=$(known "$name") && [ -f "$p" ]; then echo "$name known-hook-file=yes source=$p exists=yes"; else echo "$name known-hook-file=NO"; bad=1; fi
    done
    echo "names-that-are-not-known-hook-files=$bad"
    ;;
rows)
    echo "hook-table-rows=$(table | wc -l)"
    echo "rows-with-empty-last-cell=$(table | awk -F'|' '{c=$(NF-1); gsub(/ /,"",c); if (c=="") n++} END{print n+0}')"
    echo "files-in-scripts-folder=$(ls src/superclaude/hooks/scripts | wc -l)"
    for f in $(ls src/superclaude/hooks/scripts) session-init.sh session-start.sh session-name.sh; do
        table | grep -q "^| \`$f\`" || echo "NO ROW for $f"
    done
    ;;
esac
