<!-- Provenance: produced by the adversarial merge -->
<!-- Base: Variant 2 -->
<!-- Non-base sources incorporated: Variant 1, invariant probe -->

<!-- Source: Refactor plan, Change 6 (merged header naming both source cards) -->
# Merged review card: FAIL

FAIL. 3 blocking findings, 0 Medium, 1 Note.

Source cards: `variant-2-original.md` (reviewer 2 card, the base) and `variant-1-original.md` (reviewer 1 card).

<!-- Source: Variant 2, header lines (reviewer 2); Change 6 -->
Reviewer 2 header lines, as written:

persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: Claude Fable 5.2

<!-- Source: Variant 1, header lines (reviewer 1); Change 6 -->
Reviewer 1 header lines, as written:

persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
model_observed: claude-fable-5-2 (served as claude-gw-tier1b[1m])

## What I checked

<!-- Source: Variant 2, section "What I checked" (reviewer 2); Change 6 -->
- Reviewer 2: Read the complete plan and source, compared the matrix with the source body, and inspected the split assertion, copy checks and three body-hash pins.
- Reviewer 2: Confirmed the guide's current wording. The first card's guide-line, working-tree scope-check and deferred-submission observations do not independently block this build.
- Reviewer 2: Ran nothing and changed nothing. Runtime results remain unverified because this is a read-only review before implementation.
<!-- Source: Variant 1, section "What I checked" (reviewer 1); Change 6 -->
- Reviewer 1: Repo wording and code-default searches, `source.md` in full, the fixture. Pins, task order and test commands only against the brief's quotes; no tests run.

## Findings

<!-- Source: Variant 2, finding F1 (base); Variant 1, finding F1; round2-variant-1.md and round2-variant-2.md accepted corrections; Change 1 -->
**F1 (Blocking, Missing): Task 2's two searches miss real statements of a cap of two.**

The owner asked to confirm every place. `src/superclaude/rules/core/ib_agent_core.md:552,611,886,906` cap correction loops or attempts at 2 (line 552: "Maximum 2 correction loops per batch"), and neither search pattern matches any of them. `tests/skills/fixtures/review_severity_cap_edits.yaml:395-428`, enforced by `tests/skills/test_review_severity_rule.py:289-293`, shows the earlier review-cap change lowered them to 2 from a higher number, and they were never raised to 3. So they are stale (class d) or unclear, and `source.md:47` ("No class (d) hit") is put in doubt. Also missed: `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:100` ("Cap at 2 refactor cycles") and the code default of 2 for `--max-fix-iterations` (`src/superclaude/cli/reflect/commands.py:302-305`, `src/superclaude/cli/reflect/config.py:297`). The required inventory can pass while incomplete, so the checks pass while the answer to the owner is unchecked.

<!-- Source: Variant 2, finding F1 fix; Variant 1, finding F1 fix (search words); round2-variant-2.md (every known miss is a required row); Change 1 -->
- Fix: Expand the searches and make every known miss a required row (the four rule-file lines, `remediation-handoff.md:100`, the code default of 2). Also search for correction loops/attempts, `CORRECTION_ATTEMPTS`, "after 2 attempts", "cap at 2", refactor cycles and max-fix-iterations; cross-check the fixture's `new:` rows that say 2. Ask the coordinator about `ib_agent_core.md`: `tests/skills/test_review_severity_rule.py:289-293` pins those rows, so editing the rule file alone should fail it.
<!-- Source: Invariant probe INV-002; Change 1 -->
- INV-002: Plan line 65 requires the rows to equal the hit lines of the two searches; rows from a code-setting check or the fixture cross-check are not such hit lines. Plan line 65 must allow rows that are not hit lines of the two searches.
<!-- Source: Invariant probe INV-004; Change 1 -->
- INV-004: Neither source card names "after two repairs" (release prep loop) or "after two failed fix rounds" (user guide), and the code hard-codes two repair attempts. Evidence: `src/superclaude/commands/release-prep.md:48`, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:90`, `docs/user-guide/commands.md:486` and `:868`, `src/superclaude/cli/pipeline/trailing_gate.py:457`.
<!-- Source: Invariant probe INV-008; Change 1 (threshold preservation) -->
- INV-008: Confirmed: the first search gives 65 lines in 31 files. The fixture's own line numbers are stale, so a cross-check must match by text.
<!-- Source: round2-variant-1.md and round2-variant-2.md, debate assumption A-001 (not a probe item); Change 1 -->
- A-001 (debate assumption, rejected by both advocates): More search words cannot show the list is complete. The answer to the owner must say it covers only what the recorded searches and checks found, and what they cannot see.

<!-- Source: Variant 2, finding F2 (base, grade kept); Variant 1, finding F2; Change 2 -->
**F2 (Blocking, Decision): Task 2 has no stop for a hit whose class is unclear.**

Task 2 gives history status to cases the source reserves for the coordinator's classification, so the worker would settle a decision reserved for the coordinator and editing can start without that decision. The plan pre-classes the three unclear groups as history at plan line 58, while `source.md:46` asks the coordinator to class them. A new unclear hit (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:87`) has no stop.

