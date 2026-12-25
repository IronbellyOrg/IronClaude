```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 36
citations_revalidated: 36
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review of the plan for issue 1796 before any code is written. The issue: the estimator (the small helper agent that writes a time estimate when an issue is claimed) cannot replace its own placeholder output file, because one safety script demands a read of the file first and another refuses that read. The plan is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md`.
Verdict: FAIL. One blocking finding (M1), five medium findings (M2 to M6) and one note (M7). The guard change itself was checked and found sound.
What each answer does: One answer is open, and it belongs to the owner: may the estimator's instruction text be changed and its stored fingerprint refreshed? Yes: the last task of the plan adds two sentences to the agent file and updates one row of a test. No: only the guard change and its tests ship, and the write-once sentence is reported as not delivered.
Risks: If the plan were run as written, its third task would fail a test, or someone would refresh the fingerprint without the approval the test file demands. The real claim run is not performed in this work, so the third acceptance criterion stays unproven until the coordinator runs it after a reinstall.

## Verdict

FAIL: the plan has one blocking finding. The status of this report is `partial` because the evidence validator dropped 1 of 36 citations (all seven findings survive).

## Coverage

- Parsed requirements (REQ-1796001, REQ-1796002, REQ-1796003): 3 of 3 mapped to a task, coverage 1.0.
- Union with the 11 inferred rows: 11 of 14 mapped, coverage 0.7857. Unmapped in the union: INF-003 (source.md:19), INF-005 (source.md:21), INF-010 (source.md:37). The reviewers judged INF-003 and INF-010 covered in substance; INF-005 (lint and a stub-first claim) is findings M2 and M5.
- Labeling is sparse (11 inferred rows against 3 parsed), which forced the two-reviewer tier.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote (start) | Citation | Match result |
|---|---|---|---|
| INF-001 | only the own output file may be added | source.md:13 | matched to a task |
| INF-002 | allow reading only the run's output | source.md:18 | matched to a task |
| INF-003 | add a failing read test | source.md:19 | unmatched by the matcher; covered in substance by Task 1 |
| INF-004 | one complete write, no placeholder | source.md:20 | matched to a task |
| INF-005 | run tests, lint and a placeholder-first claim | source.md:21 | unmatched; see M2 and M5 |
| INF-006 | read own output and nothing else new | source.md:30 | matched to a task |
| INF-007 | write the file once | source.md:30 | matched to a task |
| INF-008 | guard test for allowed and refused reads | source.md:30 | matched to a task |
| INF-009 | placeholder-first run ends with pieces | source.md:30 | matched to a task |
| INF-010 | the freshness script is not to be changed | source.md:37 | unmatched by the matcher; the plan's constraints keep it unchanged |
| INF-011 | new wording must keep the pinned phrases | source.md:40 | matched to a task |

The exact quotes are in `artifacts/inferred-rows.json`. The evidence validator re-read all 11 rows; each quote matches its cited line. Dropped rows: none.

## Findings

Paths below: "plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md`; "source" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/source.md`.

### M1: Editing the estimator's instructions breaks a test the plan requires to pass

