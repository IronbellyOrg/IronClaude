# Issue 1764, part 3: `reflect run --fix` must not silently do nothing

Coordinator task, 2026-12-27: the one open statement is C-0451. `--fix` on
`superclaude reflect run` still has no effect (pull request 2020 says so). Plan
the smallest honest outcome that satisfies the done-when list: fixed, or not a
defect with the line that shows it (for example, make the flag refuse with a
clear message rather than silently doing nothing).

Statement C-0451: "Production route is chosen by whether a test replaced a
global, leaving --fix and other flags without effect".

State on `origin/integration` (9bf743d129):

- The route part is already fixed: the depth alone picks the route
  (`runner.py`, `_uses_ensemble_route`), and the preview lists the settings no
  prompt carries.
- `--fix` is still accepted. A review can halt, but no remediation plan is
  written on that route, so the apply step never runs. Only the help text and
  the documents say so.

Done-when items that apply: every statement has one outcome in the pull request
description; a fixed medium or high finding has a test that fails without the
fix; `uv run pytest tests/cli/reflect tests/review -q -k reflect`, `make lint`
and `make sync-dev && make verify-sync` pass; the pull request targets
`IronbellyOrg/IronClaude`. No follow-up issues. The coordinator merges.

## Coordinator change, 2026-12-27 (decision 20261227T215833Z-1764-fix-flag, a coordinator decision, not the owner's)

Do not exit 2. Print a clear warning that `--fix` does nothing and nothing will
be fixed, then run the review as today: older generated task files still write
`--fix` into their final review step and would halt. Also cover `README.md`,
`docs/developer-guide/technical-architecture.md`, the two places that say the
wrapper runs the fix (`sc-reflect-protocol/SKILL.md`, `commands/reflect.md`),
`docs/getting-started/upgrading.md` and a changelog entry; make the document
search catch them; test the tmux case with tmux faked as available; check the
help text. This replaces the refusal given above as an example.
