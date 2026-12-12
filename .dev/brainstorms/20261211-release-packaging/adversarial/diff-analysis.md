# Diff Analysis: spec Comparison (release packaging)

Variants: **A** = `variant-1-opus-architect.md` (architect lens), **B** = `variant-2-sonnet-analyzer.md` (analyzer lens), **C** = `variant-3-haiku-backend.md` (backend lens).
Model names are labels only (no model override was applied to any helper agent).

## Metadata
- Generated: 2026-12-11T21:55:00+00:00
- Variants compared: 3
- Total differences found: 34 (S 3, C 12, X 6, U 13); plus 7 shared assumptions, 6 of them promoted to debated points
- Categories: structural (3), content (12), contradictions (6), unique (13), shared assumptions (7: UNSTATED 6, STATED 1, CONTRADICTED 0)
- Verified by the orchestrator while writing this file: `CHANGELOG.md` `[Unreleased]` holds 2 `### Breaking` headings (lines 79, 88) and 7 `### New ...` headings; the 6.1.0 section (line 146) holds a `### Breaking:` heading (line 150) and shipped as a minor bump from 6.0.0 (`pyproject.toml:7` reads 6.1.0; tags v5.0.0, v6.0.0, v6.1.0). `scripts/merged_pr_log.py` and `tests/merged_pr_log/` exist. Project copies: closeout SKILL.md 125 lines, command 98 (installed copies 127 and 99).

## Structural Differences

| # | Area | A (architect) | B (analyzer) | C (backend) | Severity |
|---|------|---------------|--------------|-------------|----------|
| S-001 | Whole-release walk-through shape | 12 steps; step 1 is creating the prep worktree; owner acts marked inline | 14 steps; opens with a counted summary (6 typed slash lines, 9 other owner acts) before the list | 15 steps; opens with an operator rule (one fresh session per numbered command) | Low |
| S-002 | Registration section | 7 items for one new command, plus "kept in step by the chain" | 6 items, none at command or skill level; adds a new test folder and a landing order | 8 items for one new command, mirrors the closeout list | Low |
| S-003 | Refusal vocabulary | 6 named stop codes (`NO_ROLE`, `NOT_MERGED_BACK`, `DIRTY_OR_OFF_DEVELOPMENT`, `TAG_EXISTS`, `VERSION_LOW`, `CHECK_FAILED`) | refusal tokens listed inside the script bullets (`not_merged_back`, `release_pending`, `no_entries`, `dirty`, `not_from_development`, `tag_exists`, `not_greater`) | refusal tokens inside the script bullets (`release_not_merged_back`, `bad_version`, `not_above`, `tag_exists`, `stale_base`, `dirty`, `nothing_to_cut`) | Low |

## Content Differences

