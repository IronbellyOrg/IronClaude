# Round 2: Variant B advocate (refactorer lens), rebuttals

## Response to criticisms

1. **FR-10 allows only three edits after the copy. That forbids an OQ-1 answer that merges the hard gate, and R-5 calls the result a regression (X-004).** Raised by A (R1), C (R1), B itself (R1 #9). **CONCEDED**, with one correction on severity. Fix: FR-10's allowed edits become the three mechanical edits plus any change the owner's approved OQ-1 answer adopts, each tied to a named diff hunk. Severity: the promoted command is new and opt-in, and `spec-panel.md` keeps its hard gate, so R-5 should say "feature gap in the new command", not "regression".

2. **B's fix adds one edit (the hard gate), but seven hunks differ outside the two sections, so stoprule would still run the old boundary-table rule.** Raised by A (R2). **CONCEDED in part, REBUTTED in part.** I confirmed that stoprule's command line 320 still says "minimum 6 input condition rows per guard". The GAP hunk, however, does not apply to stoprule. Its line 335 already says a GAP "is blocking only under rubric B1-B3 of the Review Loop, otherwise minor", and its `SKILL.md:46` says "never an automatic MAJOR". So the hunk list has to be built separately for each variant. A hunk that would change a rule the frozen rubric controls is excluded (C-7).

3. **FR-14 says retiring changes nothing, yet the OQ-3 default retires all three and folds c3 and c4 (X-005).** Raised by A (R1) and B itself; C voted A. **CONCEDED.** Under B's own definitions, a variant whose contract is merged into the baseline is a *fold*. Fix: each variant whose c3 or c4 contract is merged is recorded as fold, and the rest are retired. That is A's ALIGN, so I now vote A.

4. **The two port lists cannot hold an iterate outcome (X-006).** Raised by A, C, B itself. **CONCEDED.** Adopt C's "undecided" list, and C's rule that a pending item is never an unconditional instruction.

5. **C-9's "#877 merges before #734" is a sequencing decision the seed did not make.** Raised by A (R1); A (R2) notes that it went undefended. **REBUTTED.** The seed says "#734 adds an `## Unattended mode` to the stoprule command", and the enrichment says `src/` has no `spec-panel-*` command. #734 cannot edit a file that only #877's promotion brings in, unless #734 promotes it itself, which contradicts the seed's keep-and-commit record in #877. Concession: C-9 should show this reasoning, and my R1 "regression window" overstated the cost (item 1).

6. **There is no revision rule, so a revisit rewrites a record in place.** Raised by A (R1). **CONCEDED.** Adopt A's append-only revision log and "one place per fact".

7. **"Prose before code" (P-3) cannot show that a fold keeps enforcement (A-006).** Raised by C (R1) and B itself; A (R2) adopts P-3 only with that guard. **CONCEDED**, with one clarification. The OQ-2 default does not claim that prose carries sealing. It sends sealing to `review-ledger/1`, which is code. Whether `review-ledger/1` can seal is UNVERIFIED here, and A's FR-6 field map is what would show it. Fix: P-3 applies only to contracts that describe behaviour. Each contract records "prose, executable or both". Folding a verdict-type contract as prose alone becomes an owner decision.

8. **Defaults leak into binding requirements, and owners are named as if they had agreed (C-013).** Raised by A (R1, R2 #15) and C (R1). **CONCEDED on the leak**: FR-10's closed list builds in the OQ-1 default. **REBUTTED on defaults as such**: A's "author's recommendation" is the same device in another place. B's OQ-7 already marks its owners "not yet confirmed", and the other owner named is Clay, whom the seed names. Fix: the defaults move to the findings document's "Decisions asked of the owner" as recommendations, no FR may assume one, and C's rule applies (an unconfirmed role is marked pending and escalated).

9. **A promotion plan inside the findings document (section 11, FR-15) is a second plan that nobody checks, and it imposes promotion sequencing (C-004, C-012).** Raised by A (R2 4a) and C (R1). **CONCEDED.** The repository's hard limit sends any change to more than one source file through a written level-3 plan, and stoprule lists 16 paths. Fix: section 11 becomes "Constraints on the promotion plan": one variant per change set in decision order, FR-15's checks, and a byte-identical baseline after a revert. A has already adopted this content (R2 4b).

10. **A "declared exception" turns a forbidden second loop into a permitted one (X-002).** Raised by C (R1) and A (R2 #2). **CONCEDED on who decides; REBUTTED on the substance.** The author cannot waive the seed's "must not". B's point still stands: the seed both keeps stoprule with its script and bans a second loop, so C's FR-11 on its own could leave the findings impossible to finish. A's R2 fix resolves this, and I adopt it. FR-8's "declared exception" becomes "#520 conflict, decision asked of the owner". It is never recorded as compliant and never endorsed.

11. **B's approval states are weak: no rejected state, no approved commit, no rule for partial approval (C-005).** Raised by A, C and B itself. **CONCEDED.** Adopt A's four states and A's approved commit, plus C's partial scope and "silence is never approval".

12. **FR-6 compares only the two named sections (A-003).** Raised by A, C and B itself. **CONCEDED.** A's diff shows nine hunks. Fix: FR-6 adds a full diff per variant, with each hunk classified as adopt, decline, or rubric-bound (meaning it stays as is).

13. **Template field 13 repeats FR-11.** Raised by B itself and A (C-002). **CONCEDED.** Field 13 becomes a pointer to the port list.

14. **Acceptance checks only that documents are present, not how the system behaves (C-001).** Raised by C (R1). **REBUTTED in part.** B's acceptance checks are commands that run (`uv run pytest`, `make verify-sync`, sha256 equality), not checks for documents. **CONCEDED in part**: B has no rejection cases for #733's five fields. Fix: add C's FR-8 matrix and FR-15 boundary table as named pytest cases, so they run the same way as B's other checks.

15. **B gives no per-contract line in today's command (C-003).** Raised by C (R1). **CONCEDED.** Adopt A's rule: every contract marked yes or partial cites a line in today's command.

16. **C's #890 rule beats B's (C-006).** Raised by C (R1). **REBUTTED.** B's C-4 already says decisions rest "on structure and dependencies, not on measured wins", which is C's "no measured winner". FR-5's rule (each citation of the folder names the #890 claim it falls outside, or is removed) also reverses the burden of proof, and it can be checked by search.

17. **The 7,589-line figure was not checked.** Raised by A (R2). **REBUTTED.** `wc -l` on the four archived scripts gives 1,740 + 2,668 + 1,131 + 2,050 = 7,589. The figure is now VERIFIED.

18. **Self-found: FR-10's byte-identical copy from `product-paths.txt` would overwrite files that already exist, and FR-15 forbids `docs/` while that list contains two design documents.** Raised by B itself (new evidence 2 and 3). **CONCEDED.** Fix: each row is flagged as a new file or an existing one. A new file is copied and its hash checked. An existing file is never copied: its archive diff is applied again as a reviewed edit. Design documents go wherever the owner's answer to A's OQ-8 puts them.

## Updated assessment of A and C

**A, steelman first.** A conceded KEEP, the named-debt escape and "known to port", and it checked the base-text assumption with a real diff. Its 4a point about the level-3 hard limit is correct. A is now the best base *document* (fixed location, approval states, manifest columns, revision log); merge in B's principles, debt register, source list and runnable checks, and C's safety cases. **Critique.** A's FR-5 is written from memory. It lists "two tests, fixtures, two design documents" and misses `tests/recommend/test_routing_refresh.py`, which stoprule's build changed. A's suggested repair (allow "each base-text hunk the owner's OQ-1 answer adopts") needs one limit: a hunk that would change a rubric-bound rule is excluded. A's UNVERIFIED point about how stoprule grades GAP cells is now settled: stoprule does not use the old automatic-MAJOR rule.

**C, steelman first.** C's FR-8 matrix, its boundary table and its undecided list are still the best safety content of the three variants. With A's route to the owner added, C's strict #520 sentence becomes something the findings can actually pass. **Critique, sharpened.** The X-003 loophole is larger than it looked: 10 of stoprule's 16 product paths (two design documents and eight test and fixture files) lie outside `src/`. C's "distributable source" gate leaves all 10 free to copy before approval. C still pins no baseline commit and names no location. C's advocate wrote "Explanation alone must not authorize a merge", which argues against C's own FR-1 on X-005.

## New evidence

The task allowed three reads. I used them on: stoprule's `product-paths.txt`, one `wc -l` over the four scripts, and one search of stoprule's `source/` folder. File listings were also used. `...` = `.dev/experiments/346-validation/phase5/final-bundle/builds/`.

1. **The debt figure is verified.** The scripts run 1,740 (diffgate), 2,668 (ledger), 1,131 (ponytail) and 2,050 (stoprule) lines, a total of 7,589.
2. **A-001 holds for stoprule.** `.../stoprule/product-paths.txt` lists 16 paths, and the listing shows all 16 under `.../stoprule/repo-files/`. `product-paths.txt` also exists for diffgate, ledger and ponytail (and for a `minfix` build outside the five), so FR-10's source is available for every candidate.
3. **Two of the 16 paths already exist in today's repository:** `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py`. A byte-identical copy would overwrite them. Whether they differ from today's files is UNVERIFIED (the read budget ran out). Only a list built from `product-paths.txt` surfaces the routing-test change at all; lists written from memory (A's FR-5, C's FR-3) leave it out.
4. **Stoprule's GAP rule is its own and is tied to the rubric.** Command line 335 says a GAP is "blocking only under rubric B1-B3 of the Review Loop, otherwise minor"; `SKILL.md:46` says "never an automatic MAJOR"; `refs/rubric.md:14` names GAP rows as candidates that must meet B1-B3. Line 320 keeps the old quota, "minimum 6 input condition rows per guard". So the GAP hunk from today's text must not be applied to stoprule (C-7), while the quota hunk is a real choice for the owner.
5. **The fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md` ships with stoprule's tests.** This suggests the tests compare against the base text. Whether adopting hunks breaks them is UNVERIFIED, and the FR-15 `uv run pytest` run is the check that would show it.
6. **C-9 follows from the seed** (item 5): #734 edits a command that only #877 brings into the repository.

## Shared assumptions

| Point | Position | Why |
|---|---|---|
| A-001 | QUALIFY (reason revised) | It holds for stoprule (16 of 16 paths under `repo-files/`) and is unchecked for the other three. Two of the 16 paths already exist in the repository, so "copy from the archive" must become "copy new files, apply edits again to existing ones". |
| A-002 | ACCEPT | All three variants disclose that the installed state is unverified; the archives are the only workable basis. |
| A-003 | REJECT | A's diff shows nine hunks; seven lie outside the two named sections. |
| A-004 | REJECT (was QUALIFY) | armb is the base text plus `name:`, so it carries the old GAP-to-MAJOR rule (A's hunk 326-328). An iterate arm built on it would measure the grading rule, not the contract. |
| A-005 | QUALIFY | The GAP change does not touch stoprule (line 335), but the line-320 quota does. Rerun C's FR-8 matrix after any hunk is adopted. |
| A-006 | REJECT | False for verdict-type contracts; each fold records "prose, executable or both". |
| A-007 | ACCEPT | #549's list is still open; the undecided list keeps it open honestly. |

## Per-point positions (revised)

| Point | Superior | Changed from Round 1? | Evidence |
|---|---|---|---|
| S-001 | TIE | yes | A and B both have metadata, a baseline pin and constraints; B's principles are content (U-006), not structure. |
| S-002 | B | no | FRs cite principles and risks cite FR, P and OQ IDs; C's risks have no IDs. |
| S-003 | TIE | no | Wording only; the KEEP-versus-keep question is settled under X-001. |
| C-001 | B | no | Acceptance runs as commands; C's behaviour cases should join as pytest cases. |
| C-002 | A | no | Revision log, "n/a" with a reason, pointers instead of repeats; B's field 13 repeats FR-11. |
| C-003 | A | yes | A requires a line in today's command for every yes or partial; B's FR-7 gives none. |
| C-004 | TIE | yes | A's rule that the ledger record cites stoprule's and B's promotion order are both needed; the order belongs in the plan constraints. |
| C-005 | A | no | A rejected state and the approved commit; add C's partial scope and silence rule. |
| C-006 | B | no | Checkable by search, catches derived figures; C-4 already bars measured wins. |
| C-007 | A | no | Ten fields; add C's expected outcomes, B's "never another iterate" and A's rebase field. |
| C-008 | B | no | Only `product-paths.txt` surfaces `tests/recommend/test_routing_refresh.py`; add a new-or-existing flag and A's columns. |
| C-009 | TIE | yes | A's field map plus C's ledger cases and non-endorsement rule. |
| C-010 | C | no | "An unavailable checker is a reported verification gap". |
| C-011 | C | no | Component-level dispositions and three lists; keep B's P-1 (no script is merged in part). |
| C-012 | A | yes | Fixed location, owner-decisions section, evidence index; B's section 11 is a second, unchecked plan. |
| C-013 | A | yes | Recommendations stay in the findings, never in FRs; B's OQ-1 default leaked into FR-10. |
| X-001 | B | no | Two forms of align keep the seed's three outcomes. |
| X-002 | C | yes | The author cannot waive "must not"; the conflict goes to the owner (A's R2 fix). |
| X-003 | B | no | 10 of 16 stoprule paths lie outside `src/`; B's gate covers them, C's wording does not. |
| X-004 | C | no | OQ-1 stays open but gated; B's closed list forbids the owner's answer. |
| X-005 | A | yes | B's own "fold" equals A's ALIGN; an explanation alone must not authorize a merge. |
| X-006 | C | no | The undecided list survives an iterate outcome. |
| X-007 | A | no | VERIFIED needs a path and a line; C calls the seed brief verified. |
| A-001 | B | no | All 16 product paths exist under `repo-files/`; the list makes any gap visible. |
| A-002 | B | no | Four named claims that cannot be checked. |
| A-003 | NONE | no | Nine hunks; no variant requires a full diff. |
| A-004 | NONE | no | No variant fixes the base text of the variant arm. |
| A-005 | C | no | The FR-8 matrix is the only check on #733's fields; stoprule's line-320 quota still needs it. |
| A-006 | C | no | Only C asks "prose, executable enforcement, or both". |
| A-007 | C | yes | Three lists; no pending item becomes an instruction. |
