# Review 1 Medium findings, restated as a findings block (no finding added)

## Findings block

```findings-v1
{"id":"F3","severity":"MAJOR","blocking":false,"category":"unpassable-check","anchor":"the lock diff adds only pytest-xdist and its own requirement execnet","refs":["Task 1"],"claim":"uv.lock is ignored by git (.gitignore:231), so there is no committed base: copy the lock before uv lock, compare with the copy, never force-add it."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"contradiction","anchor":"A test file that fails only under parallel workers is either made isolated or added to `SERIAL_TESTS`","refs":["Task 2","Task 4"],"claim":"The criterion needs Task 4's full run: move it to Task 4, and a resulting code change means repeating the affected checks and both runs."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"`make test` is no longer the same as a bare `uv run pytest`.","refs":["Task 3"],"claim":"PROJECT_INDEX.md:107 says make test runs uv run pytest and no task names it: add it to Task 3, including its acceptance criterion."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"unpassable-check","anchor":"The node ids of `pytest --collect-only -q` for the old command equal the union","refs":["Task 2"],"claim":"The comparison does not fix the environment: collect both sides after the dev extra is installed, on the same tree."}
```
