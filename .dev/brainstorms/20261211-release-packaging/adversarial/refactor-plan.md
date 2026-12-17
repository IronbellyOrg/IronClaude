# Refactoring Plan: Merge into Base (Variant A)

## Overview
- Base: Variant A (opus:architect), `variant-1-opus-architect.md` (120 lines, 12 sections)
- Incorporating strengths from: Variant B (sonnet:analyzer), Variant C (haiku:backend), the Round 1 and Round 2 debate (`debate/`), and the invariant probe (`invariant-probe.md`)
- Planned changes: 16 (RP-1 to RP-16)
- Risk level: Medium overall. The base wins on writing quality but loses its central position (a new `/sc:release-prep` command with a skill): all three advocates ended on "no new command; page Steps 1 and 2 plus a read-only repo script" after counting cost (debate, R2-A "Still disputed" 1, R2-B 1, R2-C "Where the three variants now agree"). So 8 of the 12 sections of the base are rewritten around that position, keeping A's structure, legend and evidence style. The merge is a rewrite of content on A's skeleton, not an edit of a few lines.
- Target output: `merged-requirements.md` in the brainstorm folder: a requirements spec for the next step (`/sc:design`), same 12 headings as the variants, plus a `## Decisions and requirements` list (R-1, R-2, ...) that the design can cite, plus `## How this was merged` (3 lines, pointing at the adversarial folder).

