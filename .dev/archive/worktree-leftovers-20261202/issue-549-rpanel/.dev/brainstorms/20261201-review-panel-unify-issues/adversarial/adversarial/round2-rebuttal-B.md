### Variant B Rebuttal (sonnet:analyzer)

Scope: the criticisms of B raised by A (weaknesses 1 to 6) and C (weaknesses 1 to 6) in Round 1, plus A's Round 2 points B3, B4 and B5. Owner facts of 2026-12-01 are binding. Files re-read at HEAD of this worktree are cited in New evidence.

**Response to criticisms**

*From A (Round 1)*

- **A1 (names `/sc:issue --create` as the creation route).** Conceded. `issue-921.txt` lines 945 and 996 rule it out and owner fact 1 fixes the route: copy the 921 template, fill the copy, `gh issue create --repo IronbellyOrg/IronClaude --body-file <copy>`. The merge uses that for the parent and every child.
- **A2 (comments on #877, #733, #734, #878).** Conceded. Delete coordinator step 6 and the disposition row. Owner fact 3 allows writes only on 549, 520, 487 and new issues. Those dependency links go in the parent's Related section and in the new children.
- **A3 ("Decision:" label; cards D6 and D11 "block parent creation" yet live in the parent's first comment).** Label conceded: it becomes "Owner answer 2026-12-01" (X-002). On the cards: remove "Parent creation" from the Blocks column of D6 and D11. The sibling shape for #487 stays as an agent pick in the parent body until the owner answers D6; it blocks nothing at creation.
- **A4 (no plan document, so no OQ-7 owner or per-contract decisions).** Content conceded, container contested. A's gate-P list (11 contract decisions, OQ-7 owner and date, cutover order, quoted card answers) is required. A's Round 2 point that three code PRs are a bad place to hold it is fair. New position: one plan record, posted as the second comment on the parent (not in the body, so it does not compete for the first 20,000 characters, and not a sub-issue). It is posted when S4 is claimed, because it needs card D1. Gate P content becomes the acceptance list of that comment. The 13-commit fate stays in S1.
- **A5 (supersession comments only at the end).** Conceded. Owner fact 3 authorizes the comments on 549, 520 and 487. Post them as soon as the parent and all children exist. Only the close waits for the owner's answer to D8.
- **A6 (entry-point document last; row-skipping claim rule; `--repo` flag; "ten sub-issues").** All four conceded. The present-state caller map moves into S1; S10 keeps the final-state update. Claim order is strictly one at a time. `--repo` is dropped (`issue.md` lines 9 and 67). The count is stated from the table.

*From A (Round 2)*

- **B3 (A's RP-12 must stay or #549 is not "fully superseded").** Rejected. Seed line 39 lists "dropped as stale with a reason" as a valid disposition of an item. The item-by-item mapping posted on #549 (AC5 replaced by the per-claim worktree, AC6 done in S1 as a record, AC8 dropped with D8 and D10) is exactly what fact 3's "fully superseded" test needs. A child whose gate is "old worktrees finished and deleted" would also create a deletion event that D10 forbids without a per-item go, and it puts a process step back on a feature programme (RC3). I accept that AC5, AC6 and AC8 must never be dropped silently.
- **B4 ("unconditional" rejected; S11 may never exist, against "every sub-issue exists").** Conceded. Seed line 37 says every sub-issue exists and is linked. S9 and S11 are created now. A deferral is a close with a comment, so the parent can still close.
- **B5 (parent body cannot hold the plan).** See A4. Conceded in container, kept in lightness: no plan child, no separate review gate beyond the content list.

*From C (Round 1)*

- **C1 (authority and route).** Same as A1 and X-002. Conceded.
- **C2 (off-list comments).** Same as A2. Conceded.
- **C3 (removing the plan removes detail).** Same as A4. Conceded on content.
- **C4 (ordering not fixed).** Conceded; see A6.
- **C5 (caller map too late).** Partly conceded: present-state map in S1, final update in S10.
- **C6 (telemetry stays in 487 only because no consumer exists).** Conceded on ownership. `review/telemetry.py` and `review-telemetry/1` own the shared run format and #487's `lab` extends it. Fields (lanes, dollars, reconciliation) are built when a consumer exists, so no #487 work lands on the parent's close path.

**Updated assessment**

- **A** is the right base for the record and the write limits. After its concessions it has no write outside fact 3, no circular card and a close rule that can be met. Two items I still resist: RP-12 as a child (see B3) and the plan as a sub-issue with its own review gate (a parent comment carries the same content). A's new evidence (a lint test, the claim flag, blocked-by links) is correct and checked below.
- **C** withdrew every defect I raised in Round 1 (write scope, close rule, parallel exception, lint probe). What survives and is worth merging: the maintainability boundary (U-019), the reviewer cap and spec-branch risks (U-020, U-021), rollback in the close rule (U-022) and telemetry ownership.
- **B** after its own concessions keeps: baseline first with stop on red, the tier-file and golden-hash coupling for the Fable check, quality-eval hygiene (re-grade, minimum detectable effect), card D12, a gate on every child, and the root-cause table as the explanation of why each choice was made.

**New evidence**

1. **A's lint-test claim is right.** `tests/cli/reflect/test_panel_contract_lint.py` exists and line 112 reads `assert pl.CONTRACT_VERSIONS == ("1.8.0", "1.9.0")`. B's "exact `panel_lint` command UNVERIFIED" and C's `review panel lint --help` are both replaced by `uv run pytest tests/cli/reflect/test_panel_contract_lint.py -q`, which G-base already covers through `tests/cli/reflect`.
2. **The 20,000-character limit is an inference, not a measurement.** `issue-921.txt` line 997 labels it "INFERRED, script not run" (the claim is at lines 945 and 997 of that file). Keeping Done-when in the first 20,000 characters is still prudent and cheap, but it is a weak ground for forcing the plan into a child. This supports a parent comment as the plan's home.
3. **Blocked-by links can deadlock a conditional child.** `issue.md` line 16: `--claim` stops with `E-BLOCKED` while any blocker is open. If every row is chained "blocked by the previous row", a deferred S9 that stays open blocks S10 forever. Rule for the merge: a deferred child is closed with a comment (owner's typed go), never left open.
4. **Blocked-by on #550 is a write on #550.** Per the orchestrator's check, `POST .../issues/{n}/dependencies/blocked_by` writes to issue `n`. So "#550 blocked by S1" breaks fact 2. Fix: put the #550 inventory first in the order (it is read-only and decision-free; B's S3 needs only evidence paths, not a green suite) and set "S1 blocked by #550", a write on S1. No link is ever written on #550. The sub-issue move itself uses `sub_issue_id` (numeric id, read first with `gh api repos/IronbellyOrg/IronClaude/issues/550 --jq .id`) and `replace_parent: true`, posted on the new parent's endpoint.
5. **Seed lines 37 and 39** (`seed-brief.md`) fix two merge rules: every sub-issue exists and is linked; every old item gets done, moved, kept separate, or dropped-with-reason.

**Per-point positions**

| ID | Superior approach | Reason (max 12 words) |
|---|---|---|
| S-001 | C | Absolute paths match the owner's full-path rule. |
| S-002 | NONE | Merge needs A's authority labels plus B's root-cause table. |
| S-003 | NONE | Keep how-to-read, root causes and boundary, each short. |
| S-004 | B | Comment column per row; blank for #550 and unlisted issues. |
| S-005 | A | Base column and stable IDs; #550 row carries full scope. |
| S-006 | B | Reusable G-base and G-contract; fix missing G9 numbering. |
| S-007 | A | Separate section keeps never-blocks-merge and override record. |
| S-008 | B | Table with D8 close card and D12; drop answered cards. |
| S-009 | NONE | Re-derive ask order after removing owner-settled cards. |
| S-010 | A | Runnable verification block with expected output is checkable. |
| S-011 | B | Table with evidence and mitigation columns scans faster. |
| S-012 | NONE | Union of rows; dropped list must keep AC5, AC6, AC8 dispositions. |
| S-013 | B | Fullest body; Done-when stays inside first 20,000 characters. |
| S-014 | NONE | Both lists hold now-verified items; prune to one list. |
| C-001 | B | Template first-comment reason is checkable; keep A's counter-argument. |
| C-002 | A | Parent shape is now an Owner answer row, not a pick. |
| C-003 | NONE | One plan record as parent comment; A's gate-P content list. |
| C-004 | A | Sibling linked; fact 3 keeps #487 open; C implies child. |
| C-005 | B | Fable check must settle tier-file entries and golden hashes. |
| C-006 | C | Name review telemetry as shared owner; build fields later. |
| C-007 | A | Spec refresh is #487 work; no extra child. |
| C-008 | B | Product half of #489 done; no alignment child. |
| C-009 | A | Move #550 only; scope split lives in parent table. |
| C-010 | A | Only variant that kept #550 writes behind an owner gate. |
| C-011 | A | No comments outside 549, 520, 487; link #890 from parent. |
| C-012 | A | All sub-issues created and linked, as seed line 37 requires. |
| C-013 | NONE | Baseline first, present-state map early, final document last. |
| C-014 | A | Present-state map first; final-state update later. |
| C-015 | B | Model, prose folds, stoprule commit as three reviewable steps. |
| C-016 | B | Spec-panel before reflect and workflow; stoprule depends on model. |
| C-017 | A | Inventory early because evidence is already being lost. |
| C-018 | B | Account at start; mapping comment discharges AC5, AC6, AC8. |
| C-019 | B | No standing worktree; each claim creates its own. |
| C-020 | B | Record baseline first; stop everything on red. |
| C-021 | B | Adds verdict count, contract diff and lint test file. |
| C-022 | B | Every child names a gate; no gate-less rows. |
| C-023 | A | Pre-registered rule, INVALID runs, override never a pass. |
| C-024 | A | All created now; deferral is a close with comment. |
| C-025 | NONE | Cards minus answered ones; keep D8 closure and D12 headless. |
| C-026 | A | Strict order, runnable check, blocked-by links on new issues. |
| C-027 | NONE | Link comments at creation; close only after D8 and mapping. |
| C-028 | B | Three checkable conditions incl. 520 substance; add C rollback. |
| C-029 | B | Opt-in panel engine, flip as separate gated child. |
| C-030 | A | Explicit card stops wonsol status being assumed. |
| C-031 | B | Fuller out-of-scope list incl. Decide module and #489. |
| C-032 | A | Alignment record belongs in the plan record. |
| X-001 | A | New parent; counter-argument recorded; fact 1 settles it. |
| X-002 | A | Agent pick labelled as pick; B's "Decision" label wrong. |
| X-003 | C | No card should block parent creation; moot under fact 1. |
| X-004 | B | Reason holds; correct #549 to six comment blocks. |
| X-005 | A | Fact 2 move with replace_parent leaves #549 childless. |
| X-006 | B | Per-claim worktree via issue.md line 16; no standing one. |
| X-007 | B | Per-claim worktree; C's final worktree child withdrawn. |
| X-008 | A | Kept every unlisted write behind an owner gate. |
| X-009 | A | No coordinator comments on unlisted issues. |
| X-010 | B | Link #890 from parent body only; no #550 write. |
| X-011 | A | `--claim <N>` confirmed; `--repo` not a flag. |
| X-012 | NONE | Use fact 1 route: copy, fill, `gh issue create --body-file`. |
| X-013 | A | One child at a time; no parallel exception. |
| X-014 | A | Fixed order; blocked-by links make claim tool enforce it. |
| X-015 | A | Every close condition has an owning child, all created. |
| X-016 | A | Worktree rule mapped by comment, not a parent close rule. |
| X-017 | B | Re-test gate cites host card; C's reference was wrong. |
| X-018 | NONE | Gate is test_panel_contract_lint.py, verified present at HEAD. |
| X-019 | B | Tier-file Fable entries decided with the check. |
| X-020 | C | Shared format owner is review telemetry; 487 extends it. |
| X-021 | A | Present-state caller map first, per both cross-compares. |
| X-022 | A | Plan must name OQ-7 owner, eleven contracts, cutover order. |
| X-023 | A | Pointer comments posted when children exist, not at end. |
| X-024 | A | Pass, fail, inconclusive and override recorded separately. |
| X-025 | A | Count in text must equal table; all rows created. |
| X-026 | A | No PR invented for escalation; sources show behavior only. |
| A-001 | QUALIFY | API verified by docs; needs numeric id and replace_parent. |
| A-002 | QUALIFY | Test files exist, none run; S1 records baseline first. |
| A-003 | QUALIFY | Close only after mapping posted and D8 answered; #487 stays. |
| A-004 | QUALIFY | Serial is fine; ask blocking cards in stated order. |
| A-005 | REJECT | Order is text-only today; add blocked-by on new issues. |
| A-006 | REJECT | Only fact 1 route is valid; `--create` ruled out. |
| A-007 | QUALIFY | Safe only with tier entries and golden hashes same PR. |
| A-008 | QUALIFY | Rig acceptable once headless-rule card D12 is answered. |
| A-009 | QUALIFY | Local evidence only; ask owner about other checkouts. |
| A-010 | ACCEPT | Holds because every claim re-checks HEAD and open PRs. |
| A-011 | QUALIFY | Agent pick only; owner decides any default flip. |
| A-012 | QUALIFY | Maps in part; round-trip test and named fallback required. |
