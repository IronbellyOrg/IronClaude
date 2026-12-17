## Bug Summary

`superclaude sweep run` and `/sc:sweep` classify almost every worker of the coordinator's Run as "could not determine" although Orca and the worker's own contract file both say the worker finished. Three causes in `src/superclaude/cli/sweep/`: a contract-path regex that misreads a relative `.dev/...` path as an absolute one, a transcript-tail rule that discards a rule match already made, and a 50-show cap plus a 100-worker page that is not followed.

## Environment (OS, version)

- OS: Linux (checkout `/home/coder/workspaces/worktrees/IronClaude/Coordinator`)
- Version: checkout of IronbellyOrg/IronClaude at 0dd726d18; Orca 1.4.245-aidev02; Run `run_3c5063203944` (101 workers)

## Current Behavior

In the Run `run_3c5063203944` (101 workers, 100 Orca rows read, one full read 2026-11-24T14:54Z) the sweep gave: 99 rows "could not determine", 1 row "finished", 0 rows in any other class. 61 of those 99 rows had already matched the `finished` rule (Orca outcome succeeded, a parsed contract with `worker_status succeeded`) and were then forced to "could not determine" afterwards. About 90 rows carry the transcript-tail-only note. The published report (`.dev/sweeps/20261124-131217-sweep.md`, taken 2026-11-24T13:12:17Z) lists 273 lines of "could not determine" and states "Distinct affected sessions: 267".

Three measured causes:

1. **A relative path is read as an absolute one (35 of 100 rows).** A worker brief says for example `Write .dev/issuecleanup/g5/717-revise2/return-contract.yaml with ...` (a relative path). `_CONTRACT_PATH_RE` at `src/superclaude/cli/sweep/probes.py:1087` (`(/[^\s'\"`<>()]*/return-contract.yaml)`) has no boundary before the first `/`, so it matches the tail `/issuecleanup/g5/717-revise2/return-contract.yaml` after `.dev`. That path is outside every worktree, so `_read_contracts` (`src/superclaude/cli/sweep/probes.py:1399-1427`) records the source `contract <dispatch>` as `unscanned: outside root` (line 1414). In `src/superclaude/cli/sweep/classify.py` that source becomes the note `unscanned: contract not readable` (`_source_flags`, `classify.py:817-836`), which forces the row to "could not determine" (`classify.py:908-913, 960-961`), and rule 6 (`_rule_finished`, `classify.py:272-292`) cannot match without a parsed contract.
2. **A large transcript forces every row that shares its pane (about 90 of 100 rows).** `_join_path_b` (`src/superclaude/cli/sweep/classify.py:609-628`): when the transcript was read only from its tail (`not tail.tail_complete`), every Orca row of that pane session gets the note `NOTE_TAIL_ONLY` in `forced`, and `classify_all` applies `_force_unknown` (`classify.py:358-366`) after the rules ran. The transcript tail is capped at 256 KiB (`TRANSCRIPT_TAIL`, `probes.py:88`); the transcripts of the issue-cleanup coordinator project are 4.1 to 6.2 MB. Because the same pane runs many dispatches, one big transcript forces dozens of rows; the stronger evidence (a parsed contract with `succeeded`) is discarded.
3. **The 50 show limit and the 100 worker page.** `Budget(shows=50)` (`probes.py:129`) reads at most 50 `worker-show` calls; with 98 to 101 workers about 48 to 50 rows had no Orca detail. `worker-list` returns one page of 100 (`WORKER_LIST_PAGE`, `probes.py:89`) and the sweep marks truncation but does not follow the cursor (`probes.py:1157-1161`); the Run has 101 workers. With `shows=100` or `200` all workers were read in 26 to 29 s and the class counts did not change: still 99 "could not determine" and 1 "finished", so this cap is a separate problem and not the main cause.

What was tried: `--root` set to the Coordinator checkout and to `/home/coder/workspaces/IronClaude` gave the same result (the folder `/home/coder/workspaces/worktrees/IronClaude` is refused as a root). Show caps 50, 100 and 200, three runs each: same classes.

## Expected Behavior

1. A relative `.dev/.../return-contract.yaml` in a brief resolves against the worker's worktree, or is skipped; it is never read as `/issuecleanup/...`.
2. A row whose rules matched with a parsed contract and a settled Orca outcome stays "finished". A transcript that was read only from its tail is a note on the row, not a reason to discard the evidence (this is a proposal; whether the forcing is intended is UNVERIFIED).
3. The sweep follows the `worker-list` pages and sizes the show limit from the number of workers (measured in the issue #757 work folder, file `sweep-limit-evaluation.md`, a local file that is not in the repository: one sweep, shows sized by the count, 5 threads read the shows 4.6 times faster with identical answers; the measurements are in Evidence E6).

## Steps to Reproduce

1. In `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (a checkout of IronbellyOrg/IronClaude at 0dd726d18), with Orca 1.4.245 running and a Run that has about 100 workers, of which most are finished or released: run `superclaude sweep run --run run_3c5063203944` (or `/sc:sweep`).
2. Read the "Could not determine" table of the published report, or the JSON `rows[].class`.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium — the sweep's classes are unusable for their purpose (the coordinator cannot see who waits on a person, who is stalled or who finished), but nothing is lost or corrupted and a workaround exists.
- Blast Radius: every consumer of the sweep report: the coordinator's WC-16 pre-action read (`src/superclaude/core/WORKER-CONTRACT.md:290`), `/sc:sweep` users, and any change detector built on the classes (issue #757). The sweep's read model itself is the subject, so a fix must stay inside `src/superclaude/cli/sweep/` and `tests/sweep/`.

