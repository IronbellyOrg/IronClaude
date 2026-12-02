4ea860dadc80b9f2bd77a3b42e387b8f2c116d6b
Review one task for spec compliance.

Task brief: ## Task 2: Make the REVISE prompt and the Fix map name the changed hunk and the declined reason

Depends on: Task 1

Edit `src/superclaude/rules/prompts/document_review_loop_prompts.md` only, after Task 1. Read Review Loop bullet 6 ("Reviser contract") of `src/superclaude/commands/spec-panel.md` and carry its fix-map clause into the REVISE prompt.

- In the quoted Revise brief (one line, no double quote inside), add one sentence: end the output with the fix map; for each blocking finding id applied, name inside the reason of that id's line the changed hunk edited; for each id not applied, write a line with the action `rejected` (the fix-map actions are `applied` and `rejected` only, never `declined`; `superclaude.cli.review.findings.parse_fixmap` refuses any other action, `ACTIONS` at `src/superclaude/cli/review/findings.py:24`) whose reason starts with `declined <id>` and says why it was declined.
- In the Fix map paragraph (the one that begins "The reviser ends its output with `## Fix map`"), extend it so an applied line's one-sentence reason names the changed hunk, and a rejected line's reason says why it was declined, so a re-review can see which changed hunk answers which finding. Keep the paragraph's first words, the `fixmap-v1` info string and the example line `{"id": "L3", "action": "applied", "reason": "<one sentence>"}` unchanged, and keep one blank line after the paragraph.
- Keep every existing Revise brief phrase: "Prefer deleting or narrowing", "cite the finding id", "bytes added and deleted" and "do not award yourself a PASS".

