31dfe940ef25301943cc2ad1e9b9bcf6f72983e7
Review one task for spec compliance.

Task brief: Task T10. Its text and acceptance criteria (AC ids in source order):

## Task 10: Copy the source into `.claude/` and confirm the two trees agree

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 8, Task 9

Run `make sync-dev` so the gitignored copy under `.claude/` matches `src/superclaude/` (skill folder `sc-iteration-clickup-protocol` and the command), then `make verify-sync`, `make lint-architecture` and the ruff check and format check of the project with the pinned version on the two edited test files.

Acceptance criteria:
- `make verify-sync` exits 0 and `make lint-architecture` prints no error; `uv run ruff check` and `uv run ruff format --check` on the two edited test files report nothing to change.
- `git status --short` lists no path under `.claude/` as staged, and `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|MAX_LINES|at most (127|60|100) lines" -- tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py docs/designs/sc-iteration-clickup.md docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md src/superclaude/skills/sc-iteration-clickup-protocol src/superclaude/commands/iteration-clickup.md` prints nothing.
- Under the env guard, `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py tests/skills/iteration_clickup tests/skills/test_iteration_clickup_return_contract.py tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/commands/test_frontmatter_delimiters.py tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes, with its output saved to `./artifacts/t10-tests.log`.

AC ids:
T10.AC1: `make verify-sync` exits 0 and `make lint-architecture` prints no error; `uv run ruff check` and `uv run ruff format --check` on the two edited test files report nothing to change.
T10.AC2: `git status --short` lists no path under `.claude/` as staged, and `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|MAX_LINES|at most (127|60|100) lines" -- tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py docs/designs/sc-iteration-clickup.md docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md src/superclaude/skills/sc-iteration-clickup-protocol src/superclaude/commands/iteration-clickup.md` prints nothing.
T10.AC3: Under the env guard, `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py tests/skills/iteration_clickup tests/skills/test_iteration_clickup_return_contract.py tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/commands/test_frontmatter_delimiters.py tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes, with its output saved to `./artifacts/t10-tests.log`.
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
Start sha: 31dfe940ef25301943cc2ad1e9b9bcf6f72983e7
Diff against the start snapshot: 
No tracked file changed in T10 (make sync-dev writes only the gitignored .claude/ copy). Evidence of the gate commands, run by the executor:

$ make verify-sync

✅ All components in sync.

$ make lint-architecture
=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))

$ uvx ruff@0.15.20 check / format --check on the two test files
All checks passed!
2 files already formatted

$ git grep cap words (rc=1 means no match)
rc=1

staged paths under .claude/: 0

pytest log: ./artifacts/t10-tests.log (last line below)
======================= 3584 passed, 2 skipped in 56.19s =======================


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
