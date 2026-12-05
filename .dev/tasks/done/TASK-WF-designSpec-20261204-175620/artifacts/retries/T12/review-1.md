start=f04c2fe42e43909ca35c500680da617f8eed9584 tree=d72def830d1ff1526a8570c2b13d5ac8b89d39de
**Acceptance criteria:**
- **T12.AC1 met.** Cited at T12.AC1@.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t12-mutation.log:1-25.
  - **What the tests guard:** the two new tests in test_archive.py guard the object-list check in `_bundle_local_commits` (scripts/worktree_cleanup.py:3356) and the final HEAD check in `_read_unshared` (scripts/worktree_cleanup.py:3389). The prune spy test guards the reason that prune passes by position (scripts/worktree_cleanup.py:4864).
  - **Mutation runs:** the log shows each test passing on the real code and failing on the changed code. The log ends with "RESTORED ... True".
  - **No change to the script:** the diff against the start commit has no change to scripts/worktree_cleanup.py.
- **T12.AC2 met.** Cited at T12.AC2@tests/worktree_cleanup/test_archive.py:2706 and T12.AC2@tests/worktree_cleanup/test_archive.py:2729.
  - **Each test proves its fake reply fired:** both new tests assert `seen == {"n": 2, "fired": 1}`.
  - **No other refusal can pass the HEAD test:** the comparison at line 3388 short-circuits. A second `rev-parse HEAD` call happens only when the tracked state is unchanged, so only the fake HEAD can cause the refusal.
  - **No other refusal can pass the object-list test:** the HEAD comparison at line 3355 also short-circuits. So the second object-list read (line 3356) happens only when HEAD still matches.
  - **They pass on the real code:** see the "unmutated: rc=0" rows in t12-mutation.log and the line "1390 passed" in t12-test.log.
- **T12.AC3 met.** Cited at T12.AC3@tests/worktree_cleanup/test_verbs.py:1170-1173.
  - **What the test does:** it passes `"x"` as the eighth argument, by position. `_reason_of` returns `"x"`, while the old keyword-only extraction returns `None`.
  - **Mutation run:** t12-mutation.log:19-24 shows the test failing when the helper is turned back into the old extraction.
  - **Spy test kept whole:** the spy now calls `_reason_of(real, ...)` (test_verbs.py:1185), and every earlier assertion is still there (test_verbs.py:1189-1195).


F1.1 sev=note trigger=none first=A1 origin=new ac=T12.AC3 at=tests/worktree_cleanup/test_verbs.py:1155 anchor=tests/worktree_cleanup/test_verbs.py:1155 chk=n,n,n,n family=control-signature-drift fix=optionally assert `list(inspect.signature(inert).parameters) == list(inspect.signature(wc.remove_worktree).parameters)` covers="an inert callable of `remove_worktree`'s signature": Note. The control test copies `remove_worktree`'s signature by hand (it matches scripts/worktree_cleanup.py:4101-4110 today). If the real signature changes, this test would still pass. The real spy would still fail loudly, because `bind` or the `"reason"` lookup would raise.
F1.2 sev=note trigger=none first=A1 origin=new ac=scope at=.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t12-lint.log:2 anchor=.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t12-lint.log:2 chk=n,n,n,n family=gate-evidence-scope fix=record the format check over the full `src/ tests/` scope covers="`uv run ruff format --check src/ tests/`": Note. The format log says "14 files already formatted", which looks narrower than the full `src/ tests/` gate. It does include the two edited test files, so the change itself is shown as formatted.
