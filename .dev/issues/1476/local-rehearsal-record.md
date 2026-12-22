# Local rehearsal of /sc:release-pipeline (issue 1476)

## In plain words

Background: Clay ruled on 21 Dec that the rehearsal runs entirely on this machine: no scratch GitHub repository, no second login, no Project, no Actions and no Coder build. This file records that local run: the real stage scripts ran in order against a local bare git repository and a stand-in `gh`, with one stop and resume at the wait for the prep merge (W1) and one at the wait for the promotion approval (W2).
What each answer does: No answer needed. The first real release (started by a person) is the real test of everything this run could not reach.
Risks: Everything a person, a model or GitHub does in the real run is simulated here, and each such step is marked SIMULATED in the log. A pass here shows the scripts chain correctly; it does not show GitHub behaves the same way.

## Setup

- Driver: `.dev/issues/1476/local-rehearsal/run.py` and `steps.py`, run in order by `chain.sh`. It reuses `ScratchRepo`, `FakeGh` and `FakePrepare` of `tests/skills/release_testing_fakes.py` and the git wrapper of `tests/skills/test_release_protocol.py`; no test file or product script was changed for the run. It refuses an existing folder and never deletes one.
- World of the clean run: `/tmp/rehearsal-1476/w9` (a bare origin with `integration`, `staging` and `master`, the tag `v6.1.0` whose message ends with `(parent issue #100)`, and the work clone). The full log is `.dev/issues/1476/local-rehearsal/log.md`; the stand-in gh call log is `gh-calls.jsonl` next to it. Earlier worlds (`w1` to `w8`) were development runs of the driver; the snapshot `first-run-log-snapshot.md` is the log of the very first one and is kept as it was.
- The skills used are a copy of this worktree's `src/superclaude/skills` in the throwaway HOME, not the installed copy.
- Local only: `GIT_ALLOW_PROTOCOL=file` in every process, so git refuses `https` and `ssh` before any network use (log: "transport restriction"); the fork URL text that the scripts check is answered by the git wrapper and mapped onto the local bare origin by `url.<path>.insteadOf`. A probe checkout made the way `run-test.sh` makes its test checkout (a shared clone whose origin is set to the fork URL text) pushed a throwaway branch and landed it in the local bare origin (log: "probe checkout").
- Three git calls in the git log of the clean run name github.com: the transport probe, the `remote set-url` of the probe checkout, and the `remote set-url` of the checkout that `file-tests.sh open` makes. All three resolve to the local bare origin.
- The world: `v6.1.0` on `master`, development ahead of it with a changelog entry `### New: the rehearsal command` and a new command file; the tree holds the real `scripts/release_prep.py` and its generator.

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
| 11 | `file-tests.sh open --tests fast` | REAL | `PARENT 101 X=<merge commit> state=new` |
| 12 | `promote.sh run` | REAL | bookmark, checkout, `NEXT open_pr` and the `/sc:pr-submit --frozen-head` line |
| 13 | promotion pull request opened | SIMULATED | one gh write (`pr create`, base `staging`) |
| 14 | W2: `promote.sh run` again | REAL | `already_final open_pr pr=8`, `WAITING needs_approval pr=8`, exit 1 |
| 15 | W2 resume: successful `record.sh check`, the same reads as at W1, counts | REAL and READ | row "Open parent without valid GO: Testing with its X" |
| 16 | approver approves the promotion request | SIMULATED | the stand-in answers `APPROVED` |
| 17 | `promote.sh run` once more | REAL | the script ran `gh pr merge 8 --merge --match-head-commit <head>` once and printed `MERGED`, `done verify`, `PROMOTED commit=... source=... pr=8` |
| 18 | `file-tests.sh rows` | REAL | `ROWS filed=10 exists=0 orphan=0 unset=0` (the fast catalogue, rows C1, U1 to U3, A1 to A6) |
| 19 | `run-test.sh run --row C1` | REAL | evidence file with `RESULT C1 <staging head> {{VERDICT}}` and the output of the row's commands, exit 0 |
| 20 | session judgement of C1 against its expected result | SIMULATED | PASS (the gh answer about the CI run, `conclusion=success`, is also simulated: no CI exists locally) |
| 21 | `record.sh result --row C1` | REAL | `POSTED C1 #102 PASS <staging head>` |
| 22 | `record.sh build` | REAL | `passes=1 of 3`, `COVERAGE X selected=10 passed=1 failed=0 waived=0 missing=9`, `VERDICT FAIL`, `REASON 9 rows MISSING` (expected: only C1 ran) |

## Stops and resumes

W1 (log timestamps are UTC, 22 Dec 2026):

- Stop: step 6 ended at 00:27:30 by `timeout` (exit 124). The wait read the open request through `branch-landed.sh` and kept waiting; it printed only `CHECK origin pass`.
- Resume: 00:27:31, a new process. Evidence read: one prep request in state OPEN (`chore(release): prepare 6.2.0`), one `release-prep-` checkout, `release.sh state` = `NO_PR`, no open candidate parent. The table picked "Open prep: Prep merge wait only"; the log lists why each earlier row is false.
- Nothing done twice: stand-in gh writes before the resume 1, after 1; prep checkouts 1; prep requests 1. The resumed wait ran again and was still waiting (exit 124).
- Then (simulated person steps) approved at 00:27:36 (`ended=approved`) and merged at 00:27:36 (`ended=merged`); the checkout was removed at 00:27:37.

