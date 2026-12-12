# Variant 3 (backend lens): release packaging

## Decision
Keep the three designed commands as three separate commands (`/sc:release-testing`, `/sc:release`, `/sc:post-release`), add exactly ONE new small command for prep, `/sc:release-prep [X.Y.Z]` (skill `sc-release-prep-protocol`, one script `prep.sh`), and build no pipeline command and no modes. The only things that pass between phases are GitHub state (a merged PR, the open parent issue, the tag) and one printed `next:` line, so every phase can be rerun cold after a restart. Reason: every boundary is an owner act (design-facts F5, F9), each phase has a different lifetime and blast radius (a 15 hour test run versus a permanent tag), and each design already re-derives its own state from GitHub; a wrapper would add a second state reader and put the permanent act in the same context window as the longest run.

## Why the other candidates lost
**A, one skill with modes (`prep`, `test`, `ship`).** The sizes do not fit one skill: release-testing's SKILL.md is capped at 110 lines and its command at 95 (RT 1), release's at 115 and 95 (RL 1 table); the ceiling is 127 and about 100. The release script has a stated invariant, "never writes a file in the checkout" (RL 3), and the page test caps the skill folder at 3 files (RL 14); prep must write five files, so prep cannot be a mode of release (RL 16 cut 13 already cut "Release-prep inside the skill"). The write-verb audit keys one row per matching line per file (RL 14, `test_worker_contract.py:2822-2825`), so merging a read-mostly test skill with a permanent-tag skill mixes audit classes in one file.

**B, `/sc:release` as a pipeline that nests release-testing.** (1) It adds a second reader of phase state next to the three that exist (RT 2 "every step reads first", RL 7 `state`), and the two can disagree after a restart. (2) Release-testing runs up to about 15 hours with up to 49 row issues and helpers in ONE orchestrating session (RT 2, RT D5.9, a guess); the typed go `go release X.Y.Z at <sha8>` lives in chat and "a bare yes, a coordinator's own summary ... does not count" (RL 8, `WORKER-CONTRACT.md:56-64`). After hours of work and a compaction, a go that survives only as a summary is exactly what the contract refuses; as a separate short session the go is always typed fresh. (3) Never-as-worker: no sentence forbids a nested call and the nested rule is written for `--unattended` only (`WORKER-CONTRACT.md:22-25`), so nothing checks it either; the wrapper would itself join the list and cost about 8 kinds of registration (F11). (4) It saves about three typed lines per release, because an owner act sits at every boundary but the last (dialogue Q7). That a Skill call shares the caller's window is the helper's reading and UNVERIFIED.

**C, separate skills per phase plus a thin pipeline, or none.** The separate skills are right and I keep them, with the gap filled: prep has no owner today (F1). A thin pipeline command loses for B's reason in smaller form: all it could add is "what is next", and a printed `next:` line from each phase does that with no new command.

**D, prep only as a page section.** Loses on data integrity: the changelog cut is not idempotent when typed by an agent (a rerun after a crash can cut twice and leave two `[X.Y.Z]` headings), the real 6.1.0 prep touched 7 files with drift (prep-facts), and nothing checks the notes file for left-over placeholders (prep-facts, "What the other pieces already check").

**E, a read-only "where is this release" view.** Cut: `/sc:release X.Y.Z --check` and `/sc:release-prep` with no argument are the views for their phases, and the other two re-read GitHub on every run. See Deliberately left out.