| # | Topic | A | B | C | Severity |
|---|-------|---|---|---|----------|
| C-001 | Packaging of the three designed phases | Separate commands, no pipeline, no modes; chain by `next:` lines | Same | Same | Low (agreement) |
| C-002 | What the prep script does | Read-only, 2 subcommands (`propose`, `check [--ref]`); the model makes every edit; about 130 lines | 3 subcommands (`propose`, `apply`, `check`); `apply` writes 3 files (two version lines, changelog cut); about 110 lines | 3 subcommands (`propose`, `apply`, `state`); `apply` writes versions, changelog, notes scaffold, runs the retire generator; about 140 lines | Medium |
| C-003 | Where the prep script lives | Skill folder: `scripts/prep.sh` (shell) | Repo `scripts/release_prep.py` (Python, run with uv), tests in `tests/release_prep/` | Skill folder: `scripts/prep.sh` (shell) | Medium |
| C-004 | How the version is proposed | `propose` prints a level from heading counts (any Breaking = MAJOR, else New = MINOR, else PATCH) plus up to 20 evidence headings; advice only | `propose` prints facts and three candidate versions, picks none (cites the 6.1.0 precedent) | `propose` prints counts and three candidates; the model names one with a reason | Medium |
| C-005 | How the owner confirms the version | Types the version as the argument of the next run | Replies in chat `prepare X.Y.Z` | Types the version as the argument of the next run | Medium |
| C-006 | Early prep check versus the later gates | `check` copies the token names of RT line 4 and adds `SOURCE_TAGS` and notes-placeholder legs; accepts three copies of the rule | `check` is RT line 4 plus RL `PREP` plus row B1, run early; mitigation: one shared test case list | `apply` reads back only what it wrote; one cross-phase test feeds a fixture to the real line-4 test | Medium |
| C-007 | Files that restate the version in prose (CLAUDE.md, upgrading page, golden json) | `propose` lists up to 20 tracked files holding the old version string; never edited by script | Not listed, not edited (unpinned drift) | Left out entirely | Low |
| C-008 | Where the chain is documented | A four-row "commands in order" table at the top of the release page, pinned by a page-test row | One sentence in the lifecycle routing row, plus `next:` lines | The HOW-WE-WORK row written as the order; `next:` lines | Medium |
| C-009 | Session and worktree for prep | Owner or coordinator creates an Orca worktree with an agent first (repo rule); skill never makes one | "in a worktree cut from development" (not detailed) | The session "already runs in an Orca-made worktree"; `stale_base` and `dirty` refuse otherwise | Low |
| C-010 | Issue handling | One new feature issue for prep; edits to 1267 (out-of-scope bullet, criteria) and 1269 (related list) | No new issue; 1267 two criteria; 1269 one line (a "PR D" for the script and page rows) | One new feature issue; 1267 two criteria; 1269 one line; 1270 none | Low |
| C-011 | What `next:` carries from prep to testing | `next: /sc:release-testing` (`--commit <prep merge sha>` added "if development moved") | `next: /sc:release-testing` | `next: /sc:release-testing --commit <40hex>`; a rerun after the merge prints `MERGED commit=<40hex>` | Medium |
| C-012 | Estimated saving from a pipeline command | "saves one typed command" | "at most one typed line (6 to 5)" | "about three typed lines per release" | Low |

## Contradictions

