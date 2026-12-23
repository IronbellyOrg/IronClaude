45b66e47e6655c81cf0d24bf9f68ee9c06538007
Review one task for spec compliance.

Task brief: ## Task 13: Tell the final archive reviewer to skip the After merge section

Depends on: Task 10

Covers: REQ-1454004

Source section: `./source.md` section 6 (second bullet). Files: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` and its twin `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` (outside the allowed paths, decision D-3; the two are byte-equal today); a test in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R7 (third content paragraph).

Near line 55 (the final archive review, which "verifies every task's AC against the real files") add one sentence for the full-plan final reviewer: a `## After merge` section of the plan is skipped, because its bullets are checks that cannot run before merge and are not task acceptance criteria. Line 10 (the `E-MANAGED-REVIEW-FAIL` refusal) and every other line stay unchanged. Copy the file to the plugin twin.

Test `test_managed_workspace_final_review_skips_the_after_merge_section`: the sentence is present in both copies and line 10's refusal wording is unchanged.

Acceptance criteria:
- The test passes and fails on the unchanged file; the existing managed-workspace and archive tests (`tests/skills/test_workflow_archive.py`, `tests/skills/test_task_workspace_lifecycle.py`) pass.
- The two copies of `managed-workspace.md` are byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:55

AC ids (source order):
T13.AC1: The test passes and fails on the unchanged file; the existing managed-workspace and archive tests (`tests/skills/test_workflow_archive.py`, `tests/skills/test_task_workspace_lifecycle.py`) pass.
T13.AC2: The two copies of `managed-workspace.md` are byte-equal.
T13.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:55
Global constraints: ## Constraints
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.
Start sha: 45b66e47e6655c81cf0d24bf9f68ee9c06538007
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md b/plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
index feac5119b..dde3e52bb 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
@@ -52,7 +52,7 @@ Archive gate, **every attempt** (N=1, resume, retry; an earlier FINAL never coun
 1. Join every delegated writer / background task. Nothing may still be writing the package or delivery files. Then, only when `<pkg>/artifacts/commits.md` exists (a Read of that path; without the file no boundary can be eligible, so a run without `--commit-tasks` adds no Bash call), run `vcs reconcile --ledger <pkg>/progress.md --sidecar <pkg>/artifacts/commits.md --run-dir <pkg> --package <pkg> --flag on|off` (`refs/commit-step.md`; `on` only when this invocation carries `--commit-tasks`) and read the boundaries from its JSON; a due boundary is found from the ledger anchors, and the gate never prepares a commit. While a due, pending, refused or uncertain boundary exists (an out-of-protocol one counts too: `refs/commit-step.md`, "Settle before advance"), STOP `E-ARCHIVE-BLOCKED reason=unsettled-boundary` before any move: nothing is moved, no FINAL line is written, no record is added to the task ledger, and the owner choices in `refs/commit-step.md` settle it. A `refused` reconcile stops with the code `refs/commit-step.md` names for it, also before any move.
 2. `--skip-final-review` → no FINAL and no archive: STOP `E-ARCHIVE-BLOCKED` (`--skip-final-review` prevents archiving a managed package).
 3. State: `uv run --no-project python "<skill base>/scripts/archive_workspace.py" --root "<checkout>" --package "<checkout>/.dev/tasks/to-do/<slug>" --print-state` → JSON `{"status": "state", "state": "<sha256>", "files": [...]}` (the plan/source/delivery-file digest; `files` = every repo-relative path named in a ledger `files=` field, so list every delivery file there). Failure → STOP `E-ARCHIVE-BLOCKED` with the helper's code.
-4. One independent reviewer (always a Task subagent, even N=1; `refs/qa.md` isolation rules) gets the current full plan, the full ledger, and the current contents of each listed delivery file. Pass absolute paths (include the package root so `./artifacts/` tokens resolve) or inline contents; the reviewer must read the real current files. It verifies every task's AC against the real files and returns `pass` or `issues` with `path:line` evidence. Missing or unverifiable evidence → `issues`, as `refs/qa.md` (Managed FINAL review) defines it. For a user-accepted gap, verify the current outcome still matches the recorded scoped acceptance and cite the unmet AC honestly; any new or changed unaccepted gap → `issues`. Do not mark unmet AC as met or change the non-compliant task verdict. The reviewer applies the FINAL derived test of `refs/qa.md`: a notes entry whose answers are all `no` is never `issues`, and a notes entry with a confirmed `yes` is `issues`.
+4. One independent reviewer (always a Task subagent, even N=1; `refs/qa.md` isolation rules) gets the current full plan, the full ledger, and the current contents of each listed delivery file. Pass absolute paths (include the package root so `./artifacts/` tokens resolve) or inline contents; the reviewer must read the real current files. It verifies every task's AC against the real files and returns `pass` or `issues` with `path:line` evidence. It skips a `## After merge` section of the plan: its bullets are checks that cannot run before merge and are not task acceptance criteria. Missing or unverifiable evidence → `issues`, as `refs/qa.md` (Managed FINAL review) defines it. For a user-accepted gap, verify the current outcome still matches the recorded scoped acceptance and cite the unmet AC honestly; any new or changed unaccepted gap → `issues`. Do not mark unmet AC as met or change the non-compliant task verdict. The reviewer applies the FINAL derived test of `refs/qa.md`: a notes entry whose answers are all `no` is never `issues`, and a notes entry with a confirmed `yes` is `issues`.
 5. Re-run step 3. If `state` changed during the review, discard the result and repeat from step 1. Otherwise append (after all task lines and the latest `PLAN:` pin):
 
 ```
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md b/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
index feac5119b..dde3e52bb 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md
@@ -52,7 +52,7 @@ Archive gate, **every attempt** (N=1, resume, retry; an earlier FINAL never coun
 1. Join every delegated writer / background task. Nothing may still be writing the package or delivery files. Then, only when `<pkg>/artifacts/commits.md` exists (a Read of that path; without the file no boundary can be eligible, so a run without `--commit-tasks` adds no Bash call), run `vcs reconcile --ledger <pkg>/progress.md --sidecar <pkg>/artifacts/commits.md --run-dir <pkg> --package <pkg> --flag on|off` (`refs/commit-step.md`; `on` only when this invocation carries `--commit-tasks`) and read the boundaries from its JSON; a due boundary is found from the ledger anchors, and the gate never prepares a commit. While a due, pending, refused or uncertain boundary exists (an out-of-protocol one counts too: `refs/commit-step.md`, "Settle before advance"), STOP `E-ARCHIVE-BLOCKED reason=unsettled-boundary` before any move: nothing is moved, no FINAL line is written, no record is added to the task ledger, and the owner choices in `refs/commit-step.md` settle it. A `refused` reconcile stops with the code `refs/commit-step.md` names for it, also before any move.
 2. `--skip-final-review` → no FINAL and no archive: STOP `E-ARCHIVE-BLOCKED` (`--skip-final-review` prevents archiving a managed package).
 3. State: `uv run --no-project python "<skill base>/scripts/archive_workspace.py" --root "<checkout>" --package "<checkout>/.dev/tasks/to-do/<slug>" --print-state` → JSON `{"status": "state", "state": "<sha256>", "files": [...]}` (the plan/source/delivery-file digest; `files` = every repo-relative path named in a ledger `files=` field, so list every delivery file there). Failure → STOP `E-ARCHIVE-BLOCKED` with the helper's code.
-4. One independent reviewer (always a Task subagent, even N=1; `refs/qa.md` isolation rules) gets the current full plan, the full ledger, and the current contents of each listed delivery file. Pass absolute paths (include the package root so `./artifacts/` tokens resolve) or inline contents; the reviewer must read the real current files. It verifies every task's AC against the real files and returns `pass` or `issues` with `path:line` evidence. Missing or unverifiable evidence → `issues`, as `refs/qa.md` (Managed FINAL review) defines it. For a user-accepted gap, verify the current outcome still matches the recorded scoped acceptance and cite the unmet AC honestly; any new or changed unaccepted gap → `issues`. Do not mark unmet AC as met or change the non-compliant task verdict. The reviewer applies the FINAL derived test of `refs/qa.md`: a notes entry whose answers are all `no` is never `issues`, and a notes entry with a confirmed `yes` is `issues`.
+4. One independent reviewer (always a Task subagent, even N=1; `refs/qa.md` isolation rules) gets the current full plan, the full ledger, and the current contents of each listed delivery file. Pass absolute paths (include the package root so `./artifacts/` tokens resolve) or inline contents; the reviewer must read the real current files. It verifies every task's AC against the real files and returns `pass` or `issues` with `path:line` evidence. It skips a `## After merge` section of the plan: its bullets are checks that cannot run before merge and are not task acceptance criteria. Missing or unverifiable evidence → `issues`, as `refs/qa.md` (Managed FINAL review) defines it. For a user-accepted gap, verify the current outcome still matches the recorded scoped acceptance and cite the unmet AC honestly; any new or changed unaccepted gap → `issues`. Do not mark unmet AC as met or change the non-compliant task verdict. The reviewer applies the FINAL derived test of `refs/qa.md`: a notes entry whose answers are all `no` is never `issues`, and a notes entry with a confirmed `yes` is `issues`.
 5. Re-run step 3. If `state` changed during the review, discard the result and repeat from step 1. Otherwise append (after all task lines and the latest `PLAN:` pin):
 
 ```
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 4a9d8b548..f0c3da1cb 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -4268,6 +4268,27 @@ def test_shared_prompt_scopes_regraded_to_simple_workflow_rereviews():
     assert rm._PRIOR_STATUSES == findings.PRIOR_STATUSES + ("regraded",)
 
 
+def test_managed_workspace_final_review_skips_the_after_merge_section():
+    rel = "skills/sc-implement-protocol/refs/managed-workspace.md"
+    copies = [
+        (_REPO / root / rel).read_text(encoding="utf-8")
+        for root in ("src/superclaude", "plugins/superclaude")
+    ]
+    assert copies[0] == copies[1]
+    text = copies[0]
+    assert (
+        "It skips a `## After merge` section of the plan: its bullets are checks that "
+        "cannot run before merge and are not task acceptance criteria."
+    ) in text
+    # the refusal wording of line 10 is unchanged
+    assert (
+        "A contract that carries `review_verdict: FAIL` is refused before any write and "
+        "before the ledger step with STOP `E-MANAGED-REVIEW-FAIL`, which prints the "
+        "`open_blockers` ids from that contract (the plan still has blocking review "
+        "findings; repair it with `/sc:workflow`, do not run it)."
+    ) in text
+
+
 def test_skill_wave_4_names_the_two_exceptions():
     (para,) = [x for x in _skill().split("\n") if x.startswith("Final step of plan")]
     para = _squash(para)

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- managed-workspace.md, archive gate step 4 (the final reviewer): one sentence added after "returns pass or issues with path:line evidence". Line 10 (the E-MANAGED-REVIEW-FAIL refusal) and every other line are unchanged; the new test pins line 10's wording.
- Readers: the final-review subagent prompt of any managed run (text only, no script reads this sentence), tests/skills/test_workflow_archive.py and tests/skills/test_task_workspace_lifecycle.py (pass with the whole remediation test file: 614 passed, 1 xfailed). The two copies were byte-equal at HEAD and are byte-equal now.
- The new test fails against the Task 13 start text (checked by restoring it temporarily) and passes now.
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
