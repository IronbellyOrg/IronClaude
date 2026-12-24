aba78938d508b7d9a702b72336ec52a8c6d9fbfd
Review one task for spec compliance.

Task brief: ## Task 8: Record the owner's confirmation of the threshold, the matrix and the frozen choices

Depends on: Task 7

Show the owner the built study (case count, arm count, call count per stage, the proposed threshold margin, the repeat counts, the offline panel composition with its seat-to-pool map, the primary aggregation mode, the usable-reference rule, the undecided-verdict rule, the best-passing order and the fallback and family-coverage rules, all from `tests/review/grader_eval/analysis-plan.md` and `arms.json`) and ask for confirmation or changes. Record the answer in `./artifacts/threshold-confirmation.md` with the owner's own words quoted, the date and the channel (chat, dashboard answer or a coordinator relay that quotes the owner). The file names which numbers the owner changed. If the owner changes a number, edit `analysis-plan.md` and `arms.json` and every task count and check that derives from it (the runner and run tasks read the confirmed configuration), and rebuild the tests before the freeze. This task is complete only with that record; without it the run stops and ends its message with a `DECISION NEEDED:` ask, infers no approval, and nothing downstream runs.

Covers: REQ-1438001

Acceptance criteria:
T8.AC1: `./artifacts/threshold-confirmation.md` quotes the owner's words, names the threshold margin, the repeat counts and the arm and frozen-choice rules they cover, and gives the date and channel.
T8.AC2: The threshold line of `tests/review/grader_eval/analysis-plan.md` no longer says `awaiting owner confirmation` and its number equals the confirmed one; the tests pass with the confirmed counts.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: aba78938d508b7d9a702b72336ec52a8c6d9fbfd
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t8-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t8-test.log
new file mode 100644
index 000000000..b3f0267cc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t8-test.log
@@ -0,0 +1,10 @@
+== format and lint
+1 file already formatted
+All checks passed!
+== threshold line
+5:threshold margin: 0.05 (confirmed by the owner on 2026-12-23)
+0
+== tests
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 88 passed, 1 warning in 16.22s ========================
diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/threshold-confirmation.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/threshold-confirmation.md
new file mode 100644
index 000000000..b88aa1430
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/threshold-confirmation.md
@@ -0,0 +1,39 @@
+---
+ask_format: 1
+---
+
+# Task 8: the owner's confirmation (issue 1438)
+
+## In plain words
+
+Background: the owner was asked to confirm the numbers of the grader study before anything is frozen and paid for, and whether to use the 5.6 models.
+
+What each answer did: the owner's answer confirms every proposed number. It also makes Opus 5.6 the gold model. Nothing else about the models changed.
+
+Risks: the arms file cannot name Opus 5.6 until the tier file lists it (issue 1643, pull request 1654), so the preflight and the freeze wait for that.
+
+## Record
+
+- Channel: coordinator relay (COORD-IronClaude), chat answer of the owner.
+- Date and time: 2026-12-23 00:08 UTC (relayed after that time).
+- The owner's words, verbatim as relayed: "Or 1438 - confirmed, opus 5.6"
+- Scope the owner was asked about, as the coordinator wrote it: margin 0.05, 36 cases, 74 arms, 660 scored calls plus 13 preflight calls, repeats 5 and 10, the 80 percent reference rule, and whether to use the 5.6 models.
+- Question the answer closes: the ask `msg_748e1314cb64`, with its request file `./artifacts/threshold-confirmation-request.md`.
+
+## What is confirmed (from `tests/review/grader_eval/analysis-plan.md` and `arms.json`)
+
+| Item | Confirmed value |
+|---|---|
+| Threshold margin | 0.05, written as 5 over 100 (integer pass rule) |
+| Repeat counts | 5 for Opus and the larger models, 10 for the smaller models |
+| Cases | 36 claim items in 6 batches |
+| Usable gold reference | 80 percent of the items, at least 3 of 5 Opus repeats valid with a strict majority |
+| Arms | 74 arms; majority is the only mode that can pass; panel composition built offline with the seat-to-pool map |
+| Frozen choices | effort "high" for every model; undecided verdict counts against consistency; best-passing order and fallback rule as written |
+
+## What changed
+
+- Numbers changed by the owner: none.
+- Model change: Opus becomes `claude-opus-5-6` (gold model and the Opus arm). The owner named only Opus, so Sonnet stays `claude-sonnet-5-5` unless the owner says otherwise.
+- Not yet applied to `arms.json`: the arms check accepts only models that the tier file lists (`src/superclaude/cli/review/grader_eval/arms.py`, `validate_arms`), and the tier file lists `claude-opus-5-5`. Pull request 1654 (issue 1643, another person) replaces both 5.5 models with 5.6 in the tier file. The tier file is not edited by this plan. After that pull request is merged into this branch, `arms.json` is regenerated from the tier file and the tests that count it are rerun, before the preflight and the freeze.
+- Consequence to put to the owner: once the tier file lists 5.6, Sonnet 5.5 is no longer a listed model, so keeping Sonnet at 5.5 needs the tier file to keep it.
diff --git a/tests/review/grader_eval/analysis-plan.md b/tests/review/grader_eval/analysis-plan.md
index 73d222d35..7a05919c5 100644
--- a/tests/review/grader_eval/analysis-plan.md
+++ b/tests/review/grader_eval/analysis-plan.md
@@ -1,8 +1,12 @@
 # Grader evaluation: analysis plan (issue 1438)
 