## Error Messages

```text
| orca:ctx_042e71f588d2 | fallback | Orca outcome succeeded; parsed contract /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issuecleanup/g2/531/analyze/return-contract.yaml worker_status succeeded | Orca: exited; fenced evidence not readable; session start not observable: transcript tail only |
| orca:ctx_056d7042b2d0 | fallback | no rule 1 to 8 matched (liveness_verdict None, outcome None, status None; person_started None) | none |
| orca:ctx_0ba926bdc2dd | fallback | no rule 1 to 8 matched (liveness_verdict unverifiable, outcome failed, status failed; person_started None) | no contract read for this row; finished needs a parsed contract; session start not observable: transcript tail only; unscanned: contract not readable |
```

(The first row: the evidence text is the evidence of the `finished` rule — a parsed contract with `worker_status succeeded` — but the class is "could not determine" because of the note `session start not observable: transcript tail only`.)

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

(The character before each match is the `v` of `.dev`: the regex at `probes.py:1087` cuts the path after it.)

## Codebase Context (from `/sc:analyze`)

Quick-depth read-only pass over `src/superclaude/cli/sweep/` (probes.py, classify.py, models.py, report.py) and `tests/sweep/`, all citations verified at 0dd726d18. Codegraph was unavailable in this run, so the pass ran on Read/Grep (degraded: graph:disabled).

- `src/superclaude/cli/sweep/probes.py:1087` `_CONTRACT_PATH_RE = re.compile(rf"(/[^\s'\"`<>()]*/{re.escape(CONTRACT_FILE)})")` — no left boundary, so it matches inside a relative `.dev/...` path (cause 1). Quoted paths are handled separately by `_QUOTED_CONTRACT_RE` (`probes.py:1089`) and blanked before the bare scan (`probes.py:1101`).
- `src/superclaude/cli/sweep/probes.py:1092-1105` `_contract_candidates` builds the candidate paths from `task_spec_text` and `body_text`; it also calls `report_folders(text, obs.worktree_path)` (`src/superclaude/cli/sweep/models.py:29-42`), which already resolves a relative folder against the worker's worktree — the pattern cause 1's fix can follow for contract paths.
- `src/superclaude/cli/sweep/probes.py:1399-1427` `_read_contracts` records `unscanned: outside root` (line 1414) for any candidate not inside an allowed root, before the `exists` check.
- `src/superclaude/cli/sweep/classify.py:272-292` `_rule_finished` requires `contract is not None` with `worker_status` in the settled outcomes (rule 6).
- `src/superclaude/cli/sweep/classify.py:609-628` `_join_path_b` adds `NOTE_TAIL_ONLY` to `forced` for every row of a pane whose transcript tail is incomplete (cause 2).
- `src/superclaude/cli/sweep/classify.py:358-366` `_force_unknown` rewrites the class to `C_UNKNOWN` "keeping the evidence"; applied after the rules at `classify.py:908-913` and `960-961`.
- `src/superclaude/cli/sweep/classify.py:817-836` `_source_flags` turns an unscanned `contract <dispatch>` source into `NOTE_CONTRACT_UNREADABLE`.
- `src/superclaude/cli/sweep/probes.py:88` `TRANSCRIPT_TAIL = 256 * 1024`; `:89` `WORKER_LIST_PAGE = 100`; `:129` `shows: int = 50`; `:1157-1161` the page cursor is flagged (`state.truncated`) but not followed (cause 3).
- `src/superclaude/cli/sweep/probes.py:49-60` `ALLOWED_ORCA` holds exactly 10 read-only call templates; `src/superclaude/cli/sweep/commands.py:153` `_publish` is the package's only writing function.
- Existing tests to extend: `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_classify.py`, `tests/sweep/test_cli_contract.py` (plus `test_report.py`, `test_readonly.py`, `test_cli_registration.py`, `test_git_config_hole.py` in the same folder).

