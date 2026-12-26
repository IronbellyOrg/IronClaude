argv: superclaude init-lite --context-optimized --scaffold --project-root /tmp/tmp.slPrn0nabM
exit code: 1
result: fail
complete: yes
summary: kind=command kept=1 of=1 truncated=no
raw: .dev/evidence/TASK-WF-plan07SmallGuard-20261226-063300/t2-byhand-20261226T065410Z-e5c009ca.log sha256=e5c009ca957f1a3780b79c0694141050c8cb7c9208f964110f546469709bec12 bytes=169 lines=1 redactions=0
@@ raw 1-1 sha256=e5c009ca957f1a3780b79c0694141050c8cb7c9208f964110f546469709bec12
Error: Refusing to write /tmp/tmp.slPrn0nabM/.dev/superclaude/project-guidance/SKILL.md: target-project context inputs (CLAUDE.md, .mcp.json, .claude/**) are read-only.

## Listings (added by t2-byhand.sh; the scratch project is /tmp/tmp.slPrn0nabM, the seeded home is /tmp/tmp.odhMrSkRH3)

exit code of the captured command: 1

Before the run:
```
scratch project .claude/:
.claude
.claude/skills
.claude/skills/mine.md
scratch project .dev/superclaude/:
.dev/superclaude
.dev/superclaude/project-guidance
seeded home:
.
./.claude
./.claude/hooks
./.claude/hooks/mine.sh
./.claude/settings.json
./.claude/skills
```
After the run:
```
scratch project .claude/:
.claude
.claude/skills
.claude/skills/mine.md
scratch project .dev/superclaude/:
.dev/superclaude
.dev/superclaude/project-guidance
seeded home:
.
./.claude
./.claude/hooks
./.claude/hooks/mine.sh
./.claude/settings.json
./.claude/skills
```
The listings before and after are the same.
