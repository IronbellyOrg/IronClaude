## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 1 | 75% | Both advocates: no finding about the plan. Variant 2's advocate concedes its extra sections were not asked for. |
| C-001 | L3 | Variant 1 | 97% | Blocking (Safety). The helper of plan lines 83-88 compares each step only with the spelled `<root>/.claude`; with `.claude` a link to a folder D, a `refs` link straight to `D/skills/x` and an outward `README.md` link, the old check (`init_lite.py:206-216`) and the helper both pass and `init_lite.py:229-233` replaces the entry inside the real folder. Only Variant 1 raised it; conceded by the Variant 2 advocate in both rounds; blind calibration 0.98. |
| C-002 | L2 | Variant 1 | 90% | Blocking (Decision: the acceptance line at plan line 111). A second `uv run` under the seeded `HOME` creates uv's cache there (`uv cache dir` follows `HOME` on this machine; no override set), so the before and after listings of the seeded home differ. Only Variant 1; conceded. Not run. |
| C-003 | L2 | Variant 1, grade lowered | 90% | Medium, lowered from Blocking by both advocates and the blind calibrator: plan lines 139-140 require the advice words, only their test is missing (`tests/cli/test_install_keep.py:437-443` covers core files only). |
| C-004 | L1 | Variant 1 | 70% | The fact is agreed: the Goal and changelog (plan lines 15, 161) claim more than `target.parent` covers; nothing is written into `.claude/`. Grade and repair split (Variant 1's advocate: Medium, pass `target`; Variant 2's: Note, fix the sentence). Settled by the judge: Medium, fix the sentence and keep `target.parent`, because source line 109 prescribes that call and passing `target` would newly refuse a user's own link that harms nothing. |
| C-005 | L3 | Variant 1, repair changed | 90% | Medium. After a rollback of the pinned version the reuse path leaves `fresh` false, so the cleanup (`install_codegraph.py:377-399`) removes the newer folder in the same run. Variant 1's own repair breaks the fourth call of plan line 54 (conceded). Both advocates: no code change, record the limit, because source line 147 prescribes the rule. |
| C-006 | L2 | Variant 2 | 93% | Blocking (Safety). `tests/cli/test_install_failures.py:117-150` runs the real installer and fakes only the codegraph step; the browser step starts `npx ... playwright install chromium` (`install_user_setup.py:618-643`, `:681-686`; `npx` is at `/usr/local/bin/npx`, Google Chrome is absent) and the Orca step can start `orca` (`:315-381`), against source line 62. Only Variant 2 raised it; the Variant 1 advocate raised its grade to Blocking in Round 2; blind calibration 0.95. Repair: leave that test out with `--deselect`. |
| C-007 | L1 | Variant 2 (accurate), no finding | 85% | The coverage record of this review omits some source clauses; the plan carries them. Both advocates: not a defect of the plan. |
| X-001 | L3 | Variant 1 | 97% | The guard is not free of defects: same as C-001. Conceded by the Variant 2 advocate. |
| X-002 | L3 | Variant 1 | 90% | The freshness rule is not free of defects: same as C-005. Conceded by the Variant 2 advocate. |
| A-001 | L2 | QUALIFY (both) | 90% | The prefix protects home and cache folders when applied; the criteria leave it out and it never limits which programs are found. |
| A-002 | L3 | REJECT (both) | 92% | The source's own helper has the hole of C-001 and its own `fresh` rule has the gap of C-005. |
| A-003 | L3 | REJECT (both) | 92% | The download guard `box` covers only `tests/cli/test_install_codegraph.py`; `tests/cli/test_install_failures.py` has no guard for the Orca or browser step. |

## Convergence Assessment

- Points resolved: 13 of 13 (12 by agreement of both advocates, 1 by the judge: grade and repair of C-004)
- Alignment: 92% by advocate agreement (12 of 13)
- Threshold: 80%
- Taxonomy coverage: L1 3 points, L2 4 points, L3 6 points, all covered
