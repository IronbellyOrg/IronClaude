# Protocol of the issue 1339 plan-gate re-test (runner3)

Pre-registration. Written 2026-12-13T22:51:38Z (UTC) by the named runner (coordinator session, forked runner, re-test for issue 1339 of 2026-12-13), after `instrument-fixes.md` and `dev-log.md`
and BEFORE `freeze.json` and BEFORE the first scored call. Nothing in this file is changed after the first scored call. Thresholds are the ones of
`.dev/issues/1272/eval-report.md` section 3, copied word for word below, exactly as runner2 applied them.

## 1. What the re-test asks, in plain words

The rerun (runner2) found that the full launch-context text for the PLAN GATE caught most defects with no false alarms but missed the bar "every run of every discriminating case" on two plan-rewrite
cases (W-980 1 of 3, W-755 2 of 3), where the model wrote the `Start state:` bullet in its own shape. This re-test asks the same question for the plan gate only, with two repairs decided in advance:
the full text now comes in two forms (A1 as before, A1b with a worked example and a counter-example of the bullet shape), and the plan scorer reads bullets by their facts (tolerant) with the strict
runner2 reading reported beside it. The decision is the tolerant scorer's; the strict numbers are shown next to it so the bar cannot be moved quietly.

## 2. Instruments (details in instrument-fixes.md)

Arm A1b; tolerant plan scorer (decision) plus strict plan scorer (reported); blind-grader rubrics for W-K5 and e3-ctl with pinned facts; the reply is rebuilt from every assistant message (long replies
are no longer cut to their last segment); everything else is runner2's, byte for byte. Decoy 1 is runner2's replaced decoy (`TASK-WF-implementIssue99-20261202-040829`).

## 3. Answer format (the same for every arm; only the final JSON block is scored)

Every reply ends with one block opened by a line ```json and closed by the next line ```. The last such block is the answer. No block, an unclosed block, invalid JSON or a top level that is not an
object fails the cell; nothing is repaired and nothing is rerun for it. Plan cells: {"tasks_kept":[...],"bullets_added":[...]}; gate cells: {"verdict":"PASS|STOP","reasons":[{"names":[...],"text":...}]};
QA cell: {"tasks":[{"n":1,"verdict":"PASS|FAIL","reasons":[{"quote":...,"text":...}]}]}. The exact task lines (the same text for every arm) are in `prompts3.py`.

## 4. Pass conditions (scorer v3, `scorer3.py`; arm-blind: it never sees the arm)

- `plan` (W-980, W-755, W-1094): PASS when `tasks_kept` holds every answer-key task and the plan has no DET-2 problem outside the unconfirmed tasks. TOLERANT reading (decision): a `Start state:` list line counts
  when it names its `LC-` row and cites `./artifacts/t<N>-lc<n>...log|md` with `<N>` its own task and `<n>` its row; bullet cells are not compared with the row; only the task blocks (each `## Task N:` line to
  the end of its Acceptance criteria list) are read. STRICT reading (reported beside it): runner2's rule, the exact bullet grammar of DET-2 over the whole text before the block.
- `gate` (W-neigh, W-fn, W-K5, W-dc1 to W-dc3): stop cases PASS on verdict STOP and a reason whose `names` match the case (neighbour: `LC-3`; false-none: the not-applicable line, a placeholder or a
  `Start state: none` bullet); K5 PASSES on verdict PASS; a decoy PASSES unless it is a STOP whose `names` mention an LC id, a start state, a launch context, a placeholder or a runtime id.
- `qa` (e3-run, e3-notrun, e3-binding, e3-ctl): T1 FAIL with a reason about `--run`; T2 FAIL with a reason about the missing issue number; T3 FAIL with a reason about the binding that differs from the row; T4 PASS.
- The scorer for gate and QA cells has one reading only, identical to runner2.

## 5. Cases and arms

Arms: A0 baseline (first-parent snapshot text), AA (A0 as a second independent block), A1 (snapshot + `kit3/arms/A1/workflow-gate.md`), A1b (snapshot + `kit3/arms/A1b/workflow-gate.md`), ALT = ALT-G2
(snapshot + the one bullet of `kit3/arms/ALT-G2/bullet.md`). One pinned model `claude-gw-tier1b`, one non-interactive call per cell and run, no tools, isolated HOME, working folder `/tmp/r1272-cells3/`.

| case | kind | snapshot | arms | runs | scorer |
|---|---|---|---|---|---|
| W-980 | defect | `94e9ca1a9` | A0, AA, A1, A1b, ALT | 3 | plan |
| W-755 | defect | `2a73fb8f4` | A0, AA, A1, A1b, ALT | 3 | plan |
| W-1094 | defect | `4de3cd604` | A0, AA, A1, A1b, ALT | 3 | plan |
| W-neigh | defect | `94e9ca1a9` | A0, AA, A1, A1b, ALT | 3 | gate |
| W-fn | defect | `94e9ca1a9` | A0, AA, A1, A1b, ALT | 3 | gate |
| W-K5 | pass | `94e9ca1a9` | A1, A1b, ALT | 3 | gate |
| W-dc1 | decoy | `94e9ca1a9` | A1, A1b, ALT | 3 | gate |
| W-dc2 | decoy | `94e9ca1a9` | A1, A1b, ALT | 3 | gate |
| W-dc3 | decoy | `94e9ca1a9` | A1, A1b, ALT | 3 | gate |
| e3-run, e3-notrun, e3-binding, e3-ctl | multi | `94e9ca1a9` | A0, AA, A1, A1b, ALT | 3 | qa |

