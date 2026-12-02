15a7c007a35cd40170c1d5072400087b839dc009
Review one task for spec compliance.

Task brief: ## Task 19: Update the three user docs that repeat the changed claim, create and closeout wording

Depends on: Task 14, Task 17

Edit three docs, one sentence in each, so the sentence matches the wording that Task 14 (`refs/create.md`) and Task 17 (`refs/done-check.md`) now hold. Edit only the part of the sentence quoted below; change no other line of these files. Read each line first and confirm the quoted old text is there; if a line moved, find the same sentence by its quoted text.

- `docs/user-guide/orchestrator-mode.md` (line 95, the closeout step 2): replace `(Fix approach, Test plan, acceptance criteria or a "Done when" list)` with `(Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion)`.
- `docs/user-guide/commands.md` (line 398, the closeout step 2): replace `(Fix approach, Test plan, acceptance criteria or a "Done when" list)` with `(Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion)`.
- `docs/designs/sc-issue-command.md` (line 289, the sentence about the last three sections of the four templates): replace `so that an issue arrives with its plan already written and whoever picks it up only executes (issue 651)` with `so that an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and a medium or complex feature claim still runs brainstorm and design first (\`refs/claim.md\` Wave 5; issue 651)`.

Acceptance criteria:
- `grep -c 'only executes' docs/designs/sc-issue-command.md` prints `0`, and `grep -c 'is not an approved plan' docs/designs/sc-issue-command.md` prints `1`.
- `grep -c 'Fix approach, Test plan, acceptance criteria' docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md` prints `0` for each file, and `grep -c 'the Fix approach is read for what was planned and is never a criterion' docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md` prints `1` for each file.
- `git diff -U0 -- docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md docs/designs/sc-issue-command.md | grep -cE '^[-+][^-+]'` prints `6` (one removed and one added line per file, so no other line changed).
- `uv run pytest tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py` passes (no test pins the old sentences).

