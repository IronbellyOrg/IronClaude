# Round 1 statement: advocate for Variant B (analyzer)

Variants: A = variant-1-opus-architect.md, B = variant-2-sonnet-analyzer.md, C = variant-3-haiku-backend.md (folder `.dev/brainstorms/20261211-release-packaging/adversarial/`). "DA" = diff-analysis.md. "RT", "RL", "PR4" = the three closed designs.

## Position
All three variants agree on the big call: three separate phase commands, no pipeline, no modes, chained by `next:` lines (DA C-001). The real fight is prep. B is the smallest design that closes the one true gap (nothing checks prep early) without a new slash command: page Steps 1 and 2 plus one repo script `scripts/release_prep.py` with `propose`, `apply`, `check`. The owner asked for "the smallest design that does the job". A and C add a command, a skill, a never-as-worker entry and about 7 to 8 registration kinds (A "Registration" items 1 to 7; C "Registration" items 1 to 8) to a protocol the size of `sc-sweep-protocol` (66 lines, B "Why the other candidates lost", E). B also counts first: 6 typed slash lines and 9 other owner acts per clean release, so packaging cannot save more than one line (DA U-002). A new prep command does the opposite: it adds typed lines (see Weaknesses).

## Steelman of the other two variants
**A (architect), strongest form.** Prep is the only phase with no owner ("no skill owns it", brief 05). Give it a command so the order is typed, not remembered. Keep its script read-only so it matches RL's invariant that `release.sh` "never writes a file in the checkout" (RL 3). Let the model edit, because two one-line edits and a cut are easy and `check` catches a slip before the PR (A "Deliberately left out"). Add an explicit first step (an Orca worktree made by the owner with an agent), a four-row command table on the page, and a drift list from the real 6.1.0 prep PR (it touched three files the page never names; prep-facts line 18, read by me). What A gets right: the refusal in RT line 4 comes after the owner already merged the prep PR (RT design line 73: `else REFUSE version_not_ready`), so an early check is worth having. B agrees and builds it.
**C (backend), strongest form.** A typed changelog cut is not safe to rerun, so prep must converge: `apply` reads first and prints `already_final`, and a `state` word (`NOT_STARTED`, `PR_OPEN`, `MERGED commit=<40hex>`) lets the next phase pin `--commit <40hex>`. This closes a real hole (DA A-005, U-001): RT defaults to the development tip, which may hold newer `[Unreleased]` entries and then fails line 4. C also names the failure that will really happen (development moves while the prep PR waits; C "Risks") and adds a cross-phase test so the copies of the rule cannot drift. What C gets right: the pinned sha, the convergent `apply`, the fixed-title PR lookup. These are the best single ideas in the three papers.

## Strengths of my variant (with evidence)
1. **Counts before design.** B alone lists the owner's work: 6 slash lines and 9 other acts (B "Why the other candidates lost"; walk-through steps 6 to 14 match). It shows no packaging saves more than one line, so any new command must justify itself by safety, not typing.
2. **Verified counter-example to a heading rule.** I opened `CHANGELOG.md`: `## [6.1.0] - 2026-11-18` (line 146) has `### Breaking: the task and documentation bundle is removed` (line 150), and 6.1.0 shipped as a minor bump from 6.0.0. A's rule "any Breaking = MAJOR" (A "How the version is proposed") would have proposed 7.0.0. The page text itself says "A removed command ... is a breaking change" (release-procedure.md, Step 1), yet 6.1.0 removed nine skills and stayed minor. So the version is a human call and B's `propose` prints facts and three candidates, never a pick.
3. **Early gate with no new command.** `check X.Y.Z` runs RT line 4 legs, RL `PREP` legs and the placeholder test before the prep PR is opened. A and C reach the same safety with a skill.
4. **Right home for a repo-only script.** Prep edits `pyproject.toml`, `src/superclaude/__init__.py` and `CHANGELOG.md`, so it only makes sense in this repo. `scripts/release_prep.py` with `tests/release_prep/` follows `scripts/merged_pr_log.py` and `tests/merged_pr_log/` (both exist, I listed them) and sits beside `gen_retired_install_data.py`. A and C put a shell script in a skill folder that installs into every other project, and A's own UNVERIFIED list admits a plugin-mirror and installer question (A "UNVERIFIED").
5. **Keeps the closed designs closest to as written.** RL cut 13 says prep is "an ordinary PR" (RL line 262). B leaves that true (page plus script, still an ordinary PR). A edits it to "its own command" (A, RL edit 1) and C rewrites it too (C, RL edit a). B's edits: RT 3 small, RL 5 small, PR4 none.
6. **Smallest writes.** `apply` touches 3 files only, prints `already_final` on rerun, and refuses `release_pending` when the newest changelog version has no remote tag (DA U-004).