## Related Issues

- #590 (OPEN, https://github.com/IronbellyOrg/IronClaude/issues/590) — the same symptom on the first live sweep run (2026-11-17): "show cap of 50, finished workers need an unread contract". Its cause 2, a finished worker with no read contract, is explained by cause 1 here (the relative-path misread), and its open question "how many of the 263 fall under each cause" is answered by the table in the Current Behavior / Evidence section of this issue. This issue adds two causes #590 does not name (the path regex and the transcript-tail forcing); the owner may close one of the two as a duplicate.
- #757 (OPEN) — "Run the coordinator sweep outside the session and wake it only on change"; this bug was found while measuring risks for it. A watcher built on the sweep's classes could never see a class change for these workers, and #757 needs the classes to change between runs.
- #534 (OPEN) — parent tracker of the sweep follow-ups from #339 Phase 1 (read-only sweep).
- #706 (OPEN) — observer follow-ups including sweep source and scale tests; possible relation UNVERIFIED.
- #339 (OPEN) — the orchestrator/sweep umbrella feature.

## Evidence (copied from reports and logs)

All eight parts below are copied verbatim from `evidence.md` in the draft folder (sources: the sweep report `.dev/sweeps/20261124-131217-sweep.md`, gitignored so not in the repository; a full collection run by `.dev/issues/757/worker-brainstorm/risk-tests/scripts/` with raw output in `.dev/issues/757/worker-brainstorm/risk-tests/raw/`; environment Orca 1.4.245-aidev02, checkout at 0dd726d18, Run `run_3c5063203944` — 101 workers: 12 active, 3 reclaimable, 2 retained, 84 released — window 6h).

<details><summary>E1: Header and tail of the published report (report lines 1-8, 810-839; the source list is cut)</summary>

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

</details>

<details><summary>E2: Rows of the "Could not determine" table (report lines 225-229)</summary>

```text
| orca:ctx_042e71f588d2 | fallback | Orca outcome succeeded; parsed contract /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issuecleanup/g2/531/analyze/return-contract.yaml worker_status succeeded | Orca: exited; fenced evidence not readable; session start not observable: transcript tail only |
| orca:ctx_056d7042b2d0 | fallback | no rule 1 to 8 matched (liveness_verdict None, outcome None, status None; person_started None) | none |
| orca:ctx_0ba926bdc2dd | fallback | no rule 1 to 8 matched (liveness_verdict unverifiable, outcome failed, status failed; person_started None) | no contract read for this row; finished needs a parsed contract; session start not observable: transcript tail only; unscanned: contract not readable |
```

The first row shows the problem: the evidence text is the evidence of the `finished` rule (a parsed contract with `worker_status succeeded`), but the class is "could not determine" because of the note `session start not observable: transcript tail only`.

</details>

<details><summary>E3: One full collection, all workers read (shows=150, 2026-11-24T14:54:19Z, from `s4-summary.json`)</summary>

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

</details>

<details><summary>E4: Which factor forced which row (same run; groups of Orca rows)</summary>

| Transcript-tail note | Contract unreadable note | Rule `finished` evidence present | Rows | Class |
|---|---|---|---|---|
| yes | no | yes | 61 | could not determine |
| yes | yes | no | 28 | could not determine |
| no | yes | no | 7 | could not determine |
| yes | no | no | 1 | could not determine |
| no | no | no | 2 | could not determine |
| no | no | yes | 1 | finished |

Transcript sizes of the project that holds most of these panes (`~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Issuecleanup/*.jsonl`, the five largest): 4,142,546; 4,274,784; 4,316,138; 4,462,356; 6,150,432 bytes. The tail read is 256 KiB (262,144 bytes).

</details>

<details><summary>E5: Cause 1, the text the wrong paths were cut from (`raw/s5.json`; 35 of 35 candidates)</summary>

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

</details>

<details><summary>E6: The 50 show limit and the page limit (three runs per cap; `raw/s1.jsonl`; Run of 98 to 100 workers)</summary>

| shows cap | seconds (3 runs) | `worker-show` read | `worker-show` unscanned | classes (Orca rows) |
|---|---|---|---|---|
| 50 (today) | 20.6, 15.8, 16.1 | 50 | 48, 49, 50 | 99 could not determine, 1 finished |
| 100 | 26.0, 26.2, 26.0 | 99, 100, 100 | 0 | 99 could not determine, 1 finished |
| 200 | 28.9, 27.2, 28.2 | 99, 100, 100 | 0 | 99 could not determine, 1 finished |

