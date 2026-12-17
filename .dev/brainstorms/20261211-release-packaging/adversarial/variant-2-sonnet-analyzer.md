# Variant 2 (analyzer): release packaging

## Decision
Candidate C without a pipeline command: keep three separate commands (`/sc:release-testing`, `/sc:release`, `/sc:post-release`), add no new command or skill, and chain them with the `next:` line each already prints. PREP lives as Steps 1 and 2 of the release page plus one small repo script, `scripts/release_prep.py` (three read-first subcommands `propose`, `apply`, `check`, about 110 lines, UNVERIFIED until written); the notes, retire data, commit and prep PR stay typed page lines. Reason: the owner acts at 9 boundaries and types 6 slash lines whatever the packaging (counted below), so a wrapper or a merged skill saves at most one typed line while it costs a four-phase state reader and edits to three closed designs; the one real gap is that nothing checks prep early (the retire list is first checked after testing, RL 6 row `PREP`), and a script closes that.

## Why the other candidates lost
Count first (from the designs, not from a run): the owner types 6 slash lines in a clean release (`/sc:release-testing` x2, `/sc:release X.Y.Z` x3, `/sc:post-release` x1; RT 2, RL 2 and 8, PR4 E2) and makes 9 other acts: confirm the version, merge the prep PR, answer the assignee question (RT D4.6), merge the promotion PR (RT D3.3), go or no-go in chat (RT D9.1), merge the release PR, type `go release X.Y.Z at <sha8>`, merge the merge-back PR (RL 8), merge the post-release docs PR (PR4 7 row 13). Each fix PR in the test loop adds one merge and one rerun (RT 7). Packaging changes none of these.

**A, one skill with modes.** The modes share nothing: RT is 3 scripts, about 650 lines (RT 0); RL is `release.sh`, 5 subcommands (RL 3); RL's helpers `roles`, `origin_ok`, `find_pr`, `shape`, `checks` are used only inside `release.sh`. The two SKILL.md files are at most 110 and 115 lines (RT 1, RL 1) against a ceiling of 127, so the merged file becomes a router over refs, and two closed designs change layout, flags (`--commit`, `--team`, `--check`) and the typed `record.sh` path (RL 5, RL 14). `/sc:issue` modes share `issue_prepare.py` and the body files, and still its command is 135 lines (`wc -l`, this run). Saving: one registration set (about 8 file kinds, F11). The wrong-mode typo is not the problem: `ship` before `test` refuses at `RECORD` (RL 9).