<!-- Source: Variant 2, finding F2 fix; Variant 1, fix wording; round2-variant-1.md and round2-variant-2.md, position X-001; Change 2 -->
- Fix: Stop on unclear cases and record the coordinator's classification before editing. Wait on the three named groups, and add "or whose class is unclear" to the stop at plan line 62.
<!-- Source: Invariant probe INV-001; Change 2 -->
- INV-001: `source.md:40` says a class (d) hit (a stale statement) outside the planned changes is added to the work; the plan stops on every such hit, has no written way to add the work or resume, and its checks at plan lines 67, 151 and 156 demand exactly the 11 instruction files and 13 changed paths. The plan must say how a ruled class (d) hit enters the work and how the build resumes, and the 13-path check must allow for it.
<!-- Source: Invariant probe INV-003; Change 2 -->
- INV-003: Plan line 54 has a fifth choice, "not a cap statement", which the stop must cover.
<!-- Source: Invariant probe INV-006; Change 2 -->
- INV-006: The list is finished before the stop, an unclear row is marked as waiting, the ruling is written down before Task 3, and plan line 58 no longer pre-fills the three doubtful groups as history.

<!-- Source: Variant 2, finding F3 (base); round2-variant-1.md response 1; Change 3 -->
**F3 (Blocking, Missing): The plan omits the required approval line before any source file changes.**

The plan requires the coordinator's word before the commit but omits the separately required approval line. `source.md:49` forbids source changes before the coordinator's approval line; the plan gates only the commit (plan lines 25 and 148). Recording the wording choice does not establish approval of the revised plan.

<!-- Source: Variant 2, finding F3 fix; Change 3 -->
- Fix: Add an explicit pre-edit approval check.
<!-- Source: Invariant probe INV-005; Change 3 -->
- INV-005: A complete approval check also says where the approval line is recorded, which plan revision it covers, and that it is renewed when a Task 2 stop changes the plan.

<!-- Source: Variant 2, finding F4 (base); Change 4 -->
**F4 (Note): The later pull request text about the user guide paragraph at line 1099 is not carried.**

Neither the matrix nor the plan carries the requirement that the later pull request text says the user guide paragraph is at line 1099 and already says 3 (`source.md:50`). This is an uncovered requirement-bearing sentence, but submission is expressly outside this build; it does not block the wording changes.

<!-- Source: Variant 2, finding F4 fix; Change 4 -->
- Fix: Preserve it in the submission handoff.
<!-- Source: Invariant probe INV-007; Change 4 -->
- INV-007: No plan task or artifact carries the text to the submit step, and `source.md:50` also requires the line "Refs IronbellyOrg/IronClaude#1413" in the pull request.

## Findings block

<!-- Source: Refactor plan, "Block text (Change 5)", copied byte for byte; Change 5 -->
```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 2's two searches miss real statements of a cap of two (four lines of rules/core/ib_agent_core.md, remediation-handoff.md:100, the default of 2 for --max-fix-iterations), so its checks pass while the answer to the owner is unchecked.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-220944/TASK-WF-issueSummaryR2-20261226-220944.md","line_start":51,"line_end":52},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-220944/source.md","line_start":40,"line_end":40},{"role":"source","path":"src/superclaude/rules/core/ib_agent_core.md","line_start":552,"line_end":552,"quote":"Maximum 2 correction loops per batch"},{"role":"source","path":"src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md","line_start":100,"line_end":100,"quote":"Cap at 2 refactor cycles"},{"role":"source","path":"src/superclaude/cli/reflect/commands.py","line_start":302,"line_end":305},{"role":"test","path":"tests/skills/fixtures/review_severity_cap_edits.yaml","line_start":395,"line_end":428}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 2 gives history status to cases the source reserves for the coordinator's classification and has no stop for a hit whose class is unclear, so editing can start without that decision.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-220944/TASK-WF-issueSummaryR2-20261226-220944.md","line_start":54,"line_end":62},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-220944/source.md","line_start":40,"line_end":46}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The plan requires the coordinator's word before the commit but omits the separately required approval line before any source file changes.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-220944/TASK-WF-issueSummaryR2-20261226-220944.md","line_start":25,"line_end":25},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-220944/source.md","line_start":49,"line_end":49}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Neither the matrix nor the plan carries the requirement that the later pull request text says the user guide paragraph is at line 1099 and already says 3.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-220944/source.md","line_start":50,"line_end":50}]}
```

<!-- Source: Variant 2, self-report line (reviewer 2); Change 6 -->
Reviewer 2:

reviewer_model_self_report: Claude Fable 5.2

<!-- Source: Variant 1, self-report line (reviewer 1); Change 6 -->
Reviewer 1:

reviewer_model_self_report: claude-fable-5-2 (served as claude-gw-tier1b[1m])
