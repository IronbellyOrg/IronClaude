# Round 1: advocate for variant-1 (analyzer)

## Steelman of variant-2
The builder works from the plan's tasks and checks. A source requirement with no task or check (run `make test` before the change is recorded; use "Refs", no closing word) can pass every check and still be missed. Both have outside effects: a failing suite gets recorded, or the parent issue closes with parts still open.
## Critique
- The full run cannot be an ordinary acceptance check: plan line 24 forbids it before the coordinator's word, and the plan has no commit step. A check requiring it could not be met while the plan runs.
- The source (line 48) and the launch order already fix the pull request wording, and no task opens a pull request.
- Variant-2 has three rows from a cut-off reply, and only its first reaches code.

## Concessions on my card
- My pull request finding lumped the test gate in with the wording and undersold the gate. One constraint line, "`make test` passes, on the coordinator's word, before the commit", is worth adding.
- The omitted test file only raises `PermissionError` on empty targets. It does not pin the four installers' wider `Exception` catch, and `make test` would run it anyway.
- The missing-list case is latent: both callers pass a list (`install_user_setup.py:189`, `:233`).
- Both cards missed a point (below).

## Points
- **C-001: keep, Medium, not blocking.** `tests/cli/test_install_failures.py:60-110` forces `copy2` errors through four changed installers, and Task 2 (line 57) omits it. Add the filename.
- **C-002: keep, Note.** `_copy_tree` guards `backups is not None` (`:120`); the plan's helper takes "the caller's list". Say that `_copy_tree` passes a local list when given none. No current caller or test reaches this.
- **X-001: Medium, not blocking.** Source line 48 keeps the run with the coordinator. No decision, task step or runnable check changes.
- **X-002: Note, not blocking.** The launch order fixes the wording, and the source travels in the package.
- **S-001: Low.** Variant-1 is complete; variant-2 is truncated.

**Shared finding (line 56): blocking stands.** `install_hooks.py:307` calls `backup_if_differs`, and line 21 forbids editing that area (the file is not in the allowed list). Fix: "none of the five installers calls `backup_if_differs`; the only other caller is `install_hooks.py`".

## A-001: QUALIFY
No other check is shown to be impossible, but "can pass" is unproven.
- The guard-goes-red check works: if the append moves after `copy2`, a raising copy skips it.
- The `commands` row fits the existing table assertions, given the report prefix. The command messages (`install_commands.py:92-113`) contain the "2 kept " and refresh wording they look for.
- The line-count check (line 59) depends on how it is written. Four or five blocks shrink, while a function, exception class and docstring are added. I expect a net deletion, but nothing was built.
- I did not run `ruff` or `make lint` on today's tree.

## A-002: QUALIFY
The parent-folder part is safe: when the target exists, its parent exists, so `mkdir(exist_ok=True)` does nothing for kept or saved files.

The single call is not fully safe. Today `target.exists()` sits outside every `try` (`install_commands.py:59`, `install_core.py:75`, `install_agents.py:54`, `install_templates.py:74`, `install_user_setup.py:112`). Plan line 49 puts that test inside the helper, and line 51 leaves each caller's replacement `except` to wrap the call. So:
- an error from the existence test (for example `PermissionError` on an unsearchable subfolder, on Python versions where `exists()` raises it) would become a per-file failure line instead of propagating;
- in the four `Exception` callers, a non-`OSError` from the save step would also be caught, where today it propagates.

This conflicts with line 20 ("exception type caught ... stays"). It is an edge case with no data risk (nothing is overwritten): **Medium, new, missed by both cards**. Fix: the plan should either accept and name this difference, or keep the existence test in the caller outside the `try` and have the helper signal errors so the wider catch applies only to `copy2`. I read this from the code and did not reproduce it.

## Verdict
One blocking finding (line 56). Everything else is Medium or Note.
