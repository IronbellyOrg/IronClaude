Status: complete

# Conformance review: /sc:release-prep (issue 1321, PR 1353)

- Reviewed on 15 Dec 2026 in worktree `review-release-prep`, HEAD 65a0fe5f1 (equals `origin/integration`).
- Unit: `src/superclaude/commands/release-prep.md`, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `scripts/release_prep.py`, `tests/release_prep/`, `tests/skills/test_release_prep_protocol.py`, `tests/commands/test_release_prep_command.py`.
- Method: `/sc:brainstorm` (standard depth, research none): three drafts (opus architect, sonnet refactorer, haiku qa), two debate rounds, one invariant probe, a merge. Artifacts are in `adversarial/` and `enrichment/` beside this file. Every path:line below was re-read by the orchestrator in this run.
- This run changed no skill file, test or doc. No PR, issue or GitHub comment.

**Verdict: PASS. Blocking 0, Medium 13, Note 12.** Every behaviour issue 1321 asks for is on disk and tested (117 unit tests pass; 2473 registration tests pass). The 13 Medium findings are real weaknesses, mostly places where the skill text, the script or the tests say less than the design or the real guide expects. Three of them (R-04, R-05, R-06) are the nearest to Blocking and one agent in the review (the haiku qa draft) would grade them Blocking and give FAIL; the reasons they stayed Medium and what would flip them are under Verdict.

## 1. Does it do everything issue 1321 and its design require?

Issue 1321 has 8 acceptance items (read with `gh issue view 1321`; the issue is closed; also at `.dev/designs/20261211-release-packaging/issue-body.md:17-26`). Test run on 15 Dec: `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/commands/test_release_prep_command.py` gives 117 passed.

| # | Acceptance item | Grade | Evidence |
|---|---|---|---|
| 1 | No-version run prints facts and three candidates, writes no file | Delivered | `tests/release_prep/test_propose.py:224`, `tests/release_prep/test_script_rules.py:230`; script `scripts/release_prep.py:386-407`. The issue's selector `-k propose_readonly` selects 0 of 85 tests (N-01). See R-06 for how the skill's text treats those facts |
| 2 | A merged or open prep PR is found before the tree is tested | Delivered | order coded at `release_prep.py:444-450`, pinned by `test_propose.py:130`. Selector `-k order_of_reads` selects 0 tests |
| 3 | 14 refusal tokens, 8 check legs, every call ends in the fixed last line | Partly | tokens and legs: `test_propose.py:89,94`, `test_check.py:90,104`; shape of the line: `test_script_rules.py:85`. Exception: the usage error `--pr` with no version prints to stderr and exits 2 with no `RELEASE_PREP` line (`release_prep.py:412-414`), as does an argparse error (`:717`); the command stops that case first (`commands/release-prep.md:31`), so it is reachable only by a hand call (R-03) |
| 4 | Release tags only `vN.N.N`, sorted by number | Delivered | `release_prep.py:125-136`, `test_propose.py:110`. Selector `-k tag_sort` selects 0 tests |
| 5 | `check X.Y.Z --pr <n>` runs every leg on the merge commit; sha printed on a pass only; `next:` carries `--commit <sha>` | Delivered | `release_prep.py:598-693`, `test_check.py:139,160,167`. Selector `-k merged` selects 8 and passes |
| 6 | Python 3.10, no `tomllib`, no file written, only `gh pr list` and `gh pr view` with `--repo`, no branch name typed | Delivered | `release_prep.py:38-87` (verb allowlist), `test_script_rules.py:103,118,135,180,215,230`. Selector `-k "py310 or readonly or no_branch_name"` selects 0 tests |
| 7 | SKILL.md at most 80 lines and the only file of its folder, runs `check` before it stages and commits, names "Prep stops here"; command at most 70 lines | Delivered as written | SKILL.md is 61 lines, command 69; `tests/skills/test_release_prep_protocol.py:56-57,60-61,72-77,86-87`, `tests/commands/test_release_prep_command.py:66-67`. The item is itself the cap (sections 3 and 6) |
| 8 | Never-as-worker and registered | Delivered | `src/superclaude/core/WORKER-CONTRACT.md:24`, `tests/skills/test_worker_contract.py:89,1046,3212`, `src/superclaude/core/HOW-WE-WORK.md:307`, `docs/user-guide/commands.md:109,441`, `docs/user-guide/flags.md:263`, `CHANGELOG.md:24-27`, `tests/core/test_how_we_work_routing_table.py:35`, `tests/recommend/test_routing_refresh.py:37` |

Design requirements beyond the eight items (from `.dev/designs/20261211-release-packaging/design.md`):

