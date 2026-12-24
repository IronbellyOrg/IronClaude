85fad6633d375ecf5983258fb0695bba5d079399
Review one task for spec compliance.

Task brief: ## Task 2: Describe the header rule and stop the old repair steps from wrapping a broken summary

Depends on: Task 1

In `src/superclaude/cli/evidence/cli.py`, extend the help text of the `check` command (the docstring of `check_command`): it also refuses a missing or wrong summary header in package `artifacts` folders and `.dev/implement/`. State the limit: a summary is not noticed when it has no header line at all and is not a retry `extras` or `attempt` file, or when it carries a planning document's name.

The `/sc:implement` skill today repairs any refused file by moving it with `capture --from` or by copying it with `cat`. For a damaged summary that writes a valid header around the broken file, so the check passes and the real result is lost. In these files under `src/superclaude/skills/sc-implement-protocol/`, and in the same files under `plugins/superclaude/skills/sc-implement-protocol/`, add the exception:
- `refs/evidence.md`: in **Check (Q1b, Q6b)** replace the statement that only spool files and over-limit artifacts are refused with one that also names `EVIDENCE-H1`. In **Repair**, say that an `EVIDENCE-H1` file is never moved with `--from`, copied or written over by another capture (N2): leave the file, name it in no `evidence=` or `notes@` token and report it.
- `SKILL.md`: at the `Q1b CHECK` and `Q6b CHECK` lines, say that an `EVIDENCE-H1` refusal follows that exception. Keep the phrases that `tests/skills/test_implement_evidence.py` asserts.
- `refs/commit-step.md`: in the **Repair** bullet under **Bulky evidence**, say that an `EVIDENCE-H1` line follows that exception and is never repaired (N2).

`refs/retry.md` already defers to the Repair rule of `refs/evidence.md`, so it needs no change for this.

Acceptance criteria:
- T2.AC1: `superclaude evidence check --help`, run from this checkout, shows the rule and the limit.
- T2.AC2: A static test in `tests/skills/test_implement_evidence.py` shows that `refs/evidence.md`, `SKILL.md` and `refs/commit-step.md` each name `EVIDENCE-H1` with its no-repair rule (N2).
- T2.AC3: `tests/skills/test_implement_evidence.py`, `tests/skills/test_task_workspace_lifecycle.py` and `tests/skills/test_implement_commit_rules.py` (N3) pass, and each changed skill file is byte-identical to its plugin copy.
- T2.AC4: Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:547
Global constraints: ## Constraints

- Only the three checklist items of issue 1701. The comment's worktree suggestion is a separate issue: `scripts/worktree_cleanup.py` is not touched.
- The header rule follows the coordinator direction in the Source (Decide's recommendation, not an owner decision): it applies only in package `artifacts` folders and `.dev/implement/`, and skips planning documents and code fences.
- A file under `plugins/superclaude/` that copies a changed `src/superclaude/` file stays byte-identical to it.
- Tests use made-up tokens only, never a real secret.
- Never run `superclaude install` and never copy files into `~/.claude`. The installed copy of the commit rules is loaded first, so try the new rule by loading the module from this checkout.
- While building, run only the affected test files. The full suite runs once, right before the commit.
Start sha: 85fad6633d375ecf5983258fb0695bba5d079399
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/evidence/cli.py b/src/superclaude/cli/evidence/cli.py
index 232f50d53..d84c1ac7e 100644
--- a/src/superclaude/cli/evidence/cli.py
+++ b/src/superclaude/cli/evidence/cli.py
@@ -538,7 +538,14 @@ def _check_files(policy, root: Path, paths) -> tuple[list[str], list[str]]:
 )
 @click.argument("paths", nargs=-1)
 def check_command(staged, span, files, exclude, paths) -> None:
