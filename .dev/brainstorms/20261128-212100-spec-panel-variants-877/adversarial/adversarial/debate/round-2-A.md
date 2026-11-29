# Round 2: advocate for Variant A (architect lens), rebuttals

## Response to criticisms

1. **KEEP is a fourth outcome outside the seed's "align, retire, or iterate" (X-001).** Raised by B (weakness 1), C (X-001 vote), A (Round 1). **CONCEDED.** Fix: the outcomes are align (in two forms, keep-and-commit and fold, as B defines them), retire and iterate. A's KEEP becomes keep-and-commit and A's ALIGN becomes fold.

2. **C-5 states the #520 ban, then allows "named debt"; section 8 repeats it (X-002).** Raised by B (2), C (steelman), A (Round 1). **CONCEDED.** B objects that C's strict rule cannot pass while stoprule keeps its own ledger. The answer is to send the conflict to the owner: the findings author cannot waive a seed constraint, but the owner can. Fix: delete "or records the gap as named debt" from C-5 and the "Debt is named" bullet from section 8. An unmapped kept ledger goes under "Decisions asked of the owner" as a #520 conflict. It is never called compliant (B) and never endorsed (C). A's owner and end condition are recorded only if the owner accepts the conflict.

3. **FR-12's "known to port: the stoprule cap and the sealed ledger" settles OQ-2 early, and "port or do not port" has no place for an iterate outcome (A-007, X-006).** Raised by B (3), C, A. **CONCEDED.** Fix: the table "places the stoprule cap and the sealed ledger explicitly" and gains a third value, "undecided". Adopt C's rule that a pending item is never an unconditional instruction.

