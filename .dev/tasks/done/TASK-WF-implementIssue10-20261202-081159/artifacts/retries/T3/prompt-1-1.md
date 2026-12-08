24252bef0276c5378773842d2454419d205cea32
Review one task for spec compliance.

Task brief: ## Task 3: Copy the prompt file byte for byte to the plugin and add one static pin test

Depends on: Task 2

Make `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` a byte copy of `src/superclaude/rules/prompts/document_review_loop_prompts.md` (use `cp`, then `cmp`). Then add one parametrized test to the existing `tests/skills/test_spec_panel_review_loop.py`, following that file's own conventions (read it first: it already parametrizes over `SPEC_PANELS`, uses `_REPO` and plain string assertions). The new test is parametrized over the source and plugin prompt files and asserts that each copy holds the review-surface phrases, the coverage line `scoped PASS: changed lines + prior blockers` before its `; <N> critical or major finding(s) deferred, demoted or withdrawn` extension, `zero is written as 0`, `the changed hunk` and `declined <id>`.

Acceptance criteria:
- `cmp src/superclaude/rules/prompts/document_review_loop_prompts.md plugins/superclaude/rules/prompts/document_review_loop_prompts.md` prints nothing and exits 0.
- `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_brief_placement.py tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/skills/test_spec_panel_diffgate_fold.py -q` exits 0, including the plugin byte-equality test that Task 1 left failing.
- Removing the held-count line from either copy of the prompt file makes the new test fail for that copy (check once by hand and restore the file; the check is not part of the committed change).
- `tests/skills/test_spec_panel_diffgate_fold.py` is unchanged and its 16 cases still pass.

AC ids:
T3.AC1: `cmp src/superclaude/rules/prompts/document_review_loop_prompts.md plugins/superclaude/rules/prompts/document_review_loop_prompts.md` prints nothing and exits 0.
T3.AC2: `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_brief_placement.py tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/skills/test_spec_panel_diffgate_fold.py -q` exits 0, including the plugin byte-equality test that Task 1 left failing.
T3.AC3: Removing the held-count line from either copy of the prompt file makes the new test fail for that copy (check once by hand and restore the file; the check is not part of the committed change).
T3.AC4: `tests/skills/test_spec_panel_diffgate_fold.py` is unchanged and its 16 cases still pass.
Global constraints: ## Constraints

- Do exactly what the accuracy check in `.dev/issues/1003/accuracy-check.md` says remains: the shared prompt file and the one loop test. Do not redo the command-file fold of pull request 1048: leave `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` unchanged.
- Allowed files: `src/superclaude/rules/prompts/document_review_loop_prompts.md`, its tracked byte copy `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, the new `tests/review/test_review_loop_end_to_end.py`, the existing `tests/skills/test_spec_panel_review_loop.py`, and this package. The plugin prompt copy is not on the issue's allowed list; it is included because `tests/skills/test_review_brief_placement.py` (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) requires it to be byte-equal to the source copy, so editing only the source copy breaks that test. Record this addition in the evidence file of Task 6.
- Prose only for the prompt file: keep the cap (2 fix cycles, 3 reviews), the grading rules, the findings-v1 and fixmap-v1 formats and the review-panel paragraph as they are. Port nothing from stoprule or the archived diffgate program.
- Do not change the review engine (`src/superclaude/cli/review/`), the reflect contract 1.9.0 stable fields, the tier file or the panel templates. If the no-fourth-review proof needs a production edit outside the allowed files, stop that task, write the need into the evidence file of Task 6 for the pull request body, and do not widen the scope.
- A brief inside the prompt file is a single quoted line that may hold no double quote character (`tests/skills/test_review_prompt_overrides.py` matches it with the pattern `- <label>: "([^"]+)"`), and it may not use quota, any-severity-FAIL, assume-defects or apply-all wording.
- The prompt file may not contain the text `src/superclaude` (`tests/review/test_review_rules_text.py`).
- Never stage anything under `.claude/`; `make sync-dev` output there is not a deliverable.
- Run Python through `uv run`. Changed-line budget for the whole change: under 400 lines (an estimate to check in Task 6, not a verified size).
Start sha: 24252bef0276c5378773842d2454419d205cea32
Diff against the start snapshot: 
diff --git a/plugins/superclaude/rules/prompts/document_review_loop_prompts.md b/plugins/superclaude/rules/prompts/document_review_loop_prompts.md
index 12987d82f..0cbd20806 100644
--- a/plugins/superclaude/rules/prompts/document_review_loop_prompts.md
+++ b/plugins/superclaude/rules/prompts/document_review_loop_prompts.md
@@ -34,7 +34,7 @@ Write `review: 1 of 3` once, as the first line of the report.
 
 ### RE-REVIEW prompt
 