-    """Refuse bulky evidence. Exits 0 to allow, 1 to refuse, 2 if it cannot decide."""
+    """Refuse bulky evidence. Exits 0 to allow, 1 to refuse, 2 if it cannot decide.
+
+    It also refuses a summary with a missing or wrong header in a package's artifacts
+    folders and in .dev/implement/. A file counts as a summary there when it is a retry
+    extras or attempt file, or has a line outside a code fence that starts
+    "raw: .dev/evidence/", "summary: kind=" or "@@ raw ". No other file is noticed, and
+    neither is one with a planning document's or a source file's name.
+    """
     one = staged + (span is not None) + files == 1 and files == bool(paths)
     if not one or (exclude and span is None):
         _say("E-EVIDENCE-CHECK give one of --staged, --range A...B or --files PATH...")
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/evidence.md b/src/superclaude/skills/sc-implement-protocol/refs/evidence.md
index ef804dcf1..3a4f6af36 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/evidence.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/evidence.md
@@ -18,10 +18,12 @@ superclaude evidence capture --kind <k> --out <out.md> --owner <owner> -- <comma
 superclaude evidence check --files <path>...
 ```
 
-"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Only spool files and generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) are refused, never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
+"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Refused are spool files, generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) and, as `EVIDENCE-H1`, a summary with a missing or wrong header in a package `artifacts` folder or `.dev/implement/`, where only a retry `extras` or `attempt` file, or a file with a line outside a code fence that starts `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, counts as a summary; never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
 
 **Repair.** Copying is the default: a refused file stays where it is unless git proves that this task created it. Move it only when every point below holds. When a point fails, cannot be run or is in doubt, copy.
 
+The one exception: an `EVIDENCE-H1` file is never repaired. Do not move it with `--from`, copy it, or write another capture over it, because a new summary around a broken one passes the check and loses the real result. Leave the file, name it in no `evidence=` or `notes@` token and report it in one line.
+
 - It is in the evidence folder, and this task or a delegate it started wrote it there as new raw output. It is not an older file that was edited, renamed or copied, and not something the task has to deliver.
 - `<file>` is the plain repo-relative path, as a refusal line prints it: no leading `/`, no `//`, `.` or `..` part. Another spelling makes an old file look absent from `$start`.
 - `git cat-file -t "$start"` prints `tree`, and `git cat-file -e "$start:<file>"` fails.
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md b/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md
index ef804dcf1..3a4f6af36 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md
@@ -18,10 +18,12 @@ superclaude evidence capture --kind <k> --out <out.md> --owner <owner> -- <comma
 superclaude evidence check --files <path>...
 ```
 
-"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Only spool files and generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) are refused, never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
+"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Refused are spool files, generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) and, as `EVIDENCE-H1`, a summary with a missing or wrong header in a package `artifacts` folder or `.dev/implement/`, where only a retry `extras` or `attempt` file, or a file with a line outside a code fence that starts `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, counts as a summary; never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
 
 **Repair.** Copying is the default: a refused file stays where it is unless git proves that this task created it. Move it only when every point below holds. When a point fails, cannot be run or is in doubt, copy.
 
+The one exception: an `EVIDENCE-H1` file is never repaired. Do not move it with `--from`, copy it, or write another capture over it, because a new summary around a broken one passes the check and loses the real result. Leave the file, name it in no `evidence=` or `notes@` token and report it in one line.
+
 - It is in the evidence folder, and this task or a delegate it started wrote it there as new raw output. It is not an older file that was edited, renamed or copied, and not something the task has to deliver.
 - `<file>` is the plain repo-relative path, as a refusal line prints it: no leading `/`, no `//`, `.` or `..` part. Another spelling makes an old file look absent from `$start`.
 - `git cat-file -t "$start"` prints `tree`, and `git cat-file -e "$start:<file>"` fails.
diff --git a/src/superclaude/skills/sc-implement-protocol/SKILL.md b/src/superclaude/skills/sc-implement-protocol/SKILL.md
index 306351342..4a71e96e0 100644
--- a/src/superclaude/skills/sc-implement-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-implement-protocol/SKILL.md
@@ -142,7 +142,7 @@ Q1 EXEC    Implement only that task. Touched files = paths this task created or
            Rename, delete or signature-change task: before the first edit, for each symbol it renames, deletes or re-signs, invoke
              > Skill sc:impact-protocol
            with `<symbol> --depth 1 --limit 10 --output-dir <ledger dir>/impact/<task-id> --caller sc-implement-protocol` (`<ledger dir>` = the package folder, or `.dev/implement/<slug>/`). Read only its `return-contract.yaml` (`status`, `degraded`, `readiness.index_state`, `readiness.checked_at`, `symbols[].prod`, `symbols[].test`, `report_path`): print one warning line with the production and test dependent counts, pass `report_path` to the Q3 package as context, and note `index_state`, `checked_at` and the `degraded` tokens in the task's notes. `status: blocked|failed` counts as `graph:absent`. This is a warning only: it never widens the edits beyond the AC, never adds a touched file and never changes the verdict.
