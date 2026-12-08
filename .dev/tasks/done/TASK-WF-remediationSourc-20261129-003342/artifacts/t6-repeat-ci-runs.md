## 30 repeat CI runs of the tier test file (one batch, as the issue asks)

**Result: 30 of 30 runs passed.** In every run `tests/unit/test_ccsession_tiers.py` ran 227 tests: 227 passed, 0 skipped, 0 failed or errored. That is the 226 of the before-change baseline plus the new environment test `test_real_launch_gives_the_script_only_an_allowed_environment`, which passed in all 30 runs.

### How the batch was taken

- Workflow: `test.yml` ("Tests"), started 30 times with `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref clayphi/issue-879`, one start per run, no replacements.
- Commit under test: `9bdc1eeb44df047b21120c52e1f254b96a2732e7` (the head of pull request 934, https://github.com/IronbellyOrg/IronClaude/pull/934). All 30 runs are on this one commit; no push happened during the batch.
- Start time T0 (five minutes before the first start): 2026-11-29T01:21:26Z. Runs counted: those created at or after T0 on this branch with event workflow_dispatch: exactly 30. First created 2026-11-29T01:26:28Z, last finished by 2026-11-29T01:53:19Z.
- Every run is attempt 1: no run was cancelled, failed to start or needed a rerun, so there were no replacements and nothing was skipped.
- The 30 runs were started within about a minute and ran side by side on GitHub's runners (the earlier local checks on issue 352 were 20 sequential runs), so this is a different load profile; it is not a replacement for those runs and they are not counted here.
- Whole suite per run (`pytest -v -n auto --maxfail=3`): 26884 passed, 109 skipped, 2 xfailed in 30 runs; duration 463 to 747 s per run.
- Cost: 30 runs x 6 jobs = 180 job instances.

### Per run (oldest first)

| # | Run | Created (UTC) | Result | Tier tests passed / skipped / failed | New env test | Whole suite passed |
|---|---|---|---|---|---|---|
| 1 | [46211196172](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211196172) | 2026-11-29T01:26:28Z | success | 227 / 0 / 0 | passed | 26884 |
| 2 | [46211200502](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211200502) | 2026-11-29T01:26:31Z | success | 227 / 0 / 0 | passed | 26884 |
| 3 | [46211204866](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211204866) | 2026-11-29T01:26:35Z | success | 227 / 0 / 0 | passed | 26884 |
| 4 | [46211208994](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211208994) | 2026-11-29T01:26:38Z | success | 227 / 0 / 0 | passed | 26884 |
| 5 | [46211212839](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211212839) | 2026-11-29T01:26:42Z | success | 227 / 0 / 0 | passed | 26884 |
| 6 | [46211216891](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211216891) | 2026-11-29T01:26:45Z | success | 227 / 0 / 0 | passed | 26884 |
| 7 | [46211221548](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211221548) | 2026-11-29T01:26:49Z | success | 227 / 0 / 0 | passed | 26884 |
| 8 | [46211225658](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211225658) | 2026-11-29T01:26:52Z | success | 227 / 0 / 0 | passed | 26884 |
| 9 | [46211229658](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211229658) | 2026-11-29T01:26:56Z | success | 227 / 0 / 0 | passed | 26884 |
| 10 | [46211234078](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211234078) | 2026-11-29T01:26:59Z | success | 227 / 0 / 0 | passed | 26884 |
| 11 | [46211238526](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211238526) | 2026-11-29T01:27:03Z | success | 227 / 0 / 0 | passed | 26884 |
| 12 | [46211243251](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211243251) | 2026-11-29T01:27:06Z | success | 227 / 0 / 0 | passed | 26884 |
| 13 | [46211247287](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211247287) | 2026-11-29T01:27:10Z | success | 227 / 0 / 0 | passed | 26884 |
| 14 | [46211251709](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211251709) | 2026-11-29T01:27:13Z | success | 227 / 0 / 0 | passed | 26884 |
| 15 | [46211256472](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211256472) | 2026-11-29T01:27:17Z | success | 227 / 0 / 0 | passed | 26884 |
| 16 | [46211260609](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211260609) | 2026-11-29T01:27:21Z | success | 227 / 0 / 0 | passed | 26884 |
| 17 | [46211264272](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211264272) | 2026-11-29T01:27:24Z | success | 227 / 0 / 0 | passed | 26884 |
| 18 | [46211268060](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211268060) | 2026-11-29T01:27:28Z | success | 227 / 0 / 0 | passed | 26884 |
| 19 | [46211272253](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211272253) | 2026-11-29T01:27:31Z | success | 227 / 0 / 0 | passed | 26884 |
| 20 | [46211276133](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211276133) | 2026-11-29T01:27:34Z | success | 227 / 0 / 0 | passed | 26884 |
| 21 | [46211280043](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211280043) | 2026-11-29T01:27:38Z | success | 227 / 0 / 0 | passed | 26884 |
| 22 | [46211284102](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211284102) | 2026-11-29T01:27:41Z | success | 227 / 0 / 0 | passed | 26884 |
| 23 | [46211288180](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211288180) | 2026-11-29T01:27:45Z | success | 227 / 0 / 0 | passed | 26884 |
| 24 | [46211292064](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211292064) | 2026-11-29T01:27:48Z | success | 227 / 0 / 0 | passed | 26884 |
| 25 | [46211295974](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211295974) | 2026-11-29T01:27:51Z | success | 227 / 0 / 0 | passed | 26884 |
| 26 | [46211300141](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211300141) | 2026-11-29T01:27:55Z | success | 227 / 0 / 0 | passed | 26884 |
| 27 | [46211304497](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211304497) | 2026-11-29T01:27:58Z | success | 227 / 0 / 0 | passed | 26884 |
| 28 | [46211308786](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211308786) | 2026-11-29T01:28:02Z | success | 227 / 0 / 0 | passed | 26884 |
| 29 | [46211313189](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211313189) | 2026-11-29T01:28:06Z | success | 227 / 0 / 0 | passed | 26884 |
| 30 | [46211317697](https://github.com/IronbellyOrg/IronClaude/actions/runs/46211317697) | 2026-11-29T01:28:09Z | success | 227 / 0 / 0 | passed | 26884 |

### What this does and does not show

- It shows the tier test file, including the new test, passed in 30 of 30 CI runs on the fixed code, with none of its tests skipped or marked as expected failures.
- It does not show why the earlier failures reported on issue 352 happened, so it does not by itself confirm that pull request 908 explains them. A clean batch is consistent with that explanation and does not prove it.
- The 30 runs are on the pull request head, not on `integration`; they only support merging this pull request. Nothing was merged.

Posted on issue 879: https://github.com/IronbellyOrg/IronClaude/issues/879#issuecomment-7249190181