**B, a pipeline that nests testing.** Saves at most one typed line (6 to 5) and only if post-release is nested, which it cannot be: it must run on a branch cut from development (page Step 6, PR4 SKILL L347). Lifetimes break the one-session idea: the test run is about 7 h + 7 h, up to 15 h (RT D5.9, a guess), and one hand merge waited about 10 hours (RL 7, history file, UNVERIFIED here). Every stop therefore ends the session, and resume is always a GitHub read, so the wrapper must re-implement four readers (prep state, RT's open-parent lookup D4.2, RL `state`, post-release tag) as a second source of truth. A Skill call runs in the caller's window (helper reading, UNVERIFIED), so one window would hold both SKILL files and 49 rows of evidence. Never-as-worker does not forbid nesting (WORKER-CONTRACT.md:22, nested rule is for `--unattended`), but the wrapper would itself join the list (3 more registration places, RT 12 item 4) and still ask each go in its own chat.

**C with a thin pipeline command.** The thin command can only print the next line, and each phase already does (RL wave 6 prints `next: /sc:post-release vX.Y.Z`; PR4 E2 tells a person to run it after the release step). Two one-line edits replace a new command with 8 registration kinds.

Cost by candidate (my count from the designs, UNVERIFIED until built):
- A: 2 closed designs re-laid out, 1 registration set saved, 1 merged command over 100 lines.
- B: 3 designs edited (a nested-call rule, a resume rule, a wrapper handoff), 1 new command and skill (8 file kinds), a new four-phase reader.
- C thin: 1 new command (8 file kinds) that prints what `next:` already prints.
- C plain (chosen): RT 3 small edits, RL 5 small edits, PR4 none, 0 new command kinds, 1 new script and test folder.

**Added D, `/sc:release --prep`** is the runner-up: it reverses RL cut 13 and needs a second script because `release.sh` "never writes a file in the checkout" (RL 3). **Added E, own `/sc:release-prep` skill:** the closeout reference needs 12 test files to name it, 6 of them real (codebase-context 4), for a protocol the size of `sc-sweep-protocol` (66 lines). **Added F, a read-only status view:** every out-of-order start already refuses with the right command (Risks).

## One whole release, command by command
Example version 6.2.0. `<development>`, `<staging>` are role words. Agent steps are run by the owner's session.

1. OWNER (in a worktree cut from development, plain words): "prepare the next release". Agent runs `uv run python scripts/release_prep.py propose`; it prints facts and refusals (see Prep), never a chosen version.
2. OWNER answers in chat: `prepare 6.2.0` (the version is the owner's; a bare "yes" does not count, RL 8).
3. Agent: `uv run python scripts/release_prep.py apply 6.2.0` (bump two files, cut the changelog), writes `docs/releases/v6.2.0.md`, then `git fetch --tags`, `uv run python scripts/gen_retired_install_data.py --tag v6.1.0` and the same with `--check` (page lines 62-63), then `uv run python scripts/release_prep.py check 6.2.0` (prints `PREP_OK` and `next:`).
4. Agent: `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/v6.2.0.md src/superclaude/cli/install_retired_data.py`, `git commit -m "chore(release): prepare 6.2.0"`, then `/sc:pr-submit --monitor 3 --head <branch> --base <development> --title "chore(release): prepare 6.2.0"` (normal PR, not frozen, F9).
5. OWNER merges the prep PR by hand in GitHub (no second approver, RL 8).
6. OWNER: `/sc:release-testing`. Agent promotes (RT 2 wave 1), asks the assignee question once; OWNER answers. Session runs the printed `/sc:pr-submit --monitor 3 --frozen-head --head promote-<sha7> --base <staging> ...`; run stops `WAITING needs_approval`.
7. OWNER merges the promotion PR by hand. OWNER: `/sc:release-testing` again (resume). Agent files and runs rows, fix loop (each fix PR: OWNER merges, OWNER reruns), then `record.sh build`.
8. OWNER says `go` or `no-go` in chat; agent runs `record.sh post --decision GO`, then `record.sh check`; result block ends `next: /sc:release 6.2.0`.
9. OWNER (optional, the day before): `/sc:release 6.2.0 --check`.
10. OWNER: `/sc:release 6.2.0`. Agent: `state`, `before`, `open --kind release`, `/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release> ...`; stops `REVIEW`.
11. OWNER merges the release PR (Merge commit button). OWNER: `/sc:release 6.2.0` (resume, state `MERGED`); agent shows the go prompt.
12. OWNER types `go release 6.2.0 at <sha8>`. Agent: `release.sh tag 6.2.0 --go <sha8> ...`, `gh release create`, opens the merge-back PR with `--frozen-head`; stops `REVIEW`.
13. OWNER merges the merge-back PR. OWNER: `/sc:release 6.2.0` (resume); state `DONE`, evidence posted, parent and row issues closed; prints `next: /sc:post-release v6.2.0`.
14. OWNER (on a branch cut from development): `/sc:post-release v6.2.0`; agent opens the docs PR; OWNER merges it.

## Phase table
| Phase | Skill or mode that runs it | What stops it | What resumes it | What it hands on |
|---|---|---|---|---|
| PREP | page Steps 1-2 plus `scripts/release_prep.py`; no command | the version reply; the prep PR needs the owner's hand merge | the reply `prepare X.Y.Z`; `apply` prints `already_final` on a rerun | merged prep PR on development; `next: /sc:release-testing` |
| TEST | `/sc:release-testing [--commit X] [--team F]` | `NEXT open_pr`, `WAITING needs_approval`, assignee question, go or no-go | the same command; the open parent issue holds the commit (RT 2) | record comment; `RECORD ok commit version parent`; `next: /sc:release X.Y.Z` |
| RELEASE | `/sc:release X.Y.Z [--check]` | `REVIEW` twice, the typed go | the same command; `state` word (RL 7) | tag, merge commit, evidence; `next: /sc:post-release vX.Y.Z` |
| POST-RELEASE | `/sc:post-release vX.Y.Z` | no tag: STOP (PR4 E2) | the same command | report and docs PR |

## Prep
What it is: page Steps 1-2 (rewritten by RL PR A, RL 14) plus `scripts/release_prep.py`, in the repo `scripts/` folder beside `gen_retired_install_data.py`. Its test goes in `tests/release_prep/` (precedent: `scripts/merged_pr_log.py` with `tests/merged_pr_log/`, listing this run). It is repo-only, so no installed-path rule applies. About 110 script lines and about 120 test lines (my estimate, UNVERIFIED).

Script, because the text is exact and a wrong edit is silent (all read-first, all print one `KEY value` line per fact, exit 1 on a refusal):
- `propose` (read-only): current version (the `pyproject.toml` line), newest remote `v*` tag (`git ls-remote --tags origin`), counts of `### Breaking` and `### New` headings under `## [Unreleased]` with the heading lines, and the three candidate versions (next patch, minor, major). Refusals: `not_merged_back` (release not an ancestor of development, page item 1), `release_pending` (the newest changelog version has no remote tag: name `/sc:release-testing` or `/sc:release`), `no_entries`, `dirty`, `not_from_development`. It does not pick a version: this checkout's `[Unreleased]` has 2 Breaking and 7 New headings (lines 22-136) while the 6.1.0 section also holds `### Breaking: the task and documentation bundle is removed` (line 150) and shipped as a minor bump, so "any Breaking means major" would have proposed 7.0.0 for 6.1.0.
- `apply X.Y.Z` (writes only 3 files): exact one-line replacement in `pyproject.toml` and `src/superclaude/__init__.py`; the changelog cut (new `## [X.Y.Z] - <UTC date>` under `## [Unreleased]`, entries moved, `[Unreleased]` left empty, one notes link line). Refuses `tag_exists`, `not_greater`, and every `propose` refusal. A rerun with the three places already at X.Y.Z prints `already_final`.
- `check X.Y.Z` (read-only, the early gate): three version places agree; `[Unreleased]` empty; `docs/releases/vX.Y.Z.md` exists with no template tokens (bracketed capitals, `YYYY-MM-DD`, `X.Y.Z`: the template has 5, 10 and 9 of them, the shipped `v6.1.0.md` has 0, this run); `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds the newest tag; tag absent. It is RT's `check` line 4 plus RL's `PREP` legs plus RT row B1, run before the prep PR instead of after testing.

Typed page lines (judgment or an existing tool): the notes file (template `changelog_template.md`, 351 lines, for MAJOR, MINOR, breaking or 10+ files; a short file for a patch, page item 4), the two `gen_retired_install_data.py` lines, the fixed six-path `git add` and the commit, and `/sc:pr-submit --monitor 3`. The existing page test pins fenced lines, so these get rows there (RL 14).

Version: the script prints facts; the model recommends one version with its reason; the owner replies `prepare X.Y.Z`; `apply` takes that string. The three files that restated the version in the 6.1.0 prep PR (`CLAUDE.md`, `upgrading.md`, a golden json; prep-facts) are not edited: they are unpinned drift (prep-facts says CLAUDE.md has no version heading and the upgrade page still says 6.0.0).

## Edits to the four designs and three issues
- **Release-testing design (RT):** (1) D3.2 line 4 and `refs/promote.md`: the `version_not_ready` message names "Step 2 of the release page" (3 words). (2) `templates/result.md` and Wave 4: after `record.sh check` prints `RECORD ok`, the block ends `next: /sc:release X.Y.Z` (if the template has no `next` key, add it: UNVERIFIED). (3) HANDOFF item 5: add "(Step 2 of the release page)" after "Release-prep". No other edit; promotion, record and catalogue stay.
- **Release design (RL):** (1) section 14 page text: Steps 1-2 carry the prep lines above, with the page-test rows. (2) Section 14 "Three PRs": add PR D (script and tests) that lands before PR A, because the page test pins the script lines. (3) Section 1 line 13 and section 16 cut 13: append "prep is a repo script and page lines, not part of this skill". (4) Section 6 `PREP` row: note that `release_prep.py check` runs the same legs early; keep both. (5) Lifecycle routing row (RL 14 registration): one sentence with the order prep, `/sc:release-testing`, `/sc:release`, `/sc:post-release`. Nothing in `release.sh`, `SKILL.md` or the command changes.
- **Post-release design (PR4):** none. E2 already says to run it after the release step; RL wave 6 already prints the handoff.
- **Identity-file design:** none (file not on disk, UNVERIFIED). `release_prep.py` reads the role with the same one-line `git config -f .github/branch-roles.conf --get roles.development`; a test asserts it types no branch name.
- **Issue 1267:** add two acceptance lines: the `version_not_ready` text and the closing `next:`. **Issue 1269:** add one line: PR D (prep script, page rows); no new issue. **Issue 1270:** none.

## Reuse
- `scripts/gen_retired_install_data.py` and its `--check`: called as page lines, unchanged (page 62-63).
- `/sc:pr-submit --monitor 3` for the prep PR: unchanged, normal PR (F9). Its "main session" rule (SKILL.md:47-49) holds because prep runs in the owner's session.
- The page and `tests/docs/test_release_procedure.py`: the by-hand form of every step stays, as RL 14 requires; the page test is the pin for prep lines, so no new skill test machinery.
- `changelog_template.md` and `changelog_maintenance.md` rules (semver table, notes thresholds): used by the model, not copied.
- Script precedent: `scripts/merged_pr_log.py` with its own test folder. Output convention: the `CHECK`/`KEY value` lines of `promote.sh` and `release.sh`.
- Role read: the identity-file one-liner (RL 5). Typed-go wording rule: RL 8 and WORKER-CONTRACT.md:56-64 (as cited by RL).
- Not reused: `/sc:git commit` (starts only from a line a person typed, prep-facts), `/sc:release-split` (analysis only), `/sc:closeout`.

## Registration
Nothing at command or skill level: no command file, no protocol skill, no new routing row, no never-as-worker entry, no plugin copy, no `make sync-dev` change (RT 12 and RL 14 already own those for their own commands). To keep in step:
1. `scripts/release_prep.py` and `tests/release_prep/` (a new test folder, as `tests/merged_pr_log/` exists for its script).
2. The page Steps 1-2 and the rows of `tests/docs/test_release_procedure.py` (RL PR A); PR D must land first.
3. RT's refusal text and result template (RT PR) with their tests.
4. `CHANGELOG.md` under `## [Unreleased]`: a fourth entry beside RT, RL and PR4 (the known top-of-section conflict, PR4 7.1).
5. RL's lifecycle routing row wording; if it changes, the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and the level-table copy (project CLAUDE.md), then `cmp`.
6. `CLAUDE.md:135` and `CONTRIBUTING.md:74` (already edited by RL PR A): add the word prep.
UNVERIFIED: whether `scripts/README.md` lists scripts (it exists, not opened); whether `scripts/` is covered by the identity-file scan T1 (PR4 7 row 2 says it scans `src/superclaude/`); whether PR D needs a "Generator-Constraint Considered" body section (memory note: gate or validator files; `check` is a gate-like script).

## Deliberately left out
- A pipeline command, a wrapper skill, a mode merge (A, B, C-thin): save at most one typed line, add a second state source. Reverse: the owner reports starting the wrong phase twice in three releases after the `next:` lines exist.
- `/sc:release --prep` (runner-up D) and `/sc:release-prep` (E): reverse if an agent skips the page and runs testing first twice (the refusal catches it, but it is a sign the page is not read); D is then the cheaper of the two.
- A read-only status view: `propose`, `state`, `check` already answer per phase, and a wrong start refuses.
- Script-picked version: contradicted by the 6.1.0 precedent above.
- Editing prose files that restate the version: unpinned today. Reverse: a test that pins them.
- A prep state file, lock, `--dry-run`, hook or flag: `propose` and `check` are the read-only forms; GitHub is the state.
- The script opening the PR or writing the notes: `/sc:pr-submit` is the owner's rule; the notes are judgment.
- Moving `SOURCE_TAGS` out of RL `PREP`: kept, because a fix PR enters staging without passing prep (RL 6).

## Assumed answers
1. Does prep get a slash command? Recommend no. Flip to yes: `--prep` on `/sc:release` (RL cut 13 reversed, about 10 more files, RL 14 file-count test 3 to 5).
2. Is the script in repo `scripts/` or in the skill folder? Recommend `scripts/` (prep is repo-only; RL's skill folder test caps 3 files). Flip: the script moves under `~/.claude/skills/...` paths with the dual-surface rule and RL 14 file-count test edits.
3. Does the script pick the version? Recommend no, facts only. Flip: a rule "Breaking means major", which misses the 6.1.0 case.
4. Is `SOURCE_TAGS` checked at prep? Recommend yes. Flip: the retire list is found stale only after testing, which costs a fix PR and a rerun.
5. Is the prep PR frozen? Recommend no (F9, prep-facts). Flip: `--frozen-head` on a PR whose fixes would then need a second PR.
6. Is a pipeline command wanted later? Recommend not now; revisit on the trigger above.

## Risks and invariants
- Breaks first: an agent skips prep. Out-of-order starts all refuse and name the next step: `/sc:release-testing` before prep stops `version_not_ready` (RT D3.2 line 4); `/sc:release` before a record stops `RECORD` (RL 9); `/sc:post-release` before the tag stops (PR4 E2); `apply` mid-release stops `release_pending`. No write happens in any of them.
- Duplicated rule: the `SOURCE_TAGS` leg exists in Python (`check`) and shell (RL `PREP`). If they drift, prep passes and release stops after testing. Mitigation: one shared test case list; UNVERIFIED until both exist.
- Resume after a restart (9 Dec killed all workers): every phase resumes by rerun and a GitHub read (RT 2, RL 7); `apply` prints `already_final`; no new state file.
- Never-as-worker: no new command, so no new list entry. The version reply is the owner's; a coordinator relays the question as `[ASK-RELAY]` (RL 8) and a worker never answers it.
- Wrong-mode typo: no modes exist, so none. The nearest slip, `/sc:release 6.2.0` before testing, refuses at `RECORD`.
- Context size: each phase is its own session; the longest run stays RT's, unchanged.
- Invariant: `release_prep.py` writes only 3 files, makes no `gh` call, types no branch name, and never tags.

## UNVERIFIED
- That a Skill-tool call shares the caller's window (helper reading, codebase-context 2); the B argument does not depend on it.
- The identity-file design (not on disk); whether any issue for prep exists (C4); whether RT's result template has a `next` key.
- Script and test sizes; the six-path `git add` list is complete (golden json drift not read this run).
- That post-release opens its own docs PR (PR4 7 row 13 only, section 4 not read); that `/sc:pr-submit` pushes the prep branch itself (page line 67 relies on it).
- The placeholder pattern was tested on the template and `v6.1.0.md` only, not `v5.0.0.md` or `v6.0.0.md`.
- The "6 typed lines, 9 other acts" counts come from the designs and the page, not from a live release; heading counts are from this checkout's `CHANGELOG.md` on 11 Dec.
- `WORKER-CONTRACT.md` lines 56-64 are cited through RL 8, not opened.
