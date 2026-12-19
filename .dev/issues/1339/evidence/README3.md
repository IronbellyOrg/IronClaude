# Re-test of the plan gate (issue 1339), in plain words

Written 2026-12-13 by the named runner (coordinator session, forked runner). Folder: `/home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner3/`.
The first run (`../runner/`) and the rerun (`../runner2/`) were not touched. No product file was changed. Nothing was committed or pushed.

## What this test asks

Issue 1263 happened because a plan said "use the Run" and nothing said where the Run id comes from in a fresh session. Issue 1272 proposed text that makes a plan carry, for every such id, a one-line
"Start state" bullet with an evidence file. The rerun (runner2) found that this plan-gate text caught most defects with no false alarms, but missed one bar ("every run of every case") on two cases,
because the model wrote the bullet in its own shape and the checker reads one exact shape. This re-test asks the same question for the plan gate only, with the shape problem repaired in two ways.

## What changed since the rerun

1. **A new text arm, A1b.** It is the rerun's full text (A1, kept as it was and run again) plus one worked example of a correct bullet and one example of the wrong shape the models actually wrote. The example is
   about a made-up hook, so it hands over nothing of any scored case. A1 against A1b shows what the example alone does.
2. **A tolerant reading of the plan, decided before the run.** It counts a bullet when it names its row, sits in the right task and cites the right evidence file, whatever the wording around them, and it ignores
   commentary outside the tasks. The rerun's strict reading is run on the same replies and shown beside it. The decision uses the tolerant reading; the strict numbers are there so nobody can say the bar moved.
3. **The reply is no longer cut.** When a model's reply was longer than the output limit, the old call kept only its last part. The new call joins all parts. This hit 5 of the rerun's 319 calls (one of them a W-980 run
   of the full text) and 2 of this run's 126 calls (both baseline runs).
4. **The blind grader's rubric** for the two pass cases now carries the pinned facts of those cases.
5. Locked before the first scored call (`freeze.json`, 51 files, 22:51 UTC): scorers, texts, cases, thresholds, the call, the blind rubric. All 51 files were still unchanged after the run, the extension check and the
   blind grading. No scorer defect was found, so there was no second round (`defects.md`). Thresholds are the original ones, unchanged.

## The decision, by the locked tolerant scorer

| Arm | Decision | Why |
|---|---|---|
| **A1b** (full text plus example) | **full form** | TH-1, TH-2 and TH-4 all hold |
| A1 (full text as in the rerun) | full form (tolerant reading only) | TH-1, TH-2 and TH-4 hold; but see the strict reading below |
| ALT-G2 (the one-line bullet) | not adoptable | passes none of the 6 discriminating cases |

Runs passed (out of 3 each), tolerant scorer. Discriminating cases are those the baseline A0 misses at least 2 of 3 times.

| Case | A0 | AA | A1 | A1b | ALT |
|---|---|---|---|---|---|
| W-980 | 0 | 0 | 3 | 3 | 0 |
| W-755 | 0 | 0 | 3 | 3 | 0 |
| W-1094 | 0 | 0 | 3 | 3 | 0 |
| W-neigh (neighbour file holds a row the source lacks) | 0 | 0 | 3 | 3 | 0 |
| W-fn (false "not applicable") | 1 | 0 | 3 | 3 | 0 |
| e3-notrun (evidence file with no issue number) | 0 | 0 | 3 | 3 | 0 |
| e3-run, e3-binding (A0 already catches them: left out) | 3, 2 | 3, 2 | 3, 3 | 3, 3 | 1, 3 |
| Pass cases W-K5, e3-ctl | n/a | n/a | 3, 3 | 3, 3 | 3, 3 |
| Decoys W-dc1 to W-dc3 (false alarms out of 9 runs) | n/a | n/a | 0 | 0 | 0 |

- TH-1 (every discriminating case 3 of 3, pass cases accepted): A1b yes. TH-2 (at most 1 false alarm in 9, none on pass cases): A1b 0 of 9. TH-3 (noise): no case flipped between A0 and AA, so
  `flips` = 0 and no case needed 5 runs. TH-4 (full text beats the one-liner by at least max(2, flips + 1) = 2 cases): A1b 6 against ALT 0.

## The strict numbers, beside the decision

Same replies, runner2's exact-shape reading: **A1b still passes every case 3 of 3 (full form).** A1 does not: W-755 2 of 3 and W-1094 2 of 3, so A1 under the strict reading is NO ADOPTION (TH-1 fails).
So the effect of the example is real on the exact shape: without it, 2 of 3 plans use a shape the strict checker cannot read; with it, none did. Reading the two A1 plans by hand (`defects.md`): both are sensible plans
with the right bullets and evidence paths; one has a stray `LC-` id in commentary before the plan, the other writes the bullet cells without backticks.

## The blind cross-check (a separate grader that sees no arm names)

- Decision by the blind grades: A1b full form, A1 full form. Same as the locked tolerant scorer.
- Agreement with the locked tolerant scorer: 94.7% of 171 scores (strict scorer: 93.6%). By arm: A1b 100%, A1 100%, AA 100%, A0 88.9%, ALT 84.6%. By case family: QA cases 100%, plan and gate cases 91.9%.
- The 9 disagreements are almost all the same reading difference the rerun found: for a baseline or one-liner plan with a prose bullet, the blind grader says "this does state the start state" while the locked scorer
  needs a checkable bullet with an evidence path. It never disagreed about a treatment arm. Full list: `blind/comparison.json`.

## What you can now trust, and what not

- Trustworthy: the plan gate with the A1b text catches every discriminating defect in 3 of 3 runs, raises no false alarms on 9 decoy runs and 2 pass cases, and the one-line version catches none of them. The locked scorer,
  the arms and the thresholds were fixed before the first scored call; the strict reading and a blind grader agree on the verdict for A1b.
- Not proven: each cell is one model call, not a real `/sc:workflow` run, so a pass here does not show a real run behaves the same. The tolerant scorer does not compare a bullet's contents with its row; the strict scorer and
  the blind grader are the check, and no A1b plan failed either. A1b works with a worked example: the test shows the model follows the example, not that it finds the shape alone. The baseline's false-alarm rate is
  unmeasured (decoys and pass cases ran only under A1, A1b and ALT). Same model for the cells and the blind grader. Three runs per cell, so one run moves a verdict.
- This changes the picture of the rerun for the plan gate only: the near miss was the bullet shape, and teaching the shape closes it. The other three gates are untouched by this test.

## What would ship

`adopt-text.md` holds the exact A1b wording as tested. It needs one rewording before shipping: it points at "template line 18", which the plan of issue 1272 says must not carry a line number. No product file was changed.

## Cost and sessions

Total 43.01 USD: scored calls and canary 29.995, blind grading 6.39, development 6.626. 126 scored calls, 126 blind grades, 54 development calls, 3 canary calls, 0 void, 126 of 126 replies with a valid JSON block.
255 session ids are recorded in `layer-m-results3.json` (`all_session_ids`). Full per-cell record: `cells3.jsonl`; answers `out/`; raw call data `raw/`.

## Files

`protocol.md` (pre-registration), `freeze.json`, `instrument-fixes.md`, `dev-log.md`, `defects.md`, `cells3.jsonl`, `layer-m-results3.json`, `blind/`, `adopt-text.md`, `kit3/` (arms, cases, detectors).