| Requirement | Grade | Evidence |
|---|---|---|
| Five waves (intake, state, edit, pull request, after the merge), a fixed one-line return, error table with `E-` codes, Will Do and Will Not Do equal to the command's | Delivered | `SKILL.md:21-28,30-32,36-45,47-61`; equality pinned at `tests/commands/test_release_prep_command.py:92-96` |
| Re-entrant: "an interrupted run resumes by typing the same command again" | Partly | resume after an edit works; resume after the first commit ends in an empty `git commit` (R-02) |
| Early check is a gate: `check` before the commit | Delivered as prose, not enforced | `SKILL.md:24-26`; the only pin is line order, `test_release_prep_protocol.py:72-77` (R-04) |
| Script is the only reader of state; read-only | Delivered | `release_prep.py:69-95` |
| Skill stops at the owner's hand merge and prints `next: /sc:release-testing --commit <sha>` | Delivered | `SKILL.md:27-28`, `release_prep.py:683-688` |
| A copy of release-testing's line-4 conditions now, the real test "when promote.sh exists" | Partly | the copy exists (`test_check.py:196-223`); `promote.sh` now exists and the real test never joined (R-10) |
| Error row "Bad arguments"; Will Not Do "write a status or escalation sentence of its own" | Missing (small) | `design.md:143,153`; absent from `SKILL.md:36-61` (N-06) |
| 16 files, diff under about 1,200 lines | Overrun, no harm | 20 files, 2091 insertions outside `.dev/` (N-10) |

## 2. Does it follow the guidelines and the practice of the eight top skills?