-Q1b CHECK  After Q1 and each later fix, repair or retry write, before its Q2: `superclaude evidence check --files <every file the task wrote>`; repair a refusal at once with `superclaude evidence capture --from` when the Repair rule in `refs/evidence.md` proves the file is new, else with the copy command there, which leaves the file in place.
+Q1b CHECK  After Q1 and each later fix, repair or retry write, before its Q2: `superclaude evidence check --files <every file the task wrote>`; repair a refusal at once with `superclaude evidence capture --from` when the Repair rule in `refs/evidence.md` proves the file is new, else with the copy command there, which leaves the file in place. An `EVIDENCE-H1` refusal is the exception there: never repaired, only reported.
 Q2 DIFF    `git diff "$start"` (tree-ish vs worktree — not `..WORKTREE`, which is not a Git revision).
            Scope to Ti touched files when possible. This is the increment since Q0, including uncommitted prior-task files only if they were edited again.
            Untracked files in the touched set are part of the review package: if the path exists in `$start`, diff vs `git show "$start:<path>"`; else include full new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`). An empty `git diff` with new untracked writes is not `cannot-verify`.
@@ -155,7 +155,7 @@ Q4 VERDICT The parent derives each finding's severity (anchor Read-back, origin,
 Q5 FIX     If Q4 is not compliant: because `minor` and `note` findings never change the verdict, only a confirmed `blocking` finding or a non-finding `cannot-verify` step reaches this fix pass, and a `cannot-verify` with no blocker keeps this same route. The fixer first writes the family probe (`refs/qa.md`, Family probe), then exactly one fix pass, re-run Q2–Q4 once. If still not compliant, the Repair round (confirmed blockers only) and then the retry ladder in refs/retry.md take over.
 Q6 EXTRAS  Detect and run lint/typecheck/tests if present, each through `superclaude evidence capture` (`refs/evidence.md`). Record extras. Never overwrite Q4.
            Advisory test list (optional extra): invoke `> Skill sc:impact-protocol` with `--diff HEAD --tests --output-dir <ledger dir>/impact/<task-id>-tests --caller sc-implement-protocol` and read only `status`, `degraded`, `tests[]` and `selection_source` from its `return-contract.yaml`; copy the `degraded` tokens into the task's notes. Its tests may be added to the extras run, never removed from it; `status: blocked|failed` counts as `graph:absent` and the extras run as before.
-Q6b CHECK  After Q6, before any verdict line: `superclaude evidence check --files <files>` over every file the task wrote and every file the line will cite; repair with `capture --from` or the copy command, by the same rule, so no `evidence=` or `notes@` token names a refused file. A cited summary whose raw bytes are gone is `unavailable`, never a pass.
+Q6b CHECK  After Q6, before any verdict line: `superclaude evidence check --files <files>` over every file the task wrote and every file the line will cite; repair with `capture --from` or the copy command, by the same rule, so no `evidence=` or `notes@` token names a refused file. A cited summary whose raw bytes are gone is `unavailable`, never a pass. An `EVIDENCE-H1` refusal is never repaired here either: leave the file, cite it nowhere and report it.
 Q7 GATE    Apply the Halt table in refs/qa.md and the ladder in refs/retry.md. User acceptance (Ruling): `refs/qa.md` Halt table. Write ledger line(s). Flush before the next task.
 Q8a COMMIT Flag on, no task open, a boundary due: `refs/commit-step.md`; settle it before Q8.
 Q8 NEXT    Only if complete (compliant, or non-compliant plus operator Ruling). Else STOP.
diff --git a/plugins/superclaude/skills/sc-implement-protocol/SKILL.md b/plugins/superclaude/skills/sc-implement-protocol/SKILL.md
index 306351342..4a71e96e0 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/SKILL.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/SKILL.md
@@ -142,7 +142,7 @@ Q1 EXEC    Implement only that task. Touched files = paths this task created or
            Rename, delete or signature-change task: before the first edit, for each symbol it renames, deletes or re-signs, invoke
              > Skill sc:impact-protocol
            with `<symbol> --depth 1 --limit 10 --output-dir <ledger dir>/impact/<task-id> --caller sc-implement-protocol` (`<ledger dir>` = the package folder, or `.dev/implement/<slug>/`). Read only its `return-contract.yaml` (`status`, `degraded`, `readiness.index_state`, `readiness.checked_at`, `symbols[].prod`, `symbols[].test`, `report_path`): print one warning line with the production and test dependent counts, pass `report_path` to the Q3 package as context, and note `index_state`, `checked_at` and the `degraded` tokens in the task's notes. `status: blocked|failed` counts as `graph:absent`. This is a warning only: it never widens the edits beyond the AC, never adds a touched file and never changes the verdict.
-Q1b CHECK  After Q1 and each later fix, repair or retry write, before its Q2: `superclaude evidence check --files <every file the task wrote>`; repair a refusal at once with `superclaude evidence capture --from` when the Repair rule in `refs/evidence.md` proves the file is new, else with the copy command there, which leaves the file in place.
+Q1b CHECK  After Q1 and each later fix, repair or retry write, before its Q2: `superclaude evidence check --files <every file the task wrote>`; repair a refusal at once with `superclaude evidence capture --from` when the Repair rule in `refs/evidence.md` proves the file is new, else with the copy command there, which leaves the file in place. An `EVIDENCE-H1` refusal is the exception there: never repaired, only reported.
 Q2 DIFF    `git diff "$start"` (tree-ish vs worktree — not `..WORKTREE`, which is not a Git revision).
            Scope to Ti touched files when possible. This is the increment since Q0, including uncommitted prior-task files only if they were edited again.
            Untracked files in the touched set are part of the review package: if the path exists in `$start`, diff vs `git show "$start:<path>"`; else include full new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`). An empty `git diff` with new untracked writes is not `cannot-verify`.
