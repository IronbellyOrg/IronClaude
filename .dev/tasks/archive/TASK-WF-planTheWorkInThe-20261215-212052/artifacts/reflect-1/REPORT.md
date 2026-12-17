```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 41
citations_revalidated: 41
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

review: 1 of 3

# Reflect report (pre-execution) for TASK-WF-planTheWorkInThe-20261215-212052

Verdict on the plan: FAIL. 9 blocking findings, 5 Medium, 2 Note. Detail, evidence lines and the grade of each finding are in `./adversarial/merged-review-card.md` (the merged card of two independent reviewers). This report lists the graded rows so the counts can be recomputed.

Run facts: two reviewers (sonnet, analyzer persona; haiku, qa persona) through the panel template `@wonsol`; blind calibration by opus (disjoint from both reviewer classes); merge through `sc-adversarial-protocol` (status success, convergence 1.0, 21 debate points, 0 unresolved); evidence validator re-read all 41 citations of the findings block and kept all 16 findings. A zero-drop pass is an audit flag, not a clean signal: the validator named four soft spots (below).

## Deviations

| Id | Label | Grade | Claim (short) |
|----|-------|-------|---------------|
| F1 | CRITICAL | Blocking (Decision): the plan cannot finish without an owner decision on closed stories | Check 2 of `scripts/check-workmap.py` fails every story that is not OPEN (34 of 208 today); no task edits it, so the final all-pass check is unreachable |
| F2 | MAJOR | Blocking (Missing): a required script edit is missing | `scripts/check-handoff-regressions.py` asserts exactly 3 epic files; the rebuild has 2 |
| F3 | MAJOR | Blocking (Decision): an acceptance value cannot be printed | `grep -c swill-ib open-issues-raw.json` cannot print 0 (author fields on lines 10955 and 10989) |
| F4 | MAJOR | Blocking (Decision): two acceptance bullets contradict | The live refresh writes swill-ib back for closed #672, #825, #1163 |
| F5 | MINOR | Note: a wrong number on a true statement | "seven issues" is five assignees (seven lines with two author fields) |
| F6 | MAJOR | Blocking (Decision): a quoted count is wrong | `reassign-rows.tsv` has 23 rows, not 22; it lists 376 and 1261 and lacks 313, 825, 1163 |
| F7 | MAJOR | Blocking (Decision): a quoted count is wrong | "17 Clay keys" is 18, and 13 stay after the five moves |
| F8 | MAJOR | Blocking (Decision): the grep cannot pass after the task's own edit | `scripts/split4.sh` keeps swill-ib in the filter and William in two comments |
| F9 | MAJOR | Blocking (Decision): the grep contradicts the required behaviour | `check-workmap.py` check 10 must name William in code |
| F10 | MAJOR | Blocking (Missing): rollback and the append-only diff have no copies | Snapshot omits PROCESS.md, apply-log.md and rewritten files |
| F11 | MAJOR | Medium: wrong first-choice path with a named fallback | The owner table reads a snapshot path that does not exist |
| F12 | MAJOR | Medium: ordering gap | Task 5 needs Task 6 first |
| F13 | MAJOR | Medium: fragile id | Lane id E2-L13 may change |
| F14 | MAJOR | Medium: wrong input handed to the reviewer | Task 12 reviewer is given a snapshot with no stories.json |
| F15 | MINOR | Note: wrong labels on true statements | "ALL CHECKS PASS", 16 William lines, `--body` not `--body-file` |
| F16 | MAJOR | Medium: the review's coverage audit is incomplete (not the plan) | The coverage matrix lacks rows for several source lines |

## Shared precondition

The owner's answer on closed stories decides the repair of F1, F3, F4, F7 and the rewritten check 11. The brief already says closed stories are kept ("closed ones included so counts stay whole"), and the William plan says done work keeps its credit, so the repair that fits the brief is: keep them, let check 2 accept a story closed after the plan was published, and let check 11 accept the closing assignee of a closed story.

## Inferred requirements (Pass 2)

15 rows, all matched by containment (coverage_pct_union 1.0). Parsed requirement ids: none, so `coverage_pct` is null and `coverage_degraded: parsed-sparse` forced Tier 2. See `./t1-card.md` for the table (quotes of `source.md` lines 13, 17 to 21, 25 and 26).

## Defects found only by the invariant probe (follow-up candidates, Medium)

- INV-005: `plan/work-map/start-waits.tsv` line 2 still holds #869, so check 5 fails once #869 is Later.
- INV-007: `/sc:pr-submit --monitor 3` replies to and resolves review comments and may push fixes; the plan's constraint and Task 14 say the only outward writes are the push and the pull request.
- INV-012: rebuilt pages carry a build stamp, so stamp-only differences fit none of the five classes of Tasks 11 and 14.
- INV-002: relative `./artifacts/` paths are not anchored to the package folder when scripts run from the planning folder.
- Three Note-level items: stale #869 lines in the `mapinputs.sh` heredoc, a README sentence that names William twice, xlink sentences with no single correct owner.

## What was not verified

- The 34-failure replay of check 2 used the session's `gh` login. #672, #1118, #1143, #1210 and the two GFxAI stories were not checked live by the validator.
- Checks 1, 3, 4, 6 to 10 and 13 to 20 were read, not run.
- Whether lane id E2-L13 changes needs the rebuild.
- Model identity of the reviewers is unconfirmed: reviewer 2's header says haiku while its self-report says another model (`identity_mismatch_suspected: true`, `identity_source: requested-pinned`). Executor class was not resolved (`executor_class_resolved: false`); the anti-self-confirmation guarantee is weakened.
- Reviewer 1's findings block failed the parser twice (claims and citation paths); its card text was used.
- The reflect memory file (`docs/memory/reflect/deviation-patterns-<slug>.md`) was not written: it is a tracked file in the IronClaude branch that carries the pull request, and writing it would add an unrelated file (`memory_persist_failed: true`, by choice).

## Soft spots of the zero-drop pass

F4 (nothing cited shows #672 is closed), F9 (the code could avoid the word William), F15 (plan line 77 puts the "six small stories moved" text under the wrong goal row), F16 (row INF-015 does map line 26 in part).

Generated 2026-12-15 by `/sc:reflect --mode pre` run from `/sc:workflow` Wave 4. Reflect never edits the plan; Wave 4R of the workflow protocol decides the route.
