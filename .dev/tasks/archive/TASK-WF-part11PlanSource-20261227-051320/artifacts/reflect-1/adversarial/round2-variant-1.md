# Round 2: advocate for variant-1 (analyzer)

## Answers to the criticisms
- Test gate buried in the wording row: conceded. It is a separate item.
- Missing saved-copy list has no effect today: agreed. It stays a Note.
- "Did not look at where the existing-file check ends up": true of my card. We both found it in Round 1.

## The existence check: I raise it from Medium to Blocking (Decision)
Following the text breaks a required behaviour. Line 49 puts the check inside the function and lets `copy2` errors propagate. Line 51 makes each caller catch them. So each caller must wrap the whole call, and catches the check's errors too. Today the first `exists()` is outside every `try` in all five (commands 59, core 75, agents 54, templates 74, user setup 112). Line 19 forbids changing what is caught. Variant-2 reproduced the change (`PermissionError` becomes per-file failures); I did not rerun it. No data is at risk. It blocks because required behaviour would change; the unusual folder mode does not lower that.

The function can still hold the skip (source line 25) if the caller passes in the answer to the check.

**Line 49:**
> Add to `install_keep.py` one function for the one-file step, and a small exception class that is not a subclass of `OSError`. The function takes the shipped file, the target, whether the target exists (read by the caller), `force` and the caller's list of saved-copy paths. When the target exists and `force` is off it touches nothing and returns that the file was kept. Otherwise, when the target exists, it calls `backup_if_differs`; an `OSError` from it becomes the new exception with the message `could not save a copy first, left untouched (<error>)`; a saved copy's path is appended to the caller's list before the replacement. It then runs `shutil.copy2` and lets its errors propagate, and returns that the file was copied. Update the module's opening text to say this step lives here.

**Line 51:**
> Call it from `install_core_files`, `install_commands`, `install_agents`, `install_templates` and `_copy_tree`. Each caller reads `target.exists()` outside every `try`, as today, so an error from that check still propagates, and passes the result in. Each caller keeps: its loop, its names and labels, its counts and messages, its note on kept files that differ (commands records it at the moment of the skip), its own `except` clause for the replacement (`Exception` in core, commands, agents and templates; `OSError` only in `_copy_tree`), placed after a clause for the new exception, and its own creation of the parent folder (templates and `_copy_tree`), which runs before the call inside the same `try`. `_copy_tree` passes a local list when `backups` is None. One accepted difference: in the four `Exception` callers, a non-`OSError` from the save step is now reported for that file instead of propagating.

The last sentence names the only leftover. I see no expected source of such an error in `backup_if_differs`.

## Final positions
- **C-001** (failure test file not in the Task 2 run): Medium, not blocking. Add it.
- **C-002** (no saved-copy list): Note. Covered in the line 51 text.
- **X-001** (full test run before the change is recorded): Medium, not blocking. Add one constraint sentence. The coordinator controls that run.
- **X-002** (pull request wording): Note.
- **S-001** (card completeness): Low.
- **A-001** (other checks can pass): qualify. Nothing shown impossible; the line-count check is an estimate.
- **A-002** (caller creates the folder): qualify. Folder creation is safe. The moved existence check is not: Blocking, fixed by the text above.

The plan line 56 blocker stands (`install_hooks.py:307`). That makes two blocking items.