Blocking (Missing): Task 3 changes the text of `src/superclaude/agents/issue-estimator.md` (plan:61) and then requires `tests/agents/test_agent_frontmatter_policy.py` to pass (plan:65). That test stores a sha256 of the text below the header of every agent file (the estimator's row is `tests/agents/test_agent_frontmatter_policy.py:303`) and fails on any change (`:354-360`). The test file says a change needs the yes of the issue 769 owner before the stored value is edited (`:3-5`, `:50`). The plan names neither the update of that row nor the approval. The test file is also a fourth file, outside the three the issue allows, and the issue says to stop and ask before leaving them or breaking a test that pins existing wording (`.dev/issues/1796/issue-body.md:78`). Affected action: the acceptance check of Task 3 cannot pass as written. From: reviewer 1 finding F1 and probe item INV-004.

### M2: The real claim run is not performed, so the third acceptance criterion is not yet observed

Medium: a necessary departure from the source. The third criterion (source:52) asks for a claim run whose estimator writes a placeholder first and ends with estimate pieces. The Task 4 test writes the finished pieces itself (plan:77), so it shows what the scripts allow and block, not what an estimator does. The plan says so (plan:22, plan:83) and leaves the real run to the coordinator after a reinstall; `.dev/issues/1796/next-steps.md:12` directs proof by tests against the source script. What is missing: a requirement that the completion report call the third criterion not yet observed. Not checked by anyone: whether a run with a temporary home folder could use the source guard (`src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1843-1857`). From: reviewer 2 finding F1 and probe item INV-008.

### M3: A later real claim run may prove nothing about the guard change

Medium: Task 3 tells the estimator never to write a placeholder first (plan:61). A real claim run after the reinstall will then normally write once and never read `output.md`, so it can end with pieces without using the guard change. The note of plan:83 should say that the run counts only when the placeholder-first path was taken: a `Read allow` line for `output.md` in the run's `guard.log` (format at plan:50), followed by finished pieces, and how the coordinator makes the estimator start with a placeholder. This item was found by the fault-finding pass after the debate and was not debated. From: probe item INV-001.

### M4: Task 4 wording reads as delivery of the third criterion

Medium: "Covers: REQ-1796003" (plan:75) reads as full delivery. Plan:80 limits itself to the scripts ("when the source guard and the source read-before-overwrite scripts decide each call"), so the overstatement is mainly on line 75. The plan should say "partly covers, at script level" and that the pull request body uses `Refs`, not `Fixes`, while the criterion is not observed (`.dev/issues/1796/launch-prompt.md:27`). From: reviewer 2, round 1, and probe item INV-007.

### M5: No lint or formatting check in any task

Medium: the source names lint in the verification work (source:21); no plan task asks for it (plan:79-83), although Tasks 1 and 4 add test code. The project's automated checks run both lint and a formatting check (`.github/workflows/test.yml:235-241`). The launch prompt's regression gate runs lint before the commit, so lint would still run once; the plan should name `make lint` and a formatting check of the changed test files. From: reviewer 2 finding F2 and probe items INV-002 and INV-003.

### M6: A later edit of the agent text needs the fingerprint update and the yes again

Medium: any later rewording of the agent text (a retry after a failed task review, or a fix made during the pull request review) changes the fingerprint again (`tests/agents/test_agent_frontmatter_policy.py:354-360`). The fix for M1 should say that the stored row is updated after every such edit, and the question to the owner should ask whether one yes covers later wording changes in the same pull request. From: probe item INV-006.

### M7: One Task 4 check is loosely worded

Note: the "or" in plan:81 ("or by the red log of Task 1") lets the implementer skip the run with the guard change reverted. The refused read is already recorded by the Task 1 failing-test log (plan:32, plan:36). From: reviewer 1 finding F2, lowered in the debate.

## What was checked and found sound

Reviewer 1 checked the guard change of Task 2 and found no defect (the second reviewer did not re-check this list):

- The read exception sits after the secret-name and credential-folder refusals and applies only to the Read tool on the run's own output path.
- Grep and Glob are not widened, because the shared allowed-path function is left alone; the write rule is untouched.
- A link planted as `output.md` would be followed by a Read as it already is by a Write; the estimator cannot create links and each run folder is new.
- The line references it compared in the guard, the guard tests and the read-before-overwrite script are correct.
- The Task 4 sequence works against the two freshness scripts; both key on the same file path and session id.

## How the review ran

- Tier 2, panel engine, 2 reviewers (analyzer on the sonnet seat, qa on the haiku seat; the third seat had no model available). Reviewer identity is requested-pinned and unverified: reviewer 1 reported `claude-gw-tier1b[1m]`, reviewer 2 reported an OpenAI GPT model.
- Blind calibration (opus): card 1 scored 0.80, card 2 scored 0.30; per finding 0.87, 0.70, 0.78, 0.55.
- Debate (sc-adversarial-protocol, depth standard): 7 of 7 points agreed, score 1.0. Convergence is formally BLOCKED_BY_INVARIANTS by probe item INV-001, which is recorded above as M3 and not otherwise cleared. Base: reviewer 1's card (0.7719 against 0.5920).
- Evidence validator: 36 citations re-read, 1 dropped (a clause in M7 that cited plan:77 for a refused read; line 77 holds a blocked write, and the clause is removed above). Findings kept: 7 of 7.
- No test, lint or other command on the product code was run by this review.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 36` = 0.00

## Recommendations

### Recommendation R-001: Move the agent text change into a last, separate task that waits for the owner's yes

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md`
- **Change:** Order the plan so that the guard change and its tests come first and need no approval. Make the agent text change (the write-once sentence and the may-read-own-output sentence in `src/superclaude/agents/issue-estimator.md`) together with the one fingerprint row (`tests/agents/test_agent_frontmatter_policy.py:303`) the last, separate task, marked "waits for the owner's yes", and name that test file among the files the task changes. This follows the coordinator's direction of 2026-12-25 (message msg_756142b6d6c1), quoted: "Keep the agent text change (the write-once sentence and the may-read-own-output sentence) together with the one fingerprint row as the LAST, separate task of the plan, marked 'waits for the owner's yes'." and "if the owner has not answered when you reach that last task, stop there and report".
- **Verifier:** re-review of the repaired plan; `uv run pytest tests/agents/test_agent_frontmatter_policy.py -q` passes in every task before the last one because the agent text is untouched until then.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Say what stays unproven and how the later real run must prove it

- **File:** the plan (same path)
- **Change:** Require the completion report and the pull request body to say that the third criterion is not yet observed (`Refs`, not `Fixes`); reword "Covers: REQ-1796003" to partial, script-level coverage; and have `./artifacts/t4-note.md` state the proof a later real claim run must show (an allowed Read of `output.md` in `guard.log`, then finished pieces).
- **Verifier:** the final review of the repaired plan.
- **Linked deviation(s):** M2, M3, M4
- **Priority:** P1

### Recommendation R-003: Name the lint and formatting checks, and the fingerprint refresh after any later text edit

- **File:** the plan (same path)
- **Change:** Add `make lint` and a formatting check of the changed test files to the verification of the test-adding tasks; in the last task, say the stored row is recomputed after every later edit of the agent text.
- **Verifier:** the final review of the repaired plan.
- **Linked deviation(s):** M5, M6
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3 edits the estimator body but requires the frontmatter policy test to pass; that test pins the body sha256, and the plan omits the pin update and the issue 769 owner's yes it requires.","refs":["REQ-1796001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":65,"line_end":65}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Necessary departure: the real claim run is not performed, so the third criterion is not yet observed, and the plan does not require the completion report to say so.","refs":["REQ-1796003"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/source.md","line_start":52,"line_end":52},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":77,"line_end":77},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":83,"line_end":83}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 forbids a placeholder, so a later real claim run will normally never read output.md and can succeed without using the guard change; the note does not require the placeholder-first path.","refs":["REQ-1796003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":83,"line_end":83},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/source.md","line_start":52,"line_end":52}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 says it covers the third criterion, which reads as delivery although only the scripts are tested.","refs":["REQ-1796003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":75,"line_end":75},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":80,"line_end":80},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/source.md","line_start":52,"line_end":52}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The source names lint in the verification work, but no plan task runs a lint or formatting check although test code is added.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/source.md","line_start":21,"line_end":21},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":79,"line_end":83}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Any later rewording of the agent text changes its fingerprint again, and the plan does not say to refresh the pin or whether one owner yes covers it.","refs":["REQ-1796001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":65,"line_end":65}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The 'or' in one Task 4 acceptance check lets the implementer skip the run with the guard change reverted.","refs":["REQ-1796003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md","line_start":81,"line_end":81}]}
```
