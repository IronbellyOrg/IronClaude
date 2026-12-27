# Refactoring Plan: merge into base (variant-1)

## Overview
- Base: variant-1 (analyzer card)
- Incorporating from: variant-2, the debate, the invariant probe
- Output: merged-card.yaml in this folder (a findings list; the plan under review is NOT edited)
- Risk level: Low

Each finding has: id, severity, blocking, grade (one of "Blocking (Decision)", "Medium", "Note"), claim, citations (list), recommended_fix. recommended_fix holds the exact replacement text for the whole plan line, copied verbatim from below.

## Planned Changes

### Change 1: F1 kept from base. Blocking (Decision), severity MAJOR
Claim: plan line 56 cannot pass: install_hooks.py:307 also calls backup_if_differs and the plan forbids editing that file.
Citations: plan line 56; plan line 20; src/superclaude/cli/install_hooks.py:307.
Fix, replace line 56 with:
```
- `backup_if_differs` is called by none of `install_core.py`, `install_commands.py`, `install_agents.py`, `install_templates.py` and `install_user_setup.py`; the only call left outside `install_keep.py` is the one in `install_hooks.py`, which this plan does not touch. ./artifacts/t2-refs.md holds `git grep -n -E "backup_if_differs|copy2" -- src/superclaude/cli` after the change, with one line per remaining `copy2` use saying why it is not this step.
```

### Change 2: F2 new, from the debate (A-002). Blocking (Decision), severity MAJOR
Claim: plan lines 49 and 51 move target.exists() into each caller's except, so an error from it (for example PermissionError on a folder set to mode 600, reproduced on Python 3.11.15) becomes a per-file failure line instead of propagating, against line 19.
Citations: plan lines 19, 49, 51; install_commands.py:59, install_core.py:75, install_agents.py:54, install_templates.py:74, install_user_setup.py:112; source.md line 25.
Fix, replace line 49 with:
```
Add to `install_keep.py` one function for the one-file step, and a small exception class that is not a subclass of `OSError`. The function takes the shipped file, the target, whether the target existed when the caller looked (which the function does not check again), `force` and the caller's list of saved-copy paths. When the target existed and `force` is off it touches nothing and returns that the file was kept. Otherwise, when the target existed, it calls `backup_if_differs`; an `OSError` from it becomes the new exception with the message `could not save a copy first, left untouched (<error>)`; a saved copy's path is appended to the caller's list before the replacement. It then runs `shutil.copy2` and lets its errors propagate, and returns that the file was copied. Update the module's opening text to say this step lives here.
```
and line 51 with:
```
Call it from `install_core_files`, `install_commands`, `install_agents`, `install_templates` and `_copy_tree`. Each caller reads `target.exists()` outside every `try`, as today, so an error from that check still propagates, and passes the result in. Each caller keeps: its loop, its names and labels, its counts and messages, its note on kept files that differ (commands records it at the moment of the skip), its own `except` clause for the replacement (`Exception` in core, commands, agents and templates; `OSError` only in `_copy_tree`), placed after a clause for the new exception, and its own creation of the parent folder (templates and `_copy_tree`), which runs before the call inside the same `try`. `_copy_tree` passes a local list when `backups` is None.
```

### Change 3: F3 new, from the probe (INV-005). Medium, severity MINOR
Claim: with the fix above, in core, commands, agents and templates a non-OSError from the save step is reported per file instead of propagating; no such error is expected, but line 19 says nothing changes and no test covers it, so the approver should accept it knowingly (name it in the approval ask).
Citations: plan line 19; source.md line 5; invariant-probe.md INV-005.
Fix, replace line 19 with:
```
- No change in behaviour: every report line, count, failure text, exception type caught, backup and file outcome stays as it is, with one accepted exception: in core, commands, agents and templates an error from the save step that is not an `OSError` is reported for that file instead of propagating (none is expected).
```

### Change 4: F4 from base F3 (C-001). Medium, severity MINOR
Claim: the Task 2 test run omits tests/cli/test_install_failures.py, which forces copy errors in four of the changed installers. The later full run would still include it.
Citations: plan line 57; tests/cli/test_install_failures.py:59-95.
Fix, replace line 57 with:
```
- ./artifacts/t2-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_keep.py tests/cli/test_install_failures.py tests/cli/test_install_user_setup.py tests/cli/test_settings_write_safety.py tests/cli/test_update_command.py tests/unit/test_cli_install.py` with a temporary HOME; every test passes.
```

### Change 5: F5, the test gate (X-001, variant-2 F2 as its own item). Medium, severity MINOR
Claim: the plan forbids an early full test run but never says make test must pass before the commit. Not blocking: the plan has no commit step and the coordinator holds both the run and the commit.
Citations: source.md line 48; plan line 24.
Fix (shared with F7), replace line 24 with:
```
- `.claude/` is never staged; `.dev/tasks` is always staged. No commit and no push before the coordinator's word, and no full test run before it; `make test`, run on that word, passes before the commit. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 11)", with no closing word. No new GitHub issue.
```

### Change 6: F6 from base F4 (C-002). Note, severity MINOR
Claim: the shared function takes the caller's list, and _copy_tree allows backups=None; both current callers pass a list (install_user_setup.py:189, :233).
Citations: plan line 49; src/superclaude/cli/install_user_setup.py:120.
Fix: covered by the last sentence of the new line 51 (Change 2); quote that sentence.

### Change 7: F7, pull request wording (X-002). Note, severity MINOR
Claim: the plan drops the pull request wording and the ban on a closing word; the launch order is reported to fix both already and no task opens the pull request.
Citations: source.md line 48; plan line 24.
Fix: covered by the line 24 text in Change 5; quote the pull request sentence.

## Changes NOT Being Made
| Diff point | Other approach | Why not |
|---|---|---|
| X-001, X-002 | variant-2 graded both blocking | Variant-2 withdrew this in the debate |
| INV-006 | handle a file removed between the check and the save | Tiny window, no data at risk, no plan change (probe: LOW) |

## Review Status
- Auto-approved (default, not interactive)
