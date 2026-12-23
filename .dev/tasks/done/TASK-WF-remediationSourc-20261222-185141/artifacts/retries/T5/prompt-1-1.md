d39eb50625a4ba5baa0a0d5b79c9155b6d39df8c
Review one task for spec compliance.

Task brief: T5 (Task 5: Update the append contract text and refresh the development copy). Package folder: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/ (plan file TASK-WF-remediationSourc-20261222-185141.md, lines 79-93 hold Task 5; `./artifacts/` in the AC means that folder's artifacts/ subfolder). Covers: REQ-1612003.
Task text: In `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, update the `append` entry of the module docstring (lines 17 to 20 before the change) so it says that `append` removes every block from the target outside fenced code, writes the one block where the first stood (else at the end), and also removes the handed-off header and record lines that sit directly after each removed block, leaving every other line of the target, fenced code included, untouched. Change no code in this task. Then run `make sync-dev` so the generated development copy of the script matches the source (that copy is never edited by hand and never staged) and save the output of the checks to `./artifacts/t5-gates.log`.
Acceptance criteria:
T5.AC1: The docstring names the adjacent-record removal and the untouched fenced code, and the only differences from the previous file in this task are docstring lines.
T5.AC2: `make lint` and `make verify-sync` both pass, and their output is saved to `./artifacts/t5-gates.log`.
T5.AC3: `uv run pytest tests/skills/test_issue_criteria.py -v` still passes after the docstring edit.
T5.AC4: No new mypy errors (R1:M-1): `uv run --extra dev mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` reports no error that is absent from the baseline `./artifacts/t3-mypy-baseline.log` saved before Task 3.
T5.AC5: The status listing shows no path of the generated development copy (it is ignored by version control), and the tracked files it lists are the source script and the test file, with `.dev/tasks` staged.
Evidence available: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-185141/artifacts/t5-gates.log` (sync-dev, make lint, make verify-sync all exit 0; 59 passed), `.../artifacts/t5-mypy.log` (same single error as baseline, line 674 after the shift), `.../artifacts/t3-mypy-baseline.log`. Note: `.dev/tasks` is staged by the orchestrator at the end of the run, after the final review; the staging half of T5.AC5 is checked then, not by this review.
Global constraints: ## Constraints (plan lines 17-21)
- The only product file changed is `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the only test file changed is `tests/skills/test_issue_criteria.py`. The development copy under `.claude/` is refreshed by `make sync-dev` and is never staged or edited by hand.
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, the record format and the JSON summary printed by `append` (`status`, `items`, `replaced`, and `handed_off` when a record is carried) stay unchanged.
- The tests run the real script through the `run(...)` helper of `tests/skills/test_issue_criteria.py` and build criteria files with its `_block(tmp_path)` helper, which gives three items with ids `REQ-899001` to `REQ-899003`.
Start sha: d39eb50625a4ba5baa0a0d5b79c9155b6d39df8c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
index 48898277a..3396e7b54 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -17,7 +17,10 @@ Usage:
     issue_criteria.py append --criteria <file> --to <file>
         Verify the criteria file, remove every block from the target (outside
         fenced code) and write the one block where the first stood, else at the
-        end. Prints ``{"status": "appended", "items": n, "replaced": k}``.
+        end. It also removes the handed-off header and record lines that sit
+        directly after each removed block; every other line of the target,
+        fenced code included, is left as it was.
+        Prints ``{"status": "appended", "items": n, "replaced": k}``.
     issue_criteria.py verify --document <file>
         Check one block and print ``{"status": "verified", "issue": N, "items": n}``.
 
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
