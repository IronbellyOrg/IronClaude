b3d23b0883a80bb9b492f9e81085e5ef438ff32e
Review one task for spec compliance.

Task brief: ## Task 2: Make the Told cell of `E-CLK-STATE-INVALID` in `refs/errors.md` equal the data (R-3)

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md` line 20 (the `E-CLK-STATE-INVALID` row): replace the Told cell with the exact new `told` sentence of Task 1, character for character. Leave `SKILL.md` alone unless its matrix row for `E-CLK-STATE-INVALID` (about line 110) or its S9 sentence (about line 111, "At S9 only the page cap is a note in the result ... a rate limit or a failed read there is a stop") now disagrees with the data; both already match the driver and are expected to stay.

Acceptance criteria:
T2.AC1: The Told column of `refs/errors.md` equals the `told` of every code in `data/error-codes.json`, cell by cell (the existing comparison in `tests/skills/test_iteration_clickup_protocol.py` passes).
T2.AC2: The `E-CLK-STATE-INVALID` row of `refs/errors.md` no longer contains "nothing was written"; the rows of `E-CLK-APPROVAL-STALE` and `E-CLK-NOT-APPROVED` keep it and are unchanged.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). The first plan of this increment failed its review; the report is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` and this plan fixes its findings. Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 tests only document it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- Open question on S9 (brief line 14 says to stop and write the question in the result file when the driver is wrong against the design). The design is split: page rows 493, 817, 819 and 821 of `docs/designs/sc-iteration-clickup.md` agree with the driver (only the page cap is a note at S9), and rows 864 to 866 say "stop (in S9 a note only)" for `E-CLK-RATE-LIMITED`, `E-CLK-READ` and the page cap. Brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor those design rows, so its edits are the same whatever the owner answers and the run does not halt. Task 11 writes the question into the result file with both row sets.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 11). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 10 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.
Start sha: b3d23b0883a80bb9b492f9e81085e5ef438ff32e
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
index f8b3bba5b..6c871d272 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
@@ -17,7 +17,7 @@ The 32 codes, each with the sentence the person is told. Print that sentence at
 | `E-CLK-LIST` | 2 | stop | S0 | The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id. |
 | `E-CLK-NO-DUE-DATE` | 2 | stop | S0 | The plan has no end date for this iteration, so no due date can be set; add the end date to the plan. |
 | `E-CLK-WRITER` | 4 | stop | S0 | The token's account and the writer in the team file must be the same person. |
-| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 | The state folder or one iteration's records cannot be trusted at the path shown; nothing was written for that iteration. |
+| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 | The state folder or one iteration's records cannot be trusted at the path shown. |
 | `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start | This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again. |
 | `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 | The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none. |
 | `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. |

Codegraph context
index_state: fresh
checked_at: 2026-12-15T15:34:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Q2b: the refs/errors.md row is read by tests/skills/test_iteration_clickup_protocol.py (told comparison, passes after this task) and by SKILL.md (matrix row, unchanged and still true). Grep/Read floor.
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
