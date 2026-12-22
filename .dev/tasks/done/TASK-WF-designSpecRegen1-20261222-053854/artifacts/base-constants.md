# Base constants (captured on the untouched tree, branch head 7efa22639, base gate green)

Captured by `./artifacts/capture_base_constants.py`, which rebuilds the fixtures of `tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` step for step. Both files passed on this tree (see `./base-gate-summary.md`).

Command: `uv run python .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/capture_base_constants.py`

A second run printed byte-identical output (`cmp` equal).

| Constant | Value |
|---|---|
| sha256 of `panel/precheck.json`, default run of the `repo` fixture (cards `r1`, `r2`, output folder `out`) | `cbab71368aed3b9757496fcef9be4391a5d52cb3adf3ad6ff8973a886614a2a3` |
| console line of that run, with the output folder replaced by `<OUT>` | `{"checked": 6, "flagged": 5, "written": "<OUT>/panel/precheck.json"}` |
| sha256 of `panel/precheck.json`, `--coverage` run (card `r3` added, output folder `out2`) | `8f9a0c512e0371a516ad77ee0d14bb712cfc6375a7cb1d7043cde774045b4871` |
| console line of that run, with the output folder replaced by `<OUT>` | `{"checked": 7, "flagged": 6, "written": "<OUT>/panel/precheck.json"}` |
| `mf.sha256_json(fresh())` of the default manifest (`fresh()` of `tests/review/test_review_manifest.py`) | `a1722320b365f3adb1f84a45a59f562b542e96526ea1661b32d25610f7333398` |

Notes: the precheck digest does not depend on the temporary folder (two runs in different temporary folders gave the same digest). The console line is `json.dumps({...}, sort_keys=True)` plus a newline (`src/superclaude/cli/review/verify_cmd.py:139-144`).
