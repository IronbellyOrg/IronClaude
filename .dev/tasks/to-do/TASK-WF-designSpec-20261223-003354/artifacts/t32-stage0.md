# Task 32: Stage 0 results

Private study folders under `/home/coder/.cache/handoff-eval/` (mode 0700). Hashes and results only here: no case text, no key.

## Freezes

| Study | Kind | Root | State |
|---|---|---|---|
| `handoff-1402-20261223` | preliminary | `0851cb963ce2286aa739e755a36e0d1553f5565c2596cbdf66be01cd5b512b43` | stopped in Stage 0, replaced |
| `handoff-1402-20261223b` | preliminary | `9627878fa0185a97d6b01a6d99233063bc1250f87771f3e65564c57de30a4032` | made 2026-12-23, verify passed; for the second run |

Final lock of study `handoff-1402-20261223c`: `851a4f76dc6953ef8593c3a291f1c3a91b371b98a5e44d2413ddaa3a52a169c3` (2026-12-23, 87 items, verify passed; analysis plan sha256 `9758256edd87e8261bde4dab520da5f46f9d25b289272c70b6facdf7dc53a056`). No scored call has been made.

## Study `handoff-1402-20261223c` (the one to run)

Preliminary lock `e4532c842efc72d2218a5f1e813a7bdc65825fa30d77b0de48b0309cc89d7300` (2026-12-23, verify passed). It replaces `handoff-1402-20261223b`, which was locked but never run: `glm-5.4` was taken out of all testing afterwards (owner). Stage 0 probes 8 models.

## First run: `handoff-1402-20261223` (coordinator, 15:13 to 16:11Z, fixed checks not yet in)

- Scorer validation passed. All 9 models passed P-ID. P-BLEED: 40 calls, 0 substitutions, 0 other faults.
- Needles: every model found 3 of 3.
- Judge pairs: 9 agreed on 38 to 40 of 40. `glm-5.4+gpt-6-luna` agreed on 29, and the run stopped.
- **The stop was false.** Rebuilt from `models.jsonl` (all 10 pairs match the recorded counts): the 11 missing agreements were calls with no answer, 0 were different verdicts. Claude Code reinstalled itself on the machine at 15:42, 15:47 and 15:51Z (coordinator).
- **`glm-5.4` page: changed (a real miss).** One read call returned all 241 lines identical to the file; the reply had all 241 lines and ended normally, with 8 lines where a word was dropped, added or swapped. A copying slip, not a cut read. Recorded; `page_chars` stays 24,000, because `glm-5.4` is not in any seat list of the real command (coordinator ruling, q-1b1ae7). It joins the real command only after it passes this check.
- **`gpt-6.1-sol` line: not tested, although recorded as changed.** The call (`runs/3837e4afe7b0/calls/22`) never ran: its proxy could not open its port (`Address already in use`, 15:20:55Z), there is no reply file, and the check made one try only. `line_cap` stays 8,000: the coordinator withdrew the ruling to lower it (q-d5c45e). The final lock waits until this model has really returned the 8,000-character line.
- The `glm-5.4` page call did run (two served lines in its proxy log, 196 s, no port error), so its miss stands.
- **Port fault, cause (coordinator):** every eval on this machine uses the same three proxy ports (41101 to 41103, `proxy.py` `BASE_PORT`), so two evals at once collide. They are run one at a time.

## Fix before the second run

A call with no complete reply is now rerun at most twice and is never counted against a model: such a check is "not measured" and Stage 0 is repeated (judge check, identity, long text).

## Probe size fix (found by review)

The first run's page held about 22,300 characters and its line about 7,500, not the stated 24,000 and 8,000: the filler lines were shorter than assumed. The probe now sends the exact sizes. The first run's page and line results therefore hold only for the smaller texts.

## Second run: `handoff-1402-20261223c` (coordinator, 2026-12-23)

A first try from 20:03 to 20:57Z was void for the parallel check: two stopped proxies of the 1438 study still held ports 41101 and 41102 (39 of 40 calls never ran). The coordinator ran it again with the ports free. Results (`study/probes.json`):

| Model | Identity (P-ID) | Needles found | 8,000-character line | 24,000-character page |
|---|---|---|---|---|
| `claude-haiku-5-5` | passed | 3 of 3 | unchanged | changed |
| `gpt-6-luna` | passed | 3 of 3 | unchanged | changed |
| `gpt-6.1-sol` | passed | 3 of 3 | unchanged | unchanged |
| `gpt-6.1-terra` | passed | 3 of 3 | unchanged | unchanged |
| `grok-4.7` | passed | 3 of 3 | unchanged | unchanged |
| `muse-ember-1.1` | passed | 3 of 3 | unchanged | changed |
| `muse-spark-1.3` | passed | 3 of 3 | unchanged | **not measured** |
| `muse-wonder-1.0` | passed | 3 of 3 | unchanged | unchanged |

- Scorer validation passed. Judge pairs agreed on 39 or 40 of 40. P-BLEED: 40 calls, 0 substitutions, 0 other faults.
- **The three changed pages** each have one line of 240 that differs, by one short word left out. All 240 lines came back. A copying slip, not a cut read.
- **The `muse-spark-1.3` page** came back with all 240 lines unchanged, but the reply file was held back: the secret scanner matched `github_token` inside the `signature` field of the reply (174,823 characters of opaque data the server adds, not text of the model). By the plan's rule such a read does not count.
- **What follows by the plan's rules:** no scored stage starts while a result is not measured, so Stage 0 is run again. Haiku, luna and ember are in the seat lists of the real command, so their changed page lowers `page_chars`. The 15 combinations are unaffected by the unmeasured model (in none of them); none is excluded.