@@ -155,7 +155,7 @@ Q4 VERDICT The parent derives each finding's severity (anchor Read-back, origin,
 Q5 FIX     If Q4 is not compliant: because `minor` and `note` findings never change the verdict, only a confirmed `blocking` finding or a non-finding `cannot-verify` step reaches this fix pass, and a `cannot-verify` with no blocker keeps this same route. The fixer first writes the family probe (`refs/qa.md`, Family probe), then exactly one fix pass, re-run Q2–Q4 once. If still not compliant, the Repair round (confirmed blockers only) and then the retry ladder in refs/retry.md take over.
 Q6 EXTRAS  Detect and run lint/typecheck/tests if present, each through `superclaude evidence capture` (`refs/evidence.md`). Record extras. Never overwrite Q4.
            Advisory test list (optional extra): invoke `> Skill sc:impact-protocol` with `--diff HEAD --tests --output-dir <ledger dir>/impact/<task-id>-tests --caller sc-implement-protocol` and read only `status`, `degraded`, `tests[]` and `selection_source` from its `return-contract.yaml`; copy the `degraded` tokens into the task's notes. Its tests may be added to the extras run, never removed from it; `status: blocked|failed` counts as `graph:absent` and the extras run as before.
-Q6b CHECK  After Q6, before any verdict line: `superclaude evidence check --files <files>` over every file the task wrote and every file the line will cite; repair with `capture --from` or the copy command, by the same rule, so no `evidence=` or `notes@` token names a refused file. A cited summary whose raw bytes are gone is `unavailable`, never a pass.
+Q6b CHECK  After Q6, before any verdict line: `superclaude evidence check --files <files>` over every file the task wrote and every file the line will cite; repair with `capture --from` or the copy command, by the same rule, so no `evidence=` or `notes@` token names a refused file. A cited summary whose raw bytes are gone is `unavailable`, never a pass. An `EVIDENCE-H1` refusal is never repaired here either: leave the file, cite it nowhere and report it.
 Q7 GATE    Apply the Halt table in refs/qa.md and the ladder in refs/retry.md. User acceptance (Ruling): `refs/qa.md` Halt table. Write ledger line(s). Flush before the next task.
 Q8a COMMIT Flag on, no task open, a boundary due: `refs/commit-step.md`; settle it before Q8.
 Q8 NEXT    Only if complete (compliant, or non-compliant plus operator Ruling). Else STOP.
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index a68e6e5cd..63527311d 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -147,7 +147,7 @@ S, the commit set, is the `commit_paths` list of the step 1 `stage-plan` result;
 **Bulky evidence (`bulky-evidence`).** Each line of `detail` is `EVIDENCE-<rule>: <path> ...`. Check, repair, append the one `refused` line, STOP. Until an owner answer is recorded, this run calls neither `stage-plan` nor reconcile again, even when every file was repaired.
 
 - **Cited check**, for every named file before any repair: Grep the ledger and the other `.md` briefs, reviews, advice and notes of the package (legacy: the run folder) for `<file name>:<line number>`. On a hit, or on any later `E-EVIDENCE-CAPTURE cited-evidence: ...` line, repair nothing more, never edit the citing record, append `reason=bulky-evidence-cited` and STOP `E-COMMIT-REFUSED reason=bulky-evidence-cited` with the owner choices. It is never retried automatically.