-Follow the re-review core below in order (roles, Step 1, review number, self-check), then use this brief.
+Follow the re-review core below in order (roles, Step 1, review number, review surface and held count, self-check), then use this brief.
 
 | ROLE | FILE VALUE | MEANING |
 |---|---|---|
@@ -43,14 +43,15 @@ Follow the re-review core below in order (roles, Step 1, review number, self-che
 | PRIOR | the `--re-review` file | the previous review report |
 - **Step 1, the evidence block**, before any finding. Roles are fixed: never infer a role from reading order or from memory. Run `diff -w BASELINE CANDIDATE` and copy the changed lines verbatim under `BEFORE (baseline)` (lines starting `<`) and `AFTER (candidate)` (lines starting `>`). Decide each prior blocking finding marked resolved as resolved or regressed by comparing its defect with the AFTER text only. If the diff is empty, every prior blocking finding stays open.
 - **Review number**: N is the number in PRIOR's `review: N of 3` header plus 1. Write `review: N of 3` once, as the first line of the report. Example: a prior `review: 2 of 3` gives `review: 3 of 3`. Use no other header variant.
+- **Review surface and held count**: the review surface is the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings; the rest of the document is read-only context that cannot widen that surface, so an unchanged line is reviewed only when a changed hunk breaks it. Tag each finding `origin=changed` or `origin=unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it, and a finding outside the surface is never blocking. An empty diff leaves every prior blocking finding open and still counts as a review. A re-review with no open blocking finding ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where `<N>` counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0).
 - **Self-check before the verdict**, when commands can be run: `grep -nF` each quoted AFTER line (without its `>`) in CANDIDATE and each quoted BEFORE line (without its `<`) in BASELINE. If any quote is not found, you swapped roles: redo Step 1. A PASS requires the AFTER text to be consistent with every requirement that depends on it.
 
-- Re-review brief: "Review the revised candidate {{CANDIDATE}} (sha256 of the file) against {{BASELINE}}, the spec as it was before the revision (sha256 of the file), using prior report {{PRIOR}} (sha256 of the file), review {{N}} of 3, where N is the prior report's review number plus 1. Do Step 1, the evidence block, before any finding. Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Run the self-check before the verdict. Do not edit the candidate and do not start another review. State what you covered."
+- Re-review brief: "Review the revised candidate {{CANDIDATE}} (sha256 of the file) against {{BASELINE}}, the spec as it was before the revision (sha256 of the file), using prior report {{PRIOR}} (sha256 of the file), review {{N}} of 3, where N is the prior report's review number plus 1. Do Step 1, the evidence block, before any finding. Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Review only the hunks changed against the baseline plus the prior blocking findings, tag each finding origin=changed or origin=unchanged, and when no blocking finding is open end with the scoped PASS coverage line and its held count, as the Review surface and held count step says. Run the self-check before the verdict. Do not edit the candidate and do not start another review. State what you covered."
 - **Findings block**: end the report with the findings block described under "Findings block" below: one line per finding you report and one prior line per prior blocking finding.
 
 ### REVISE prompt
 
-- Revise brief: "Repair only the blocking findings {{IDS}} in the revised candidate {{CANDIDATE}}. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. Report the byte size before and after, and the bytes added and deleted per finding id. Leave minor and Medium findings alone. Return the candidate once and do not award yourself a PASS."
+- Revise brief: "Repair only the blocking findings {{IDS}} in the revised candidate {{CANDIDATE}}. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. Report the byte size before and after, and the bytes added and deleted per finding id. End your output with the fix map: for each blocking finding id you applied, name the changed hunk you edited inside the reason of that id's line; for each id you did not apply, write a line with the action rejected (the only actions are applied and rejected, never declined) whose reason starts with declined <id> and says why it was declined, so a re-review can see which changed hunk answers which finding. Leave minor and Medium findings alone. Return the candidate once and do not award yourself a PASS."
 - **Fix map**: end your output with the fix map described under "Fix map" below.
 
 ### Findings block
@@ -63,7 +64,7 @@ The last section of every review report is `## Findings block`: one fenced code
 
 ### Fix map
 
-The reviser ends its output with `## Fix map`: one fenced code block whose info string is `fixmap-v1`, one JSON object per line, `{"id": "L3", "action": "applied", "reason": "<one sentence>"}`, with action applied or rejected, one line per blocking id in the brief.
+The reviser ends its output with `## Fix map`: one fenced code block whose info string is `fixmap-v1`, one JSON object per line, `{"id": "L3", "action": "applied", "reason": "<one sentence>"}`, with action applied or rejected, one line per blocking id in the brief. An applied line's one-sentence reason names the changed hunk the reviser edited; a rejected line's reason starts with `declined <id>` and says why it was declined, so a re-review can see which changed hunk answers which finding.
 
 ### Review panel
 
diff --git a/tests/skills/test_spec_panel_review_loop.py b/tests/skills/test_spec_panel_review_loop.py
index 918bf0149..91777f895 100644
--- a/tests/skills/test_spec_panel_review_loop.py
+++ b/tests/skills/test_spec_panel_review_loop.py
@@ -156,6 +156,34 @@ def test_t9_section_names_no_source_path(rel):
     assert "src/superclaude" not in _section(rel)
 
 
+PROMPT_FILES = (
+    "src/superclaude/rules/prompts/document_review_loop_prompts.md",
+    "plugins/superclaude/rules/prompts/document_review_loop_prompts.md",
+)
+PROMPT_FOLD_PHRASES = (
+    "the hunks changed against",
+    "plus the prior blocking findings",
+    "read-only context that cannot widen that surface",
+    "a finding outside the surface is never blocking",
+    "zero is written as 0",
+    "the changed hunk",
+    "declined <id>",
+)
+
+
+@pytest.mark.parametrize("rel", PROMPT_FILES)
+def test_t11_prompt_file_carries_the_diffgate_fold(rel):
+    # Issue 1003: the shared review/revise prompts hold the same three contracts as bullets 5 and 6 above.
+    text = _flat((_REPO / rel).read_text(encoding="utf-8"))
+    line = "`scoped PASS: changed lines + prior blockers`"
+    extension = "; <N> critical or major finding(s) deferred, demoted or withdrawn"
+    assert line in text
+    assert extension in text
+    assert text.index(line) < text.index(extension)
+    for phrase in PROMPT_FOLD_PHRASES:
+        assert phrase in text, phrase
+
+
 @pytest.mark.parametrize("rel", HOW_WE_WORK)
 @pytest.mark.parametrize(
     "literal", ("--re-review", "--baseline", "save a copy of the PRD")

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/t3-checks.log (full contents) ---
# T3 acceptance checks (task-owned evidence)
$ cmp src prompt file vs plugin prompt file   (output follows, empty means byte-equal)
cmp exit code: 0
$ uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_brief_placement.py tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/skills/test_spec_panel_diffgate_fold.py -q

============================= 102 passed in 1.16s ==============================
$ the new test alone
============================== 2 passed in 0.09s ===============================
# mutation check by hand: replace the coverage line in ONE copy, run the new test, restore the file
mutated src copy:
FAILED tests/skills/test_spec_panel_review_loop.py::test_t11_prompt_file_carries_the_diffgate_fold[src/superclaude/rules/prompts/document_review_loop_prompts.md]
========================= 1 failed, 1 passed in 0.11s ==========================
restored src copy: byte-equal to the backup
mutated plugin copy:
FAILED tests/skills/test_spec_panel_review_loop.py::test_t11_prompt_file_carries_the_diffgate_fold[plugins/superclaude/rules/prompts/document_review_loop_prompts.md]
========================= 1 failed, 1 passed in 0.11s ==========================
restored plugin copy: byte-equal to the backup
after restore: src and plugin copies byte-equal
$ git diff --stat HEAD -- tests/skills/test_spec_panel_diffgate_fold.py   (empty output means unchanged)
(end of the diffgate_fold diff output)
$ uv run pytest tests/skills/test_spec_panel_diffgate_fold.py -q
============================== 16 passed in 0.06s ==============================
$ git diff --stat HEAD -- src plugins tests
 .../rules/prompts/document_review_loop_prompts.md  |  9 +++----
 tests/skills/test_spec_panel_review_loop.py        | 28 ++++++++++++++++++++++
 2 files changed, 33 insertions(+), 4 deletions(-)
 M plugins/superclaude/rules/prompts/document_review_loop_prompts.md


Codegraph context
index_state: stale
checked_at: 2026-12-02T13:10:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1003
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1003
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor: no dependent outside the touched set was found that the diff leaves unreached (documentation and test-pin files only; the pin tests tests/review/test_review_rules_text.py, tests/skills/test_review_prompt_overrides.py, tests/skills/test_review_brief_placement.py read the prompt file).

Evidence index (where each AC outcome shows in the task-owned evidence log; a location aid for citations, not a claim; check it against the log itself):
T3.AC1: cmp result at ./artifacts/t3-checks.log:2-3
T3.AC2: pytest result at ./artifacts/t3-checks.log:6
T3.AC3: mutation check at ./artifacts/t3-checks.log:9-18
T3.AC4: diffgate_fold diff and result at ./artifacts/t3-checks.log:19-22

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
