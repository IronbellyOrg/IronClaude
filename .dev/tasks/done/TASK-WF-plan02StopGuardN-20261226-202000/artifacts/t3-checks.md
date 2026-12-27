# Task 3: checks

Each line names the saved result of one command, run from the repository root after the last test was added.

| Command | Result | Saved result |
|---|---|---|
| `make sync-dev` | exit code 0, "Sync complete." | `./artifacts/t3-make-sync-dev.md` lines 2 and 9 |
| `make verify-sync` | exit code 0 | `./artifacts/t3-make-verify-sync.md` line 2 |
| `make lint` | exit code 0 | `./artifacts/t3-make-lint.md` line 2 |
| `uv run ruff format --check src/ tests/` | exit code 0, "2493 files already formatted", no file to change | `./artifacts/t3-format.md` lines 2 and 8 |

`make sync-dev` copies skills, agents, commands, hooks, templates, output styles and the session start script from `src/superclaude/` into the checkout's own development copy (Makefile lines 123 to 188); every copy stays inside the checkout, it installs nothing outside it, and the coordinator allowed it for this checkout (answer C1). No installed hook was touched.
