1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking finding**

F4.1 resolved. A replacement bug is now rejected if any round's records already name it (`check.py:189-193`), and the pilot bug stays in the pilot's records after a freeze (`check.py:135`). The new test draws the second spare bug, not the one the pilot used (`test_repro_first.py:669-679`).

**Acceptance criteria**

| Criterion | Mark | Citation |
|---|---|---|
| T4.AC1: which attempts run (the two versions, A and B) and in what order | met | `T4.AC1@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:227-235`, `tests/test_repro_first.py:542-549` |
| T4.AC2: retry, replace a bug that fails twice, resume | met | `T4.AC2@repro_first/check.py:188-195`, `check.py:225-252`, `test_repro_first.py:573-593` |
| T4.AC3: record of started sessions and the spending ceiling | met | `T4.AC3@repro_first/check.py:154-182`, `repro_first/session.py:228-230`, `test_repro_first.py:604-624` |
| T4.AC4: stop after 3 wrong reproductions or before a third replacement | unmet (F4.2) | `T4.AC4@repro_first/check.py:221` |
| T4.AC5: new records per frozen round; no practice runs in the real folder; no mixing practice and paid runs | met | `T4.AC5@repro_first/check.py:131-140`, `check.py:258-259`, `test_repro_first.py:638-660` |

**Findings**

F4.2 ac=T4.AC4 at=.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:221 anchor="if self.place in scored and not any(line[\"type\"] == \"session\" and line[\"case\"] == case for line in self.lines()):" chk=y,n,n,n family=three-wrong-stop fix=Keep scoring bugs whose sessions are all finished, but make the 3-wrong check just before any new session starts (in `one`), and add a test that resumes a half-run bug after 3 wrong results covers="After 3 wrong B reproductions ... run raises `SystemExit` with no new session": Blocking (Decision). This affects resumed runs, which can start new paid sessions after the run should have stopped. The stop is skipped for any bug with at least one recorded session, including a failed one or only one of its two versions. Example: version B of bug 1 finishes, setting up version A raises an error, and the run moves on (`proof.py:120`). Three later bugs are then wrong. Running bug 1 again starts version A. If its one recorded session had failed instead, it would retry, and could replace the bug and run more sessions. The new test covers only a bug whose sessions had all finished (`test_repro_first.py:698-716`).

F4.3 ac=T4.AC2 at=.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:675 anchor="assert check.run(pilot[0], None)[\"case\"] == pilot[0] or True" chk=n,n,n,n family=vacuous-assert fix=Assert the returned case is `spare[0]`, or drop the `assert`: Note. This line can never fail. The next line (`:676`) still checks that the repeated pilot pays for nothing.

I did not run the tests (I have no shell; the saved run shows 94 passed) and could not compare against the start commit, so I reviewed the current files only. F4.2 comes from reading the code, not from reproducing it.
