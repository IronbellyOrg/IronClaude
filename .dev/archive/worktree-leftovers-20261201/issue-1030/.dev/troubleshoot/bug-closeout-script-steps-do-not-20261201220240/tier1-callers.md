# Tier 1 callers

index_state: stale (codegraph status: last index run never finished, 297,551 unresolved references; checked_at 2026-12-01T22:03:02Z). No graph rows used; native Grep floor.

| symbol | caller | file:line | resolution |
|---|---|---|---|
| load_pr | cmd_issue | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:801 | grep + Read |
| load_pr | cmd_audit | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:875 | grep + Read |
| cmd_issue/cmd_audit/cmd_evidence/cmd_entry/cmd_task/cmd_check | main dispatch | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1262-1269 | Read |
| settle.sh steps | SKILL.md wave 2 | src/superclaude/skills/sc-closeout-protocol/SKILL.md:63-67 | Read |
| settle.sh (shipped twin) | plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh (load_pr-less, issue at :782 call) | plugins/... | Grep |
