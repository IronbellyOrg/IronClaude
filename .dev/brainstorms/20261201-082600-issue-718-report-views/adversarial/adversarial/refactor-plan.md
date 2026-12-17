# Refactoring Plan: merge into Variant A (base)

## Overview

- Base: `blind/variant-A.md` (selected in `base-selection.md`, tiebreaker level 3).
- Sources incorporated: Variant B (root cause, assignee field, D3 residue sentence, cap left to owner), Variant C (identity key, unreadable-input rule, continuity, session states, link validation, D4 mechanism, question sequencing), the invariant probe (`invariant-probe.md`: INV-001 to INV-016), and the debate resolutions (`debate/consensus-and-tally.md`, `debate/round2-A.md`, `round2-B.md`, `round2-C.md`).
- Changes planned: 22. Changes not made: 6. Overall risk: Medium (several requirements are rewritten, but every rewrite replaces a conceded flaw).
- Rules for the executor: apply changes in order; keep every other sentence of the base unchanged; keep repo-relative `path:line` citations; use only the blind labels (Variant A, B, C) in provenance tags, never a model name; do not add requirements that are not written here; where a change says UNVERIFIED keep that word; no em dashes in new text.
- Provenance tag form for new or changed blocks: `<!-- Source: Variant C, R-D2-4 (debate point C-005), change CH-06 -->`.

## Planned Changes

