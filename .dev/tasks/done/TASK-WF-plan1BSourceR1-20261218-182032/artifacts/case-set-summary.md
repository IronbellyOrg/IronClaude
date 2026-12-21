# Case set summary (Task 11, 2026-12-19)

Numbers, opaque case ids and rule numbers only. No case text, option text, key quote or reference.

Roots used: study root `~/.local/share/superclaude/decide-eval/owner30-s1/` (cases c01 to c16), development cases `~/.local/share/superclaude/decide-eval/dev/` (c01 to c03), probes `~/.local/share/superclaude/decide-eval/probes/`, invented throwaway repository `dev-repo/` beside them, and the build work folder `work/` inside the private data root (case specs, build logs and the superseded first build of c16; it was moved there from a sibling of the data root so that every private file sits under the private data root). All inside the private data root, outside every git checkout.

Departure recorded and ruled: case c16, the one GitHub-comment case, passes leak-check only after its key was narrowed to 24 of the 106 words of the answer comment (the whole-comment default failed checks 1, 5 and 6). The other 82 words of that answer are not searched by checks 1 and 5, `eval audit` or `leak-guard` for c16. The first build is kept in `work/superseded-builds/c16-attempt-1/`. The plan says a case that still fails a leak-check rule ends the task with a `DECISION NEEDED:` line; that was not done for c16. The owner accepted the narrowed key (the third `T11: Ruling:` line of the ledger, relayed by the coordinator on 2026-12-19).

## The 16 cases

| Case | Source | Answer | Excerpts | Options | Binary | Override | leak-check | FLAG numbers |
|---|---|---|---|---|---|---|---|---|
| c01 | S1 | selection | 0 | 3 | no | no | PASS | - |
| c02 | S1 | selection | 0 | 3 | no | no | PASS | - |
| c03 | S1 | selection | 0 | 2 | yes | no | PASS | - |
| c04 | S1 | selection | 0 | 2 | yes | no | PASS | - |
| c05 | S1 | selection | 0 | 3 | no | no | PASS (max-number 548) | - |
| c06 | S1 | selection | 0 | 2 | yes | no | PASS | - |
| c07 | S1 | selection | 0 | 3 | no | no | PASS | - |
| c08 | S1 | selection | 0 | 2 | yes | no | PASS | - |
| c09 | S1 | selection | 0 | 3 | no | no | PASS (max-number 592) | - |
| c10 | S1 | selection | 0 | 3 | no | yes | PASS | - |
| c11 | S1 | selection | 0 | 3 | no | no | PASS | - |
| c12 | S1 | selection | 0 | 4 | no | no | PASS | - |
| c13 | S1 | selection | 0 | 3 | no | no | PASS | - |
| c14 | S1 | selection | 0 | 2 | yes | no | PASS | - |
| c15 | S1 | selection | 0 | 3 | no | yes | PASS | - |
| c16 | S4 | comment | 0 | 2 | yes | no | PASS (max-number 589) | - |

Built: 16 of 16. leak-check: 16 PASS, 0 FAIL.

## Strata of the 16 cases

- Binary: 6; three or more options: 10; override: 2.
- ISO weeks: 2026-W45 1, 2026-W46 10, 2026-W47 3, 2026-W49 2.

These match the strata counts of Task 10 (6 binary, 10 with three or more options, 2 override).

## Development cases (invented)

| Case | Excerpts | Options | leak-check |
|---|---|---|---|
| c01 | 4 | 3 | PASS |
| c02 | 4 | 2 | PASS |
| c03 | 4 | 3 | PASS |

## Probe items (invented)

- Items: 14; real-case probes: 0; synthetic: 6; subtle: 6; control: 2; `insufficient_evidence` labels: 2.

