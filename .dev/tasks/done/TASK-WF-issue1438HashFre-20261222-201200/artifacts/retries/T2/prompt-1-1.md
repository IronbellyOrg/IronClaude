2d17bdf0618a589e826e3820ac7639e98972d0e2
Review one task for spec compliance.

Task brief: ## Task 2: Write the analysis plan with the measures, bounds, threshold and frozen choices

Depends on: Task 1

Create `tests/review/grader_eval/analysis-plan.md`, the document the scorers, arms and cases are judged against and that is frozen with them. Defaults to write (the owner confirms them in Task 8). Unit and counts: the grading unit is one rendered stop-rule batch (rubric, up to 6 claims, one blocking canary and one minor canary); each model is called 5 times per batch (the gold standard is 5 Opus runs); each smaller model is called 10 times per batch so that a same-model two-seat panel has two separate calls per seat and repeat. Primary measure: the consistency rate, the share of real (non-canary) claim items whose blocking verdict is identical in every one of the 5 repeats; a repeat that is INVALID, fails the reply check, or (for a panel) has an undecided aggregate counts against consistency, so an undecided verdict is never consistent for the pass test. Reported beside it: agreement with the Opus majority verdict per item, canary accuracy and valid-reply rate, the tie share per arm, median wall seconds per batch (the slowest seat) and median tokens per batch (all seats, in plus out), each rate with its Wilson interval, and a seeded bootstrap difference to Opus. Quality means agreement with the Opus majority plus canary accuracy; the authored labels of Task 4 are used only to balance and validate the cases.

Usable gold reference: an Opus repeat set is usable for an item when at least 3 of its 5 Opus repeats are valid; the reference verdict is the majority of the valid Opus repeats and an item with no majority gets no reference verdict. When fewer than 80 percent of the real items have a usable reference, the study result is "reference unavailable", the study stops and no arm is classified as passing.

Pass rule in integers: with n real items, k_arm consistent items for the arm, k_opus for Opus and a margin of N over D (proposed 5 over 100), an arm passes when k_arm times D is at least k_opus times D minus N times n. The comparison never uses floating point. Only the majority aggregation mode can make an arm pass; the unanimous and average modes are reported and never trigger a branch. A panel repeat with any INVALID or reply-rejected seat is itself INVALID and is never aggregated from the remaining seats.

Arms: one Opus arm; the larger single models claude-sonnet-5-5, gpt-6.1-sol and muse-wonder-full-1.0 (tiers 1a and 1b); and, from the smaller models of tiers 2, 2b, 3, 4 and 5 (glm-5.4, grok-4.7, qwen4-max, muse-wonder-1.0, muse-spark-1.3, gpt-6.1-terra, gpt-6-luna, muse-ember-1.1, claude-haiku-5-5) every solo arm, every same-model two-seat arm, every two-seat arm of two different families, and every three-seat arm of three different families built from the first model of each family in tier order (glm, grok, qwen, muse, gpt, haiku). Each arm carries one accepted effort per model, frozen with the arms; GLM models have recorded refusals for some effort values, so the effort is verified in Task 9 before the freeze. Removing a model removes every arm that seats it and never re-derives the first-model arms.

Panel arms are composed offline from the per-model run pools (seats are independent calls). Seat-to-pool map: distinct-model seats use call r of each model for repeat r; a same-model pair uses calls 2r minus 1 and 2r for repeat r (calls 1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10); solo arms use calls 1 to 5. Aggregation modes are majority (primary), unanimous and average, with a tie recorded as an undecided verdict. Each arm is marked shippable only when a packaged panel template can express its models, seat count and aggregation mode.

Hypotheses and order: the two hypotheses are answered in the owner's order, first whether any single larger model passes, then whether any one-to-three seat panel of smaller models passes and at what time and token cost against Opus; both are always answered. Best passing setup, a total order: highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then arm id; a missing cost value sorts last. Fallback rule: a passing smaller-model setup (GLM and Qwen included) takes the pass branch; the fallback branch applies only when no shippable smaller-model setup passes, and then ships 2 to 3 templates on different families among Sonnet, Sol and Wonder, each equal to a larger-model arm that passed the first hypothesis. Family coverage: for each judge model in the family map the shipped set gives an evaluated passing grader of a different family or a named family-collision refusal; when fewer than two allowed larger families have passing shippable arms the count is recorded, shipping is blocked and the owner is asked; a model is never duplicated and a failed arm is never shipped to make the count.

