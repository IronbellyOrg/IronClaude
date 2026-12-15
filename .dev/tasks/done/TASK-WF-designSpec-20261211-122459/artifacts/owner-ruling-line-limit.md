# Owner ruling on the engine line limit (recorded 2026-12-11)

- Given by: the owner, typed in the coordinator's chat at 22:09Z, relayed to this session by COORD-Ironclaude. The owner's words, quoted by the coordinator: "1210 - increase that to 1200 lines".
- Ruling: the limit for `src/superclaude/cli/engine/*.py` in Stage 1 is 1200 counted lines, by the plan's counting rule (`grep -hvE '^\s*(#|$)' src/superclaude/cli/engine/*.py | wc -l`). It replaces the 600 of `./source.md` line 106 (NFR-007) for Tasks 8, 14 and 15.
- Unchanged: the rule that an engine service lands only in the pull request that adds its first caller.
- Count when the ruling was asked for: 136 after Task 7 (clock.py 39, orca.py, state.py, `__init__.py` 4). My unmeasured estimate for the whole package was about 810, so the size stop of Task 8 would have fired at 600 and does not fire at 1200.
- The plan text itself (`../TASK-WF-designSpec-20261211-122459.md`) is not edited: its hash is pinned. Where it says 600, read 1200 from this file.
