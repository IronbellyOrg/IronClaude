# Refactoring Plan: Merge into Base (Variant A)

Revision r2 (2026-12-01): fixes the four blocking findings (B-1 to B-4) and the Medium and Note findings of `refactor-plan-review.md`. A per-finding fix map is at the end.

## Overview
- Base: Variant A (opus:scribe), `variant-1-opus-scribe.md`
- Incorporating strengths from: Variant B (sonnet:analyzer), Variant C (haiku:architect), and the Round 2.5 invariant probe (`invariant-probe.md`, blocking items INV-001 to INV-005)
- Planned changes: 19
- Risk level: Medium overall (changes 2, 3 and 4 restructure the sub-issue table, the card set and the close rule)
- Owner facts applied throughout (2026-12-01, through the coordinator): parent = 921 Full, children = 921 Standard, filed by copy-then-fill and `gh issue create --repo IronbellyOrg/IronClaude --body-file`; #550 moved under the parent (removed from #549's list, added to the parent's), no edit or comment on #550; writes only to 549, 520, 487 and new issues; each of 549, 520, 487 gets a comment linking the replacement; an old issue is closed only if fully superseded.
- Verified API facts (orchestrator, GitHub REST docs and read-only calls, 2026-12-01): sub-issue add `POST /repos/IronbellyOrg/IronClaude/issues/{parent}/sub_issues` with `sub_issue_id` = numeric issue id; remove `DELETE .../issues/{parent}/sub_issue`; blocked-by add `POST .../issues/{n}/dependencies/blocked_by` with `issue_id` (written on the blocked issue); #550 id 6392138041, parent today #549.
- Fact refresh (review M-2): PR #969 MERGED 2026-12-01T06:44Z; #953 and #951 OPEN. On filing day the orchestrator records the `origin/integration` commit it read and re-reads every fact it quotes.

## Planned Changes