## Weaknesses of the other two (with evidence)
**A.**
- A's new command adds typed lines. Count A's walk-through: `/sc:release-prep` (step 2), `/sc:release-prep 6.2.0` (step 3), `/sc:release-testing` x2 (5, 6), `/sc:release 6.2.0` x3 (8, 9, 11), `/sc:post-release` (12) = 8 typed slash lines against B's 6. The saving claim in DA C-012 does not cover this.
- A's registration is 7 kinds (A "Registration" 1 to 7), including the never-as-worker list at `WORKER-CONTRACT.md` line 24 and two test lists that "fail until the name is added", for a skill capped at 75 lines. The cost is out of scale with the problem.
- A's rule "any Breaking = MAJOR" is contradicted by 6.1.0 (see Strengths 2). A softens it to a WARN, but an anchoring proposal on the owner's screen is still wrong for the one precedent we have.
- A leaves the changelog cut to the model. A's own "Reverses if" is "a prep PR reaches the owner with a wrong version place twice": it accepts that the failure reaches a PR before any code stops it.
- A's drift list is capped at 20 files and A lists its noise as UNVERIFIED ("the 20-hit drift list noise").
**C.**
- C's `apply` is the biggest script: 4 steps, notes scaffold, and the retire generator over every tag in `SOURCE_TAGS` (C "Script"), about 140 lines plus a `state` subcommand with a `gh pr list` title search. C's UNVERIFIED lines admit it did not test the `gh` search qualifiers or `uv run` of the generator inside a skill session.
- C's walk-through re-runs `/sc:release-prep 6.2.0` after the merge (step 5) only to print a sha: 8 typed lines again, and the sha could be read by `git rev-parse` in the next command.
- C's cross-phase test needs `promote.sh` line 4, which does not exist yet; C's last UNVERIFIED bullet says it falls back to "a copy of the three conditions", i.e. a fourth copy of the rule.
- C's notes gate (`NEXT write_notes`, exit 1 inside `apply`) makes a script exit code carry an agent task. B puts the same placeholder test in `check`, a plain read.
- Both A and C ship a repo-only prep skill through `superclaude install` to every project, although it edits this repo's `pyproject.toml` and `CHANGELOG.md` (UNVERIFIED that this does harm; it is cost with no use outside this repo).

## Concessions
- B has no `--commit` pin from prep to testing (DA A-005). C's `MERGED commit=<40hex>` idea is better; B should print the prep merge sha in `check` and put `--commit <sha>` in the `next:` line. It costs one line.
- B's version confirmation lives in chat (`prepare 6.2.0`). A restart loses it (DA X-004). B should take the version as an argument of the first request, as A and C do.
- With no command, an agent can skip the page. B's answer is that testing refuses at `version_not_ready` (RT line 4), but that refusal fires after the owner merged. B's early `check` only helps if someone runs it. This is B's real weakness and I do not hide it.
- The `SOURCE_TAGS` rule would exist in Python (`check`) and shell (RL `PREP`); B's mitigation is a shared case list that does not yet exist (B "Risks").
- B's PR D must land before PR A (the page test pins the script lines), which is a new ordering dependency on RL. Script and test sizes are B's own estimates (UNVERIFIED), and whether `scripts/` is covered by the identity-file scan is UNVERIFIED (B "Registration").
- A's explicit worktree-first step (DA U-009) is better than B's "a worktree cut from development".

