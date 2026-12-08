# Merge Log

- Output: `adversarial/merged-verdict.md` (inside the run folder `.dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/`)
- Base: variant 1 (card 1). Plan executed: `adversarial/refactor-plan.md`, Changes 1 to 12, in order.
- Files read: the plan under review, `variant-1-original.md`, `variant-2-original.md`, `variant-3-original.md`, `refactor-plan.md`, `invariant-probe.md`, `diff-analysis.md`, `debate-transcript.md`, `round-2-v1.md`, `round-2-v2.md`, `round-2-v3.md`, `base-selection.md`. `reviewer-cards/reviewer-{1,2,3}-card.md` were compared with the three variant files and are byte-identical (`cmp`).
- Files written: `merged-verdict.md`, `merge-log.md`. No other file was edited.

## Changes

| # | Status | Finding ids produced | What was done | Provenance tag in merged-verdict.md |
|---|---|---|---|---|
| 1 | Applied | M-1 | Base F1 kept as Blocking (Decision) HIGH; fix reworded so a NOT RUN line alone does not open the gate (result line other than NOT RUN, or the owner's chat go; same change in plan:92). Sources card1 F1, card2 QA-1. | base modified (reworded fix) per Change #1 |
| 2 | Applied (as a drop) | none (rejected list) | QA-1's second claim (gate must also cover Tasks 2 to 5, C-002) not made a finding; listed under "Rejected after debate". The residual cost (half rewrite when Task 6 blocks) is carried by M-16 from the probe, not by this change. | per Change #2 |
| 3 | Applied | M-3 | Base F2 kept as Blocking (Decision) HIGH, with INV-006 merged in (re-point line numbers, `:202` and `:282` already wrong). The claim cell states the false reason in plan:106, the living-document lines, and why two advocates' Medium does not set the grade. | base modified (grade reasoned) per Change #3 |
| 4 | Applied | M-2 | V3 F1 added as Blocking (Decision) HIGH (plan:46 against runbook line 760 owned by Task 5, plan:79). | incorporated from variant 3 F1 per Change #4 |
| 5 | Applied | M-9 | V3 F7 added as Medium (runbook line 59 "five commands"; cli.py has six with `run-all`). | incorporated from variant 3 F7 per Change #5 |
| 6 | Applied | M-10, M-11 | V3 F3 (Task 5 omits Task 3 from Depends on) and V3 F4 (Task 1 stop rule for issue 774) added as Medium. Base F8's second half (Task 5 depends on Tasks 2 and 4 only) is also named in M-10's sources. | incorporated from variant 3 F3, F4 per Change #6 |
| 7 | Applied | M-6 | Base F4 merged with V3 F5 and F6 into one Medium (option (b) rule, location of the record, Scope list). | incorporated from variant 3 F5, F6 merged with base F4 per Change #7 |
| 8 | Applied | M-7, M-8 | Base F5 (SPEC:569 gate, `consumer-unknown`) and base F3 (Task 6 unsourced bullet) kept as Medium. | base per Change #8 |
| 9 | Applied | M-4 | Added as Blocking (Decision) HIGH: Task 8's acceptance can pass on a pull request that carries no runbook change; fix adds the PR-changed-files check for `docs/designs/issue-watcher-setup.md` and rewords plan:15 "merged" to "carries"; merge check left to closeout. Sources card2 QA-2, card3 F2, INV-001. | incorporated from variant 2 QA-2, variant 3 F2, INV-001 per Change #9 |
| 10 | Applied | M-5 | V3 F2's order point (Task 8 before Task 9, fallback with no task) added as Medium, label HIGH as on the card. Task 9 depends on Tasks 5 and 6 (plan:128), so not Blocking. | incorporated from variant 3 F2 per Change #10 |
| 11 | Applied | M-12, M-13, M-14, M-15, M-16, N-2 | INV-002 (M-12, label HIGH from the probe, graded Medium), INV-003 (M-13), INV-004 (M-14), INV-005 (M-15), INV-007 (M-16) as Medium; INV-008 as Note (N-2). INV-006 is merged into M-3 under Change 3, not a separate row. | incorporated from the probe per Change #11 |
| 12 | Applied | none (section, not a finding) | INV-001 and INV-002 carried in `## Unaddressed invariants` as HIGH, UNADDRESSED, with the BLOCKED_BY_INVARIANTS note and no Round 3 at standard depth. They map to M-4 and M-12. | incorporated from the probe per Change #12 |

Items outside Changes 1 to 12, done because the instruction required them:

- N-1 (wording and count notes from card1 F6, F8; card2 QA-3; card3 F8 to F11): the plan carries this only in its "Changes NOT Being Made" table ("kept as Notes; no repair"), not as a numbered change. Added as Note N-1 as instructed.
- "Rejected after debate" also lists the in-plan merge check of QA-2 and V3's Blocking grade for the Task 8 order, both from the "Changes NOT Being Made" table.
- The Coverage verdict and Debate result sections were written from the instruction text and checked against `diff-analysis.md` (21 diff points: 2 + 13 + 3 + 3) and `base-selection.md`. 20 of 21 is 0.95238, written as 0.9524.

Changes skipped: none.

## Post-merge validation

Checked with one read-only script run (grep and awk) against `merged-verdict.md`.

1. Heading hierarchy: one H1 (line 3), five H2 in the required order (`Findings`, `Coverage verdict`, `Finding counts`, `Unaddressed invariants`, `Debate result`), one H3 (`Rejected after debate`) under `Findings`. No level skipped. The provenance comment sits before the H1. PASS.
2. Finding ids: each of M-1 to M-16 and N-1, N-2 appears as the id of exactly one table row (count 1 each); every row has 7 columns. PASS.
3. Counts, taken from the table rows, not from the instruction:
   - blocking: 4 (M-1, M-2, M-3, M-4)
   - label_high: 6 (M-1, M-2, M-3, M-4, M-5, M-12)
   - medium: 12 (M-5 to M-16)
   - note: 2 (N-1, N-2)
   - total rows: 18
   These equal the numbers in `## Finding counts`. PASS.
4. Citations: every file:line and `plan:N` token in the table was searched in the three cards and the probe. Plan line numbers are all within 1 to 135 (the plan has 135 lines). Five tokens were not found as written; none is invented, and I changed nothing in `merged-verdict.md` for them:
   - `docs/designs/issue-watcher-live-test.md:105` and `:107` (M-14, N-2): the probe writes `live-test.md:105` and `live-test.md:107` (short file name). I read the live-test record: line 105 is the superseded U2 FAIL line, line 107 is the U4 ADMITTED-AS-NEW line. Same file, full path taken from the cards.
   - `docs/designs/issue-watcher-setup.md:838` (M-6): the cards write "runbook line 838" (card3 F6) and the plan writes "line 838" (plan:23). I read line 838: it is the "Before `enabled` changes to `true` (section 8.6)" sentence.
   - `plan:66` (M-13): the probe writes `plan:41, :43, :47, :66`. Plan line 66 is "Depends on: Task 1".
   - `plan:122` (M-4 and the Rejected list): not in a card or the probe; it is in the plan ("The task never merges, closes or comments on the pull request") and in `debate-transcript.md`.
   Locations that are not in a card or the probe, and where they come from:
   - `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 62 and 88-95 (M-3): `round-2-v1.md` (orchestrator evidence note) and the instruction text. I read lines 62 and 88-95: "Living document, updated with every significant change" and the "Living Document Contract: This document MUST be updated when".
   - `.dev/issues/823/launch-prompt.md:7` (Rejected list): `debate-transcript.md` and `round-2-v2.md`. I read line 7: "Never merge anything, and never push to `master` or `main`."
   Also spot-read and found as cited: launch-prompt.md:13 and :22, runbook lines 59, 760, 797 (contains "only in section 8.6"), 825, 903, live-test record lines 112-114, 132, 134.
   Result: no invented citation; five tokens are short-form or come from the plan or debate files, listed above.

Mismatches and notes for the orchestrator (reported, not fixed):

- M-4 and M-5 both list card3 F2 as a source (Change 9 takes its PR-identity point, Change 10 its order point). This is by design in the plan, but the same card row backs two findings.
- Card1 F8 is a source of both N-1 (the "five documents" versus "seven files" count) and M-10 (the dependency); card1 F7 is a source of M-12. These are overlaps between the merged rows, not repeated ids.
- INV-002 is labelled HIGH by the probe and carried as an UNADDRESSED HIGH invariant, but graded Medium in the table (Change 11). The table therefore has two HIGH-labelled Medium rows (M-5, M-12) and the invariants section has one Medium-graded row (M-12). This follows the plan and the instruction.
- `debate-transcript.md` Round 1 records "grade Medium, 3 of 3" for C-003; `round-2-v3.md` then moves V3 to Blocking. M-3 uses the Round 2 final positions, as the plan's Change 3 does.
- `merged-verdict.md` carries a `## Debate result` line "20 of 21 diff points agreed". That figure comes from the instruction; `diff-analysis.md` lists 21 diff points but does not itself say which one is not agreed, and X-003 is the grade of C-003.