### Change 1: Owner answers replace cards D1 and D11 of the base; authority section updated
- **Source**: owner facts 1 and 2; Round 1 concessions of A (X-003, X-005) and B (X-002)
- **Target**: Base "How to read", "Parent shape", "Open owner decisions" (restructure)
- **Rationale**: X-003 (winner C, 90%): no card may block the creation of the parent it lives in. The owner answered template and #550 move; they become Owner answer rows.
- **Integration point**: delete base cards D1 and D11; add a "Settled" list: S1 (921 Full parent, Standard children, rule-10 route; Owner answer 2026-12-01), S2 (#550 moved, nothing written on it; Owner answer 2026-12-01). Parent shape keeps A's reasons 1 to 3 and adds B's template reason (U-010: the cards must be the first comment; #549 and #520 already carry 6 and 5 comment blocks, X-004).
- **Risk**: Low

### Change 2: Sub-issue table rebuilt (merged order, 14 new children; resolves C-013, C-018, INV-001, B-1)
- **Source**: A RP-1 to RP-12, B S1 to S11, C S07, invariant probe INV-001, review B-1
- **Target**: Base "Sub-issues in execution order" (restructure)
- **Rationale**: C-013 agreed NONE; C-020 B (baseline first); X-021 A (caller map early); C-015 B (model split from stoprule commit); C-006 C (telemetry format in the shared kernel); INV-001 (#550 cannot be claimed: claim and closeout write comments on it; a new inventory child does the work; #550 is "moved, linked, not claimed"); C-018 settled as B's start-of-programme accounting plus A's end checklist (accounting must exist before reflect work, U-008; #549's owner items stay last). B-1: #550 AC3 (durable place) needs the plan, so the inventory child does not absorb AC3.
- **Integration point**: strict chain, each child blocked by the one before it. The table gets a row "#550 (existing): moved under the parent, linked, never claimed, commented, edited or closed by an agent; its work is done by RP-3 and RP-13; its fate is card D10".
  1. RP-1 Baseline gate suite and evidence accounting (A RP-4 + B S1): define G-A; add a test that runs the reflect `panel_lint` contract check (`src/superclaude/cli/reflect/panel_lint.py:187-190`, `CONTRACT_VERSIONS = ("1.8.0", "1.9.0")`) over the recorded 1.8.0 fixtures and one 1.9.0 contract; record the first G-A run at its integration commit; account for each of the 13 `ironbelly/shadow-runs` commits not in integration and for the files #890 reports lost. Absorbs 549 P2, AC4 research half (accounting), 549 2026-11-24 step 3.
  2. RP-2 Caller map, entry-point document and "ledger" glossary (A RP-1): docs only. Absorbs 520 AC1a, AC6 (cli-eval indirect; cli-portify removed), the Components lists of 549 and 520, the `lint_cmd`/`estimate_cmd` note.
  3. RP-3 Tasklist experiment inventory (NEW issue doing #550's inventory; #550 linked, never claimed): one row per experiment after `6c0984326`, class proven / not proven / untested, Recipe Ledger and Sweep Sheet not adopted (PR #873), #890 caveats; posted on RP-3 and summarized on the parent only. Absorbs 549 P1, P5, AC7 inventory half, 550 ACs 1, 2 and 6 (not AC3).
  4. RP-4 Unification plan, a decision record (A RP-3 with Gate P): card answers quoted with date and words; one decision per contract of the #940 port list (11); OQ-7 owner and date; engine cutover order; gate split; orchestrator-mode alignment record (520, 2026-11-13); branch rule; 13-commit fates from RP-1; the durable place for the experiment inventory and proven-design evidence, and the incorporation route for each proven design (550 ACs 3 and 4; 549 comment 2026-11-24, Dependencies); the stoprule report fixture RP-5 uses. Absorbs 549 AC3, P2, P4; 520 comment steps 2 and 3; 550 AC3 (naming the place).
  5. RP-5 One shared finding model (B S4, A RP-5): implement card D1; digest field so stoprule's report maps to `review-ledger/1` (C520-1, OQ-7); one shared grading statement carrying consequence grading and `review fixcheck` (PR #582). Must not touch `cli/reflect/`. Stop rule: if the round-trip test cannot pass, card D1 is asked again; no agent rewords 520 AC1b. Absorbs 520 AC1b.
  6. RP-6 Spec-panel prose folds and end-to-end loop test (B S5): fold diffgate into spec-panel prose; held-count disclosure; fix map per hunk; one test drives review 1, revision, review 2, escalation at review 3, no review 4. Absorbs 520 AC2 residue.
  7. RP-7 Commit stoprule into the repo (B S6): port the command, skill, `stoprule.py` and `finding-grader` agent from installed-only copies through the port list. Mentions #733, #734 and #877 in its body only; no dependency edge or comment on them.
  8. RP-8 One Fable/Tier 0 check for every panel template (B S2 scope): move the check out of `reflect-*` only (`panel.py:80-134`, `:249-254`); decide the tier file's `claude-fable-5-1` entries (`review-tiers.default.json:17,23,38`); update `tests/review/fixtures/panel-golden-packaged-tiers.json` in the same PR. Opus ceiling stays in #487. Under card D6-b it closes as not planned. Absorbs 487 scope 3 (Fable half) and acceptance 4 for product panels.
  9. RP-9 Shared telemetry record (C S07 telemetry part): `src/superclaude/cli/review/telemetry.py` (`review-telemetry/1`) stays the one format; add served-model identity per call, token lane and the reconciliation check; dollar fields optional. #487's `lab` extends this record. Scope follows card D12. Absorbs 487 scope 4 (shared part).
  10. RP-10 Reflect `panel` engine, opt-in (A RP-8, B S7): `--t2-engine panel` exists; `cli/reflect/` reaches `cli/review/` (Python import, or the reason RP-4 records); `legacy` stays default under D3-a; under D3-b the default flips in RP-10 only after G-Q1 passes, and RP-10 hosts G-Q1. Contract 1.9.0 unchanged. Absorbs 520 AC3, 549 reflect thin module.
  11. RP-11 Workflow reach (A RP-9; card D2; INV-005): under D2-a, Wave 4 passes the engine to reflect so a standard or deep workflow run reaches the panel through reflect, still advisory, Wave 4R untouched, quick depth as merged in PR #969. Under D2-b or D2-c, RP-11 closes as not planned with the owner's answer named. Absorbs 520 AC4.
  12. RP-12 Cross-caller integration check and final caller document (A RP-10 + B S10 doc refresh): one test shows spec-panel and reflect (`panel` engine) resolve the same panel template and parse one finding model; the workflow leg is required only under D2-a; under D2-b or D2-c the test asserts workflow's documented path (reflect default engine, no panel) and 520 AC4 is recorded on the parent as "not covered, owner answer D2 (date, words)". RP-2's document is updated to the shipped paths with rollback notes (C U-022). Absorbs 520 AC5 caller checks, 520 AC1 "same model".
  13. RP-13 Fold in and re-test proven designs (A RP-11): besides RP-12, depends on card D7 (host) and card D8 (headless rule) only when RP-3 finds a proven design; if RP-3 finds none, RP-13 closes "none proven" without waiting for either card. If D7 is b or c, or D8 is still unanswered when RP-13 is claimed, RP-13 closes as not planned (re-test not run), naming the owner's answer or "D8 unanswered on <date>", and the re-test is carried to #487. For each RP-3 design classed proven, record it in the durable place RP-4 named, fold it in by RP-4's route and re-test against the same 16-defect ground truth (G-Q2). If RP-3 finds none proven, RP-13 closes with "none proven" and the inventory link. Results go on RP-13 and the parent, never on #550. Absorbs 550 ACs 3 (recording), 4 and 5.
  14. RP-14 Closeout of #549's transition items (A RP-12): record evidence for #549 AC4 (final check), AC5, AC6 and AC8 under card D11; the owner's D11 answer, with date and words, is recorded as the owner replacing AC5 and AC8 where it says so; no worktree or branch is deleted without the owner's typed go. When RP-14 closes, #549 is closed per card D9.
- **Risk**: High (restructure); rollback: the variant tables stay on disk.

### Change 3: Card set rebuilt (resolves C-025, S-008, INV-004, INV-005, B-3, M-3, M-9)
- **Source**: A cards D2 to D10, B D1 to D12, C D1 to D6, invariant probe, review
- **Target**: Base "Open owner decisions" (replace)
- **Rationale**: C-025 agreed NONE; S-008 settled as A's table in this spec and the 921 card format on GitHub; every open decision is one card.
- **Integration point**: twelve cards. Each card has a do-nothing option and a default line ("If you wait or do not answer: ..."), names the child it blocks, and only the owner may answer it or mark it moot (921 template; agents never set a card Decided).

| Card | Question | Options (a, b, c, d) | Agents' pick | Blocks |
|---|---|---|---|---|
| D1 | Which finding model is the one shared model? | a `findings-v1` + `review-ledger/1` shared, `findings-v2` as reflect's extension, stoprule maps through a digest field; b `findings-v2` + `review-panel/1`; c a new model all callers map to; d leave two models and reword 520 AC1 (do nothing) | a | RP-4, RP-5, RP-7 |
| D2 | How does workflow reach the panel? | a Wave 4 passes the engine flag to reflect (still through reflect, still advisory); b reflect defaults only, 520 AC4 recorded as not covered until reflect's default changes; c leave (do nothing: RP-11 closes as not planned) | a | RP-11, RP-12 workflow leg |
| D3 | Does reflect's default engine change? | a keep `legacy`; a flip is a later issue; b flip in RP-10 only after G-Q1 passes; c stop at shadow, no `panel` engine (RP-10 closes as not planned) | a | RP-10 |
| D4 | Does tasklist stay a caller? | a drop; designs only via RP-3 and RP-13; b restore a tasklist host first (new issue); c leave unanswered (default a applies to RP-4's wording, marked provisional) | a | RP-4 |
| D5 | Is `wonsol` (the 3-reviewer default panel) protected by a gate? | a provisional: gates pin determinism only; b protected: a test pins it as default; c leave (default a) | a | RP-4 |
| D6 | Where does the Fable/Tier 0 ban live? | a one check for all templates plus the tier-file entries; Opus ceiling stays in #487; b leave all policy to #487 (RP-8 closes as not planned); c a plus the Opus ceiling on `reflect-*` templates | a | RP-8 |
| D7 | Who hosts quality evals (G-Q1, G-Q2)? | a the existing hand-run rig now, #487 later; b wait for #487; c no quality evals, owner judgment recorded as an Owner ruling | a | RP-13, G-Q1 |
| D8 | Does the headless-Claude backlog rule cover #487 and the live runs here? | a #487 only; b #487, the hand-run rig and reflect live runs; c neither | none (owner fact) | any G-Q run (RP-13, G-Q1). Not part of the parent close rule; carried to #487 when RP-13 (or RP-10 under D3-b) closes as not planned |
| D9 | When does #549 close? | a now, the owner replacing its close rule with RP-14; b keep it open with the mapping comment until RP-14 closes, then close; c keep it open indefinitely | b (AC8 is the owner's own rule) | closing #549 |
| D10 | What happens to #550? | a close #550 as superseded once RP-3 and RP-13 close (a write the owner grants then); b leave #550 open, excluded from the parent close rule; c the owner closes it now | a | parent close rule (d) |
| D11 | Branch names and a unification worktree? | a repo rule `<login>/issue-<N>`, no standing worktree; `issue-549-rpanel` was a reporting worktree; b keep `feat_review-panel/<name>`; c create a standing unification worktree | a (until answered, the repo rule applies) | RP-14 |
| D12 | How does #487 relate to the parent? | a sibling; only the Fable check (RP-8) and the telemetry format (RP-9) move in; b make #487 a sub-issue; c also move the spec refresh and tier data in | a | RP-9 scope |

- Suggested answer order: D1, D4, D5, D11 (RP-1 to RP-4 need them), then D6, D12, D3, D2, D7, D8, then D9, D10.
- Old-to-new id map: base RP-1 to RP-2; base RP-2 (#550) to RP-3 (new issue) and #550 row; base RP-3 to RP-4; base RP-4 merged into RP-1; base RP-5 to RP-5; base RP-6 split into RP-6 and RP-7; base RP-7 to RP-8; new RP-9; base RP-8 to RP-10; base RP-9 to RP-11; base RP-10 to RP-12; base RP-11 to RP-13; base RP-12 to RP-14. Cards: base D2 to D1, D3 to D2, D4 to D4, D5 to D6, D6 to D3, D7 to D7, D8 to D12, D9 to D5, D10 to D11; base D1 and D11 settled (S1, S2); new D8, D9, D10. Gate P text "stops RP-3" becomes "stops RP-4".
- **Risk**: Medium

### Change 4: Parent close rule rewritten (resolves C-028, INV-002, B-2, B-3)
- **Target**: Base "Parent shape", close rule (replace)
- **Integration point**: close the parent when (a) every new child RP-1 to RP-14 is closed, either completed with its gate output posted or closed as not planned with the owner's answer named (RP-8 under D6-b, RP-10 under D3-c, RP-11 under D2-b or D2-c, RP-13 "none proven"; RP-13 as not planned with the re-test not run and carried to #487 when D7 is b or c or D8 is still unanswered, naming the owner's answer or "D8 unanswered on <date>"; under D3-b, if D8 is unanswered, RP-10 closes with the default left at `legacy`, no flip and G-Q1 not run, carried the same way); (b) RP-12's cross-caller check passes on origin/integration (its workflow leg only under D2-a); (c) every card except D8 is answered, or marked moot by the owner in chat with the reason; (d) #550 is handled as card D10 says; (e) RP-12's caller document carries rollback notes for the shipped paths. #487 and card D8 are not required. Closing the parent does not claim a default change: under D3-a reflect's default stays `legacy` and no blind-scored result is claimed.
- **Risk**: Medium

### Change 5: Gate G-A starts with `make sync-dev` (resolves INV-003, C-021, C-020)
- **Source**: B G-base, A G-A, INV-003 evidence (`make verify-sync` alone exits 2 with 184 MISSING lines on a clean worktree; `.claude/*` is gitignored, `.gitignore:127`; CI runs `make sync-dev` first, `.github/workflows/test.yml:127,131`)
- **Target**: Base "Gates", G-A block (replace)
- **Integration point**: G-A = `make sync-dev`; `make verify-sync`; `make lint`; `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` prints at least 38; plus RP-1's contract test once it exists. If RP-1 finds failures on clean integration it records the failing test ids and tells the owner; later gates pass on "no new failures against RP-1's record" until the owner decides. Every later code child re-runs G-A. G-contract (B, S-006): `git diff origin/integration -- src/superclaude/cli/reflect/contract.py` shows no change to stable fields, checked in RP-5 (empty diff) and RP-10.
- **Risk**: Low

### Change 6: Per-child gate table extended to the new children (B G2, G4, G5, G6)
- **Target**: Base "Gates", per-sub-issue table (replace)
- **Integration point**: RP-1 G-A first run recorded, contract test added, 13 commits each with a fate, no deletion; RP-2 document names every live call path with file and line, G-A; RP-3 `test -e` over every evidence path or "lost" marked, counts posted; RP-4 Gate P (A's content plus the durable place, incorporation route and stoprule fixture; a missing card answer stops RP-4); RP-5 a recorded stoprule report (named by RP-4; source UNVERIFIED today) round-trips into `review-ledger/1` with the digest, paired refusal test, reflect diff empty, G-contract; RP-6 end-to-end loop test; RP-7 same sealed ledger gives the same verdict, review cap 3, `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` hits justified; RP-8 every packaged template on both environments can never resolve to Fable, tests fail on old code, golden hashes updated; RP-9 record validation tests for the new fields, old records still validate; RP-10 `panel_lint` clean on panel runs, `legacy` never calls the panel, verdict tests unchanged, G-contract, and G-Q1 only under D3-b; RP-11 `tests/commands/test_workflow_command.py`: `reflect_status` and `reflect_report_path` still recorded, Wave 4 never edits the plan, engine flag matches D2; RP-12 cross-caller test (conditional leg as in Change 2); RP-13 G-Q2 or "none proven"; RP-14 gate C: 13-commit fates, `orca worktree list` output, card D11 answer quoted.
- **Risk**: Low

### Change 7: Quality-eval hygiene (B Q1, U-015; A G-Q1, G-Q2)
- **Target**: Base "Quality evals" (append)
- **Integration point**: before any G-Q run: card D8 answered; re-grade the 44-defect ledger under the post-#582 rule; fix the bar and the minimum detectable effect in the issue first and report a result under it as "inconclusive"; INVALID on unserved, substituted or unknown served model (needs RP-9's field). G-Q1 runs inside RP-10 only under D3-b.
- **Risk**: Low

### Change 8: Coordinator claim rules (A-005, INV-001, X-011, M-7)
- **Target**: Base "Coordinator instructions" (modify)
- **Integration point**: every child RP-n (n at least 2) is created with a GitHub blocked-by link on RP-(n-1) (edges only between new issues), so `/sc:issue --claim <N>` (no `--repo` flag) refuses an out-of-order claim; #550 is never claimed, commented, edited or closed by an agent, except the close the owner grants under D10-a; keep A's verification block, recording rule and do-not-touch list; add "rebase onto `origin/integration` before pushing" and "every child re-runs G-A".
- **Risk**: Low

### Change 9: Disposition table, comments and write order (owner fact 3, INV-004, M-5, M-6, M-8, N-5)
- **Target**: Base "Disposition of existing issues" (replace)
- **Integration point**:
  - #520 fully superseded: comment with the item map (AC4 per card D2), then close as not planned (its close rule came from a backlog review, not from the owner, and moves to the parent).
  - #549 not fully superseded while its owner-set AC8 is pending: comment with the item map, #550 removed from its sub-issue list, stays open (card D9); closed by an agent only under D9-a, or when RP-14 closes under D9-b.
  - #487 kept open as a sibling: comment (card D12) naming what moved (Fable check to RP-8, telemetry format to RP-9) and what stays (scope 1, 2, 3 Opus part, 4 dollars beyond the shared fields, 5 to 9, preflight, acceptance 1 to 3, open questions; the headless-Claude question as card D8 on the parent), plus its 2026-12-01 suggested edit 6 (the "Blocks" line for `src/superclaude/core/HOW-WE-WORK.md:266`).
  - #550 moved, nothing written on it (card D10).
  - #890, #489, #877, #733, #734, #878, #731, #531, #552: linked from the parent only; no comment and no dependency edge.
  - Write order: (1) search for an existing parent by title before creating; (2) create the parent; (3) post the decision-cards comment first; (4) create RP-1 to RP-14 in order, each after a search by title, linking each as a sub-issue and adding its blocked-by edge; (5) move #550 (remove from #549, add to the parent); (6) edit the parent body to fill in the child numbers; (7) post the comments on #549, #520, #487 and read each back; (8) close #520 last. Check every body with `wc -m` (at most 65,536 characters) and keep "Done when" inside the first 20,000 characters of the parent. `gh issue create --body-file` sets no Type, Complexity or mode label; none is added (task constraint). If the sub-issue API fails, fall back to a task list of links in the parent body and report it.
- **Risk**: Medium

### Change 10: Root-cause section (B RC1 to RC5, U-009)
- **Target**: new section after "Parent shape"; fills section 4 "Root causes" of the 921 Full body
- **Risk**: Low

### Change 11: Maintainability boundary (C U-019)
- **Target**: Parent shape (append one paragraph)
- **Integration point**: the shared kernel owns panel resolution, finding semantics, lifecycle, policy checks and the telemetry format; callers own inputs and results; the ground-truth defect set is distinct from a run's finding ledger.
- **Risk**: Low

### Change 12: Risks as a table, extended (B S-011; C U-020, U-021; B R12, U-016; probe MEDIUM items)
- **Target**: Base "Risks" (replace with a table: risk, likelihood, impact, evidence, mitigation)
- **Integration point**: keep A's 13 risks; add: reflect reviewer cap of 3 against 7-wide designs; #487 spec only on a branch; headless-Claude rule may also stop reflect live runs (D8); `make verify-sync` without `make sync-dev` is red by construction; open PRs #953 and #951 shift gate inputs (#969 merged 2026-12-01); closeout reads only the first 20,000 characters of the parent body.
- **Risk**: Low

### Change 13: Already-done table corrected (owner facts; X-026; M-2)
- **Target**: Base "Already done" (modify)
- **Integration point**: #550's link to #549 becomes "moved under the parent"; keep "PR not identified" for the AC2 escalation; add PR #969 (merged 2026-12-01: workflow passes `--depth quick` to reflect at quick depth).
- **Risk**: Low

### Change 14: Dropped-as-stale additions (B rows)
- **Target**: Base "Dropped as stale" (append)
- **Integration point**: stacked-PR decision (children run one at a time from `integration`); the 2026-11-26 findings link (PR #861 closed unmerged); 487 Part E premises (`cli/sprint/` removed by #632, companion removed by #656), for the #487 comment only; `/sc:issue --create` as a route for 921 templates.
- **Risk**: Low

### Change 15: Out-of-scope list (B, C-031)
- **Target**: new short section before "Risks"
- **Integration point**: PR review as a caller; `lint_cmd` and `estimate_cmd` leftovers; the Decide module (memory note only, no issue; UNVERIFIED); #489's harness half (stays with #487); the reflect default flip under D3-a (a later issue); #487's retained scope (Change 9).
- **Risk**: Low

### Change 16: Gloss and numbering fixes
- **Target**: whole document
- **Integration point**: gloss `OQ-7`, `C520-1`, `AC1b`, `wonsol`, `Tier 0`, `L1 to L6` at first use; every range of children reads RP-1 to RP-14; apply the old-to-new id map of Change 3 everywhere (including Gate P and the comment drafts).
- **Risk**: Low

### Change 17: Parent body composition (B S-013)
- **Target**: Base "Parent shape" (append)
- **Integration point**: the parent body follows 921 Full: `[HUMAN]` block (TL;DR, case table, flow diagram, assumed-versus-true table, decision index, settled table S1 to Sn, checks, glossary), `[AGENT]` block (read order, quick reference with goals and non-goals, fact register F1 to Fn with recheck commands, what was tried with timeline and root causes, relevant files A to G, Done when, pick-up note); first comment = cards D1 to D12.
- **Risk**: Low

### Change 18: Evidence register with full paths (C S-001)
- **Target**: Base "How to read" (modify)
- **Integration point**: every evidence key maps to its full absolute path under `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/` (owner rule: full paths), and notes that the Task 1 reports live in a working checkout, not on a branch, so the parent quotes repo paths and PR links instead.
- **Risk**: Low

### Change 19: Parent link list completed (N-5)
- **Target**: Base "Disposition" related rows
- **Integration point**: add #731 to the issues linked from the parent (549's 2026-12-01 suggested related-list edit).
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-003 | B: the parent body is the plan (no plan child) | Tally A (2 of 3); X-022: B carries no per-contract decisions or OQ-7 owner. |
| C-024 | B: conditional children created later (S9, S11) | Tally A (2 of 3, B's advocate agreed): every child exists and is linked now (seed success criterion); not-planned and empty-set closes cover deferral. |
| C-008 | C: a tier and panel data child | Tally B (2 of 3): #489's product half is done; no child. |
| C-007 | C: #487 spec refresh as a child | Tally A: stays in #487; noted in its comment. |
| C-026 | B: a later row may be claimed while an earlier one waits | X-014 agreed A: strict order, enforced by blocked-by links. |
| X-012 | B: `/sc:issue --create` | Owner fact 1: rule-10 route only. |
| C-018 (part) | C: create a unification worktree last | X-007 and C-019 agreed B: no standing worktree; card D11 asks. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 2 | High | Wrong order or scope in 14 children | Variant tables kept on disk; re-run the plan child |
| 3 | Medium | A missing or duplicate card | Card list checked against C-025, the probe and the review |
| 4 | Medium | Parent cannot close | Validation re-checks INV-002, B-2, B-3 |
| 9 | Medium | Write outside the owner's limit | Validation lists every issue number written |
| others | Low | Local wording | Revert the section to base |

## Fix map for `refactor-plan-review.md` (r1 to r2)

| Finding | Fixed in |
|---|---|
| B-1 | Change 2 (RP-3 drops 550 AC3; RP-4 names the durable place and route; RP-13 records) |
| B-2 | Change 2 (RP-11, RP-12 conditional), Change 4 (b) |
| B-3 | Change 3 (D8 row, owner-only moot), Change 4 (c) |
| R2-1 (r2 to r3) | Change 2 RP-13 (cards only when a design is proven; not-planned close when D7 b/c or D8 unanswered), Change 3 D8 row, Change 4 (a) allowed closes |
| B-4 | S-011 Change 12; S-013 Change 17; S-001 Change 18; X-017 Change 2 RP-13; S-006 Change 5 G-contract |
| M-1 | Change 2 RP-1 path |
| M-2 | Overview fact refresh, Changes 12 and 13 |
| M-3 | Change 3 table, id map, answer order |
| M-4 | Change 3 D3, Change 2 RP-10, Change 4 last sentence |
| M-5 | Change 2 RP-14, Change 9 #549 row |
| M-6 | Change 9 write order |
| M-7 | Change 2 RP-7, Change 8, Change 9 |
| M-8 | Change 9 #487 row |
| M-9 | Change 3 (do-nothing and default line), Change 2 RP-5 stop rule |
| N-1 | Overview |
| N-2 | Change 2 #550 row |
| N-3 | Change 3 answer order |
| N-4 | Change 2 RP-4 and Change 6 RP-5 |
| N-5 | Change 19 |

## Review Status
- [x] Auto-approved (default), after analytical review r1 (FAIL, fixed in r2), r2 (`refactor-plan-review-r2.md`, FAIL on R2-1, fixed in r3) and r3 (`refactor-plan-review-r3.md`)
- Approved by: auto
- Approval timestamp: 2026-12-01
