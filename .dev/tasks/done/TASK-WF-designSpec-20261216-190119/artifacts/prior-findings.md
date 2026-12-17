# Reflect report (pre-execution): script-enforced same-blocker stop, issue 1414 (regenerated plan)

```yaml
contract_version: 1.9.0
status: partial                      # 3 citation(s) dropped or corrected by the evidence validator
mode: pre
tier_reached: 2
confidence_calibrated: 0.81          # mean of the three blind-calibrated reviewer cards (0.80, 0.74, 0.88); the Tier 1 card scored 0.87
citations_total: 243                  # 93 report citations + 150 inferred-requirement rows
citations_revalidated: 243
citations_dropped: 3
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Plan under review: `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md`. Driving spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md`. Run directory: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245`. Run time: 2026-12-16. This plan replaces `TASK-WF-designSpec-20261216-163856` (reviewed in `.dev/reflect/pre-TASK-WF-designSpec-20261216-163856-20261216165122/REPORT.md`: 3 Blocking, 10 Medium, 13 Note).

## Verdict

The plan covers the spec (all 5 requirement ids are on a `Covers:` line of a task) and carries all 13 fixes of the section "Revision 1" of the spec (all three reviewers checked this), but it should not be implemented as written: **2 Blocking, 4 Medium and 14 Note findings** (`finding_counts`: blocking 2, label_high 2, medium 4, note 14). The two Blocking findings are inside the new tasks, not the old defects: Task 7 states two opposite results for an older card whose findings block and grades disagree (D-01), and a loose answer to the owner question does not stop Task 6 (D-02). The four Medium findings are the missing floor of three stored cards in Task 2 (D-03), narrow-state wording that Task 11 demands but its own quoted text lacks (D-04), a retry-once assertion that already passes before the edit (D-05), and the fact that Task 3 cannot ask the owner inside `/sc:implement` (D-06).

Sufficiency: even with the fixes of D-01 and D-02 applied, D-06 shows that Task 3 still cannot be carried out inside `/sc:implement`, because the closed list of interrupts (`qa.md:276-288`) has no row for a question to the owner. The plan's own gate is performable only if the owner's answer is recorded before the run starts. The replacement of the agreed fix of D-01 (the invariant probe INV-003 showed the recorded-count rule is inert on the documented path) was made by the orchestrator and was not argued by the advocates.

## Run facts and degradations

- Tier 2. Rule 4 fired (S_domains 3); the table-wide pre-filter `coverage_degraded: parsed-sparse` (150 inferred rows against 5 parsed) forbade a Tier 1 stop whatever C was. T1 calibrated confidence 0.87, S_scope 14, S_dev_density 0.0903.
- Engine: `--t2-engine panel` (the default) was requested and the legacy rotation ran (`t2_engine_effective: legacy`). Reason (rule D4, gateway cell): the environment is a gateway (`ANTHROPIC_BASE_URL` is a local address and the three aliases are `claude-gw-*`). `superclaude review panel resolve --template @wonsol --env anthropic-only` returned two reviewers this time (the earlier review of this design recorded launch null), pinned to model ids that are not the gateway's alias ids; whether the gateway accepts them was not tested. Reviewers: sonnet-class (analyzer), haiku-class (qa), opus-class (refactorer), all `reflect-reviewer`; model ids are the alias values from the environment (`claude-gw-tier1b`, `claude-gw-tier2`, `claude-gw-tier1a`), identity requested-pinned, not observed.
- Diversity: `t2_model_class_diversity: full`, `t2_vendor_diversity: single` (warn only), `calibrator_diversity: degraded` (all three classes are reviewers; each card was calibrated by a class different from its own reviewer: opus for cards 1 and 2, sonnet for card 3).
- Executor class not resolved (`executor_class_resolved: false`): the session that wrote the plan ran on the sonnet-class alias, so the sonnet reviewer is not independent of the plan's author; the anti-self-confirmation guarantee is weaker than the protocol intends.
- Adversarial merge: `sc-adversarial-protocol` Mode A, depth standard, convergence 1.0 (29 of 29 points; the five structural points were not contested), base variant C chosen on the debate tiebreaker (C 0.8267 and B 0.8177 on the combined score, within 5%; C won 16.0 of 24.0 points). Invariant probe: 21 findings, 1 HIGH UNADDRESSED (INV-003) and 2 MEDIUM UNADDRESSED (INV-004, INV-007). INV-003 blocks convergence by the gate; depth standard has no Round 3, so the orchestrator checked its premise on disk, replaced the agreed fix in D-01 and recorded the item in `unaddressed_invariants` of the adversarial contract (status partial). INV-004 became moot with that replacement; INV-007 is D-06.
- Evidence validator: 93 report citations re-read, 3 unfounded or corrected (F-06 plan:52 corrected to plan:53, F-09 spec:160 replaced by spec:97 and spec:98, F-17 quoted clause re-attributed to the Round 2 fix text; each correction was applied to merged-output.md before the report was rendered; the Notes section of merged-output.md was not part of the validated set). The 150 inferred rows were checked by script (verbatim quote at the cited line): 0 dropped. The tree hash of the 25 input files was re-checked before synthesis: no drift.
- Nothing was run by the reviewers (no tests, no `make`); every finding comes from reading files. The orchestrator ran one read-only check (`pragmatic_helper.py --check`, exit 0).
- Memory: the tracked `docs/memory/reflect/deviation-patterns-*.md` file was not written (issue 1414 restricts the changed files); `memory_persist_failed: false`, `memory_deviation_patterns_skipped: issue file boundary`.

## Coverage (UC-1)

- Parsed requirements: 5 of 5 matched by exact id (REQ-1414001 on Tasks 5, 7, 9; REQ-1414002 on Tasks 1, 4, 5, 9; REQ-1414003 on Task 11; REQ-1414004 and REQ-1414005 on Task 14). `coverage_pct: 1.0`.
- Union (parsed + inferred): 155 rows, 141 matched, 14 with no single task by the lexical rule; `coverage_pct_union: 0.9097`, `S_dev_density: 0.0903`. A manual read of the 14 found each stated in a task body or the plan Constraints in other words (the debate's qa reviewer checked each too); none is a missing deliverable.
- Best-practice grade: 4 of 5 (two Blocking findings inside new tasks). No implementor-list check applied: `implementation_coverage_pct: null`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Allowed files only: `src/superclaude/skills/sc-workflow-protocol/**`, its `plugins/superclaude/skills/sc-workflow-protocol/**` twins, `src/superclaude/rules/prompts/document_review_loop_prompts.md` (+ twin), `tests/skills/test_workflow_remediation.py`, `.dev/tasks/`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:14 | matched Task 14 (containment 0.7) |
| INF-002 | `remediate.py` stays standard library only and never imports `findings.py` (it is installed alone under `~/.claude/skills/`; project rule on installed primitives). The link id pattern is copied and guarded by a drift test. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:15 | matched Task 6 (containment 0.636) |
| INF-003 | No change to `MAX_FIX_CYCLES = 3` (`remediate.py:41`), rows R1 to R9, the Medium pass, the regenerate rows, `place`, `mark`, `medium-ids`, `findings.py`, `findings_v2.py`, `ledger.py`, or `src/superclaude/commands/workflow.md` (outside the allowed files). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:16 | no single task (best Task 5, 0.5) |
| INF-004 | `route` prints exactly the same two-key JSON as today for every call | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:17 | matched Task 9 (containment 0.714) |
| INF-005 | Plugin twins are byte-identical today and are edited by hand (`make sync-dev` does not write `plugins/`); `.claude/` copies are never staged. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:18 | no single task (best Task 14, 0.5) |
| INF-006 | Automatic defect matching, a review ledger, a history-wide search, a new findings format, a configurable threshold, a change to `mark`, and counting the first review. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:20 | no single task (best Task 7, 0.353) |
| INF-007 | Signature after the change: `route(blocking, label_high, medium, *, first_review, fix_cycles=0, medium_pass_used=False, forced=None, owner_order=False, repeats=0)`. The only new input is `repeats`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:42 | matched Task 5 (containment 0.647) |
| INF-008 | `repeats` joins the existing non-negative-integer loop (`remediate.py:101-108`; a bool or a negative is refused with `ValueError`). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:44 | matched Task 5 (containment 0.786) |
| INF-009 | Two new `ValueError` checks beside `remediate.py:120-121`: `first_review` with `repeats` above 0 ("a first review has no repeat"); `repeats` above `blocking` ("a repeat is an open blocker: repeats <= blocking"). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:44 | matched Task 5 (containment 1.0) |
| INF-010 | There is no `fix_cycles < 2` check: the pure function does not encode the strict reading of D2-a. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:44 | matched Task 3 (containment 0.667) |
| INF-011 | `blocking` above 0 and `repeats` above 0 returns `("escalate", False)`. It is tried before R1, so it beats a forced route and `--owner-order` exactly as R1 does | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:45 | matched Task 5 (containment 0.857) |
| INF-012 | R1 to R9 keep their numbers and meaning. With `repeats=0` every answer is byte-identical to today's. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:46 | matched Task 9 (containment 0.667) |
| INF-013 | The docstring says "Rows R0 to R9, first match wins" and gets one sentence on `repeats`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:46 | matched Task 5 (containment 0.909) |
| INF-014 | One new argument: `--review <REPORT.md>`, default `None`, no `type`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:50 | matched Task 9 (containment 1.0) |
| INF-015 | `--package` and `--fix-cycles` stay required; every call form used today still parses. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:50 | matched Task 9 (containment 0.636) |
| INF-016 | Printed JSON is unchanged: `{"route": "escalate", "forced": false}` for R0 and today's output for everything else; no key is added | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:50 | matched Task 4 (containment 0.714) |
| INF-017 | apply the acceptance rule, which refuses with `E-REMEDIATE-ARGS: --review is only for the re-review of a placed surgical package` unless `_surgical_open(pkg)` holds (route `surgical`, no `reviewed_plan_sha256`). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:55 | matched Task 9 (containment 0.778) |
| INF-018 | `parent` is a directory when the call is in the narrow state, else `None`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:56 | matched Task 8 (containment 0.833) |
| INF-019 | If `parent` is not `None` and `--review` is absent: refuse with `E-REMEDIATE-ARGS: --review is required for the re-review of a second surgical package in a row`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:57 | matched Task 9 (containment 1.0) |
| INF-020 | If `parent` is not `None` and `--review` is given: read the review (V1), `pkg/artifacts/prior-findings.md` (V2) and, if it is a regular file, `parent/artifacts/prior-findings.md`; call `repeat_count(...)` (section 3.5); `repeats` is its first result. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:58 | matched Task 9 (containment 0.864) |
| INF-021 | Otherwise `repeats = 0` and nothing but V1 has run: the path is today's path byte for byte. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:59 | matched Task 9 (containment 0.9) |
| INF-022 | Call `route(..., repeats=repeats)`. A `ValueError` keeps its mapping to `E-REMEDIATE-CONTRACT` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:60 | matched Task 9 (containment 0.667) |
| INF-023 | Nothing in the flow writes a file (`test_cli_route_writes_nothing`, near `test_workflow_remediation.py:886`, is extended to a `--review` call). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:62 | no single task (best Task 9, 0.583) |
| INF-024 | `_surgical_open(dir)` is true when the package's `remediation_route` is `surgical` (strict reader `_read_contract_key`, `remediate.py:648`) and its contract has no `reviewed_plan_sha256` line | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:66 | matched Task 8 (containment 0.812) |
| INF-025 | `_narrow_state(tasks, pkg, blocking, cycles)` returns the parent directory when all four hold, else `None`: | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:66 | matched Task 8 (containment 1.0) |
| INF-026 | the parent, found from the head's `supersedes` (`_supersedes`) and `_ancestor_dir` (archive first, then to-do), exists and is `_surgical_open`; | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:69 | matched Task 8 (containment 0.909) |
| INF-027 | `cycles` is below `MAX_FIX_CYCLES` (written against the constant, not "equal 2"); | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:70 | matched Task 8 (containment 1.0) |
| INF-028 | `blocking` is at least 1. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:71 | matched Task 8 (containment 1.0) |
| INF-029 | `repeat_count(review_text, prior_text, cycles, parent_prior_text, *, blocking, review_label, prior_label)` returns `(repeats, ids)`: `repeats` is an int and `ids` lists the current finding ids that repeat, in report order. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:77 | matched Task 7 (containment 0.833) |
| INF-030 | It performs no file access and no clock read. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:77 | no single task (best Task 7, 0.4) |
| INF-031 | It raises `RemediateError` only for defects of the current report or the call (rules V3 to V13 below); a defect of an older report makes a target count 0 and never raises. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:77 | matched Task 7 (containment 0.75) |
| INF-032 | its grammar is `_LINK_RE` = `^([1-9][0-9]{0,2}):([A-Za-z0-9][A-Za-z0-9._-]{0,15})$`, where the id part is the pattern at `findings.py:51`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:79 | no single task (best Task 6, 0.562) |
| INF-033 | All refusals exit 1, print nothing on stdout and go through `RemediateError` (`remediate.py:68-71`); they run in the narrow state only, in this order, and the first failure wins. Outside the narrow state only V1 runs. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:83 | no single task (best Task 9, 0.455) |
| INF-034 | `--review` is a regular file, not a symlink | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:87 | matched Task 9 (containment 1.0) |
| INF-035 | `pkg/artifacts/prior-findings.md` is a regular file | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:88 | matched Task 9 (containment 1.0) |
| INF-036 | the two texts differ | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:89 | matched Task 6 (containment 1.0) |
| INF-037 | the current block is a closed findings-v1 block, and no line that opens a findings fence follows the last matched block or lacks a close (`_fence_problem`) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:90 | matched Task 6 (containment 0.786) |
| INF-038 | every line of the current block is a JSON object; no two finding lines share an `id` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:91 | matched Task 6 (containment 0.889) |
| INF-039 | `blocking` equals the number of `"blocking": true` finding lines | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:92 | matched Task 6 (containment 1.0) |
| INF-040 | each `repeat_of` matches `_LINK_RE` and its `n` equals `cycles` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:93 | matched Task 6 (containment 1.0) |
| INF-041 | `repeat_of` only on a `"blocking": true` finding line, never on a prior line | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:94 | matched Task 6 (containment 1.0) |
| INF-042 | no two lines carry the same link | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:95 | matched Task 6 (containment 1.0) |
| INF-043 | each prior line `open` or `regressed` naming `X` has exactly one finding line linking `X`, and each link `X` has such a prior line | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:96 | matched Task 7 (containment 1.0) |
| INF-044 | coverage: when the review before is structured, the current block has exactly one prior line for each blocking id of it, none extra, none duplicate; when it is not structured, each prior line id gets only the whole-token check and no duplicate prior line is allowed | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:97 | matched Task 7 (containment 0.833) |
| INF-045 | each link target `X` exists in the review before: a blocking finding id of its block (v1 or v2) when structured, else a whole-token match in its text; a target id that occurs on more than one line is not refused but counts 0 | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:98 | matched Task 7 (containment 1.0) |
| INF-046 | when the review before is structured, the target line has `"blocking": true` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:99 | matched Task 7 (containment 1.0) |
| INF-047 | `E-REMEDIATE-REPEAT` is the only new code; `E-REMEDIATE-SOURCE` and `E-REMEDIATE-ARGS` already exist | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:101 | matched Task 6 (containment 0.889) |
| INF-048 | head surgical, parent surgical, neither with a digest, cycles 2, blocking at least 1 | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:109 | matched Task 8 (containment 1.0) |
| INF-049 | cycles 3 (the cap), blocking at least 1 | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:114 | matched Task 4 (containment 0.833) |
| INF-050 | head route `medium` or `regenerate`, or a head that carries the digest, or a fresh package | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:118 | matched Task 8 (containment 0.875) |
| INF-051 | B is *structured* if it has a findings block whose lines are all JSON objects with unique finding ids (a findings-v2 block qualifies) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:126 | matched Task 7 (containment 0.833) |
| INF-052 | If B is unstructured no link can count and `repeats` is 0; the call is not refused. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:126 | matched Task 7 (containment 0.625) |
| INF-053 | T is the finding line with id `X` in B. It must be unique and blocking (V12, V13). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:128 | matched Task 7 (containment 0.8) |
| INF-054 | T must itself carry a link `n_T:Y` that matches `_LINK_RE`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:129 | no single task (best Task 6, 0.5) |
| INF-055 | B must hold a prior line `Y` with status `open` or `regressed`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:130 | matched Task 7 (containment 0.75) |
| INF-056 | Re-check T's own link against P, because review 2's links were checked only if `--review` was passed at review 2: `n_T` equals `cycles - 1` (the parent's derived count); P exists; if P is structured, `Y` is a unique blocking finding id in P; if P is unstructured, `Y` is a whole token in P's text. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:131 | matched Task 7 (containment 0.742) |
| INF-057 | If every step holds, L counts; its id goes to `ids`. If any step fails, L counts 0 and nothing is refused: the defect is in an older report that the current reviewer cannot change. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:132 | matched Task 7 (containment 0.611) |
| INF-058 | `repeats = len(ids)`. Because V6 makes `blocking` equal the number of blocking lines and V9 allows each target once, `repeats <= blocking` always holds. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:133 | matched Task 7 (containment 0.6) |
| INF-059 | Whole-token check: the id appears in the text with no `[A-Za-z0-9._-]` character on either side. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:135 | no single task (best Task 6, 0.417) |
| INF-060 | It is a typo guard only; it is never trusted for blocking status and never creates a counted target. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:135 | no single task (best Task 7, 0.444) |
| INF-061 | The helper counts the lines that open a findings fence in any form the shared reader accepts (`findings.py:52`: up to 3 spaces of indent, three or more backticks or tildes, info string `findings-v1` or `findings-v2`), compares that count with the number of `_FENCE_RE` matches, and also checks that no opening line follows the end of the last match. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:139 | matched Task 6 (containment 0.853) |
| INF-062 | A count mismatch refuses the current report. It is a local check; it does not import `findings.py`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:139 | matched Task 7 (containment 0.8) |
| INF-063 | Every edit below is made in the `src/` file and, by hand and byte for byte, in its `plugins/superclaude/...` twin. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:151 | matched Task 9 (containment 0.778) |
| INF-064 | above R1. The sentence "Rows are tried in order; the first match wins" stays. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:154 | matched Task 5 (containment 0.778) |
| INF-065 | Usage line (`:36`): append ` [--review <REPORT.md>]` after `[--forced none/surgical/regenerate]` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:155 | matched Task 9 (containment 0.727) |
| INF-066 | `--review <REPORT.md>` (the re-review under routing) is passed on every route call that routes the re-review of a placed surgical package. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:156 | matched Task 9 (containment 0.75) |
| INF-067 | `route` requires it for the second surgical package in a row, below the cap and with blockers open | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:156 | matched Task 10 (containment 0.778) |
| INF-068 | under "Later cycles" add "and `--review` names that card" | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:157 | matched Task 11 (containment 1.0) |
| INF-069 | `--review` is the same REPORT.md bytes that supplied this cycle's routing decision, because `place` saves it as the next package's `artifacts/prior-findings.md` and the next `route` checks its links against that copy. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:158 | matched Task 9 (containment 0.727) |
| INF-070 | The re-reviewer marks each such blocker with a `repeat_of` link (section 4); `route --review` checks the links and answers `escalate` (row R0), so the script applies this stop. A first review counts as neither of the two: the earliest stop is the routing of review 3. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:159 | matched Task 11 (containment 0.708) |
| INF-071 | the brief of every surgical re-review adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1" | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:160 | matched Task 13 (containment 0.737) |
| INF-072 | on an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:160 | matched Task 11 (containment 0.737) |
| INF-073 | On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:160 | matched Task 9 (containment 0.69) |
| INF-074 | Line 111: unchanged; it already says `route` prints `escalate` for "the same blocker returned twice", which becomes true | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:161 | matched Task 11 (containment 0.846) |
| INF-075 | Line 118: "Blockers still open after the 3rd fix cycle, or the same blocker returning twice (or on `escalate`)" becomes "On `escalate` (blockers still open after the 3rd fix cycle, row R1, or the same blocker open or regressed in two re-reviews in a row, row R0)". | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:162 | matched Task 11 (containment 0.895) |
| INF-076 | becomes "or `route` prints `escalate` (blocking findings still open after 3 fix cycles, or the same blocker returned twice)". This removes the reading that the same-blocker stop is a separate, run-applied condition. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:163 | matched Task 11 (containment 0.81) |
| INF-077 | The route call for the re-review of a placed surgical package also passes `--review <its REPORT.md>`: `route` checks the re-reviewer's `repeat_of` links and answers `escalate` when the same blocker is open or regressed in two re-reviews in a row. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:165 | matched Task 10 (containment 1.0) |
| INF-078 | It becomes "written by `mark` when blockers stay open after the last cycle or the same blocker repeats (row R0); absent otherwise". No key is added and the contract version stays 1.1. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:167 | matched Task 12 (containment 0.85) |
| INF-079 | One bullet under "### Findings block", placed after the prior-line bullet (`:62`) and before "The block restates the findings discussed above it and adds none." (`:63`) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:169 | matched Task 13 (containment 0.917) |
| INF-080 | Lines 50 and 62 and the "brief followed by instruction" adjacency are not touched | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:169 | no single task (best Task 13, 0.5) |
| INF-081 | add the pure-function tests first (section 7.1); they fail on today's `route` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:175 | matched Task 4 (containment 0.917) |
| INF-082 | the module docstring entry for `route` (`remediate.py:6`) gains "(reads `--review` and the package's prior-findings.md when given)" | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:178 | matched Task 9 (containment 1.0) |
| INF-083 | byte-for-byte copies of items 2 to 8 | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:183 | matched Task 8 (containment 0.6) |
| INF-084 | the remaining new tests and the updated pins (sections 7.2 to 7.4) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:184 | matched Task 6 (containment 0.667) |
| INF-085 | Run `uv run pytest tests/skills/test_workflow_remediation.py -q`; record it green. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:187 | matched Task 1 (containment 0.8) |
| INF-086 | Run `remediate.py route` (or the equivalent `_route(1, 0, 0, **_later(2))`) on the 2-cycle chain of section 4.4 and record today's answer `surgical`; this is the "old decision" half of the regression pair. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:187 | matched Task 4 (containment 0.708) |
| INF-087 | Pure function (items 1, 2): the new `route` tests fail before and pass after. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:188 | matched Task 4 (containment 0.7) |
| INF-088 | Helpers and `repeat_count` (item 3) with their unit tests (section 7.2). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:189 | matched Task 7 (containment 0.778) |
| INF-089 | CLI (item 4) with the CLI tests (section 7.3). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:190 | matched Task 6 (containment 0.857) |
| INF-090 | Text (items 5 to 8) with the text tests and the pin updates (section 7.4). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:191 | matched Task 6 (containment 0.6) |
| INF-091 | Twins (item 9): `uv run pytest tests/skills/test_workflow_remediation.py::test_remediate_script_plugin_twin_is_byte_equal tests/commands/test_workflow_command.py -q`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:192 | matched Task 14 (containment 0.714) |
| INF-092 | Gates: `make lint && make verify-sync && uv run pytest tests/skills -q`; then the read-only runs of the shared-prompt readers (section 8). `git add .dev/tasks` and nothing under `.claude/`; no commit, push or PR here. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:193 | matched Task 14 (containment 0.889) |
| INF-093 | `src/superclaude/commands/workflow.md` (`:95`, `:100`) is not edited | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:195 | matched Task 11 (containment 0.875) |
| INF-094 | `_ROWS` gains `row23a-R0-repeat-beats-forced-owner-order` (`_later(1, forced="surgical", owner_order=True, repeats=1)`) and `row23b-R0-repeat-at-the-cap` (`_later(3, repeats=1)`), both `("escalate", False)`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:203 | matched Task 4 (containment 0.95) |
| INF-095 | `test_route_without_repeats_answers_as_today`: every param of `_ROWS` and `_KEPT_FACTS` gives the same answer with an explicit `repeats=0`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:204 | matched Task 4 (containment 1.0) |
| INF-096 | `test_route_repeat_rejects_bad_values`: `-1`, `True`, `1.5` raise `ValueError`; `repeats=1` with `first_review=True` raises; `repeats=2` with `blocking=1` raises. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:205 | matched Task 4 (containment 1.0) |
| INF-097 | `test_repeat_count_consecutive_reviews_counts_one` (the worked example of 4.4 gives `(1, ["F2"])`) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:208 | matched Task 7 (containment 1.0) |
| INF-098 | `test_repeat_count_first_reopen_counts_zero` (review before is a first review: findings-v1, findings-v2 and block-less variants all give `(0, [])`) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:208 | matched Task 7 (containment 0.909) |
| INF-099 | `test_repeat_count_unchecked_review_2_link_counts_zero` (target's own link fails the re-check: names a non-blocker, an absent id, or `n` other than `cycles - 1`; counts 0, no refusal; with a block-less review 1 whose text holds the id it counts 1) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:208 | matched Task 7 (containment 0.957) |
| INF-100 | `test_repeat_link_to_an_ambiguous_target_counts_zero` (two `F2` lines in the review before; counts 0, no refusal) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:208 | matched Task 7 (containment 1.0) |
| INF-101 | `test_repeat_review_before_damaged_counts_zero_not_refused` (bad JSON line, unclosed block and duplicate ids in the review before). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:208 | matched Task 7 (containment 1.0) |
| INF-102 | One refusal test per rule, each asserting the code and message prefix of 3.6 and the order (a card that breaks two rules shows the earlier one) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:209 | matched Task 6 (containment 0.933) |
| INF-103 | V4 `test_repeat_review_needs_a_findings_v1_block` (no block, a v2 block, an unclosed block) and `test_repeat_review_unclosed_fence_after_a_closed_block_is_refused` (a closed block followed by an unclosed one, also a tilde fence indented 2 spaces) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:209 | matched Task 6 (containment 0.923) |
| INF-104 | V6 `test_repeat_blocking_count_must_match_the_card` (one below, one above) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:209 | no single task (best Task 2, 0.5) |
| INF-105 | V7 `test_repeat_link_malformed_value_is_refused` (`"F4"`, `17`, `""`, `"2:"`, `"0:F4"`, `"02:F4"`, a 17-character id, a list) and `test_repeat_link_that_skips_a_review_is_refused` (`"1:F1"` at 2 cycles, with the expected `n` in the message, even though `F1` exists in review 1) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:209 | matched Task 6 (containment 0.667) |
| INF-106 | V11 `test_repeat_prior_status_coverage_is_refused` (missing, extra, duplicate prior line, and the omitted-status escape) and `test_repeat_block_less_review_before_skips_coverage` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:209 | matched Task 7 (containment 0.909) |
| INF-107 | `test_cli_route_same_blocker_escalates_with_review`: chain loop start, surgical, surgical (cases of 4.4); `_route_cli(head, 1, "--review", card3, cycles=2)` prints `{"route": "escalate", "forced": false}`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:212 | matched Task 9 (containment 0.842) |
| INF-108 | after the change the call without `--review` is refused (`E-REMEDIATE-ARGS`) because the chain is in the narrow state. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:212 | matched Task 9 (containment 1.0) |
| INF-109 | `test_cli_route_review_without_repeat_answers_as_today`: same chain, card 3 with a new blocker and no link gives `surgical`; card 3 with no blocker gives the R7 answer. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:213 | matched Task 9 (containment 0.909) |
| INF-110 | `test_cli_route_review_refused_outside_a_surgical_re_review`: `--review` on a fresh package, a `regenerate` package, a `medium` package and a surgical package carrying `reviewed_plan_sha256` is `E-REMEDIATE-ARGS`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:214 | matched Task 9 (containment 0.75) |
| INF-111 | `test_cli_route_repeat_narrow_state_boundaries`: the cases a to i of 4.1, each as "required" (call without `--review` refused) or "not required" (same call prints today's JSON); case h builds fresh, Medium, surgical, surgical. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:215 | matched Task 9 (containment 0.842) |
| INF-112 | `test_cli_route_repeat_refusal_is_coded_not_a_traceback`: an unknown target gives `_refused(p, "E-REMEDIATE-REPEAT")`; a missing `prior-findings.md` gives `E-REMEDIATE-SOURCE`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:216 | matched Task 7 (containment 0.786) |
| INF-113 | `test_cli_route_repeat_at_the_cap_skips_link_checks`: cycles 3 with a card that would be refused still prints R1's `escalate` and nothing else. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:217 | matched Task 9 (containment 1.0) |
| INF-114 | `test_cli_route_repeat_writes_nothing`: extend the `_snapshot` check (`:875`, used by `test_cli_route_writes_nothing`) to a `--review` call. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:218 | matched Task 9 (containment 0.667) |
| INF-115 | `test_route_rows_cover_every_rule_row` (`:182-184`) adds `"R0"` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:222 | matched Task 4 (containment 0.6) |
| INF-116 | `test_remediation_ref_rows_match_route` (`:2610-2615`) expects `R0` to `R9` and 10 rows | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:222 | matched Task 5 (containment 0.625) |
| INF-117 | `test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count` (`:2574-2587`) adds the `[--review <REPORT.md>]` assertion | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:222 | matched Task 11 (containment 0.75) |
| INF-118 | `test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop` (`:2750-2759`) turns the `:2757` assertion into its negation plus the new sentence | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:222 | matched Task 11 (containment 0.8) |
| INF-119 | `test_remediation_ref_holds_the_stop_definition_once` (`:2762-2782`) takes the new line-120 wording at `:2768-2772` | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:222 | matched Task 11 (containment 0.8) |
| INF-120 | Unchanged: `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` (`:2788-2809`, line 111 stays) and `test_remediate_script_plugin_twin_is_byte_equal` (`:2910-2914`). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:222 | matched Task 11 (containment 0.6) |
| INF-121 | The design adds the keyword-only arguments `blocking`, `review_label` and `prior_label`, so that rules V3 to V13 run in one function in one fixed order and V6 (the `--blocking` equality) does not need a second parse. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:238 | no single task (best Task 6, 0.421) |
| INF-122 | it is treated as unstructured, only the whole-token typo check runs, and nothing counts. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:239 | matched Task 7 (containment 0.667) |
| INF-123 | The number of lines that open a findings fence (any form `findings.py:52` accepts) must equal the number of `_FENCE_RE` matches, and no opening may follow the last match. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:240 | matched Task 6 (containment 0.875) |
| INF-124 | The head is surgical and adds 1 (`_chain_cycles`, `remediate.py:801-802`), so the parent's count is the head's minus 1; the re-check uses it as the expected `n` of review 2's links. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:241 | no single task (best Task 7, 0.524) |
| INF-125 | The same predicate serves the acceptance rule and the narrow state, so the two cannot drift. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:242 | matched Task 9 (containment 0.625) |
| INF-126 | R1 decides, as today, so no review run is wasted on a refusal. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:243 | matched Task 9 (containment 0.714) |
| INF-127 | `--review` is not also required at 1 cycle | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:247 | matched Task 9 (containment 1.0) |
| INF-128 | The owner confirms this reading before implementation. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:249 | matched Task 3 (containment 1.0) |
| INF-129 | a `route` call in the narrow state without `--review` is refused instead of printing `surgical`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:250 | matched Task 9 (containment 0.778) |
| INF-130 | V6 refuses a call whose `--blocking` differs from the card's blocking rows, in the narrow state only. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:251 | matched Task 2 (containment 0.8) |
| INF-131 | a card that breaks a rule costs one reviewer retry; a second refusal ends the run as on `escalate`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:252 | matched Task 11 (containment 0.636) |
| INF-132 | Where it contradicts a sentence of the design above, this section wins. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:272 | matched Task 5 (containment 0.6) |
| INF-133 | each Medium finding is a defect the new plan must not repeat, and the text names the correction. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:272 | matched Task 7 (containment 0.667) |
| INF-134 | Run `make sync-dev` (it writes only the ignored `.claude/` development copies, which are never staged) before `make verify-sync`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:276 | matched Task 1 (containment 0.667) |
| INF-135 | Run `make sync-dev` once before the first edit as well and save its result under `./artifacts/`, so that a failure of its pragmatic-helper check (`Makefile:159-162`), a file this change does not touch, is not taken for a defect of this change. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:276 | matched Task 1 (containment 0.818) |
| INF-136 | The test covers only the params whose kwargs carry no `repeats`, and the acceptance of the task that adds row R0 states the same restriction. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:277 | matched Task 4 (containment 0.769) |
| INF-137 | The two new params also need a `(blocking, label_high, medium)` tuple with `blocking` of at least 1, because `repeats` above `blocking` raises the new `ValueError`. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:277 | matched Task 4 (containment 0.615) |
| INF-138 | The plan carries this as a gate placed before the first task that builds the counting: the executor puts the reading to the owner in chat, records the owner's own words in a file under `./artifacts/`, and the tasks that build the counting depend on that gate. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:278 | matched Task 3 (containment 0.619) |
| INF-139 | If the owner chooses the loose reading, the counting rules V10 to V13, section 4.2 and the narrow-state conditions are reworked before any code is written; the tests and row R0 of the pure function do not depend on the reading. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:278 | matched Task 3 (containment 0.87) |
| INF-140 | The plan records the answer `surgical` for one blocker at two fix cycles as a value in `./artifacts/t1-red.log`, by running the red tests with `-rA` or an explicit print. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:283 | matched Task 4 (containment 0.824) |
| INF-141 | The new stop sentences must carry the narrow-state condition (a surgical head and parent without the digest, below the cap, blockers open) and must not read as a stop for every chain; the sentence of `refs/remediation.md` line 111 stays unchanged, because `tests/skills/test_workflow_remediation.py` pins it whole (lines 2801-2809). | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:284 | matched Task 11 (containment 0.794) |
| INF-142 | V10 and V11 must refuse a prior line whose `status` is not `resolved`, `open` or `regressed`, with one test (`{"prior":"F1"}` and `"OPEN"`), because the shared checker refuses such lines (`findings.py:48`, `:302-313`) and `remediate.py` must not import it. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:285 | matched Task 7 (containment 0.913) |
| INF-143 | do not write that a findings-v2 review before always returns none. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:286 | matched Task 7 (containment 0.857) |
| INF-144 | compare the graded blocker count with the `"blocking": true` rows of at least three stored re-review cards (the files `artifacts/prior-findings.md` of packages under `.dev/tasks/`) and save the result under `./artifacts/`, in a step that comes before the task that builds rule V6. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:287 | matched Task 2 (containment 0.793) |
| INF-145 | The handoff task writes the gate logs and `./artifacts/pr-handoff.md` first and runs `git add .dev/tasks` after them; the staged list recorded in the note is taken after that last staging. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:288 | matched Task 14 (containment 0.952) |
| INF-146 | A target id that occurs on more than one line counts 0 only when the lines are finding lines; a prior line that shares an id with a finding line does not make the target count 0. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:289 | matched Task 7 (containment 1.0) |
| INF-147 | The plan states this and adds a test with a finding line and a prior line that share an id. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:289 | matched Task 7 (containment 0.667) |
| INF-148 | the plan adds one test with a blank line inside the block, for the current review and for the review before. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:290 | matched Task 6 (containment 0.778) |
| INF-149 | the target counts 0 and the current card is not refused; the plan states this and adds a test. | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:291 | matched Task 7 (containment 0.7) |
| INF-150 | a review 2 that keeps the prior id on its restated finding and a review 2 with a blank line in its block each give one repeat at review 3 (two tests) | .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md:295 | matched Task 7 (containment 1.0) |

Postscript: no inferred row was dropped by the validator.

## Deviations (Blocking and Medium)

The 6 Blocking and Medium rows of `adversarial/merged-output.md`, rendered below. Row numbers D-nn are the F-nn rows of that file.

### Deviation D-01: Task 7 asks for two results on one input.

- **Location:** Plan Task 7: plan:105 against plan:111
- **Mapped tasklist item:** Task 7
- **Spec section:** spec:291, spec:77, spec:98, spec:99 of `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md`
- **Evidence:** plan:105, plan:111; spec:77, spec:98, spec:99, spec:291; remediation.md:45; return-contract.md:24; remediate.py:986, remediate.py:1052-1101 (all re-read by the evidence validator on 2026-12-16)
- **Classification:** regression
- **Classification rationale:** grade Blocking (Decision), debate ref C-001, X-001, INV-003; classification read as plan against spec (UC-1 has no executed work): Regression = the plan text contradicts the spec or a code fact or makes a stated check unrunnable, Drift = the plan adds, drops or changes scope against the spec. Single source: the orchestrator's replacement rule after invariant probe INV-003, not argued by the advocates.
- **Default remediation:** state a rule that needs no new input: in V11 (an extra prior line), V12 and V13, an id that the older block marks `"blocking": false`, or that the block lacks but the older report's text holds as a whole token (the `_whole_token` helper of Task 6), makes the line count 0 and never refuses; only an id that occurs nowhere in the older report is refused (the typo case). Put that sentence into acceptance bullet 2 and write the test as a pair (an id absent from the report is refused; an id non-blocking in the block counts 0 with no refusal).

### Deviation D-02: a loose answer does not stop Task 6.

- **Location:** Plan Tasks 3 and 6: plan:50-55, plan:90, plan:99
- **Mapped tasklist item:** Task 3, Task 6
- **Spec section:** spec:278 of `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md`
- **Evidence:** plan:50, plan:54, plan:55, plan:90, plan:99; spec:278; /home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:44 (all re-read by the evidence validator on 2026-12-16)
- **Classification:** drift
- **Classification rationale:** grade Blocking (Decision), debate ref C-002, X-003; classification read as plan against spec (UC-1 has no executed work): Regression = the plan text contradicts the spec or a code fact or makes a stated check unrunnable, Drift = the plan adds, drops or changes scope against the spec.
- **Default remediation:** in Task 3 make the first acceptance bullet say that the file quotes the owner's words and carries the line `reading: strict`, and add "a loose answer, or no answer, is not acceptance: Task 3 stays open and the run stops here, and the counting rules are reworked in a new plan (the plan is frozen once the first task has started)"; add to Task 6's last bullet "and `./artifacts/owner-confirmation.md` says `reading: strict`".

### Deviation D-03: Task 2 has no floor of three cards.

- **Location:** Plan Task 2: plan:41-46, plan:99
- **Mapped tasklist item:** Task 2
- **Spec section:** spec:280, spec:287 of `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md`
- **Evidence:** plan:41, plan:43, plan:46, plan:99; spec:280, spec:287 (all re-read by the evidence validator on 2026-12-16)
- **Classification:** drift
- **Classification rationale:** grade Medium, debate ref C-004, X-002; classification read as plan against spec (UC-1 has no executed work): Regression = the plan text contradicts the spec or a code fact or makes a stated check unrunnable, Drift = the plan adds, drops or changes scope against the spec.
- **Default remediation:** add to Task 2's acceptance "at least three cards are listed, or the file states how many cards with a findings block exist and the executor stops with a decision request", and make Task 6's start bullet require one of the two.

### Deviation D-04: Task 11 contradicts its own condition.

- **Location:** Plan Task 11: plan:158, plan:163
- **Mapped tasklist item:** Task 11
- **Spec section:** spec:159, spec:284 of `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md`
- **Evidence:** plan:158, plan:163; spec:159, spec:284; remediation.md:66, remediation.md:120; test_workflow_remediation.py:2768-2772 (all re-read by the evidence validator on 2026-12-16)
- **Classification:** drift
- **Classification rationale:** grade Medium, debate ref C-006, X-005; classification read as plan against spec (UC-1 has no executed work): Regression = the plan text contradicts the spec or a code fact or makes a stated check unrunnable, Drift = the plan adds, drops or changes scope against the spec.
- **Default remediation:** give the new line-66 and line-120 wording with the condition added (a surgical package and a surgical parent without the digest, below the cap, blockers open) and update the pin text to the same wording.

### Deviation D-05: the retry-once part of `test_remediation_ref_same_blocker_stop_is_script_applied` passes before any edit.

- **Location:** Plan Task 11 test list: plan:158; spec:221
- **Mapped tasklist item:** Task 11
- **Spec section:** spec:221 of `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md`
- **Evidence:** plan:158; spec:221; remediation.md:101; test_workflow_remediation.py:2676-2686 (all re-read by the evidence validator on 2026-12-16)
- **Classification:** drift
- **Classification rationale:** grade Medium, debate ref C-007; classification read as plan against spec (UC-1 has no executed work): Regression = the plan text contradicts the spec or a code fact or makes a stated check unrunnable, Drift = the plan adds, drops or changes scope against the spec.
- **Default remediation:** assert text only the new bullet carries, for example "the refusal text appended" and "re-runs `route` once with no new review".

### Deviation D-06: Task 3 cannot run as written inside `/sc:implement`.

- **Location:** Plan Task 3: plan:50
- **Mapped tasklist item:** Task 3
- **Spec section:** n/a of `.dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/source.md`
- **Evidence:** plan:50, plan:53; qa.md:245, qa.md:247, qa.md:254, qa.md:280, qa.md:288 (all re-read by the evidence validator on 2026-12-16)
- **Classification:** drift
- **Classification rationale:** grade Medium, debate ref INV-007; classification read as plan against spec (UC-1 has no executed work): Regression = the plan text contradicts the spec or a code fact or makes a stated check unrunnable, Drift = the plan adds, drops or changes scope against the spec.
- **Default remediation:** obtain the owner's answer before the run starts (the plan-approval request that ends this review asks for it), record it in `./artifacts/owner-confirmation.md` with the owner's quoted words, and make Task 3 a check of that record (file present, quote present, `reading:` line) instead of a question.

## Deviations (Notes)

| # | Debate ref | Location | Finding | Fix |
|---|---|---|---|---|
| F-07 | C-003 | Plan Task 3: plan:54 | the loose-answer rework list names only Tasks 6, 7 and 8 (plan:54, from spec:278). The strict reading is also in Task 5's R0 table row (plan:76), Task 9 (plan:132), Task 10 (plan:148), Task 11 (spec:159 as adopted at plan:158) and Task 14's handoff statement (... | name those tasks in the loose branch. |
| F-08 | C-005 | Plan Task 11: plan:158 | "reword line 118 to 'On `escalate` (...)'" (plan:158) is ambiguous. The spec replaces only the opening clause (spec:162); line 118 also holds the `mark` command and one of the two occurrences of "a worker with no user applies the stop definition" that `test_re... | say "replace the opening clause only". |
| F-09 | C-008 | Plan Tasks 6 and 7: plan:92 | the whole-token boundary class `[A-Za-z0-9._-]` (spec:135) makes "B1." at the end of a sentence not a whole token, so a correct link can be refused by V11 or V12 when the id appears only in that form. One bounded occurrence suffices, and the rule comes from th... | add a test with an id followed by a period. |
| F-10 | C-009 | Plan acceptance lines: plan:83, plan:139, plan:158 | acceptance checks name existing tests and ref lines by number, and earlier tasks move those lines (Task 4 adds `_ROWS` params, Task 5 adds a table row). The general re-read rule (plan:22) covers the edits; naming the tests would make the checks stable. |  |
| F-11 | C-010 | Plan Task 14: plan:193, plan:199 | the acceptance says the staged list "was taken after the last staging" (plan:199) while one more `git add .dev/tasks` follows it (plan:193). The file set is the same; only the wording is off. |  |
| F-12 | C-011 | Plan Task 3: plan:50 | Task 3 says Tasks 4 and 5 "do not depend on the reading", yet "stop with a decision request" stops them as well in serial execution. Say they may run before the answer, or drop the sentence. |  |
| F-13 | C-012 | Plan Task 6: plan:92 | two helpers are both named `_card`: the script helper `_card(text)` and the test helper `_card(lines, fence="findings-v1")`. The names come from the design (spec:30, spec:199). Renaming the test helper (for example `_card_text`) avoids mix-ups. |  |
| F-14 | C-013 | Plan Tasks 4 and 9: plan:63, plan:132 | the log names `t1-red.log` and `t6-old-decision.log` use numbers that are not task numbers, and the red run says `uv run pytest -rA` with no file path or `-k` selector. |  |
| F-15 | C-014 | Plan Tasks 9 and 14: plan:139, plan:193 | the issue's REQ-1414001 command (`-k "repeat or same_blocker"`, spec:263) is never run; plan:139 only says the new tests carry those words and Task 14 runs the whole `tests/skills` folder, which includes them. |  |
| F-16 | C-015 | Plan Tasks 1 and 14: plan:30, plan:198 | Task 1 allows a `make sync-dev` failure ("recorded and not fixed", plan:30) while Task 14 requires exit 0 (plan:198), and its baseline covers one test file while Task 14 runs `make lint` and the whole `tests/skills`. The pragmatic-helper check passes today (`u... |  |
| F-17 | INV-008 | Plan Task 3 after the F-02 fix: plan:50, plan:53 | the F-02 fix must let the executor write the `reading:` line only as a mapping of the owner's quoted words and stop when those words do not decide strict or loose (an answer such as "yes, the first option"); read literally, the clause of the Round 2 fix text "... |  |
| F-18 | INV-012 | Spec V6 and the retry rule: spec:92, spec:160 | V6 refuses with `E-REMEDIATE-ARGS`, and the retry rule sends that code to the coordinator, who corrects its own `--blocking` and re-runs `route` without a new review (spec:160). When the current card's block lists fewer blockers than its prose, the corrected c... |  |
| F-19 | INV-014 | Plan Task 7: plan:105; spec:208 | V12's clause "a target id that occurs on more than one finding line counts 0" is unreachable for a structured review before, because "structured" requires unique finding ids (plan:105, spec:126). `test_repeat_link_to_an_ambiguous_target_counts_zero` (spec:208)... |  |
| F-20 | INV-017 | Plan Task 11 "Repeat links" bullet: plan:158 | the shared review prompt expects critical or major findings to be "deferred, demoted or withdrawn" (document_review_loop_prompts.md:46) and offers only the statuses resolved, open and regressed (document_review_loop_prompts.md:62). A reviewer who keeps a demot... |  |

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 243` = 0.00

## Recommendations

### Recommendation R-001: State the older-card rule without a new input, in Task 7 body and acceptance

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
- **Change:** In Task 7 (plan:105) and its acceptance bullet 2 (plan:111) say: an id that the older block marks non-blocking, or that the block lacks but the older report's text holds as a whole token, counts 0 and never refuses (V11 extra, V12, V13); only an id that occurs nowhere in the older report is refused. Write the test as a pair.
- **Verifier:** `uv run pytest tests/skills/test_workflow_remediation.py -q -k "repeat or same_blocker"` shows both tests of the pair and plan:105 and plan:111 no longer contradict each other.
- **Linked deviation(s):** D-01
- **Priority:** P0

### Recommendation R-002: Make a loose or missing owner answer leave Task 3 open and stop Task 6

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
- **Change:** In Task 3's acceptance require the quoted words and a `reading: strict` line, say a loose answer or no answer leaves Task 3 open (new plan, because the plan is frozen after the first task starts), and add the strict check to Task 6's last bullet (plan:99).
- **Verifier:** Read Tasks 3 and 6 after the edit: no acceptance bullet of Task 3 holds on a loose answer, and Task 6's start bullet names `reading: strict`.
- **Linked deviation(s):** D-02
- **Priority:** P0

### Recommendation R-003: Record the owner's answer before the run starts and make Task 3 a check of that record

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
- **Change:** Replace the chat question of Task 3 (plan:50) by a check of `./artifacts/owner-confirmation.md`, written before `/sc:implement` starts from the owner's own words (the plan-approval answer or a coordinator relay).
- **Verifier:** Task 3 no longer asks anything; `/sc:implement` can complete it from the file alone.
- **Linked deviation(s):** D-06
- **Priority:** P1

### Recommendation R-004: Add the floor of three cards to Task 2

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
- **Change:** Add to Task 2's acceptance (plan:43-46) that at least three cards are listed or the file states the shortfall and the executor stops; mirror it in Task 6's start bullet (plan:99).
- **Verifier:** Task 2's acceptance names the floor of three.
- **Linked deviation(s):** D-03
- **Priority:** P1

### Recommendation R-005: Give Task 11 the narrow-state wording it demands

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
- **Change:** Write the new line-66 and line-120 sentences with the narrow-state condition in Task 11 (plan:158) and update the pin text to match.
- **Verifier:** `uv run pytest tests/skills/test_workflow_remediation.py -q` passes with the updated pin and Task 11's acceptance holds on the quoted text.
- **Linked deviation(s):** D-04
- **Priority:** P1

### Recommendation R-006: Make the retry-once assertion fail before the edit

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
- **Change:** In Task 11's new test assert text that only the new Repeat links bullet carries (the refusal text appended; re-runs `route` once with no new review).
- **Verifier:** The new assertion fails on the unchanged ref and passes after Task 11.
- **Linked deviation(s):** D-05
- **Priority:** P1

### Recommendation R-007: Apply the fourteen Note fixes in one pass

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261216-175846/TASK-WF-designSpec-20261216-175846.md
- **Change:** Apply the fix of each of F-07 to F-20 (loose list, line-118 span, whole-token period test, test names, staging wording, serial stop sentence, `_card` name, log names, `-k` run, baseline wording, reading-line mapping, V6 retry, V12 ambiguity test, demoted prior blocker).
- **Verifier:** Re-read each cited plan line after the edit.
- **Linked deviation(s):** D-07 to D-20
- **Priority:** P2

## Artifacts

- Merged findings with provenance: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/adversarial/merged-output.md`; debate: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/adversarial/debate-transcript.md`; scoring: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/adversarial/base-selection.md`; probe: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/adversarial/invariant-probe.md`.
- Coverage: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/artifacts/coverage-matrix.yaml`, `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/artifacts/inferred-requirements.yaml`; tier decision: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/artifacts/tier_decision.yaml`; input snapshot: `.dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/artifacts/input-snapshot.yaml` (tree hash re-checked before synthesis: no drift).