Yardsticks: the guide checklist (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:785-805`), the research note rules R1 to R24 (a note, not law), `src/superclaude/core/WORKER-CONTRACT.md`, the design's own model `sc-closeout-protocol`, and the eight top skills as they are on `origin/integration`, measured (not limits):

| Skill | SKILL.md lines | Command lines | Files in folder | refs | scripts | templates | Error-table rows | Test files naming it |
|---|---|---|---|---|---|---|---|---|
| sc-issue-protocol | 242 | 135 | 38 | 7 | 12 | 17 | 31 | 56 |
| sc-brainstorm-protocol | 440 | 214 | 4 | 3 | 0 | 0 | 17 | 10 |
| sc-workflow-protocol | 117 | 113 | 9 | 7 | 1 | 0 | n/a (STOP rules) | 29 |
| sc-implement-protocol | 224 | 130 | 9 | 6 | 2 | 0 | n/a (STOP table) | 39 |
| sc-pr-submit-protocol | 408 | 132 | 23 | 14 | 8 | 0 | 19 | 23 |
| sc-post-release-protocol | 350 | 85 | 7 | 4 | 0 | 2 | not counted | 6 |
| sc-troubleshoot-protocol | 711 | 226 | 19 | 18 | 0 | 0 | 20 | 26 |
| sc-reflect-protocol | 2026 | 315 | 14 | 12 | 0 | 0 | not counted | 28 |
| (neighbour) sc-closeout-protocol | 127 | 100 | 13 | 3 | 3 | 4 | 20 | 8 |
| (neighbour) sc-release-protocol | 88 | 84 | 3 | 0 | 1 | 1 | not counted | not counted |
| (neighbour) sc-release-testing-protocol | 105 | 89 | 11 | 2 | 3 | 5 | not counted | not counted |
| **sc-release-prep-protocol** | **61** | **69** | **1** | **0** | **0 (script in repo `scripts/`: 722 lines)** | **0** | **8** | **15** |

The unit is below the smallest of the eight on every size measure. The two sibling release skills are also small (88 and 105 lines), so the same brief shaped them too.

| Part | Grade | Why (evidence) |
|---|---|---|
| Command (69 lines) | Follows; size differs and should change | Triggers, Usage, Options, STOP rules, Examples, Outputs, Boundaries, blocking Activation naming both copies, Related Commands (`commands/release-prep.md:18-70`); Boundaries equal the skill's (`test_release_prep_command.py:92-96`); frontmatter as closeout. Size 69 is below the guide's "about 80 to 150" (`guide:785`) only because of the pin at `test_release_prep_command.py:66-67` (R-11). No `## Behavioral Summary` or `## Behavioral Flow`, which 7 of the 8 top commands carry (form; closeout has none either) |
| Skill file (61 lines) | Follows in frame; Wave 2 differs and should change | Frontmatter, call rules, waves, return contract, error table, Will Do and Will Not Do are all there (`SKILL.md:1-61`). The wave that does the work is one bullet (`SKILL.md:23`) and "copy none of its lines" (`:14`) (R-01) |
| refs/ | Differs on purpose, should change | None, by `design.md:43,263`. The guide puts HOW in lazily loaded refs (`guide:791-792`); here HOW lives on a page the skill does not own and no test ties the two (R-01) |
| Scripts | Differs on purpose; mostly follows | In repo `scripts/`, not in the skill folder (`design.md:85`), like `/sc:worktrees`; the neighbours ship scripts in the skill folder. Read-only by a verb allowlist (`release_prep.py:38-87`) with a source scan (`test_script_rules.py:135-194`). Should change: R-04, R-05, R-07, R-08, R-09 |
| Templates | Differs on purpose; fine | The result is the script's last line (`design.md:268`); closeout's four templates exist because it writes notes and a block |
| Tests | Follows in volume; should change in kind | 117 tests; real order pins (`test_release_prep_protocol.py:72-77`, `test_propose.py:130`). Gaps: three tests pin invented sizes (R-11), none ties the skill to the page (R-01), none pins the `STOPPED` line (R-03), none compares the script with `release.sh` (R-09), the line-4 test checks a copy (R-10) |
| Return contract | Follows | One line printed last, also after a stop (`SKILL.md:30-32`); script words and shape pinned (`test_script_rules.py:85`). The skill's own `RELEASE_PREP STOPPED code=... next:` form is untested (R-03) |
| Error table | Differs and should change | 8 rows (`SKILL.md:36-45`) against 16 to 31 in the neighbours; missing rows in R-02 and R-03 |
| Worker stance | Follows | Never-as-worker, no `## Unattended mode`, no Orca call (`WORKER-CONTRACT.md:24`; `test_release_prep_command.py:80-85`). A `DECISION NEEDED:` line is not owed: WC-20 is for a session that needs a decision (`WORKER-CONTRACT.md:73`), and this command asks nothing of a worker and tells the owner to merge (N-12) |

What it does follow, and should keep: a thin command with a blocking Activation; STOP rules and equal Will and Will Not lists; one fixed last line with a tested shape; a read-only script with a verb allowlist and 85 tests; routing row and user docs registered; no `src/superclaude/` path for another primitive (`test_release_prep_protocol.py:98-107`); pr-submit only through the skill and never frozen (`SKILL.md:16`); the stop at the owner's hand merge named in the text ("Prep stops here", `SKILL.md:27`).

## 3. What did the invented caps do to it?

1. **The line cap did not squeeze the text; the one-file rule and the no-refs rule did.** SKILL.md is 61 lines against an 80-line test, so 19 lines were never used (`tests/skills/test_release_prep_protocol.py:56-57`). The error table lacks rows that would cost about 4 lines (R-02, R-03). What the caps did decide is where HOW can live: the design refuses `refs/`, `templates/` and `scripts/` inside the skill with the reverse trigger "SKILL.md would pass 80 lines" (`design.md:43,263`), and a test enforces it (`test_release_prep_protocol.py:60-61`). The command shows the one place a cap visibly bound: 69 lines against 70 (`test_release_prep_command.py:66-67`), so the command has one spare line for any fix.
2. **They pushed HOW out of the skill onto a page the skill does not own.** Wave 2 is one bullet (`SKILL.md:23`) and `SKILL.md:14` says "copy none of its lines". The design ties that to the cap (`design.md:61,263-264`: "one file, SKILL.md ... Reverse: SKILL.md would pass 80 lines"). The consequence is R-01: nothing says how to repair a failing leg (`SKILL.md:24` says only "repair that leg"), and the page lacks the stage line, the commit line and "Prep stops here" today (grep of `release-procedure.md`: no match).
3. **Protocol text moved into the script.** With the skill held small, the script's `next:` texts restate the wave order: "finish the page's items, run check ..., then stage, commit and open the PR" (`release_prep.py:454-456`) and "stage the five prep paths and commit them" (`:691`). That is a second author of the order the design said has one author (`design.md:61`) (N-04).
4. **Estimates became gates, and gates became tests.** The design's budgets were guesses: script "about 130 to 160, UNVERIFIED" (`design.md:49`), actual 722 lines; "about 25 tests" (`design.md:50`), actual 85 script tests; the issue's "under about 1,200 changed lines" and "the 16 files", actual 2091 insertions and 20 files outside `.dev/`. Those without a test were overrun with no effect. The three with a test now bind every change: they reject a `refs/` file the guide allows and a command of 80 to 150 lines the guide recommends (R-11).
5. **They did not shrink the real logic.** Behaviour is complete and well tested (section 1). The cost is the space to say how to recover and repair, and the seam where the next change goes. Logic that belongs in skill text (per-leg repair, what to do on "nothing to commit", how to name a version) is missing, not hidden in the script.
6. **Tests assert a size.** Three do (R-11). None asserts a behaviour that only the caps explain.
7. **Cut that the top skills have:** a "Files of this skill" table (issue, closeout), lazy per-wave refs (all eight top skills have 3 to 18), templates (issue 17, closeout 4, post-release 2; closeout's are stub-first), a 16 to 31 row error table, a return-contract test with fixtures, and several test files per skill. Whether each is needed here is a judgement: a unit of this size does not need all of them; the three it does need are per-leg repair guidance, error rows for the paths in R-02 and R-03, and a test tying the skill to the page.

## 4. What is missing that it needs and the design did not say?

Each item is a finding in the table (R-nn) with its evidence there; this section says why the design did not name it.

- **What a rerun does after the first commit** (R-02). The design says "every step reads before it writes" and Wave 2 is "idempotent" (`design.md:81,151`), but it never walks the commit step with nothing staged.
- **What the model does when the script prints no `RELEASE_PREP` line** (R-03): a crash, a usage error (`release_prep.py:412-414,717`) or `uv` missing. The design promises "one fixed last line" and has no row for its absence.
- **What proves the commit holds only the allowed paths** (R-04). The design has a start gate (`dirty`) and no end gate; the early check reads the working tree, leaves no token, and "five" is a ceiling (a real prep changes four when `SOURCE_TAGS` already holds the newest tag).
- **What an open PR must look like to count** (R-05). The merged case checks the base; the open case does not.
- **How a no-version run shows its facts and names a version, and what a no-version rerun does after the merge** (R-06). The command promises the merge-commit check on a rerun without a version (`commands/release-prep.md:16`), but only `propose X.Y.Z` finds the merged PR (`release_prep.py:255-280`).
- **That the `source_tags` leg is weaker than the page's own `--check`** (R-07), so a skill told to "repair that leg" may edit a generated file by hand.
- **What the eight legs do not prove** (R-12): older sections, dates, duplicate lines, lowercase template placeholders.
- **Which other file changes with the skill text** (N-11): `tests/skills/test_worker_contract.py:4952-4964` pins the exact stage and commit lines, and is not in the issue's allowed-files list.
- **Where `<branch>` for `--head` comes from** (N-05).

## 5. Existing skills and scripts it should reuse and does not

| Existing part | Reused? | Finding |
|---|---|---|
| `sc-closeout-protocol` and `commands/closeout.md` (shape, STOP codes, Will lists, command pins) | Yes | `tests/commands/test_release_prep_command.py:1` says "cut from the closeout command pins". Not taken: closeout's per-wave refs, stub-first templates and its 20-row error table |
| `/sc:pr-submit --monitor 3` | Yes | `SKILL.md:16,27`. `commands/pr-submit.md:19` documents the programmatic path "another skill invokes the protocol via the Skill tool"; `sc-release-protocol/SKILL.md:29` and `sc-release-testing-protocol/SKILL.md:32` do the same, so the design's "no existing skill calls it" (`design.md:309`) is out of date (N-07) |
| The release page as author of the prep items | Yes | `SKILL.md:14,23`; unpinned (R-01) |
| `scripts/gen_retired_install_data.py` | Through the page only | the `source_tags` leg (`release_prep.py:553-566`) re-reads the tuple by regex and never runs the generator's `--check` (`gen_retired_install_data.py:195-231`) (R-07) |
| `src/superclaude/cli/branch_roles.py` (`roles()`, validates each name) | No | the script reads roles by `git config -f` (`release_prep.py:102-109`), so `base=`, which the model pastes into a command (`SKILL.md:24,27`), has no name check. `scripts/staging_parity.py:32`, the design's own precedent (`design.md:53`), imports `roles`. The `--no-project` run (`release_prep.py:4-7`) is the reason; importing would need a path load or a different run line. `release.sh:140-142` reads roles the same way, so the release family is consistent with itself (R-09) |
| Tag list and newest-tag sort | Copied, not shared | `release_prep.py:125-136` and `release.sh:326-330` (comment at `:323` "as `_tags()` of scripts/release_prep.py does"). `promote.sh:231` is not a third copy: it asks whether one exact tag exists |
| Notes-token test | Copied | `release_prep.py:575` and `release.sh:335-357` (comment at `:332`) |
| `SOURCE_TAGS` read | Copied | `release_prep.py:557-561` and `release.sh:428-433` |
| Real line-4 rule of release-testing | Copied, now stale | `tests/release_prep/test_check.py:196-223` against `promote.sh:223-244` (R-10) |
| Fork and origin check `origin_ok` (`src/superclaude/pr_submit/fsm.py:582`) | No, different job | the script's own `_ORIGIN` test (`release_prep.py:56,112-118`) refuses a non-GitHub or upstream origin before any fetch; `origin_ok` matches a PR URL against a target repo. Not a finding |

A parity test (the same fixtures fed to the Python and the shell copies) is the cheap tie, because `release_prep.py` is never installed and `release.sh` is, so the copies cannot be merged. `grep -rn release_prep tests` finds only the unit's own five files.

## 6. Every size, line-count or file-count cap found

Enforced by a test (these bind every future change):

| Cap | Path:line | Today |
|---|---|---|
| SKILL.md at most 80 lines | `tests/skills/test_release_prep_protocol.py:56-57` | 61 lines |
| The skill folder holds exactly `SKILL.md` | `tests/skills/test_release_prep_protocol.py:60-61` | 1 file |
| Command at most 70 lines | `tests/commands/test_release_prep_command.py:66-67` | 69 lines |

Written in the design or the issue only (no test):

| Cap or estimate | Path:line | Actual |
|---|---|---|
| "command (at most 70 lines) and skill (one file, at most 80 lines)" | `design.md:14` | 69 and 61 |
| the release design's caps (3 files, SKILL.md at most 127) used to refuse a `--prep` mode; "the ceiling is `sc-closeout-protocol` (125 lines)" | `design.md:30-31` | not caps of this unit; closeout is 127 lines today |
| no `refs/`, `templates/` or `scripts/` folder in the skill | `design.md:43` | none |
| budgets 70, 80 and script "about 130 to 160" (UNVERIFIED) | `design.md:47-49` | script 722 lines |
| "about 25 tests" | `design.md:50` | 85 script tests (117 with the skill and command tests) |
| the 70 and 80 repeated in the file table, test list and counts | `design.md:133,135,161,162,165,185,226` | |
| "refs files, templates, or scripts inside the skill folder. One file ... Reverse: SKILL.md would pass 80 lines" | `design.md:263` | |
| `sc-sweep-protocol` (66 lines) as "the leanness target" | `design.md:53` | |
| Acceptance item 7: at most 80 lines, only file of the folder, command at most 70 | `.dev/designs/20261211-release-packaging/issue-body.md:25` | delivered as written |
| Fix approach: "keep the diff under about 1,200 changed lines (an estimate)"; "Allowed files: the 16 files" | issue 1321 body | 2091 insertions, 20 files outside `.dev/` (`git diff --shortstat 526d6dbb3^1 526d6dbb3 -- . ':!.dev'`) |

Not caps of size but limits worth knowing: two repairs at most before `E-CHECK` (`SKILL.md:24`); at most three sentences above the result line (`SKILL.md:32`); the script prints at most 20 heading lines and 10 notes lines (`release_prep.py:401,581`); five editable paths and eight legs and fourteen tokens define scope and behaviour, not size, and should stay.

The real guide's numbers, for comparison: command "~80-150 lines" (`guide:785`), SKILL.md "under 500 lines" (`guide:787`), a Tier 1 one-file skill "~100 lines" (`guide:618`), refs for HOW "if complex" (`guide:791`). None of them is a requirement this unit fails.

## Graded findings

Grades by consequence. Blocking: changes a decision, a required behaviour or a safety boundary, or a required part is absent. Medium: a real weakness nothing named rests on. Note: form only. Counts: **0 Blocking, 13 Medium, 12 Note.**

| ID | Finding | Grade | Evidence (path:line) | Consequence |
|---|---|---|---|---|
| R-01 | Wave 2, the main work, is one bullet that names the page's items by title and copies none of their lines. No test opens the page; the skill's names ("version places", "release notes from the template") differ from the page's ("Version.", "Release notes."); the page has no stage line, commit line or "Prep stops here" today | Medium | `SKILL.md:14,23`; `docs/developer-guide/release-procedure.md:44-67`; `tests/docs/test_release_procedure.py` (no match for the titles); `design.md:43,61,263` | A retitled or reordered page leaves the model to improvise; the eight legs still catch a wrong version, changelog or notes result, but not a wrong retire list (R-07) |
| R-02 | A rerun after the first commit routes to Wave 2, which ends in `git commit` with nothing staged; the table says Wave 2 "is idempotent" | Medium | `SKILL.md:26,45`; `release_prep.py:367-373,451-458` | A loud failed command on the resume path the design rests on (`design.md:59,81`); nothing written; closest of the Medium items to a "required behaviour" finding. Would become Blocking if a rehearsal showed a model stopping there instead of going on to Wave 3 |
| R-03 | Error table has 8 rows (neighbours 16 to 31). No row for a script that prints no `RELEASE_PREP` line (exit 2 or a traceback), for a commit refused or rewritten by a hook (unverified whether hooks run in a worktree), or for pr-submit refusing to start. The `RELEASE_PREP STOPPED` line has no test | Medium | `SKILL.md:30-32,36-45`; `release_prep.py:412-414,717`; no `STOPPED` match in the unit's tests | The model has no rule at the points where it is most likely to guess |
| R-04 | No end gate on what the commit holds. `git commit -m` takes the whole index; the early check reads the working tree, not the index, and leaves no token, so "check before commit" is prose order; a staged `docs/releases/v9.9.9.md` passes `_dirty` for a 6.2.0 prep; "five paths" is a ceiling (a real prep changed four) | Medium (nearest to Blocking) | `SKILL.md:15,24-26,61`; `release_prep.py:58-64,306-318,640-648`; `test_release_prep_protocol.py:72-77` | A sixth file can ride in the prep commit from a pre-staged file (not the designed start: a fresh worktree from the development tip). It shows in the PR diff and the owner merges by hand; nothing leaves the prep branch |
| R-05 | An open prep PR into a wrong base gets "merge PR n". Merged rows are checked for the base, open rows are not; `--pr <n>` is not tied to a prep title or head | Medium (nearest to Blocking) | `release_prep.py:259-291` (merged check at `:263`, open at `:281`) | Reached only by a hand-made PR with the exact title or a `--pr` pointing at one; the owner sees the base on the PR page before the click. The merged case was guarded on purpose and the open case was missed |
| R-06 | No-version run: the skill says read only the last line and print at most three sentences, yet the facts are above that line and the proposal "names one version with its reason" with no rule for it (the page's Step 1 holds the semver rule). And a no-version rerun after the merge gets the `release_pending` refusal, whose text says "/sc:release-testing, then /sc:release X" with no `--commit <sha>`, not the merge-commit check the command promises | Medium (nearest to Blocking) | `SKILL.md:13,22,32`; `release_prep.py:341-349,386-407,466-470`; `commands/release-prep.md:16`; `design.md:97` | The owner may not see the evidence for a proposed version; the rerun wording sends them to the path the design says to avoid (testing without `--commit` uses the development tip). The owner still types the version |
| R-07 | The `source_tags` leg looks for the newest tag name only. A hand edit of the tuple passes it; the page's generator `--check` compares the whole generated file and is never run by the leg or the skill; "repair that leg" invites the hand edit the file forbids | Medium | `release_prep.py:553-566`; `scripts/gen_retired_install_data.py:195-231`; `src/superclaude/cli/install_retired_data.py:1`; `docs/developer-guide/release-procedure.md:62-63` | Stale retire hashes can pass both this leg and the later `PREP` check in `release.sh:428-433`, which reads the same tuple. Test-confirmed in the debate. The design keeps the leg on purpose (`design.md:201`), so Medium |
| R-08 | Failed reads fail open: a failed `git status` becomes "no dirty path", a failed `rev-parse` skips the protected-branch refusal, the `fetch` result is dropped, and `merge-base` exit 128 reads as "not merged back" | Medium | `release_prep.py:163-165,327-351,335,358` | Unknown state is treated as clean; reproduced by two advocates with a stub. A broken repo is the precondition, so rare |
| R-09 | Logic written twice or three times with no parity test: tag list, notes-token test and `SOURCE_TAGS` read (script and `release.sh`, with comments as the only link); the five-path list (skill, script, test); roles read by `git config` with no name check | Medium | `release_prep.py:58-64,102-109,125-136,557-561,575`; `release.sh:323-357,428-433`; `branch_roles.py:49-58`; `test_release_prep_protocol.py:12-18` | A change in one copy weakens the release backstop with no test failing |
| R-10 | A test feeds the prep tree to a copy of release-testing's line-4 rule; the real `promote.sh` now exists and the design said the real test would join | Medium | `tests/release_prep/test_check.py:196-223`; `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:223-244`; `design.md:184` | A change to the real rule cannot fail this test |
| R-11 | Three tests pin invented sizes: skill at most 80 lines, folder holds exactly one file, command at most 70. The command pin contradicts the guide's "about 80 to 150"; the folder pin bars a `refs/` file the guide allows; the command has 69 of 70 lines | Medium | `tests/skills/test_release_prep_protocol.py:56-57,60-61`; `tests/commands/test_release_prep_command.py:66-67`; guide `:785,787,791-792` | Every fix that follows the guide (a ref, more rows in a command, a Behavioral Summary) fails a test that guards no behaviour |
| R-12 | The eight legs prove less than the page's gates: deleting a whole older changelog section passes all eight (probe on the real merge 7543a9b52); the date of the new section is unchecked; a lost duplicate line passes; the notes leg ignores lowercase template placeholders (8 lines of the real template, for example `[feature-category]`) | Medium | `release_prep.py:507-539,575`; `~/.claude/templates/workflow/changelog_template.md` lines 4, 15-17, 33, 34 | A bad cut can reach the test round. Whether the front-matter placeholders must be filled in real notes is unverified |
| R-13 | A staged `.dev/tasks` file is refused as dirty while the repo rule says task packages are always staged | Medium | `release_prep.py:306-318`; `tests/release_prep/test_propose.py:192`; project `CLAUDE.md` rule ".dev/tasks/ Is Always Staged" | Fails closed with a REFUSED line; the easy way out puts the tasks in the prep PR (meets R-04) |
| N-01 | Four of the issue's five `-k` proof selectors select 0 tests (pytest exit 5); the issue calls them planned; the behaviours are tested under other names | Note | run on 15 Dec: `propose_readonly`, `order_of_reads`, `tag_sort`, `py310 or readonly or no_branch_name` all "85 deselected"; tests at `test_propose.py:110,130,224`, `test_script_rules.py:103,118,135` | Traceability only |
| N-02 | The 80-line cap did not squeeze SKILL.md (61 used); the one-file pin and the no-refs rule did | Note | `SKILL.md`; `design.md:43,263` | Corrects an assumption in the question |
| N-03 | `<R>` is defined and never used; no extended-metadata comment (closeout has one); no Triggers section (closeout has none) | Note | `SKILL.md:13`; `sc-closeout-protocol/SKILL.md:7-11` | Form only |
| N-04 | The script's `next:` texts restate the wave order | Note | `release_prep.py:454-456,691` | Drift between skill and script wording |
| N-05 | `<branch>` for `--head` has no source in the skill or the script's line | Note | `SKILL.md:27` | The model improvises (current branch) |
| N-06 | Two design rows did not land: "Bad arguments" in the error table, and Will Not Do "write a status or escalation sentence of its own" | Note | `design.md:143,153`; `SKILL.md:36-61` | The command's STOP rules cover bad arguments (`release-prep.md:30-31`) |
| N-07 | pr-submit run through the Skill tool is unrehearsed; the path is documented and siblings use it | Note | `commands/pr-submit.md:19`; `sc-release-protocol/SKILL.md:29`; `sc-release-testing-protocol/SKILL.md:32`; `design.md:309` | No failure claimed; one attended rehearsal would settle it |
| N-08 | Edges not reachable through the skill: tagged merged repair text (the existing-tag refusal comes first), an archive-only tag list prints "0.0.0", a rebase-merge's parent is not checked | Note | `release_prep.py:125-136,390,436-445,620-632,666-674` | Text bugs on hand use |
| N-09 | Nothing re-checks the PR head between pr-submit's review fixes and the hand merge; the first check of the final content is `check --pr` after the merge | Note | `SKILL.md:27-28`; `design.md:297` | The design accepts it: the cost of a failure is a fix PR, never a wrong tag |
| N-10 | PR 1353 landed 20 files and 2091 insertions outside `.dev/` against "16 files" and "about 1,200 lines" | Note | `git diff --shortstat 526d6dbb3^1 526d6dbb3 -- . ':!.dev'` | No harm found; the gap is the test split |
| N-11 | Any edit to `SKILL.md` lines 25 and 26 must also change the pinned lines in `tests/skills/test_worker_contract.py`, which is not in the issue's allowed-files list | Note | `tests/skills/test_worker_contract.py:4952-4964` | A cost of the fix list |
| N-12 | A `DECISION NEEDED:` line is not owed | Note | `WORKER-CONTRACT.md:24,73`; `SKILL.md:27,60` | Not a gap: nothing is asked of a worker |

## Verdict

**PASS.** Nothing is Blocking: all 8 acceptance items of issue 1321 are delivered (item 3 with one exception on a path the command already blocks), the parts the guide checklist requires are present, and the safety boundaries hold (the script is read-only by an allowlist, the skill never pushes, merges or tags, the owner merges by hand, and nothing leaves the prep branch before that).

**Dissent, recorded.** The haiku qa draft held FAIL to the end of the debate on three items: R-04 (a staged notes file of another version can enter the commit, outside the "five paths" scope), R-06 (the no-version run loses its facts under the last-line rule) and R-05 (an open PR into a wrong base gets a merge instruction). The other two drafts and the orchestrator grade them Medium because: none loses data or acts outside the prep worktree; none occurs in the designed flow (a fresh worktree from the development tip, pr-submit with `--base <base>`, the owner typing the version); and each shows in a diff or on a PR page the owner reads before the hand merge. They are the first three items of the change list.

**What would flip a grade to Blocking:**
- R-02 (rerun after commit): an attended rehearsal in which the model stops at "nothing to commit" instead of going on to Wave 3.
- R-04: a prep started in a worktree that already holds staged files, which is a start the design does not exclude, only the `dirty` check, whose hole is the other-version notes file.
- R-07: the owner treating the design's "a stale retire list is stopped" (`design.md:201,297`) as a required behaviour; the leg stops a missing tag, not stale hashes.

**Why the caps are not the cause of the Medium list.** SKILL.md used 61 of its 80 lines, and the design's own reason for no refs (one author per typed line, `design.md:280`) stands apart from the cap. The caps did, however, make three tests pin numbers the real guide does not require (R-11), and they removed the one place where per-leg repair and recovery text could live (section 3).

**Method limits.** No model rehearsal of the skill, no run of `make lint-architecture` or `make verify-sync`, and no live pr-submit were done (the registration tests, 2473, pass). R-08, R-05 and R-04's staged-file case were reproduced with stubbed `git` and `gh` in the debate, not against a real remote. The probe on the real 6.3.0 prep commit 33e95433b and merge 7543a9b52 (all eight legs pass; R-12) was run by the invariant probe agent and re-checked only in part by the orchestrator (the template placeholder count).

## Recommended change list (not done in this run)

Nothing below was done in this run. Ordered lowest risk first, then by value. Items 1 to 3 hold the three Medium findings nearest to Blocking (R-04, R-05, R-06) and the one with a possible flip (R-02).

1. **Script, small, each with a test that fails first** (R-05, R-08, R-04). In `scripts/release_prep.py`: refuse an open prep PR whose base is not the development branch (2 lines beside `:263`); fail closed when `git status` or `rev-parse` fails and when `fetch` fails (3 lines); bind the allowed notes file to the requested version instead of any version (`:64,313`); add a scope check that the staged set is a subset of the five paths (a ninth leg or a `check` mode reading `git diff --cached --name-only`). Tests: failed-read cases, an open PR into another base, a staged other-version notes file.
2. **Skill text inside the 19 free lines** (R-02, R-04, R-06, R-03, R-01). In `SKILL.md`: skip the commit and go to Wave 3 when nothing is staged and HEAD already holds the version; commit with the five paths as a pathspec after the scope check; for a no-version run, show the facts the script printed and name one version by the page's Step 1 rule, and say the rerun after the merge needs the version typed; add error rows for no `RELEASE_PREP` line, a refused commit and pr-submit not starting; use the page's exact item titles and say per leg how to repair it, never by hand-editing `SOURCE_TAGS`; name where `<branch>` comes from; drop `<R>`. Also change the pinned lines in `tests/skills/test_worker_contract.py:4952-4964` together with `SKILL.md:25-26` (N-11).
3. **Retire-data leg** (R-07). Make `source_tags` run the generator's `--check` (or add a leg for it) so a hand edit fails; the leg list and its tests already have the seam (`release_prep.py:586-595`, `test_check.py:90`).
4. **Tests only, no behaviour change** (R-01, R-03, R-09, R-10, N-01): one test that every item title named in `SKILL.md` exists under Step 2 of `release-procedure.md` until the release design's page edit adds its own row; one test that `PREP_PATHS` plus the notes pattern equal the skill's five paths; a test for the shape of the `RELEASE_PREP STOPPED` line; parity fixtures run through both `release_prep.py` and `release.sh` for the newest tag, the notes tokens and `SOURCE_TAGS`; replace the copied line-4 test by a run of the real `promote.sh` check; give the issue's proof commands real test names or correct the issue's selectors.
5. **Relax the three size tests** (R-11): replace them with the guide's own bounds (SKILL.md under 500 lines, command about 80 to 150) or delete them, so a `refs/` file or a Behavioral Summary can be added without first fighting a test that guards no behaviour. Do this before item 6.
6. **Only if item 2 no longer fits in SKILL.md**: add `refs/prep-items.md`, loaded in Wave 2, holding per item the page title, the on-disk result that makes it `already_final`, and the repair for each leg.
7. **Smaller finds, as time allows** (R-12, R-13, N-04): older-section, date and duplicate-line checks in the legs; a decision on `.dev/tasks` versus `dirty`; trim the script's `next:` texts to name the next word, not the wave steps.
8. **Outside this unit**: the sibling release skills `sc-release-protocol` (88 lines, no refs) and `sc-release-testing-protocol` (105 lines) were built under the same brief; this review did not examine them and the same questions apply.

## Real numbers used (measured, not limits)

- Unit: command 69 lines, SKILL.md 61 lines (1 file in its folder), script 722 lines, script tests 905 lines in 4 files (85 tests), skill test 149 lines (20 tests), command test 106 lines (12 tests); 117 tests pass.
- PR 1353 outside `.dev/`: 20 files, 2091 insertions, 5 deletions.
- Eight top skills: SKILL.md 117 to 2026 lines; commands 85 to 315 lines; 4 to 38 files per skill folder; refs 3 to 18; error-table rows 17 to 31 where a table exists.
- Registration tests (`tests/skills/test_worker_contract.py tests/core tests/recommend tests/commands`): 2473 passed.
- Debate: 3 drafts, 6 debate statements, 1 probe (14 findings: 0 HIGH, 6 MEDIUM, 8 LOW); unanimous on 23 of 29 diff points (79%), majority on all 29; dissent on 3 grades and the verdict.
- Artifacts: `seed-brief.md`, `enrichment/codebase-context.md`, `adversarial/` (variants, `diff-analysis.md`, `debate/`, `debate-transcript.md`, `invariant-probe.md`, `base-selection.md`, `refactor-plan.md`, `merged-output.md`, `merge-log.md`, `return-contract.yaml`).
