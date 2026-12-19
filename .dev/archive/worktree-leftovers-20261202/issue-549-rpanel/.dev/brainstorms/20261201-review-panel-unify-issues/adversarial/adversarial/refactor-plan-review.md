# Review of refactor-plan.md (Step 4, analytical reviewer)

Folder F = `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/`. Plan under review: `F/refactor-plan.md` (line numbers below are that file's). Ground truth: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/` and its `task2/src/` copies.

## Verdict: FAIL

Four blocking findings (B-1 to B-4). All four have a small fix. The plan is otherwise sound: the five HIGH invariants are mostly resolved, the three unresolved tally points are settled, and the write plan stays inside the owner's limit. Nine Medium and five Note findings follow.

## Blocking findings

### B-1 (Missing): RP-3 cannot close, because #550's "durable place" is never named by anything that runs before it

- Evidence: line 27 gives RP-3 the work of #550 ACs 1, 2, 3 and 6. #550 AC3 reads "Proven designs and their evidence are recorded in a durable place named by the plan" (`task2/src/issue-550.json`). AC4 says each proven design is folded in "as the unification plan decides". The plan is RP-4 (line 28), which is blocked by RP-3 under the strict chain. RP-4's content list (line 28) has no durable destination and no incorporation route. The word "durable" appears nowhere in the plan (grep, no match). The 2026-11-24 review on #549 (`task2/src/issue-549.txt`, Dependencies) says #550 depends on the plan for exactly this.
- Effect: RP-3 absorbs an AC that only RP-4 can answer, so RP-3 cannot close and the chain stops at RP-3. RP-13 (line 37) folds designs in "as the plan decides" with no plan text to follow.
- Exact fix: (1) take AC3 out of RP-3's "Absorbs" list and give it to RP-13 (recording) with RP-4 (naming the place). (2) Add to RP-4's content: "names the durable place for the experiment inventory and proven-design evidence, and the incorporation route for each proven design (550 ACs 3 and 4; 549 comment 2026-11-24, dependencies)". (3) RP-3 posts its inventory in its own issue and on the parent only. (4) RP-13 starts from RP-4's destination.

### B-2 (Decision): RP-12 and close rule (b) cannot be met when the owner answers card D2 with b or c (residue of INV-005)

- Evidence: line 36 says RP-12 shows spec-panel, reflect (`panel` engine) and workflow "resolve the same panel template" with no condition. Line 51 close rule (b) requires that check to pass. Line 45 lets the owner answer D2 with (b) "520 AC4 recorded as not covered" or (c) "leave". Under b or c, workflow never reaches the panel (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:91` calls reflect with defaults, and the legacy engine never calls the panel), so the workflow leg is false or empty and the parent cannot close.
- Fix: write the workflow leg of RP-12 and of rule (b) as conditional: "required only if D2 is a; if D2 is b or c, the test asserts workflow's documented path (reflect default engine `legacy`, no panel) and 520 AC4 is mapped in the #520 comment as 'not covered, owner answer D2, date, words'". Add the same conditional to the RP-12 line in Change 6 (line 63) and to RP-11 (empty under b or c: closes as not planned with the owner's answer named).

### B-3 (Decision): card D8 plus close rule (c) lets #487's old owner gate hold the parent open

- Evidence: line 45 makes the headless-Claude backlog rule a card (D8, "no agent pick"). Line 51 rule (c) needs every card "answered or marked moot". The question has been unanswered since 2026-11-17 (`task2/src/issue-487.txt`, comments 2026-11-17 and 2026-11-24). The base kept it out of the cards on purpose: "Parked, not a card here" (variant-1 line 198), and it kept #487 a sibling because a child would "hold the parent open on that gate" (variant-1 line 57). The seed says #487's gate "must not stall" the work. D12-a (sibling) is defeated if D8 still stalls the close. Nothing in the plan says who may mark a card "moot"; the 921 template lets only the owner set a card Decided (`task2/src/issue-921.txt` line 54, INV-014).
- Fix: in rule (c) write "every card except D8 is answered, or marked moot by the owner in chat with the reason; D8 is carried to #487 if still open when RP-14 closes, and no G-Q run starts before D8 is answered". State in Change 3 who may mark a card moot (the owner only).

### B-4 (Missing): agreed tally winners that are neither honoured nor listed under "Changes NOT Being Made"

- Evidence (tally lines): S-011 B, 3 of 3 (line 59); S-013 B, 3 of 3 (line 61); S-001 C, 2 of 3 (line 49); X-017 B, 3 of 3 (line 79); S-006 B, 2 of 3, only partly honoured (line 54).
  - S-011: B's risk table with evidence and mitigation columns. The plan appends to A's prose list (Change 12) and Change 16 only adds "likelihood and impact".
  - S-013: B's parent body composition (human block, agent block, fact register, index, pick-up note). No change covers it.
  - S-001: C's evidence register with full absolute paths. Not mentioned; the owner's own rule is to print full paths.
  - X-017: the re-test step names the quality-eval host card. Line 37 (RP-13) cites no card, though D7 is the host card.
  - S-006: B's reusable G-base plus G-contract blocks. Only G-A is carried; the `contract.py` diff check is not.
- Fix: add one row each to "Changes NOT Being Made" (with a reason) or add a short change: S-011 risks as a table; S-013 the filing skeleton; S-001 an evidence register with absolute paths; X-017 "RP-13 depends on card D7"; S-006 add a "contract.py unchanged" line to RP-10's gate.

## Medium findings

### M-1: wrong path for `panel_lint` in RP-1 (line 25)

Line 25 cites `src/superclaude/cli/review/panel_lint.py:187-190`. That file does not exist (`ls` fails). The module is `src/superclaude/cli/reflect/panel_lint.py`; `CONTRACT_VERSIONS` is at line 187 there. The plan's own words say "reflect panel_lint", so only the directory is wrong. Fix: change the path to `cli/reflect/panel_lint.py:187-190`.

### M-2: stale PR state in Change 12 (line 92) and no basis commit

Line 92 says "open PRs #953, #969, #951". `gh pr view` shows #969 MERGED 2026-12-01T06:44:04Z; #953 and #951 are OPEN. Also nothing in the plan says to re-read the fact register on filing day and record the `origin/integration` hash (INV-020, 53 commits past the report base). Fix: "open PRs #953 and #951; #969 merged 2026-12-01", and add "re-read facts on filing day, record the hash".

### M-3: renumbering is not specified, so old ids will leak into the merged text

The base uses RP-1 to RP-12 and D1 to D11 in many places (Gate P "stops RP-3", variant-1 line 118; "RP-7 may be closed as moved", line 204; "RP-12 no worktree", line 236; the comment drafts). Change 16 only fixes ranges. Change 6 says "Gate P content as in A", which would carry "RP-3" into a plan where RP-3 is now the inventory. The plan also has no card-to-child map: card D5 (wonsol) and D7 (eval host) are cited by no child, D1 and D4 have no options listed, and D2 and D3 have no stated pick. Fix: add an old-to-new table for RP and D ids, a "card blocks child" column, and the D1 options and picks (taken from A's D2).

### M-4: D3, G-Q1 and RP-10 contradict each other (INV-005 and INV-007 residue)

D3-a says a default flip follows "only after G-Q1"; D3-b says flip "after deterministic gates"; Change 7 (line 68) says "G-Q1 runs only after card D3-b, outside RP-10"; Change 15 makes the flip a follow-up. No child hosts G-Q1. Line 34 lets RP-10 flip the default "if D3 says otherwise" with no quality evidence. Nothing says openly that the parent can close with `legacy` as default and no blind-scored result. Fix: reword D3-b as "flip in RP-10 only after G-Q1 passes (hygiene from Change 7)", name RP-10's last step as the G-Q1 host under D3-b, and add one sentence to the parent shape that closing does not claim adoption.

### M-5: D11-a together with D9-b leaves #549 open for good

D9-b keeps #549 open until RP-14 closes; RP-14 records AC5, AC6 and AC8 "under card D11" (line 38). D11-a (the pick) means no standing worktree, so #549 AC5 ("new unification worktree created through Orca") and AC8 can never be met. Fix: state that the owner's D11 answer, with date and words, is recorded as the owner replacing AC5 and AC8; RP-14 then posts that, and the agent closes #549 (a write on #549 is allowed).

### M-6: no ordered write list (INV-018, INV-019, INV-012, A-001)

The write plan is spread over Changes 8 and 9. Missing: the order (parent, cards comment first, children in order with blocked-by links, body index edit, #550 move, pointer comments, closes last); search-before-create so a failure after N children does not leave duplicates; which fields `gh issue create --body-file` leaves unset (Type, Complexity, mode label; `issue-921.txt` line 992); a `wc -m` check against 65,536 and "Done when" inside the first 20,000 characters (Change 12 keeps only the risk); and a fallback if the sub-issue API fails (B's D9-b idea; all three variants assumed it works, tally A-001 QUALIFY). Fix: add one numbered "Write order" list to Change 9 with these five points. Closing #520 must come after its pointer comment is read back (INV-006).

### M-7 (Safety): "links only" on #733, #734 and #877 is ambiguous; Change 8 conflicts with card D10-a

Line 31 says RP-7 "unblocks #733, #734 and #877 (links only, no comments on them)". Per line 9, a blocked-by link is written on the blocked issue, so a dependency edge on those three would be a write outside the limit. Also line 73 says #550 is "never claimed, commented, edited or closed by an agent", while D10-a (line 45) closes #550 once RP-3 and RP-13 close, on an owner grant. Fix: "mention in RP-7's body only; no dependency edge or comment on #733, #734, #877, #890"; and in Change 8 add "except the close the owner grants under D10".

### M-8: #487 retained scope is not stated

Change 15 lists "engine, automation, statistics and spec library" as out of scope. #487 scope items 1 (declarative designs), 5 (scoring), 9 (template experiments), the preflight, acceptance 1 to 3 and the open questions other than D8 are not named. The 2026-12-01 suggested edit 6 (the "Blocks" line for `HOW-WE-WORK.md:266`) maps nowhere. Fix: add to the #487 comment line in Change 9: "every #487 item not named as moved stays in #487: scope 1, 2, 3 (Opus part), 4 (dollars), 5 to 9, preflight, acceptance 1 to 3", and carry suggested edit 6 into the #487 comment.

### M-9: card format and mootness rules

The 921 template requires a do-nothing option on every card and a "If you wait or do not answer" default line (`issue-921.txt` lines 361, 375). The plan's cards D1, D4, D5, D9 and D12 list no do-nothing letter and no default line (INV-013, INV-015). RP-5 has no stop rule if the digest field cannot map stoprule's ledger (INV-009; the plan has only a refusal test). Fix: one sentence in Change 3: "each card ends with a do-nothing option and a default line; for every card the do-nothing answer names the child fate and the mapping line", and one line in RP-5: "if the round-trip test cannot pass, card D1 is re-asked; no agent rewords 520 AC1b".

## Notes

- N-1: line 6 says "changes 3, 4 and 6 restructure the sub-issue table and the card set". The table is Change 2 (High risk in the Risk Summary); Change 6 is the gate table (Low). Should read "changes 2, 3 and 4".
- N-2: #550 "moved, linked, not claimed" appears only in Change 2's rationale (line 23), not in the integration point or the table. Add a row so the parent table shows it.
- N-3: tally S-009 and A-004 (QUALIFY): no owner answer order is restated after the cards were renumbered; the base order uses old ids. Add one.
- N-4: RP-5's gate uses "a stoprule fixture" (line 29), but stoprule is committed only in RP-7. Say the fixture is a recorded stoprule output from PR #940.
- N-5: 549's 2026-12-01 suggested related-list edit names #731; the plan's linked list (line 78) omits it. Add it to the parent's link list.

## Coverage map

| Source item | Mapped to |
|---|---|
| 549 AC1, AC2, AC7 link half | Already done (Change 13) |
| 549 AC3 plan, P2, P4, 2026-11-24 steps 1 and 3 | RP-4, RP-1 |
| 549 AC4 research half | RP-1 (accounting), RP-14 (final check) |
| 549 AC5, AC6, AC8 | RP-14, cards D9, D11 (see M-5) |
| 549 AC7 inventory, P5 | RP-3, RP-13 |
| 549 P1 pin, 1.8.0 gate, 36 tests, master target, thin tasklist module, branch names, #546, Coder#505 | Dropped list (base plus Change 14) |
| 549 components, related-issue edits | RP-2, parent links (N-5) |
| 520 AC1a, AC6 | RP-2; cli-portify dropped |
| 520 AC1b | RP-5 (card D1) |
| 520 AC2 residue | RP-6 |
| 520 AC3 | RP-10 |
| 520 AC4 | RP-11 (card D2; B-2) |
| 520 AC5 caller checks | RP-12 |
| 520 orchestrator-mode alignment (2026-11-13), C520-1, consequence grading | RP-4, RP-5 |
| 520 AC2 escalation, four AC5 behaviours, AC4 recording half | Already done |
| 487 scope 3 Fable half, acceptance 4 (product panels) | RP-8 |
| 487 scope 4 shared telemetry | RP-9 |
| 487 headless-Claude gate | D8 (B-3) |
| 487 scope 1, 5, 9, preflight, acceptance 1 to 3 | Kept in #487, but not stated (M-8) |
| 550 ACs 1, 2, 6 | RP-3 |
| 550 AC3 | Maps nowhere that can run (B-1) |
| 550 ACs 4, 5 | RP-13 |

Items that map nowhere: 550 AC3 (B-1); 487 suggested edit 6 (M-8); #731 in the related list (N-5).

## Check against the five HIGH invariants

| ID | Resolved? | Where |
|---|---|---|
| INV-001 | Yes | RP-3 is a new issue; Change 8 forbids claiming #550 (see N-2, M-7) |
| INV-002 | Yes | Change 4 rule (d); rule (a) counts new children only |
| INV-003 | Yes, verified | G-A starts with `make sync-dev` (Change 5). `.gitignore:127` is `.claude/*`; `.github/workflows/test.yml:127` is `make sync-dev` and `:131` is `make verify-sync`; both Makefile targets exist |
| INV-004 | Yes, with M-5 | Card D9-b, RP-14, Change 9 |
| INV-005 | Partly | Card D2 and RP-11 fix the reach; RP-12 and rule (b) stay unconditional (B-2) |

Tally points C-018 (hybrid, Change 2), C-028 (Change 4) and S-008 (Change 3) are each settled with a stated reason. The seven rows under "Changes NOT Being Made" match the tally winners (C-003 A, C-024 A, C-008 B, C-007 A, C-026 A, X-012 NONE, C-018 part).

## Write plan check

Inside the owner's limit, with two caveats (M-6, M-7). Allowed writes: comments on #549, #520, #487 (Change 9); #520 closed; #549 kept open and #550 removed from its sub-issue list; new parent, 14 children, blocked-by links on new issues only; the #550 move. Nothing is written on #550. #890, #489, #877, #733, #734, #878, #531, #552 are "linked from the parent only". Old issues are closed only when fully superseded (#520 yes; #549 no, because of AC8).

## What I checked

- Read in full: `refactor-plan.md`, `base-selection.md`, `convergence-tally.md`, `invariant-probe.md`, `diff-analysis.md`, `variant-1-opus-scribe.md`, `seed-brief.md`, and the four issue copies (bodies and comments) of 549, 520, 487 and 550. I did not read the other variants, the rebuttals or the transcript; I relied on the tally and the diff analysis for them.
- Compared every non-A and NONE tally winner with the plan's changes and its "NOT Being Made" table.
- Rebuilt the coverage map from each acceptance criterion, proposed-solution item and 2026-11-24 and 2026-12-01 suggested edit.
- Cross-checked card ids (D1 to D12) against children in lines 25 to 45, 63 and 91; checked the strict chain, the range text "RP-1 to RP-14", the change count (16) and the card count (12).
- Facts, by read-only command: `panel_lint.py` location and `CONTRACT_VERSIONS` line; `claude-fable-5-1` at `review-tiers.default.json` lines 17, 23, 38; `_is_fable` at `panel.py:76` and "Generic panels are not checked" at `:87`; `.gitignore:127`; `test.yml:127,131`; `make sync-dev` and `make verify-sync` targets; the named test files and the golden fixture exist; `test_verdict_mapping.py` has 38 tests; `/sc:issue --claim` has no `--repo` flag and stops on open blocked-by links (`~/.claude/commands/sc/issue.md` lines 9 and 16); PR #969 merged, #953 and #951 open; #550 id 6392138041 with parent #549.
- Not checked: the "184 MISSING lines" run (taken from the probe), the 13-commit count, PR numbers and merge dates other than #969, and `panel.py:249-254`.
- No file other than this one was written. No GitHub write was made.