4a. **Promotion has no order, change-set unit or revert step (C-004, U-009).** Raised by B (4). On where this belongs: **REBUTTED.** The repository's hard limit sends any change to more than one source file through a written level-3 plan, and stoprule's promotion touches the command, skill, script, agent and tests. A promotion plan inside the findings document (B's section 11) would be a second plan that nobody checks. A's "the manifest is that plan's input, not work done now" draws the right line.

4b. **Same criticism, on content.** **CONCEDED.** The manifest binds that plan to two rules: one variant per change set, in decision order, and reverting a change set leaves the baseline byte-identical (B's P-5 and FR-15).

5. **The file list is written from memory and no hash is checked after the copy (C-008, A-001).** Raised by B, A (which also noted that tests and fixtures sit under `repo-files/`). **CONCEDED.** Fix: FR-5 takes its rows from `product-paths.txt`, gives each row its archive path under `source/` or `repo-files/` and a byte-identical flag, and checks sha256 after the copy. A's manifest columns stay, because B's rows lack them: mirror target, lookups to rewrite, the installer check, the #878 check, and the rubric pinning test.

6. **The #890 rule misses derived figures, and A allows superiority claims that carry citations (C-006).** Raised by B (9), C. **CONCEDED.** Fix: add "or any number derived from one" and B's rule that every citation of the folder must justify itself. Replace A's permission with C's "no record declares a measured winner from the supplied evidence". The three evidence grades stay.

7. **Acceptance checks only that documents exist, and #733's five gate fields are listed as facts with no check (C-001, A-005, U-012, U-013).** Raised by C, A. **CONCEDED.** Fix: add C's FR-8 matrix (one valid report and five rejection cases) and C's FR-15 boundary table. Each case names a test path that fails on that case.

8. **The stated test covers ITERATE only (C-002).** Raised by C. Kept files already get guard tests in section 8; align and retire get nothing. **CONCEDED.** Fix: field 9 becomes "Checks": FR-11 for iterate, compatibility and regression checks for align, downstream-retention checks for retire.

9. **A field map cannot rule out matching counts that hide different findings (C-009).** Raised by C. **CONCEDED.** Add C's ledger cases (duplicates, changed severity, repeats, an edit after sealing) to FR-6's acceptance. The map stays: it is the only artifact that shows which fields have no counterpart.

10. **The iterate test has no independent expected outcomes and no inconclusive rule, and it leaves the variant arm's base text unfixed (C-007, A-004).** Raised by C, B. **CONCEDED.** Add C's expected outcomes, regression limits and inconclusive rule, and B's "never another iterate". Add an eleventh field: the variant arm is rebased onto the comparator commit, or each base-text difference is declared a confound (see new evidence item 3).

11. **FR-8 does not ask whether a script enforces the contract (A-006, C-003).** Raised by B (12), C. **CONCEDED.** Each FR-8 row records "prose, executable or both". A verdict-type contract folded as prose alone becomes an owner decision.

12. **The comparison assumes only two sections differ (A-003).** Raised by B, C, A. **CONCEDED** and verified (new evidence item 1). FR-8 diffs each variant against today's command in full and classifies every hunk.

13. **The #878 check assumes the checker exists (C-010).** Raised by C. **CONCEDED.** Add "an unavailable checker is a reported verification gap, not a pass".

14. **The copy ban misses the sync-dev output, installed copies and new `spec-panel-*` commands, and there is no "silence is never approval" rule (X-003, C-005).** Raised by B, C, A. **CONCEDED** for both additions. A's approval states stay as the base: "the commit approved" is C's document revision, "only for the records it covers" is C's partial scope, and "rejected" is a state B lacks.

15. **Open questions have no proposed defaults, so the owner does more work (C-013).** Raised by B. **REBUTTED.** A's findings section 2 gives "each owner call with options and the author's recommendation". The recommendation follows the evidence and never binds the spec. B's X-004 shows the cost of the alternative: its OQ-1 default leaked into the binding FR-10.

16. **Owners are named as if they had agreed (C-013).** Raised by C. A's owners are roles ("#549 plan owner", "Issue author"), except Clay, whom the seed names. **REBUTTED.** Add one rule from C: unassigned roles are marked pending and escalated.

17. **There is no rule for choosing between two possible outcomes (U-006).** Raised by B. **CONCEDED.** Adopt P-1, P-2, P-5 and P-6. Adopt P-3 only together with item 11's field.

18. **There is no numbered debt register and no table that separates proposed, executed, failed and unavailable checks (C-012).** Raised by B, C. **CONCEDED.** Both become findings sections. A's fixed location, owner-decisions section and evidence index stay as the base.

## Updated assessment of B and C

**B, steelman first.** B's defense was the most self-critical: it conceded X-004, X-005 and X-006 with a small fix for each. I now rate B's closed list of edits allowed after the copy higher than before. That list is exactly what each row of A's manifest needs, and "copy, then hash" best protects the frozen rubric. B's point against C (FR-3 and FR-11 cannot both pass if stoprule's report forms a separate loop) is real; item 2 answers it. **Critique, revised.** B's X-004 fix adds one allowed edit, the hard gate. Seven hunks differ outside the two sections (new evidence item 1), so the promoted command would still run the superseded boundary-table rule. The list should hold the three mechanical edits plus each base-text hunk the owner's OQ-1 answer adopts. B's advocate did not defend C-9 ("#877 merges before #734"), and B's own weakness 9 says it opens a regression window. I have not checked the 7,589-line figure.

**C, steelman first.** C answered my Round 1 claim that its "owned unresolved mapping" is the same escape as A's debt: it is "a visible blocker, not permission to waive the seed". Read with FR-11's non-endorsement sentence, it is stricter than A's rule, and I withdraw the claim. C's advocate conceded every reproducibility gap I raised. **Critique, revised.** C's advocate says "Explanation alone must not authorize a merge", which supports A on X-005, against B's vote for C. C's FR-4 and FR-9 cover only the two newer sections, so the A-003 gap applies to C too. C still names no location and no baseline commit.

## New evidence

I read three repository files: the armb archive (`.../instruments/commands/sc/spec-panel-armb.md`, which is the base text plus `name:`), `src/superclaude/commands/spec-panel.md`, and `.../builds/stoprule/source/spec-panel-stoprule.md`.

1. **A-003 is false.** Diffing the armb archive against today's command gives these hunks:
   - `2c2`: `name:`.
   - `6c6`: front matter, where `mcp-servers: [context7]` becomes `[litellm, context7]`.
   - `22a23`: a Usage line that adds `--target-release`, `--unattended`, `--report-dir` and `--improve`.
   - `36c37,38` and `38c40`: a new `--target-release` rule in Behavioral Flow.
   - `256,262c258,268`: the hard gate.
   - `311c317`: the boundary-table rule changes from "minimum 6 input condition rows per guard" to "the menu, not a quota".
   - `326,328c332,334`: GAP changes from "automatically generates a finding with **MAJOR** severity minimum" to "blocking when it names a concrete wrong outcome".
   - `399,400d404`: two `sc:roadmap` rows deleted.
   - `447a452,463`: `## Unattended mode`.
2. **Why the assumption looked true.** The net change is +4 +12 +1 +1 −2 = +16, which is exactly 488 − 472. The two named sections fit the count only because the other changes cancel out.
3. **The drift changes grading, not only wording.** Under the base text every GAP cell is at least MAJOR; under today's text it is blocking only under a condition. A finding-count difference from an iterate arm built on the base text could therefore come from the grading rule rather than the contract. This makes the A-004 confound concrete.
4. **Stoprule carries base-text markers.** Its line 6 reads `mcp-servers: [context7]`, line 18 says its "base is the 472-line Arm B `spec-panel.md`", and line 320 keeps "minimum 6 input condition rows per guard". A byte-identical promotion (B's OQ-1 default) would ship the superseded rule. My search found no match for the old GAP-to-MAJOR sentence in stoprule, so whether stoprule still grades the old way is UNVERIFIED. The answer decides whether the "confirmed 0" that #733 reads means the same thing under both commands (A-005).
5. **The repository's level-3 hard limit** supports A's FR-13 split (item 4a).

## Shared assumptions

| Point | Position | Changed? | Why |
|---|---|---|---|
| A-001 | QUALIFY | no | It holds for stoprule (its command is under `source/` and `product-paths.txt` exists) and is unchecked for the others. A hash per row exposes any gap. |
| A-002 | ACCEPT | no | All three disclose that the installed state is unverified. The archives are the only workable basis. |
| A-003 | REJECT | no | Verified: seven of the nine hunks lie outside the two named sections. |
| A-004 | REJECT | yes (was QUALIFY) | The base text grades GAP cells differently from today's text (item 3). |
| A-005 | QUALIFY | no | Stoprule keeps base-text rules. C's FR-8 matrix must be rerun on the integrated command. |
| A-006 | QUALIFY | no | True for descriptive contracts, false for verdict-type ones. |
| A-007 | ACCEPT | no | #549's list is open. A's FR-12 sentence breaks this and is fixed in item 3. |

## Per-point positions (revised)

| Point | Superior | Changed from Round 1? | Evidence |
|---|---|---|---|
| S-001 | TIE | no | A and B both have metadata, a baseline commit and constraints; C has none. |
| S-002 | B | no | B's FRs cite principles and its risks cite IDs; C's risks have no IDs. |
| S-003 | B | no | "keep-and-commit" cannot be confused with the disposition "keep". |
| C-001 | B | no | Acceptance runs in the repository; C's behaviour cases should join it in that form. |
| C-002 | A | no | Revision log and "n/a" with a reason; add C's checks for every outcome. |
| C-003 | TIE | no | A and B pin `44e877319`; all three under-scope the diff. |
| C-004 | A | no | The ledger record cites stoprule's; promotion order belongs to the plan the manifest constrains. |
| C-005 | A | no | A rejected state, the approved commit, and scope limited to covered records. |
| C-006 | B | no | It catches derived figures and can be checked by search. |
| C-007 | A | no | Ten operational fields; add C's expected outcomes and a rebase field. |
| C-008 | A | no | Mirror, lookup, installer and #878 columns; merge B's source list and post-copy hash. |
| C-009 | TIE | yes (was A) | A's field map is unique; C's non-endorsement rule and ledger cases control #520 better than A's debt rule. |
| C-010 | C | no | "An unavailable checker is a reported verification gap". |
| C-011 | C | yes (was A) | Three lists, and no pending item becomes an instruction; merge A's 12-contract list. |
| C-012 | A | no | A fixed location, an owner-decisions section and an evidence index; C names no location. |
| C-013 | A | no | Role owners and "Needed by", with no defaults leaking into requirements. |
| X-001 | B | no | Two forms of align keep the seed's three values. |
| X-002 | C | no | The author cannot waive "must not"; escalating to the owner answers B's objection. |
| X-003 | B | no | The widest gate: sync-dev output, installed copies, new commands. |
| X-004 | C | no | OQ-1 stays open but gated; B's closed list forbids the owner's answer. |
| X-005 | A | no | Retire ports nothing; C's own advocate rejects merges authorized by an explanation alone. |
| X-006 | C | no | The "undecided" list survives an iterate outcome. |
| X-007 | A | no | VERIFIED needs a path and line; C calls the seed brief verified. |
| A-001 | B | yes (was NONE) | `product-paths.txt` plus a hash per row turns a missing archive file into a row that cannot be filled. |
| A-002 | B | no | Four named claims that cannot be checked. |
| A-003 | NONE | no | Seven hunks outside the two sections; no variant requires a full diff. |
| A-004 | NONE | no | No variant fixes the variant arm's base text. |
| A-005 | C | no | The FR-8 matrix is the only check on #733's fields. |
| A-006 | C | no | Only C asks "prose, executable enforcement, or both". |
| A-007 | C | no | Three lists; no pending item becomes an unconditional instruction. |
