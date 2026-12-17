75840bb44deac26062c4c6b13d1684a2af10401f
Review one task for spec compliance.

Task brief: ## Task 5: Reword the told sentences the audit finds false, in the data and in `refs/errors.md` together (R-4)

Depends on: Task 4

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json` and `src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md`, and change nothing the audit's "to change" list does not name. At least: the `told` of `E-CLK-READ` becomes "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again." in the data (about line 166) and in the Told cell of its row in `refs/errors.md` (line 26), character for character equal; the `told` of `E-CLK-APPROVAL-STALE` and `E-CLK-NOT-APPROVED` say "so this step wrote nothing" in place of "so nothing was written"; the `told` of `E-CLK-DELETE-REFUSED` says that no delete was sent in place of "nothing was sent". Each reworded sentence is equal in the data and in `refs/errors.md`. If the audit finds a row of the Error handling table of `SKILL.md` or a `meaning` that repeats a reworded sentence or makes the same claim, make it equal in the same way. Do not touch `exit`, `kind`, `steps` or any other `told`.

Acceptance criteria:
T5.AC1: `data/error-codes.json` still loads as JSON and lists each code once; `git diff` of the two files shows only the sentences named by the audit; the Told column of `refs/errors.md` equals the `told` of every code, cell by cell (the existing comparison in `tests/skills/test_iteration_clickup_protocol.py`, about line 342, passes).
T5.AC2: `rg -n 'after its retries|nothing was written|nothing more was written|nothing was sent' src/superclaude/skills/sc-iteration-clickup-protocol` prints nothing, or only a sentence that the audit records as backed by the code (named in the audit).
T5.AC3: Dependents kept working: `tests/skills/iteration_clickup/test_data_files.py`, `tests/skills/test_iteration_clickup_protocol.py` and the command test `tests/commands/test_iteration_clickup_command.py` pass.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.
Start sha: 75840bb44deac26062c4c6b13d1684a2af10401f
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
index 6c1458488..9eca597e3 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
@@ -163,7 +163,7 @@
       "kind": "stop",
       "steps": ["S0", "S1", "S6 to S9"],
       "meaning": "A ClickUp read failed; the run stops, at S9 as at every other step.",
-      "told": "A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again."
+      "told": "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again."
     },
     {
       "code": "E-CLK-AMBIGUOUS",
@@ -204,7 +204,7 @@
       "kind": "stop",
       "steps": ["S6 to S8", "probe --cleanup"],
       "meaning": "The digest of the line's files today differs from the recorded one.",
-      "told": "The files you approved have changed since, so nothing was written; read the new preview and approve again."
+      "told": "The files you approved have changed since, so this step wrote nothing; read the new preview and approve again."
     },
     {
       "code": "E-CLK-NOT-APPROVED",
@@ -212,7 +212,7 @@
       "kind": "stop",
       "steps": ["S6 to S8", "probe --cleanup"],
       "meaning": "An apply step, or the probe's cleanup, has no recorded line for its part.",
-      "told": "That part has no recorded approval, so nothing was written; send the approval line first."
+      "told": "That part has no recorded approval, so this step wrote nothing; send the approval line first."
     },
     {
       "code": "E-CLK-DELETE-REFUSED",
@@ -220,7 +220,7 @@
       "kind": "stop",
       "steps": ["C-0 probe", "probe --cleanup"],
       "meaning": "A delete that the one exception for the probe's scratch task does not allow; one of its six conditions fails. Nothing is sent.",
-      "told": "The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand."
+      "told": "The scratch task was not deleted, for the condition shown; no delete was sent, so remove it by hand."
     },
     {
       "code": "E-CLK-UNMAPPED-MATCH",
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
index 6c871d272..bbc861eba 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
@@ -23,14 +23,14 @@ The 32 codes, each with the sentence the person is told. Print that sentence at
 | `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. |
 | `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again. |
 | `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 | ClickUp asked us to slow down; run resume after the time shown. |
-| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 | A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again. |
+| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 | A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again. |
 | `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp. |
 | `E-CLK-WORKER-STALLED` | 4 | stop | S3 | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume. |
 | `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text for the item shown failed the rule shown twice; run resume to try that step again. |
 | `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay. |
-| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup | The files you approved have changed since, so nothing was written; read the new preview and approve again. |
-| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so nothing was written; send the approval line first. |
-| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand. |
+| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup | The files you approved have changed since, so this step wrote nothing; read the new preview and approve again. |
+| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so this step wrote nothing; send the approval line first. |
+| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; no delete was sent, so remove it by hand. |
 | `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 | A ClickUp task looks like one of our items but is in no record; import its receipt. |
 | `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe | ClickUp did not answer after a create was sent; run resume, which checks first. Nothing is sent twice. |
 | `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 | ClickUp refused one change, for the item and call shown; the other changes went on. |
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
