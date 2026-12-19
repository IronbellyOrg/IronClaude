# Wave 1.5 Branch C (semantic restrictions; worker returned, parent condensed)

Worker note: no uppercase MUST/SHALL/REQUIRED/FORBIDDEN/NEVER in the skill folder or design doc; the constraints are lowercase "never", "only", "writes nothing". Rows below were Read or grep-verified by the worker.

```json
[
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh","file_line":9,"quoted_text":"the current state first and writes only if the state is not already final.","applies_to":"read-before-write for issue, entry and task"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh","file_line":36,"quoted_text":"# Writes  : gh issue comment and gh issue close for the issue, and the Orca task update.","applies_to":"closed write set; line 37 adds 'Nothing else is written to GitHub, and nothing in the checkout.'"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/src/superclaude/skills/sc-closeout-protocol/SKILL.md","file_line":62,"quoted_text":"Only `MERGED` goes on. Any other verdict (`OPEN`, `CLOSED`, `NONE`, `UNKNOWN`) is STOP `E-NOT-MERGED` with the verdict in the message: nothing is written","applies_to":"wave 1 truth check; write only after merge"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/src/superclaude/skills/sc-closeout-protocol/SKILL.md","file_line":63,"quoted_text":"With `differs` each step prints `escalated why=merge_differs` and writes nothing, so the rule lives in the script.","applies_to":"--match precedence; rule belongs to settle.sh"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/src/superclaude/skills/sc-closeout-protocol/refs/settle.md","file_line":3,"quoted_text":"`scripts/settle.sh check` reads the escalation table below at run time, so keep the table format exact.","applies_to":"closed why-token table is read by check at run time"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/src/superclaude/skills/sc-closeout-protocol/refs/settle.md","file_line":14,"quoted_text":"A surface that could not be looked at is `escalated`, never `none_found`.","applies_to":"status classification"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/docs/designs/sc-closeout.md","file_line":59,"quoted_text":"| D3 | The skill writes only after a verdict of `MERGED`. | The issue says it acts only on a merged pull request; every other verdict stops with no write. |","applies_to":"decision D3"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/tests/skills/test_closeout_protocol.py","file_line":3736,"quoted_text":"NEVER_IN_A_SCRIPT = (","applies_to":"source scan of branch-landed.sh and settle.sh: no worker-*, orchestration send, gh pr merge, git push/commit/add, gh issue reopen/edit, gh api -X/--method (enforced about 3754-3757)"},
  {"source_file":"/home/coder/workspaces/worktrees/IronClaude/issue-1030/tests/commands/test_closeout_command.py","file_line":135,"quoted_text":"def test_closeout_plugin_mirror_is_a_byte_copy_of_src():","applies_to":"plugin byte parity of the whole closeout skill, settle.sh included"}
]
```
