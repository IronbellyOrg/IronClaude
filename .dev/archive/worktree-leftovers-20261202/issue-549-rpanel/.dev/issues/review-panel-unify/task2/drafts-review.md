# Review of the Review Panel issue drafts (task 2)

Reviewer: independent, read-only. Date: 2026-12-01. Drafts folder: /home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task2/drafts/

## Verdict: FAIL (2 blocking, both Decision, both small text fixes)

Blocking ids: B1, B2.

## What I checked

- Template: every heading, tag, table column and marker of 921 Full part 1 and part 2 and of 921 Standard, by reading and by grep counts. Parent body ends with `<!-- issue-template: full -->`, cards comment with `<!-- issue-template: decision-cards -->`, every child with `<!-- issue-template: standard -->`. All 12 cards carry Identity, Need (4 bullets), Conflicts, Context, Options, Pick, Unknowns, Effects, Would flip, Response and the "If you wait" line (12 of 12 each). Every card has a do-nothing option.
- Spec: the 14 children, order, dependencies, gates, close rule (a) to (e), the 12 cards and picks, the #550 row, coordinator instructions, risks.
- Coverage of every AC and proposed-solution item of #549, #520, #487 and #550 against the three pointer comments, the parent and the children.
- Write scope in every draft (grep for #877, #733, #734, #890, #878, #550 and SuperClaude-Org).
- Facts: parent F1 to F19 and about 40 child facts and paths, re-run read-only against origin/integration (`a84c7af6f`, local ref, not re-fetched) and with `gh ... view`.
- Plain English and size.

## Passed

- No em dashes or en dashes in any draft. The two forbidden claim and accuracy-check literals do not appear. No SuperClaude-Org text.
- Sizes: parent body 59,989 characters (`wc -m`), plus at most 2 per placeholder (15 placeholders) is about 60,020, under 65,536. Cards comment 37,532. Largest child 11,978.
- Write scope is clean. Every draft forbids comments and edges on #877, #733, #734, #890, #878 and any write on #550 except the D10-a close. The three comments go only to #549, #520, #487, and the plan closes only #520. No labels, assignees or Orca link flags. (A mention of #550, #877 or #890 in a body makes GitHub add an automatic cross-reference on that issue's timeline. That is not a comment and the spec calls for the links, so it is a Note only.)
- Facts re-run and correct: F1 (`CONTRACT_VERSIONS`, line 187), F2 (38 tests), F3, F4 (no `cli.review` import in `cli/reflect`), F5 (20 modules), F6 (`wonsol`), F7, F8 (docstring at `panel.py:87`; the Fable check is the reflect-only profile, lines 78-134), F9 (tier file lines 17, 23, 38, 40), F10 (`.gitignore:127`), F11 (`test.yml:127,131`), F12 (PR 969 merged 2026-12-01T06:44:04Z), F13 (953, 951 open), F14 (940, 886, 873 merged), F15, F16 (#550 parent is #549), F17 (`[550]`), F18 (13 commits), F19 (53 behind). Also: `6c0984326` and `c44c98a77` are in origin/integration and origin/master; the 11-contract port list (`findings.md:516-546`) has 11 entries in list 1; `spec-panel.md:261` and `:266-268`; `sc-workflow-protocol/SKILL.md:91,95`; `document_review_loop_prompts.md:68-70`; `sc-reflect-protocol/SKILL.md:87,311,338-349,453-454`; `ledger.py:17`; `telemetry.py:17`; `test_review_ledger.py:277,476`; `test_spec_panel_review_loop.py:117`; `test_review_panel.py:294`; the 9 template files; installed stoprule command, skill, agent exist and `stoprule.py` is 2050 lines; `test_panel_contract_lint.py`, golden fixture and `review_panel_golden.py` exist; `docs/reference/review-panel-callers.md` and the new test files are correctly absent. No wrong fact found.

## Blocking

### B1 (Decision): card D8-b promises a not-planned close that the close rule does not allow
- Evidence: parent-cards-comment.md line 361 (`D8-b` ... "RP-13, and RP-10 under D3-b, close as not planned"), parent-body.md line 369 (risk 16 "If D8 is b ... close as the close rule says"). The close rule at parent-body.md lines 147 and 429, rp-10-body.md line 29 and rp-13-body.md lines 27 and 58 allow the not-planned close only when D7 is b or c or D8 is "unanswered". A D8 answer of b (headless rule covers the hand-run rig and reflect live runs) is an answer, so it matches none of them. RP-13 could then never complete (G-Q2 cannot run) and could not close as allowed, so close rule (a) could never hold. The spec has the same hole; the known-gap fix covered only D7 b or c.
- Fix: in all five places change "D7 is b or c or D8 is unanswered" to "D7 is b or c, or D8 is unanswered or answered b (naming the owner's answer or 'D8 unanswered on <date>')", and for RP-10 under D3-b the same. Parent lines 147 and 429, rp-10 N2, rp-13 N2 and its third Done-when box.

### B2 (Decision): RP-10 cannot be claimed under D3-a or D3-c because D7 and D8 are demanded unconditionally
- Evidence: rp-10-body.md Pick-up note, re-check 3: "cards D3, D7, D8 must show an Owner answer ... If a needed card is unanswered, stop". The same file's decision table says D7 and D8 are "Needed only under D3-b"; the spec lists RP-10 as depending on card D3 only; the parent close rule (c) exempts D8 and "#487 and card D8 are not required". As written, an unanswered D8 stops RP-10 even under D3-a, so the chain stalls at RP-10 and the parent cannot close without D8.
- Fix: replace re-check 3 with "card D3 must show an Owner answer; only if the answer is D3-b, cards D7 and D8 as well (see the close rule for an unanswered D8)".

## Medium

- M1 "Done when" sits at character 41,962 of the parent body, not inside the first 20,000 (`/sc:closeout` reads only `.[0:20000]`, `settle.sh:928`). The draft's mitigation is real: the full close rule (a) to (e) is repeated in the Quick reference at about characters 13,800 to 14,600. But the spec's own position check ("keep Done when inside the first 20,000 characters ... position check before filing") will fail as written. Fix: the orchestrator records this as an accepted deviation and checks that the Quick reference copy lies inside 20,000 characters and equals Part A item 3; keep the two copies identical after B1.
- M2 RP-4 pick-up re-check 3 (rp-04-body.md) requires D1, D4, D5 and D11 answered, but the spec, the parent table and RP-4's own D11 row ("until answered the repo rule applies and the plan marks it provisional") say RP-4 needs D1, D4, D5. Fix: drop D11 from re-check 3, or say D11 may be provisional. Also the duplicated sentence "RP-4 records the branch rule" in the D11 status cell.
- M3 RP-14 re-check 3 (rp-14-body.md) requires D9 answered; the spec lists RP-14 as depending on D11 only (D9 only gates the close of #549). Fix: require D11 only; say D9 decides what happens to #549 after RP-14 closes.
- M4 Broken Markdown tables: an unescaped `|` inside the Re-check cell of a fact row makes extra columns and cuts the command. Affected rows: rp-01 F3; rp-02 F1, F3 (`legacy | shadow`), F4; rp-04 F1, F2; rp-05 F2; rp-06 F1, F2; rp-07 F4; rp-09 F3; rp-10 F1, F2, F4; rp-11 F1; rp-13 F1, F2; rp-14 F1. The parent escaped its two (F5, F18) correctly. Fix: write `\|` in those cells (or remove the pipe).
- M5 In the children's Pick-up re-check 1 and rp-05 F4 the command is `gh issue view #RP1 ...`. After replacement it reads `gh issue view #123 ...`; in bash an unquoted `#123` starts a comment, so the issue number is dropped. Fix: write the bare number (`gh issue view 123`) after replacement; make the token `RP1` without the hash in these commands, or quote it.
- M6 Reply codes: cards D7, D8, D11 and D12 have a fourth option `-d` ("No answer") that the spec does not list, and the parent index (parent-body.md lines 50, 51, 54, 55) and the child decision tables (rp-09, rp-10, rp-13, rp-14, rp-04) list only a to c. Fix: either drop the `-d` rows and use the "If you wait" line as the do-nothing text (D7, D8, D11, D12 then keep a to c as in the spec), or add `D7-d`, `D8-d`, `D11-d`, `D12-d` to the index and the children. Note the template requires a do-nothing option on every card, so adding `d` is defensible; the mismatch is the defect.
- M7 Card D7 says "Needs first: D8" (parent-cards-comment.md line 293) while the parent index says "nothing" and the suggested order asks D7 before D8. Fix: say "nothing; no G-Q run starts until D8 is answered" on the card.
- M8 Card D9 premise 2 and the cards intro cite S2 for "an old issue is closed only if fully superseded" and say the only owner answers are "S1 and S2"; in the parent settled table that rule is S4 (S3 is the write limit). Fix: cite S4, and "S1 to S4".
- M9 Coverage: #487 acceptance 4 ("no configuration can resolve to Fable or above the Opus ceiling") is not mapped. The Fable half goes to RP-8 (spec), the Opus half stays, but comment-487.md and the parent's Out of scope list only "acceptance 1 to 3". Fix: add "acceptance 4: Fable half to RP-8, Opus-ceiling half stays here".
- M10 The children omit the claim rule the spec says is repeated in each Pick-up note (one at a time, claim with `/sc:issue --claim <N>`, never claim RP-(n+1) while RP-n is open); none contains `sc:issue --claim`. Fix: add one bullet to each child's re-check or forbidden list.

## Notes

- N1 parent-body.md line 393 keeps a filing-time instruction in the filed text: "(issue numbers replace the `#RP` tokens at filing time ...)". Delete that parenthetical.
- N2 No parent title file in the drafts folder; the spec title is "Review Panel: one re-usable panel for spec-panel, reflect and workflow (unifies #549 and #520)". The pointer comments use the shorter form. Add a `parent-title.txt` or confirm the title at filing.
- N3 Done-when gaps: RP-6 has no check for the diffgate fold, held-count disclosure or fix map (only the end-to-end test); RP-12 has no box for recording 520 AC4 on the parent under D2-b or D2-c (it is in G2); RP-14 has no box for the evidence of #549 AC5, AC6 and AC8 (only Gate C). Add one line each.
- N4 The parent's G-Q hygiene text omits "re-grade the 44-defect ledger under the post-#582 rule first" (RP-13 has it). #346, #488, #519 of #549's related list are not carried and not marked dropped (parent F table lists #489 only).
- N5 Card D6 says tier-file Fable lines "17, 23 and 38"; F9 and RP-8 F2 say 17, 23, 38, 40 (verified: four lines). Use four.
- N6 RP-3 F2 (`6c0984326` in integration) is tagged UNVERIFIED but I confirmed it is true for both integration and master; `c44c98a77` too.
- N7 Children say "Rejected. N/A: none beyond the card options above." There are no cards in a child; say "beyond the options in the decision table" or "N/A: none".
- N8 The parent TL;DR has 5 sentences (template: 3 to 4). Card D1 and the TL;DR say stoprule "does not map" (C520-1) while the card also says "maps in part"; RP-5's TL;DR states the first as fact. Soften to "may not map".
- N9 Child facts carry `origin/integration was at a84c7af6f`. That is the local ref, not freshly fetched; it is tagged volatile, so fine, but re-read at filing.

## Coverage result (check 3)

- #549: AC1, AC2, AC7 link done; AC3 to RP-4; AC4 tasklist half done, research half RP-1 and RP-14; AC5, AC6, AC8 to RP-14; AC7 inventory RP-3; P5 fold in and re-test RP-13; P2 gates to RP-1 (G-A); thin modules to RP-10, RP-11, RP-5 to RP-7; P1 pin, P4 names and stacked PRs, contract 1.8.0, 36 tests, `master` dropped or on card D11. All mapped in comment-549.md. Only gap: related issues #346, #488, #519 (N4).
- #520: AC1a, AC6 to RP-2; AC1b to RP-5; AC2 residue to RP-6 and escalation done; AC3 to RP-10; AC4 to RP-11 (D2); AC5 callers to RP-12, four behaviours done; orchestrator-mode alignment to RP-4. All mapped in comment-520.md.
- #487: scope 1 to 9, preflight, acceptance 1 to 3, open questions stay; Fable half of scope 3 to RP-8; telemetry of scope 4 to RP-9; D8 for the headless question. Gap: acceptance 4 (M9).
- #550: AC1 to RP-3; AC2 deadline passed (dropped); AC3 to RP-4 and RP-13; AC4 and AC5 to RP-13; AC6 dropped (commits in master). All mapped, results never posted on #550.

## Order of fixes

B1 and B2 first (text only, about 8 edits), then M4 and M5 (mechanical), then M1 to M3 and M6 to M10.