## The converged position (what every rewritten section must say)
1. Four phases. TEST, RELEASE and POST-RELEASE stay the three closed commands (`/sc:release-testing`, `/sc:release X.Y.Z [--check]`, `/sc:post-release vX.Y.Z`). No pipeline command, no modes of one skill, no thin router, no status view. The chain is the `next:` line each phase prints, one sentence in the routing row that the release design already adds, and the lines of `CLAUDE.md` (line 135) and `CONTRIBUTING.md` (line 74) that the release design's PR A already edits.
2. PREP gets no command and no skill. It is Step 1 and Step 2 of `docs/developer-guide/release-procedure.md` as the release design's PR A rewrites them (today Step 2 holds nine items; items 1 to 6 are prep, items 7 to 9 open and merge the release PR, so today's wording must not be "Steps 1 and 2": INV-008), plus one new read-only script `scripts/release_prep.py`.
3. The script: Python 3.10 standard library only (no `tomllib`; read the version lines by pattern), run as `uv run --no-project python scripts/release_prep.py <subcommand>` (ran on a fresh worktree: 0.09 s, no `.venv` made), tests in `tests/release_prep/` with stub git and stub `gh` (precedent: `scripts/merged_pr_log.py` and `tests/merged_pr_log/`, both exist), about 110 to 130 lines (UNVERIFIED, nothing built). It writes nothing. Every `gh` call is read-only and names `--repo` taken from the `origin` URL. It reads the development role with the one-line `git config -f .github/branch-roles.conf --get roles.development` and types no branch name.
4. Subcommands. `propose`: current version, newest release tag, counts of `### Breaking` and `### New` headings under `## [Unreleased]` with up to 20 heading lines as evidence, three candidate versions (patch, minor, major) and NO pick; refusals `not_merged_back`, `dirty`, `not_from_development`, `release_pending`, `no_entries`, `open_prep_pr`; on a dirty tree whose version already differs from the newest tag it prints `PREP_IN_PROGRESS version=X` and the `check` line instead of refusing (INV-001). `check X.Y.Z [--base <ref>] [--pr <n> | --merged]`: legs named below.
5. `check` legs: X is `N.N.N` and above the newest release tag by numeric sort (INV-005); `pyproject.toml` and `src/superclaude/__init__.py` both equal X and the newest changelog section is `[X.Y.Z]` (INV-012: the "three places" of the release-testing check); `## [Unreleased]` empty; exactly one `## [X.Y.Z]` heading and its section is not empty (INV-007); with `--base`, every line under `[Unreleased]` at the base is found under `[X.Y.Z]` now, ignoring the notes link line (the "no entry lost" leg; 60 percent, assumed answer A7); tag `vX.Y.Z` absent, where a failed or empty tag listing is a stop and not "absent" (INV-011); `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds the newest tag; `docs/releases/vX.Y.Z.md` exists and holds no template token (`X.Y.Z`, `YYYY-MM-DD`, bracketed capitals), printing the matching lines so a legitimate `X.Y.Z` in prose is easy to clear. Tags come only from names matching `^v[0-9]+\.[0-9]+\.[0-9]+$` (the list also holds `archive/pr-682-...`, `archive/pr-684-...` and `v3.9`, and peeled `^{}` lines: INV-014, checked), sorted by numbers so `v6.10.0` beats `v6.9.0`.
6. After the owner merges the prep PR: `check X.Y.Z --pr <n>` (primary; `--merged` finds the PR by the exact title `chore(release): prepare X.Y.Z` and refuses when more than one merged PR matches, INV-015) runs every leg against the tree of the merge commit (`git show <sha>:<path>`, INV-016) and prints the sha only on a pass. The sha is always passed on: `/sc:release-testing --commit <sha>`. Reason: the default is the development tip, and the release-testing check refuses a tip whose `## [Unreleased]` holds newer entries (design lines 71 to 73), so the prep sha cannot be printed before the merge (R2-A item 5) and must be read after it.
7. Every script call ends with one fixed line: `RELEASE_PREP <WORD> version=X.Y.Z [pr=<n>] [commit=<40hex>] next: <exact line>`, words `PROPOSED`, `CHECKED_OK`, `CHECK_FAILED <leg>`, `REFUSED <token>`, `PREP_IN_PROGRESS`, `PREP_MERGED` (S-003, INV-023; 65 percent, assumed answer A6).
8. The model makes the edits: two one-line version edits, one inserted changelog heading plus a notes link line (the entries stay where they are: `## [Unreleased]` is `CHANGELOG.md` line 5, `## [6.1.0]` is line 146), the notes file from `~/.claude/templates/workflow/changelog_template.md` (short for a patch), the two retire-data generator lines as the page types them, `git add` of the five paths, `git commit -m "chore(release): prepare X.Y.Z"` (`/sc:git commit` cannot be called from a skill), then `check`, then `/sc:pr-submit --monitor 3` (normal, not frozen).
9. The version is never chosen by a heading rule (`CHANGELOG.md` line 150 is a `### Breaking:` heading inside 6.1.0, which shipped as a minor bump from 6.0.0). The model names one version with its reason; the owner states it in the launch prompt; it is the argument of every later call, so a restart loses nothing.
10. Safety nets: RL's `PREP` leg stays (tag absent, `[Unreleased]` empty, `SOURCE_TAGS` names the newest tag) and gains a leg for the notes placeholder text (RP-14); the release-testing check line 4 stays unchanged. The early `check` is advisory and saves a test round; it is not the only gate (INV-020).

## Planned Changes

### Change RP-1: Decision section (from Variant B placement, with A's one-line-reason style)
- **Source**: Variant B "Decision" and "Prep"; debate R2-A, R2-B, R2-C "Smallest design"
- **Target**: Base "Decision" (replace)
- **Rationale**: X-001 (B 60, A 55, C 60), X-002 (A 65), C-003 (B 75). Keep A's sentence form: packaging, prep placement, one reason.
- **Integration point**: new text states the converged position items 1 to 3 above in one paragraph; reason: owner cost is equal in every packaging (counted: 8 slash lines with a command, 6 slash plus 1 launch prompt without), a command costs about 10 touch points against about 4, and an early check closes the real gap.
- **Risk**: Medium, this is the central claim.

