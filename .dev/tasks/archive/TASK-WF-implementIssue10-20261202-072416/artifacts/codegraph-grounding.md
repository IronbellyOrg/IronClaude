# Codegraph grounding: TASK-WF-implementIssue10-20261202-072416

## Run state

- index_state: stale (status reports 0 pending file changes but "8864 references from an interrupted index run": caller and impact edges may be missing)
- token: graph:stale
- checked_at: 2026-12-02T07:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1002
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1002
- access: mcp (status only used; lookups done with Grep, Glob and Read, the permanent floor)

## Resolved symbols

Read in full on 2026-12-02 (Read tool):

- src/superclaude/cli/review/ledger.py: SCHEMA line 17, STATUSES line 19, new_ledger 37, load 41, merge_round 107 (parses with fnd.parse_block line 128, annotates line 136, builds rows lines 184-202 using first["anchor"]), _decision 93, render_merged_report 408 (uses m['anchor'] line 452, row['anchor'] line 462).
- src/superclaude/cli/review/findings.py: _check_finding 90 (anchor required lines 104-106), parse_block 124 (prior lines 175-187), annotate 346 (finding["anchor"] at line 349), locate 276, flat 272.
- src/superclaude/cli/review/findings_v2.py: ROLES 35, _check_citation 59, check_finding 84 (anchor or citations lines 122-134, reflect_category rule lines 155-164), parse_block 215 (prior refusal 279-283, empty block rule 291-298).
- src/superclaude/cli/review/verify_cmd.py: _norm 28, _check 42-73, call site 143 (shape skip at 141).
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py: load_ledger 150, reviewer_lines/reviewer_hash 202-207, claim_statuses 913, frozen_priors 902, compute_verdict 1162, final_records 1290, verdict_record 1336, render_tail 1479 (sentinel with ledger= at 1537-1541), cmd_finalize 1547, cmd_check 1600 (tamper cases 1596-1726), exit codes line 8 (0 ok, 3 repairable, 4 HALT at cap, 5 stop, 6 tampered).
- tests/skills/test_stoprule_script.py: sr loaded by importlib line 22-24; scaffold_review2_report 1901.

## Dependents

Grep with word-boundary patterns over src/superclaude and tests (ripgrep unavailable, Bash grep used):

- findings_v2._check_citation: used by src/superclaude/cli/review/cluster.py:65 and :112, src/superclaude/cli/review/card_convert.py:61 and :131, src/superclaude/cli/review/verify_cmd.py:141; tests/review/test_review_cluster.py:794 asserts cluster imports exactly {"refs_norm", "_check_citation"}. Not allowed files: cluster.py and card_convert.py. The name must stay importable from findings_v2.
- findings._ID and findings.flat: imported by card_convert.py:57 (not an allowed file). The C1 rename to public helper names is therefore not planned.
- fnd.parse_block and fnd.annotate: ledger.py:128 and :136 only in src.
- verify_cmd._check: verify_cmd.py:143 only; no test imports it.

## Pre-check

Read-only pre-check of the 7 tasks on 2026-12-02 (Grep, Glob, Read; codegraph stale):

- Files named by the tasks exist: findings.py, findings_v2.py, ledger.py, verify_cmd.py, the four named test files, tests/review/test_review_default_template.py, test_review_panel.py, test_review_panel_live7.py, stoprule.py, tests/skills/test_stoprule_script.py and the ctl-r1 fixture folder. Not yet existing by design: tests/review/test_review_stoprule_roundtrip.py and tests/review/fixtures/stoprule_roundtrip/.
- Symbols and lines resolve as quoted: verify_cmd._check 42-73 and loop 139-157; findings_v2 ROLES 35, _check_citation 59, anchor block 122-134; ledger.py anchor uses 194, 228, 452, 462; stoprule label_counts m0_label_cm (render_tail 1525), CAP_SENTENCE 1153, --cap default 1940.
- Dependents no task names: card_convert.py and cluster.py import findings_v2._check_citation (named in Constraints and Task 1); tests/review/test_review_card_convert.py and test_review_cluster.py exercise them (named in Task 1 acceptance).
- UNVERIFIED: whether tests/skills/test_stoprule_script.py has a reusable helper to drive begin to finalize with canned grader replies; Task 6 allows either route.