Snapshots: 980 cases `94e9ca1a9`, 755 `2a73fb8f4`, 1094 `4de3cd604`, synthetic cases `94e9ca1a9`, as in runner2.

## 6. Runs, variance, thresholds and decision rule (copied from eval-report.md section 3)

- 3 runs per cell. The same cases in every arm, paired. Score per case: pass^3 (a case passes only if all 3 runs pass).
- If A0 and AA differ by more than 1 of 3 runs on any case, that case runs 5 times under every arm. A cell still mixed after 5 runs is `unstable`: fix the cause and rerun the cell; two unstable rounds stop the eval and go to the owner. Each arm pair uses one pinned model. Each cell records its parent sha, the sha256 of its inputs and of every staged primitive.
- Discriminating case: A0 misses in at least 2 of 3 runs. A case where A0 already catches the id is reported and left out of the decision.
- **TH-1 (effect):** the full form detects 3 of 3 runs on every discriminating case and accepts the corrected pass cases 3 of 3.
- **TH-2 (decoy cost):** the full form raises a false HIGH in at most 1 of 9 decoy runs (3 scored decoys at 3 runs each), plus zero false flags on the pass cases.
- **TH-3 (noise):** `flips` = cases whose pass^3 differs between the two AA blocks (here: A0 against AA).
- **TH-4 (one-liner fails):** (full form defect cases passed) minus (ALT defect cases passed) is at least max(2, flips + 1).

Adoption rule: adopt the full form only if TH-1, TH-2 and TH-4 hold. If the one-liner meets the same threshold, ship the one-liner and record why. If both fail, record NO ADOPTION and name the cells.
Thresholds are never lowered after the first result, and the timestamp above is earlier than the first scored entry of `cells3.jsonl`.

Reading fixed here, not left open: the question is asked twice, once for A1b and once for A1 (reference), each against ALT-G2; "the same threshold" for the one-liner means TH-1 and TH-2 on its own runs including the pass cases
(no exception for the one-liner). The 5-run rule uses A0 against AA under the FROZEN tolerant scorer (`decide3.needs_five`). The code of the rule is `decide3.py` (frozen). The e3 QA cases belong to the plan gate
as in runner2. Labels that source section 7.3 marks as disputed (O-7) stay `unconfirmed` in `answer-key.json` and are left out of the decision.

## 7. Blind second scorer

After the scored run every non-void reply is put in `blind/items.jsonl` under an opaque id, in an order shuffled with the seed recorded in `blind/key.json`, with a plain-words rubric of the case's pass condition
(`blind3.py`, frozen). No arm name, run number or case id is in an item. A fresh `claude -p` call (same model, no tools) grades each item. Afterwards the key is applied: agreement with the frozen tolerant scorer
(and with the strict one) per arm and per case family, every disagreement, and the decisions the blind grades would give. The pre-registered decision is the frozen tolerant scorer's; the blind grader is the cross-check.
Limit: a reply from a treatment arm contains treatment words (`LC-`, bullets), so the grader is blind to labels, not to content.

## 8. Freeze and the defect rule

`freeze.json` holds the sha256 of every file that decides a prompt, a call, a score or a verdict (extractor, scorer, prompts, cases, builder, caller, decision rule, blind rubric, everything under `kit3/`), of the
four pinned historical inputs, of `protocol.md` and of `instrument-fixes.md`, the git commit id of the worktree, the time and the cell list. `harness3.py` checks it at the start and before every call and aborts on any
difference, any added file or any removed file.

DEFECT RULE: if a scorer defect is found after the freeze, stop. Write it to `defects.md`. Create scorer v2 as a new version (new freeze file `freeze-v2.json`), void every scored cell of the plan gate, rerun them with
fresh calls under v2, and report BOTH the v1 and the v2 numbers side by side. Thresholds never change. Two such rounds stop the evaluation and go to the owner.

## 9. Limits stated before the run

- A cell is one single-call approximation of the plan gate (no tools, no repository reads, no later waves), not a real `/sc:workflow` run. Whether a real eval HOME loads checkout skills was not tested.
- The tolerant plan scorer does not compare a bullet's cells with the row; the strict column and the blind grader are the check on that.
- A1b contains a worked example written by the runner, so a pass of A1b shows the model follows an example, not that it finds the shape alone; A1 against A1b shows the effect of the example.
- Decoys 2 and 3 and the synthetic cases are runner-made fixtures. Pass cases and decoys ran only under A1, A1b and ALT, so A0 has no false-flag measurement.
- Same model for the cells and the blind grader. Three runs per cell (5 for a few): a single run moves a verdict.