### Change RP-2: Why the other candidates lost (from A, B, C)
- **Source**: A "Why the other candidates lost" (keep A, B, C-with-thin-pipeline paragraphs), B "Why the other candidates lost" (owner count, `/sc:issue` modes), debate R2-A item 3 and R2-B New evidence 5
- **Target**: Base section 2 (restructure)
- **Rationale**: all three variants agree on A, B, C-thin (C-001, 95 percent). The prep candidates change: add "prep as its own command and skill" (lost on cost: about 10 touch points, `WORKER-CONTRACT.md` line 24 makes it never-as-worker and so not dispatchable by a coordinator, so a launch prompt starts prep either way) with the upgrade path (a thin `/sc:worktrees`-style command, about 7 touch points; `src/superclaude/commands/worktrees.md` is 93 lines, no skill, and runs `scripts/worktree_cleanup.py`); keep "prep inside `/sc:release`" lost on RL cut 13; "prep inside release-testing" lost on the order (HANDOFF item 5); "read-only status view" lost; "page only, no script" lost because the retire list and notes placeholders are first checked after a test round.
- **Integration point**: replace A's "Added: prep as a page section only" paragraph; add one counted sentence: the owner types 6 slash lines and does 9 other acts per clean release (RT 2, RL 2 and 8, PR4 E2), so packaging saves at most one.
- **Risk**: Low.

### Change RP-3: One whole release, command by command (rewrite prep steps; keep A's step 1)
- **Source**: A walk-through (step 1 keep), B walk-through, C walk-through
- **Target**: Base section 3 (restructure)
- **Rationale**: A-001 QUALIFY (all), A-005 REJECT (needs the pin), U-009 (explicit worktree step), U-011.
- **Integration point**: 14 numbered steps for release 6.2.0: (1) owner or coordinator makes the prep worktree from the development tip with an agent and a launch prompt that names the version and Step 2 (`orca worktree create --name <name> --base-branch origin/<development> --agent claude --prompt "..."`); (2) agent `propose`, model names the version with reason, owner confirms by having stated it in the prompt; (3) edits, retire generator, `check`, commit, `/sc:pr-submit --monitor 3` (stop: the owner merges); (4) OWNER merges by hand; (5) `check 6.2.0 --pr <n>` prints `PREP_MERGED commit=<sha>`; (6) `/sc:release-testing --commit <sha>` and the rest as in A's steps 5 to 12 (promotion PR stop, assignee question, record, go or no-go, `next: /sc:release 6.2.0`), `/sc:release 6.2.0` three times, `/sc:post-release v6.2.0`. Add one operating line from C: one fresh session per phase command; after a stop or restart run the same command; a `next:` line is a hint, never replayed from memory.
- **Risk**: Medium.

### Change RP-4: Phase table
- **Source**: A table, B table
- **Target**: Base section 4 (replace the prep row)
- **Rationale**: X-001. Prep row: "page Steps 1 and 2 (as rewritten by RL PR A) plus `scripts/release_prep.py`; no command" | stops: the version in the launch prompt, a refusal token, the owner's hand merge of the prep PR | resumes: same page step; `propose` prints `PREP_IN_PROGRESS`; `check` reads state from the tree, the PR and the tags | hands on: the merged prep commit sha and `next: /sc:release-testing --commit <sha>`. Other three rows as in A; test row gains `next: /sc:release X.Y.Z` and the `--commit` hint in its refusal.
- **Risk**: Low.

### Change RP-5: Prep section (from Variant B script with A read-only scope, C legs and pin)
- **Source**: B "Prep" (location, language, `check` legs, 6.1.0 evidence), A "Prep" (read-only, `propose` shape), C "Prep" (`state`-like read, idempotent legs, `already_final`), debate R2 "Smallest design" x3, probe fixes INV-001, 004, 005, 007, 011, 012, 014, 015, 016, 022
- **Target**: Base section 5 (replace)
- **Rationale**: C-002 (A 65), C-004 (B 85), C-005 (A and C 70), C-006 (A 60), X-003 (B 85), U-001, U-003, U-004, U-007.
- **Integration point**: write the converged position items 3 to 9 above as requirements: script, subcommands, legs, the pin, the fixed last line, the model's edits, how the version is proposed and confirmed. Keep A's "Typed lines" paragraph, A's note that `/sc:git commit` cannot be called from a skill, and its "no state file" rule. Include `release_pending` exits (finish that release, or a revert PR, then rerun) from INV-004. Drop A's heading rule, A's drift scan, A's 6 named stop codes (they become refusal tokens inside the script), A's `WARN level_below_proposed`.
- **Risk**: Medium (script size and the `gh` calls are UNVERIFIED because nothing is built).

