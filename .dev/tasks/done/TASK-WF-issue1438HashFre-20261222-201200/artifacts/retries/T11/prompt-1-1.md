6bb3b91587a00a6d2c42a5c076b98d0631e1e2cf
Review one task for spec compliance.

Task brief: ## Task 11: Run the single larger models (first hypothesis)

Depends on: Task 10

Run `uv run superclaude review grader-eval run --stage h1`: claude-sonnet-5-5, gpt-6.1-sol and muse-wonder-full-1.0 on every batch, 5 repeats each, as `arms.json` lists them. Write `./artifacts/h1-summary.md` with the terminal row counts, INVALID counts and, per model, consistency, agreement with the Opus majority, median seconds and tokens against the threshold; it states the first-hypothesis answer from the frozen rule without changing any scorer.

Covers: REQ-1438002

Acceptance criteria:
T11.AC1: `tests/review/grader_eval/results.jsonl` holds batches times 5 terminal rows for each served larger model, and `uv run superclaude review grader-eval verify` exits 0.
T11.AC2: `./artifacts/h1-summary.md` gives each larger model's consistency against the integer pass rule and a yes or no answer to whether a larger model reaches Opus consistency.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 6bb3b91587a00a6d2c42a5c076b98d0631e1e2cf
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h1-summary.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h1-summary.md
new file mode 100644
index 000000000..3931bcd6f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h1-summary.md
@@ -0,0 +1,23 @@
+# First hypothesis: single larger models
+
+Source: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` and `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json`. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen at 2026-12-23T18:10:56Z.
+
+Terminal rows: 90 (89 valid, 1 INVALID). First call started 2026-12-23T18:12:28Z, after the freeze.
+
+Pass rule: consistent items times 100 at least Opus 33 times 100 minus 5 times 36, so at least 32 of 36.
+
+| Model | Rows | INVALID | Consistency | Needed | Pass | Agreement with Opus majority | Median s | Median tokens |
+|---|---|---|---|---|---|---|---|---|
+| claude-sonnet-5-6 | 30 | 0 | 31/36 [0.71, 0.94] | 32 | no | 166/180 [0.87, 0.95] | 10.7 | 1512 |
+| gpt-6.1-sol | 30 | 0 | 35/36 [0.86, 1.00] | 32 | yes | 154/180 [0.80, 0.90] | 14.6 | 4331 |
+| muse-wonder-full-1.0 | 30 | 1 | 29/36 [0.65, 0.90] | 32 | no | 157/180 [0.82, 0.91] | 19.2 | 5062 |
+
+Answer: yes. A larger model reaches Opus consistency within the margin: gpt-6.1-sol.
+
+INVALID rows:
+
+| Model | Batch | Repeat | Rule that failed |
+|---|---|---|---|
+| muse-wonder-full-1.0 | B4 | 5 | wrong canary answer on C6 |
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
