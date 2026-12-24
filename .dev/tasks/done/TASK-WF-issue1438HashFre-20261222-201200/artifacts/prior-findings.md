review: 2 of 4

Scope: the reviewer read the brief, the full `diff -w` output, the PRIOR report with its disposition table, and the whole CANDIDATE, and read these code files read-only: `src/superclaude/cli/review/panel.py` (lines 500 to 728), `src/superclaude/cli/review/data/review-tiers.default.json`, `pyproject.toml` (lines 170 to 199), `src/superclaude/cli/review/decide/eval/evidence.py` (lines 70 to 109) and `tests/skills/test_model_alias_policy.py` (grep only). It ran nothing.

(Saved copy: the evidence block is shortened to the lines each prior blocker depends on; the decisions, findings and the findings block are verbatim from the reviewer's reply.)

## Step 1: Evidence block

BEFORE (baseline, Task 6): `the environment (the git head, the Python version and the `uv.lock` digest) ... `verify` recomputes everything and names the first group and item that differs`
AFTER (candidate, Constraints): `Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.`
AFTER (candidate, Task 6): `an environment group (the git head, the Python version, the `uv.lock` digest and the digests of `process.py`, `runner_env.py` and `runner_judge.py`) that is recorded and reported and never gates.` and `` `run` reads its freeze root from the stored `freeze.json` and never recomputes it.``
BEFORE (Task 14): `select_grader(candidates, judge_models, tiers, env, run_id)` ... `and `strict_distinct=True`, rechecks separation on the result`
AFTER (Task 14): `(and `strict_distinct` only for a template that declares distinct seats, never for one that declares repeated seats), rejects with a named reason any resolution that holds a stand-in seat or does not equal an evaluated passing arm`
BEFORE (Task 2): `repeat r of a panel uses repeat r of each seat's model`
AFTER (Task 2): `a same-model pair uses calls 2r minus 1 and 2r for repeat r (calls 1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10); solo arms use calls 1 to 5`
AFTER (Task 2): `an arm passes when k_arm times D is at least k_opus times D minus N times n. The comparison never uses floating point. Only the majority aggregation mode can make an arm pass`
AFTER (Task 9): `Stop before the freeze, record the reason in `./artifacts/preflight.md` and ask the coordinator, when claude-opus-5-5 cannot be served, when no larger model can be served, when no smaller model can be served, or when no live call can be made at all`
BEFORE (Task 7): `Stage h2 runs every smaller model 10 times per batch.`
AFTER (Task 7): `The call counts of every stage are derived from the confirmed frozen configuration of `analysis-plan.md` and `arms.json` (the five gold runs stay explicit)`

## Prior blocker decisions

- M1: resolved. Task 14 drops `strict_distinct` for repeated seats and refuses any resolution that is not an evaluated passing arm; Task 2 adds the shippable mark; Task 16 requires `panel resolve` to equal the arm.
- M2: resolved. The Task 16 check reads "a grader whose resolution equals an evaluated passing arm of a different family, or fails closed with the family-collision refusal"; Task 17 repeats it for covered and uncovered families.
- M3: resolved. The environment group is recorded and non-gating, the root is gated on three groups only, `run` reads the stored root, and the constraint allows commits that change no hashed file.
- M4: resolved. Only the majority mode can make an arm pass, and a total best-passing order is stated, with how a missing cost sorts.
- M5: resolved. Task 9 stops when Opus, all larger models or all smaller models are unservable; tests cover those three cases.
- M13: resolved. The usable-reference rule (3 of 5 valid, 80 percent of items) gives "reference unavailable" with no arm passing; the Task 5 test covers the all-INVALID case.
- M14: resolved. The seat-to-pool map gives a same-model pair calls (1,2) to (9,10); the Task 5 test requires distinct call ids and exactly five composed repeats.
- M15: resolved. The format check is limited to new mutable files; the decide modules are checked by hash and an empty diff.
- M16: resolved. Fewer than two qualifying larger families records the count, blocks shipping and asks the owner; a test covers zero to three qualifying families.
- M17: resolved. Task 7 derives call counts from the confirmed configuration, Task 8 requires updating every dependent count, and Task 12's check uses the confirmed repeat count.
- M18: resolved. The integer pass rule is correct algebra; at 40 items, 6 versus 8 with margin 5/100 gives 600 >= 600, which passes; the tie test is in Task 5.
- M19: resolved. An INVALID or reply-rejected seat makes the panel repeat INVALID and it is never passed to `aggregate`; tests cover two-seat and three-seat panels.
- M20: resolved. `select_grader` takes an explicit environment and rejects stand-in seats with a named reason; `--env` defaults to `gateway`; Tasks 16 and 17 state the environment of each check.

Medium findings M6 to M10 and M21 to M28: the candidate does not repeat them (the CI variant hashes no prompt; `evidence.py` and `runner_supervisor.py` are hashed; preflight uses its own folder; effort is carried in `arms.json`; a study id exists; rows carry a stage, a scored flag and a freeze root). Not regraded.

## Findings

| # | Origin | Grade | Finding |
|---|---|---|---|
| R1 | changed | Medium | Task 16 pass branch: "each equals an evaluated passing arm and the set covers at least two families". |
| R2 | changed | Medium | Task 17 check: "the `anthropic-only` environment used by the consumers gives the named stand-in refusal". |
| R3 | changed | Note | Task 11 hard-codes the larger-model repeat count and the row count. |
| R4 | changed | Note | Task 9 says the frozen decide modules are excluded from formatting. |

R1 (Medium). The condition is unpassable if only one family has a shippable passing arm in the majority mode. The source asks for 2 to 3 templates only on the fallback. The stop rule in Task 2 covers the larger-model fallback only; the pass branch has no stop or ask rule. No named decision rests on it, because the family rule already fails closed through the named refusal, so it is not blocking.

R2 (Medium). In the `anthropic-only` environment of `review-tiers.default.json:38-40`, stand-ins exist only for tiers 2, 2b, 3, 4, 5b and 5c; tiers 1a, 1b and 5a have none. A shipped Sonnet-based template (tier1b, first model Sonnet) resolves to Sonnet there with `stand_in` false and equals its evaluated arm, so the unconditional "gives the named stand-in refusal" check fails for a valid outcome. The wording should say that candidates which seat a stand-in tier are refused with the named reason, while one that equals its arm passes.

R3 (Note). Task 11 says "5 repeats each" and "batches times 5"; Tasks 7 and 8 derive counts from the confirmed configuration, so Task 11 is the one stage still hard-coded.

R4 (Note). `pyproject.toml:182-189` excludes only six decide files from formatting (`_proc.py`, `cases.py`, `harvest.py`, `judge.py`, `leak.py`, `stats.py`), not `calls.py`, `evidence.py` or `runner_supervisor.py`, which Task 6 hashes. The check runs on new files only, so no check fails; the parenthetical is overbroad.

## Follow-up candidates (Medium and Note only)

- R1: add a pass-branch stop-and-ask rule for fewer than two passing shippable families, or drop "the set covers at least two families" (Task 16).
- R2: reword the Task 17 check, and the matching Task 15 wording, so the named stand-in refusal applies to candidates that seat a stand-in tier (Tasks 15 and 17).
- R3: change Task 11 to "the confirmed repeat count (5 by default)".
- R4: say only the files `pyproject.toml` lists are excluded from formatting, and that the other hashed decide modules are checked by hash and empty diff.

Not checked (the reviewer cannot run anything): whether the `scripts/ruff.sh` run passes on the new files; whether `panel resolve` for any real template meets the shippable mark (this depends on tier order; muse-wonder-full-1.0 sits second in tier1b and is likely not expressible). The shippable mark and the stop rule handle the second point.

Coverage: scoped pass on the changed lines and the 13 prior blockers; the whole candidate was read; the earlier reviews were not rerun.

verdict: PASS
scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "R1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "each equals an evaluated passing arm and the set covers at least two families", "refs": [], "claim": "The pass branch of Task 16 demands a two-family set but has no stop-and-ask rule when only one family has a shippable passing arm, so the condition can be unpassable."}
{"id": "R2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "that the `anthropic-only` environment used by the consumers gives the named stand-in refusal", "refs": [], "claim": "In anthropic-only, tiers 1a, 1b and 5a have no stand-ins, so a shipped Sonnet template resolves exactly and passes, and the unconditional stand-in-refusal check fails for that valid outcome."}
{"id": "R3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "on every batch, 5 repeats each, as `arms.json` lists them", "refs": [], "claim": "Task 11 hard-codes the larger-model repeat count while Task 7 and Task 8 derive counts from the confirmed configuration."}
{"id": "R4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the frozen decide modules are excluded by the existing project configuration and are checked by hash and an empty diff instead", "refs": [], "claim": "pyproject.toml excludes only six decide files from formatting, not calls.py, evidence.py or runner_supervisor.py, so the statement is overbroad though no check depends on it."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
{"prior": "M13", "status": "resolved"}
{"prior": "M14", "status": "resolved"}
{"prior": "M15", "status": "resolved"}
{"prior": "M16", "status": "resolved"}
{"prior": "M17", "status": "resolved"}
{"prior": "M18", "status": "resolved"}
{"prior": "M19", "status": "resolved"}
{"prior": "M20", "status": "resolved"}
```