### Change RP-6: Edits to the four designs and three issues
- **Source**: A "Edits", B "Edits", C "Edits"; debate R2 agreements
- **Target**: Base section 6 (replace)
- **Rationale**: A-006 (accept with edits), INV-008, INV-019, INV-020.
- **Integration point**: Release-testing design: (1) D3.2 line 4 and `refs/promote.md`: the `version_not_ready` refusal text becomes the text of R2-C New evidence 3 (entries case, tag case, file-disagreement case; names page Step 2, `check` and `--commit <sha>`; the current words "release-prep is not merged on X" are false when prep is merged and development moved); (2) `templates/result.md` and Wave 4: add `next:` (`/sc:release X.Y.Z` after `RECORD ok`, otherwise `none`), plus the key-set test of section 13 (UNVERIFIED whether the template has the key); (3) HANDOFF item 5: "Release-prep ... (page Step 2 and `scripts/release_prep.py`)". Release design: (1) section 1 "does not prepare the release" and cut 13: "prep is page Steps 1 and 2 and a read-only script, not part of this skill"; (2) section 6 `PREP` row and stop `PREP` text: add the notes placeholder leg and name page Step 2 as the fix (RP-14); (3) section 14 page text: Step 2 is prep only and ends "Prep stops here: merge the PR, then run the next: line" with a page-test row (RP-13), and the script lines each get a `_REQUIRED_COMMANDS` row; (4) "Three PRs": add PR D (script, tests) that lands before PR A; (5) lifecycle routing row: one sentence with the order prep, `/sc:release-testing`, `/sc:release`, `/sc:post-release`; byte copy and level-table copy. Post-release design: none (E2 already stops on a missing tag; section 7.1 conflict table gains no row because no new routing row is added by prep). Identity-file design: none expected; the script reads the one role itself; UNVERIFIED whether the `scripts/` folder is inside its type-a-branch-name scan (it scans `src/superclaude/`, PR4 section 7 row 2). Issue 1267: two acceptance lines (the refusal names page Step 2, `check` and `--commit`; the result block ends `next:`) and the out-of-scope bullet "Version bump, changelog, tag and publish" changed to name prep as page plus script. Issue 1269: one line (prep is page Steps 1 and 2 plus the script, PR D lands before PR A; `PREP` gains the notes leg). Issue 1270: none. New: one feature issue for the prep script, page rows and tests (not filed here; a `/sc:issue --create` job).
- **Risk**: Low to Medium (all are text edits to closed designs; three of them touch the same routing and CHANGELOG lines as pieces 2 to 4).

### Change RP-7: Reuse
- **Source**: A "Reuse", B "Reuse", C "Reuse"
- **Target**: Base section 7 (edit)
- **Integration point**: remove "closeout shape for prep" and the `sc-sweep-protocol` leanness line for prep (no skill is built); add `scripts/merged_pr_log.py` with `tests/merged_pr_log/` and `scripts/gen_retired_install_data.py` as script precedents, `src/superclaude/commands/worktrees.md` as the thin-command precedent (upgrade path only), `gh pr view <n> --json mergeCommit` (ran on PR 1306: `9163005a0`), the release page's by-hand lines as the single source for the typed prep lines, `promote.sh check` line 4 token names, `changelog_maintenance.md` semver table (read by the model, not copied); keep the identity read and `/sc:pr-submit --monitor 3`.
- **Risk**: Low.

