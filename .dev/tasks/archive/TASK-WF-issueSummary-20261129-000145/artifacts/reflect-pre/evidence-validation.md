# Evidence Validation Report

**Report under validation:** REPORT.md
**Timestamp:** 2026-11-29T02:37:17Z

**Total citations:** 49 file:line occurrences (22 INF rows and 27 findings spans)
**Unique spans reported by validator:** 36
**Revalidated:** 49 of 49, full reread, not a sample
**Verified:** 49
**Dropped:** 0
**Passed through (command, no reexec):** 1
**Suggested report status:** success from citation viewpoint; final review verdict remains FAIL.

## Verified citations

All 22 INF quotes match their exact source lines. INF001-005 cite source13; INF006 source16; INF007 source17; INF008 source18; INF009-013 source19; INF014-015 source20; INF016-017 source21; INF018 source22; INF019-020 source53; INF021-022 source24. Ratios themselves not validated; the seven matched rows and 7/22 arithmetic were spot-checked.

| # | Location | Verdict |
|---|---|---|
| 1 | plan29,55,60, M1 | verified; scratch preservation plus final sync, no cleanup found |
| 2 | Makefile126-130 | verified; copy only, no prune |
| 3 | Makefile218-226 | verified; extra .claude agent triggers drift |
| 4 | Makefile348-353 | verified; drift exits1 |
| 5 | plan42,46,55, M2 | verified; reserved shipped destination is stated |
| 6 | story915:41 | verified; conditional src location UNVERIFIED |
| 7 | eval framework spec361-363 | verified; slots entry362 under campaign data outside src |
| 8 | plan29-34, M3 | verified; no no-tier question; plan21 only preserves forwarding |

| 9 | source.md:24, M3 | verified; no-tier gateway question assigned to probe |
| 10 | src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706-711 | verified; local forwarding does not show downstream acceptance |
| 11 | plan42-47, M4 | verified; no named exact-value check |
| 12 | .dev/iterations/iteration-3/stories/915.md:38 | verified; removable named D6 policy line required |
| 13 | src/superclaude/agents/auggie-reviewer.md:6 | verified; model opus |
| 14 | src/superclaude/agents/eval-suite-author.md:6 | verified; model opus |
| 15 | tests/skills/test_model_alias_policy.py:95-100 | verified; pins then generic aliases, no named opus rule |
| 16 | src/superclaude/skills/ccsession-tag/ccsession-models.json:130-147 | verified; image entries, no Terra |
| 17 | src/superclaude/cli/review/data/review-tiers.default.json:5-13 | verified; Terra at8, review seats11-13 |
| 18 | tests/skills/test_model_alias_policy.py:24 | verified; four original aliases |
| 19 | tests/skills/test_model_alias_policy.py:180 | verified; reflect default uses ALIASES |
| 20 | tests/skills/test_implement_launch_alias.py:29-31 | verified; separate Agent alias set |
| 21 | tests/review/test_review_panel_reflect_profile.py:77,89 | verified; hash key and encoded resolutions checked |
| 22 | src/superclaude/agents/issue-worker-t2.md:28-30 | verified; read-only gh, fetch origin only, writes confined |

Validator counts individual grouped locations within these22 findings rows as27 spans. Together with22 INF rows this gives49 occurrences.

## Dropped citations

None. Dropped INF row IDs: none.

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---|---|
| 1 | uv run --no-project ./coverage-check.py (twice) | Not re-executed by policy. Seven mapped rows and 7/22=.3182,15/22=.6818 arithmetic checked. |

## Notes

No assertions_path supplied; no A-rules evaluated. Parent persisted the read-only validator's returned report, including its second message after transport truncated the first at row9. No validation rerun occurred.

Header counters were placeholders when validation started and have since been filled by parent. Validator did not inspect process provenance: merged YAML/contract, calibration origins, convergence, dissent or original stopwords. Parent separately read real producer artifacts. Calibration mean arithmetic .7633 and labels/counts matched draft. All49 actual citation occurrences reread, so there is no unsampled remainder for audit-validator.

M1 conditional on scratch project agent location; plan29 does not name it, but Makefile mechanics verified and claim survives. M2 line range361-363 includes slots on363 in current source (validator called it362; the quoted path and source range remain accurate). M4 future-state consequence follows the present generic alias code; no live implementation verified. Repo rules show no staging mirrors, upstream action or installed-primitive path violation. Suggested citation-viewpoint status success; plan verdict still FAIL.
