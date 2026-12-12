# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals A, B, C) plus Round 2.5 invariant probe
- Convergence achieved: 88.9% (24 of 27 points)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (A = opus:architect label, B = sonnet:analyzer label, C = haiku:backend label; model labels are tags only, no model override was set on any agent)
- Full statements are the files in adversarial/debate/ and are reproduced below unedited (headings demoted one level).

## Round 1: Advocate Statements

### Variant A Advocate

Source keys: A = `adversarial/variant-1-opus-architect.md`, B = `variant-2-sonnet-analyzer.md`, C = `variant-3-haiku-backend.md`, DA = `diff-analysis.md`, WC = `src/superclaude/core/WORKER-CONTRACT.md`, RL and RT = the closed release and release-testing designs, SC = `00-SHARED-CONTEXT.md`.

##### Position
All three variants agree on the big call: four separate commands, no pipeline, no modes, `next:` lines as the chain (DA C-001). The debate is about prep only. A gives prep its own small command with a read-only script. B leaves prep on the page plus a repo script. C gives prep a command and a script that writes files.

My claim: A is the best base for the owner because it is the smallest variant that still gives prep an owner. The brief says "no skill owns it" (brief 05, the question) and SC line 15 says "Agents run all of this" (checked). An agent with no prep command has only a page written for a person, which is how the 6.1.0 prep PR came to touch three unlisted files (A, Prep, citing prep-facts). A's script writes nothing (2 subcommands, about 130 lines), so it has the smallest risk surface of the two variants that add a command. Its `check` runs before the prep PR is merged, not after, which is the one real gap all three found.

##### Steelman of the other two variants
**B at its strongest.** The owner types 6 slash lines and does 9 other acts per clean release whatever the packaging, so a new command saves nothing (B, Why the other candidates lost). The one real gap is that nothing checks prep early, and one repo script closes it. A new command plus skill costs about 8 kinds of registration (design-facts F11) for a protocol the size of `sc-sweep-protocol`, which is 66 lines (checked: 66). B holds the one hard counter-example to a heading rule: `CHANGELOG.md` line 150 is a `### Breaking:` heading inside 6.1.0, which shipped as a minor bump. B gets right: it counts the owner's work honestly, it leaves the closed designs almost alone, and it has the repo precedent `scripts/merged_pr_log.py` with `tests/merged_pr_log/` (both exist, checked).

**C at its strongest.** Prep is the one phase that writes many files, and a typed changelog cut can double after a crash (C, option D). A rerun must converge, so `apply` reads first and prints `already_final`. C also fixes a gap A leaves half open: `next:` from prep carries the full 40-hex merge sha, so a later development tip with new `[Unreleased]` entries cannot fail line 4 of `promote.sh check` (DA U-001, A-005). RL Q8 confirms the risk: its `check` line 4 "refuses a tip that still has `[Unreleased]` entries" (RL line 287, checked). C also gives state words (`NOT_STARTED`, `PR_OPEN`, `MERGED commit=`) and the failure story of development moving while the PR waits.

##### Strengths of my variant (with evidence)
- **Read-only script is the smallest safe script.** `prep.sh` has `propose` and `check` only and "writes nothing" (A, Risks, Invariants). A wrong model edit is caught by `check` before the PR. B and C write files from a script, which adds write-verb audit rows and a convergence proof to test.
- **Maintenance: one vocabulary.** `check` copies the token names of RT D3.2 line 4 (RT lines 66 to 73: three version places agree, `[Unreleased]` empty, tag absent), so a diff shows drift (A, Risks). A states the cost of three copies and the trigger to reverse (a fourth copy, or two that disagree).
- **Extension scaffolding that costs little.** One four-row "commands in order" table on the release page, pinned by one page-test row, no new H2 (A, Edits, RL PR A). It is the one place a fifth phase is added later. Closeout is the size model: SKILL.md is 125 lines (checked), so a 75-line prep skill sits well inside the ceiling.
- **Worktree rule kept.** Step 1 says the owner or coordinator makes the worktree with an agent, and the skill never makes one (A, walk-through step 1). That follows the project CLAUDE.md rule and adds no fifth exception to it.
- **Drift list.** `propose` prints up to 20 tracked files that still hold the old version string (A, Prep). That is the 6.1.0 drift (CLAUDE.md, upgrading page, golden json) shown in the PR, with no script edit. B and C leave it out (DA C-007, U-005).
- **Stops are one vocabulary.** Six named stop codes, each with a stub-git test (A, Registration item 2). B and C hide refusal tokens inside script bullets (DA S-003).
- **Nesting argument is verified.** WC says a command "invoked by another command, through the Skill tool or the Agent tool, is never checked" (WC, guard text, read here). So A's point that a wrapper hides two never-as-worker commands behind a third is true, and the nested rule is written for `--unattended` only.

##### Weaknesses of the other two (with evidence)
**B.**
- Prep stays a page for people. The page's Step 2 lists items 1 to 6 by hand (page lines 28 to 73, read here), and B adds a script plus a test folder plus a landing order ("PR D lands before PR A", B, Edits) but still no owner for the session. Nothing tells a coordinator which command to run, and no `next:` starts the chain at prep; the first `next:` is printed by testing (B, Phase table). That is registration cost without a command's benefit.
- B's script is not smaller than A's: 3 subcommands, about 110 lines, writes 3 files, plus tests (B, Prep) against A's 2 read-only subcommands.
- "Reply in chat `prepare X.Y.Z`" keeps the confirmation in chat, so a restart asks again (DA X-004). B itself says `apply` needs the string.
- B's count of the saving rests on one claim: that the owner types every command (A-001, below).

**C.**
- C is the largest design of the three. SKILL.md at most 80 lines, command at most 70, `prep.sh` about 140 lines with a file-writing `apply` that also scaffolds notes and runs the retire generator (C, Prep). That is A's registration cost plus a write path to audit.
- C's cross-phase test needs the real `promote.sh` line 4, which is not built; C admits it falls back to "a copy of the three conditions" (C, UNVERIFIED last bullet). That is the same three-copies cost A accepts, with a test on top.
- C blocks the commit while notes hold placeholders. Good intent, but the placeholder list (`X.Y.Z`, `YYYY-MM-DD`, `[SHORT DESCRIPTION]`) was not enumerated across the 351-line template (A and C both UNVERIFIED), so it risks false stops.
- C does not list the drift files at all (DA C-007).

##### Concessions
1. **The heading rule is A's weakest part.** `propose` says any Breaking heading means MAJOR. `CHANGELOG.md` line 150 is a `### Breaking:` heading in 6.1.0, which shipped as a minor bump, and `[Unreleased]` now holds two (lines 79, 88). The rule would have proposed 7.0.0. In A's defense, the 6.1.0 section says the project rule "counts a removed skill as a breaking change, which normally means a major version; the owner chose 6.1.0" (CHANGELOG line 148), and A's output is advice with a WARN, not a stop. Still, A pays code and a WARN path for something the model can do from counts. The smaller choice is C's: print counts and three candidates, let the model name one.
2. **A mentions `--commit <sha>` only "if development moved".** C's full 40-hex sha in `next:` is better and costs nothing. A should take it (U-001).
3. **A has no duplicate-heading leg.** C's double-cut worry is real. One extra `check` leg (exactly one `## [X.Y.Z]` heading) closes it without an `apply`.
4. **A's cost is real.** About 7 registration items for one new command (A, Registration), and A has not read whether a plugin mirror is needed (UNVERIFIED in A). If the owner wants zero new commands, B is the answer, and I rate that choice lower but not wrong.
5. **A's four-row page table adds a page-test row and edits RL PR A.** C's HOW-WE-WORK row, which A also needs, nearly does the same job for free.