### Change RP-8: Registration
- **Source**: A "Registration" (structure), B "Registration" (items for a script), debate R2-A item 3 and R2-B 6
- **Target**: Base section 8 (replace)
- **Integration point**: nothing at command or skill level (no command file, protocol skill, never-as-worker entry, plugin copy, `_OTHER_COMMANDS` or `_POST_REFRESH_ADDITIONS` entry). Kept in step: `scripts/release_prep.py` and `tests/release_prep/` (one test per refusal token and per `check` leg, stub git and stub `gh`, a Python 3.10 import test); the page and `tests/docs/test_release_procedure.py` rows (RL PR A); `CHANGELOG.md` under `## [Unreleased]` (a fourth entry beside pieces 2 to 4, same top-of-section conflict as PR4 section 7.1); the routing row sentence with its byte copy and level-table copy and `cmp`; `CLAUDE.md` line 135 and `CONTRIBUTING.md` line 74; the release-testing refusal text and result-template test. UNVERIFIED: whether a "## Generator-Constraint Considered" PR body section is needed (the memory note says PRs touching a gate or validator file need one; `check` is gate-like), whether `scripts/README.md` should list it (it lists no helper today), the identity scan scope, and the write-verb audit (it scans skills, commands and agents, so a repo script is outside it; not checked).
- **Risk**: Low.

### Change RP-9: Deliberately left out
- **Source**: A, B, C lists
- **Target**: Base section 9 (merge lists)
- **Integration point**: keep A's cuts that stay true (pipeline or `run` command, status view, chain test file, shared "release is ready" predicate, moving the page to skill-first text, state file, prep lock, `--dry-run` or `--unattended`); add: a prep command and skill (reverse: an agent skips the page twice; then a thin `/sc:worktrees`-style command around the same script, about 7 touch points), a writing `apply` (reverse: a wrong version place reaches the owner twice), a prep `state` subcommand and a fixed-title PR search (replaced by `--pr <n>`), a heading rule for the version, the drift scan and the drift sentence (reverse: a test pins the files that restate the version; today `docs/getting-started/upgrading.md` line 8 names `v6.1.0` and `tests/observe/golden_release1_surface.json` has 5 hits, `CLAUDE.md` has 0), the four-row page table (replaced by the routing sentence), the retire-list leg in release-testing line 4 (RL keeps it), a cross-phase test against the real line-4 code (fixture test now; real test when `promote.sh` exists).
- **Risk**: Low.

### Change RP-10: Assumed answers
- **Source**: A (9), B (6), C (8), debate "Still disputed"
- **Target**: Base section 10 (replace)
- **Integration point**: recommendation first, then what flipping does: A1 packaging separate (flip: pipeline; every closed design gains a nested-call section); A2 no prep command (flip: thin command, about 7 touch points, or A's skill, about 10); A3 script writes nothing (flip: `apply`, a convergence proof and 3 to 5 more write verbs to test); A4 the owner states the version in the launch prompt and it is the script argument (flip: a chat question; a restart loses it); A5 always pass `--commit <sha>` (flip: only after a refusal; saves one lookup, risks testing a different tip); A6 one fixed last line per call (flip: free text; no fixed stop vocabulary for a cold session); A7 the "no entry lost" leg (flip: drop it; saves about 10 lines); A8 drift files left out (flip: one page sentence naming `upgrading.md` and the golden json, which goes stale); A9 prep PR not frozen (flip: frozen head; no review fixes possible); A10 prep not dispatched as a worker, a launch prompt starts it; A11 one new feature issue for the script; A12 landing order: script PR (D) before the page PR (A), refusal text and result template with their own PR; A13 the early check stays advisory, RL `PREP` is the backstop.
- **Risk**: Low.

### Change RP-11: Risks and invariants
- **Source**: A, B, C "Risks", probe table
- **Target**: Base section 11 (extend)
- **Integration point**: keep A's invariants (only `release.sh` merges into release and tags; only `promote.sh` merges into staging; every PR goes through `/sc:pr-submit --monitor 3`; agents never use `--admin`; no branch name typed). Replace "prep.sh writes nothing" with the script's invariant: writes nothing, reads only. Add C's failure case: development moves while the prep PR waits (6.0.0 waited about 10 hours for one approval, per RL, UNVERIFIED here); it fails closed at `version_not_ready`; cure: close the old prep PR, cut a fresh branch from the new tip, rerun the same steps (the edits are small and the script is read-only so nothing is lost or doubled); add `PREP_IN_PROGRESS` for a restart after the first edit; add A-002 (a `next:` line is a hint) and the 9 Dec restart note; add two prep PRs for one version (INV-015: `--pr <n>`, ambiguity refuses); add the skipped-check case (RP-14); add the page-not-found case (agent session with only the routing guide: today the guide has no release row; the routing sentence, `CLAUDE.md` line 135 and the refusal text are the nets).
- **Risk**: Medium.

### Change RP-12: UNVERIFIED
- **Source**: A, B, C, probe, scoring passes
- **Target**: Base section 12 (merge)
- **Integration point**: one deduplicated list: Skill call shares the caller's window (not used by the decision); identity-file design not on disk (its HANDOFF read only through RT section 11 and RL section 5); script size and the `gh` calls (`--pr`, `--merged` by title, tag listing) are design claims, nothing built; the pr-submit head binding for an Orca-made branch; whether Orca can name a prep worktree with no issue number; the release-testing result template key; plugin mirror and `scripts/README.md`; the generator-constraint section; no issue for prep was searched beyond issues 1267 to 1270 and 1276; timing figures (7, 7 and 15 hours, 10 hours of approval wait) are quoted from the designs; two cites shared by all three variants are loose (`sc-post-release-protocol` SKILL line 347 is the generic branch rule; the page's Step 6 at line 192 carries the "branch cut from development" text).
- **Risk**: Low.

