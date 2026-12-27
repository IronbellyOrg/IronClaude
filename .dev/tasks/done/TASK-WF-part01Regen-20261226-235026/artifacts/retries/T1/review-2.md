start=0ae6c387d6f31a7083b789bd45d879b1c1ad2371 tree=65a0bf937d6ad5f697afd254a5e8e5a0972a5973 review=r2-1
T1.AC1 met src/superclaude/cli/dev_archive/core.py:511, tests/dev_archive/test_core.py:54
T1.AC2 met src/superclaude/cli/dev_archive/core.py:162, tests/dev_archive/test_core.py:93
T1.AC3 met src/superclaude/cli/dev_archive/core.py:579, src/superclaude/cli/dev_archive/core.py:597, tests/dev_archive/test_core.py:160, tests/dev_archive/test_core.py:199
T1.AC4 met src/superclaude/cli/dev_archive/core.py:559, tests/dev_archive/test_core.py:227
T1.AC5 met src/superclaude/cli/dev_archive/core.py:346, tests/dev_archive/test_core.py:252
T1.AC6 met src/superclaude/cli/dev_archive/core.py:340, tests/dev_archive/test_core.py:293
T1.AC7 met src/superclaude/cli/dev_archive/core.py:478, tests/dev_archive/test_core.py:313, tests/dev_archive/test_core.py:323
T1.AC8 met src/superclaude/cli/dev_archive/core.py:492, tests/dev_archive/test_core.py:333
T1.AC9 met src/superclaude/cli/dev_archive/core.py:156, tests/dev_archive/test_core.py:111
T1.AC10 met src/superclaude/cli/dev_archive/core.py:444, tests/dev_archive/test_core.py:457
T1.AC11 met src/superclaude/cli/dev_archive/core.py:145, tests/dev_archive/test_core.py:471
T1.AC12 met src/superclaude/cli/dev_archive/core.py:215, tests/dev_archive/test_core.py:484
T1.AC13 met src/superclaude/cli/dev_archive/core.py:39, tests/dev_archive/test_core.py:546
T1.AC14 met tests/dev_archive/test_core.py:562
T1.AC15 met tests/dev_archive/test_core.py:54 (judged by reading only; I ran neither test command)

F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/dev_archive/core.py:587 anchor="A failure at any step stops the run with an error that names the member or the row" chk=n,n,n,y family=write-errors fix=have the error raised from `_pack_part` name the member being written (and the part), for example by tracking it in `write_part`, and assert that name in the test at tests/dev_archive/test_core.py:194 covers="A failure at any step stops the run with an error that names the member or the row" first=A1 origin=late: A failure while writing the part or giving it its final name becomes `PackError(str(error))`. For a full disk that is only "[Errno 28] No space left on device", with no member, row or part. The delivered test shows the gap: the message it matches is just "boom". No original is removed.
F2.2 sev=blocking trigger=B3 ac=scope at=src/superclaude/cli/dev_archive/core.py:414 anchor=src/superclaude/cli/dev_archive/core.py:390 chk=n,n,y,n family=pathspec-glob fix=pass each item path to git as a literal path (`f":(literal){path}"`) in `_tracked`, `_differs_from_index`, `_skip_reason` and `age_date`, and test an item named `a*` beside a kept item `ab` (a global `--literal-pathspecs` would break the test at tests/dev_archive/test_core.py:541) first=A1 origin=late: Git reads the item path as a pattern, so a folder whose name holds `*` also picks up the files of matching sibling folders. `_tracked` lists them as this item's files and line 390 deletes them, even when the sibling is on the keep list or too young. The files would be in the archive, but the tracked originals would be gone. A read-only `git ls-files -- '.dev/tasks/done/TASK-WF-planTheFix*'` confirmed that the pattern reaches files inside subfolders. I did not run a pack on such a folder, and I found no `*` name under .dev/tasks/done today.
F2.3 sev=minor trigger=none ac=T1.AC3 at=tests/dev_archive/test_core.py:161 anchor=src/superclaude/cli/dev_archive/core.py:290 chk=n,n,n,n family=read-back-errors fix=add a case that sets the first byte of the compressed data to an invalid block type (0x07), so that zlib itself fails first=A2 origin=fix-induced: The "data" case damages random bytes, which deflate stores uncompressed, so by reading it fails on the checksum (`BadZipFile`) and never reaches the new `zlib.error` catch. Removing that catch would leave the tests green.

F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved

re-review r2-2 (tree 855acba8f345d8c47ebd7d846b6829ea362cb0dd):
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F2.1 resolved
F2.2 resolved
