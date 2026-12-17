# Analyze: stoprule (issue 1004)

Method: followed `~/.claude/commands/sc/analyze.md` by hand with read-only `git show` and `git grep` on `origin/integration` (ef96fe409). The Coordinator checkout is older and lacks these files. codegraph was not used because the index belongs to the older tree; Grep and Read were used instead. Tests were not run (read-only job); test results below are PR 1035's own claims.

## Scope

`src/superclaude/{commands/spec-panel-stoprule.md, skills/sc-spec-panel-stoprule-protocol/, agents/finding-grader.md}`, the plugin mirror, `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_stoprule_script.py`, fixtures.

## Findings

1. Presence (quality, complete): all six allowed-file targets exist on integration, plus the plugin mirror, `docs/designs/spec-panel-stoprule.md` and fixtures. Source: `git ls-tree -r origin/integration`.
2. Script size: `stoprule.py` is 2,050 lines; exit codes 0, 3, 4, 5, 6 (docstring line 8); `--cap` defaults to 3 (line 1940); the cap sentence at line 1153 reads "at most 2 fix cycles (3 reviews)".
3. Cap agreement with spec-panel: `tests/skills/test_spec_panel_stoprule.py:220` asserts the canonical cap text in the stoprule command. The check against the shared module's `cap_reviews` (`ledger.py:38`) does not exist yet and is assigned to RP-5 in RP-4's plan row 5. It must not be mixed up with reflect's `_REFLECT_MAX_REVIEWERS = 3` (`panel.py:73`), which caps reviewers per round.
4. Same ledger, same verdict: `tests/skills/test_stoprule_script.py:1898-1993` loads fixture `ctl-r1` and compares the computed result to `review3-expected.json`. That is the G2 evidence; PR 1035 reports 68 passed there and 24 passed in `test_spec_panel_stoprule.py`. Needs a re-run on current integration.
5. Hardcoded paths (security/portability, low): within stoprule files one line carries `src/superclaude`, `commands/spec-panel-stoprule.md:228`, a read of the examples file, inherited unchanged from `spec-panel`. `test_no_new_src_superclaude_paths` (line 319) pins SKILL.md, rubric and agent at zero and the command at no more than its base. The full grep covers 50 files; 49 are not stoprule's.
6. Open design gap (accepted by owner in PR 1035): stoprule's sealed ledger does not map to `review-ledger/1` (conflict C520-1, OQ-7). Digest field and status map: RP-5 (issue 1002). Not RP-7.
7. Port list (findings.md:516-548): list 1 has 11 contracts, list 2 has fix audit (excluded), list 3 is empty. RP-4's plan (PR 1067, open, on `origin/ironbelly/issue-1001`) disposition: rows 1, 2, 4, 5 to RP-5; row 3 to RP-9; rows 6, 7, 8 not ported; rows 9, 10, 11 to RP-6. No row to RP-7.
8. Deferred by PR 1035: the 14-case proposed test matrix; `## Unattended mode` (issue 734); the live-model grader, canaries and pass-time audit are untested (only the script is).
9. Gate: `test_verdict_mapping.py` has 38 tests (G-A floor 38); `test_panel_contract_lint.py` exists. PR 1035 notes 3 failing tests on its base unrelated to stoprule (closeout mirror, ruff import, orca settings test); G-A on today's integration may or may not show them, so compare with RP-1's record.

## Remainder for RP-7

Run and post G2 test output, the grep-hit justification, the G-A gate output, and the close-out comment. Amend the stale allowed-files list or close after evidence. About 2 hours. Risks: a G-A failure that is not stoprule's (check against RP-1's record); PR 953 or 951 merging mid-run.

## Facts stated as not problems

Plans for RP-4 (PR 1067), RP-5 (PR 1068), RP-6 (PR 1070) and the RP-3 inventory (PR 1064) are open, with files only on their branches; the owner lifted the wait-for-the-previous-step rule.