## One whole release, command by command
Rule for the operator: one fresh session per numbered command; after a stop or a restart, run the same command again, never replay an old `next:` line unless it carries a full 40-hex sha. `<development>`, `<staging>`, `<release>` are role words.
1. `/sc:release-prep` (no argument; read-only). Prints the newest tag, heading counts of `## [Unreleased]`, the model's proposed version with its evidence, any open prep PR, and `next: /sc:release-prep X.Y.Z`. Agent.
2. OWNER: types `/sc:release-prep 6.2.0`. The typed version is the confirmation; it lives in the command line, so a restart cannot lose it.
3. `/sc:release-prep 6.2.0` runs `prep.sh apply 6.2.0` (bump two files, cut changelog, scaffold notes, retire data), the model fills the notes, `apply` again verifies, then typed lines `git add ...`, `git commit -m "chore(release): prepare 6.2.0"` and `/sc:pr-submit --monitor 3 --head <current branch> --base <development> --title "chore(release): prepare 6.2.0" --body "..."` (a normal, not frozen, PR: F9). Stops: `next: owner: merge the prep PR, then run /sc:release-prep 6.2.0`.
4. OWNER: merges the prep PR by hand in GitHub (Merge commit button; no second approver, RL 17 Q2).
5. `/sc:release-prep 6.2.0` again. `state` prints `MERGED commit=<40hex>`; read-only; prints `next: /sc:release-testing --commit <40hex>`.
6. OWNER: decides when to promote. Running step 7 is the "promote now" (RT 2).
7. `/sc:release-testing --commit <40hex> [--team <path>]`. One question (assignees, D4.6); `promote.sh check`; bookmark; `/sc:pr-submit --monitor 3 --frozen-head` for the promotion PR. Stops `WAITING needs_approval pr=<n>`: OWNER approves or merges it by hand, then the same command again. Then up to 49 row issues, rows run, fix loop (at most 2 cycles); every fix PR also waits for OWNER approval. Ends with `record.sh build`, OWNER says go or no-go in chat, `record.sh post`, `record.sh check`.
8. OWNER: go or no-go (inside step 7). A no-go ends the run; drop commands are RT D3.6.
9. `/sc:release 6.2.0 --check` (optional, read-only: `state` and `before`, `status: checked`). New session recommended: the run is short and the go will be typed here.
10. `/sc:release 6.2.0`. Opens the release PR with `/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release> ...`; stops `REVIEW`.
11. OWNER: merges the release PR by hand.
12. `/sc:release 6.2.0`. `state` prints `MERGED`; `shape` check; go prompt. OWNER types `go release 6.2.0 at <sha8>`; `release.sh tag`, push, GitHub release; opens the merge-back PR (`--head <release> --base <development>`); stops `REVIEW`.
13. OWNER: merges the merge-back PR by hand.
14. `/sc:release 6.2.0`. `state` prints `DONE`; evidence comment; closes the parent and open row issues; prints `next: /sc:post-release v6.2.0`.
15. `/sc:post-release v6.2.0`, from a branch cut from `<development>` (SKILL:347). Agent; the owner merges its docs PR by hand.
Owner acts: 2, 4, 6, approvals inside 7, 8, 11, the typed go in 12, 13, and the docs PR of 15. After a restart at any point: rerun the command of the last numbered step; step 12 asks for the go again (RL 2, RL 8).

