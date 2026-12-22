# Codegraph grounding

## Run state

- index_state: stale (codegraph_status: "231396 references from an interrupted index run"; no init or index process was running)
- checked_at: 2026-12-21T00:20:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1051
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1051
- access: floor (Grep, Glob and Read); codegraph rows from the troubleshoot impact run are leads only
- tokens: graph:stale

## Resolved symbols

- `merge` in `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` (def at line 112; its caller `main` at line 176 calls it at line 190)
- `parse` in the same file (line 65; returns the rows, recommendation lines and dependency lines of one reply)
- `_REC` and `_line_text` in the same file (lines 61 and 108)
- `problems_of` in `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` (def at line 81; its caller `main` at line 215 calls it at line 235)
- `_reply` and `_row` and `_reasons` in `tests/skills/test_issue_post_guards.py` (lines 377, 395 and 399)
- `_part` and `_row` in `tests/skills/test_issue_build_shortlist.py` (lines 211 and 218)

## Dependents

- Tests reach `merge.merge` and `check.problems_of` through importlib-loaded module attributes, which the graph does not see; found with Grep: `tests/skills/test_issue_build_shortlist.py`, `tests/skills/test_issue_post_guards.py`, `tests/skills/test_issue_create_kinds.py` (lines 728 to 732)
- `refs/create.md` line 34 and line 109 describe the scripts' behaviour; `SKILL.md` lines 45 and 220 name them
- `tests/skills/test_worker_contract.py`, `tests/skills/test_issue_protocol.py` and `tests/skills/test_issue_judge_agents.py` pin wording of `refs/create.md`

## Pre-check

Checked with Grep, Glob and Read (no new readiness check; index stale, graph:stale):

- Task 1: `validate_related_issues.py` exists; `problems_of` at line 81; `DEPENDENCY_RE` at line 46; dependency check at lines 192 to 203. `_line_text` of the merge is at `merge_related_issues.py:108`. All resolve.
- Task 2: `tests/skills/test_issue_post_guards.py` exists; `_reply` (line 377), `_row` (395), `_reasons` (399) and the command-line test at line 282 resolve.
- Task 3: `merge_related_issues.py` exists; `merge` at line 112, the flat `recs` list at lines 117 and 127, the recommendation loop at lines 149 to 161 resolve.
- Task 4: `tests/skills/test_issue_build_shortlist.py` exists; `merge` and `check` are loaded at lines 31 and 32; `_part` (211) and `_row` (218) resolve.
- Task 5: `refs/create.md` lines 34 and 109 exist and hold no `gh api`; the six `gh api` lines (9, 20, 22, 115, 121, 122) are untouched by the plan. Pinned tests named by the plan exist.
- Dependents of the touched symbols that no task names: `tests/skills/test_issue_create_kinds.py` lines 728 to 732 reads the merged Recommendation section (a single reply, unchanged by the plan, kept passing by Task 5's test run); `SKILL.md` lines 45 and 220 describe the scripts without wording that the change makes false. No unnamed dependent found.
- One note: `templates/related-issues.md` line 18 and `agents/issue-judge-t2.md` line 27 would also benefit from the binding rule; they are outside the allowed files and are left as a follow-up.
