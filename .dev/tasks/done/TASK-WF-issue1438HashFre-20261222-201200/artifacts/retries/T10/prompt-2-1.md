9ebdffe5e8a948995d1cc788077ecdf04578dcb8
Review one task for spec compliance.

Task brief: ## Task 10: Run the five Opus gold-standard repetitions

Depends on: Task 9

Run `uv run superclaude review grader-eval run --stage gold`: claude-opus-5-5 on every batch, 5 repeats. Calls that end INVALID after the supervisor's retries stay in the results as INVALID rows; they are reported, and the stage is rerun only for infrastructure faults, never to change a scorer. Write `./artifacts/gold-summary.md` with the terminal row counts, the INVALID count, Opus canary accuracy and valid-reply rate, the share of items with a usable reference, and the Opus consistency rate with its Wilson interval; when the usable-reference rule gives "reference unavailable" the run stops and the coordinator is asked.

Covers: REQ-1438002

Acceptance criteria:
T10.AC1: `tests/review/grader_eval/results.jsonl` holds one terminal Opus row per batch and repeat (batches times 5); every valid row carries requested and served model, seconds and tokens, every invalid row carries the requested model, status and the failed rule, and every call started after `frozen_at` of `freeze.json`.
T10.AC2: `uv run superclaude review grader-eval verify` still exits 0 after the stage.
T10.AC3: `./artifacts/gold-summary.md` reports the Opus consistency rate, its interval, the usable-reference share and the INVALID count.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 9ebdffe5e8a948995d1cc788077ecdf04578dcb8
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md
new file mode 100644
index 000000000..38fc54a2f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md
@@ -0,0 +1,24 @@
+# Gold standard: five Opus repeats (claude-opus-5-6)
+
+Source: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` and `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json`. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen at 2026-12-23T18:10:56Z.
+
+Terminal rows: 30 (30 valid, 0 INVALID). First call started 2026-12-23T18:10:57Z, after the freeze.
+
+| Measure | Value [Wilson 95%] |
+|---|---|
+| Consistency (same verdict in all 5 repeats) | 33/36 [0.78, 0.97] |
+| Canary accuracy | 30/30 [0.89, 1.00] |
+| Valid-reply rate | 30/30 [0.89, 1.00] |
+| Items with a usable reference | 36/36 |
+| Median seconds per batch | 8.3 |
+| Median tokens per batch | 935 |
+
+Reference: available (usable share 36/36; the rule needs at least 80 percent). The run goes on.
+
+Pass threshold that follows: an arm needs at least 32 of 36 consistent items (Opus 33, margin 5/100).
+
+INVALID rows:
+
+No INVALID row.
+
+Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is counted as cache creation or cache read, which the frozen measure does not read. Claude token totals are therefore too low and are not comparable with the other families.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log
new file mode 100644
index 000000000..ee2bc70f3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log
@@ -0,0 +1,21 @@
+== verify
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+exit=0
+== verify --ci
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+exit=0
+== format check on the new mutable Python files
+11 files already formatted
+exit=0
+== git status of the decide modules (no line means unchanged)
+exit=0
+== score twice
+ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1  tests/review/grader_eval/studies/grader-eval-1438-2/scores.json
+exit=0
+ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1  tests/review/grader_eval/studies/grader-eval-1438-2/scores.json
+== rows by stage and first start
+600 {('gold', 'valid'): 30, ('h1', 'valid'): 89, ('h1', 'INVALID'): 1, ('h2', 'valid'): 462, ('h2', 'INVALID'): 18}
+frozen_at 2026-12-23T18:10:56Z first 2026-12-23T18:10:57Z
+valid rows missing requested/served/seconds/tokens 0
+invalid rows missing requested/status/rule 0
+rows with another freeze root 0

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md
index 6a88013e6..38fc54a2f 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md
@@ -21,4 +21,4 @@ INVALID rows:
 
 No INVALID row.
 
-Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is counted as cache creation, which the frozen measure does not read. Claude token totals are therefore too low and are not comparable with the other families.
+Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is counted as cache creation or cache read, which the frozen measure does not read. Claude token totals are therefore too low and are not comparable with the other families.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md:53 anchor=.dev/evals/grader-eval-1438/grader-eval-1438-2/calls/gold/claude-opus-5-6/B3/r3/attempt-1/stdout.jsonl:7 chk=n,y,n,n family=claude-token-cause fix=Say that Claude counts the prompt as cache creation or cache read, and that the frozen measure reads neither first=start origin=new: The summary says the recorded input is 2 tokens "because the prompt is counted as cache creation". In 15 of the 30 Opus gold calls about 3,100 to 3,200 input tokens are counted as cache read.

Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md:24
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h1-summary.md:23
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h2-summary.md:91
tests/review/grader_eval/comparison.md:52
tests/review/grader_eval/comparison.md:99
tests/review/grader_eval/comparison.md:109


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