-This file is frozen with the cases and the arms. The scorers, the arms and the cases are judged against it. Defaults below are proposals until the owner confirms them (Task 8 of the plan); a change after the first scored call means a rerun of the study under a new study id, never a rescore.
+This file is frozen with the cases and the arms. The scorers, the arms and the cases are judged against it. The numbers below were confirmed by the owner on 2026-12-23 (Task 8 of the plan), except that the gold model changes from Opus 5.5 to Opus 5.6 (see "Models" below). A change after the first scored call means a rerun of the study under a new study id, never a rescore.
 
-threshold margin: 0.05 (proposed, awaiting owner confirmation)
+threshold margin: 0.05 (confirmed by the owner on 2026-12-23)
+
+## Models
+
+The owner confirmed Opus 5.6 (`claude-opus-5-6`) as the gold model and the Opus arm on 2026-12-23, and named no other model change. The arms file takes every model from the tier file `src/superclaude/cli/review/data/review-tiers.default.json`, and that file lists `claude-opus-5-5` until issue 1643 (pull request 1654) lands. Until then the arms file still names `claude-opus-5-5`; after it lands the arms file is regenerated from the tier file before the freeze, so the model list is changed in one place only. The model names written elsewhere in this file follow the arms file.
 
 ## Study id and storage
 
@@ -50,7 +54,7 @@ All rates are over the n real items of the study. Each rate is reported with its
 
 ## Pass rule (integers only)
 
-With n real items, k_arm consistent items for the arm, k_opus for Opus, and a margin written as N over D (proposed 5 over 100): the arm passes when
+With n real items, k_arm consistent items for the arm, k_opus for Opus, and a margin written as N over D (confirmed 5 over 100): the arm passes when
 
 k_arm x D >= k_opus x D - N x n
 
@@ -108,7 +112,7 @@ Highest consistency, then fewest seats, then lower median tokens, then lower med
 
 ## Numbers the owner may change (Task 8)
 
-- the threshold margin (proposed 5 over 100);
+- the threshold margin (confirmed 5 over 100);
 - the repeat counts (5 for gold and larger models, 10 for smaller models);
 - the minimum case count (36 items, 6 batches);
 - the usable-reference share (80 percent) and the 3-of-5 valid-repeat rule;
diff --git a/tests/review/test_grader_evaluation.py b/tests/review/test_grader_evaluation.py
index 0efebc6af..7bf1be654 100644
--- a/tests/review/test_grader_evaluation.py
+++ b/tests/review/test_grader_evaluation.py
@@ -83,6 +83,16 @@ def problems(data):
     return out
 
 
+def test_the_threshold_line_is_confirmed_and_matches_the_pass_rule_margin():
+    text = (EVAL_DIR / "analysis-plan.md").read_text(encoding="utf-8")
+    line = next(ln for ln in text.splitlines() if ln.startswith("threshold margin:"))
+    assert "awaiting" not in line and "proposed" not in line
+    assert re.match(r"threshold margin: 0\.05 ", line)
+    assert ge_scoring.MARGIN == (5, 100)
+    assert ge_arms.REPEATS == {"gold": 5, "larger": 5, "smaller": 10}
+    assert ge_scoring.MIN_REFERENCE_PERCENT == 80
+
+
 def test_case_file_schema_and_rule():
     data = load_cases()
     assert data["schema"] == "grader-eval-cases/1"

Codegraph context
Run state of this run: index_state fresh. Q2b: Task 8 changes only text files (analysis-plan.md, the new confirmation file) and one test; no symbol is changed. The confirmation file is new and untracked-or-staged under the plan package: read it live at .dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/threshold-confirmation.md. The owner words came by a coordinator relay in this conversation: "Or 1438 - confirmed, opus 5.6", 2026-12-23 00:08 UTC, COORD-IronClaude.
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
