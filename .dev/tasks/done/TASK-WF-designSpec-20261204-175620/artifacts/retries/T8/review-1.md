start=b399958c1511eb877fb61927234c502efa06ac8c tree=1fe1d502105c8f6fca0e467cda985c9014f84c60
**Acceptance criteria**

- **T8.AC1 met** (`T8.AC1@.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t8-red.log:7-8`). The red log shows the new test failing at `tests/worktree_cleanup/test_archive.py:503` with `assert False is True` for `file_has_secret` on the parent commit.
  - I checked the arithmetic myself. The test token starts at offset 2^20-400 (`test_archive.py:502`), so `eyJ` plus the first 397 `A` characters land in block one. The old 256-byte tail kept only `A` characters, so the pattern at `scripts/worktree_cleanup.py:2333` could not match. With the new 1024-byte tail (`scripts/worktree_cleanup.py:2475`), the kept bytes include `eyJ` and the token is found.
  - The pass run is in `.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t8-test.log:6` (1378 passed).
- **T8.AC2 met** (`scripts/worktree_cleanup.py:2423`, `scripts/worktree_cleanup.py:2827`).
  - `first_secret` and `_scan_git_folder` still call these functions with one argument, and neither function is edited in the diff.
  - Both new parameters are keyword-only and default to the old behaviour (`scripts/worktree_cleanup.py:2405`, `:2467`). `file_has_secret` still checks token shapes only, and `_scan_stream` still checks tokens and URL passwords.
  - The existing tests have only moved down the file and their text is unchanged: now at `test_archive.py:488, 491, 518, 559, 776, 782, 1029-1033` and `1722-1730`.
  - A search outside `.dev/` finds no other caller.
- **T8.AC3 met** (`scripts/worktree_cleanup.py:2475`). The `shortcut:` comment matches the brief word for word and sits on the `keep = 1024` line. The two default-naming comments are at `:2404` and `:2466`. The old comment "longer than every bounded shape above" was removed, and the diff adds no new completeness claim.

**Other checks.** The symlink branch reads only the link text, never the target, and returns a true/false value in both cases (`:2412-2416`). Entries that are neither regular files nor symlinks still return False, now through the `lstat` guard in `_scan_stream` (`:2473`). Only `scripts/worktree_cleanup.py` and `tests/worktree_cleanup/test_archive.py` changed, besides the artifact logs. The long comment lines pass lint because rule E501 is switched off (`pyproject.toml:188`), and `scripts/` is not part of the format check.


F1.1 sev=note trigger=none first=A1 origin=new ac=T8.AC3 at=scripts/worktree_cleanup.py:2470 anchor=scripts/worktree_cleanup.py:2475 chk=n,n,n,n family=docstring-overclaim fix=Qualify the docstring sentence, e.g. "so a bounded-shape match split across two blocks is still found (see the shortcut on keep)". [covers="no completeness claim is made"]: Note, existing text. The `_scan_stream` docstring says "a match split across two blocks is still found". The new shortcut comment five lines below says a JWT or key header longer than 1 KiB split at a block edge is missed. The sentence was there before this task and the diff did not change it, so it is not a false claim this task delivered. It now sits next to the residual the task records, and only the wording is affected.