Acceptance criteria:
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` contains `the changed hunk` and `declined <id>` inside the REVISE prompt and the Fix map section, and the Fix map still parses with `superclaude.cli.review.findings.parse_fixmap` on an output whose reason names a hunk (the parser takes any string reason).
- `uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/review/test_review_findings.py -q` exits 0.
- The dependents that reuse this text as written stay valid: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (section 3, "Brief") still describes the same `fixmap-v1` block, and that file is not edited.

AC ids:
T2.AC1: `src/superclaude/rules/prompts/document_review_loop_prompts.md` contains `the changed hunk` and `declined <id>` inside the REVISE prompt and the Fix map section, and the Fix map still parses with `superclaude.cli.review.findings.parse_fixmap` on an output whose reason names a hunk (the parser takes any string reason).
T2.AC2: `uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/review/test_review_findings.py -q` exits 0.
T2.AC3: The dependents that reuse this text as written stay valid: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (section 3, "Brief") still describes the same `fixmap-v1` block, and that file is not edited.
Global constraints: ## Constraints

- Do exactly what the accuracy check in `.dev/issues/1003/accuracy-check.md` says remains: the shared prompt file and the one loop test. Do not redo the command-file fold of pull request 1048: leave `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` unchanged.
- Allowed files: `src/superclaude/rules/prompts/document_review_loop_prompts.md`, its tracked byte copy `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, the new `tests/review/test_review_loop_end_to_end.py`, the existing `tests/skills/test_spec_panel_review_loop.py`, and this package. The plugin prompt copy is not on the issue's allowed list; it is included because `tests/skills/test_review_brief_placement.py` (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) requires it to be byte-equal to the source copy, so editing only the source copy breaks that test. Record this addition in the evidence file of Task 6.
- Prose only for the prompt file: keep the cap (2 fix cycles, 3 reviews), the grading rules, the findings-v1 and fixmap-v1 formats and the review-panel paragraph as they are. Port nothing from stoprule or the archived diffgate program.
- Do not change the review engine (`src/superclaude/cli/review/`), the reflect contract 1.9.0 stable fields, the tier file or the panel templates. If the no-fourth-review proof needs a production edit outside the allowed files, stop that task, write the need into the evidence file of Task 6 for the pull request body, and do not widen the scope.
- A brief inside the prompt file is a single quoted line that may hold no double quote character (`tests/skills/test_review_prompt_overrides.py` matches it with the pattern `- <label>: "([^"]+)"`), and it may not use quota, any-severity-FAIL, assume-defects or apply-all wording.
- The prompt file may not contain the text `src/superclaude` (`tests/review/test_review_rules_text.py`).
- Never stage anything under `.claude/`; `make sync-dev` output there is not a deliverable.
- Run Python through `uv run`. Changed-line budget for the whole change: under 400 lines (an estimate to check in Task 6, not a verified size).
Start sha: 4ea860dadc80b9f2bd77a3b42e387b8f2c116d6b
Diff against the start snapshot: 
diff --git a/src/superclaude/rules/prompts/document_review_loop_prompts.md b/src/superclaude/rules/prompts/document_review_loop_prompts.md
index 4c10daa8d..0cbd20806 100644
--- a/src/superclaude/rules/prompts/document_review_loop_prompts.md
+++ b/src/superclaude/rules/prompts/document_review_loop_prompts.md
@@ -51,7 +51,7 @@ Follow the re-review core below in order (roles, Step 1, review number, review s
 
 ### REVISE prompt
 
-- Revise brief: "Repair only the blocking findings {{IDS}} in the revised candidate {{CANDIDATE}}. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. Report the byte size before and after, and the bytes added and deleted per finding id. Leave minor and Medium findings alone. Return the candidate once and do not award yourself a PASS."
+- Revise brief: "Repair only the blocking findings {{IDS}} in the revised candidate {{CANDIDATE}}. Prefer deleting or narrowing text when the requirements are still met. Add no rule, mechanism or section that a listed finding does not call for, and cite the finding id on every addition. Report the byte size before and after, and the bytes added and deleted per finding id. End your output with the fix map: for each blocking finding id you applied, name the changed hunk you edited inside the reason of that id's line; for each id you did not apply, write a line with the action rejected (the only actions are applied and rejected, never declined) whose reason starts with declined <id> and says why it was declined, so a re-review can see which changed hunk answers which finding. Leave minor and Medium findings alone. Return the candidate once and do not award yourself a PASS."
 - **Fix map**: end your output with the fix map described under "Fix map" below.
 
 ### Findings block
@@ -64,7 +64,7 @@ The last section of every review report is `## Findings block`: one fenced code
 
 ### Fix map
 
-The reviser ends its output with `## Fix map`: one fenced code block whose info string is `fixmap-v1`, one JSON object per line, `{"id": "L3", "action": "applied", "reason": "<one sentence>"}`, with action applied or rejected, one line per blocking id in the brief.
+The reviser ends its output with `## Fix map`: one fenced code block whose info string is `fixmap-v1`, one JSON object per line, `{"id": "L3", "action": "applied", "reason": "<one sentence>"}`, with action applied or rejected, one line per blocking id in the brief. An applied line's one-sentence reason names the changed hunk the reviser edited; a rejected line's reason starts with `declined <id>` and says why it was declined, so a re-review can see which changed hunk answers which finding.
 
 ### Review panel
 

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/t2-checks.log (full contents) ---
# T2 acceptance checks (task-owned evidence)
REVISE prompt heading line 52; Findings block heading line 57; Fix map heading line 65; Review panel heading line 69
grep -nF "the changed hunk" -> lines: 54 67 
grep -nF "declined <id>" -> lines: 54 67 
kept Revise brief phrases:
  "Prefer deleting or narrowing" -> line 54
  "cite the finding id" -> line 54
  "bytes added and deleted" -> line 54
  "do not award yourself a PASS" -> line 54
double quotes inside the quoted Revise brief line: 0
text 'src/superclaude' in the prompt file: 0
$ parse_fixmap on an output whose applied reason names a hunk and whose rejected reason starts with declined <id>
parse_fixmap ok=True items=2 errors=[]
$ uv run pytest tests/review/test_review_rules_text.py tests/skills/test_review_prompt_overrides.py tests/review/test_review_findings.py -q

============================== 58 passed in 0.94s ==============================
$ git diff --stat HEAD -- src/superclaude/skills/sc-workflow-protocol/refs/remediation.md plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md   (empty output means unedited)
(end of the remediation.md diff output)
$ git diff --stat HEAD -- src plugins tests
 src/superclaude/rules/prompts/document_review_loop_prompts.md | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)


Codegraph context
index_state: stale
checked_at: 2026-12-02T13:10:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1003
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1003
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor: no dependent outside the touched set was found that the diff leaves unreached (documentation and test-pin files only; the pin tests tests/review/test_review_rules_text.py, tests/skills/test_review_prompt_overrides.py, tests/skills/test_review_brief_placement.py read the prompt file).

Evidence index (where each AC outcome shows in the task-owned evidence log; a location aid for citations, not a claim; check it against the log itself):
T2.AC1: strings and section bounds at ./artifacts/t2-checks.log:2-11, parse_fixmap result at ./artifacts/t2-checks.log:13
T2.AC2: pytest result at ./artifacts/t2-checks.log:16
T2.AC3: remediation.md diff output at ./artifacts/t2-checks.log:17-18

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
