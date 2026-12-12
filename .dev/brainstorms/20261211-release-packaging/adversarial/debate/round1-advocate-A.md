# Round 1 statement: advocate for Variant A (opus, architect lens)

Source keys: A = `adversarial/variant-1-opus-architect.md`, B = `variant-2-sonnet-analyzer.md`, C = `variant-3-haiku-backend.md`, DA = `diff-analysis.md`, WC = `src/superclaude/core/WORKER-CONTRACT.md`, RL and RT = the closed release and release-testing designs, SC = `00-SHARED-CONTEXT.md`.

## Position
All three variants agree on the big call: four separate commands, no pipeline, no modes, `next:` lines as the chain (DA C-001). The debate is about prep only. A gives prep its own small command with a read-only script. B leaves prep on the page plus a repo script. C gives prep a command and a script that writes files.

My claim: A is the best base for the owner because it is the smallest variant that still gives prep an owner. The brief says "no skill owns it" (brief 05, the question) and SC line 15 says "Agents run all of this" (checked). An agent with no prep command has only a page written for a person, which is how the 6.1.0 prep PR came to touch three unlisted files (A, Prep, citing prep-facts). A's script writes nothing (2 subcommands, about 130 lines), so it has the smallest risk surface of the two variants that add a command. Its `check` runs before the prep PR is merged, not after, which is the one real gap all three found.

## Steelman of the other two variants
**B at its strongest.** The owner types 6 slash lines and does 9 other acts per clean release whatever the packaging, so a new command saves nothing (B, Why the other candidates lost). The one real gap is that nothing checks prep early, and one repo script closes it. A new command plus skill costs about 8 kinds of registration (design-facts F11) for a protocol the size of `sc-sweep-protocol`, which is 66 lines (checked: 66). B holds the one hard counter-example to a heading rule: `CHANGELOG.md` line 150 is a `### Breaking:` heading inside 6.1.0, which shipped as a minor bump. B gets right: it counts the owner's work honestly, it leaves the closed designs almost alone, and it has the repo precedent `scripts/merged_pr_log.py` with `tests/merged_pr_log/` (both exist, checked).

**C at its strongest.** Prep is the one phase that writes many files, and a typed changelog cut can double after a crash (C, option D). A rerun must converge, so `apply` reads first and prints `already_final`. C also fixes a gap A leaves half open: `next:` from prep carries the full 40-hex merge sha, so a later development tip with new `[Unreleased]` entries cannot fail line 4 of `promote.sh check` (DA U-001, A-005). RL Q8 confirms the risk: its `check` line 4 "refuses a tip that still has `[Unreleased]` entries" (RL line 287, checked). C also gives state words (`NOT_STARTED`, `PR_OPEN`, `MERGED commit=`) and the failure story of development moving while the PR waits.

## Strengths of my variant (with evidence)
- **Read-only script is the smallest safe script.** `prep.sh` has `propose` and `check` only and "writes nothing" (A, Risks, Invariants). A wrong model edit is caught by `check` before the PR. B and C write files from a script, which adds write-verb audit rows and a convergence proof to test.
- **Maintenance: one vocabulary.** `check` copies the token names of RT D3.2 line 4 (RT lines 66 to 73: three version places agree, `[Unreleased]` empty, tag absent), so a diff shows drift (A, Risks). A states the cost of three copies and the trigger to reverse (a fourth copy, or two that disagree).
- **Extension scaffolding that costs little.** One four-row "commands in order" table on the release page, pinned by one page-test row, no new H2 (A, Edits, RL PR A). It is the one place a fifth phase is added later. Closeout is the size model: SKILL.md is 125 lines (checked), so a 75-line prep skill sits well inside the ceiling.
- **Worktree rule kept.** Step 1 says the owner or coordinator makes the worktree with an agent, and the skill never makes one (A, walk-through step 1). That follows the project CLAUDE.md rule and adds no fifth exception to it.
- **Drift list.** `propose` prints up to 20 tracked files that still hold the old version string (A, Prep). That is the 6.1.0 drift (CLAUDE.md, upgrading page, golden json) shown in the PR, with no script edit. B and C leave it out (DA C-007, U-005).
- **Stops are one vocabulary.** Six named stop codes, each with a stub-git test (A, Registration item 2). B and C hide refusal tokens inside script bullets (DA S-003).
- **Nesting argument is verified.** WC says a command "invoked by another command, through the Skill tool or the Agent tool, is never checked" (WC, guard text, read here). So A's point that a wrapper hides two never-as-worker commands behind a third is true, and the nested rule is written for `--unattended` only.

