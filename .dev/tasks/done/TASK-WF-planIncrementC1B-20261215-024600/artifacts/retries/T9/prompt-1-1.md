44683622fa3371862743bb07ec3e73f290eafb83
Review one task for spec compliance.

Task brief: Task T9. Its text and acceptance criteria (AC ids in source order):

## Task 9: Delete the cap from the developer guide entry

Edit `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 712 (the entry "`sc-iteration-clickup-protocol` skill backs the `/sc:iteration-clickup` command. It is a router `SKILL.md` (at most 127 lines) with one ref per step, ..."): delete the words " (at most 127 lines)" and change nothing else in the file (the guide's own size guidance at lines 53, 54, 686 and 703 stays).

Acceptance criteria:
- `git grep -n "at most 127 lines" -- docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` prints nothing, and `git diff -U0` of the file shows exactly that one line changed.

AC ids:
T9.AC1: `git grep -n "at most 127 lines" -- docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` prints nothing, and `git diff -U0` of the file shows exactly that one line changed.
Global constraints: 
## Constraints

- Inputs are snapshots in this package: ./artifacts/inputs/audit-result.md (section 4 is the change list), ./artifacts/inputs/revised-design.md (the governing wording; sections 3, 4 and 5), ./artifacts/inputs/merged-requirements.md (sections 4.2 to 4.4 hold the eleven matrix rows and the check list) and ./artifacts/inputs/evidence.md. Where revised-design.md and merged-requirements.md differ, revised-design.md wins (its section 2 lists the differences). Verify each line number against the live files before acting; line numbers were read on 15 December 2026 at the head of this branch.
- No replacement number: a count may appear only as a measured fact, never as a limit or a rule. Closed lists (the 32 codes, the 14 templates) are compared by name. The runtime guards of the scripts (the team file 64 KB bound, the page limit `max_pages` with `E-CLK-PAGE-CAP`) stay.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit the finished C-1 package under `.dev/tasks/done/`, `tests/skills/test_iteration_plan_protocol.py`, any script under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, any template, or the four data files other than the five `told` sentences of `data/error-codes.json`. The ClickUp tests import nine names from the planning test module (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` in the protocol test; `DENY_BRANCHES`, `DENY_NAMES` in the command test); `_section(text, start, end)` raises `ValueError` when a heading is missing because it uses `text.index`.
- The skill text may not hold the words `gh api` or `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py`), nor a turn-end marker phrase such as "approve the plan" (`tests/skills/test_turn_end_marker.py` lines 30 to 41, which scans `.md` files only) without a `DECISION NEEDED:` line near it. No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call or a GitHub write. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff version pinned by the project. Never print the token.
- Review cap: three review attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md`; the executor's later attempts (A4 and A5 of its retry ladder) are not used.
- The per-kind and per-count asserts of `tests/skills/iteration_clickup/test_data_files.py` (`KIND_COUNTS` and the `len(codes)` check) are not edited: the request names only the two static tests. The result file records this as a known gap.
- The skill text and the command are also scanned for git and GitHub write verbs by `tests/skills/test_worker_contract.py` (`git add`, `commit`, `push`, `merge`, `stash`, `update-ref`, `worktree add` and `remove`, as well as `gh api` and `gh pr`); the new text avoids all of them.
- The second copy of the design in the planning-skill worktree is another worktree's file and is not touched.
- C-1's plan criterion that a ref may not be over-long is superseded by this increment: no test limits the length of a skill text file.
Start sha: 44683622fa3371862743bb07ec3e73f290eafb83
Diff against the start snapshot: 
diff --git a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
index 687776dcd..71bcf48e0 100644
--- a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
+++ b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
@@ -709,7 +709,7 @@ Skills prefixed with `sc-` have a special relationship with commands:
 - `sc-adversarial-protocol` skill backs the `/sc:adversarial` command
 - `sc-task-protocol` skill backs the `/sc:task` command
 - `sc-cleanup-audit-protocol` skill backs the `/sc:cleanup-audit` command
-- `sc-iteration-clickup-protocol` skill backs the `/sc:iteration-clickup` command. It is a router `SKILL.md` (at most 127 lines) with one ref per step, one driver script (`scripts/iterclick.py`) over its own `scripts/lib/` package, closed data files and class-A and class-B templates; the driver does every mechanical step and the session only runs its verbs. In this version it is read only (increment C-1 with the C-0 read half): the design is `docs/designs/sc-iteration-clickup.md`, and its tests are `tests/commands/test_iteration_clickup_command.py`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py` and `tests/skills/iteration_clickup/`. Its `lib` package and the planning skill's are both called `lib`, so `tests/skills/iteration_clickup/loader.py` keeps them apart (it swaps this skill's `lib` modules into `sys.modules` only while it loads one, then puts the others back) and the two test folders can run in one pytest call.
+- `sc-iteration-clickup-protocol` skill backs the `/sc:iteration-clickup` command. It is a router `SKILL.md` with one ref per step, one driver script (`scripts/iterclick.py`) over its own `scripts/lib/` package, closed data files and class-A and class-B templates; the driver does every mechanical step and the session only runs its verbs. In this version it is read only (increment C-1 with the C-0 read half): the design is `docs/designs/sc-iteration-clickup.md`, and its tests are `tests/commands/test_iteration_clickup_command.py`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py` and `tests/skills/iteration_clickup/`. Its `lib` package and the planning skill's are both called `lib`, so `tests/skills/iteration_clickup/loader.py` keeps them apart (it swaps this skill's `lib` modules into `sys.modules` only while it loads one, then puts the others back) and the two test folders can run in one pytest call.
 
 These protocol skills are installed to `~/.claude/skills/` like any other skill; the command activates its skill by name (`Skill sc:<command>-protocol`). The installer skips only a bare `sc-<name>` skill whose `commands/<name>.md` exists; it does not strip the `-protocol` suffix, so protocol skills are never skipped (`src/superclaude/cli/install_skills.py`).
 

Q2b note: docs only.


Codegraph context:
index_state: fresh
checked_at: 2026-12-15T02:59:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): see the note after the diff, if any.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
