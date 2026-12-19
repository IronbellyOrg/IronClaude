## Accuracy check for #1001

**Verdict:** out_of_date

Checked against `origin/integration` at ef96fe409, and the pull requests merged since the issue was opened (48, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "do not start until D1, D4 and D5 are answered on #992" and "Decisions: 0 open, 4 answered" (D1, D4, D5, D11) | still true | #992 first comment: D1 `D1-a` (2026-12-01, "D1-a and add a note", row S9); D4 `D4-a` (2026-12-02, "D4-A Drop it", S11); D5 `D5-a` (2026-12-02, "D5-A", S12); D11 `D11-a` (2026-12-02, "D11-A", S13). All 12 cards on #992 are now answered. |
| 2 | D1 owner condition "D1-a with the caveat that the recommendations and findings are pursued" is goal G6 | still true | #992 comment "Why D1-a carries a condition" (2026-12-01T22:13Z); its table names RP-4 (#1001) as carrying the Convergence section, with Gate P failing without it. #1040, #1041, #1042, #1043 are all OPEN. |
| 3 | D5 "recorded on #992 as settled row S12, with a correction: `tests/review/test_review_default_template.py:41` already pins the name `wonsol`" | still true | `git show origin/integration:tests/review/test_review_default_template.py` line 41: `assert pnl.load_panel()["template_id"] == name == "wonsol"`. The plan must record changing that assert. |
| 4 | "step 4 of 14 ... blocked by #1000"; do not start until #1000 is closed and its PR merged | changed | #1000 is OPEN; PR #1064 (RP-3) is OPEN; `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` exists on `origin/ironbelly/issue-1000` only, not on integration. Facts stated, not problems: the owner lifted the rule that a step waits for the one before it to close; #998 (RP-2) is closed and merged. Re-check 1 and 2 of the Pick-up note (expects #1000 CLOSED, its PR merged) therefore no longer apply as written. |
| 5 | F1 "port list sits in the #940 findings file" (`findings.md:516-546`), 11-contract port list (G1) | still true | `.dev/research/spec-panel-variants-877/findings.md:516` "### #549 port list": List 1 has 11 contracts (rows 1 to 11); row 12 (fix audit) is excluded in List 2; List 3 is empty. All 11 are still "pending Clay's approval". |
| 6 | G2 / OQ-7: PR #940 names "the #549 plan owner", which #549 does not record | still true, with a change in the owner issue | `findings.md:117` OQ-7 ("Owner: The #549 plan owner. Needed when the #549 plan is named", line 681). #549 is now CLOSED as not planned (D9-a, #992 row S10); RP-4 (#1001) is the plan, so it must name the OQ-7 owner and date itself. |
| 7 | F2 reflect engine text: legacy default, panel code never called (`SKILL.md:309-328`, line 311) | still true | `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 4.3a starts at line 309; line 311 says "With the default `--t2-engine legacy` the panel code is never called". |
| 8 | F3 `_REFLECT_MAX_REVIEWERS` is 3 | still true | `src/superclaude/cli/review/panel.py:73`. |
| 9 | F4 "The stoprule report fixture source is not known yet" | changed (partly resolved) | Stoprule is now committed (issue 1035): `tests/skills/fixtures/stoprule/ctl-r1/` (`review3-claims.jsonl`, `review3-expected.json`, `spec-v2.md`, `spec-v3.md`), `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_stoprule_script.py`, `tests/review/fixtures/reflect_cards/synthetic-stoprule.yaml`; RP-2 doc "Sibling route: spec-panel-stoprule". Which of these RP-5 should use is still the plan's choice. A recorded stoprule report was not found under `.dev/research/spec-panel-variants-877/`. |
| 10 | F5 "`origin/integration` was at `a84c7af6f`" | changed (volatile) | `origin/integration` is `ef96fe409` on 2026-12-02. RP-1 ran G-A on `0a1a8f8de`. |
| 11 | F6 `.claude/*` is gitignored, so G-A must start with `make sync-dev` | still true | `.gitignore:127` is `.claude/*`; `.github/workflows/test.yml:127-131` runs `make sync-dev` then `make verify-sync`. |
| 12 | F7 findings-v2 reuses v1's helpers and adds 7 fields; `self_confidence` and `channel` are read nowhere outside `findings_v2.py` and its tests | still true | `findings_v2.py:15-22` imports v1 helpers; `self_confidence` read at `findings_v2.py:178`, `channel_of` at `:190`; other hits are tests and two YAML fixtures under `tests/review/fixtures/reflect_cards/` (data, not readers). |
| 13 | F8 ledger stores line spans with no file path (`ledger.py:196-197`) | still true | `src/superclaude/cli/review/ledger.py` lines 196-197 are `span` and `span2`, no file key. |
| 14 | G3 / G4: the fates of the 13 commits from RP-1 | changed (now answerable) | RP-1 record `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` section 4 (PR #1055): 13 commits re-derived, every row fate "landed under another hash"; none proposes a drop. `git log origin/integration..origin/ironbelly/shadow-runs` still counts 13. A branch drop is a separate owner decision. |
| 15 | G-A gate and "grep -c ... at least 38" | still true | RP-1 section 1 and 2: passed on `0a1a8f8de` (1325 passed, 1 skipped; 38 verdict tests). `git grep -c "def test_"` on integration prints 38. RP-1's contract test exists now (`test_every_accepted_contract_version_has_a_passing_recorded_example`). PR #953 and #951 are still OPEN. |
| 16 | "the experiment inventory and proven-design evidence" needs a durable location (G4) | changed | The inventory is not on integration; it exists on PR #1064's branch only. RP-1 section 5 marks the four #890 files `lost`. The plan can name the path `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` only as pending PR #1064. |
| 17 | Allowed file `.dev/research/review-panel-unify/rp-4-unification-plan.md` (new) | still true | Path absent on integration; the folder holds only the RP-1 record. |
| 18 | Gate P: `/sc:spec-panel` PASS, goals G1 to G6 ticked, `## Convergence` section, no Agent pick used as a decision | still true | Wording unchanged and consistent with #992 comment "Why D1-a carries a condition". |
| 19 | "Not verified: ... Whether the 13 commits landed under other hashes" | gone | Settled by RP-1 section 4 (PR #1055). |
| 20 | RP-2's document is not named as an input | changed | `docs/reference/review-panel-callers.md` (PR #1058) is merged: caller table (spec-panel, reflect shadow, workflow, cli-eval), the "Sibling route: spec-panel-stoprule" section, a four-format ledger glossary, and the retired surfaces (cli-portify PR #629). It is the verified source for G3's orchestrator/caller facts and should be cited by the plan. It also records that spec-panel's review-loop wording changed in issue 1048 (`f0dc30801`). |
| 21 | D4: "the tasklist command and skill are retired (PR #632, PR #633)" | still true | #992 fact F7 and RP-2 doc "Retired command surfaces". The plan states tasklist is not a caller; designs enter through RP-3 (#1000) and RP-13 (#1010). |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1055 | RP-1 baseline gate and evidence accounting | `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, `tests/cli/reflect/test_panel_contract_lint.py` | Supplies the G-A baseline, the 13-commit fates (all landed under another hash) and the lost-evidence list; removes two "Not verified" items. |
| #1058 | docs(review): review-panel caller map, entry-point document and ledger glossary (RP-2) | `docs/reference/review-panel-callers.md` | Verified caller map and ledger glossary for G3 and G6; names stoprule as a committed sibling route. |
| #1060 | docs(orca): record the run-use test result (PASS) | `docs/developer-guide/orca-run-use-test-result.md` | None for the plan. |

Open and not merged: PR #1064 (RP-3 inventory, branch `ironbelly/issue-1000`), PR #953 and PR #951 (gate inputs).

<!-- sc:issue:accuracy-check -->