### CH-01 Root cause and build order (from Variant B, point U-005; also INV-016)
- Target: section `## Scope and Status`, after the "Verified facts this spec rests on" bullet list and before the paragraph that starts "Architectural stance of this variant".
- Approach: insert.
- Text: `Root cause of the hold: PR 700 removed the report skill, so D1 has nothing to change; the single writer \`report-entry\` does not exist, so D2 has no record to show; D3 and D4 touch things that are not on the default branch (accuracy-check.md:12-17, settle.sh:1037). Build order if the owner ever un-parks the work: issue 719 (page-server safety), then issue 716 C14 (the record), then the restore decision in issue 720, then plan stages S5, S12 and S15c (S15c holds \`report-entry\`, SPEC.md:499), then S16 (SPEC.md:500), then the D2 display. D1 follows the restore and does not depend on D2.`
- Rationale: debate points A-003, U-005; round 2 resolutions of A and B; INV-016 (S16's own prerequisites do not include S15c).
- Risk: Low.

### CH-02 Reading of the seed's "specified and tested today" (INV-015, point X-002)
- Target: end of the paragraph that starts "Architectural stance of this variant" in `## Scope and Status`.
- Approach: append.
- Text: `Reading of the seed's "specified and tested today": acceptance examples, fixture records and expected outcomes are written in this document now; no test file, view builder or fixture file is written before issue 716 C14 lands and the owner gives a go (Decision 2).`
- Rationale: seed-brief.md:33 ("C14 first") and :41 ("fixture-based test") pull in opposite directions; all three Round 2 resolutions adopted this reading.
- Risk: Low.

### CH-03 D1 key and what an entry removes (Variant C R-D1-1; INV-009, INV-011; point C-002)
- Target: requirement R-D1-2 in `## Requirements D1`.
- Approach: replace.
- Text: `R-D1-2. If the skill is restored, an issue is left out of the daily candidate list when a live entry exists for the same repository-qualified issue (repository owner, repository name and issue number). The same number in two repositories stays separate. For each matching entry the daily run also drops the entry's \`pr_url\` and each session id the entry names, as the archived \`exclude.py\` did (techref:809; the archived code was not read: UNVERIFIED). Entries under \`closed/\` and \`info/\` exclude nothing. The exact key shape is UNVERIFIED: the evidence shows three (archive file name \`<owner>__<repo>__<number>.json\`, techref:321; plan row \`<repo-key>__<N>.json\`, SPEC.md:180; closeout's \`--key\`, settle.sh:1025-1028, which accepts a limited character set), and the restore pull request must pick one.`
- Rationale: C-002 (88%, unanimous); INV-009 (three things removed); INV-011 (three key shapes).
- Risk: Medium (key shape is open).

### CH-04 D1 read states and ordering (Variant C R-D1-3; Variant A R-D1-5; INV-010, INV-012, INV-013; points C-003)
- Target: requirement R-D1-5 and requirement R-D1-4 in `## Requirements D1`.
- Approach: replace R-D1-5; append one sentence to R-D1-4.
- Text for R-D1-5: `R-D1-5. The entry source has the three states of FR-44 (SPEC.md:255) plus one: "could not read" (the entry folder or one entry is unreadable or malformed), "zero entries" (the writer is present and the folder is empty or does not exist yet because nothing was written), "entries", and "wrong root" (the observer and the writer resolve different per-user roots, FR-46; its own state as in FR-79, never "zero entries"). On "could not read" the run says so, excludes nothing from the unreadable part, still processes valid unrelated entries, and marks the result incomplete; it never claims to be complete. A missing folder with the writer present is "zero entries", not "could not read".`
- Text appended to R-D1-4: ` Entries are read in sorted key order so repeated runs give identical output.`
- Rationale: C-003; INV-010 (lazy folder creation), INV-012 (ordering), INV-013 (wrong root).
- Risk: Low.

### CH-05 D1 continuity (Variant C R-D1-5 and AT-2; INV-001; point C-004)
- Target: `## Requirements D1`, new requirement after R-D1-7.
- Approach: insert.
- Text: `R-D1-8. Suppression is on only while the full entry display is on (the writer is present and the entries are readable; see R-D2-8). While the display is limited to titles and links, the daily report keeps every issue, so a waiting owner decision is always visible in at least one place. Retiring the daily report is not part of D1 and needs its own owner decision (OA-25a in the seed brief).`
- Rationale: INV-001 (HIGH): with suppression on and a titles-and-links display, the decision is visible nowhere.
- Risk: Low.

### CH-06 D2 session display and liveness source (Variant C R-D2-4; INV-002 (HIGH); points C-005, X-001)
- Target: requirement R-D2-6 in `## Requirements D2` (contract layer).
- Approach: replace.
- Text: `R-D2-6. Session display. The entry record holds only \`session_id\` for each session (FR-46, SPEC.md:257), so it cannot say whether a session is alive. Liveness comes from the observer's own current sweep read, whose states follow FR-79 (SPEC.md:262: a missing, old or wrong-root file is its own state, never "no sessions"), or from a record field only if issue 716 C14 defines one (UNVERIFIED). For each of the two sessions the display shows exactly one of: (1) the session id, when a current read shows the session live; (2) "no live session: <reason>", when a current read shows it absent or finished and that source gives a reason; (3) "no live session, reason not recorded", when a current read shows it absent or finished and no reason exists; (4) "session availability unknown", when there is no id, the read failed, or the read is old. Reasons come only from a source; the display never invents one. "No live session" is never shown without a current successful read. The display never shows an empty cell.`
- Rationale: X-001 (92%, unanimous), A's wording "no live session: unknown" was conceded by its advocate; INV-002 shows the record cannot carry liveness.
- Risk: Medium (depends on S5 sweep data and on C14).

### CH-07 D2 allowlist and `how` (Variant C; Variant B R-D2-3)
- Target: requirement R-D2-3.
- Approach: append one sentence.
- Text: ` The field \`how\` stays hidden until it is reviewed (SPEC.md:263).`
- Rationale: round 1, A's advocate concession; FR-80.
- Risk: Low.

### CH-08 D2 length cap (Variant B R-D2-4; point C-007)
- Target: requirement R-D2-5.
- Approach: replace.
- Text: `R-D2-5. Length cap. Block fields are length-capped (FR-80, SPEC.md:263). The cap value, the field allowlist, whether \`how\` may show, and what "old" means for a sweep read are the owner's inputs (SPEC.md:500, 559); this spec states no number. \`terminal.clip\` (render.py:4) is the column cut only, not the FR-80 cap. A test uses a field longer than whatever cap is set (the plan's example is 5,000 characters, SPEC.md:263).`
- Rationale: C-007 (83%, unanimous B); INV-005 (the meaning of "old" is a plan owner input).
- Risk: Low.

### CH-09 D2 assignee (Variant B R-D2-7; INV-007; point A-001)
- Target: requirement R-D2-7.
- Approach: replace.
- Text: `R-D2-7. Assignee. Show \`human_assignee\` as the record gives it (a field of the archived entry contract, techref:805; UNVERIFIED for C14); never infer it from the issue's \`assignees\`. If it is null or empty, show "no human assignee". If a value is not text or names more than one person, show each as text through the sanitiser, never as a program representation of the value. Nothing person-specific is hardcoded in shipped code or config (FR-46, SPEC.md:257).`
- Rationale: A-001 (majority B); INV-007 (the sanitiser turns null into an empty cell and any non-text value into its repr, sanitize.py:35-40).
- Risk: Low.

### CH-10 D2 writer presence (conceded flaw of Variant A R-D2-8; Round 2 resolutions of A, B and C; INV-003, INV-004; points C-008, A-005)
- Target: requirement R-D2-8.
- Approach: replace.
- Text: `R-D2-8. Writer presence. One shared check decides whether the writer exists. It does not read entry files (a hand-built entry, or an entry the archive's \`move_to_closed\` wrote, does not prove a writer: techref:805-806), and it never runs the closing operation \`report-entry --closed\`, which changes state. The nearest existing signal is closeout's probe (\`superclaude orchestrator report-entry --help\` failing means absent, settle.sh:1037). Limits: a failed check can also mean the command is not on the observer's path or is broken, so the display says "could not check the writer" and not "absent"; a passing check proves only that the command exists, so full display also needs a separate successful read of the entries. The observer's collector runs only three fixed command shapes (adapter.py:1-7), so the design must either add this check to that list or use an in-process lookup; which one is UNVERIFIED and left to the design stage. The result is computed at start-up and again on an explicit refresh and is never kept across a refresh. While the writer is absent or unchecked the display shows titles and links only (FR-80, SPEC.md:263).`
- Rationale: C-008 and A-005 were unanimous TIEs ("no variant had a sound detector"); this wording takes the common ground of the three Round 2 resolutions and the probe's limits.
- Risk: Medium (the check mechanism is left open on purpose).

### CH-11 D2 session match and link validation (Variant C R-D2-3, R-D2-7; INV-006; point C-006)
- Target: `## Requirements D2`, wiring layer, new requirement after R-D2-12.
- Approach: insert.
- Text: `R-D2-13. Session match and links. A session in an entry is matched to a live session only by exact id. The existing exact join (view.py:898-902) matches a question's \`dispatch_id\`, a different identifier; which id the entry's \`session_id\` holds (an Orca dispatch id, a transcript id or a terminal handle) is UNVERIFIED and must be fixed in C14 before the match is written. Checking a link target (scheme and id shape) is a separate step from cleaning text; the sanitiser does not validate a target (sanitize.py:4-5). An unsupported or invalid target stays plain text.`
- Rationale: C-006 (83%, unanimous C); INV-006.
- Risk: Medium.

### CH-12 D2 restart trigger (INV-016; Variant B build order)
- Target: requirement R-D2-12.
- Approach: replace.
- Text: `R-D2-12. Restart trigger: the owner has un-parked D2 (G7); issue 716 C14 has landed; plan stages S5 and S12 have landed; the owner has named the FR-80 allowlist. For anything beyond titles and links, \`report-entry\` (S15c, SPEC.md:499) must also have landed; until then the display stays at titles and links (FR-80).`
- Rationale: INV-016: all other gates can pass while the writer has not landed.
- Risk: Low.

### CH-13 D3 residue (Variant B R-D3-4; point C-014)
- Target: requirement R-D3-2 in `## Requirements D3`.
- Approach: append.
- Text: ` What neither FR-46 nor issue 719 covers is where the report session itself lives; the owner has said not to pursue it. If the scope is ever reopened, migration and rollback are defined only after the chosen locations have been inspected.`
- Rationale: C-014 (68%, unanimous B); C's inspection-before-migration rule.
- Risk: Low.

### CH-14 D4 mechanism (Variant C R-D4-3; point C-010)
- Target: requirement R-D4-3.
- Approach: replace.
- Text: `R-D4-3. If D4 is ever un-parked and the owner has named the repository, the exact files, the canonical version and the permitted operation: compare the two copies and report the differences; obtain a separate owner go for any write; apply only the approved changes; compare again. There is no automatic synchronisation loop and no write without that go. Nothing in D4 may touch SuperClaude-Org.`
- Rationale: C-010 (65%, unanimous C); accepted by A's and B's advocates in Round 2 on the condition that the separate write go stays.
- Risk: Low.

### CH-15 Gates (INV-016)
- Target: gate table in `## Dependencies and Gates`; the "Gates per item" paragraph.
- Approach: insert one row; amend one sentence.
- Text for the new row: `| G9 \`report-entry\` landed (S15c) | any D2 display beyond titles and links | SPEC.md:499, 263 | not built |`
- Text amendment: in "Gates per item", add after the sentence about the D2 wiring layer: ` Full D2 display (more than titles and links) also needs G9.`
- Rationale: INV-016.
- Risk: Low.

### CH-16 Acceptance tests (Variant C AT-1, AT-2, AT-5; INV-001, INV-006, INV-007, INV-010, INV-012)
- Target: test table in `## Acceptance Tests`.
- Approach: update AT-D2-2; insert new rows after AT-D1-3 and after AT-D2-6. Keep the order of existing ids; keep the "Runnable today" and "Kind" columns.
- Rows to insert after AT-D1-3 (all "no (needs G1, G7)", kind fixture):
  - `AT-D1-4`: two repositories, each with issue number 12, one has an entry; only the matching repository's issue is excluded (R-D1-2).
  - `AT-D1-5`: for one entry, the daily output drops the issue url, the entry's \`pr_url\` and each session id named by the entry (R-D1-2).
  - `AT-D1-6`: with the display limited to titles and links, the daily report keeps the issue; with full display on, the issue is excluded and its waiting question is still shown in the entry (R-D1-8).
  - `AT-D1-7`: the entry folder is missing with the writer present gives "zero entries"; an unreadable folder gives "could not read" and an incomplete result with valid entries still processed; a different root gives "wrong root" (R-D1-5).
  - `AT-D1-8`: the same inputs read twice in a different directory order give identical output (R-D1-4).
- Text for AT-D2-2: `Same record. Four session cases: live (id shown); not live with reason ("no live session: worktree removed"); not live without reason ("no live session, reason not recorded"); no id, failed read or old read ("session availability unknown"). Never an empty cell and never "no live session" without a current successful read (R-D2-6).`
- Rows to insert after AT-D2-6 (contract layer rows run after G3, G4, G5 and G7 only):
  - `AT-D2-8` (fixture): a refresh while an entry is half written shows no mixed record, writes nothing, and other valid entries stay usable (R-D2-2).
  - `AT-D2-9` (fixture): the writer check fails (command missing, or not found on the path); the display shows "could not check the writer" and titles and links only, never "absent" (R-D2-8).
  - `AT-D2-10` (fixture): a null, empty and two-person assignee show "no human assignee", the same, and two names as text (R-D2-7).
- Rationale: the new requirements need tests; C's AT-1 is split into separate cases as C's advocate conceded.
- Risk: Low.

### CH-17 Decisions, part 1: sequencing and the restore branch (Variant C ordering rule; points S-003, C-012, A-003)
- Target: opening paragraph of `## Owner Decisions`; Decision 3 context.
- Approach: replace the opening paragraph; amend Decision 3.
- Text for the opening paragraph: `None of these questions is needed to keep the hold. Ask only the next applicable one, in chat, after the owner reopens work, and record the answer; never ask the owner to write a file. The restore itself (Appendix B.3 action 1, SPEC.md:786; issue 720) belongs to issue 720 and is not asked again here. On a "No" there, FR-45, FR-46 and FR-48 are dropped or rewritten (SPEC.md:786): D1 has no daily run to filter, D2 re-targets whatever replaces the writer, and neither is cancelled automatically.`
- Decision 3 context: add the sentence `On a restore "No" (see above) D1 and D2 are reassessed against any replacement skill.`
- Rationale: S-003 (TIE: A's blocks plus C's rule), C-012, A-003 resolutions.
- Risk: Low.

### CH-18 Decisions, part 2: remove D3 and D4 questions and add the field decision (points C-009, X-003, C-007; INV-005)
- Target: Decisions 4 and 5 and Decision 6 in `## Owner Decisions`.
- Approach: replace Decisions 4 and 5 with a "Deferred findings" paragraph; add a new Decision 4; renumber Decision 6 as Decision 5.
- Text of the "Deferred findings (no question now)" paragraph, placed after the last decision: `Deferred findings, not questions. D3 is "not pursued; its safety parts are covered by FR-46 and issue 719; what remains is where the session lives". D4 is "not pursued; the target of the IronFlow copy is UNVERIFIED". These are asked only if the owner changes scope.`
- Text of the new Decision 4: `**Decision 4. Which fields may the observer show, and what are the limits?** Context: FR-80 shows entry fields only from an owner-named list and caps block fields; the plan leaves the list, the cap, whether \`how\` may show and the meaning of "old" to the owner (SPEC.md:500, 559). Risk: an arbitrary number or age would become a default. Recommended answer: record the list and the numbers in chat when D2 is un-parked, not before. - Name them now: recorded in this spec's tests; D2 stays held. - Later: R-D2-3, R-D2-5 and the "old" meaning stay open until un-parking.`
- Rationale: C-009 and X-003 (unanimous C after Round 2); C-007; INV-005 (the question block omitted `how` and "old").
- Risk: Low.

### CH-19 Risks (INV-001, INV-002, INV-003, INV-006)
- Target: risk table in `## Risks`.
- Approach: append four rows after RK-8.
- Rows: `RK-9 | A session is shown as gone when it was only unproven | Medium | The owner is told a live worker is dead | R-D2-6, AT-D2-2`; `RK-10 | Suppression plus a titles-and-links display hides a waiting owner decision | Medium on restore | The decision is visible nowhere | R-D1-8, AT-D1-6`; `RK-11 | The entry's session id and the join id are different identifiers | Medium | Every session reads "unknown" or matches across namespaces | R-D2-13`; `RK-12 | A failed writer check is shown as "absent" | Medium | Full display is turned off by an unrelated fault, or on over unreadable records | R-D2-8, AT-D2-9`.
- Risk: Low.

### CH-20 Front matter and title
- Target: front matter and H1.
- Approach: replace.
- Text: front matter `variant: merged`, `persona: merged (base Variant A)`, `issue: 718`, `status: complete`, `created: 2026-12-01`; H1 `# Issue 718 report views (D1 to D4): merged requirements specification`.
- Also: replace the sentence "Architectural stance of this variant" with "Architectural stance" (remove "of this variant"); replace every "this variant" with "this spec".
- Risk: Low.

### CH-21 Out of scope
- Target: `## Out of Scope`.
- Approach: append one bullet.
- Text: `- Choosing numeric caps, the field allowlist or the meaning of "old"; those are the owner's inputs (SPEC.md:500, 559).`
- Risk: Low.

### CH-22 Provenance and a closing note
- Target: end of document.
- Approach: append `## Open Items` with four bullets: `- How the writer-presence check runs (R-D2-8) and what the entry's session id holds (R-D2-13): UNVERIFIED until C14 and the design stage.`; `- The key shape for a repository-qualified issue (R-D1-2).`; `- What "old" means for a sweep read (R-D2-5; owner input).`; `- The C14 field list (every D2 field name is provisional).`
- Risk: Low.

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stays or the idea is dropped |
|---|---|---|
| S-005 | Variant C's absolute-path evidence lines | A spec kept in the repository should carry repo-relative paths so it works in any checkout; no decision turns on it (debate: 62%, "no decision turns on it") |
| C-007 | Variant C's proposed caps 256 and 1,024 | Unsourced numbers would become defaults; C's advocate withdrew them in Round 2 |
| C-012 | Variant C's first question "un-park D1 and D2?" | Duplicates the restore question in issue 720; C's advocate conceded in Round 2 |
| C-009, X-003 | Variant A's Decisions 4 and 5 and Variant B's Decision 3 (questions about D3 and D4) | No question about D3 or D4 is needed to keep the hold; replaced by the deferred findings paragraph (CH-18) |
| C-008, A-005 | Variant A's file-shape writer detection | Withdrawn by A's advocate: file presence is defeated by hand-built and archive-written entries (techref:805-806) |
| Probe INV-014 | Transition window when both the restored daily skill and `report-entry` could move one entry | Rated LOW and already gated by G1; noted in the merge log, no text added |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| CH-03, CH-06, CH-10, CH-11 | Medium | Wording depends on facts marked UNVERIFIED (key shape, liveness source, check mechanism, id namespace) | Revert the single requirement; the UNVERIFIED marks stay visible to the reader |
| All others | Low | Additive or conceded replacements | Revert the single change |

## Review Status

Auto-approved (no `--interactive`). Timestamp 2026-12-01T09:05:00Z. CH-05, CH-06 and CH-10 resolve the two HIGH invariant findings (INV-001, INV-002) and the writer-detection finding (INV-003); they were not debated by advocates after the probe, so the merge log and the return contract record that fact.
