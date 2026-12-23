4a48adda1bd83b54c5ba44a4edbe12fdf6f9f155
family=ledger-class-coverage
defect form: a path named in section 8 (inline code, a table cell or a fenced block) with no class D row among the R12 rows.
command: list every path-like token of section 8 and look for a class D R12 row naming it
before-output: see "Fixer result" below
coupled sites: the R12 rows of guide-evidence.md
after: see "Fixer result" below

## Fixer result (2026-12-23)

command run: sed -n '964,1136p' guide | grep -oE '[A-Za-z0-9_.~<>{}*/-]*(/[A-Za-z0-9_.<>{}*-]+|\.(md|py|json|yml|yaml|sh|toml))' | sort -u (64 tokens), then for each token grep -F against the class D R12 rows (awk on the third cell equal to D).
before: 30 class D rows; tokens with no class D row (full names): ../SuperClaude_Plugin, the five .claude folders skills, agents, commands, hooks and templates, the .claude/<kind>/<name> patterns, .markdownlint.json, /tmp/old-guide (and its two children), the guide path in the git show line, BASH_INSPECTION_POLICY.md, dist/plugins/superclaude, plugins/superclaude/commands, plugins/superclaude/manifest/plugin.template.json, plugins/superclaude/manifest/marketplace.template.json, src/superclaude/agents/<agent-name>.md, src/superclaude/cli/pragmatic_helper.py, src/superclaude/commands/<name>.md, src/superclaude/core/CLAUDE.md, src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/output-styles/pragmatic-helper.md, src/superclaude/skills/sc-<name>-protocol/SKILL.md, eleven test files of the 8.4 table, ~/.claude/WORKER-CONTRACT.md.
added: 15 class D rows R12.124 to R12.138 (45 class D rows now).
after: the same grep -F loop over 40 of those names printed COVERED for all 40, no MISSING. Existence checks: all listed repo files exist; dist/plugins/superclaude, plugins/superclaude/manifest and ../SuperClaude_Plugin are absent on purpose and the rows check them as what the guide says (build script lines, Makefile lines). No guide sentence needed a change. Guide change: added a blank line plus a --- line before ## 9. Best Practices (the --- is line 1137). Guide test block: 14 passed, 5 failed, the same five as before (sections 9 onward not yet spliced).