Numbers the owner may change at Task 8: the margin, the repeat counts, the minimum case count, the 80 percent reference share, the model list and the frozen choices above. State the bootstrap seed value, the study id rule (each study has an id, rows and the freeze carry it, a rerun starts a new study and keeps the old files), and that a change after the first scored call means a rerun. Many arms are compared, so results are reported with intervals and not cherry-picked.

Acceptance criteria:
T2.AC1: `tests/review/grader_eval/analysis-plan.md` defines every measure above with its formula, the repeat counts, the INVALID rule, the usable-reference rule, the integer pass rule, the seat-to-pool map, the aggregation modes, the arm rules, the best-passing order, the hypothesis order, the fallback and family-coverage rules, the effort rule, the study id rule and the bootstrap seed value.
T2.AC2: The threshold line reads `threshold margin: 0.05 (proposed, awaiting owner confirmation)` so Task 8 can replace the marker with the confirmation.
T2.AC3: The file lists the numbers the owner may change and the files the freeze will hash.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 2d17bdf0618a589e826e3820ac7639e98972d0e2
Diff against the start snapshot: diff --git a/tests/review/grader_eval/analysis-plan.md b/tests/review/grader_eval/analysis-plan.md
new file mode 100644
index 000000000..73d222d35
--- /dev/null
+++ b/tests/review/grader_eval/analysis-plan.md
@@ -0,0 +1,127 @@
+# Grader evaluation: analysis plan (issue 1438)
+
+This file is frozen with the cases and the arms. The scorers, the arms and the cases are judged against it. Defaults below are proposals until the owner confirms them (Task 8 of the plan); a change after the first scored call means a rerun of the study under a new study id, never a rescore.
+
+threshold margin: 0.05 (proposed, awaiting owner confirmation)
+
+## Study id and storage
+
+- Study id: `grader-eval-1438-<n>`, first study `grader-eval-1438-1`. Every row of `tests/review/grader_eval/results.jsonl` and the file `tests/review/grader_eval/freeze.json` carry the study id.
+- A rerun starts a new study id (`grader-eval-1438-2`, and so on) with new storage and keeps the files of the old study. A scored row of a study makes `freeze` of that study refuse.
+- Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed.
+- Bootstrap seed: `1438` (every seeded difference to Opus uses `bootstrap(cases, fn, seed=1438)` of `src/superclaude/cli/review/decide/eval/stats.py`, 10000 resamples).
+
+## What is graded
+
+- The grading task is the stop-rule claim grader: blind grading of review claims as blocking or minor under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`.
+- The unit is one rendered batch: the rubric, up to 6 claims and two canaries (one blocking, one minor), rendered by `render_batch` of `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`. The reply is one JSON line per claim, checked by `evaluate_reply`.
+- An item is one real (non-canary) claim. Canaries are outside every item denominator.
+- Labels authored in the case file are used only to balance and validate the cases, never as the quality reference. The quality reference is the Opus majority verdict.
+
+## Repeat counts
+
+- Gold standard: claude-opus-5-5, 5 calls per batch.
+- Larger single models (claude-sonnet-5-5, gpt-6.1-sol, muse-wonder-full-1.0): 5 calls per batch each.
+- Smaller models: 10 calls per batch each, so that a same-model two-seat panel has two separate calls per seat and repeat.
+- Minimum case count: 36 items in at least 6 batches (see `cases.json`).
+- Call counts per stage, with B batches: gold 5 x B; h1 3 x 5 x B; h2 (number of served smaller models) x 10 x B. The runner derives these counts from the confirmed configuration and never from a constant.
+
+## Measures
+
+All rates are over the n real items of the study. Each rate is reported with its 95 percent Wilson interval (`wilson(k, n)`).
+
+1. **Repeat verdict.** For item i and repeat r an arm gives one of: `blocking`, `minor`, `INVALID`, `undecided`.
+   - A call is INVALID when its served model differs from the requested model or is unknown (status not `served` in the evidence capture of `src/superclaude/cli/review/decide/eval/evidence.py`), when the call fails after the supervisor's retries, or when the reply fails `evaluate_reply` (not JSON lines, wrong keys, unknown or repeated claim id, a missing claim, `why` over 25 words, a wrong canary answer). An INVALID reply is never repaired and never rescored.
+   - A panel repeat with any INVALID seat is itself INVALID and is never aggregated from the remaining seats.
+   - A panel aggregate with no majority (an exact tie) is `undecided`.
+2. **Consistency rate (primary measure).** k_arm = the number of real items whose repeat verdict is identical in every one of the R repeats (R = 5) with no INVALID and no undecided repeat. Consistency = k_arm / n. An INVALID or undecided repeat counts against consistency, so an undecided verdict is never consistent for the pass test.
+3. **Agreement with the Opus majority.** The reference verdict of item i is the majority of the valid Opus repeats (see the usable-reference rule). For items with a reference, agreement = (repeats whose verdict equals the reference) / (R x number of items with a reference); INVALID and undecided repeats count as disagreement. Repeats are not independent, so the interval is indicative.
+4. **Canary accuracy and valid-reply rate.** Valid-reply rate = replies that pass `evaluate_reply` / call attempts that ended terminal. Canary accuracy = replies that parse and answer both canaries as the canary file says / replies that parse.
+5. **Tie share.** For a panel arm: undecided repeat-items / valid panel repeat-items. Solo arms have tie share 0.
+6. **Time.** Median wall seconds per batch: for a panel repeat the slowest seat (seats run side by side); the `seconds` field of the call rows.
+7. **Tokens.** Median tokens per batch: for a panel repeat the sum over all seats of `tokens_in` plus `tokens_out`. A missing cost value sorts last in every order below.
+8. **Difference to Opus.** A seeded bootstrap interval (seed 1438) of the consistency difference arm minus Opus over cases (the items are resampled).
+9. **Quality** means agreement with the Opus majority plus canary accuracy. **Reliability** means consistency plus valid-reply rate.
+
+## Usable gold reference
+
+- An item has a usable Opus reference when at least 3 of its 5 Opus repeats are valid and the valid repeats have a strict majority verdict. An item with no majority gets no reference verdict.
+- When usable items x 100 is below 80 x n (fewer than 80 percent of the real items), the study result is "reference unavailable": the study stops, no arm is classified as passing and the coordinator is asked.
+
+## Pass rule (integers only)
+
+With n real items, k_arm consistent items for the arm, k_opus for Opus, and a margin written as N over D (proposed 5 over 100): the arm passes when
+
+k_arm x D >= k_opus x D - N x n
+
+No floating point is used in the comparison. At 40 items with margin 5 over 100 an arm with 2 fewer consistent items than Opus passes exactly on the tie (3800 >= 3800); with 3 fewer it does not.
+
+Only the majority aggregation mode can make an arm pass. The unanimous and average modes are reported and never trigger a branch.
+
+## Arms
+
+- One Opus arm: claude-opus-5-5, solo.
+- Larger single-model arms: claude-sonnet-5-5, gpt-6.1-sol and muse-wonder-full-1.0 (tiers 1a and 1b), solo.
+- Smaller-model arms, from the smaller models of tiers 2, 2b, 3, 4 and 5 (glm-5.4, grok-4.7, qwen4-max, muse-wonder-1.0, muse-spark-1.3, gpt-6.1-terra, gpt-6-luna, muse-ember-1.1, claude-haiku-5-5):
+  - every solo arm (9);
+  - every same-model two-seat arm (9);
+  - every two-seat arm of two different families, unordered (32: 36 pairs minus 3 muse pairs minus 1 gpt pair);
+  - every three-seat arm of three different families built from the first model of each family in tier order: glm-5.4, grok-4.7, qwen4-max, muse-wonder-1.0, gpt-6.1-terra, claude-haiku-5-5 (20 arms).
+  - Smaller-model arms total 70; the whole study lists 74 arms. Task 5 counts them from `arms.json` and the count in this file is replaced by the file's count if they differ.
+- Family of a model is its entry in the `classes` map of `src/superclaude/cli/review/data/review-tiers.default.json`.
+- Effort rule: each model carries one accepted effort in `arms.json`, frozen with the arms. Some GLM models have recorded refusals for some effort values, so every effort is verified by the Task 9 preflight before the freeze. An effort refusal is reported separately from an unservable model. A retry at another effort is allowed before the freeze and only with a verified value.
+- Removing a model (Task 9 pruning) removes every arm that seats it. The first-model arms are never re-derived.
+- Each arm is marked shippable only when a packaged panel template can express its models, its seat count and its aggregation mode.
+
+## Offline panel composition
+
+Seats are independent calls, so panel arms are composed offline from the per-model run pools (no extra live call):
+
+- Solo arms use calls 1 to 5 of the model for repeats 1 to 5.
+- Distinct-model seats use call r of each model for repeat r.
+- A same-model two-seat pair uses calls 2r - 1 and 2r for repeat r: calls 1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10, so ten calls give exactly five composed repeats and the two seats are two distinct calls.
+
+Aggregation modes (module `src/superclaude/cli/review/grader.py`, the shared `aggregate`):
+
+- `majority`: blocking when more than half of the seats say blocking, minor when more than half say minor, `undecided` on an exact tie (only possible with two seats).
+- `unanimous`: blocking when every seat says blocking, minor when every seat says minor, `undecided` otherwise.
+- `average`: the score is the share of seats saying blocking; blocking when the score is above 0.5, minor when below, `undecided` at exactly 0.5. With boolean seat verdicts this equals `majority`; it is kept because the score is reported and a later seat may give a graded answer.
+
+## Hypotheses and order
+
+Both hypotheses are always answered, in the owner's order:
+
+1. First: does any single larger model pass the pass rule against Opus.
+2. Second: does any one-to-three-seat panel of smaller models pass in the majority mode, and at what median time and token cost against Opus.
+
+Quality, feasibility, reliability, advantages and limits are reported beside them. Many arms are compared, so results are reported with intervals and none is chosen by cherry-picking.
+
+## Best passing setup (total order)
+
+Highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then arm id. A missing cost value sorts last.
+
+## Fallback and family coverage
+
+- A passing smaller-model setup (GLM and Qwen included) takes the pass branch and its shippable arms are shipped.
+- The fallback branch applies only when no shippable smaller-model setup passes. It then ships 2 to 3 templates on different families among Sonnet, Sol and Wonder, each equal to a larger-model arm that passed the first hypothesis.
+- Family coverage: for each judge model in the family map, the shipped set gives an evaluated passing grader of a different family, or a named family-collision refusal. When fewer than two allowed larger families have passing shippable arms, the count is recorded, shipping is blocked and the owner is asked. A model is never duplicated and a failed arm is never shipped to make the count.
+
+## Numbers the owner may change (Task 8)
+
+- the threshold margin (proposed 5 over 100);
+- the repeat counts (5 for gold and larger models, 10 for smaller models);
+- the minimum case count (36 items, 6 batches);
+- the usable-reference share (80 percent) and the 3-of-5 valid-repeat rule;
+- the model list and the frozen choices above (arm rules, effort per model, aggregation modes, best-passing order, fallback rule).
+
+A change after Task 8 and before the freeze edits this file and `arms.json` and every count that derives from them. A change after the first scored call is a rerun under a new study id.
+
+## Files the freeze hashes
+
+Gated groups (their root hash decides whether a run may start):
+
+- cases: `tests/review/grader_eval/cases.json` and each rendered batch prompt;
+- scorers: every `src/superclaude/cli/review/grader_eval/*.py`, `src/superclaude/cli/review/grader.py`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `refs/rubric.md`, `refs/canaries.json` of that skill, this file, and the decide modules `stats.py`, `calls.py`, `evidence.py` and `runner_supervisor.py`;
+- arms: `tests/review/grader_eval/arms.json` and `src/superclaude/cli/review/data/review-tiers.default.json`.
+
+Recorded and reported, never gating: the git head, the Python version, the `uv.lock` digest and the digests of `process.py`, `runner_env.py` and `runner_judge.py`.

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
