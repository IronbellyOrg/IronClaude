```yaml
finding_counts: {blocking: 1, label_high: 0, medium: 1, note: 4}
review_verdict: FAIL
```

# Re-review 1 of TASK-WF-issueSummary-20261203-122240

Reviewer: reflect-reviewer (sonnet), brief `reviewer-briefs/rereview-1.md`. Baseline: archived plan TASK-WF-issueSummary-20261203-121323. Scope: the six prior blockers plus new defects.

Prior blockers: B-1, B-2, B-3, B-4, B-5, B-6 all resolved in the plan text (B-6 in text only, see N-1).

## Findings (graded)

Blocking (Missing): N-1. Nothing tests the fail-closed branch. Only Task 1's acceptance mentions "a stubbed grep that exits 2"; Task 2 and Task 3 have no row, step or helper for it, so a fail-open build (`if grep -q ...; then refuse; fi`) passes every planned test. `text_refused` cannot be called directly (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` dispatches at its end), so the test goes through the verdict path (exit 1, `why=no_verdict`, the could-not-be-checked line on stderr, no write). The harness puts `bin_dir` first on PATH (`tests/skills/test_closeout_protocol.py:520`) and already shims `gh`, `git`, `orca` and `superclaude`; a grep shim must exit 2 only for the new call (arguments hold `-q`, `-E` and `-e`) and otherwise run the real grep, because the script has about 14 other grep calls. Fix: add that step and assertion to Task 2 or Task 3.

Medium: M-1. The hyphenated `generic_token` sample only has to "hold a hyphen", so a sample whose hyphen-free run is already 20 characters or more would not catch a port that lost the hyphen. Require the hyphen-free runs to be under 20 characters and the total at least 20.

Note: the plan does not say `name`, `flag` and `re` must be `local` in `text_refused` (`name` is a local of `write_done`); Task 3's failure message should name the sample; line "stderr gains only one of two fixed reason lines" should say "from the new check"; Python `\s` is wider than the ERE port for Unicode spaces (known limit); Task 5 gives the allowlist pragma remedy only for `settle.sh`, not for the test file.

## Verdict

FAIL: five of six blockers resolved; B-6's fail-closed behaviour has no test (N-1).
