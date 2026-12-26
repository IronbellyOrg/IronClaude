# Self-review of the merged fix proposal (lens: self-review, profile: troubleshoot-analyst)

Reviewed: adversarial/merged-output.md. The reviewer ran nothing; this is from reading source and the captured logs.

## Raw verdict

VERDICT: FAIL

Reviewer's own note: "No blocking finding. The proposed code is correct as written and I expect it to make the nine tests pass. The FAIL comes from one Medium finding about the test plan wording (F1)."

## Mapping by the parent

No finding is graded Blocking, and no finding changes the proposed code. Under the review rules of this session a Medium or Note finding never fails a review, so the outcome consumed by Wave 5 is OK with notes. All four findings are applied as wording changes in REPORT.md and in remediation-source.md; none is dropped.

## Findings

| id | grade | statement | evidence | consequence if corrected |
|---|---|---|---|---|
| F1 | Medium | The test plan's last check, "One full make test exits 0", does not follow from this fix alone. The earlier full run had 10 failures, not 9, and the proposal never mentions the tenth. | tier1-observation.md (prior artifact section); tenth-alone.log; adversarial/merged-output.md:71 | Reword the check to "the nine named tests pass in one full run" and say the tenth is handled separately. No code change. |
| F2 | Note | Two tests in the tiers file already work around this same leak by putting the real module back themselves; they stay correct and become unnecessary. | tests/unit/test_ccsession_tiers.py:4737-4738 and :4953 | One sentence in follow-ups. No code change. |
| F3 | Note | The three-file command leaves out tests/skills/test_issue_research_jev.py, the only user of the imported fixture. | tests/skills/test_issue_research_jev.py:24; adversarial/merged-output.md:69 | Add that file to the command. No code change. |
| F4 | Note | If the entry is already a foreign copy when a test starts, the fixture puts the foreign copy back; the guard test then fails, which is acceptable. The risk line "not protected by either the fixture or the guard" is too pessimistic for a file that runs before the runner file in the same process. | adversarial/merged-output.md:22-28 and :62; pyproject.toml:102-110 | Narrow the risk sentence to files that run after the runner file. No code change. |

## The four questions (reviewer's answers, condensed)

1. Tests: the fix works. sys, Path and ROOT exist at tests/skills/test_issue_research_runner.py:13, :15, :20. Both session test files import models at import time (tests/unit/test_ccsession_tag.py:34-35, tests/unit/test_ccsession_tiers.py:35-36), so `before` is the real module in a full run. The only loader of models.py is inside seat_request (.dev/issues/1104/research/run.py:581), called only during tests. The always-on fixture is set up first and torn down last, before the next test. The current last test of the file starts at line 1717, so an appended test is last. ROOT is already resolved (line 20). The Jev file imports the fixture by name (line 24).
2. Edge cases: no other test file loads the frozen runner in the test process; finish.py is loaded under another name; the only other code that sets the entry is the two workaround tests of F2. No parallel or reordering plugin is configured.
3. Requirements: met. The frozen runner is not edited; no test is deleted, skipped or marked expected-to-fail; no time limit is touched.
4. Follow-up: the tenth failure (F1); the two redundant workaround lines (F2); the runner's habit of registering modules under bare names (needs a new freeze); .dev/issues/392/e2e/run.py:25 also does a bare `import models` but is outside tests/ and is not collected.

## Not checked by the reviewer

- Nothing was run, so "the nine pass after the change" is reasoning, not an observed result.
- RUNBOOK.md:28 came back as an omitted long line, so that quote is unconfirmed by the reviewer.
- Whether a test that runs before the runner file plants a different models module by a route the searches miss (the collection-only capture saw a single import).
