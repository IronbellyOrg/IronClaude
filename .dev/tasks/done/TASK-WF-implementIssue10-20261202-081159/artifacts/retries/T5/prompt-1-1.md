c6b00f5c6507b92d8af93d84cd6ca362a6974e92
Review one task for spec compliance.

Task brief: ## Task 5: Pin the workflow documented path in the same test file

Depends on: Task 4

Add one test to `tests/review/test_review_loop_end_to_end.py` that asserts workflow's documented path, as the RP-4 plan (section 5.1; read it with `git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md`, open pull request 1067, or from `origin/integration` if merged) requires, and adds no direct panel route: in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` the Wave 4 call is `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag and without `--remediate`, the call text contains no `--t2-engine`, the same sentence keeps its Depth clause (when the run's depth is `quick` the call also passes `--depth quick`, so the review stays in Tier 1; `standard` and `deep` pass no `--depth`), and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` states `default \`legacy\`` for `--t2-engine`. The check is made on the backticked call string and on the Depth clause, not on the bare word `--remediate`, which the sentence itself contains in "no `--remediate`".

Acceptance criteria:
- The new test passes with `uv run pytest tests/review/test_review_loop_end_to_end.py -q` and fails if `--t2-engine` is added to the Wave 4 call text of the workflow protocol, if the `--depth quick` forwarding of its Depth clause is removed, or if the reflect default text no longer says `legacy` (check each once by hand on a scratch copy of the text inside the test, not by editing the skill files).
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` are not changed.

AC ids:
T5.AC1: The new test passes with `uv run pytest tests/review/test_review_loop_end_to_end.py -q` and fails if `--t2-engine` is added to the Wave 4 call text of the workflow protocol, if the `--depth quick` forwarding of its Depth clause is removed, or if the reflect default text no longer says `legacy` (check each once by hand on a scratch copy of the text inside the test, not by editing the skill files).
T5.AC2: `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` are not changed.
Global constraints: ## Constraints

- Do exactly what the accuracy check in `.dev/issues/1003/accuracy-check.md` says remains: the shared prompt file and the one loop test. Do not redo the command-file fold of pull request 1048: leave `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` unchanged.
- Allowed files: `src/superclaude/rules/prompts/document_review_loop_prompts.md`, its tracked byte copy `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, the new `tests/review/test_review_loop_end_to_end.py`, the existing `tests/skills/test_spec_panel_review_loop.py`, and this package. The plugin prompt copy is not on the issue's allowed list; it is included because `tests/skills/test_review_brief_placement.py` (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) requires it to be byte-equal to the source copy, so editing only the source copy breaks that test. Record this addition in the evidence file of Task 6.
- Prose only for the prompt file: keep the cap (2 fix cycles, 3 reviews), the grading rules, the findings-v1 and fixmap-v1 formats and the review-panel paragraph as they are. Port nothing from stoprule or the archived diffgate program.
- Do not change the review engine (`src/superclaude/cli/review/`), the reflect contract 1.9.0 stable fields, the tier file or the panel templates. If the no-fourth-review proof needs a production edit outside the allowed files, stop that task, write the need into the evidence file of Task 6 for the pull request body, and do not widen the scope.
- A brief inside the prompt file is a single quoted line that may hold no double quote character (`tests/skills/test_review_prompt_overrides.py` matches it with the pattern `- <label>: "([^"]+)"`), and it may not use quota, any-severity-FAIL, assume-defects or apply-all wording.
- The prompt file may not contain the text `src/superclaude` (`tests/review/test_review_rules_text.py`).
- Never stage anything under `.claude/`; `make sync-dev` output there is not a deliverable.
- Run Python through `uv run`. Changed-line budget for the whole change: under 400 lines (an estimate to check in Task 6, not a verified size).
Start sha: c6b00f5c6507b92d8af93d84cd6ca362a6974e92
Diff against the start snapshot: 
diff --git a/tests/review/test_review_loop_end_to_end.py b/tests/review/test_review_loop_end_to_end.py
index 47875f5c7..1a0d70b0a 100644
--- a/tests/review/test_review_loop_end_to_end.py
+++ b/tests/review/test_review_loop_end_to_end.py
@@ -166,3 +166,56 @@ def test_review_loop_escalates_at_review_three_and_starts_no_review_four(tmp_pat
     res = run("review", "ledger", "verdict", "--ledger", str(ledger))
     assert res.exit_code == 11
     assert json.loads(res.output)["decision"] == "ESCALATE"
+
+
+REPO = Path(__file__).resolve().parents[2]
+WORKFLOW_SKILL = REPO / "src/superclaude/skills/sc-workflow-protocol/SKILL.md"
+REFLECT_SKILL = REPO / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
+WAVE4_CALL = "`/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md`"
+DEPTH_CLAUSE = "when this run's depth is `quick`, the call also passes `--depth quick`"
+
+
+def documented_path_problems(workflow_text, reflect_text):
+    """What differs from the path of RP-4 section 5.1: workflow reaches reflect's default engine only."""
+    sentences = [line for line in workflow_text.splitlines() if WAVE4_CALL in line]
+    if len(sentences) != 1:
+        return [f"expected one Wave 4 sentence with the call, found {len(sentences)}"]
+    sentence = sentences[0]
+    problems = []
+    if "--t2-engine" in sentence:
+        problems.append("the Wave 4 call text names --t2-engine")
+    if "defaults for every other flag, no `--remediate`" not in sentence:
+        problems.append("the Wave 4 sentence lost its defaults and no --remediate")
+    if DEPTH_CLAUSE not in sentence:
+        problems.append("the Wave 4 sentence lost its quick-depth forwarding")
+    flags = [
+        line for line in reflect_text.splitlines() if line.startswith("- `--t2-engine")
+    ]
+    if len(flags) != 1 or "(default `legacy`;" not in flags[0]:
+        problems.append(
+            "the reflect --t2-engine flag line no longer says default legacy"
+        )
+    return problems
+
+
+def test_workflow_reaches_reflect_through_its_default_engine_only():
+    workflow = WORKFLOW_SKILL.read_text(encoding="utf-8")
+    reflect = REFLECT_SKILL.read_text(encoding="utf-8")
+    assert documented_path_problems(workflow, reflect) == []
+
+    # Scratch copies of the text (the skill files are never edited): each change of the path is caught.
+    end = workflow.index(WAVE4_CALL) + len(WAVE4_CALL)
+    with_engine = workflow[:end] + " --t2-engine panel" + workflow[end:]
+    assert documented_path_problems(with_engine, reflect) == [
+        "the Wave 4 call text names --t2-engine"
+    ]
+    no_depth = workflow.replace(
+        DEPTH_CLAUSE, "when this run's depth is `quick`, nothing changes"
+    )
+    assert documented_path_problems(no_depth, reflect) == [
+        "the Wave 4 sentence lost its quick-depth forwarding"
+    ]
+    shadow = reflect.replace("(default `legacy`;", "(default `shadow`;")
+    assert documented_path_problems(workflow, shadow) == [
+        "the reflect --t2-engine flag line no longer says default legacy"
+    ]

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/t5-checks.log (full contents) ---
# T5 acceptance checks (task-owned evidence)
$ uv run pytest tests/review/test_review_loop_end_to_end.py -q
============================== 2 passed in 0.40s ===============================
the new test: line 201; helper: line 178
in-test scratch-copy checks (the test edits strings in memory, never the skill files): t2-engine added line 208, depth clause removed line 212, reflect default changed line 218
documented text the test reads: workflow SKILL.md Wave 4 sentence is on line 91; reflect SKILL.md --t2-engine flag line is on line 87
$ the three documented-path problems the test must catch, run through the helper on scratch strings (a scratch run, nothing is written)
unchanged text: []
t2-engine added: ['the Wave 4 call text names --t2-engine']
quick-depth forwarding removed: ['the Wave 4 sentence lost its quick-depth forwarding']
reflect default changed: ['the reflect --t2-engine flag line no longer says default legacy']
$ uv run ruff check and ruff format --check
All checks passed!
1 file already formatted
$ git diff --stat HEAD -- the two skill files   (empty output means unchanged)
(end of the skill files diff output)
occurrences of '--t2-engine' as a command argument in a subprocess or CLI call in the test: 0


Codegraph context
index_state: stale
checked_at: 2026-12-02T13:10:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1003
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1003
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor: no dependent outside the touched set was found that the diff leaves unreached (documentation and test-pin files only; the pin tests tests/review/test_review_rules_text.py, tests/skills/test_review_prompt_overrides.py, tests/skills/test_review_brief_placement.py read the prompt file).

Evidence index (where each AC outcome shows in the task-owned evidence log; a location aid for citations, not a claim; check it against the log itself):
T5.AC1: the passing run at ./artifacts/t5-checks.log:3; the three documented-path changes the test catches at ./artifacts/t5-checks.log:5,8-11; the test at tests/review/test_review_loop_end_to_end.py:201-224
T5.AC2: the two skill files unchanged at ./artifacts/t5-checks.log:15-16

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
