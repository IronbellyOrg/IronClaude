a3e7fd48e682a1f780ecd55794e73195a2ea37ee
Review one task for spec compliance.

Task brief: ## Task 1: Add the review surface and the held-count line to the RE-REVIEW prompt

Edit `src/superclaude/rules/prompts/document_review_loop_prompts.md` only. Read pull request 1048's wording in Review Loop bullet 5 of `src/superclaude/commands/spec-panel.md` ("Re-review output") and carry the same contract into the RE-REVIEW prompt. Do not touch the command file.

- In the re-review core (the bullet list between the ROLE table and the quoted Re-review brief), add one bullet named "Review surface and held count", placed before the "Self-check before the verdict" bullet. It states: the review surface is the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings; the rest of the document is read-only context that cannot widen the surface; each finding carries `origin=changed` or `origin=unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it; a finding outside the surface is never blocking; an empty diff leaves every prior blocking finding open and still counts as a review; a re-review with no open blocking finding ends with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where N counts the critical or major findings deferred, demoted or withdrawn in this review and zero is written as 0.
- In the quoted Re-review brief (one line, no double quote inside), add one short sentence that restates the surface and the coverage line, and keep every existing phrase of that brief.
- Leave the line that follows the Re-review brief (the Findings-block line for re-reviews) exactly where it is, immediately after the brief line.

Acceptance criteria:
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` contains the exact strings `the hunks changed against`, `plus the prior blocking findings`, `scoped PASS: changed lines + prior blockers`, `; <N> critical or major finding(s) deferred, demoted or withdrawn` and `zero is written as 0`, and the new text sits inside the RE-REVIEW prompt section only.
- `uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py -q` exits 0: the three insertion lines still follow their brief lines, the Re-review brief still matches the quoted-line pattern and still holds "never fail the review", "not a minimum number of findings", "return incomplete" and "do not start another review".
- `tests/skills/test_review_brief_placement.py::test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it` is expected to fail until Task 3 mirrors the file; no other test in that file fails because of this edit.
- `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` show no change in `git diff`.

AC ids:
T1.AC1: `src/superclaude/rules/prompts/document_review_loop_prompts.md` contains the exact strings `the hunks changed against`, `plus the prior blocking findings`, `scoped PASS: changed lines + prior blockers`, `; <N> critical or major finding(s) deferred, demoted or withdrawn` and `zero is written as 0`, and the new text sits inside the RE-REVIEW prompt section only.
T1.AC2: `uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py -q` exits 0: the three insertion lines still follow their brief lines, the Re-review brief still matches the quoted-line pattern and still holds "never fail the review", "not a minimum number of findings", "return incomplete" and "do not start another review".
T1.AC3: `tests/skills/test_review_brief_placement.py::test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it` is expected to fail until Task 3 mirrors the file; no other test in that file fails because of this edit.
T1.AC4: `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` show no change in `git diff`.
Global constraints: ## Constraints

- Do exactly what the accuracy check in `.dev/issues/1003/accuracy-check.md` says remains: the shared prompt file and the one loop test. Do not redo the command-file fold of pull request 1048: leave `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` unchanged.
- Allowed files: `src/superclaude/rules/prompts/document_review_loop_prompts.md`, its tracked byte copy `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, the new `tests/review/test_review_loop_end_to_end.py`, the existing `tests/skills/test_spec_panel_review_loop.py`, and this package. The plugin prompt copy is not on the issue's allowed list; it is included because `tests/skills/test_review_brief_placement.py` (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) requires it to be byte-equal to the source copy, so editing only the source copy breaks that test. Record this addition in the evidence file of Task 6.
- Prose only for the prompt file: keep the cap (2 fix cycles, 3 reviews), the grading rules, the findings-v1 and fixmap-v1 formats and the review-panel paragraph as they are. Port nothing from stoprule or the archived diffgate program.
- Do not change the review engine (`src/superclaude/cli/review/`), the reflect contract 1.9.0 stable fields, the tier file or the panel templates. If the no-fourth-review proof needs a production edit outside the allowed files, stop that task, write the need into the evidence file of Task 6 for the pull request body, and do not widen the scope.
- A brief inside the prompt file is a single quoted line that may hold no double quote character (`tests/skills/test_review_prompt_overrides.py` matches it with the pattern `- <label>: "([^"]+)"`), and it may not use quota, any-severity-FAIL, assume-defects or apply-all wording.
- The prompt file may not contain the text `src/superclaude` (`tests/review/test_review_rules_text.py`).
- Never stage anything under `.claude/`; `make sync-dev` output there is not a deliverable.
- Run Python through `uv run`. Changed-line budget for the whole change: under 400 lines (an estimate to check in Task 6, not a verified size).
Start sha: a3e7fd48e682a1f780ecd55794e73195a2ea37ee
Diff against the start snapshot: 
diff --git a/src/superclaude/rules/prompts/document_review_loop_prompts.md b/src/superclaude/rules/prompts/document_review_loop_prompts.md
index 12987d82f..4c10daa8d 100644
--- a/src/superclaude/rules/prompts/document_review_loop_prompts.md
+++ b/src/superclaude/rules/prompts/document_review_loop_prompts.md
@@ -34,7 +34,7 @@ Write `review: 1 of 3` once, as the first line of the report.
 
 ### RE-REVIEW prompt
 
