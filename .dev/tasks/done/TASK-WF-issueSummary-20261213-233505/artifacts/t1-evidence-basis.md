# Evidence basis for adopting the tested plan-gate wording (issue 1339, Task 1)

Source files (copies under `.dev/issues/1339/evidence/`): `freeze.json`, `layer-m-results3.json`, `protocol.md`, `README3.md`. Values below were read with `jq` and `sha256sum` on 2026-12-14. No product file was changed by this task and no model call was made.

## 1. A frozen run exists, with hashes recorded before the first call (REQ-1339001)

- `jq '.frozen_at' freeze.json` gives `2026-12-13T22:51:38Z`. `jq '.frozen_at' layer-m-results3.json` gives the same value.
- `protocol.md` line 66 states: "the timestamp above is earlier than the first scored entry of `cells3.jsonl`", and its header says it was written 2026-12-13T22:51:38Z "BEFORE `freeze.json` and BEFORE the first scored call".
- `freeze.json` records hashes before the first call: `protocol_md_sha256` = `47d9fb69a8e1fd74048180a812fee66b2484c28578e4ef170bb139855bc17924`, `scorer_hash` = `ae3e5dee9600565939a59391204d13f09ab6b0b02c36bfa62a153eb4fd77cfa3`, 51 frozen files, 126 scored calls in the first pass, model `claude-gw-tier1b`.
- Hash check: the SHA-256 of the copied `protocol.md` is `47d9fb69a8e1fd74048180a812fee66b2484c28578e4ef170bb139855bc17924`. It EQUALS `protocol_md_sha256` in `freeze.json`. No difference found.
- Hash check: the SHA-256 of the copied `freeze.json` is `94a5018e8f98b139d6596fea1d23d8501005cef8100db8b8e3b9528363a3b073`. It EQUALS `freeze_file_sha256` in `layer-m-results3.json`. No difference found.
- Not checked here: the other 49 frozen files and the per-call logs (`cells3.jsonl`, `raw/`) are not in the copy under `.dev/issues/1339/evidence/`, so they were not re-hashed. This file is not an independent audit of all 51 frozen files.

## 2. The decision follows the thresholds unchanged (REQ-1339002)

Key actually read. The issue's path `jq '.gates.workflow' layer-m-results3.json` prints `null` on this file, because the file has no `gates` object. The decision objects are these three top-level keys:

- `gates_workflow_frozen_tolerant_scorer` (the pre-registered decision scorer)
- `gates_workflow_strict_scorer_not_the_decision` (runner2's exact-shape reading, shown beside it)
- `gates_workflow_blind_grader` (cross-check by a grader that sees no arm names)

Arm A1b (the full text plus the worked example), read with `jq '.<key>.A1b'`:

| Reading | TH-1 | TH-2 | TH-4 | Decision | Reason | Discriminating cases passed (of 6) | Decoy false flags | One-line alternative passed (of 6) |
|---|---|---|---|---|---|---|---|---|
| tolerant scorer (decides) | true | true | true | full form | TH-1, TH-2 and TH-4 hold | 6 | 0 of 9 | 0 |
| strict scorer | true | true | true | full form | TH-1, TH-2 and TH-4 hold | 6 | 0 of 9 | 0 |
| blind grader | true | true | true | full form | TH-1, TH-2 and TH-4 hold | 6 | 0 of 9 | 2 |

- The thresholds are the original ones, unchanged: `protocol.md` line 66 says "Thresholds are never lowered after the first result", and its header says they are copied word for word from `.dev/issues/1272/eval-report.md` section 3.
- The one-line alternative (ALT) passes none of the six discriminating cases under either frozen scorer (tolerant 0, strict 0); its TH-1 is false under all three readings. The blind grader, which is a cross-check and not a frozen scorer, credits it with 2 of 6; it still fails TH-1 there.
- For reference, arm A1 (the same text without the worked example) holds under the tolerant scorer but fails TH-1 under the strict scorer (W-755 and W-1094 at 2 of 3); that is why the worked example is part of the text that ships (`README3.md`, "The strict numbers").

## 3. Limits that carry into the pull request

- Each cell was one model call, not a real `/sc:workflow` run. A pass here does not show that a real run behaves the same.
- The same model answered the cells and graded them blind.
- Three runs per cell, so one run moves a verdict; the baseline's false-alarm rate is unmeasured.
- The tolerant scorer does not compare a bullet's contents with its row; the strict scorer and the blind grader are the check, and no A1b plan failed either.