### Change RP-13: Resolve invariant INV-008 (HIGH): the prep stop line
- **Source**: invariant probe INV-008; release design section 14 ("Step 2 becomes 'prepare the release in DEVELOPMENT'"); page lines 40 to 102
- **Target**: Prep section and RL edits (insert)
- **Rationale**: today's Step 2 has nine items; items 7 to 9 open and merge the release PR. An agent told "prep is Steps 1 and 2" could go from the prep merge to the release PR with no testing. The base's wording "Step 2 items 1 to 6" is the safe one until PR A rewrites the page.
- **Integration point**: every mention of the prep stop line says "Step 1 and Step 2 items 1 to 6 today, and Step 1 and Step 2 as rewritten by the release design's PR A"; the rewritten Step 2 ends with the sentence "Prep stops here: merge the PR, then run the next: line", pinned by one page-test row; the script's last line after a merge never names `/sc:release`, only `/sc:release-testing --commit <sha>`.
- **Risk**: Low. Resolved by the orchestrator, not re-debated.

### Change RP-14: Resolve invariant INV-020 (HIGH): the early check is advisory
- **Source**: invariant probe INV-020 and its fix line; release design `PREP` row (line 148) and section 16 (line 238, "Release keeps both PREP legs"); prep-facts ("Nothing checks the notes file for left-over template placeholders")
- **Target**: Release-design edits and Risks (insert)
- **Rationale**: if the model skips `check`, a stale `SOURCE_TAGS` is caught only by RL `PREP` after the test round, and placeholder notes can reach `gh release create --notes-file`. The probe's fix moves a leg into release-testing line 4; this plan chooses the smaller one: add the notes placeholder leg to RL `PREP` (one read of `docs/releases/vX.Y.Z.md` at the commit), keep `SOURCE_TAGS` there, leave release-testing line 4 unchanged (its design says release keeps the retire-list check). Both stops come before any permanent act (the merge and the tag).
- **Integration point**: RL edit (2) of RP-6; Risks say plainly that a skipped `check` costs a test round, not a wrong tag, and that the page makes `check` one of its fenced lines, pinned by the page test.
- **Risk**: Low. Resolved by the orchestrator, not re-debated.

