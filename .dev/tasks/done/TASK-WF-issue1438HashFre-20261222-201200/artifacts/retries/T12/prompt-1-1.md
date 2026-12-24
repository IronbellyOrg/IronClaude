06b7fab5a9b4ea886be0cd5cacd231fec6715b51
Review one task for spec compliance.

Task brief: ## Task 12: Run the smaller-model pools (second hypothesis)

Depends on: Task 11

Run `uv run superclaude review grader-eval run --stage h2`: every served smaller model from `arms.json`, the confirmed number of repeats per batch (10 by default: 5 for its solo arm and 10 for the same-model two-seat arm). Then compose every panel arm of `arms.json` offline with the three aggregation modes and the seat-to-pool map. Write `./artifacts/h2-summary.md` with the terminal row counts, INVALID counts and, per arm, consistency, Opus-majority agreement, tie share, median seconds and tokens against the threshold.

Covers: REQ-1438002

Acceptance criteria:
T12.AC1: `tests/review/grader_eval/results.jsonl` holds batches times the confirmed repeat count of terminal rows for each served smaller model, and `uv run superclaude review grader-eval verify` exits 0.
T12.AC2: `./artifacts/h2-summary.md` lists every composed arm with its three-mode result and says which arms pass in the majority mode and which do not.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 06b7fab5a9b4ea886be0cd5cacd231fec6715b51
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h2-summary.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h2-summary.md
new file mode 100644
index 000000000..0308085e9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/h2-summary.md
@@ -0,0 +1,91 @@
+# Second hypothesis: smaller-model arms
+
+Source: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` and `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json`. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen at 2026-12-23T18:10:56Z.
+
+Terminal rows: 480 (462 valid, 18 INVALID). First call started 2026-12-23T18:20:51Z, after the freeze.
+
+8 smaller models, 6 batches, 10 repeats. 50 arms composed offline by the seat-to-pool map. Only the majority mode can pass; it needs at least 32 of 36 consistent items.
+
+| Arm | Seats | Consistent items: majority / unanimous / average | Agreement with Opus majority | Tie share | Median s | Median tokens | Passes (majority) |
+|---|---|---|---|---|---|---|---|
+| qwen4-max | 1 | 35 / 35 / 35 | 171/180 | 0/180 | 14.5 | 4707 | yes |
+| muse-ember-1.1 | 1 | 32 / 32 / 32 | 164/180 | 0/180 | 10.0 | 6463 | yes |
+| muse-wonder-1.0 | 1 | 32 / 32 / 32 | 166/180 | 0/180 | 9.4 | 5528 | yes |
+| gpt-6-luna | 1 | 28 / 28 / 28 | 159/180 | 0/180 | 31.6 | 5366 | no |
+| gpt-6.1-terra | 1 | 27 / 27 / 27 | 143/180 | 0/174 | 9.2 | 4128 | no |
+| muse-spark-1.3 | 1 | 27 / 27 / 27 | 151/180 | 0/174 | 35.0 | 7102 | no |
+| grok-4.7 | 1 | 24 / 24 / 24 | 156/180 | 0/168 | 153.5 | 18144 | no |
+| claude-haiku-5-5 | 1 | 21 / 21 / 21 | 150/180 | 0/162 | 13.6 | 3167 | no |
+| muse-wonder-1.0+muse-wonder-1.0 | 2 | 32 / 32 / 32 | 163/180 | 7/180 | 9.9 | 11162 | yes |
+| muse-ember-1.1+muse-ember-1.1 | 2 | 31 / 31 / 31 | 166/180 | 4/180 | 10.9 | 12961 | no |
+| qwen4-max+muse-ember-1.1 | 2 | 31 / 31 / 31 | 162/180 | 11/180 | 14.8 | 11236 | no |
+| qwen4-max+muse-wonder-1.0 | 2 | 30 / 30 / 30 | 158/180 | 21/180 | 14.9 | 10444 | no |
+| muse-wonder-1.0+gpt-6-luna | 2 | 27 / 27 / 27 | 155/180 | 15/180 | 31.6 | 11040 | no |
+| qwen4-max+qwen4-max | 2 | 27 / 27 / 27 | 163/180 | 4/174 | 15.0 | 9243 | no |
+| gpt-6-luna+gpt-6-luna | 2 | 26 / 26 / 26 | 146/180 | 26/180 | 34.3 | 10775 | no |
+| gpt-6-luna+muse-ember-1.1 | 2 | 26 / 26 / 26 | 150/180 | 23/180 | 31.6 | 11896 | no |
+| gpt-6.1-terra+gpt-6.1-terra | 2 | 26 / 26 / 26 | 135/180 | 6/168 | 10.0 | 8226 | no |
+| muse-spark-1.3+muse-spark-1.3 | 2 | 26 / 26 / 26 | 138/180 | 10/162 | 44.1 | 14831 | no |
+| qwen4-max+gpt-6-luna | 2 | 26 / 26 / 26 | 152/180 | 26/180 | 31.6 | 10048 | no |
+| grok-4.7+grok-4.7 | 2 | 24 / 24 / 24 | 145/180 | 8/162 | 167.1 | 33568 | no |
+| grok-4.7+muse-ember-1.1 | 2 | 24 / 24 / 24 | 148/180 | 12/168 | 153.5 | 24794 | no |
+| grok-4.7+muse-spark-1.3 | 2 | 24 / 24 / 24 | 138/180 | 16/162 | 152.9 | 25447 | no |
+| grok-4.7+muse-wonder-1.0 | 2 | 24 / 24 / 24 | 148/180 | 16/168 | 153.5 | 24126 | no |
+| grok-4.7+qwen4-max | 2 | 24 / 24 / 24 | 150/180 | 15/168 | 153.5 | 22928 | no |
+| qwen4-max+muse-spark-1.3 | 2 | 24 / 24 / 24 | 146/180 | 24/174 | 35.0 | 11996 | no |
+| muse-spark-1.3+gpt-6.1-terra | 2 | 23 / 23 / 23 | 130/180 | 24/168 | 34.1 | 11230 | no |
+| gpt-6.1-terra+muse-ember-1.1 | 2 | 22 / 22 / 22 | 136/180 | 29/174 | 10.7 | 10611 | no |
+| muse-spark-1.3+gpt-6-luna | 2 | 22 / 22 / 22 | 141/180 | 23/174 | 35.7 | 12411 | no |
+| muse-wonder-1.0+gpt-6.1-terra | 2 | 22 / 22 / 22 | 141/180 | 22/174 | 10.0 | 9744 | no |
+| qwen4-max+gpt-6.1-terra | 2 | 22 / 22 / 22 | 135/180 | 38/174 | 14.8 | 8878 | no |
+| grok-4.7+gpt-6-luna | 2 | 21 / 21 / 21 | 144/180 | 17/168 | 153.5 | 23377 | no |
+| grok-4.7+gpt-6.1-terra | 2 | 21 / 21 / 21 | 129/180 | 26/162 | 152.9 | 22421 | no |
+| muse-ember-1.1+claude-haiku-5-5 | 2 | 21 / 21 / 21 | 143/180 | 10/162 | 14.0 | 9855 | no |
+| muse-wonder-1.0+claude-haiku-5-5 | 2 | 21 / 21 / 21 | 144/180 | 12/162 | 14.6 | 8764 | no |
+| qwen4-max+claude-haiku-5-5 | 2 | 21 / 21 / 21 | 145/180 | 13/162 | 15.6 | 8035 | no |
+| gpt-6-luna+claude-haiku-5-5 | 2 | 18 / 18 / 18 | 137/180 | 18/162 | 31.5 | 8564 | no |
+| grok-4.7+claude-haiku-5-5 | 2 | 16 / 16 / 16 | 133/180 | 12/150 | 140.1 | 21254 | no |
+| muse-spark-1.3+claude-haiku-5-5 | 2 | 16 / 16 / 16 | 135/180 | 12/156 | 32.7 | 10194 | no |
+| gpt-6.1-terra+claude-haiku-5-5 | 2 | 14 / 14 / 14 | 125/180 | 24/156 | 13.6 | 7338 | no |
+| claude-haiku-5-5+claude-haiku-5-5 | 2 | 11 / 11 / 11 | 127/180 | 9/144 | 14.6 | 6188 | no |
+| grok-4.7+muse-wonder-1.0+gpt-6.1-terra | 3 | 28 / 21 / 28 | 147/180 | 0/162 | 152.9 | 28320 | no |
+| grok-4.7+qwen4-max+muse-wonder-1.0 | 3 | 28 / 24 / 28 | 162/180 | 0/168 | 153.5 | 28732 | no |
+| qwen4-max+muse-wonder-1.0+gpt-6.1-terra | 3 | 27 / 21 / 27 | 161/180 | 0/174 | 14.9 | 14615 | no |
+| grok-4.7+qwen4-max+gpt-6.1-terra | 3 | 25 / 21 / 25 | 153/180 | 0/162 | 152.9 | 27179 | no |
+| qwen4-max+muse-wonder-1.0+claude-haiku-5-5 | 3 | 21 / 21 / 21 | 151/180 | 0/162 | 15.6 | 13812 | no |
+| grok-4.7+gpt-6.1-terra+claude-haiku-5-5 | 3 | 17 / 14 / 17 | 134/180 | 0/144 | 138.9 | 25632 | no |
+| grok-4.7+muse-wonder-1.0+claude-haiku-5-5 | 3 | 17 / 16 / 17 | 140/180 | 0/150 | 140.1 | 26590 | no |
+| grok-4.7+qwen4-max+claude-haiku-5-5 | 3 | 17 / 16 / 17 | 140/180 | 0/150 | 140.1 | 26064 | no |
+| muse-wonder-1.0+gpt-6.1-terra+claude-haiku-5-5 | 3 | 17 / 14 / 17 | 145/180 | 0/156 | 14.3 | 12953 | no |
+| qwen4-max+gpt-6.1-terra+claude-haiku-5-5 | 3 | 16 / 14 / 16 | 146/180 | 0/156 | 15.8 | 12218 | no |
+
+Passing arms by seat count: 1 seat(s) 3 of 8, 2 seat(s) 1 of 32, 3 seat(s) 0 of 10.
+
+Pass in the majority mode: qwen4-max, muse-wonder-1.0, muse-ember-1.1, muse-wonder-1.0+muse-wonder-1.0. Every other arm in the table does not pass.
+
+INVALID rows:
+
+| Model | Batch | Repeat | Rule that failed |
+|---|---|---|---|
+| grok-4.7 | B4 | 3 | wrong canary answer on C6 |
+| grok-4.7 | B4 | 5 | wrong canary answer on C6 |
+| grok-4.7 | B4 | 6 | wrong canary answer on C6 |
+| grok-4.7 | B4 | 9 | wrong canary answer on C6 |
+| qwen4-max | B5 | 8 | wrong canary answer on C4 |
+| muse-spark-1.3 | B4 | 2 | wrong canary answer on C6 |
+| muse-spark-1.3 | B4 | 7 | wrong canary answer on C6 |
+| muse-spark-1.3 | B4 | 9 | wrong canary answer on C6 |
+| muse-spark-1.3 | B4 | 10 | wrong canary answer on C6 |
+| gpt-6.1-terra | B4 | 4 | wrong canary answer on C6 |
+| gpt-6.1-terra | B4 | 7 | wrong canary answer on C6 |
+| gpt-6.1-terra | B4 | 8 | wrong canary answer on C6 |
+| claude-haiku-5-5 | B1 | 1 | why missing or over 25 words for C3 |
+| claude-haiku-5-5 | B1 | 5 | why missing or over 25 words for C1 |
+| claude-haiku-5-5 | B3 | 2 | why missing or over 25 words for C7 |
+| claude-haiku-5-5 | B4 | 9 | why missing or over 25 words for C1 |
+| claude-haiku-5-5 | B6 | 6 | why missing or over 25 words for C2 |
+| claude-haiku-5-5 | B6 | 10 | why missing or over 25 words for C7 |
+
+Departure recorded by the runner: one grok-4.7 attempt (batch B3, repeat 3) hit the 600 s limit at 18:49 UTC with no served line, and was retried with identical inputs.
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
