# Evidence for "Read workers show as Could not Determine" (copied from reports and logs; measured 2026-11-24)

Sources: the sweep report `.dev/sweeps/20261124-131217-sweep.md` (taken by the coordinator at 13:12:17Z; that folder is gitignored, so it is not in the repository); a full collection run by the scripts in `.dev/issues/757/worker-brainstorm/risk-tests/scripts/` (`s4_evidence.py`, `s5_candidate_text.py`, `s1_s2_sweep_limit.py`, `s3_root_test.py`), raw output in `.dev/issues/757/worker-brainstorm/risk-tests/raw/` (`s1.jsonl`, `s3.jsonl`, `s4.raw.json`, `s5.json`). Environment: Orca 1.4.245-aidev02, checkout `/home/coder/workspaces/worktrees/IronClaude/Coordinator` at 0dd726d18, Run `run_3c5063203944` (101 workers: 12 active, 3 reclaimable, 2 retained, 84 released), window 6h.

## E1. Header and tail of the published report (report lines 1-8, 810-839; the source list is cut)

```text
READ ONLY . observed 2026-11-24T13:12:17Z . collected 2026-11-24T13:12:17Z to 2026-11-24T13:12:37Z (not an atomic runtime snapshot)
Scope: Runs run_3c5063203944, run_71871571be85, run_c6c0e8864967 . worktrees 25 . sessions 267/267 (lower bound: remote hosts not scanned) . window 6h
Orca binary: orca-ide
Sources: orca worker-list run_3c5063203944 read . ... . orca worker-show ctx_e9dcc0a26e93 unscanned . orca worker-show ctx_24ea8e4f0c5f unscanned . ... . contract ctx_466487fd312b unscanned . contract ctx_7c5f06b61da8 unscanned . ... . ccsession orca-tabs 602 entries . remote hosts unknown
Messages coverage: partial
[Show cap or time budget reached; row total is a lower bound]

## Waiting on a person (a)
No matching records. This is not an all-clear.

## Shift Brief
Sessions waiting on a person (a or b) or could not determine:
Distinct affected sessions: 267 (set union, not a sum)

## What I could not determine
- orca worker-show ctx_e9dcc0a26e93: unscanned: show cap reached (50)
- orca worker-show ctx_24ea8e4f0c5f: unscanned: show cap reached (50)
- orca worker-show ctx_349e23dae493: unscanned: show cap reached (50)
```

The report has 273 lines containing "could not determine".

## E2. Rows of the "Could not determine" table (report lines 225-229)

```text
| orca:ctx_042e71f588d2 | fallback | Orca outcome succeeded; parsed contract /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issuecleanup/g2/531/analyze/return-contract.yaml worker_status succeeded | Orca: exited; fenced evidence not readable; session start not observable: transcript tail only |
| orca:ctx_056d7042b2d0 | fallback | no rule 1 to 8 matched (liveness_verdict None, outcome None, status None; person_started None) | none |
| orca:ctx_0ba926bdc2dd | fallback | no rule 1 to 8 matched (liveness_verdict unverifiable, outcome failed, status failed; person_started None) | no contract read for this row; finished needs a parsed contract; session start not observable: transcript tail only; unscanned: contract not readable |
```

The first row shows the problem: the evidence text is the evidence of the `finished` rule (a parsed contract with `worker_status succeeded`), but the class is "could not determine" because of the note `session start not observable: transcript tail only`.

## E3. One full collection, all workers read (shows=150, 2026-11-24T14:54:19Z, from `s4-summary.json`)

```json
{"orca_rows": 100, "by_class": {"could not determine": 99, "finished": 1},
 "worker_show_unscanned": 0, "contract_unscanned": 35, "contract_unscanned_reasons": {"outside root": 35},
 "note_groups": [["session start not observable: transcript tail only", 90],
                 ["Orca: exited; fenced evidence not readable", 84],
                 ["no contract read for this row; finished needs a parsed contract", 35],
                 ["unscanned: contract not readable", 35],
                 ["partial: usable not yet judged", 2]],
 "orca_status_outcome_liveness": [[["completed","succeeded","exited"], 75], [["failed","failed","exited"], 9],
                                  [["failed","failed","live"], 5], [["completed","succeeded","live"], 4],
                                  [["failed","failed","unverifiable"], 4], [["dispatched","in_progress","live"], 2],
                                  [["dispatched","in_progress","unverifiable"], 1]]}
```

75 workers are `completed / succeeded / exited` and 9 `failed / failed / exited`: Orca itself knows 84 of 100 workers ended.

## E4. Which factor forced which row (same run; groups of Orca rows)

| Transcript-tail note | Contract unreadable note | Rule `finished` evidence present | Rows | Class |
|---|---|---|---|---|
| yes | no | yes | 61 | could not determine |
| yes | yes | no | 28 | could not determine |
| no | yes | no | 7 | could not determine |
| yes | no | no | 1 | could not determine |
| no | no | no | 2 | could not determine |
| no | no | yes | 1 | finished |