## Weaknesses of the other two (with evidence)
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

## Concessions
1. **The heading rule is A's weakest part.** `propose` says any Breaking heading means MAJOR. `CHANGELOG.md` line 150 is a `### Breaking:` heading in 6.1.0, which shipped as a minor bump, and `[Unreleased]` now holds two (lines 79, 88). The rule would have proposed 7.0.0. In A's defense, the 6.1.0 section says the project rule "counts a removed skill as a breaking change, which normally means a major version; the owner chose 6.1.0" (CHANGELOG line 148), and A's output is advice with a WARN, not a stop. Still, A pays code and a WARN path for something the model can do from counts. The smaller choice is C's: print counts and three candidates, let the model name one.
2. **A mentions `--commit <sha>` only "if development moved".** C's full 40-hex sha in `next:` is better and costs nothing. A should take it (U-001).
3. **A has no duplicate-heading leg.** C's double-cut worry is real. One extra `check` leg (exactly one `## [X.Y.Z]` heading) closes it without an `apply`.
4. **A's cost is real.** About 7 registration items for one new command (A, Registration), and A has not read whether a plugin mirror is needed (UNVERIFIED in A). If the owner wants zero new commands, B is the answer, and I rate that choice lower but not wrong.
5. **A's four-row page table adds a page-test row and edits RL PR A.** C's HOW-WE-WORK row, which A also needs, nearly does the same job for free.

## Shared assumptions
- **A-001 QUALIFY.** SC line 15 (checked): "Agents run all of this. A person decides only: go or no-go, approving the release PR". All three walk-throughs still show an owner act at every boundary (merge, go, typed go). Conditions: the real value of separate commands is restart safety, not typed lines saved, and an agent told "go" may run the next `next:` line. The choice of no pipeline survives either way; only the "saves N lines" arguments (B: one, C: three) lose weight.
- **A-002 QUALIFY.** A restart loses chat, so a `next:` line is a hint, never state. Condition: each command must re-derive state from GitHub and git on a cold start (RT section 2 and RL section 7 do; A, Risks, "Resume"). The durable copy of the order is the page table (A), which C lacks. Do not replay a `next:` line that holds no sha (C, rule).
- **A-004 QUALIFY.** Condition: `check` must itself prove HEAD contains the development tip (A's `DIRTY_OR_OFF_DEVELOPMENT`). UNVERIFIED in A: that pr-submit accepts an Orca-named head, and that Orca can name a worktree with no issue number (the CLAUDE.md naming rule expects `issue-<N>`). Test this first in the build.
- **A-005 REJECT.** The commit testing picks is not guaranteed to hold the prep merge with `[Unreleased]` empty. RL line 287 (Q8): default is the development tip, and `check` line 4 "refuses a tip that still has `[Unreleased]` entries". Cure: `next:` carries the 40-hex prep merge sha (C's U-001), and testing is run with `--commit <sha>`. A says this only conditionally; fix A.
- **A-006 QUALIFY.** True only for the edits listed. A's packaging touches RL line 13 ("does not prepare the release... an ordinary prep PR") and RL cut 13 (line 262, "Prep is an ordinary PR") and the `PREP` row (line 148), all one-line text. Condition: the retire-list leg stays in RL `PREP`, because a fix PR enters staging without passing prep (RL line 238). Identity-file design is not on disk (UNVERIFIED, all three).
- **A-007 QUALIFY.** ACCEPT that a deterministic early check deserves code: RL's own `PREP` row (line 148) already makes the retire-list check code, and 6.1.0 touched 7 files by hand. REJECT that a file-writing `apply` is needed: the model can make two one-line edits and a cut, and `check` catches a slip. Condition for flipping to `apply`: a prep PR reaches the owner with a wrong version place twice (A, Deliberately left out).

## Point-by-point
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
