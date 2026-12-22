# Local rehearsal of /sc:release-pipeline (issue 1476)

## In plain words

Background: Clay ruled on 21 Dec that the rehearsal runs entirely on this machine: no scratch GitHub repository, no second login, no Project, no Actions and no Coder build. This file records that local run: the real stage scripts ran in order against a local bare git repository and a stand-in `gh`, with one stop and resume at the wait for the prep merge (W1) and one at the wait for the promotion approval (W2). It also records how much of the release test could run offline.
What each answer does: No answer needed. The verdict is below: the local run is NOT a pass of the release test. Of the 10 rows of the fast catalogue, 2 ran and passed (C1 with a simulated CI answer, A6 for real), 7 could not run offline (they install the package from the package index), and 1 is a session row that no script runs. The first real release (started by a person) is the real test of everything this run could not reach.
Risks: Everything a person, a model or GitHub does in the real run is simulated here, and each such step is marked SIMULATED in the log. A pass of the chain shows that the scripts connect; it does not show that GitHub behaves the same way.

## Verdict and counts

- Rows selected by `file-tests.sh rows --tests fast`: 10 (C1, U1, U2, U3, A1, A2, A3, A4, A5, A6).
- Ran and passed: 2. C1 (a CI answer from the stand-in; no CI exists locally) and A6 (`uv run pytest` of the baseline and static-grep tests, 78 passed, in the real checkout, offline).
- Not run: 8. Seven install rows (U1, U2, U3, A1, A2, A3, A4) need the package index; A5 is not a script row. No pass is claimed or waived for any of them.
- `record.sh build` on the stand-in record (it holds only the C1 result): `COVERAGE X selected=10 passed=1 failed=0 waived=0 missing=9`, `VERDICT FAIL`, `REASON 9 rows MISSING: U1, U2, U3, A1, A2, A3, A4, A5, A6`. This is the actual script verdict and it stays FAIL; A6 is not in it, because its evidence is for another checkout (see "Rows").
- The group row example G04: `run-test.sh plan` ran; its offline Tier B block ran and passed (53 tests); its Tier A and its session step did not run.
- Expected refusals (negative tests) are listed apart below and add nothing to the coverage. Each counts only as the exact documented answer: first stdout line `REFUSE <token>:` with that token (`already_on_staging`, `need_baseline`, `bad_form`, `stale_head`) and exit 1, so a different failure cannot pass for it. The record lookup of the W2 resume accepts only `RECORD ok commit=<40 lowercase hex digits> version=<v> parent=<n>` with exit 0 (a 7-digit or 39-digit commit stops it; checked by hand with short and full examples), or exactly `RECORD refuse why=none` with exit 1 (`record.sh` header, lines 115 and 116).

## Local checks of the final revision

- `uv run --offline --no-sync ruff check --no-cache .dev/issues/1476/local-rehearsal/run.py .dev/issues/1476/local-rehearsal/steps.py`: All checks passed (three unused assignments, `d` twice and `res` once, were removed; the calls they sat on still run).
- `uv run --offline pytest tests/skills/test_release_protocol.py tests/skills/test_release_testing_protocol.py -q`: 289 passed.
- The whole chain ran again after the lint fix (world `w15`): every step ok, results unchanged (A6 78 passed, G04 Tier B 53 passed, `record.sh build` VERDICT FAIL with missing=9).

## Setup

- Driver: `.dev/issues/1476/local-rehearsal/run.py` and `steps.py`, run in order by `chain.sh`. It reuses `ScratchRepo`, `FakeGh` and `FakePrepare` of `tests/skills/release_testing_fakes.py` and the git wrapper of `tests/skills/test_release_protocol.py`; no test file or product script was changed for the run. It refuses an existing folder and never deletes one.
- World of the clean run: `/tmp/rehearsal-1476/w15` (a bare origin with `integration`, `staging` and `master`, the tag `v6.1.0` whose message ends with `(parent issue #100)`, and the work clone). The full log is `.dev/issues/1476/local-rehearsal/log.md`; the stand-in gh call log is `gh-calls.jsonl` next to it. Earlier worlds (`w1` to `w14`) were development runs of the driver; the snapshot `first-run-log-snapshot.md` is the log of the very first one and is kept as it was.
- The skills used are a copy of this worktree's `src/superclaude/skills` in the throwaway HOME, not the installed copy.
- Local only: `GIT_ALLOW_PROTOCOL=file` in every process, so git refuses `https` and `ssh` before any network use (log: "transport restriction"); the fork URL text that the scripts check is answered by the git wrapper and mapped onto the local bare origin by `url.<path>.insteadOf`. A probe checkout made the way `run-test.sh` makes its test checkout (a shared clone whose origin is set to the fork URL text) pushed a throwaway branch and landed it in the local bare origin (log: "probe checkout"). The rows that ran in the real checkout used `GIT_ALLOW_PROTOCOL=file` and `UV_OFFLINE=1` (cached dependencies only).
- Three git calls in the git log of the clean run name github.com: the transport probe, the `remote set-url` of the probe checkout, and the `remote set-url` of the checkout that `file-tests.sh open` makes. All three resolve to the local bare origin.
- The world: `v6.1.0` on `master`, development ahead of it with a changelog entry `### New: the rehearsal command` and a new command file; the tree holds the real `scripts/release_prep.py` and its generator, and the real step files of `docs/testing/release/`.