-Follow the re-review core below in order (roles, Step 1, review number, self-check), then use this brief.
+Follow the re-review core below in order (roles, Step 1, review number, review surface and held count, self-check), then use this brief.
 
 | ROLE | FILE VALUE | MEANING |
 |---|---|---|
@@ -43,9 +43,10 @@ Follow the re-review core below in order (roles, Step 1, review number, self-che
 | PRIOR | the `--re-review` file | the previous review report |
 - **Step 1, the evidence block**, before any finding. Roles are fixed: never infer a role from reading order or from memory. Run `diff -w BASELINE CANDIDATE` and copy the changed lines verbatim under `BEFORE (baseline)` (lines starting `<`) and `AFTER (candidate)` (lines starting `>`). Decide each prior blocking finding marked resolved as resolved or regressed by comparing its defect with the AFTER text only. If the diff is empty, every prior blocking finding stays open.
 - **Review number**: N is the number in PRIOR's `review: N of 3` header plus 1. Write `review: N of 3` once, as the first line of the report. Example: a prior `review: 2 of 3` gives `review: 3 of 3`. Use no other header variant.
+- **Review surface and held count**: the review surface is the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings; the rest of the document is read-only context that cannot widen that surface, so an unchanged line is reviewed only when a changed hunk breaks it. Tag each finding `origin=changed` or `origin=unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it, and a finding outside the surface is never blocking. An empty diff leaves every prior blocking finding open and still counts as a review. A re-review with no open blocking finding ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where `<N>` counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0).
 - **Self-check before the verdict**, when commands can be run: `grep -nF` each quoted AFTER line (without its `>`) in CANDIDATE and each quoted BEFORE line (without its `<`) in BASELINE. If any quote is not found, you swapped roles: redo Step 1. A PASS requires the AFTER text to be consistent with every requirement that depends on it.
 
-- Re-review brief: "Review the revised candidate {{CANDIDATE}} (sha256 of the file) against {{BASELINE}}, the spec as it was before the revision (sha256 of the file), using prior report {{PRIOR}} (sha256 of the file), review {{N}} of 3, where N is the prior report's review number plus 1. Do Step 1, the evidence block, before any finding. Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Run the self-check before the verdict. Do not edit the candidate and do not start another review. State what you covered."
+- Re-review brief: "Review the revised candidate {{CANDIDATE}} (sha256 of the file) against {{BASELINE}}, the spec as it was before the revision (sha256 of the file), using prior report {{PRIOR}} (sha256 of the file), review {{N}} of 3, where N is the prior report's review number plus 1. Do Step 1, the evidence block, before any finding. Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Review only the hunks changed against the baseline plus the prior blocking findings, tag each finding origin=changed or origin=unchanged, and when no blocking finding is open end with the scoped PASS coverage line and its held count, as the Review surface and held count step says. Run the self-check before the verdict. Do not edit the candidate and do not start another review. State what you covered."
 - **Findings block**: end the report with the findings block described under "Findings block" below: one line per finding you report and one prior line per prior blocking finding.
 
 ### REVISE prompt

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/t1-checks.log (full contents) ---
# T1 acceptance checks (task-owned evidence)
grep -nF "the hunks changed against" -> lines: 46 49 
grep -nF "plus the prior blocking findings" -> lines: 46 49 
grep -nF "scoped PASS: changed lines + prior blockers" -> lines: 46 
grep -nF "; <N> critical or major finding(s) deferred, demoted or withdrawn" -> lines: 46 
grep -nF "zero is written as 0" -> lines: 46 
section bounds: RE-REVIEW prompt heading line 35, REVISE prompt heading line 52
$ uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py -q

============================== 35 passed in 0.59s ==============================
$ uv run pytest tests/skills/test_review_brief_placement.py -q (the plugin byte-equality test is expected red until Task 3)
FAILED tests/skills/test_review_brief_placement.py::test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it
========================= 1 failed, 4 passed in 0.43s ==========================
$ git diff --stat HEAD -- src/superclaude/commands/spec-panel.md plugins/superclaude/commands/spec-panel.md   (output follows, empty means unchanged)
(end of the spec-panel diff output)
$ git diff --stat HEAD -- src plugins tests
 src/superclaude/rules/prompts/document_review_loop_prompts.md | 5 +++--
 1 file changed, 3 insertions(+), 2 deletions(-)


Codegraph context
index_state: stale
checked_at: 2026-12-02T13:10:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1003
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1003
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor: no dependent outside the touched set was found that the diff leaves unreached (documentation and test-pin files only; the pin tests tests/review/test_review_rules_text.py, tests/skills/test_review_prompt_overrides.py, tests/skills/test_review_brief_placement.py read the prompt file).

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