## Shared assumptions
- **A-001 (owner types every phase): QUALIFY.** Shared context item 6 says "Agents run all of this. A person decides only: go or no-go, approving the release PR" (00-SHARED-CONTEXT.md line 15). Condition: it holds for the 9 hand merges and the typed go (they are owner acts, RL 8), but a coordinator can type the slash lines. Then the typed-line saving is zero in every packaging, which strengthens "no pipeline" and weakens "a new prep command saves a step".
- **A-002 (`next:` lines are the chain): QUALIFY.** Condition: the `next:` line is a hint, and the real chain is the refusal of the next phase (RT line 4 `version_not_ready`; RL `RECORD`; PR4 E2). A fresh session after a restart finds the next step through the refusal text, so the refusal texts must name the next command (B and C edit RT for that).
- **A-004 (prep in an Orca worktree off the development tip): ACCEPT.** Repo rule: a session never makes its own worktree. B's `propose` refuses `not_from_development` and `dirty`. UNVERIFIED that pr-submit accepts that head by branch name; the page (Step 2 item 6) already passes `--head <branch>`.
- **A-005 (testing picks the prep merge commit): QUALIFY.** Condition: true only if `--commit <prep merge sha>` is passed or development has no newer `[Unreleased]` entries; otherwise line 4 refuses (a closed failure: a rerun, not a wrong tag). B is silent here; adopt C's pinned sha.
- **A-006 (closed designs almost unchanged): ACCEPT.** The edits are `next:` text, a refusal sentence, a page row. RL cut 13 is the one text that names prep, and B leaves it true.
- **A-007 (prep needs something deterministic): ACCEPT, narrowly.** 6.1.0 touched 7 files (prep-facts line 18) and nothing but the template's tokens catches left-over placeholders. But the code should be small: a read-first `check` is the core, and `apply` is a convenience.

## Point-by-point
| point | best variant | confidence | reason |
|---|---|---|---|
| X-001 own prep command? | B | 65% | No command saves 7 to 8 registration kinds and 2 typed lines; the early `check` gives the same safety. Risk: an agent skips the page. |
| X-002 script writes prep files? | B | 60% | B writes 3 files and reruns converge; A leaves silent wrong edits to a later check; C writes 5 including a generator. |
| X-003 suggest level from headings? | B | 80% | CHANGELOG lines 146 to 150: 6.1.0 has a Breaking heading and shipped minor. |
| X-004 version confirmation | A or C | 75% | A version in the command line survives a restart; B should adopt it. |
| X-005 page-only prep acceptable? | B | 60% | B is page plus script, and its `check` runs before the merge, which answers A's late-refusal argument. |
| X-006 shared readiness rule | B | 55% | A and B both accept copies; B's shared case list is cheap data. C's cross-phase test needs `promote.sh`, not built. |
| C-002 prep script scope | B | 60% | 3 subcommands, 3 files written; smaller than C, safer than A. A is smallest if the owner rejects any writer. |
| C-003 script location | B | 75% | Repo `scripts/` plus `tests/release_prep/`, precedent `merged_pr_log.py` (exists); no skill-folder cap. |
| C-004 version proposal | B | 75% | Facts and three candidates, no pick; C is close (model picks from counts). |
| C-005 how owner confirms | A or C | 75% | Argument survives restart. |
| C-006 early check vs later gates | B | 55% | One `check` with RT line 4 and RL `PREP` legs, run early. C's "read back what it wrote" is smaller but misses `SOURCE_TAGS` drift. |
| C-008 where chain is documented | B | 60% | One routing sentence plus `next:`; A's table and page-test row add machinery the brief does not need. |
| C-011 what `next:` carries | C | 85% | Pin the merge sha; it closes A-005 for one line. |
| U-001 pinned sha and `state` word | C | 80% | Take the sha; skip the `state` subcommand and the extra prep rerun. |
