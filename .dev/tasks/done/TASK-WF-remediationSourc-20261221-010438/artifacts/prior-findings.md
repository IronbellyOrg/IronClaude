review: 2 of 4

<!-- Persisted by the coordinator from the returned reply of the reflect-reviewer re-review (sonnet alias); the diff text it quotes is the file /tmp/rereview1_diff_1051.txt (diff -w of the archived plan against the placed plan). HTML escapes turned back into < and >. -->

## Evidence block

Source: `/tmp/rereview1_diff_1051.txt` (the coordinator's `diff -w BASELINE CANDIDATE`). The reviewer ran no command. Each line below is copied from that file.

Hunk `6c6`

BEFORE (baseline)
```
< slug: TASK-WF-remediationSourc-20261221-002154
```
AFTER (candidate)
```
> slug: TASK-WF-remediationSourc-20261221-005924
```

Hunk `58a59`

BEFORE (baseline)
```
(no line; text was added after baseline line 58)
```
AFTER (candidate)
```
> - A test of one whole reply, built with `_reply` and `_row`, rules #2 Overlap, #3 Related and #5 Blocks, has the recommendation `comment on #2 instead`, the dependency line `Blocks #5` and a trailing `None`-style comment, and gives no problem (exit 0); the same reply with the recommendation `comment on #3 instead` gives exit 1 with exactly one reason, `the comment recommendation has no completed Overlap ruling for that issue` (M2).
```

Hunk `70c71` (Task 3 first bullet), hunk `76c77` (Task 3 re-validation bullet), hunk `90c91` (Task 4 first bullet) and hunk `95c96` (Task 4 command-line bullet) were copied verbatim as BEFORE and AFTER pairs; their text is the `<` and `>` lines of `/tmp/rereview1_diff_1051.txt` (the plan diff of the repair is also saved as `artifacts/plan.diff` in the placed package).

## Status of each prior blocking finding

**M1: resolved.** The old defect was that plan line 76 required `check.problems_of(text) == []` on the line 70 fixture, where reply 2 rules #3 Related. Checked against the real code:

- Related fixture, no longer asserts `problems_of`. `merge_related_issues.py:104` writes `-` for both quotes of a Related row; `validate_related_issues.py:181-182` refuses a quoteless Related row. The AFTER text of lines 71 and 91 asserts only the merge's own problem list, one recommendation line and the annotated text and explicitly does not call `check.problems_of`.
- Annotated-line fixture, passes `problems_of`. Reply 2 rules #3 Duplicate or Blocks with `_row`'s default quotes `"a"` and `"b"`: the merge keeps both quotes for those kinds (`QUOTED`, `merge_related_issues.py:55-60`), so the validator's two-quote check at `validate_related_issues.py:179-180` passes. Reply 2 rules #3 None written as `| #3 | None |`: the merge writes `| #3 | None | - | - | - |`; the validator needs no quote for kind None and accepts the issue cell `#3` (`validate_related_issues.py:158`). The `| None | None |` exclusion is right: `_ROW` in the merge requires `#\d+`. The annotated line `comment on #2 instead (recommended by 2 replies)` matches `COMMENT_RE` at the start of the line (Task 1); #2 is Overlap in the merged text; dependencies are `None`; the merged text gives `[]` with no `members`.
- Line 96, command-line test: it now uses that named fixture and `merge.main` writes the file only when there is no problem; its assertions hold.
- No new contradiction: line 77 scopes the assertion to the named fixture and gives the reason; line 91 says "without calling `check.problems_of`"; line 96 names the fixture; no other line asserts `problems_of` on the Related fixture.

**M2: resolved.** Candidate line 59, in Task 2, now holds the pair.

- First half, exit 0: it uses `_reply` and `_row`, rules #2 Overlap, #3 Related and #5 Blocks, recommends `comment on #2 instead` and has the dependency `Blocks #5`. #2 is Overlap, so Task 1 gives no problem; #5 is Blocks, so the dependency check at `validate_related_issues.py:197` passes; #3 Related with the default quotes passes the Related check. No problem, exit 0, is correct.
- Second half, exit 1: with `comment on #3 instead`, #3 is Related, so Task 1 gives exactly one reason, `the comment recommendation has no completed Overlap ruling for that issue`; the dependency stays valid, so exactly one reason and exit 1 is correct.
- Helper change: line 51 already changes `_reply` to take `recommendation="None"`; the helper as it stands (`tests/skills/test_issue_post_guards.py:377-392`, `_row` at `:395`, `_reasons` at `:399`) works with that change. The pair matches `unmask-sweep-card.md:14`.
- Removal check: line 60 says each refusal test fails when the Task 1 check is removed; the exit 1 half meets this.

## Findings

No blocking finding is open.

- F1 (MINOR, origin=changed). Line 59 says "a trailing `None`-style comment" without saying where it goes or what it is. It copies the loose wording of `unmask-sweep-card.md:14`. Every reasonable reading (a trailing `None` line in the Recommendation section or in the Dependencies section) gives exit 0 and the same one-reason result, so no outcome is wrong.
- F2 (MINOR, origin=changed). Line 59 says "exit 0" and "exit 1" but not whether the test goes through `check.main` or `problems_of`. If an implementer passes `--group` and `--description`, the quotes `"a"` and `"b"` must occur in those files; without `--group` nothing more is needed. Both can be built to the stated outcomes: a clarity note only.

Follow-up candidates (all non-blocking): F1 and F2. The known Medium items M3 and M4 and the Notes M5 to M9 were not repaired in this pass and are not reported again.

verdict: PASS

## Covered

All six changed hunks; the candidate plan and the `source.md` in its folder; the prior report; `merge_related_issues.py` and `validate_related_issues.py` line by line; the test helpers `_part`, `_row` (`tests/skills/test_issue_build_shortlist.py`) and `_reply`, `_row`, `_reasons` (`tests/skills/test_issue_post_guards.py`); `unmask-sweep-card.md` line 14. Not checked: no test and no command was run; the secret scanner `comment_scan.py` was not read in full (assumed that `(recommended by 2 replies)` does not trip it, very likely); unchanged lines were read as context only.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and a trailing `None`-style comment, and gives no problem (exit 0)", "refs": [".dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/unmask-sweep-card.md:14"], "claim": "The trailing None-style comment is not located or defined, but every reading still gives exit 0 and the same one-reason result, so no outcome is wrong."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "gives no problem (exit 0); the same reply with the recommendation `comment on #3 instead`", "refs": ["tests/skills/test_issue_post_guards.py:377", "src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py:215"], "claim": "The whole-reply bullet does not say whether it runs through check.main or problems_of, so quote matching with --group is left to the implementer, but both ways can meet the stated outcomes."}
```