-- **Repair** an uncited file under `<pkg>/artifacts/` by **Repair** in `refs/evidence.md` (`$start` is the start sha of the member's `start` line, the task is any member): move it with `superclaude evidence capture --from` only when every point there holds; no ledger line changes. Any other file, and every file of a legacy run, is never moved, edited or deleted; a copy does not unblock the commit. Name each file that stays: a later flagged run is refused again until the person deals with it or chooses `abandon`.
+- **Repair** an uncited file under `<pkg>/artifacts/` by **Repair** in `refs/evidence.md` (`$start` is the start sha of the member's `start` line, the task is any member): move it with `superclaude evidence capture --from` only when every point there holds; no ledger line changes. Any other file, and every file of a legacy run, is never moved, edited or deleted; a copy does not unblock the commit. An `EVIDENCE-H1` line follows the exception in that Repair rule: its file is never repaired, whether it is cited or not. Name each file that stays: a later flagged run is refused again until the person deals with it or chooses `abandon`.
 - Append `reason=bulky-evidence` and STOP `E-COMMIT-REFUSED reason=bulky-evidence` with the owner choices. A later flagged run retries when reconcile names `retry`.
 
 ## Reading the verify result
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index a68e6e5cd..63527311d 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -147,7 +147,7 @@ S, the commit set, is the `commit_paths` list of the step 1 `stage-plan` result;
 **Bulky evidence (`bulky-evidence`).** Each line of `detail` is `EVIDENCE-<rule>: <path> ...`. Check, repair, append the one `refused` line, STOP. Until an owner answer is recorded, this run calls neither `stage-plan` nor reconcile again, even when every file was repaired.
 
 - **Cited check**, for every named file before any repair: Grep the ledger and the other `.md` briefs, reviews, advice and notes of the package (legacy: the run folder) for `<file name>:<line number>`. On a hit, or on any later `E-EVIDENCE-CAPTURE cited-evidence: ...` line, repair nothing more, never edit the citing record, append `reason=bulky-evidence-cited` and STOP `E-COMMIT-REFUSED reason=bulky-evidence-cited` with the owner choices. It is never retried automatically.
-- **Repair** an uncited file under `<pkg>/artifacts/` by **Repair** in `refs/evidence.md` (`$start` is the start sha of the member's `start` line, the task is any member): move it with `superclaude evidence capture --from` only when every point there holds; no ledger line changes. Any other file, and every file of a legacy run, is never moved, edited or deleted; a copy does not unblock the commit. Name each file that stays: a later flagged run is refused again until the person deals with it or chooses `abandon`.
+- **Repair** an uncited file under `<pkg>/artifacts/` by **Repair** in `refs/evidence.md` (`$start` is the start sha of the member's `start` line, the task is any member): move it with `superclaude evidence capture --from` only when every point there holds; no ledger line changes. Any other file, and every file of a legacy run, is never moved, edited or deleted; a copy does not unblock the commit. An `EVIDENCE-H1` line follows the exception in that Repair rule: its file is never repaired, whether it is cited or not. Name each file that stays: a later flagged run is refused again until the person deals with it or chooses `abandon`.
 - Append `reason=bulky-evidence` and STOP `E-COMMIT-REFUSED reason=bulky-evidence` with the owner choices. A later flagged run retries when reconcile names `retry`.
 
 ## Reading the verify result
diff --git a/tests/skills/test_implement_evidence.py b/tests/skills/test_implement_evidence.py
index e8c124fd0..d9d19d6ca 100644
--- a/tests/skills/test_implement_evidence.py
+++ b/tests/skills/test_implement_evidence.py
@@ -158,6 +158,21 @@ def test_the_loop_checks_after_q1_and_after_q6():  # STATIC
         assert (MIRROR / name).read_bytes() == (PROTOCOL / name).read_bytes(), name
 
 
+def test_a_broken_summary_header_is_never_repaired():  # STATIC
+    repair = _read("refs/evidence.md").split("**Repair.**", 1)[1].split("Move:", 1)[0]
+    assert "an `EVIDENCE-H1` file is never repaired" in repair
+    assert "Do not move it with `--from`, copy it, or write another capture" in repair
+    skill = _read("SKILL.md")
+    for start, end in (("Q1b CHECK", "Q2 DIFF"), ("Q6b CHECK", "Q7 GATE")):
+        step = skill.split(f"\n{start}", 1)[1].split(f"\n{end}", 1)[0]
+        assert "`EVIDENCE-H1` refusal" in step and "never repaired" in step, start
+    commit = _read("refs/commit-step.md")
+    assert "An `EVIDENCE-H1` line follows the exception" in commit
+    assert "its file is never repaired" in commit
+    for name in ("SKILL.md", "refs/evidence.md", "refs/commit-step.md"):
+        assert (MIRROR / name).read_bytes() == (PROTOCOL / name).read_bytes(), name
+
+
 def test_managed_run_cites_the_summary_of_a_big_test_log(repo):  # noqa: F811
     _package(repo)
     assert _check(repo, "src/a.py").exit_code == 0
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t2-tests-2.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t2-tests-2.md
new file mode 100644
index 000000000..19a33c3a5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t2-tests-2.md
@@ -0,0 +1,8 @@
+argv: uv run pytest tests/skills/test_implement_evidence.py tests/skills/test_task_workspace_lifecycle.py tests/skills/test_implement_commit_rules.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=9 truncated=no
+raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t2-tests-2-20261224T195852Z-da02606b.log sha256=da02606bc32b7bb986789f31d6ddc1a0e0b22993a2a46bd519b25ef366de8624 bytes=784 lines=9 redactions=0
+@@ raw 9-9 sha256=0f1f6e33e8117f520f7ca23d24b22d65910800b5d369565e7573eff6c1d26001
+133 passed, 2 xfailed, 1 warning in 5.97s
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t2-help-2.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t2-help-2.md
new file mode 100644
index 000000000..88862847b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t2-help-2.md
@@ -0,0 +1,24 @@
+argv: uv run superclaude evidence check --help
+exit code: 0
+result: pass
+complete: yes
+summary: kind=command kept=17 of=17 truncated=no
+raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t2-help-2-20261224T195845Z-5bc70932.log sha256=5bc70932a8dc08c166967b197e40c0b5aa37e031da36597b7b99457560e9a811 bytes=813 lines=17 redactions=0
+@@ raw 1-17 sha256=5bc70932a8dc08c166967b197e40c0b5aa37e031da36597b7b99457560e9a811
+Usage: superclaude evidence check [OPTIONS] [PATHS]...
+
+  Refuse bulky evidence. Exits 0 to allow, 1 to refuse, 2 if it cannot decide.
+
+  It also refuses a summary with a missing or wrong header in a package's
+  artifacts folders and in .dev/implement/. A file counts as a summary there
+  when it is a retry extras or attempt file, or has a line outside a code
+  fence that starts "raw: .dev/evidence/", "summary: kind=" or "@@ raw ". No
+  other file is noticed, and neither is one with a planning document's or a
+  source file's name.
+
+Options:
+  --staged       Check the index against HEAD.
+  --range A...B  Check every commit in it.
+  --files        Check the work-tree bytes of PATHS.
+  --exclude REF  With --range: also leave out the commits REF has. Repeatable.
+  --help         Show this message and exit.

Codegraph context
index_state: fresh
checked_at: 2026-12-24T19:34:51Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1701
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1701
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols whose file is not in the diff: none. The only code change is the help text (docstring) of check_command; refs/retry.md defers to the Repair rule of refs/evidence.md.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md b/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md
index 663e9b589..3a4f6af36 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md
@@ -18,7 +18,7 @@ superclaude evidence capture --kind <k> --out <out.md> --owner <owner> -- <comma
 superclaude evidence check --files <path>...
 ```
 
-"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Refused are spool files, generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) and, as `EVIDENCE-H1`, a summary with a missing or wrong header in a package `artifacts` folder or `.dev/implement/`; never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
+"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Refused are spool files, generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) and, as `EVIDENCE-H1`, a summary with a missing or wrong header in a package `artifacts` folder or `.dev/implement/`, where only a retry `extras` or `attempt` file, or a file with a line outside a code fence that starts `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, counts as a summary; never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
 
 **Repair.** Copying is the default: a refused file stays where it is unless git proves that this task created it. Move it only when every point below holds. When a point fails, cannot be run or is in doubt, copy.
 
diff --git a/src/superclaude/cli/evidence/cli.py b/src/superclaude/cli/evidence/cli.py
index 9b85ce702..d84c1ac7e 100644
--- a/src/superclaude/cli/evidence/cli.py
+++ b/src/superclaude/cli/evidence/cli.py
@@ -540,10 +540,11 @@ def _check_files(policy, root: Path, paths) -> tuple[list[str], list[str]]:
 def check_command(staged, span, files, exclude, paths) -> None:
     """Refuse bulky evidence. Exits 0 to allow, 1 to refuse, 2 if it cannot decide.
 
-    It also refuses a missing or wrong summary header in a package's artifacts folders
-    and in .dev/implement/. A summary is not noticed when it has no header line at all
-    and is not a retry extras or attempt file, or when it carries a planning
-    document's name.
+    It also refuses a summary with a missing or wrong header in a package's artifacts
+    folders and in .dev/implement/. A file counts as a summary there when it is a retry
+    extras or attempt file, or has a line outside a code fence that starts
+    "raw: .dev/evidence/", "summary: kind=" or "@@ raw ". No other file is noticed, and
+    neither is one with a planning document's or a source file's name.
     """
     one = staged + (span is not None) + files == 1 and files == bool(paths)
     if not one or (exclude and span is None):
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/evidence.md b/src/superclaude/skills/sc-implement-protocol/refs/evidence.md
index 663e9b589..3a4f6af36 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/evidence.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/evidence.md
@@ -18,7 +18,7 @@ superclaude evidence capture --kind <k> --out <out.md> --owner <owner> -- <comma
 superclaude evidence check --files <path>...
 ```
 
-"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Refused are spool files, generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) and, as `EVIDENCE-H1`, a summary with a missing or wrong header in a package `artifacts` folder or `.dev/implement/`; never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
+"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor stages nothing before Q7 and adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Refused are spool files, generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) and, as `EVIDENCE-H1`, a summary with a missing or wrong header in a package `artifacts` folder or `.dev/implement/`, where only a retry `extras` or `attempt` file, or a file with a line outside a code fence that starts `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, counts as a summary; never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).
 
 **Repair.** Copying is the default: a refused file stays where it is unless git proves that this task created it. Move it only when every point below holds. When a point fails, cannot be run or is in doubt, copy.
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T2.AC1 at=src/superclaude/cli/evidence/cli.py:544 anchor=src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:26 chk=n,y,n,n family=header-limit-overstated fix=say that a summary is noticed only if a line outside a code fence starts with `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, or it is a retry `extras` or `attempt` file, and never under a planning or source file name; narrow the matching sentence at refs/evidence.md:21 in both copies first=A1 origin=new: The help says a missing or wrong header is refused, and its stated limit covers only a summary with "no header line at all". I ran a summary cut off after `complete: yes`, which has four header lines, and it was allowed both in a package `artifacts` folder and in `.dev/implement/`. The wording follows the task brief, but the brief is looser than the code.

Saved-probe re-check hit locations (may be empty): 
src/superclaude/cli/evidence/cli.py:543
src/superclaude/skills/sc-implement-protocol/refs/evidence.md:21
plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md:21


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
