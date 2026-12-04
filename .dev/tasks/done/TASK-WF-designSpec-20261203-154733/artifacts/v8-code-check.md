# V-8 code check: the observer's dispatch id and the sweep's `<dispatch>` have the same final text

No Orca command was run. Everything below was read in the code on branch `ironbelly/issue-706-join` and exercised by `tests/observe/test_sweep_join.py` (the V-8 tests).

## Lines read, sweep side
- `src/superclaude/cli/sweep/probes.py:569` `dispatch = _text(_first(_get(list_row, "dispatchId"), _get(show, "dispatch", "id")))`: the sweep takes the `dispatchId` of the Orca `worker-list` row and falls back to the `dispatch.id` of the `worker-show` reply when the list row has none. That fallback is a second source of the sweep key that the observer, which maps only `dispatchId`, cannot match. Plain ids are unaffected.
- `src/superclaude/cli/sweep/classify.py:1002` `row_id=f"orca:{o.dispatch}"`: no transformation of the dispatch value.
- `src/superclaude/cli/sweep/report.py:923` `"row_id": sanitize(r.row.row_id)` through `sanitize` (`report.py:783-813`): strips ESC, CSI and OSC sequences and control characters, folds newlines, and escapes `\`, `|`, `<`, `>`, `[` and `]` (Markdown and HTML safety).
## Lines read, observer side
- `src/superclaude/cli/observe/parse.py:59` `("dispatch_id", ("dispatchId",))`: the same Orca key; `parse.py:301-305` `_value` passes every string through the observer's `sanitize` in line mode (`src/superclaude/cli/observe/sanitize.py`: strips escape sequences and control characters, folds newlines; it does not escape Markdown characters).
- `src/superclaude/cli/observe/sweepfile.py:233` the reader keys a sweep row by `sanitize(rid[len("orca:"):])` with the observer's sanitizer.

## Result (final keys, the observer's `Row.dispatch_id` against the reader's key)
| id | equal | note |
|---|---|---|
| `ctx_4e3237d227c3` | yes | the form of the Orca dispatch ids in the captured fixtures (`ctx_` and 12 hex digits) |
| `disp_0001` | yes | plain |
| `disp-0a1b2c-3` | yes | hyphen and digits |
| `d7b1e9f0-1234-4abc-9def-0123456789ab` | yes | a UUID-like id |
| `disp` + ESC `[31m_x` + BEL | yes | both sanitizers strip escape sequences and control characters |
| `disp\|x` | no | the sweep escapes the pipe, the observer keeps it: recorded, not deciding |
| `disp\x` | no | the sweep doubles the backslash |
| `disp<b>x` | no | the sweep writes `&lt;b&gt;` |
| `disp[x](y)` | no | the sweep escapes the brackets |

Only the plain ids decide `JOIN_ENABLED`. An id with a Markdown character does not join and reads "unknown (no sweep row)". The Orca dispatch ids in the captured fixtures (for example `ctx_4e3237d227c3`) are plain.

## Outcome
The final keys are equal for the plain ids, so `JOIN_ENABLED` is True in `src/superclaude/cli/observe/view.py`.

verified in code; runtime check by a person with Orca access still advised