## Phase table
| phase | skill or mode that runs it | what stops it | what resumes it | what it hands on |
|---|---|---|---|---|
| prep | `/sc:release-prep [X.Y.Z]`, skill `sc-release-prep-protocol`, no modes (no argument = read-only propose) | wrong version (`tag_exists`, `not_above`), `stale_base`, notes still hold placeholders (`NEXT write_notes`), PR open (`next: owner: merge`) | the same command with the same version; `prep.sh state` reads git and GitHub | a merged prep PR on `<development>` and `next: /sc:release-testing --commit <40hex>` |
| test | `/sc:release-testing` (RT design, unchanged except `next:`) | `WAITING needs_approval`, assignee question, a row needing a live session, `ESCALATE` after 2 fix cycles, the go or no-go | the same command; the open parent issue holds the commit (RT 2) | the record comment; `record.sh check` prints `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` (RT D9.2) and `next: /sc:release X.Y.Z` |
| release | `/sc:release X.Y.Z [--check]` (RL design, unchanged) | `REVIEW` (two hand merges), the typed go, 8 stop codes (RL 9) | the same command; `release.sh state` (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED`, `DONE`); go asked again | the annotated tag `vX.Y.Z` and `next: /sc:post-release vX.Y.Z` (RL 18) |
| post-release | `/sc:post-release vX.Y.Z` (PR4: edited, not new) | no tag of that exact name (E2), docs PR awaiting the owner | the same command (PR4 keeps its own resume) | report and manifest under `docs/testing/vX.Y.Z/`; end of the release |

## Prep
**What it is.** A new command `/sc:release-prep [X.Y.Z]` and skill `sc-release-prep-protocol` for page Steps 1 to 2 item 6 (release-procedure.md:28-73): choose the version, bump, cut the changelog, write the notes, regenerate the retire data, open the prep PR. Never-as-worker (it writes files, pushes through pr-submit and asks the owner). Models: `sc-closeout-protocol` (scripts do the guarded writes, read first, one fixed result block) and release's `state` (RL 7).

**Size (estimates, UNVERIFIED until written).** SKILL.md at most 80 lines, command at most 70, `scripts/prep.sh` about 140 lines with 3 subcommands, no template file (the notes template `~/.claude/templates/workflow/changelog_template.md` is reused). Two skill files plus the command.

**Script (deterministic, because a rerun must converge):**
- `prep.sh propose` (read-only): `git fetch origin --tags`; refuses `release_not_merged_back` unless the release branch is an ancestor of `<development>` (page Step 2 item 1); prints the newest `v*` tag, the counts of `###` headings under `## [Unreleased]` (Breaking, New or Added, other), the three candidate versions, and any open PR titled `chore(release): prepare *` into `<development>`.
- `prep.sh apply X.Y.Z`: refuses `bad_version` (not `X.Y.Z`), `not_above` (not above the newest tag), `tag_exists` (tag on the remote), `stale_base` (the `<development>` tip is not an ancestor of HEAD), `dirty` (changes outside the five prep paths). Then four steps, each reading first and printing `already_final` or `done`: (1) version in `pyproject.toml` and `src/superclaude/__init__.py`, read back equal; (2) changelog cut: when `## [X.Y.Z]` exists it is `already_final`, when `[Unreleased]` is empty it refuses `nothing_to_cut`, else move the entries, add the UTC date and the notes link; (3) scaffold `docs/releases/vX.Y.Z.md` from the template when absent, and while any placeholder token (`X.Y.Z`, `YYYY-MM-DD`, `[SHORT DESCRIPTION]`) remains print `NEXT write_notes` and exit 1; (4) retire data: `uv run python scripts/gen_retired_install_data.py --tag ...` for every tag in `SOURCE_TAGS` plus the newest tag, then `--check`. It never runs git write verbs.
- `prep.sh state X.Y.Z` (read-only): `NOT_STARTED`, `PR_OPEN pr=<n>`, `MERGED commit=<40hex>` or `TAGGED`, from git and GitHub only, never a file. The PR is found by its fixed title and base: newest OPEN, else newest MERGED, a closed unmerged one is ignored (same rule as RT D3.3 step 2).

**Typed lines (model, not script):** choosing the class of change from the headings (page semver table, `changelog_maintenance.md` lines 163-167), writing the notes text, `git add` of exactly the five paths, `git commit`, and the `/sc:pr-submit --monitor 3` line. The model proposes; the script only counts.

**How the version is proposed and confirmed.** `propose` prints facts (counts, newest tag); the model names one version and its reason ("two Breaking headings: MAJOR, because a removed command is breaking, page line 38"); the owner confirms by typing that version as the argument of the next run. The argument is the confirmation, so no chat state is needed. A different version typed is simply a different run.

**What it reuses and does not duplicate.** It does not re-implement the gate `promote.sh check` line 4 (three places agree, `[Unreleased]` empty, tag absent; RT D3.2). Prep reads back only what it wrote. One cross-phase test (in the prep PR) runs `apply` on a fixture tree and feeds the result to the real line-4 test, so the two cannot drift.

## Edits to the four designs and three issues
Listed, not made. All are one or two lines.
- **Release-testing design (RT):** (a) D3.2 line 4 refusal text `version_not_ready`: add "run `/sc:release-prep X.Y.Z`, merge its PR, then pass `--commit <prep merge sha>`" (RT 3, the line already says "release-prep is not merged on `X`"). (b) The fixed result block and `templates/result.md` (RT 1, 25 lines): add one key `next:`, printed after `record.sh check`, as `next: /sc:release X.Y.Z` on `RECORD ok` and `next: owner: <what>` otherwise. (c) HANDOFF item 5 (RT 9 end): after "Release-prep ... runs on development BEFORE testing" add "(`/sc:release-prep`)". Nothing else: no wrapper, no nested call, section 12 registration unchanged.
- **Release design (RL):** (a) Section 16 cut 13: add "Prep is `/sc:release-prep`, an ordinary PR through pr-submit" so the cut names its home. (b) Section 14 page text, Step 2: point at `/sc:release-prep X.Y.Z` and keep the by-hand lines (the page stays usable without a skill). (c) Section 14 registration: its HOW-WE-WORK row and the prep row are adjacent, so land in the order testing, release, prep (conflict list as PR4 7.1). (d) Section 6 `PREP` leg 3 (`SOURCE_TAGS` names the newest remote tag) stays; it is the independent check of what prep wrote. Nothing in the command grammar, script, states or handoff changes.
- **Post-release design (PR4):** none. It already reads only the tag (PR4 0, 7).
- **Identity-file design:** (a) HANDOFF item 4 (cited in RT 11 and RL 5, file not on disk, UNVERIFIED): add `release-prep` to the skills that open with the one read of a role (`development` only). (b) Its test T1 scan list needs no change if `prep.sh` types no role name (PR4 7 row 2 describes the scan).
- **Issue 1267 (release-testing):** add to its acceptance list: the `version_not_ready` refusal names `/sc:release-prep`, and the result block has a `next:` key.
- **Issue 1269 (release):** one line: prep is the separate `/sc:release-prep`, release never edits files (invariant of RL 3). No scope change.
- **Issue 1270 (post-release):** none.
- **New issue (not made):** one feature issue for `/sc:release-prep` in the `/sc:issue --create` template; a one-term search of open and closed issues found none (UNVERIFIED that no other title covers it).

## Reuse
- `sc-closeout-protocol`: structure (STOP table, Will Not Do, fixed result block printed last, command at most 100 lines, scripts do guarded writes and read first).
- Release's `state` word idea (RL 7) and RT's rule "a closed unmerged PR is ignored" (D3.3 step 2) for prep's PR lookup; release's `already_final` convention for every `apply` step.
- `/sc:pr-submit --monitor 3` unchanged for the prep PR (page line 67); `--frozen-head` is NOT used for prep (F9, prep-facts).
- `scripts/gen_retired_install_data.py` (exists; `--tag`, `--check`), the semver table of `src/superclaude/rules/core/changelog_maintenance.md`, and the 351-line notes template. Nothing existing bumps a version or cuts a changelog (prep-facts, "What already exists"), so those two are new script lines.
- `promote.sh check` line 4 as the single gate for "prep is merged"; `record.sh check` as the single contract release reads (RL 5); the tag as the single input of post-release.
- Not reused: `/sc:git commit` (starts only from a line a person typed, prep-facts), `/sc:release-split` (planning only).

## Registration
One new command and skill costs the closeout list (codebase-context section 4; F11). Anything not opened in this run is UNVERIFIED.
1. `src/superclaude/commands/release-prep.md` (frontmatter, at most 100 lines, `## Activation` naming `Skill sc:release-prep-protocol`; lint "Bidirectional Command <-> Skill Links", Makefile:361-372) and `src/superclaude/skills/sc-release-prep-protocol/` (folder must be `sc-<name>-protocol`). No `src/superclaude/` path inside them (repo CLAUDE.md); name `~/.claude/skills/...` and the project `.claude/` copy.
2. `src/superclaude/core/HOW-WE-WORK.md`: one row, written as the order "prep, testing, release, post-release", so this row, not a pipeline command, tells the owner what comes next; then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and the level-table copy in `src/superclaude/core/CLAUDE.md`.
3. Never-as-worker: `WORKER-CONTRACT.md:24`, its mirror `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982`, tuple `tests/skills/test_worker_contract.py:978`.
4. Test lists: `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py:26-28`, `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py:37`.
5. New tests: `tests/commands/test_release_prep_command.py`, `tests/skills/test_release_prep_protocol.py` (stub `gh` per refusal token, `apply` twice gives `already_final`, notes placeholder gate), plus the one cross-phase test of the Prep section. Write-verb audit rows for `prep.sh` and the typed `git add`, `git commit` and pr-submit lines (count UNVERIFIED; RL 14 guessed 12 to 28 for a bigger script).
6. `docs/user-guide/commands.md` section, `CHANGELOG.md` under `## [Unreleased]`, `make sync-dev` then `make verify-sync`; never stage `.claude/`.
7. Plugin mirror: none (release, post-release, issue and pr-submit have none, RL 14); UNVERIFIED that prep needs none.
8. Page `docs/developer-guide/release-procedure.md` Step 2 pointer and its test rows: part of release's PR A, not new work.

## Deliberately left out
- **A pipeline command or a thin "router".** Saves about three typed lines (dialogue Q7). Reverses if, after `next:` lines exist, the owner says three times that they lost the thread; then add a read-only `/sc:release status X.Y.Z` that only prints the four `state` words, still no nesting.
- **Modes of one skill.** Sizes and the "never writes a file" invariant of release (RL 3) forbid it. Reverses if the closed caps are lifted.
- **A status command or a state file.** A file would be a second source of truth (RL 7 says the same). Each phase's own read is the view.
- **Editing the drift files of the 6.1.0 prep** (`CLAUDE.md` version headings, `docs/getting-started/upgrading.md`, `tests/observe/golden_release1_surface.json`, prep-facts). Not in the brief and unpinned today; reverses when a test pins them, then `apply` gets a fifth step.
- **A prep lock for two sessions.** The fixed PR title and the convergent `apply` make a second run a no-op; add a lock on the first real duplicate PR.
- **Prep auto-merging or approving its PR.** Agents never approve or use `--admin` (F9); the owner merges.
- **`--frozen-head` for the prep PR.** Prep's PR may take fixes from reviewers (prep-facts, "Order the owner gave").
- **`--unattended`, `--dry-run`, `--yes`.** Never-as-worker commands get no `--unattended` (F10); the no-argument run is the dry run.
- **Grading the quality of the notes text.** The script only refuses left-over placeholders; reverses if a bad notes file ships.
- **A temporary checkout made by `prep.sh`.** The session already runs in an Orca-made worktree (repo rule); `stale_base` refuses otherwise. Reverses if owners start prep from the main checkout.

## Assumed answers
Recommendation first, then what flipping does.
1. **Packaging: separate commands plus one new prep command.** Flip to a pipeline: add a command that calls the other three through the Skill tool; every closed design gains a nested-call section, and the long run and the typed go share one window.
2. **Prep is its own skill with one script, not a page section.** Flip to page-only: save about 8 registrations, accept the double-cut risk and unchecked placeholders; prep stays by hand.
3. **The version typed as the argument is the owner's confirmation.** Flip to a chat yes or no: one more question, and a restart loses the answer.
4. **Prep is never-as-worker.** Flip to allowed: needs an `--unattended` mode, and WC-9 turns off its push and PR.
5. **Notes with left-over placeholders block the commit.** Flip to a warning: a template with `X.Y.Z` can reach the GitHub release body (the notes file is the body, page line 57).
6. **A fresh session per phase.** Flip to one session: cheaper to start, but the compaction risk to the typed go and the 15 hour run apply (Risks).
7. **The prep PR is found by its fixed title.** Flip to a branch-name rule: needs a typed branch name, which the role-word rule discourages, and Orca names branches itself.
8. **`record.sh check` prints `next:`; no one else chains.** Flip: nothing changes in RL, which reads only `commit`, `version`, `parent` (RL 5).

## Risks and invariants
**Invariants.** (1) State lives only in git and GitHub; the only handoff text is a `next:` line, and every command that follows a `next:` re-reads state first. (2) The only code that creates a tag is `release.sh tag`; prep and testing never type `git tag`. (3) The permanent act and its go sit in a short session. (4) A phase's output is checked by the next phase's own gate, not by a copy of it (`promote.sh check` line 4, `record.sh check`, `release.sh before`, exact tag lookup).

**What breaks first.** Development keeps moving while the prep PR waits for the owner (6.0.0 waited about 10 hours for one approval, per RL 3, UNVERIFIED here). A daily PR then adds entries under `[Unreleased]` or conflicts on `CHANGELOG.md`. It fails closed: `promote.sh check` refuses `version_not_ready` (RT D3.2 line 4). Cure: close the old prep PR, start a fresh branch from the new tip, run `/sc:release-prep X.Y.Z`; `apply` converges to the same files, so nothing is lost and nothing doubles.

**Resume after a restart (a restart killed all workers on 9 Dec, brief 5).** Prep: `state` plus `apply` re-run. Testing: the open parent issue holds the commit and a rerun reads first (RT 2). Release: `state` word; the go is asked again (RL 2, cut 2). Post-release: its own rerun. The restart cannot lose a confirmation because none lives in chat except the typed go, which is deliberately re-asked.

**Writes twice or tags the wrong commit.** Duplicate prep PR: found by title before any open. Duplicate cut or notes: `already_final`. Wrong sha typed into `--commit`: refused unless it is on `<development>`, ready (line 4) and new (RT D3.2 lines 2 to 4); a later valid commit is still the owner's choice. Tag on a wrong merge: `shape` and `--go` pin it (RL 4). Prep's `next:` line carries a full 40-hex sha so a replay is pinned; lines without one are never replayed.

**Never-as-worker.** Prep, testing and release are all on the list; none calls another, so the unchecked nested rule (`WORKER-CONTRACT.md:22-25`) is never needed. The only nested calls are the existing ones to `/sc:pr-submit` (`/sc:pr-submit` itself must run in the main session, pr-submit SKILL.md:47-49).

**A wrong-mode typo.** There are no modes. The wrong-order typos fail closed before any write: `/sc:release X` before testing prints `RECORD refuse why=none` (RL 6 row 2, `before` runs before `open`); `/sc:release-testing` before prep merged refuses `version_not_ready`; prep for an existing tag refuses `tag_exists`. A bad version string prints usage only.

**Context size of a long run.** Release-testing is the only long run (about 7 h agent plus 7 h live, up to about 15 h, RT D5.9 guess). Isolated, it carries its own SKILL.md (110 lines) and refs; nested, it would also carry prep, release and the evidence of 49 rows at the moment the permanent act is decided. Rows run in its single session by design (RT D5.7); that cost is already in the closed design and this variant adds nothing to it.

## UNVERIFIED
- That a Skill-tool call runs in the caller's window (helper's reading, codebase-context section 2); this variant does not depend on it, variant B would.
- The identity-file design (`release-identity-file/.dev/designs/20261210-identity-file/design.md`) is not on disk; its HANDOFF text is read only through RT 11 and RL 5.
- Nothing in the three phases exists as code (F7): `promote.sh`, `record.sh`, `release.sh`, `prep.sh` sizes, refusal tokens and the 12 to 28 audit rows are design text or my estimates.
- `prep.sh` details not run: parsing `SOURCE_TAGS` from `src/superclaude/cli/install_retired_data.py`; `gh pr list` lookup by fixed title (search qualifiers); that `uv run` of the generator works inside a skill session; that a repo pre-commit hook does not rewrite files on `git commit`.
- That an Orca-made worktree started from the `<development>` tip satisfies `stale_base`; I did not run `orca worktree create`.
- That prep needs no plugin mirror, and the exact set of test edits for a new never-as-worker command beyond the closeout reference case.
- That `/sc:pr-submit --monitor 3 --head <current branch> ...` without `--frozen-head` works for the prep PR; read only in page line 67 and prep-facts.
- That no existing issue covers prep: one search term used, 11 Dec.
- Timing (7 h, 7 h, 15 h, 10 h approval wait) is quoted from the designs and is not measured.
- Whether the cross-phase test can use the real `promote.sh` line 4 before `promote.sh` is built; until then it uses a copy of the three conditions from RT D3.2.
