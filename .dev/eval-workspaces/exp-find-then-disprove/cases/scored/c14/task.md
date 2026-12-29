# Task

Rewrite the body of own_project_keys in relay.py

In `src/superclaude/cli/asks/relay.py`, replace the body of `own_project_keys` (lines 187-199: the `own = {_project_key(root)}` line, the `folders = [Path(root).parent]` list, the worktree-folder append and the loop over `folder.iterdir()`) so the keys come from the sweep's project scope. Keep the early `return frozenset()` for a payload with no root. The new body is:

```python
scope = project_scope(Path(root))
own = {_project_key(root)} | {_project_key(str(f)) for f in scope.folders}
if scope.worktree_folder is not None:
    try:
        own |= {_project_key(str(p)) for p in scope.worktree_folder.iterdir() if p.is_dir()}
    except OSError:
        pass
return frozenset(own)
```

The raw `_project_key(root)` stays so a symlinked root keeps its current key (`project_scope` resolves the root). Keep the comment that the folder encoding is lossy and that keys are compared against real folders, never by prefix. Update the two docstrings that still say "every folder beside it under the checkout's parent": the one of `own_project_keys` (lines 175-177) and the one of `own_project_asks` (lines 205-206); they now say that the keys are those of the checkout root, its main checkout, the sweep's worktree folder and the real folders in that worktree folder. The docstring also states a known limit: the keys cover only worktree folders that still exist, so an ask from a worker whose worktree folder is already removed is not in the set (unchanged by this change), and for rows already stored the outcome reads as 'for newly scanned asks'. Do not touch `scope.py`, `_in_project`, `own_project_asks`, `expired_asks` or `_scan`.

Constraints:
- Change only `src/superclaude/cli/asks/relay.py` and `tests/asks/test_asks.py`; `src/superclaude/cli/sweep/scope.py` stays unchanged and `relay.py` gets no new import (`project_scope` is already imported at line 32 and `tests/engine/test_import_boundaries.py` already lists `superclaude.cli.sweep.scope`).
- `_in_project` (`relay.py` lines 220-224), the expiry handling (`relay.py` lines 213-214 and `store.py` lines 262-263) and the no-usable-root rule (`relay.py` lines 95-96) stay as they are.
- `own_project_keys` stays the one shared set read by `own_project_asks`, `expired_asks` and, as `scanned_keys`, by `store.observe`; no second helper, no key filter in `_scan`, `send` or `pending_relays`, and no migration of rows already stored under a foreign key.
- Never compare project keys by string prefix: the key encoding is lossy (`/` and `-` both become `-`), so `IronClaude-tools` must not match `IronClaude`.

Acceptance criteria:
- The keys cover only worktree folders that still exist; an ask from a worker whose worktree folder is already removed is not in the set (known limit, unchanged by this change).
