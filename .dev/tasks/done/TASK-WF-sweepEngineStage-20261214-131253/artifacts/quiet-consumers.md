# Readers of `report_path` and the quiet tick (Task 5)

A quiet tick (engine path only) writes no new report pair. It rewrites `latest.json` in place with the `report_path` of the newest pair that still exists, so `report_path` may name a pair that is up to 30 minutes old. `superclaude sweep run` and `superclaude asks relay` keep publishing a pair on every run. Read on 2026-12-14 in this checkout; none of the readers below is edited by Task 5.

| Reader | What it does with `report_path` | Does a path to an older pair break it? |
|---|---|---|
| `src/superclaude/cli/asks/relay.py` line 102 (`coverage_unknown`) | Reads the report text named by `payload["report_path"]` only when the payload has no `ask_coverage` key (an older sweep). The payload comes from the child `superclaude sweep run` that `run_sweep` starts, and that command publishes a new pair every run, so the path is always the pair of this run. | No. Its source is `sweep run`, not the engine tick; and the `ask_coverage` key, which every current sweep writes, is read first. |
| `src/superclaude/cli/observe/sweepfile.py` line 301 (`parse_sweep`) | Copies the text into `SweepRead.report_path`; the observer shows it so a person can open the report. Age and staleness come from `collected.end` and `observed_at`, which a quiet tick sets fresh. | No. The path still names a real file: the quiet rule needs the pair to exist, and `_trim_history(keep_newest=True)` never removes the newest pair. |
| `src/superclaude/cli/sweep/probes.py` line 862 (`_contract_from_text`) | Not a reader of the sweep `report_path`. It reads the `report_path` key of a worker's dispatch contract YAML. | Not applicable. |
| `payload["report_path"]` of `ModuleOutput` in `src/superclaude/cli/sweep/module.py` | Copied from the published JSON; no code reads it yet (the engine keeps the output in worker memory). On a quiet tick it is the newest existing pair's path. | No. |
| `CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py` | Lists `report_path` among the paths the ask relay reads; `tests/sweep/test_relay_contract.py` pins that the key is a string naming an existing file. | No. A quiet tick still writes a string that names an existing file. |

Result: no reader breaks on the path of an older pair. The one reader that opens the file (`relay.coverage_unknown`) never sees an engine tick's payload.

## Fields removed from `QUIET_FINGERPRINT_FIELDS` by the stability test (P8)

Recorded here by the executor after `tests/sweep/test_quiet_publication.py` ran the real `to_json` twice over identical collected state with different `now`. No field was removed: the fingerprints were equal with the full list.