## Steps in order (kind: REAL stage script, SIMULATED person, model or GitHub step, READ)

| # | Step | Kind | Result (from the log) |
|---|---|---|---|
| 1 | prep checkout with the command of the pipeline skill | REAL | one `release-prep-<date>-<time>` checkout of `origin/integration` |
| 2 | version pick: `scripts/release_prep.py propose` with no version, in the prep checkout, before any prep commit | REAL | `RELEASE_PREP PROPOSED version=6.2.0 base=integration` |
| 3 | prep stage commits | SIMULATED | fast-forward to a prepared commit; the version in it is 6.2.0, and the driver asserts it equals the proposal: `VERSION CHECK: proposed 6.2.0 vs version used 6.2.0: MATCH` |
| 4 | prep pull request opened (what `/sc:pr-submit` does) | SIMULATED | the one gh write of the prep step (`pr create`) |
| 5 | `release.sh state 6.2.0` | REAL | `CHECK origin pass`, `CHECK state pass word=NO_PR` |
| 6 | W1: bounded `release.sh wait 6.2.0 --pr 7` under `timeout 5` | REAL | exit 124, one line `CHECK origin pass` and no `CHECK wait` line |
| 7 | W1 resume: fetch, prep requests in all states, `git worktree list --porcelain`, `release.sh state`, candidate lookup | REAL and READ | row "Open prep: Prep merge wait only" |
| 8 | approver approves, then merges the prep request | SIMULATED | `release.sh wait` printed `CHECK wait pass pr=7 ended=approved`, then after the merge `ended=merged`; the script merged nothing |
| 9 | clean prep checkout removed without force | REAL | `git worktree list` shows the work clone only |
| 10 | `preflight.sh` | REAL | `PREFLIGHT ... version=6.2.0 commit=<merge commit>` |
| 11 | `promote.sh check --commit <candidate>` | REAL | `CHECK_OK commit=... version=6.2.0 tree=...` |
| 12 | `file-tests.sh open --tests fast` | REAL | `PARENT 101 X=<merge commit> state=new` |
| 13 | `promote.sh run` | REAL | bookmark, checkout, `NEXT open_pr` and the `/sc:pr-submit --frozen-head` line |
| 14 | promotion pull request opened | SIMULATED | one gh write (`pr create`, base `staging`) |
| 15 | W2: `promote.sh run` again | REAL | `already_final open_pr pr=8`, `WAITING needs_approval pr=8`, exit 1 |
| 16 | W2 resume: successful `record.sh check`, the same reads as at W1, counts | REAL and READ | row "Open parent without valid GO: Testing with its X". Before it, a negative test with a failed comments read stopped the resume with no row chosen (see "Expected refusals") |
| 17 | approver approves the promotion request | SIMULATED | the stand-in answers `APPROVED` |
| 18 | `promote.sh run` once more | REAL | the script ran `gh pr merge 8 --merge --match-head-commit <head>` once and printed `MERGED`, `done verify`, `PROMOTED commit=... source=... pr=8` |
| 19 | `file-tests.sh rows` | REAL | `ROWS filed=10 exists=0 orphan=0 unset=0` |
| 20 | `run-test.sh plan` for the 10 rows and for G04 | REAL | 9 plans (A5 refuses `not_a_runner_row`), see "Rows" |
| 21 | `run-test.sh run --row C1` | REAL | evidence file with `RESULT C1 <staging head> {{VERDICT}}`, output `run=1 status=completed conclusion=success`, `exit=0` |
| 22 | session judgement of C1 against its expected result | SIMULATED | PASS (the gh answer about the CI run is also simulated) |
| 23 | `record.sh result --row C1` | REAL | `POSTED C1 #102 PASS <staging head>` |
| 24 | `record.sh build` | REAL | the verdict in "Verdict and counts" |
| 25 | A6 and the offline Tier B of G04 in the real checkout | REAL (real checkout, offline) | A6: `78 passed`; G04 Tier B: `53 passed` |
| 26 | `e2e-install.sh --dry-run` for U1 to U3 and A1 to A4 | REAL (dry run, offline) | every dry run printed its plan and exited 0; the first package step of each plan is a `pipx install` |

## Rows: what ran and what did not