| # | Point of Conflict | A | B | C | Impact |
|---|-------------------|---|---|---|--------|
| X-001 | Does prep get its own slash command and skill? | Yes: `/sc:release-prep`, skill of 3 files, SKILL.md at most 75 lines | No: page Steps 1 and 2 plus one repo script; command and skill cost 12 test files and about 8 registration kinds for a 66-line-sized protocol | Yes: `/sc:release-prep`, SKILL.md at most 80 lines, command at most 70 | High |
| X-002 | Does a script write the prep files? | No: "A `prep.sh apply` that writes the files" is listed as left out; the model edits and `check` catches a slip | Yes, 3 files, because "the text is exact and a wrong edit is silent" | Yes, plus notes scaffold and generator, because a rerun must converge and a typed changelog cut can double | Medium |
| X-003 | May the tool suggest a release level from headings? | Yes: any `### Breaking` means MAJOR, with a WARN if the owner types lower | No: that rule would have proposed 7.0.0 for 6.1.0, which shipped as a minor; verified true by the orchestrator (CHANGELOG lines 146 to 150) | Model reasons from counts and the page's own sentence ("a removed command is breaking") | Medium |
| X-004 | Where does the version confirmation live? | In the command line, so a restart loses nothing | In chat; also says a bare "yes" does not count; `apply` needs the string, so a restart means asking again | In the command line, explicitly so no chat state is needed | Medium |
| X-005 | Is a page-only prep acceptable? | No: the refusal comes after the owner merged the prep PR, so a wrong prep costs a merge and a second PR | Partly: page lines plus a script, but no command | No: the changelog cut is not idempotent when typed; 6.1.0 touched 7 files | Medium |
| X-006 | Is a shared prep-readiness rule worth extracting? | No: three copies of four reads is cheaper than a cross-skill dependency | Accepts a duplicated rule (Python and shell) with one shared test case list | Wants one cross-phase test that runs `apply` and then the real RT line-4 test | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | C | `next:` from prep carries the full 40-hex merge sha and a prep `state` word (`NOT_STARTED`, `PR_OPEN`, `MERGED commit=`), pinning `--commit` so the default tip with new `[Unreleased]` entries cannot fail line 4 | High |
| U-002 | B | Counts the owner's work independent of packaging: 6 slash lines and 9 other acts per clean release (derived from RT, RL, PR4), so packaging cannot save more than about one | High |
| U-003 | B | Verified counter-example to a heading-based version rule (6.1.0) | High |
| U-004 | B | `release_pending` refusal: `apply` stops if the newest changelog version has no remote tag | Medium |
| U-005 | A | `propose` lists tracked files outside the changelog that still hold the previous version string (the drift list PF found three of in PR 657) | Medium |
| U-006 | A | A four-row command table on the release page, with a page-test row pinning the order (no new H2, so the 9-heading page test stays) | Medium |
| U-007 | C | Failure scenario: development moves while the prep PR waits (6.0.0 waited about 10 hours for one approval, per RL, UNVERIFIED here); cure is a fresh branch and a convergent `apply` | Medium |
| U-008 | C | Cross-phase test: run prep on a fixture tree, feed it to the real RT line-4 test, so the copies cannot drift | Medium |
| U-009 | A | Explicit first step: the owner or coordinator makes the prep worktree with an agent (`orca worktree create ... --agent claude`); the skill never does | Medium |
| U-010 | B | Template placeholder evidence: the notes template holds 5, 10 and 9 occurrences of the tokens `[A-Z]` brackets, `YYYY-MM-DD`, `X.Y.Z`; the shipped v6.1.0 notes hold 0 (read by B) | Low |
| U-011 | C | Operating rule: one fresh session per numbered phase command; never replay a `next:` line that lacks a full sha | Medium |
| U-012 | B | Repo-script precedent: `scripts/merged_pr_log.py` with its own test folder (verified to exist) | Low |
| U-013 | C | Prep PR found by its fixed title and base; newest open, else newest merged, a closed unmerged one ignored (same rule as RT D3.3 step 2) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | All three: "the owner types each phase command" and counts typed commands as the saving from a pipeline | The owner personally starts every phase. The shared context says "Agents run all of this. A person decides only: go or no-go ... Promotion into STAGING: the owner decides when, an agent does the steps", so an agent session that is told "go" could run the next command from a `next:` line; the value of a chain then is not typing saved | UNSTATED | Yes |
| A-002 | All three: `next:` lines are the chain | A fresh session (after hours or a restart) will find and follow the `next:` line, or the page table; nothing else reads the line | UNSTATED | Yes |
| A-003 | All three: add a `next:` key to the release-testing result block | The result block may carry a new `next:` key without breaking `record.sh check` or the HANDOFF contract (RT section 9 says the contract is unchanged; whether `templates/result.md` has such a key is UNVERIFIED, B says so) | STATED | No |
| A-004 | A and C: prep runs in an Orca-made worktree off the development tip; B: "a worktree cut from development" | The prep session starts on a feature branch that contains the development tip, and pr-submit accepts its head by branch name | UNSTATED | Yes |
| A-005 | All three: after the owner merges the prep PR, `/sc:release-testing` promotes that prep result | The commit testing picks holds the prep merge with `[Unreleased]` still empty. RT's default is the development TIP, which can hold newer `[Unreleased]` entries from later PRs and then fails line 4; only C pins the merge sha in `next:` (U-001), A mentions `--commit`, B says nothing | UNSTATED | Yes |
| A-006 | All three: closed designs of RT, RL and PR4 stay almost unchanged | The only edits needed are `next:` text, a refusal sentence and a routing or page row; none of the closed designs has a hidden dependency on the packaging (RL cut 13 "Prep is an ordinary PR" is the only text that names prep) | UNSTATED | Yes |
| A-007 | All three: prep needs something deterministic | At least one of the prep edits is risky enough to deserve code; none argues the page plus an agent's judgment is enough (the brief's own phrase: "no skill owns it") | UNSTATED | Yes |

## Summary
- Total structural differences: 3
- Total content differences: 12
- Total contradictions: 6
- Total unique contributions: 13
- Total shared assumptions surfaced: 7 (UNSTATED: 6, promoted as A-001, A-002, A-004, A-005, A-006, A-007; STATED: A-003; CONTRADICTED: none)
- Debated diff points (denominator): S 3 + C 12 + X 6 + A 6 promoted = 27
- Highest-severity items: X-001 (High), U-001, U-002, U-003 (High); C-002, C-003, C-004, C-005, C-006, C-008, C-011, X-002, X-003, X-004, X-005 (Medium)
- Taxonomy tags (L1 surface, L2 structural, L3 state mechanics): S-001..S-003 L1 or L2; C-002, C-003, C-008, X-001 L2; C-005, C-006, C-011, X-004, X-006, A-001, A-002, A-005 L3 (state, guard, boundary, restart); C-004, X-003 L2.
