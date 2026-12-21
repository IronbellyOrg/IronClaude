# Reflect Report: pre-execution review of the issue 1327 plan

```yaml
contract_version: 1.9.0
status: partial   # one citation dropped by the evidence validator (N3 clause); verdict FAIL is separate
mode: pre
tier_reached: 2
confidence_calibrated: 0.805   # mean of the two calibrated reviewer cards (0.90 and 0.71)
citations_total: 65
citations_revalidated: 65
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

**Verdict: FAIL** (one Blocking finding is open). Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md`. Run folder: `.dev/reflect/pre-remediationSourc-20261220221040/`.

## In plain words

Background: This review checked the five-task plan that fixes how pr-submit reads the priority badge of a Codex Security Review comment, against the spec it was built from and the real code. One test step in the plan would fail as written, so the plan is not ready to run until that step is corrected.
What each answer does: No answer needed from a person; the plan can be repaired by the workflow's repair pass (the one Blocking finding first, then the Medium findings), and the Notes need no change.
Risks: If the plan runs unrepaired, task 3's test asserts that the Augment rows of the thread report have priority P2, which they never have, so its own check fails; the other findings are robustness and wording risks of the parser rule and the reference text.

## Summary

- Tier 2 ran (two reviewers, opus-class analyzer and haiku-class qa; sonnet-class calibrators; adversarial merge through `sc-adversarial-protocol`, converged at 0.9375 after two rounds, base variant 2).
- Merged findings: 1 Blocking (Decision), 3 Medium, 7 Note (`finding_counts: {blocking: 1, label_high: 0, medium: 3, note: 7}`).
- Coverage: the one labeled requirement `REQ-1327001` is named by no plan line (`coverage_pct` 0.0); the inference-assisted union coverage is 0.8824 (15 of 17 rows) and `S_dev_density` is 0.1176. Debate result: the missing label is a Note, because the behaviour is delivered and nothing checks the label.

## Findings

### B1 — Blocking (Decision): task 3's "other rows have priority P2" assertion fails on the four Augment rows

The caller-test step says that after one Codex root is changed, "the other rows have priority == P2 and severity == Medium". `list_review_threads` returns a row for every Augment- or Codex-rooted thread and sets `priority` only for Codex threads (`src/superclaude/pr_submit/reviewers.py:393`, `:403`, `:408`, `:409`); the PR 336 fixture holds three Codex roots and four Augment roots (`tests/pr_submit/fixtures/codex-findings-pr336.json:452`, `:484`, `:516` and `:548`, `:580`, `:612`, `:644`), and the Augment login is the contract's Augment slug (`src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:19`). The orchestrator confirmed it with a read-only run: 3 Codex rows (P2, Medium) and 4 Augment rows (priority None, Medium). Plan line 57 prescribes the assertion, plan line 61 names only "the two unchanged P2 threads", and plan line 62 requires the file and the full folder to pass; line 61 does not remove the faulty instruction at line 57.
Repair: limit the priority assertion to rows with reviewer "codex" (the changed row P1 and High, the other two Codex rows P2 and Medium), assert that the four Augment rows keep priority None and severity Medium, say that any one of the three Codex threads may be edited, and align plan line 61 with line 57.

### M1 — Medium: task 4's colour sentence contradicts itself

Plan line 70 would write "P0, P1 and P3 colours unverified; P1 orange and P2 yellow observed" into the reference text, which makes P1 both unverified and observed (plan line 28 records the live P1 orange badge; the current text at `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:145` says only P2 yellow was observed). Repair: "P0 and P3 colours unverified; P1 orange and P2 yellow observed".

### M2 — Medium: the marker line is compared exactly, with no carriage-return or trailing-space handling

Task 1 requires the first non-blank line to be exactly the marker (plan line 28; `source.md:24`) while the heading rule tolerates leading spaces and trailing text. A live body whose marker line carries a carriage return or a trailing space would fall back to Medium, which is today's bug; the tests use rebuilt bodies, not raw bytes, and the Augment reader already treats CRLF as real (`src/superclaude/pr_submit/severity_router.py:86`; `tests/pr_submit/test_cosmos_protocol.py:243`). This is a robustness risk, not a confirmed failure. Repair: compare the marker against the stripped line and add one CRLF and one trailing-space case to task 2.

### M3 — Medium: no result is defined when no line remains after the marker and heading

A body of the marker, a blank line and `### ... Codex Security Review ![P1 Badge](...)` has exactly one badge and passes the whole-body checks (`src/superclaude/pr_submit/reviewers.py:90` to `:96`); the heading rule's trailing `.*` swallows the badge, so no line remains and the plan gives no default. An implementation that indexes into the list raises IndexError, which would escape `list_review_threads` (the priority call at `src/superclaude/pr_submit/reviewers.py:408` to `:422` sits outside the `try`) and `_codex_selection` (`src/superclaude/pr_submit/reviewers.py:354`). Repair: state in task 1 that no remaining line returns None (keep the `next(..., "")` default) and add the case to task 2.