### Change RP-15: Counts and the owner's cost (from Variant B, U-002)
- **Source**: B "Why the other candidates lost" (count), R2-A item 1, R2-B 3, R2-C 6
- **Target**: Section 2 and the Decision (insert)
- **Integration point**: state the counts: with the converged design the owner types `/sc:release-testing` once, `/sc:release 6.2.0` three times, `/sc:post-release v6.2.0` once, plus the launch prompt that names the version and prep; the hand merges are the prep PR, the promotion PR, the release PR, the merge-back PR (and the post-release docs PR), plus fix PRs; the typed go and the go or no-go. A pipeline would not remove any of these.
- **Risk**: Low.

### Change RP-16: Unresolved points and carried findings (S-001, S-003, C-010, MEDIUM invariants)
- **Source**: debate transcript "Convergence Assessment", probe summary
- **Target**: new `## Decisions and requirements` and `## Open points` sections
- **Integration point**: S-001 merged as in RP-3; S-003 taken as RP-5 item 7 with its flip; C-010 taken as one new feature issue (RP-6). A requirements list R-1 to R-n for `/sc:design`, each a sentence a design can cite: packaging; no command; script scope; legs; pin; fixed line; version rule; RT refusal text; result block key; RL `PREP` leg; page Step 2 wording; routing sentence; registration; landing order; assumed answers. Carry the seven MEDIUM probe findings (INV-001, 004, 005, 007, 014, 015, 016) as script requirements with their fix lines, and the LOW findings (INV-009, 010, 011, 012, 018, 019, 023) as notes for the design.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-002 / X-002 | C's `prep.sh apply` writes versions, changelog, notes scaffold and runs the generator; B's `apply` writes 3 files | B and C both dropped it in Round 2; the cut is one inserted heading line, `check` catches a slip before the commit (R2-A item 3, R2-B 4, R2-C 4) |
| C-003 | C's shell script inside a skill folder | no skill is built; repo `scripts/` Python has two precedents (B R2 New evidence 4) |
| X-001 | C's `/sc:release-prep` command and skill (80 and 70 lines, 8 touch points) and A's own (75 and 70) | about 10 touch points against about 4; a never-as-worker command is not dispatchable by a coordinator either (`WORKER-CONTRACT.md` line 24); upgrade trigger recorded |
| U-001 (part) | C's prep `state` subcommand and a fixed-title search | `--pr <n>` pins by an immutable number; the title search was tested by C and returned `[]` for an unquoted phrase (R2-C response 2) |
| C-008 | A's four-row page table with a page-test row | A dropped it in R2; one routing sentence needs no extra page-test row |
| C-007 | A's drift list and page sentence | `propose` scan returned 54 files of honest mentions (R2-A response 2); two live drift files, unpinned; reverse trigger recorded |
| C-004 | A's heading rule (any `### Breaking` = MAJOR) with a WARN | refuted by 6.1.0 (`CHANGELOG.md` lines 146 to 150) |
| X-006 | C's cross-phase test against the real line-4 code | not buildable until `promote.sh` exists; a fixture test now |
| S-003 | A's six named stop codes in a result block | with no command there is no result block; the refusal tokens live in the script and one fixed last line carries the word |
| A-007 (part) | The probe's fix to put the retire-list leg into release-testing line 4 | changes a closed design more than needed; RL `PREP` plus the notes leg is smaller (RP-14) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| RP-1, RP-5 | Medium | The central claim and the script scope are wrong (a command was needed after all) | Reverse trigger in the spec: an agent skips the page twice, then a thin command around the same script |
| RP-3, RP-11 | Medium | The walk-through hides a stop the owner must act on | Re-derive from the closed designs' sections 2 and 8 (RT, RL) |
| RP-6 | Low to Medium | Edit lists collide with pieces 2 to 4 on the routing row and CHANGELOG | Land order and the 7.1 table of the post-release design |
| RP-13, RP-14 | Low | HIGH invariants resolved without a debate round | Re-run Round 3 at `--depth deep` if the owner wants them argued |
| RP-2, RP-4, RP-7 to RP-10, RP-12, RP-15, RP-16 | Low | Text only | Remove the edited paragraph |

## Review Status
- [x] Auto-approved (default; not interactive)
- Approved by: auto
- Approval timestamp: 2026-12-11T22:30:00+00:00
