# Adversarial Debate Transcript

## Metadata
- Depth: quick
- Rounds completed: 1 (Round 2 skipped: depth=quick; Round 2.5 (invariant probe) skipped: --depth quick; Round 3 skipped: depth=quick)
- Convergence achieved: 71%
- Convergence threshold: 80%
- Focus areas: correctness, risk, test-coverage
- Advocate count: 2 (Mode A, one advocate per input file, session default model, read-only)
- Omission check: both advocates addressed A-001 and A-002; no omission flagged.

## Round 1: Advocate Statements

### Variant 1 Advocate (default)
**Position**: Both variants ship the same fixture, and that fixture is correct against the real code. Variant 1 is the smallest complete repair and states its one gap honestly. I cannot honestly claim that leaving out the guard test is the better choice.

**Steelman of Variant 2**: The nine failing tests only catch a lost restore in a one-process run, and CI runs 4 processes (`tests/conftest.py:97`). A guard inside the planting file sits next to the planters, so it usually lands in the same process and can fail in CI where the nine tests cannot. The leak has also bitten before: `tests/unit/test_ccsession_tiers.py:4737-4738` and `:4953` already carry a victim-side workaround with the comment "Another test file may leave a temporary copy of models in sys.modules." Its claim that the guard cannot fail falsely holds: a search found only three bare `import models` lines that tests reach (`test_ccsession_tag.py:35`, `test_ccsession_tiers.py:36`, proxy `:212`), all resolving to the repository file.

**Key strengths claimed**:
1. The fixture is sufficient. It restores after every test, so no planted copy outlives the test that planted it. Planting happens only through `seat_request` (`run.py:581`, called at `:601` and `:1694`), which is reached from test bodies or per-test fixtures.
2. Smallest change: one fixture, no new test whose result depends on run order.
3. Honest risk statement: it names both the lost-restore case and the "new runner test file forgets the fixture" case. Variant 2 drops the second.
4. Every test-plan step is a repeatable command.

**Weaknesses identified in Variant 2**:
1. The guard does not cover the risk Variant 1 names. A new runner test file that sorts after `test_issue_research_runner.py` runs after the guard and is never checked.
2. The guard depends on run order. It passes trivially under a filtered run, a rerun of failures, or when work is moved between processes; Variant 2 admits this.
3. The step "checked once by hand, then put back" leaves no record. It needs a saved log.
4. A self-contained guard (plant a copy, then assert the fixture removed it) would not depend on order. Neither variant proposes it.

**Concessions**:
- The guard is cheap, cannot fail falsely as far as I could verify, and gives CI a signal that Variant 1 lacks. The existing workaround in `test_ccsession_tiers.py` shows the leak recurs. On the question of adding a guard, Variant 2 is better. Variant 1's risk line "nothing in the suite fails" is true and is a real weakness.

**Shared assumptions**:
- A-001: ACCEPT. Neither research test file has any fixture with a `scope=` argument, so all are per-test. `default_config_dir` is always-on (`test_issue_research_runner.py:35`), so it is set up before `ready`, `ctx` and the others, and torn down after them. `test_issue_research_jev.py:24` imports it, so it applies there too. The only wider fixture is the session one at `tests/conftest.py:121`, which snapshots storage paths. The runner test file's own loads at `:98` and `:1158` load `fetch_candidates.py` and `score.py`, not `models`.
- A-002: QUALIFY. In a one-process full run, collection imports `test_ccsession_tag.py:35` and `test_ccsession_tiers.py:36` before any test runs, so the saved value is the repository module and the same object goes back. When the file runs alone nothing imports `models`, the saved value is absent, and removing the entry is right. The qualification: the fixture restores "whatever was there before this test". If some other file had already planted a foreign copy, it would put that back. No such planter found: the only other bare import, `.dev/issues/392/e2e/run.py:25`, is not referenced from `tests/`.

**Per-point positions**:
- S-001: Variant 1, 55%, one block for one change is simpler, but this is presentation only.
- C-001: Variant 2, 70%, the guard gives a signal in CI's split runs where the nine tests give none.
- C-002: Variant 1, 60%, it names the "new file forgets the fixture" gap, which Variant 2's guard does not close and its risk list omits.
- C-003: Variant 2, 60%, the remove-the-restore check proves the guard works, provided it is saved as a log.
- X-001: Variant 2, 65%, one cheap test with no false failures beats none.