### Notes (no repair needed)

- N1: `REQ-1327001` is named by no plan line (`source.md:31`; plan lines 19, 43, 46); no consumer of the label exists (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:30` applies only when the spec holds an `sc:issue:criteria` block; this spec has none). Optional: add `Covers: REQ-1327001` to tasks 1 to 3.
- N2: task 3 declares only "Depends on: Task 1" although it uses the task 2 body builder (plan lines 55, 57); `/sc:implement` ignores the field and runs in source order (`src/superclaude/skills/sc-implement-protocol/SKILL.md:100`, `:118`), so nothing fails.
- N3: task 2's "fails on the earlier rule" account omits the four-space case, which also flips today (plan line 46; `src/superclaude/pr_submit/reviewers.py:96`, `:97`). (The probe's further remark that plan line 43 names no layout for the inline-code case was dropped by the evidence validator: plan line 46 assigns the inline-code cases to the first-line layout.)
- N4: task 4's heading wording ("a heading line containing ...") and badge-line wording are looser than task 1's rule (plan lines 28, 70, 73).
- N5: task 4's guard test is the wrong file; the wording pin is in `tests/pr_submit/test_cosmos_protocol.py:218`, `:219` (plan line 74).
- N6: task 3 says "the Codex-authored thread" in the singular; the fixture has three (plan line 57).
- N7: the spec snapshot has numbered list lines and one garbled clause (`source.md:18`, `:24`, `:25`); the workflow gate checks the plan only.

## Coverage matrix

Pass 1 (labeled IDs, `ID_REGEX` outside fenced code): `REQ-1327001`, no match in the plan (`match_method: none`). Pass 2 (inferred, quote-pinned): 16 rows, 15 matched by containment (ratio 0.6 to 1.0), 1 unmatched. Matching script `scripts/coverage.py`; output `artifacts/coverage-matrix.json`. Known matcher limits: INF-004 is matched to task 1 although task 4 delivers it; INF-002 is matched to task 5 although the rule it states sits in the plan's Constraints.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Keep the signature `parse_codex_priority(body: Any) -> str \| None`, the return values and the package exports | source.md:13 | Task 1 (0.7273) |
| INF-002 | No shell or version-control tokens in this module | source.md:13 | Task 5 (0.6), see matcher limits |
| INF-003 | add regression tests (below) | source.md:14 | Task 2 (0.75) |
| INF-004 | describe the two accepted layouts | source.md:15 | Task 1 (1.0), delivered by Task 4 |
| INF-005 | the new wording must contain no shell or version-control command tokens; the P0-P3 mapping table stays unchanged | source.md:16 | Task 5 (0.8571) |
| INF-006 | Do not change `severity_router.py`, the severity mapping `_CODEX_HINTS`, the merge guard, or any other reviewer's grading. | source.md:18 | none (0.4167); covered by plan Constraints line 19 |
| INF-007 | Keep the whole-body checks: exactly one badge image in the body, `alt == url`, number in 0-3. | source.md:22 | Task 1 (1.0) |
| INF-008 | set those two lines aside | source.md:24 | Task 1 (1.0) |
| INF-009 | The first remaining non-blank line must start with the badge as its own construct | source.md:25 | Task 1 (1.0) |
| INF-010 | No unrestricted search of the body is added. | source.md:27 | Task 1 (0.75) |
| INF-011 | Quoted, inline-code, fenced and indented badges, and a badge only in later prose, return None | source.md:32 | Task 1 (0.8333) |
| INF-012 | The ordinary first-line layout is unchanged | source.md:33 | Task 1 (1.0) |
| INF-013 | `uv run pytest tests/pr_submit -q` passes in full; `uv run ruff check` (or `make lint`) passes on the changed files. | source.md:34 | Task 3 (0.7692) |
| INF-014 | Live layout (marker, blank line, heading, blank line, badge line) for P0, P1, P2 and P3 gives that priority | source.md:38 | Task 2 (1.0) |
| INF-015 | badge in a quoted line (first-line layout and security layout); badge in inline code; badge in a fenced block; 4-space indented badge; badge only in later prose; marker without heading; heading without marker. | source.md:39 | Task 2 (0.8824) |
| INF-016 | `codex_finding_comments` returns `codex_priority == "P1"` and `severity_hint == "high"`, and `list_review_threads` reports severity High for that thread. | source.md:41 | Task 3 (0.9) |

## Run notes and degraded components

- Tier decision (`artifacts/tier_decision.yaml`): Tier 2, rule 4 (three domains: code, tests, docs) and the table-wide pre-filter `coverage_degraded: parsed-sparse`; calibrated Tier 1 confidence 0.60 (below 0.85).
- Panel engine: the default `--t2-engine panel` was not used. The panel resolution pins native model ids (`claude-sonnet-5-5`, `claude-haiku-5-5`), while this workspace routes the model aliases through gateway tiers (`ANTHROPIC_DEFAULT_*_MODEL` name `claude-gw-tier1a`, `claude-gw-tier1b`, `claude-gw-tier2`), so the pinned models cannot be honored: rule D4, legacy rotation, `panel_fallback_reason: gateway-model-aliases`.
- Reviewers: executor class sonnet (this session runs on `claude-gw-tier1b`, the sonnet alias; recorded as `log-heuristic`) was removed from the pool, leaving opus-class (analyzer) and haiku-class (qa), N=2 (the floor). Calibrator class sonnet is disjoint from the reviewers but equals the executor class, so `calibrator_diversity: degraded`; `t2_model_class_diversity: degraded`; vendor diversity single (all Anthropic gateway aliases).
- Quantitative layer saturated at 1.0 for both reviewer cards (it does not separate them); base selection rested on the qualitative layer (28/30 against 26/30), the debate tiebreaker (variant 2, 5 points against 4) and the validated scoring record.
- Not done: no test or lint run (pre-execution review; nothing to run before the plan executes); the verification step of the review protocol does not apply to UC-1. Memory persistence: the tracked file `docs/memory/reflect/deviation-patterns-{slug}.md` was NOT written, because it would add an unrelated tracked change to this issue's branch (`memory_persist_failed: true`, deliberate); the ignored per-worktree `last-pass` file was written.
- Corrections made during the run: the Tier 1 card's finding F3 was withdrawn after the calibrator showed plan line 70 does name the quote, code and later-prose exclusions; the Tier 1 grade of the missing label was lowered from Blocking to Note by the debate.

## Recommendations

- Repair B1 first (plan task 3 body at line 57 and acceptance line 61), then M1, M2 and M3 (plan tasks 1, 2 and 4), then re-review the changed lines. Verify each repair with a Grep of the plan for the replaced wording and, after execution, with `uv run pytest tests/pr_submit -q`.
- Leave the Notes unless a repair pass touches the same lines.

## Findings block

```findings-v2
{"id":"B1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3 asserts that the other thread-report rows have priority P2, but the four Augment rows in the fixture have priority None, so the test and the plan's own pytest check cannot pass as written.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":57,"line_end":57,"quote":"while the other rows have `priority == \"P2\"` and `severity == \"Medium\"`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":62,"line_end":62}]}
{"id":"M1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 4 would write into the detection contract that the P1 colour is both unverified and observed; it should say P0 and P3 colours unverified, P1 orange and P2 yellow observed.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":70,"line_end":70,"quote":"(P0, P1 and P3 colours unverified; P1 orange and P2 yellow observed)"}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 compares the marker line exactly, with no carriage-return or trailing-space handling and no test for either; a live body with a stray space or CR would fall back to Medium, the bug being fixed.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":28,"line_end":28,"quote":"when the first non-blank line is exactly `<!-- codex-security-review-finding:v1 -->`"}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 does not say what happens when no line remains after the marker and heading are set aside; an implementation that indexes into the list would raise IndexError in both callers.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":28,"line_end":28,"quote":"the first remaining non-blank line must start with the badge as its own construct"}]}
{"id":"N1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"REQ-1327001 is named by no plan line; the behaviour is delivered and no consumer of the label was found.","refs":["REQ-1327001"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/source.md","line_start":31,"line_end":31}]}
{"id":"N2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 declares only Depends on Task 1 although it uses the Task 2 body builder; the executor ignores the field and runs in source order.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":55,"line_end":57}]}
{"id":"N3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2's fail-before account omits the four-space-indented first-line case, which also flips today.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":46,"line_end":46}]}
{"id":"N4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4's heading and badge-line wording is looser than Task 1's rule (a ### heading, up to three leading spaces).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":70,"line_end":70}]}
{"id":"N5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 names test_detection_contract.py as its guard; the wording pin is in test_cosmos_protocol.py.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":74,"line_end":74}]}
{"id":"N6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 says the Codex-authored thread in the singular; the fixture has three, and any one works.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/TASK-WF-remediationSourc-20261220-220637.md","line_start":57,"line_end":57}]}
{"id":"N7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The spec snapshot has numbered list lines and one garbled clause; the workflow gate checks the plan only.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-220637/source.md","line_start":24,"line_end":25}]}
```

reviewer_model_self_report: merged card of an opus-class and a haiku-class reviewer, assembled by the orchestrator (sonnet class, `claude-gw-tier1b`)