W2:

- Stop: `promote.sh run` printed `WAITING needs_approval pr=8` and exited 1 at 00:27:38, before any approval; the stand-in `reviewDecision` was `REVIEW_REQUIRED`.
- Resume: 00:27:39, a new process. `record.sh check` answered `RECORD refuse why=none`, a successful read that says there is no record for this parent (the stand-in answers the comments of the parent with an empty list; a failed read would have stopped the step, see finding F-6). Evidence: one open candidate parent `[RELEASE TEST] candidate <sha7>`, state `NO_PR`. The table picked "Open parent without valid GO: Testing with its X".
- Nothing done twice: before and after the resume the counts were equal: open candidate parents 1, candidate `issue create` calls 1, promotion branches 1 (`promote-<sha7>`), promotion `pr create` calls 1, gh writes 3. A resumed `promote.sh run` printed `WAITING needs_approval pr=8` again and changed none of them.
- Approval and merge: simulated approval at 00:27:40; the script then merged once (`gh pr merge 8 ... --match-head-commit <head>`). `gh pr merge` calls in the log: 1. gh writes of the whole run: 15 (2 `pr create`, 1 parent and 10 row `issue create`, 1 `pr merge`, 1 `issue comment`).

## Person steps counted

Simulated here: approve the prep request, merge it, approve the promotion request (3). In the real run the approver (a second person) makes these; the first real release adds the release approval and merge-back merge.

## Not run locally (left to the first real release)

- The docs update and planning commands inside `/sc:release-prep`, the review loop and CI of `/sc:pr-submit`, the live tests, the Coder template build, the release itself (`/sc:release`: the published release, the closed parent, the pin pull request in Coder) and a stop and resume at W5 or W6.
- `release_prep.py check`: the prepared commit swaps in the check stub of the test fakes, because the real check needs a real prep commit. The real `propose` ran (step 2).
- Rows U1 to U3 and A1 to A6 of the fast catalogue: they install a package or need a baseline ref (network, `pipx`); `run-test.sh plan` shows their commands (for example `bash docs/testing/release/e2e-install.sh --scenario U1 ...`); `A1` refuses without `--baseline`, and `A5` is not a script row. Only C1 ran, with its gh read answered by the stand-in.

## Findings

| Id | Finding | Evidence | Fix in this pull request |
|---|---|---|---|
| F-1 | The pipeline skill names a Coder file that does not exist: `templates/VSCode-AIDev02/Dockerfile.coder` (the pin step reads `ARG IRONCLAUDE_GIT_SHA=` there); the file is `templates/VSCode-AIDev02/image/Dockerfile.coder`. The first real release would stop at the Coder pin check. | `gh api repos/IronbellyOrg/Coder/contents/templates/VSCode-AIDev02/image/Dockerfile.coder` returns the file; `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:68` named the old path; `uv run pytest tests/skills/test_release_protocol.py tests/skills/test_release_testing_protocol.py` passes (289) with the fix | Yes: one path in `SKILL.md:68` |
| F-2 | The order of the testing stage differs from the order the run plan used: the candidate parent is opened first, `promote.sh run` then reaches W2 before the rows and scripted tests run (as `SKILL.md` Wave 1 and Wave 2 say). The record follows the skill, not the plan. | steps 11 to 22 | No (plan wording only) |
| F-3 | `run-test.sh --commit` and `record.sh result --commit` take the live staging head (the commit of the evidence line 1), not the candidate. Given the candidate, `record.sh result` refuses `bad_form: line 1 names a commit that does not start with --commit`, which does not say which commit is meant. `refs/helpers.md:36` says `--commit <head>`, so the docs are right and only the refusal text is terse. | a development run of the driver that passed the candidate (its log was not kept); the clean run passes the head and `record.sh result` posts | No (report only) |
| F-4 | `release_prep.py propose` explains a proposal with `1 headings that are not Fixed, 20 make X`; the number 20 is the threshold for a major release and the sentence does not say so. | step 2 output; `scripts/release_prep.py:415` | No (report only) |
| F-5 | `release_prep.py` creates `scripts/__pycache__/` by importing its generator; in a tree without a `.gitignore` entry for bytecode the next `propose` refuses with `token=dirty`. The real repository ignores bytecode, so only a fixture without it is affected. | development run `w3` | No (fixture; the driver commits a `.gitignore`) |
| F-6 | Driver corrections made during the development runs, none a product defect: a failed stand-in lookup (`fake gh: no response for`) now stops a step and is never counted as an empty result; the W2 record lookup now separates "the read answered that there is no record" from "the read failed" (the first run read a failed comments lookup as no GO); an existing run folder is refused, never deleted; git transport is limited to local files. | `first-run-log-snapshot.md`, `log.md` | Driver only |