(Advocate's own limit: it ran nothing; set-up order and the CI process split are argued from the code.)

### Variant 2 Advocate (default)
**Position**: Variant 2 is the better fix. Both variants ship the same restore code, but only Variant 2 adds a check that fails if the restore is lost, and that check does fail in the ordinary one-process run. Its cost is one four-line test.

**Steelman of Variant 1**: The fixture alone removes the defect, so the nine session tool tests already serve as the regression check in a one-process full run. Variant 1 is the smallest change and says honestly what stays unguarded (its Risks section). It is also right that an order-dependent test gives partial assurance: the guard reads process state left by earlier tests, so it proves nothing when run alone or on another worker.

**Key strengths claimed**:
1. The guard can fail in practice. The file's last test, `test_finishing_counts_what_the_arms_wrote` (`tests/skills/test_issue_research_runner.py:1717`), uses `scored_run`, which measures the panel arm (`:1575-1577`). That reaches `seat_request` and `load_module` on the temporary `models.py` (`.dev/issues/1104/research/run.py:581`, `:1694`). A guard appended after it sees the temporary copy if the restore is missing.
2. Local test order is fixed. `pyproject.toml:107-110` has only `--strict-markers` and `--tb=short`, and no random-order plugin appears in `pyproject.toml`, the Makefile or the workflows. `tests/conftest.py:94-107` moves only `test_launch_level_guard_speed.py` items.
3. The guard fails near the cause. Without it, a lost restore shows up as nine failures in two unrelated files under `tests/unit/`, and only in a one-process run. CI uses `-n auto --dist worksteal` on shard files (`.github/workflows/test.yml:122`), so CI may never show it.
4. The guard also covers the weak side of A-002. `test_issue_research_jev.py` sorts before the runner file. If its fixture import (`:24`) were dropped, the runner fixture would save and faithfully restore the leaked copy; the guard would then fail.
5. Variant 2's test plan includes a one-time check that the guard fails without the restore.

**Weaknesses identified in Variant 1**:
1. It admits there is no guard, and the only detectors run in a mode CI does not use (`test.yml:122`).
2. A later edit to `default_config_dir` is plausible, because its docstring and name describe only the settings folder (`:35-38`). Nothing fails locally next to that edit.

**Concessions**:
- Under worksteal the guard can land on a different worker from the planting tests and pass trivially. In CI it is weak.
- It does not catch a new, later-sorting test file that forgets the fixture.
- It depends on being the last test in the file; a test appended after it is not covered.
- "Cannot fail falsely" is slightly overstated. If `__file__` is `None` on some stand-in module, `Path(None)` raises. The two `monkeypatch.setitem(sys.modules, "models", ...)` uses found (`tests/unit/test_ccsession_tiers.py:4738`, `:4953`) undo themselves, so no real case was found.
- The test name blames runner tests even when an earlier file is the source.

**Shared assumptions**:
- A-001: ACCEPT. The file has no `scope=` anywhere, so every fixture is per-test. `default_config_dir` is always-on, so it is set up first and torn down last, after `ready`, `panel` and `scored_run`. Module-level code only loads `run.py` as `issue1104_run` (`:32`) and never calls `load_module` on `models`. The second file imports the fixture by name (`test_issue_research_jev.py:24`).
- A-002: QUALIFY. In a full run both victim files run `import models` at collection (`tests/unit/test_ccsession_tag.py:35`, `test_ccsession_tiers.py:36`), before any test, so the saved value is the repository module. With the file alone the entry is absent and removing it is right. The qualification: the fixture restores whatever it found, so a copy leaked by an earlier unfixtured file would be put back. Only Variant 2's guard would show that.

**Per-point positions**:
- S-001: Variant 2, 60%, two numbered places match the two edits; presentation only.
- C-001: Variant 2, 80%, the guard fails in the default local run because the last test plants.
- C-002: Variant 2, 60%, both state their risk honestly, but Variant 2's "cannot fail falsely" needs softening.
- C-003: Variant 2, 80%, the remove-and-see-it-fail check proves the guard is not vacuous.
- X-001: Variant 2, 75%, one small test for a defect that CI's split run hides.

(Advocate's own limit: it ran nothing; the claim that the last test plants rests on reading the call path, not a run.)

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L1 | unresolved | 50% | Advocates split (Variant 1 at 55%, Variant 2 at 60%); both call it presentation only. |
| C-001 | L3 | Variant 2 | 90% | Both advocates pick the guard; the Variant 1 advocate conceded ("On the question of adding a guard, Variant 2 is better"). |
| C-002 | L2 | unresolved | 50% | Split: Variant 1 names the "new file forgets the fixture" gap that Variant 2 omits; Variant 2's advocate concedes that gap and that "cannot fail falsely" is overstated, yet still prefers Variant 2. |
| C-003 | L2 | Variant 2 | 80% | Both pick the five-check plan; the Variant 1 advocate adds that the remove-the-restore check must be saved as a log. |
| X-001 | L2 | Variant 2 | 85% | Both say one cheap test beats none; the Variant 1 advocate conceded. |
| A-001 | L3 | agreed (ACCEPT, ACCEPT) | 90% | Both verified: no `scope=` in either research test file; the always-on fixture is torn down after `ready`, `ctx`, `panel`, `scored_run`. |
| A-002 | L3 | agreed (QUALIFY, QUALIFY) | 85% | Both: correct in a full run (collection imports the repository module first) and alone (entry absent); it would restore a copy leaked by an earlier unfixtured file, and no such file was found. |

Diff points won: Variant 2 three (C-001, C-003, X-001); Variant 1 none; two unresolved; two shared assumptions agreed.

## Convergence Assessment
- Points resolved: 5 of 7
- Alignment: 71%
- Threshold: 80%
- Taxonomy coverage: L1 addressed (S-001), L2 addressed (C-002, C-003, X-001), L3 addressed (C-001, A-001, A-002); no forced round needed.
- Invariant probe gate: not applied (Round 2.5 skipped at depth quick).
- Status: NOT_CONVERGED (max rounds for depth quick reached). Per the error matrix the base is force-selected by score and the non-convergence is recorded.
- Unresolved points: S-001 (presentation only), C-002 (wording of the residual-risk statement; both advocates agree on the underlying facts)