| Row | What the row does | Local result | Exact blocker or note |
|---|---|---|---|
| C1 | newest `Tests` push run of the staging head is `success` | PASS, posted `#102` | the `gh run list` answer is the stand-in's: no CI exists locally, so this proves the script chain, not CI |
| U1 | install the candidate into a throwaway HOME, dry run first | NOT RUN | the real run is `pipx install <local archive of the candidate>` (`docs/testing/release/e2e-install.sh:275`, `install_from`): it resolves dependencies from the package index. Offline there is no index and no wheelhouse, the script has no offline option, and its `env -i` removes any offline pip setting. The dry run (no network) ran |
| U2 | upgrade from the baseline | NOT RUN | the same install of the baseline `v6.5.0` and of the candidate |
| U3 | `./update.sh` over an install, run twice | NOT RUN | the same install |
| A1 | install over the baseline, needs `--baseline` | NOT RUN | the same install; without `--baseline` the plan refuses `need_baseline` (expected refusal below) |
| A2 | foreign files in the baseline install | NOT RUN | the same install |
| A3 | read-only home case (refuses root) | NOT RUN | the same install |
| A4 | fake token and key case | NOT RUN | the same install; its dry run needs the two made-up values (36 characters each) in the environment, which the driver supplies |
| A5 | interactive session row | NOT RUN | `run-test.sh plan` refuses `not_a_runner_row`: the session runs it as `refs/run.md` says; it needs a live session |
| A6 | the fork-only scan of `gh` lines (`tests/skills/test_release_testing_baselines.py`, `tests/pr_submit/test_static_grep.py`) | PASS, 78 passed | ran through `run-test.sh run --row A6` in the real checkout of this branch (head `48a765e`), with `GIT_ALLOW_PROTOCOL=file` and `UV_OFFLINE=1`. Not posted to the stand-in record, whose staging head is another commit |
| G04 (group example) | skill files of the installed candidate (Tier A), the backtest tests CI skips (Tier B), a scratch troubleshoot session (Step 3) | Tier B PASS (53 passed); Tier A and Step 3 NOT RUN | `run-test.sh run` for a group row first installs the candidate (`e2e-install.sh --scenario INSTALL`, the same package index need). The three Tier B blocks were run by hand from the step file in the real checkout, offline. Step 3 is run by a session |

## Expected refusals (negative tests, not coverage)

Each was made on purpose, and each printed the refusal named here with nothing posted or changed:

- `promote.sh check` of a commit already on the staging branch (the base): `REFUSE already_on_staging`, exit 1. The same check of the candidate after its promotion: `REFUSE already_on_staging`, exit 1.
- `run-test.sh plan --row A1` without `--baseline`: `REFUSE need_baseline`, exit 1.
- `record.sh result` with `--commit` the candidate while the evidence names the staging head: `REFUSE bad_form: line 1 names a commit that does not start with --commit`, exit 1. This is the mistake of an early development run, kept as a negative test.
- `record.sh result` with evidence for an old staging head: `REFUSE stale_head`, exit 1.
- The number of issue comments before and after these refusals is the same (1).
- W2 resume with a failed comments read (the stand-in answered the comments read of the parent with HTTP 502, switched on by `REHEARSAL_FAIL_COMMENTS`): `record.sh check` printed `RECORD refuse why=unreadable` (exit 1, `gh_failed`). The resume printed `EXPECTED STOP`, no table row was chosen (no `CHOSEN ROW` line in that step), and nothing was changed. This is the case of the reviewer finding on the first guard, which only looked for `REFUSE gh_failed`. It is a negative test of the driver, not coverage (`log.md`, step `w2-failed-lookup`).

## Stops and resumes

W1 (log timestamps are UTC, 22 Dec 2026, from the clean run `w15`):

- Stop: step 6 ended at 01:32:09 by `timeout` (exit 124). The wait read the open request through `branch-landed.sh` and kept waiting; it printed only `CHECK origin pass`.
- Resume: 01:32:09, a new process. Evidence read: one prep request in state OPEN (`chore(release): prepare 6.2.0`), one `release-prep-` checkout, `release.sh state` = `NO_PR`, no open candidate parent. The table picked "Open prep: Prep merge wait only"; the log lists why each earlier row is false.
- Nothing done twice: stand-in gh writes before the resume 1, after 1; prep checkouts 1; prep requests 1. The resumed wait ran again and was still waiting (exit 124).
- Then (simulated person steps) approved at 01:32:14 (`ended=approved`) and merged at 01:32:15 (`ended=merged`); the checkout was removed at 01:32:15.

W2:

- Stop: `promote.sh run` printed `WAITING needs_approval pr=8` and exited 1 at 01:32:18, before any approval; the stand-in `reviewDecision` was `REVIEW_REQUIRED`.
- Resume: 01:32:18, a new process. `record.sh check` answered `RECORD refuse why=none` (exit 1), the explicit answer that the comments were read and hold no record for this parent (the stand-in answers the comments of the parent with an empty list). The resume accepts only `RECORD ok ...` or exactly `RECORD refuse why=none`; any other answer stops it before a row is chosen. The failed case was proved (negative test below, finding F-6). Evidence: one open candidate parent `[RELEASE TEST] candidate <sha7>`, state `NO_PR`. The table picked "Open parent without valid GO: Testing with its X".
- Nothing done twice: before and after the resume the counts were equal: open candidate parents 1, candidate `issue create` calls 1, promotion branches 1 (`promote-<sha7>`), promotion `pr create` calls 1, gh writes 3. A resumed `promote.sh run` printed `WAITING needs_approval pr=8` again and changed none of them.
- Approval and merge: simulated approval at 01:32:20; the script then merged once (`gh pr merge 8 ... --match-head-commit <head>`). `gh pr merge` calls in the log: 1. gh writes of the whole run: 15 (2 `pr create`, 1 parent and 10 row `issue create`, 1 `pr merge`, 1 `issue comment`).

## Person steps counted

Simulated here: approve the prep request, merge it, approve the promotion request (3). In the real run the approver (a second person) makes these; the first real release adds the release approval and merge-back merge.

## Not run locally (left to the first real release)

- The docs update and planning commands inside `/sc:release-prep`, the review loop and CI of `/sc:pr-submit`, the live tests, the Coder template build, the release itself (`/sc:release`: the published release, the closed parent, the pin pull request in Coder) and a stop and resume at W5 or W6.
- `release_prep.py check`: the prepared commit swaps in the check stub of the test fakes, because the real check needs a real prep commit. The real `propose` ran (step 2).
- The eight rows named in "Rows" and the Tier A and session parts of G04.

## Findings

| Id | Finding | Evidence | Fix in this pull request |
|---|---|---|---|
| F-1 | The pipeline skill names a Coder file that does not exist: `templates/VSCode-AIDev02/Dockerfile.coder` (the pin step reads `ARG IRONCLAUDE_GIT_SHA=` there); the file is `templates/VSCode-AIDev02/image/Dockerfile.coder`. The first real release would stop at the Coder pin check. | `gh api repos/IronbellyOrg/Coder/contents/templates/VSCode-AIDev02/image/Dockerfile.coder` returns the file; `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:68` named the old path; `uv run pytest tests/skills/test_release_protocol.py tests/skills/test_release_testing_protocol.py` passes (289) with the fix | Yes: one path in `SKILL.md:68` |
| F-2 | The order of the testing stage differs from the order the run plan used: the candidate parent is opened first, `promote.sh run` then reaches W2 before the rows and scripted tests run (as `SKILL.md` Wave 1 and Wave 2 say). The record follows the skill, not the plan. | steps 12 to 24 | No (plan wording only) |
| F-3 | `run-test.sh --commit` and `record.sh result --commit` take the live staging head (the commit of the evidence line 1), not the candidate. Given the candidate, `record.sh result` refuses `bad_form: line 1 names a commit that does not start with --commit`, which does not say which commit is meant. `refs/helpers.md:36` says `--commit <head>`, so the docs are right and only the refusal text is terse. | the negative test above (kept in `log.md`) | No (report only) |
| F-4 | `release_prep.py propose` explains a proposal with `1 headings that are not Fixed, 20 make X`; the number 20 is the threshold for a major release and the sentence does not say so. | step 2 output; `scripts/release_prep.py:415` | No (report only) |
| F-5 | `release_prep.py` creates `scripts/__pycache__/` by importing its generator; in a tree without a `.gitignore` entry for bytecode the next `propose` refuses with `token=dirty`. The real repository ignores bytecode, so only a fixture without it is affected. | development run `w3` | No (fixture; the driver commits a `.gitignore`) |
| F-6 | Driver corrections made during the development runs, none a product defect: a failed stand-in lookup (`fake gh: no response for`) now stops a step and is never counted as an empty result; the W2 resume now accepts only `RECORD ok ...` or exactly `RECORD refuse why=none` (the read answered that there is no record) and stops on any other answer, such as `RECORD refuse why=unreadable` (the first run read a failed comments lookup as no GO, and the first guard looked for `REFUSE gh_failed`, which `record.sh check` never prints; the failed case is now proved to stop before a row is chosen); an existing run folder is refused, never deleted; git transport is limited to local files. | `first-run-log-snapshot.md`, `log.md` | Driver only |
| F-7 | The install rows (7 of 10) have no offline path: a release test that cannot reach the package index cannot run U1 to U3 and A1 to A4. A person can only run them with network access, so the first real release must include them. | `docs/testing/release/e2e-install.sh:275`; the dry-run lines in `log.md` | No (report only; a wheelhouse option for the script would be a separate change) |