`orca orchestration worker-list --run run_3c5063203944 --json` at 14:50Z: `{"total": 101, "counts": {"active": 12, "reclaimable": 3, "retained": 2, "released": 84}}`, `page: {"limit": 100, "hasMore": false}`. Reading `worker-show` in parallel: 60 calls took 12.9 to 13.7 s with 1 thread, 2.7 to 2.9 s with 5 threads and 1.6 to 1.8 s with 10 threads; no failures in 540 calls; two sequential passes and one 10-thread pass differ in the same 22 live fields (`raw/s2b.json`).

</details>

<details><summary>E7: Root test (`raw/s3.jsonl`)</summary>

```json
{"root": "/home/coder/workspaces/worktrees/IronClaude/Coordinator", "orca_rows": 100, "orca_classes": {"could not determine": 99, "finished": 1}, "unscanned_reasons": {"outside root": 26}, "worktrees": 25}
{"root": "/home/coder/workspaces/worktrees/IronClaude", "root_check": "UsageError: invalid --root: /home/coder/workspaces/worktrees/IronClaude"}
{"root": "/home/coder/workspaces/IronClaude", "orca_rows": 100, "orca_classes": {"could not determine": 99, "finished": 1}, "unscanned_reasons": {"outside root": 26}, "worktrees": 25}
```

</details>

<details><summary>E8: The code paths (read 2026-11-24 at 0dd726d18)</summary>

- `src/superclaude/cli/sweep/probes.py:88` `TRANSCRIPT_TAIL = 256 * 1024`; `:89` `WORKER_LIST_PAGE = 100`; `:129` `shows: int = 50`; `:1087` `_CONTRACT_PATH_RE`; `:1092-1105` `_contract_candidates`; `:1399-1427` `_read_contracts` (`outside root` before `exists`); `:1157-1161` the page cursor is not followed.
- `src/superclaude/cli/sweep/classify.py:272-292` `_rule_finished` needs `contract is not None`; `:358-366` `_force_unknown` ("keeping the evidence"); `:609-628` `_join_path_b` adds `NOTE_TAIL_ONLY` to `forced` for every row of a pane whose transcript tail is incomplete; `:817-836` `_source_flags` turns an unscanned `contract <dispatch>` source into `NOTE_CONTRACT_UNREADABLE`; `:908-913` and `:960-961` the forced notes are applied after the rules.

</details>

## Priority

Medium: degraded behaviour with a workaround (the coordinator still gets worker results from Orca messages and worker_done; the sweep report cannot be used to find who waits on a person) — the Medium row of the Priority rule set in refs/create.md.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master.

Commands, in order: /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: Fix cause 1 so a relative report path resolves against the worker's worktree, or is skipped, and is never read as absolute (`src/superclaude/cli/sweep/probes.py:1087-1105`, `_contract_candidates`). `report_folders` in `src/superclaude/cli/sweep/models.py` already resolves relative folders against `obs.worktree_path`; follow that pattern (or require a boundary before the first `/` in `_CONTRACT_PATH_RE` so a relative `.dev/...` path never yields a bare-absolute candidate).
- Step 2: Fix cause 2 so a row that matched a rule with a parsed contract and a settled Orca outcome is not discarded because only a transcript tail was read (`src/superclaude/cli/sweep/classify.py:609-628`, `358-366`, `908-913`, `960-961`). Whether the tail-only forcing is intended is UNVERIFIED: this decision is the owner's — ask before changing it, and keep the forcing for rows without a rule match.
- Step 3: Follow the `worker-list` cursor and size the show limit from the worker count (`src/superclaude/cli/sweep/probes.py:129`, `1157-1161`), reading the shows with a small thread pool (measured 4.6x faster at 5 threads, same answers).
- Step 4: Tests in `tests/sweep/` per the test plan below.

Constraint: the sweep package keeps exactly one writing function (`_publish`, `src/superclaude/cli/sweep/commands.py:153`) and 10 read-only Orca templates (`ALLOWED_ORCA`, `src/superclaude/cli/sweep/probes.py:49-60`); the fix must not change them.

## Test plan

- Tests to add or change (in `tests/sweep/`, following the pattern of `test_probes_allowlist.py`, `test_classify.py`, `test_cli_contract.py`): a brief with a relative `.dev/.../return-contract.yaml` gives no outside-root source; a finished row with a parsed contract and a tail-only transcript stays finished; a Run with 101 and 250 fake workers is paged and fully shown; parallel versus sequential shows give equal rows.
- Regression gate: `uv run pytest tests/sweep/` then `make test`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run `uv run pytest tests/sweep/ -v`, then a live run whose Orca rows are no longer 99 of 100 "could not determine", recording the before and after counts.

<!-- sc:issue:create template=issue-bug-simple -->