Transcript sizes of the project that holds most of these panes (`~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Issuecleanup/*.jsonl`, the five largest): 4,142,546; 4,274,784; 4,316,138; 4,462,356; 6,150,432 bytes. The tail read is 256 KiB (262,144 bytes).

## E5. Cause 1, the text the wrong paths were cut from (`raw/s5.json`; 35 of 35 candidates)

```json
{"dispatch": "ctx_79e610feab1a", "field": "task_spec_text",
 "text_around_match": "ct, complexity, size and priority. Write .dev/issuecleanup/g5/717-revise2/return-contract.yaml with",
 "regex_match": "/issuecleanup/g5/717-revise2/return-contract.yaml", "char_before_match": "v"}
{"dispatch": "ctx_34f30638983a", "field": "task_spec_text",
 "text_around_match": "ct, complexity, size and priority. Write .dev/issuecleanup/g3/618-revise2/return-contract.yaml with",
 "regex_match": "/issuecleanup/g3/618-revise2/return-contract.yaml", "char_before_match": "v"}
{"dispatch": "ctx_65c951336fbf", "field": "task_spec_text",
 "text_around_match": "ould not verify as UNVERIFIED. (4) Write .dev/issuecleanup/g5/722-review2/return-contract.yaml with",
 "regex_match": "/issuecleanup/g5/722-review2/return-contract.yaml", "char_before_match": "v"}
```

The character before each match is the `v` of `.dev`. The source rule is `probes.py:1087`: `_CONTRACT_PATH_RE = re.compile(rf"(/[^\s'\"`<>()]*/{re.escape(CONTRACT_FILE)})")`. The candidate paths do not exist (`"exists": false`) and are not inside any of the 25 worktrees, so every one is recorded as `unscanned: outside root` (`probes.py:1414-1415`).

## E6. The 50 show limit and the page limit (three runs per cap; `raw/s1.jsonl`; Run of 98 to 100 workers)

| shows cap | seconds (3 runs) | `worker-show` read | `worker-show` unscanned | classes (Orca rows) |
|---|---|---|---|---|
| 50 (today) | 20.6, 15.8, 16.1 | 50 | 48, 49, 50 | 99 could not determine, 1 finished |
| 100 | 26.0, 26.2, 26.0 | 99, 100, 100 | 0 | 99 could not determine, 1 finished |
| 200 | 28.9, 27.2, 28.2 | 99, 100, 100 | 0 | 99 could not determine, 1 finished |

`orca orchestration worker-list --run run_3c5063203944 --json` at 14:50Z: `{"total": 101, "counts": {"active": 12, "reclaimable": 3, "retained": 2, "released": 84}}`, `page: {"limit": 100, "hasMore": false}`. Reading `worker-show` in parallel: 60 calls took 12.9 to 13.7 s with 1 thread, 2.7 to 2.9 s with 5 threads and 1.6 to 1.8 s with 10 threads; no failures in 540 calls; two sequential passes and one 10-thread pass differ in the same 22 live fields (`raw/s2b.json`).

## E7. Root test (`raw/s3.jsonl`)

```json
{"root": "/home/coder/workspaces/worktrees/IronClaude/Coordinator", "orca_rows": 100, "orca_classes": {"could not determine": 99, "finished": 1}, "unscanned_reasons": {"outside root": 26}, "worktrees": 25}
{"root": "/home/coder/workspaces/worktrees/IronClaude", "root_check": "UsageError: invalid --root: /home/coder/workspaces/worktrees/IronClaude"}
{"root": "/home/coder/workspaces/IronClaude", "orca_rows": 100, "orca_classes": {"could not determine": 99, "finished": 1}, "unscanned_reasons": {"outside root": 26}, "worktrees": 25}
```

## E8. The code paths (read 2026-11-24 at 0dd726d18)

- `src/superclaude/cli/sweep/probes.py:88` `TRANSCRIPT_TAIL = 256 * 1024`; `:89` `WORKER_LIST_PAGE = 100`; `:129` `shows: int = 50`; `:1087` `_CONTRACT_PATH_RE`; `:1092-1105` `_contract_candidates`; `:1399-1427` `_read_contracts` (`outside root` before `exists`); `:1157-1161` the page cursor is not followed.
- `src/superclaude/cli/sweep/classify.py:272-292` `_rule_finished` needs `contract is not None`; `:358-366` `_force_unknown` ("keeping the evidence"); `:609-628` `_join_path_b` adds `NOTE_TAIL_ONLY` to `forced` for every row of a pane whose transcript tail is incomplete; `:817-836` `_source_flags` turns an unscanned `contract <dispatch>` source into `NOTE_CONTRACT_UNREADABLE`; `:908-913` and `:960-961` the forced notes are applied after the rules.
