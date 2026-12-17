# Summary: #1001 [Review Panel RP-4] Unification plan (decision record)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1001
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`; document only, but it spans several review subsystems and contracts)
- Effort estimate: 18 hours
- spec-route: brainstorm — complex, so it hands off to `/sc:design`; the issue does state acceptance criteria (Gate P)

## What the issue asks for

Write one decision-record document, `.dev/research/review-panel-unify/rp-4-unification-plan.md`, for step 4 of 14 under parent #992. It records one decision for each of the 11 contracts on the PR #940 port list, names the OQ-7 owner and date, and records the engine cutover order, the gate split, the branch rule (D11-a), the fates of the 13 shadow-runs commits, the durable place for the RP-3 inventory, and the stoprule fixture RP-5 uses. It also needs the "Convergence" section for the owner's D1 condition. Every owner card answer used is quoted with date and words. No code. The body is out of date on the blocking state (D1, D4, D5 and D11 are all answered; the wait for #1000 to close was lifted by the owner), on RP-1 and RP-2 (both merged), and on the stoprule fixture (stoprule is now committed). See the accuracy check.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `.dev/research/review-panel-unify/rp-4-unification-plan.md` | The one allowed new file (absent on integration). |
| `.dev/research/spec-panel-variants-877/findings.md` (lines 516-548, 117-123, 681) | PR #940 port list (11 contracts in List 1, row 12 excluded) and OQ-7. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | RP-1 record: G-A baseline on `0a1a8f8de`, 13 commit fates, lost #890 files. |
| `docs/reference/review-panel-callers.md` | RP-2 merged caller map, stoprule sibling route, four-format ledger glossary. |
| `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` | Exists only on `origin/ironbelly/issue-1000` (PR #1064, open); needed for G4. |
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (309-328) | Engine cutover order legacy, shadow, panel. |
| `src/superclaude/cli/review/panel.py` (line 73), `findings.py`, `findings_v2.py`, `ledger.py` (196-197) | Reviewer cap 3, v1 and v2 finding models, path-blind ledger rows for the Convergence section. |
| `tests/review/test_review_default_template.py` (line 41) | Asserts the default is `wonsol`; the plan records changing it to check only that the pointer resolves (D5-a). |
| `tests/skills/fixtures/stoprule/`, `tests/skills/test_spec_panel_stoprule.py`, `tests/review/fixtures/reflect_cards/synthetic-stoprule.yaml` | Candidate stoprule report fixtures for RP-5. |
| #992 first comment (cards D1 to D12) and comment "Why D1-a carries a condition" | The owner answers to quote; source of the Convergence requirements. |
| #1040, #1041, #1042, #1043 | Follow-up owners named by the Convergence section (all open). |

## Analysis

- [analysis/analyze-unification.md](analysis/analyze-unification.md)