##### Shared assumptions
- **A-001 QUALIFY.** SC line 15 (checked): "Agents run all of this. A person decides only: go or no-go, approving the release PR". All three walk-throughs still show an owner act at every boundary (merge, go, typed go). Conditions: the real value of separate commands is restart safety, not typed lines saved, and an agent told "go" may run the next `next:` line. The choice of no pipeline survives either way; only the "saves N lines" arguments (B: one, C: three) lose weight.
- **A-002 QUALIFY.** A restart loses chat, so a `next:` line is a hint, never state. Condition: each command must re-derive state from GitHub and git on a cold start (RT section 2 and RL section 7 do; A, Risks, "Resume"). The durable copy of the order is the page table (A), which C lacks. Do not replay a `next:` line that holds no sha (C, rule).
- **A-004 QUALIFY.** Condition: `check` must itself prove HEAD contains the development tip (A's `DIRTY_OR_OFF_DEVELOPMENT`). UNVERIFIED in A: that pr-submit accepts an Orca-named head, and that Orca can name a worktree with no issue number (the CLAUDE.md naming rule expects `issue-<N>`). Test this first in the build.
- **A-005 REJECT.** The commit testing picks is not guaranteed to hold the prep merge with `[Unreleased]` empty. RL line 287 (Q8): default is the development tip, and `check` line 4 "refuses a tip that still has `[Unreleased]` entries". Cure: `next:` carries the 40-hex prep merge sha (C's U-001), and testing is run with `--commit <sha>`. A says this only conditionally; fix A.
- **A-006 QUALIFY.** True only for the edits listed. A's packaging touches RL line 13 ("does not prepare the release... an ordinary prep PR") and RL cut 13 (line 262, "Prep is an ordinary PR") and the `PREP` row (line 148), all one-line text. Condition: the retire-list leg stays in RL `PREP`, because a fix PR enters staging without passing prep (RL line 238). Identity-file design is not on disk (UNVERIFIED, all three).
- **A-007 QUALIFY.** ACCEPT that a deterministic early check deserves code: RL's own `PREP` row (line 148) already makes the retire-list check code, and 6.1.0 touched 7 files by hand. REJECT that a file-writing `apply` is needed: the model can make two one-line edits and a cut, and `check` catches a slip. Condition for flipping to `apply`: a prep PR reaches the owner with a wrong version place twice (A, Deliberately left out).

##### Point-by-point
| point | best variant | confidence | reason |
|---|---|---|---|
| X-001 prep command or not | A (C close) | 60% | Prep has real failure modes (6.1.0 touched 7 files) and no owner; a 75-line skill with a read-only script is the closeout shape. B is the cheapest if the owner refuses new commands. |
| X-002 script writes the files | A | 55% | Smaller and audit-light; `check` catches slips. C's double-cut risk is closed by one duplicate-heading leg. |
| X-003 heading rule for level | B or C | 65% | CHANGELOG line 150 shows the rule misfires. Counts plus a model-named version is smaller than code with a WARN path. |
| X-004 where confirmation lives | A and C | 85% | A version typed as the argument survives a restart; chat does not. |
| X-005 page-only prep | A and C | 70% | The refusal comes after the owner merged the prep PR, so a wrong prep costs a merge and a second PR. |
| X-006 shared readiness rule | A | 60% | Three copies of four reads is cheaper than a dependency that makes prep wait on testing and release. C's cross-phase test is a good add once `promote.sh` exists. |
| C-002 what the script does | A | 55% | Read-only, 2 subcommands, smallest. |
| C-003 where the script lives | A and C (skill folder) | 60% | With a command, the skill folder is the closeout practice. B's repo script fits only if there is no command. |
| C-004 how version is proposed | C | 60% | Counts and three candidates, model names one (see Concessions 1). |
| C-005 how owner confirms | A and C | 85% | Command-line argument, no chat state. |
| C-006 early check vs later gates | A | 55% | One shared vocabulary, early; C's read-back is thinner but its test idea is good later. |
| C-008 where the chain is documented | A (C close) | 55% | A table the owner reads on the page, pinned by one test row. C's routing row costs less; do both if cheap. |
| C-011 what `next:` carries | C | 80% | The full 40-hex sha pins the commit and closes A-005. |

### Variant B Advocate

Variants: A = variant-1-opus-architect.md, B = variant-2-sonnet-analyzer.md, C = variant-3-haiku-backend.md (folder `.dev/brainstorms/20261211-release-packaging/adversarial/`). "DA" = diff-analysis.md. "RT", "RL", "PR4" = the three closed designs.

##### Position
All three variants agree on the big call: three separate phase commands, no pipeline, no modes, chained by `next:` lines (DA C-001). The real fight is prep. B is the smallest design that closes the one true gap (nothing checks prep early) without a new slash command: page Steps 1 and 2 plus one repo script `scripts/release_prep.py` with `propose`, `apply`, `check`. The owner asked for "the smallest design that does the job". A and C add a command, a skill, a never-as-worker entry and about 7 to 8 registration kinds (A "Registration" items 1 to 7; C "Registration" items 1 to 8) to a protocol the size of `sc-sweep-protocol` (66 lines, B "Why the other candidates lost", E). B also counts first: 6 typed slash lines and 9 other owner acts per clean release, so packaging cannot save more than one line (DA U-002). A new prep command does the opposite: it adds typed lines (see Weaknesses).

##### Steelman of the other two variants
**A (architect), strongest form.** Prep is the only phase with no owner ("no skill owns it", brief 05). Give it a command so the order is typed, not remembered. Keep its script read-only so it matches RL's invariant that `release.sh` "never writes a file in the checkout" (RL 3). Let the model edit, because two one-line edits and a cut are easy and `check` catches a slip before the PR (A "Deliberately left out"). Add an explicit first step (an Orca worktree made by the owner with an agent), a four-row command table on the page, and a drift list from the real 6.1.0 prep PR (it touched three files the page never names; prep-facts line 18, read by me). What A gets right: the refusal in RT line 4 comes after the owner already merged the prep PR (RT design line 73: `else REFUSE version_not_ready`), so an early check is worth having. B agrees and builds it.
**C (backend), strongest form.** A typed changelog cut is not safe to rerun, so prep must converge: `apply` reads first and prints `already_final`, and a `state` word (`NOT_STARTED`, `PR_OPEN`, `MERGED commit=<40hex>`) lets the next phase pin `--commit <40hex>`. This closes a real hole (DA A-005, U-001): RT defaults to the development tip, which may hold newer `[Unreleased]` entries and then fails line 4. C also names the failure that will really happen (development moves while the prep PR waits; C "Risks") and adds a cross-phase test so the copies of the rule cannot drift. What C gets right: the pinned sha, the convergent `apply`, the fixed-title PR lookup. These are the best single ideas in the three papers.

##### Strengths of my variant (with evidence)
1. **Counts before design.** B alone lists the owner's work: 6 slash lines and 9 other acts (B "Why the other candidates lost"; walk-through steps 6 to 14 match). It shows no packaging saves more than one line, so any new command must justify itself by safety, not typing.
2. **Verified counter-example to a heading rule.** I opened `CHANGELOG.md`: `## [6.1.0] - 2026-11-18` (line 146) has `### Breaking: the task and documentation bundle is removed` (line 150), and 6.1.0 shipped as a minor bump from 6.0.0. A's rule "any Breaking = MAJOR" (A "How the version is proposed") would have proposed 7.0.0. The page text itself says "A removed command ... is a breaking change" (release-procedure.md, Step 1), yet 6.1.0 removed nine skills and stayed minor. So the version is a human call and B's `propose` prints facts and three candidates, never a pick.
3. **Early gate with no new command.** `check X.Y.Z` runs RT line 4 legs, RL `PREP` legs and the placeholder test before the prep PR is opened. A and C reach the same safety with a skill.
4. **Right home for a repo-only script.** Prep edits `pyproject.toml`, `src/superclaude/__init__.py` and `CHANGELOG.md`, so it only makes sense in this repo. `scripts/release_prep.py` with `tests/release_prep/` follows `scripts/merged_pr_log.py` and `tests/merged_pr_log/` (both exist, I listed them) and sits beside `gen_retired_install_data.py`. A and C put a shell script in a skill folder that installs into every other project, and A's own UNVERIFIED list admits a plugin-mirror and installer question (A "UNVERIFIED").
5. **Keeps the closed designs closest to as written.** RL cut 13 says prep is "an ordinary PR" (RL line 262). B leaves that true (page plus script, still an ordinary PR). A edits it to "its own command" (A, RL edit 1) and C rewrites it too (C, RL edit a). B's edits: RT 3 small, RL 5 small, PR4 none.
6. **Smallest writes.** `apply` touches 3 files only, prints `already_final` on rerun, and refuses `release_pending` when the newest changelog version has no remote tag (DA U-004).

##### Weaknesses of the other two (with evidence)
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

##### Concessions
- B has no `--commit` pin from prep to testing (DA A-005). C's `MERGED commit=<40hex>` idea is better; B should print the prep merge sha in `check` and put `--commit <sha>` in the `next:` line. It costs one line.
- B's version confirmation lives in chat (`prepare 6.2.0`). A restart loses it (DA X-004). B should take the version as an argument of the first request, as A and C do.
- With no command, an agent can skip the page. B's answer is that testing refuses at `version_not_ready` (RT line 4), but that refusal fires after the owner merged. B's early `check` only helps if someone runs it. This is B's real weakness and I do not hide it.
- The `SOURCE_TAGS` rule would exist in Python (`check`) and shell (RL `PREP`); B's mitigation is a shared case list that does not yet exist (B "Risks").
- B's PR D must land before PR A (the page test pins the script lines), which is a new ordering dependency on RL. Script and test sizes are B's own estimates (UNVERIFIED), and whether `scripts/` is covered by the identity-file scan is UNVERIFIED (B "Registration").
- A's explicit worktree-first step (DA U-009) is better than B's "a worktree cut from development".

##### Shared assumptions
- **A-001 (owner types every phase): QUALIFY.** Shared context item 6 says "Agents run all of this. A person decides only: go or no-go, approving the release PR" (00-SHARED-CONTEXT.md line 15). Condition: it holds for the 9 hand merges and the typed go (they are owner acts, RL 8), but a coordinator can type the slash lines. Then the typed-line saving is zero in every packaging, which strengthens "no pipeline" and weakens "a new prep command saves a step".
- **A-002 (`next:` lines are the chain): QUALIFY.** Condition: the `next:` line is a hint, and the real chain is the refusal of the next phase (RT line 4 `version_not_ready`; RL `RECORD`; PR4 E2). A fresh session after a restart finds the next step through the refusal text, so the refusal texts must name the next command (B and C edit RT for that).
- **A-004 (prep in an Orca worktree off the development tip): ACCEPT.** Repo rule: a session never makes its own worktree. B's `propose` refuses `not_from_development` and `dirty`. UNVERIFIED that pr-submit accepts that head by branch name; the page (Step 2 item 6) already passes `--head <branch>`.
- **A-005 (testing picks the prep merge commit): QUALIFY.** Condition: true only if `--commit <prep merge sha>` is passed or development has no newer `[Unreleased]` entries; otherwise line 4 refuses (a closed failure: a rerun, not a wrong tag). B is silent here; adopt C's pinned sha.
- **A-006 (closed designs almost unchanged): ACCEPT.** The edits are `next:` text, a refusal sentence, a page row. RL cut 13 is the one text that names prep, and B leaves it true.
- **A-007 (prep needs something deterministic): ACCEPT, narrowly.** 6.1.0 touched 7 files (prep-facts line 18) and nothing but the template's tokens catches left-over placeholders. But the code should be small: a read-first `check` is the core, and `apply` is a convenience.

##### Point-by-point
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

### Variant C Advocate

##### Position
All three variants agree on the packaging: the three closed commands stay separate, no pipeline, no modes, `next:` lines as the chain (C-001). The live fight is only prep. My position: prep needs a deterministic, re-runnable owner (X-001, X-002), and the hand-off out of prep must be pinned to a commit, not to a branch tip (U-001). The lens is data integrity and restart safety: every step reads first, a rerun converges, and nothing the owner decided lives in chat.
The weak spot is size. C is the biggest build of the three (SKILL.md 80 lines, command 70, `prep.sh` about 140 lines, about 8 registration kinds). The extra size buys a prep `state` word, the sha pin and a placeholder gate inside `apply`. If the owner judges those not worth a command, B is the right fallback, not A.

##### Steelman of the other two variants
**A (architect).** Strongest case: keep the script read-only (`propose`, `check --ref`), so the one thing that must be deterministic is the check and the model makes the edits (variant-1, Prep). A slip is caught before the PR merges, `check --ref origin/<development>` proves `already_final` after the merge, and the release page gets a four-row command table pinned by a page-test row (U-006). It also states the worktree rule (U-009). It gets right: no `apply` code to maintain and the smallest script that still gates.
**B (analyzer).** Strongest case: packaging cannot save more than about one typed line (6 slash lines and 9 other owner acts either way; U-002), a command plus skill costs about 8 registration kinds for a protocol the size of `sc-sweep-protocol`, and a repo script plus page lines, pinned by the existing page test, is the cheapest thing that closes the gap. It holds the best single fact in the debate: "any Breaking means MAJOR" would have proposed 7.0.0 for 6.1.0 (CHANGELOG lines 146 to 150; U-003). It gets right: no new never-as-worker entry, and the script writes only 3 files.

##### Strengths of my variant (with evidence)
1. **Idempotent writes.** `apply` reads first and prints `already_final` or `done` per step (variant-3, Prep, Script). A cut typed by the model after a crash can leave two `[X.Y.Z]` headings (variant-3, Why D lost). A's model-typed cut has that risk; A's `check` catches it only after the fact.
2. **The hand-off is pinned.** Release-testing defaults to the development tip (RT design line 48) and its gate line 4 refuses when `## [Unreleased]` holds entries (RT design lines 71-73, `version_not_ready`, read this run). Any daily PR merged after the prep PR reopens `[Unreleased]` and trips line 4. Only C's `state` prints `MERGED commit=<40hex>` and `next: /sc:release-testing --commit <40hex>` (variant-3 steps 5 and 7). A makes `--commit` a conditional ("if development moved", variant-1 step 5); B omits it (A-005).
3. **Restart safety.** The version is the command argument, so no confirmation lives in chat (variant-3 step 2). B's `prepare X.Y.Z` chat reply is lost on a restart (X-004); the brief says a restart killed all workers on 9 Dec (05-release-packaging.md line 15).
4. **Placeholders block the commit inside `apply`.** It exits 1 with `NEXT write_notes` while `X.Y.Z`, `YYYY-MM-DD` or `[SHORT DESCRIPTION]` remain, because the notes file is the GitHub release body (variant-3, Assumed answer 5). A and B check this too (B's U-010 evidence: template 5, 10, 9 tokens, v6.1.0 notes 0), so this is parity, with C refusing earlier.
5. **A written failure case and cure** (U-007): development moves while the prep PR waits; it fails closed at line 4 and a rerun converges to the same files (variant-3, Risks). Neither other variant states a cure.
6. **A cross-phase test** (U-008): run `apply` on a fixture, feed it to the real line-4 test, so the copies of the prep rule cannot drift. B accepts drift with a shared case list; A accepts three copies.

##### Weaknesses of the other two (with evidence)
**A.** (a) Its `propose` level rule (Breaking = MAJOR) is contradicted by 6.1.0: the 6.1.0 section holds a `### Breaking:` heading (CHANGELOG line 150, per diff-analysis) and shipped as a minor. A softens it to a `WARN` (variant-1, "How the version is proposed"), but a wrong default shown to the owner is still wrong advice. (b) The model types the two version edits and the cut; B's own reason applies: "a wrong edit is silent" (variant-2, Prep). (c) `next: /sc:release-testing` carries no sha, so the tip trap stays (A-005). (d) The drift list of up to 20 files is unpinned noise (variant-1 UNVERIFIED).
**B.** (a) No prep `state`: after the prep PR merges nothing prints the merged commit, so step 6 runs `/sc:release-testing` on the tip. (b) The version answer lives in chat (X-004). (c) No command means no routing row and no never-as-worker entry; a coordinator can start testing first and only the late refusal stops it. (d) B's own Registration list leaves open whether `check` needs a Generator-Constraint section and whether `scripts/` is covered by the identity scan (variant-2 UNVERIFIED), so part of its saving is unproven. (e) The `release_pending` and double-cut rules live only in page prose and one script.

##### Concessions
- B is right that packaging saves at most about one typed line; my "about three" (C-012) is a guess and the weakest number in my spec.
- B is right that a heading-count rule must not pick the version. My `propose` prints counts and three candidates and the model reasons, which already matches B.
- A is right that a shared "release is ready" predicate is not worth a cross-skill dependency (X-006); my cross-phase test is a test, not shared code.
- My `apply` runs `gen_retired_install_data.py` inside the script (UNVERIFIED that `uv run` works in a skill session). If not, that leg becomes a typed line.
- Every size is an estimate; nothing exists as code (design-facts F7).

##### Shared assumptions
- **A-001 (owner types every phase): QUALIFY.** The shared context says "Agents run all of this. A person decides only: go or no-go, approving the release PR" (00-SHARED-CONTEXT.md line 15). Every boundary still holds an owner act, so a chain stops at each; but "types" should read "starts or relays". Condition: if an agent starts the next phase, the `next:` line must be exact and carry the sha (C's does).
- **A-002 (a fresh session follows `next:`): QUALIFY.** Holds only if each phase re-reads state first (all three do) and a `next:` line without a 40-hex sha is never replayed (variant-3, operator rule; U-011).
- **A-004 (prep branch holds the tip, pr-submit accepts the head): QUALIFY.** C's `stale_base` refuses a branch lacking the tip. The pr-submit head binding is UNVERIFIED in all three.
- **A-005 (testing picks the prep merge, `[Unreleased]` empty): REJECT as stated.** RT's default is the tip (line 48) and line 4 refuses non-empty `[Unreleased]` (lines 71-73). It holds only if `--commit <prep merge sha>` is passed. C pins it, A mentions it, B does not.
- **A-006 (closed designs change almost nothing): ACCEPT.** The edits are a `next:` key, a refusal sentence, a routing row. One condition: whether `templates/result.md` can take a `next:` key is UNVERIFIED (A-003).
- **A-007 (prep needs something deterministic): ACCEPT.** The 6.1.0 prep touched 7 files with drift (prep-facts, as cited by variant-3), and a double cut is silent. A page-only prep is cheaper only if the owner accepts that risk.

##### Point-by-point
| point | best variant | confidence | reason |
|---|---|---|---|
| X-001 own command or not | B | 60 | Owner wants the smallest design; script plus page closes the gap. C second: worth it only if the routing row and never-as-worker entry matter. |
| X-002 script writes files | C | 70 | A rerun must converge; B's 3-file `apply` is nearly as good. |
| X-003 level from headings | B | 85 | The 6.1.0 counter-example is verified; print facts, pick nothing. |
| X-004 where the confirmation lives | C | 80 | A command-line argument survives a restart; a chat reply does not (A agrees). |
| X-005 page-only prep acceptable | C | 65 | A double cut and placeholders are silent; B's script covers most of it. |
| X-006 shared readiness rule | A | 60 | Three copies of four reads beat a cross-skill dependency; add C's one fixture test. |
| C-002 what the script does | B | 60 | Writes 3 files only; C's notes scaffold and generator call are extra surface. |
| C-003 where the script lives | B | 55 | `scripts/merged_pr_log.py` with a test folder is a precedent; C's folder only pays off with its own command. |
| C-004 how the version is proposed | B | 85 | Facts and candidates, the model reasons. |
| C-005 how the owner confirms | C | 80 | The argument, not chat. |
| C-006 early check vs later gates | A | 60 | Copy token names, no shared code; add C's fixture test. |
| C-008 where the chain is documented | A | 60 | The four-row page table with a page-test row is the only pinned form, for one row of cost. |
| C-011 what `next:` carries | C | 85 | A full 40-hex sha avoids the tip trap (RT lines 71-73). |


## Round 2: Rebuttals

### Variant A Rebuttal

##### Responses to the criticisms of my variant
Keys: A, B, C = the three variants; DA = diff-analysis.md; RT, RL = the closed release-testing and release designs; WC = `src/superclaude/core/WORKER-CONTRACT.md`; PAGE = `docs/developer-guide/release-procedure.md`; R1-B, R1-C = their Round 1 files.
1. **"A's level rule (any Breaking means MAJOR) is wrong for 6.1.0" (B, C). Concede, no defence.** `CHANGELOG.md` line 150 is a `### Breaking:` heading inside 6.1.0 (line 146), which shipped as a minor. `propose` should print the two counts and three candidate versions and name none. That is already B's and C's text, so the point is closed.
2. **"A's drift list of up to 20 files is noise" (B, C). Concede, and I measured it.** `git grep -l -F "6.1.0"` outside `CHANGELOG.md`, `docs/releases`, `.dev` and `docs/testing` returns 54 files today (my run), mostly honest "since 6.1.0" mentions, so a capped list shows an arbitrary first 20. The real drift is three named files (prep-facts line 18): `CLAUDE.md`, `docs/getting-started/upgrading.md`, `tests/observe/golden_release1_surface.json`. Cure: a fixed three-path list or one page sentence, not a scan.
3. **"A leaves the changelog cut to the model, and a typed cut can double" (C, B). Mostly answered by the file itself.** `## [Unreleased]` is line 5 and `## [6.1.0]` is line 146 (`CHANGELOG.md`), so the cut is ONE inserted heading line (plus a notes-link line) under line 5. The entries stay where they are and become the new section; the model retypes nothing. A writing `apply` would automate three one-line edits. A double cut is caught by one more `check` leg: exactly one `## [X.Y.Z]` heading. I accept that leg (my Round 1 Concession 3).
4. **"A adds typed lines" (R1-B, Weaknesses of A, first bullet). Wrong, shown by counting.** A's walk-through (variant-1, steps 2, 3, 5, 6, 8, 9, 11, 12) has 8 slash lines. B's walk-through (variant-2, steps 6, 7, 10, 11, 13, 14) has 6 slash lines plus 2 chat lines at prep (steps 1 and 2: "prepare the next release", `prepare 6.2.0`). Both are 8 owner lines; the typed go and the go or no-go are the same in both. B's "6" leaves out its own two prep chat lines.
5. **"7 to 8 registration kinds for a 66-line-sized protocol" (B, C). Fair; the number is now firmer** (New evidence item 3). The plugin-mirror question I left UNVERIFIED is answered: no mirror needed.
6. **"A's `next:` carries no sha, so the tip trap stays" (C). Fair, but the fix both C and I wrote does not work as written.** See New evidence item 5: the merge sha does not exist yet when prep prints its `next:` line.
7. **"A's `check` catches a slip only after the fact" (C). Misleading.** "After" means after the model's edit and before the commit (variant-1, walk-through step 3: edits, retire generator, `check`, commit, pr-submit). A slip costs one more edit, not a merge and a second PR.

##### Updated view of B and C
- **B moved toward A and C.** R1-B Concessions: adopt the version as an argument, adopt C's pinned sha, and take A's worktree-first step. R1-B also calls `apply` "a convenience" and `check` "the core" (Shared assumptions, A-007). That leaves B's real difference as one thing: no slash command. B names its own weakness: "an agent can skip the page" (R1-B, Concessions bullet 3).
- **C moved toward B.** R1-C Position: "If the owner judges those not worth a command, B is the right fallback, not A", and its X-001 vote is B at 60. C also drops its "about three typed lines" guess and its heading-based version pick. C's remaining own ideas are the `apply` that converges and the `state` word.
- **So the field is 1 for a command in A's shape (me, 60 percent in Round 1), 1 for a command in C's shape (fallback B), 1 for no command.** Two of three name B the safe fallback. I take that seriously: my Round 1 case rested on "no skill owns prep", and B and C both answer it with an early `check` that runs before the PR.
- **B is right that the early check, not the command, is what closes the real gap.** The refusal at RT's `promote.sh check` line 4 fires after the owner merged a prep PR, and `release` keeps its own `SOURCE_TAGS` leg that fires after a 15-hour test round (RL line 148, stop `PREP`; RL line 238, "Release keeps both `PREP` legs"). Both A and B put the same legs in a script that runs before the PR. The command is not what gives the owner that.
- **C is right that the write path is where a design gets expensive, but its own evidence is thin.** C's `apply` also runs the retire generator and scaffolds notes (R1-B Weaknesses of C, C's Prep) while the generator run is UNVERIFIED inside a skill session (R1-C Concessions). The one thing C's `apply` does that matters (an exact cut) is one inserted line, as shown above.

##### New evidence
1. **Cost to the owner per clean release: equal.** Counted from the two walk-throughs: A = 8 slash lines, B = 6 slash plus 2 chat lines; both = the same hand merges (prep, promotion, release, merge-back; B also lists the post-release docs PR), one typed go, one go or no-go. A command saves the owner nothing and costs the owner nothing per release. The only owner cost is one-time: build and upkeep (item 3).
2. **Can an agent that only has the routing guide find page-plus-script prep? Not today, and only after one added sentence.** `grep -rn release-procedure src/superclaude --include=*.md` finds nothing: the installed guide `src/superclaude/core/HOW-WE-WORK.md` points at no release page (its `docs/` paths are only example documents for user projects). The page is reachable from `CLAUDE.md` line 135, `CONTRIBUTING.md` line 74 and 3 docs files; RL PR A edits the first two (RL line 218). Once found, it is followable: Steps 1 and 2 are 6,908 bytes of a 21,174-byte page (lines 28 to 105), about the size of `sc-sweep-protocol`'s SKILL.md (7,684 bytes). The guide already carries maintainer-only text ("Where changes go (maintainers)", HOW-WE-WORK line 265), so one sentence naming the page is allowed. B needs that sentence; A needs a routing row. Both need the plugin byte copy and level-table copy of HOW-WE-WORK that follow any edit (`src/superclaude/commands/README.md` lines 7 to 9).
3. **Registration, counted.** Only A adds: command file and its test; skill folder (3 files) and its test; the never-as-worker line `WORKER-CONTRACT.md` line 24, its developer-guide mirror (named by RL line 218, not opened) and the `NEVER_AS_WORKER` tuple (`tests/skills/test_worker_contract.py` line 979); `_OTHER_COMMANDS` (`tests/core/test_how_we_work_routing_table.py` line 27); `_POST_REFRESH_ADDITIONS` (`tests/recommend/test_routing_refresh.py` line 37); `docs/user-guide/commands.md` section and index row; write-verb audit rows. About 10 touch points. No plugin mirror: `src/superclaude/commands/README.md` line 9 lists six parity-tested commands, and `plugins/superclaude/commands/` has 23 files with no `sweep.md` or `issue.md`. Only B adds: `scripts/release_prep.py`, `tests/release_prep/` (precedent `tests/merged_pr_log/` holds `test_merged_pr_log.py` and fixtures), page-test rows in `tests/docs/test_release_procedure.py`, and the "PR D lands before PR A" order. About 4 touch points. Shared: routing text, CHANGELOG entry, RT refusal edit, `next:` key, script tests. Net: A costs about 6 more mechanical touch points, all copied from `/sc:closeout`.
4. **A command does not give a coordinator a way to dispatch prep.** WC line 24: never-as-worker commands "are never dispatched as workers and get no `--unattended` mode", and A makes prep one. So both A and B start prep the same way: a person or coordinator launches an agent with a prompt (A step 1 `--prompt "run /sc:release-prep"`, B "prepare the next release"). My Round 1 line "an agent with no prep command has only a page written for a person" is true but weak: a prompt that names Step 2 and the script gives the same agent the same text.
5. **The pinned sha cannot be printed by prep itself.** The prep merge commit exists only after the owner merges, but `next:` is printed before. RT line 48 defaults `X` to the development tip, and `check` line 4 (RT lines 71 to 73) refuses a tip with `[Unreleased]` entries. A closed, cheap cure exists with no new subcommand: the refusal text (RT line 79 says "A refusal prints what to do") adds "if development moved since the prep merge, rerun with `--commit <prep merge sha>`", and `check --ref origin/<development>` prints that sha after the merge. C's `state` word is the same read under another name.
6. **Refusal text can name either.** RT line 79 already says "release-prep is not merged on `X`". It can end with a command (A: `/sc:release-prep X.Y.Z`) or with a runnable line (B: `uv run python scripts/release_prep.py check X.Y.Z`, plus "Step 2 of the release page"). B's form tells the agent the exact failing leg without a skill lookup. Small edge to B. It still fires after the prep merge, so the early `check` is what saves a 15-hour round.

##### Where the three variants now agree
No more debate is needed on these (each stated or conceded in at least two Round 1 files, and checked above where it rests on a fact):
- Four phases, three closed commands unchanged, no pipeline command, no modes, `next:` lines as the chain (DA C-001; all three).
- The version is never picked by a heading rule. `propose` prints counts and three candidates; the model names one with a reason; the owner decides (CHANGELOG lines 146 to 150; A conceded, B and C wrote it).
- The owner's version is an argument (command line or script argument), never a chat reply that dies in a restart (A and C always; B conceded, R1-B Concessions).
- A `next:` line is a hint, not state. Every phase re-reads GitHub and git on a cold start (A-002, QUALIFY in all three).
- Testing must be able to run on the exact prep merge commit, not an unlabelled tip: `--commit <40-hex sha>` appears in the refusal text and in the post-merge read (A-005, REJECT or QUALIFY in all three). How the sha is printed is item 5 above.
- An early check before the prep PR is worth code, because RT's refusal and RL's `PREP` stop both fire late (A-007; all three).
- No shared "release is ready" predicate across skills. Three copies of the same four reads, with a trigger to extract (X-006; A and C, B accepts copies).
- Prep runs in a worktree that a person or coordinator made with an agent; no session makes its own (A step 1; C's `stale_base` and `dirty` refusals; B concedes A's step is better).
- The prep PR goes through `/sc:pr-submit --monitor 3`, not frozen (page item 6, line 67; prep-facts; all three).
- The `SOURCE_TAGS` leg stays in RL `PREP` as well, because a fix PR enters staging without passing prep (RL line 238; A and B).
- The heading counts and the old-version drift list are not code that decides anything; at most a fixed three-path drift list.

##### Still disputed
1. **Does prep get its own command (X-001, C-003)?** My Round 1 said A at 60. After counting, my final is **no command, page plus a repo script (B's placement), 55 percent.** Reasons: the owner's lines are equal (item 1); a never-as-worker command cannot be dispatched by a coordinator anyway (item 4); the refusal text and the routing sentence can carry the pointer (items 2 and 6); A costs about 6 more touch points (item 3). What would flip me back: B's own trigger, an agent that skips the page and starts testing twice (R1-B, Deliberately left out). The upgrade is cheap because the script is the same. Whether a skill may call a repo `scripts/` file is UNVERIFIED. C's view (command, if any) and A's old view are the 45 percent.
2. **Does the script write files (X-002)?** My final: **no `apply`, 65 percent.** Two one-line version edits and one inserted heading are easy for the model, and `check` runs before the commit and has a duplicate-heading leg. C (70 percent for writing) and B (60 percent) disagree. Flip trigger from A's own file: a wrong version place reaches the owner twice (variant-1, Deliberately left out).
3. **Where the script lives (C-003).** If there is no command: **repo `scripts/release_prep.py` with `tests/release_prep/`, 70 percent** (precedent `scripts/merged_pr_log.py` and `tests/merged_pr_log/`, both exist). If a command is chosen anyway: the skill folder, as closeout does.
4. **Where the chain is documented (C-008).** My final: **one sentence in the routing row RL already adds, plus the `CLAUDE.md` line 135 text RL PR A already edits; drop my four-row page table, 55 percent.** The table needs a page-test row and an edit to RL PR A; the sentence needs neither. The table is better only if the owner reads the page, not the guide.
5. **Drift files.** Only A listed them. Final: **one page sentence naming the three files, no script scan, 65 percent.** Unpinned drift stays unpinned (B's call), but the owner sees the names.

##### Smallest design I would ship
1. **Placement:** prep stays Steps 1 and 2 of the release page, run by an agent in a worktree a person or coordinator made with an agent (A step 1). No new command, skill or never-as-worker entry.
2. **Script:** `scripts/release_prep.py` with two read-only subcommands, `propose` and `check X.Y.Z [--ref <ref>]`, about 100 lines (UNVERIFIED, nothing built); it writes nothing and makes no `gh` call except reading tags.
3. **`propose`:** current version, newest remote tag, the two heading counts, three candidate versions, the refusals `not_merged_back`, `dirty`, `not_from_development`, `release_pending`. It picks nothing.
4. **`check`:** the three version places agree, `[Unreleased]` empty, exactly one `## [X.Y.Z]` heading, tag absent, `SOURCE_TAGS` holds the newest tag, notes file has no template token. With `--ref` after the merge it also prints the merge sha.
5. **Edits by the model:** two one-line version edits and one inserted changelog heading, then the typed page lines (notes, retire generator, `git add`, commit, `/sc:pr-submit --monitor 3`), then `check` before the commit.
6. **Version:** the owner states `6.2.0` in the launch prompt and the script takes it as an argument; nothing waits in chat.
7. **Chain:** `next:` lines (RT result template ends `next: /sc:release X.Y.Z`; RL ends `next: /sc:post-release vX.Y.Z`); one sentence in the routing row and `CLAUDE.md` line 135 gives the order.
8. **Refusal:** RT line 4 text names `uv run python scripts/release_prep.py check X.Y.Z` and the hint `--commit <prep merge sha>` if development moved.
9. **Tests and landing:** `tests/release_prep/` (stub git, one test per refusal and per check leg), page-test rows for the fenced lines, script PR lands before RL PR A.
10. **Promotion trigger:** move it into a closeout-shaped command only if an agent skips the page twice; the script then moves into the skill folder with small path edits (UNVERIFIED).

What this gives up against A as written: a fixed result block and a named stop table for prep, and a prep row of its own in the routing guide.

### Variant B Rebuttal

Keys: A, B, C = the three variants; DA = diff-analysis.md; RT, RL = the closed release-testing and release designs; WC = `src/superclaude/core/WORKER-CONTRACT.md`; PAGE = `docs/developer-guide/release-procedure.md`; R1-x, R2-A = Round 1 files and A's rebuttal.

##### Responses to the criticisms of my variant
1. **"Nothing routes an agent to the page, and the brief says no skill owns it" (R1-A Weaknesses; R2-A New evidence 2). Half true, and I do not wave it away.** True: `grep release-procedure` over `src/superclaude` finds no hit, and `HOW-WE-WORK.md` has release rows only for split and post-release (lines 236, 237, 352, 353, read here). Not true that no route exists: the page is linked from `CLAUDE.md` line 135 and `CONTRIBUTING.md` line 74 (grep, this run), and `CLAUDE.md` is loaded in every session in this repo, which is the only place prep can run (it edits this repo's `pyproject.toml` and `CHANGELOG.md`). The brief says "done by hand today, no skill owns it" (brief 05 line 7). That describes today and sets no requirement. But its success list asks "which skill or mode runs it" for each phase (seed-brief, Success Criteria), so my honest table entry is "none: a page and a script". That is a real cost, and the cheap routes below only reduce it.
2. **"A late refusal costs the owner a merge and a second PR" (R1-A X-005).** Narrower than claimed. RT D3.2 says `check` "changes no remote and no ref" and `open` runs it "before anything is written" (RT design, D3.2 heading). A skipped prep therefore costs one refusal and no write. Only RL's `SOURCE_TAGS` leg fires late (after testing, RL `PREP` row), and B's `check` runs that leg before the PR. R2-A agrees: "the early check, not the command, is what closes the real gap".
3. **"B's 6 typed lines leave out 2 chat lines" (R2-A item 4). A is right; I withdraw "A adds typed lines".** Count from the walk-throughs: A 8 slash lines; B 6 slash plus 2 chat lines; C 9 slash lines (prep three times: steps 1, 2, 5; testing 2; release 3; post-release 1) plus a pasted 40-hex sha. With the version given in the first request (my R1 concession) B is 6 plus 1. Equal within one line: packaging saves no typing, which was my point.
4. **"B's `apply` is more than needed" (R2-A item 3 and Still disputed 2). Conceded.** `CHANGELOG.md` has `## [Unreleased]` at line 5 and `## [6.1.0]` at line 146, and PAGE Step 2 item 3 says to move the entries "into a new `## [X.Y.Z] - YYYY-MM-DD` section directly below it", so the cut is one inserted heading plus a notes link line. A model does that, and `check` (with a duplicate-heading leg) catches a slip before the commit. I drop `apply`. A's own flip trigger stands: a wrong version place reaches the owner twice.
5. **"The version answer lives in chat and a restart loses it" (R1-A, R1-C X-004). Conceded in R1, and the loss is small.** Before the first edit nothing is written, so a restart costs one retyped line. After the first edit the working tree is the state (`pyproject.toml` differs from the newest tag), so `propose` can print `PREP_IN_PROGRESS version=X`. The version is an argument of the script in all later calls.
6. **My R1 point "A and C ship a repo-only command to every project" is weak. Withdrawn.** `/sc:worktrees` is already a repo-specific command that stops with a message when its script is missing (New evidence 5).
7. **"B has no pin from prep to testing" (R1-C, A-005). Conceded in R1; the mechanism is New evidence 3.**

##### Updated view of A and C
- **A moved to my placement, and its evidence holds.** R2-A final: no command, repo `scripts/release_prep.py`, no `apply`, drop the four-row table. I re-opened its three reasons: (a) typed lines are equal (above); (b) WC line 24 says never-as-worker commands "are never dispatched as workers and get no `--unattended` mode", so a command does not let a coordinator start prep, a launch prompt does that either way; (c) about 10 registration touch points for A (WC line 24, its test tuple near `tests/skills/test_worker_contract.py` lines 978 to 990, `_OTHER_COMMANDS` at `tests/core/test_how_we_work_routing_table.py` lines 26 to 37, and the rest). All three hold.
- **Two A statements I do not accept.** (i) R2-A item 4 says `check --ref origin/<development>` "also prints the merge sha". A ref gives the development tip, and the tip is the commit that may hold newer `[Unreleased]` entries (A-005). It does not pin the prep merge. (ii) A says the real drift is three files. I grepped today: `CLAUDE.md` has 0 hits for `6.1.0`; `docs/getting-started/upgrading.md` line 8 still names `v6.1.0`; the golden json has 5. So two live files, and prep-facts line 18 itself says "nothing pins them". A page sentence adds nothing a test would not.
- **C stands as the third voice, mostly as a fallback.** R1-C Position says B, not A, is the right fallback, and its X-001 vote is B at 60. What survives of C: the full 40-hex pin, the rule "never replay a `next:` line with no sha" (R1-C U-011) and convergence. What does not: 9 slash lines, about 10 touch points, and an `apply` that runs the retire generator inside a skill session, which R1-C lists as UNVERIFIED. C goes last and will likely defend `state` and `apply`; my answer to `state` is the PR-number lookup in New evidence 3.

##### New evidence
1. **A session with only the routing guide, asked to start prep with no command.** It finds `/sc:post-release` (lines 237, 353) and `/sc:release-split` (236) and nothing about prep, tests or release: those rows come only with RL PR A (RL line 218 adds a lifecycle row). So today it cannot start prep from the guide at all, with or without a command. After RL PR A, the row B edits carries the order and one runnable line. The routing test accepts shell code spans inside a row: `_non_slash_command_spans` skips spans that start with a non-slash word (`tests/core/test_how_we_work_routing_table.py` lines 212 to 222), and only `/sc:` tokens must exist as files (lines 205 to 209). So a row step `uv run python scripts/release_prep.py propose` should pass; exact row text UNVERIFIED (nothing built).
2. **RT's `version_not_ready` text can name the page and a script command.** RT D3.2 line 4 already says "(release-prep is not merged on `X`)" and the section says "A refusal prints what to do" (RT design lines 73 to 79). Text B adds: "see Step 2 of docs/developer-guide/release-procedure.md; run `uv run python scripts/release_prep.py check X.Y.Z`; if development moved after the prep merge, rerun with `--commit <sha from check X.Y.Z --pr <n>>`". Limit: the script exists in a worktree only if it is recent, the page always; UNVERIFIED (not built).
3. **How the prep merge sha reaches testing.** Prep cannot print the sha (the merge has not happened), but it does know the PR number `<n>` when pr-submit opens it. So: `check X.Y.Z --pr <n>` reads `gh pr view <n> --json state,mergeCommit` (read-only) and prints `PREP_MERGED commit=<40hex>`; prep's last line says "merge PR <n>, then `/sc:release-testing --commit <that sha>`". That pins by an immutable number, needs no title search (C's `state` searches by fixed title) and no extra prep rerun. A git-only fallback: a GitHub merge commit holds the PR title in its body (merge `9163005a0`, PR 1306: body "docs(branch-protection): draft decision record..."), so `git log --first-parent --merges --grep '<title>'` finds it. Neither was run on a prep PR; none exists in the new model, and the 6.1.0 history (squash, revert) cannot test it. About 10 script lines.
4. **Where `scripts/` Python helpers are documented and tested.** `scripts/README.md` is 36 lines and lists no helper (sections: Installing, Version Management, Troubleshooting, Security). Each helper documents itself in its module docstring (`merged_pr_log.py` lines 1 to 25; `gen_retired_install_data.py` lines 1 to 20, with the run lines) and has its own test folder: `tests/merged_pr_log/`, `tests/worktree_cleanup/`, `tests/complexity_facts/`; the generator is covered by `tests/cli/test_install_retired_files.py`. Page lines are pinned one row each by `_REQUIRED_COMMANDS` (`tests/docs/test_release_procedure.py` lines 19 to 50). So B's layout (docstring, `tests/release_prep/`, page-test rows, no README row) is the repo habit.
5. **A command may call a repo script; the thin-command upgrade has a precedent.** `src/superclaude/commands/worktrees.md` (93 lines, no skill) runs `uv run --no-project python scripts/worktree_cleanup.py` (line 53) and stops with a message when that script is not at the checkout top (line 46). That answers A's UNVERIFIED. It also prices the upgrade: even with no skill, `/sc:worktrees` sits on the WC line 24 list, in `_OTHER_COMMANDS` and in the test tuple, so a thin prep command costs about 7 touch points against A's 10 (it saves only the skill folder and its test).
6. **Cost, counted.** B (shipped form): 6 slash lines plus 1 launch prompt; new touch points `scripts/release_prep.py`, `tests/release_prep/`, page-test rows (about 3), plus small edits to RT refusal text and result template, the RL lifecycle row, `CLAUDE.md` line 135, `CHANGELOG.md`. A: 8 slash lines, about 10 touch points. C: 9 slash lines plus a pasted sha, 8 registration items (R1-C Registration) with 3 new test files.

##### Where the three variants now agree
No more debate is needed on these (each stated or conceded in at least two files; facts re-checked above):
- Four phases; the three closed commands stay separate; no pipeline command, no modes; `next:` lines are the chain (DA C-001).
- The tool never picks the version: counts and three candidates, the model names one, the owner decides (CHANGELOG lines 146 to 150; A conceded, C and B wrote it).
- The owner's version is an argument, not a chat reply that dies in a restart (A, C, and B since R1).
- A `next:` line is a hint; every phase re-reads GitHub and git on a cold start (A-002, QUALIFY in all three).
- Testing must run on the exact prep merge commit, passed as `--commit <40hex>`, not on a bare tip (A-005, REJECT or QUALIFY in all three). Only the way the sha is found still differs.
- The early check is worth code because RT line 4 and RL `PREP` both fire late; RL keeps its `PREP` legs (RL line 238, "Release keeps both `PREP` legs").
- No shared "release is ready" predicate across skills (X-006).
- Prep runs in a worktree that a person or coordinator made with an agent; the session never makes its own (CLAUDE.md worktree rule).
- The prep PR goes through `/sc:pr-submit --monitor 3`, not frozen (PAGE line 67; prep-facts).
- The chain is documented by one sentence in the routing row RL already adds plus `CLAUDE.md` line 135, not by a page table (A dropped the table in R2-A; C-008).
- Placeholder tokens in the notes file are checked inside a read-only `check`, not by a script exit code that carries an agent task.

##### Still disputed
1. **Does prep get its own command (X-001, C-003)?** Final: **no command now, 60 percent.** A is at 55 for the same answer, C holds for a command with B as fallback. What would flip me: an agent skips the page and starts testing twice (refusals catch it, but it shows the page is not read), or the owner says "which skill runs prep" is a hard requirement of the brief. Then the cheaper upgrade is a thin command with no skill, modelled on `/sc:worktrees` (about 7 touch points), not A's skill (about 10) or C's.
2. **Does a script write files (X-002)?** Final: **no `apply`, 60 percent** (I moved; A is at 65 for the same). C is at 70 for writing, because a typed cut can double. My answer: the cut is one inserted line, `check` has a duplicate-heading leg and runs before the commit, and C's `apply` also scaffolds notes and runs the generator, which is UNVERIFIED inside a skill session (R1-C Concessions). Flip trigger as A wrote it: a wrong version place reaches the owner twice.
3. **How the prep merge sha is found.** Final: **`check X.Y.Z --pr <n>`, 65 percent.** A's `--ref` prints a tip, which does not pin. C's `state` needs a title search and a typed prep rerun after the merge (a typed line, R1-B). RT's refusal text carries the hint as a fallback in all versions.
4. **Where the version is first stated.** Final: **either the launch prompt or one chat reply before the first edit, then an argument, 70 percent.** A and C want the argument from the first line; the difference is one line and no state is lost before the first write (Responses 5).
5. **The drift list (U-005, C-007).** Final: **leave out, 60 percent.** Two live files today, unpinned, and a sentence on the page would go stale; pin it with a test or leave it. A now offers a page sentence; C and B omit it.
6. **Script language and place.** Final: **Python in repo `scripts/`, 75 percent, while there is no command.** C's shell script in a skill folder only makes sense with a skill. If a thin command is added later, the script stays in `scripts/` as `/sc:worktrees` does.

##### Smallest design I would ship
1. **Placement:** prep stays PAGE Steps 1 and 2, run by an agent in a worktree a person or coordinator made with an agent. No command, skill or never-as-worker entry.
2. **Script:** `scripts/release_prep.py` (Python, `uv run`), two read-only subcommands, about 100 lines (UNVERIFIED, nothing built); tests in `tests/release_prep/`, one test per refusal and per `check` leg, stub git and stub `gh`.
3. **`propose`:** current version, newest remote tag, heading counts, three candidate versions (picks none), `PREP_IN_PROGRESS` if the working tree already differs, refusals `not_merged_back`, `release_pending`, `dirty`, `not_from_development`.
4. **`check X.Y.Z [--pr <n>]`:** three version places agree, `[Unreleased]` empty, exactly one `## [X.Y.Z]` heading, tag absent, `SOURCE_TAGS` holds the newest tag, notes file has no template token; with `--pr` after the merge it prints `PREP_MERGED commit=<40hex>`.
5. **Model edits:** two one-line version edits and one inserted changelog heading; the typed page lines (notes, retire generator and its `--check`, `git add`, commit, `/sc:pr-submit --monitor 3`) come after `check`.
6. **How the chain is documented:** PAGE Steps 1 and 2 carry the script lines, each pinned by a `_REQUIRED_COMMANDS` row; one sentence in the lifecycle routing row RL adds; `CLAUDE.md` line 135 and `CONTRIBUTING.md` line 74 name prep; the script keeps its usage in its docstring.
7. **Hand-off to testing:** prep's last line is `next: merge PR <n>, then /sc:release-testing --commit <sha from check X.Y.Z --pr <n>>`; RT's `version_not_ready` text names PAGE Step 2, the `check` command and the same hint; testing's result block ends `next: /sc:release X.Y.Z`.
8. **Landing:** script, tests and page rows in one PR that lands before RL PR A (the page test pins the script lines); RT and RL edits are text only.
9. **Upgrade trigger:** an agent skips the page twice, then add a thin command like `/sc:worktrees` that runs the same script.

What this gives up against A or C as written: a fixed result block and named stop table for prep, a prep row of its own in the routing guide, and the owner-facing word "command" for the first phase.

### Variant C Rebuttal

Keys: A, B, C = the three variants; RT, RL = the closed release-testing and release designs; WC = `src/superclaude/core/WORKER-CONTRACT.md`; PAGE = `docs/developer-guide/release-procedure.md`; R1-x, R2-x = Round 1 and Round 2 files. Lines I ran this turn are marked "ran".

##### Responses to the criticisms of my variant
1. **"C is the biggest build: SKILL.md 80, command 70, `prep.sh` 140, 8 registration kinds" (R1-A, R1-B, R2-B). Conceded, and I now drop the command.** R2-A counts about 10 touch points for a command and skill; R2-B shows even a thin command with no skill (`/sc:worktrees`) still needs about 7. My R1 said B was the fallback; the counts below make it the answer.
2. **"The fixed-title PR lookup is untested" (R1-B; my own UNVERIFIED). Tested, and my R1 form was wrong.** Ran: `gh pr list --search 'chore(release): sync master back in:title'` returns `[]`, although PR 1223 has exactly that title. The same phrase in quotes, or plain words, returns 1223, 1237 and 1250 (the search is fuzzy: 1237 and 1250 carry a suffix). So the lookup needs the quoted phrase plus an exact title match on the client side.
3. **"`apply` runs the retire generator inside a skill session: UNVERIFIED" (R1-B, R2-A, R2-B). Partly settled, then moot.** Ran, in this fresh worktree with no `.venv`: `uv run --no-project python scripts/gen_retired_install_data.py --tag v6.0.0 --check` finished in 0.84 s and printed "out of date" (one tag only, so that is the right answer; exit code not captured). The generator runs with no install. It stays a typed page line (PAGE item 5, lines 58 to 66), not script work, because I drop `apply`.
4. **"A typed cut can double" was my case for `apply`; R2-A answers it and I accept.** PAGE item 3 (line 56) says move the entries under a new heading "directly below" `## [Unreleased]`: one inserted heading line plus a notes link. A named `check` leg (exactly one `## [X.Y.Z]` heading) catches a double. The risk that remains is a dropped entry, not a doubled one (New evidence 4).
5. **"The cross-phase test needs `promote.sh`, which is not built, so it is a fourth copy" (R1-A, R1-B). Conceded.** Until `promote.sh` exists the test is a fixture run against the copied token list; add the real line-4 run when it lands.
6. **"C types prep three times and pastes a sha: 9 slash lines" (R1-B, R2-B). Conceded.** The sha is a fallback, not a step (New evidence 1): RT line 48 defaults to the development tip, and line 4 refuses before anything is written when development moved.
7. **"The notes gate makes an exit code carry an agent task" (R1-B). Conceded with `apply`; the same leg moves into the read-only `check`.** "The placeholder list is not enumerated" (R1-A): ran a count over `docs/releases/v5.0.0.md`, `v6.0.0.md`, `v6.1.0.md`: 0 hits each for `X.Y.Z`, `YYYY-MM-DD` and capital-letter bracket tokens; the template `~/.claude/templates/workflow/changelog_template.md` has 9, 10 and 5. No false stop on three shipped files (small sample). The leg should print the matching line so a legitimate `X.Y.Z` in prose is easy to clear.
8. **"The drift list is missing from C" (R1-A, DA C-007).** Moot: A dropped its own list in R2-A (54 hits, mostly honest "since 6.1.0" text).

##### Updated view of A and B
Both moved to page plus a repo script with no command and no `apply` (R2-A Still disputed 1 and 2: 55 and 65 percent; R2-B: 60 and 60). From the backend lens I test that move on five questions, and it holds on each, with two gaps they both leave.
- **Idempotency of the edits.** Version lines: setting them is idempotent. Retire data: the generator is deterministic and `--check` writes nothing. Prep PR: found by exact title. Notes file: made once from the template. The changelog cut is the only one-shot edit; a rerun doubles it, and the `check` leg names that (`duplicate_heading`). So "rerun, then fix the first failing leg" converges. Gap 1: neither checks that no entry was lost in the move (New evidence 4).
- **What the operator sees at each stop.** A command gives a fixed result block; a page gives model prose between script calls. A and B print refusal tokens only inside script output. Gap 2: nothing makes every call end in one fixed line. One last line (`RELEASE_PREP <word> version=X next: <exact line>`) gives the operator the same shape a command would, in about 15 lines.
- **An agent that does not know the page exists.** The installed guide points at no release page: HOW-WE-WORK has release rows only for split and post-release (lines 236, 237, 352, 353, read). `CLAUDE.md` line 135 names the page in one clause. The real net is the refusal: RT `check` "changes no remote and no ref" and runs "before anything is written" (RT D3.2 heading), and RL `PREP` stops a tag (RL line 148). A skipped prep costs one refusal and one retry, never a wrong tag. A and B are right that this is bounded; the one costly case is a refusal after the owner merged, which only an early `check` removes.
- **Who starts prep.** A person or coordinator opens an Orca worktree with an agent and a prompt (project CLAUDE.md rule). That act is the same for a command and for a page; the prompt names Step 2 and the script.
- **Does a never-as-worker command that cannot be dispatched add anything?** Little. The brief guard reads only `Command:` lines and only in a session with a live Orca preamble (WC line 16); a governed work agent has no `Command:` lines, so "the brief guard has nothing to check" (WC line 23). Listing prep (WC line 24) fences a path nobody uses and adds about 7 to 10 touch points. A fixed result block and a routing name are its only gains, and both come cheaper (above, and one row in the RL lifecycle row). Confidence 70.

##### New evidence
1. **How the prep merge sha reaches testing.** Prep cannot print it: the merge does not exist yet (R2-A item 5 is right). Four reads give it after the merge. (a) `check --ref origin/<development>` gives the tip, which is the commit that may hold newer entries (default at RT line 48; check 4 of D3.2 at RT line 73), so it is no pin; B is right. (b) `gh pr view <n> --json mergeCommit`: ran on PR 1306, oid `9163005a0...` equals the local first-parent merge commit `9163005a0`. It needs the PR number, which is chat state. (c) The exact title, which PAGE item 6 (line 67) already fixes as `chore(release): prepare X.Y.Z`: `gh pr list --state merged --search '"chore(release): prepare X.Y.Z" in:title' --json number,title,mergeCommit` (quoted form ran fine on the sync PRs, which show `mergeCommit.oid`), then filter on the exact title. It is keyed by the version the owner already typed, so a restart loses nothing. (d) Git only: `git log --first-parent -S'version = "6.1.0"' -- pyproject.toml` ran and lists merge commits, but returned 3 hits (squash, revert, re-merge), so a script must stop on more than one. **Answer: RT `--commit <sha>` plus one post-merge read is enough; no `state` subcommand.** The consumer checks the pin anyway: D3.2 checks 2 to 4 (RT lines 69 to 73) refuse a sha not on development, already on staging, not ready or already tagged, so a wrong pick fails closed and the lookup need not be perfect. Choose (c); keep `--pr <n>` as an override for the ambiguous case.
2. **`check` in a fresh worktree needs no install, with one trap.** Ran in this worktree (no `.venv`): `uv run --no-project python scripts/gen_retired_install_data.py --help` took 0.09 s and made no `.venv`; the interpreter was Python 3.10.20, and `pyproject.toml` says `requires-python >=3.10`. So `tomllib` (3.11 and later) is not safe: read the version lines by regex; use the standard library only. The page's `uv run python` form (PAGE lines 62 and 63) would sync the project first (not run, UNVERIFIED cost). The top-level imports of `scripts/merged_pr_log.py` and `worktree_cleanup.py` are standard library (read), so the precedent holds. Trap: a worktree cut before the script landed lacks it; copy `/sc:worktrees`, which stops with a message when its script is missing (STOP rules paragraph of `worktrees.md`, read), and land the script PR on development before the first prep.
3. **Exact text for RT line 4 (RT line 73; the prose at line 79).** The current words say `## [Unreleased]` "still has entries (release-prep is not merged on `X`)". That is false in the very case that needs the pin: prep merged, development moved. Proposed, entries case (pyproject version V is above the newest tag): `REFUSE version_not_ready: on <sha7> pyproject.toml says V but '## [Unreleased]' still holds entries. If the prep PR for V is merged and development moved since, run 'uv run --no-project python scripts/release_prep.py check V --merged' and rerun '/sc:release-testing --commit <the sha it prints>'. If prep is not merged, follow Step 2 of docs/developer-guide/release-procedure.md and run 'uv run --no-project python scripts/release_prep.py check V'.` Tag case (V is already tagged): `REFUSE version_not_ready: tag vV exists, so no release prep is merged on <sha7>; start at Step 1 of the page with 'uv run --no-project python scripts/release_prep.py propose'.` The file-disagreement case keeps its text and adds the `check V` line. UNVERIFIED: nothing is built; exact wording needs the script's real flags.
4. **A data-integrity leg that A and B lack.** Both check that `## [Unreleased]` is empty and that one `## [X.Y.Z]` heading exists. Neither proves the entries moved intact. With `check X.Y.Z --base origin/<development>`, compare the lines under `## [Unreleased]` at the base with the lines under `## [X.Y.Z]` now, ignoring the notes link line. About 10 lines; UNVERIFIED, not built or run.
5. **The fork trap reaches the script.** PAGE line 26 and project CLAUDE.md require `--repo IronbellyOrg/IronClaude` on every `gh` call. The script derives the repo from the `origin` URL as RT Wave 0 does (RT line 52) and passes it; it never relies on gh's default.

##### Where the three variants now agree
Final list; each point is stated or conceded in at least two Round 2 files, and the ones that rest on a fact were re-checked above.
- Four phases; the three closed commands stay separate; no pipeline command, no modes; a `next:` line is a hint, never state.
- **No new prep command now.** Prep stays PAGE Steps 1 and 2 plus one repo script (A 55, B 60, C 60 percent). Promotion trigger: an agent skips the page twice, then a thin command like `/sc:worktrees` runs the same script.
- **The script is `scripts/release_prep.py`**, standard library, run with `uv run --no-project python`, tests in `tests/release_prep/`, two read-only subcommands (`propose`, `check`), no `apply`. It lands before RL PR A.
- The tool never picks the version (CHANGELOG lines 146 to 150): counts and three candidates; the owner's version is an argument, not a chat reply.
- `check` legs: three version places agree, `[Unreleased]` empty, exactly one `## [X.Y.Z]` heading, tag absent, `SOURCE_TAGS` holds the newest tag, notes file has no template token. RL keeps its own `PREP` legs (RL line 238).
- Testing must be able to run on the exact prep merge commit with `--commit <40-hex>`; the tip is not a pin; RT's refusal text carries the hint.
- No shared readiness predicate; three copies of the same reads (X-006). Prep runs in a worktree a person or coordinator made with an agent. The prep PR uses `/sc:pr-submit --monitor 3`, not frozen.
- The chain is one sentence in the routing row RL adds plus `CLAUDE.md` line 135; no page table; no drift scan.

##### Still disputed
1. **How the merge sha is found.** A: `check --ref` plus a hint (flawed, it gives the tip). B: `check --pr <n>` (65 percent). Me: `check X.Y.Z --merged`, keyed by the exact prep title, `--pr` only as an override. **Final: version-keyed, 55 percent.** The two differ by one lookup; either beats a `state` subcommand.
2. **Is the pin in prep's last line or only in the refusal and the post-merge read?** B puts `--commit <sha>` in prep's `next:`. **Final: prep's last line says "merge PR <n>, then `/sc:release-testing`"; the pin comes from the refusal text, or from `check --merged` when the owner asks, 60 percent.** The common case (development quiet) needs no sha, and a wrong run costs one refusal with nothing written. Flips if development moves in most releases.
3. **One fixed last line from every script call (mine alone).** `RELEASE_PREP <word> version=X next: <line>`, words `PROPOSED`, `REFUSED <token>`, `CHECK_FAILED <leg>`, `CHECKED_OK`, `PREP_PR_OPEN pr=<n>`, `PREP_MERGED pr=<n> commit=<sha>`, `PREP_AMBIGUOUS`. **Final: yes, 65 percent.** It is what stops a no-command design from having no stop vocabulary.
4. **The "no entry lost" leg (mine alone).** **Final: yes, 60 percent**, about 10 lines; drop it only if the owner wants fewer than 100 lines in total.
5. **Where the version is first stated.** A and I: the launch prompt or the first script argument. B: one chat reply before the first edit. **Final: argument, 65 percent**; nothing is written before the first edit, so B's loss is one retyped line.
6. **The drift files.** A: one page sentence. B and I: leave out. **Final: leave out, 60 percent.** B ran a grep: `CLAUDE.md` has 0 hits, so a sentence naming it would be wrong today (R2-B).
7. **A cross-phase test.** **Final: one fixture test of the `check` legs now; the real line-4 test once `promote.sh` exists, 55 percent.** A and B treat it as optional.

##### Smallest design I would ship
1. **Placement:** prep stays PAGE Steps 1 and 2, run by an agent in a worktree a person or coordinator made with an agent; no command, skill or never-as-worker entry.
2. **Script:** `scripts/release_prep.py`, standard library only, run as `uv run --no-project python scripts/release_prep.py`; `tests/release_prep/` with stub git and stub `gh`; it lands before RL PR A (UNVERIFIED: nothing built; about 110 lines).
3. **Writes:** nothing. `propose` prints counts, three candidates and refusals; `check X.Y.Z [--base <ref>] [--merged]` prints named legs, the no-entry-lost leg and, with `--merged`, the prep merge sha.
4. **Sha to testing:** `check X.Y.Z --merged` reads the merged PR with the exact title; RT's refusal text carries the exact lines of New evidence 3; testing runs `--commit <sha>` only when development moved.
5. **Output:** every call ends in one fixed line with a state word and a `next:` line.
6. **Chain:** `next:` lines; one sentence in the RL lifecycle row; `CLAUDE.md` line 135 names the prep step; no page table.
7. **Edits by the model:** two version lines, one inserted changelog heading and link, notes from the template, the generator, then `check`, commit, `/sc:pr-submit --monitor 3`.
8. **gh calls:** read-only, with `--repo` taken from `origin`; quoted title phrase plus an exact title match.
9. **Owner types:** the launch prompt with the version, the hand merge of the prep PR, then `/sc:release-testing` (with `--commit <sha>` only after a refusal).
10. **Upgrade trigger:** an agent skips the page twice; then add a thin `/sc:worktrees`-style command around the same script (about 7 touch points).

## Round 2.5: Invariant Probe (fault-finder, not an advocate)

Full table: `invariant-probe.md` (23 findings: 7 ADDRESSED, 16 UNADDRESSED; UNADDRESSED HIGH 2, MEDIUM 7, LOW 7). The two HIGH findings, checked by the orchestrator:
- INV-008 (HIGH): "prep is page Steps 1 and 2" is not a complete stop line. Today's Step 2 has nine items; items 7 to 9 open and merge the release PR (page lines 75 to 102). The release design rewrites Step 2 as "prepare the release in DEVELOPMENT" (RL section 14), so the wording is right only after that rewrite; today it is wrong.
- INV-020 (HIGH): the early check is advisory. If the model skips `check`, only RL `PREP` (after the test round) catches a stale `SOURCE_TAGS`, and nothing but the waivable row B1 looks at placeholder text in the notes (prep-facts "What the other pieces already check").
Spot-checks of other findings by the orchestrator: `git ls-remote --tags origin` lists `archive/pr-682-...`, `archive/pr-684-...`, `v3.9` and peeled `^{}` lines beside `v5.0.0`, `v6.0.0`, `v6.1.0` (INV-014 holds); merged prep PR titles vary (#349 `chore(release): 5.0.0`, #351 `chore(release): include #347 in 5.0.0`, #634 `... 6.0.0 version, changelog and release notes`, #657 `... 6.1.0 version, changelog, release notes and upgrade guide`) (INV-015 holds).

## Scoring Matrix

Winner = the approach the advocates ended on after Round 2 (A, B or C names the variant whose approach is used; "merge" means a combination). Confidence is the orchestrator's reading of the three final positions (R2 "Still disputed" and "Smallest design" sections).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 walk-through shape | not debated | 55% | No advocate addressed it; merge rule: A step 1 (worktree), B counts, C operator rule. Unresolved. |
| S-002 registration section | B | 70% | R2-A item 3, R2-B 6, R2-C 1 all count the command cost and drop the command |
| S-003 refusal vocabulary | split | 50% | A: named stop table (R1); C: one fixed last line (R2, 65%); B silent. INV-023 open. Unresolved. |
| C-001 packaging of the three phases | all | 95% | Unanimous: separate commands, no pipeline, no modes |
| C-002 script scope | A | 65% | Read-only, two subcommands; B and C dropped `apply` in R2 |
| C-003 script home | B | 75% | Repo `scripts/release_prep.py` with `tests/release_prep/`; precedent `scripts/merged_pr_log.py` |
| C-004 how the version is proposed | B | 85% | Counts and three candidates, no pick; A conceded (CHANGELOG lines 146 to 150) |
| C-005 how the owner confirms | A and C | 70% | Argument, not chat; B accepts either before the first edit |
| C-006 early check vs later gates | A | 60% | Copy token names, no shared code, plus one fixture test; INV-020 says keep RL PREP legs |
| C-007 drift files | B and C | 60% | Leave out; A offered one page sentence (dissent); B showed CLAUDE.md has 0 hits |
| C-008 where the chain is written | all | 70% | One sentence in the routing row plus `CLAUDE.md` line 135; A dropped the four-row table |
| C-009 session and worktree | A | 85% | Owner or coordinator makes the worktree with an agent; B and C concede |
| C-010 issue handling | not debated | 50% | Follows X-001 (no command, so no command issue); who files what was not argued. Unresolved. |
| C-011 what `next:` carries | A and C | 60% | Refusal text plus a post-merge read give the sha; B wants it in prep's `next:` line (dissent) |
| C-012 savings from a pipeline | B | 85% | Equal owner cost whatever the packaging (R2-A item 1, R2-B 3) |
| X-001 prep command or not | B | 60% | A 55, B 60, C 60: no command now; trigger: an agent skips the page twice |
| X-002 does the script write | A | 65% | No `apply`; the cut is one inserted heading line (CHANGELOG lines 5 and 146) |
| X-003 level from headings | B | 85% | Verified against 6.1.0 (line 150 Breaking, shipped minor) |
| X-004 where the version lives | A and C | 70% | Argument survives a restart |
| X-005 page-only prep acceptable | B | 60% | Yes with an early `check`; A conceded |
| X-006 shared readiness rule | A | 60% | Three copies, no shared code |
| A-001 owner types every phase | all QUALIFY | 80% | Value of separate commands is restart safety, not typing |
| A-002 `next:` is the chain | all QUALIFY | 80% | A hint, never state |
| A-004 prep branch off development | majority QUALIFY | 70% | pr-submit head binding UNVERIFIED |
| A-005 testing picks the prep merge | majority REJECT or QUALIFY | 85% | The tip is not a pin; `--commit <sha>` needed |
| A-006 closed designs barely change | majority ACCEPT | 65% | Edits are text; INV-020 adds one leg to RL PREP |
| A-007 prep needs something deterministic | all ACCEPT (narrowly) | 80% | Early read-only check, no writer |

## Convergence Assessment
- Points resolved: 24 of 27 (a point counts when at least 2 of 3 advocates ended on the same approach; unresolved: S-001, S-003, C-010)
- Alignment: 88.9% (0.889)
- Threshold: 75% (0.75)
- Status: CONVERGED on diff points; BLOCKED_BY_INVARIANTS until INV-008 and INV-020 (HIGH, UNADDRESSED) are resolved. Taxonomy gate: L1 covered by S-003 (A R1, C R2), L2 and L3 covered.
- Resolution of the invariant gate: at standard depth there is no Round 3, so the orchestrator resolves both in the refactor plan (RP-13 and RP-14, `refactor-plan.md`) and does not claim the advocates debated them. Seven MEDIUM findings (INV-001, 004, 005, 007, 014, 015, 016) are carried as requirements with the probe's fix line.
- Caution on convergence: Round 2 movement was driven by checkable counts and files (registration touch points, `WORKER-CONTRACT.md` line 24, the 6.1.0 changelog), not by deference alone, but A and C both moved off their own variants, so the converged position is a merge, not any one variant.
- Unresolved points: S-001, S-003, C-010; open sub-choices from R2 "Still disputed": how the prep merge sha is found (`--merged` by title, `--pr <n>`, or both), whether prep's own `next:` carries the sha, one fixed last line per call, the no-entry-lost leg, a cross-phase test.