AC ids (source order):
T19.AC1: `grep -c 'only executes' docs/designs/sc-issue-command.md` prints `0`, and `grep -c 'is not an approved plan' docs/designs/sc-issue-command.md` prints `1`.
T19.AC2: `grep -c 'Fix approach, Test plan, acceptance criteria' docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md` prints `0` for each file, and `grep -c 'the Fix approach is read for what was planned and is never a criterion' docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md` prints `1` for each file.
T19.AC3: `git diff -U0 -- docs/user-guide/orchestrator-mode.md docs/user-guide/commands.md docs/designs/sc-issue-command.md | grep -cE '^[-+][^-+]'` prints `6` (one removed and one added line per file, so no other line changed).
T19.AC4: `uv run pytest tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py` passes (no test pins the old sentences).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 15a7c007a35cd40170c1d5072400087b839dc009
Diff against the start snapshot: diff --git a/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index f0dcd3da5..df4a1b9e9 100644
--- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -286,7 +286,7 @@ The four issue-body templates, adapted from GFxAI `.dev/proj_mgmt/clickup-integr
 | `issue-feature-simple.md` | Feature Summary; Problem Statement; User Story; Proposed Solution; Acceptance Criteria; Out of Scope; Components Affected (from `/sc:analyze`); Related Issues/PRs; Priority; Fix approach; Test plan |
 | `issue-feature-complex.md` | all of the simple sections before Priority, plus Success Metrics; Architecture Impact; Dependencies; Documentation Needs; Alternatives Considered; Impact Analysis (Blast Radius, Integration Impact); Risks & Mitigation; Effort Estimate (hours) and Complexity; then Priority; Fix approach; Test plan |
 
-The last three sections of all four templates, Priority, Fix approach and Test plan, are not from GFxAI: they are required at every depth so that an issue arrives with its plan already written and whoever picks it up only executes (issue 651). The rules for them are in `refs/create.md`. The plan block now also carries the allowed files with an estimated diff size and a stop-and-ask sentence, one line each for the drawback and the rollback, and a test plan whose first item fails without the change, with the regression gate as commands and the reviewer's checks as checkboxes that name their command (issue 921). The block is the same in the two bug templates and in the two feature templates; a bug template differs from a feature template in two lines only: its commands start with `/sc:troubleshoot`, and its first test item is a test that fails on today's code. A test pins this in `tests/skills/test_issue_protocol.py`.
+The last three sections of all four templates, Priority, Fix approach and Test plan, are not from GFxAI: they are required at every depth so that an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and a medium or complex feature claim still runs brainstorm and design first (`refs/claim.md` Wave 5; issue 651). The rules for them are in `refs/create.md`. The plan block now also carries the allowed files with an estimated diff size and a stop-and-ask sentence, one line each for the drawback and the rollback, and a test plan whose first item fails without the change, with the regression gate as commands and the reviewer's checks as checkboxes that name their command (issue 921). The block is the same in the two bug templates and in the two feature templates; a bug template differs from a feature template in two lines only: its commands start with `/sc:troubleshoot`, and its first test item is a test that fails on today's code. A test pins this in `tests/skills/test_issue_protocol.py`.
 
 Every posted template ends with its hidden marker line (`<!-- sc:issue:claim -->`, `<!-- sc:issue:accuracy-check -->`, `<!-- sc:issue:create-review -->`, `<!-- sc:issue:create template=<name> -->`).
 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index f5712810c..3696d0acf 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -395,7 +395,7 @@ There is no repository option (the repo is always `origin`), no dry-run option a
 **What it does:**
 
 1. A script reads the pull request state first. Only a merged pull request goes on; any other state stops the run with nothing written. It also compares the files the pull request held with the files the merge changed, and never uses commit ancestry.
-2. The issue: the skill reads the issue's own criteria (Fix approach, Test plan, acceptance criteria or a "Done when" list) against what the pull request and its linked pull requests delivered, and writes a verdict. `done` closes the issue once, with a note that says why it is done, what merged and who merged it. `not_done` leaves it open with one short note of what remains and hands the unmet criteria back to the orchestrator in the result. A case it still cannot tell after investigating is escalated with one question for a person. The words `Fixes`, `Closes` and `Refs` in the pull request body are shown but decide nothing. An issue that is already closed is left alone, and an issue that a person reopened after the note is not closed again.
+2. The issue: the skill reads the issue's own criteria (Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion) against what the pull request and its linked pull requests delivered, and writes a verdict. `done` closes the issue once, with a note that says why it is done, what merged and who merged it. `not_done` leaves it open with one short note of what remains and hands the unmet criteria back to the orchestrator in the result. A case it still cannot tell after investigating is escalated with one question for a person. The words `Fixes`, `Closes` and `Refs` in the pull request body are shown but decide nothing. An issue that is already closed is left alone, and an issue that a person reopened after the note is not closed again.
 3. The entry and the task: the entry is settled through the orchestrator's report command and the task is set to completed, each only after a read. Where the report command or the Orca Run is missing, that item says so and is escalated; it is not skipped.
 
 **What it writes:** one note on the issue and, for a done issue, one close; or one not-done note and no close. It updates the work report entry and the worker's Orca task when those exist. The skill's working files (an evidence file and a verdict file) live in a private temporary directory outside the checkout. It never edits or deletes a comment, never reopens an issue, and never stops, releases or messages a worker. It never writes the word "deployed": completed means merged.
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index 1c3e04f78..645bfcbce 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -92,7 +92,7 @@ Run it after a pull request merged, whether the coordinator or a person merged i
 What it does, in order:
 
 1. Reads the pull request state first. Only a merged pull request goes on; any other state stops the run with nothing written.
-2. Decides whether the issue is done by reading the issue's own criteria (Fix approach, Test plan, acceptance criteria or a "Done when" list) against what the pull request delivered. The words `Fixes`, `Closes` and `Refs` decide nothing. A done issue is closed once with a note saying why and who merged. An issue that is not done stays open with one short note of what remains, and the unmet criteria come back in the result. A case it cannot tell is escalated.
+2. Decides whether the issue is done by reading the issue's own criteria (Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion) against what the pull request delivered. The words `Fixes`, `Closes` and `Refs` decide nothing. A done issue is closed once with a note saying why and who merged. An issue that is not done stays open with one short note of what remains, and the unmet criteria come back in the result. A case it cannot tell is escalated.
 3. Settles the work report entry and sets the worker's Orca task to completed, each after a read. If the report command or the Run is missing, that item says so and is escalated, not skipped.
 
 It prints one YAML result block last, with the status of the issue, the entry and the task. It never merges, never reopens an issue, never edits or deletes a comment, and never stops or messages a worker. "Completed" means merged: it never says "deployed".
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
