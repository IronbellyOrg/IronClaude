# Diff Analysis: Reviewer-Card Comparison (issue 916 second part, tiers plan audit)

## Metadata
- Generated: 2026-12-01T07:10:59Z
- Mode: A (--compare), depth standard, focus: correctness, coverage, deviation-classification
- Variants compared: 3
  - Variant 1 = reviewer-1-card.md (sonnet class, analyzer; self-reported confidence not delivered (card truncated), calibrated 0.60)
  - Variant 2 = reviewer-2-card.md (haiku class, qa; self 0.96, calibrated 0.73)
  - Variant 3 = reviewer-3-card.md (opus class, refactorer; self 0.70, calibrated 0.82)
- Per-finding calibrated confidence (from artifacts/calibration.yaml; the debate is weighted by these, not by the cards' own figures): V1 {F1 0.70, F2 0.60, F3 0.50, F4 0.60, F5 0.65, F6 0.35}; V2 {F1 0.45, F2 0.30, F3 0.90}; V3 {F1 0.85, F2 0.75, F3 0.65, F4 0.60, F5 0.80, F6 0.80, F7 0.75, F8 0.65, F9 0.65}
- Calibrator grade disagreements (calibration.yaml): V1 F2 Medium but the narrowing is the plan's (plan line 21), not the spec's; V1 F3 consumer-unknown tag misapplied; V1 F4 Note at most; V1 F6 Note; V2 F1 Medium (close call); V2 F2 Medium; V2 missed the line-50 grep gap; V3 none.
- Grade rule applied in this run: Blocking only when (Decision) correcting the text would change a named decision, required behaviour, outcome, acceptance check or quoted number the plan rests on, or its stated reason is false; or (Missing) a required deliverable, behaviour or step named by the spec or acceptance criteria is absent in substance; or (Safety). Medium: real weakness in substance that nothing named rests on. Note: form only.
- Plan under review: `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md`; spec: `source.md` in the same folder; coverage matrix: `.dev/reflect/pre-tiersScope-20261201065454/artifacts/coverage-matrix.md` (extended after reviewer 2 reported: INF-018 partial, INF-019 covered).
- Live-file checks made by the orchestrator for this analysis (2026-12-01, Read/Grep): `docs/reference/model-aliases.md` lines 3, 17, 23, 33, 39, 45, 50, 194; `tests/skills/test_model_alias_policy.py` lines 22-28, 122-135, 185-201, 323-330; `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:58-68`; `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187-189` (no name of the 12 occurs anywhere in retry.md); `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68, 95, 114`, `templates/final-report.md:77-79`, `src/superclaude/commands/cleanup-audit.md:46, 56`; `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414`; `tests/agents/test_tavily_tool_parity.py:51`; `.dev/issues/916/sweep-callers.sh:1-9`; frontmatter of all 22 `plugins/superclaude/agents/*.md`; `model:` lines of all `src/superclaude/agents/*.md`; `src/superclaude/agents/README.md` (exists, no frontmatter); the plan text (no sentence about behaviour, ccsession or tier workspaces).
- Total differences found: 33
- Categories: structural (4), content (13), contradictions (3), unique (10), shared assumptions (3 promoted; 3 STATED documented, not counted)
- Signal-term matching for taxonomy tagging is by meaning, not by substring.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Verdict line | none (no verdict line; card saved from a truncated message) | "Verdict: FAIL. Two required instructions are missing from the plan." | none (verdict implied by F1 Blocking) | Low |
| S-002 | Finding granularity | 6 findings (1 Blocking, 2 Medium, 3 Note) | 3 findings (2 Blocking, 1 Note) | 9 findings (1 Blocking, 5 Medium, 3 Note) | Medium |
| S-003 | Per-finding fields | Bullets; claim, evidence, fix, confidence; no "affected action" | Evidence / What changes if corrected / Confidence sub-fields | Grade, "Affected action" (F1 only), Evidence, Fix, Confidence | Low |
| S-004 | Card completeness | "Checked, no defect" truncated after "12 + 21"; self-assessed confidence "Not delivered" | Complete; states no commands or tests were run | Complete (F1 to F6 from first message, F7 onward from resent tail); long "Checked, no defect" section | Medium |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Task 8 acceptance grep (plan line 107) cannot match `docs/reference/model-aliases.md:50` ("waiting for issue #932") | F1 Blocking (Decision), "borderline Medium" because the task text names line 50; fix: add `waiting for` to the pattern; cites source.md:18 | Not raised (calibrator: missed) | F1 Blocking (Decision), affected action the Task 8 acceptance check; fix `wait(s|ing)? for \[?issue #?932`; cites plan:107, docs:50, source.md:18 | High |
| C-002 | Plugin-parity test drops the spec's "(README excluded)" (source.md:16 vs plan line 91) | Not raised | F1 Blocking (Decision): required test-behaviour mismatch; no plugin README exists today | F7 Note: no plugin README today, and a future one would compare "no model line" with the source README's "no model line", so the outcome is the same | High |
| C-003 | Task 1 omits the spec's "read these, re-check them" for `refs/retry.md` lines 187 and 189 (source.md:17 vs plan line 28) | Not raised | F2 Blocking (Missing): required re-check has no task; the 12-name sweep does not ensure the adviser calls are inspected; coverage matrix line 18 marks the inventory covered | F8 Note: those lines are for `implement-retry-adviser`, not one of the 12, so nothing changes; adding the plugin skills/commands folders to the sweep only finds more | High |
| C-004 | Text outside the plan's edit scope that becomes stale (plan line 21 narrows the spec's `src/superclaude/` to `src/superclaude/agents/`) | F2 Medium: `sc-issue-protocol/refs/tiers.md:68` says only issue workers and judges pin a picker ID; says the plan and the spec both exclude `tiers.md` | Not raised as a plan defect (F3 is about the matrix record only) | F3 Medium: three cleanup-audit texts still say "(Sonnet)" (`sc-cleanup-audit-protocol/SKILL.md:68, :95`, `commands/cleanup-audit.md:46`); the doc guard at `test_model_alias_policy.py:323-330` checks only "Haiku"; the plan's narrower scope stops the fix | Medium |
| C-005 | Behaviour outside a ccsession tier workspace after the move | F3 Medium (consumer-unknown): the plan "carries over 'behaviour does not change'"; plugin users most exposed; `workflow-reviser` fails closed; spec decided this (D13), not a plan deviation | Not raised | F4 Medium (consumer-unknown): about the spec's premise (source.md:7), not a plan-spec gap; outside a tier workspace `sonnet` keeps Claude Code's default (docs:17), a pinned agent stops (test comment :26-28); exact failure for the 12 UNVERIFIED; fix: decide whether docs state the limit | Medium |
| C-006 | Other sentences of `docs/reference/model-aliases.md` that become false (lines 39, 45) | Not raised | Not raised | F2 Medium (follow-up): line 39 "cleanup-audit pin ... guards remain unchanged" becomes false after Task 3; line 45 "No production model field changes here" reads stale; Task 8 points only at 3, 33, 50, 194 | Medium |
| C-007 | Developer guide states the policy test allows only aliases in agent files | Not raised | Not raised | F5 Medium (follow-up): `SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414` already stale since PR 935; 12 more agents contradict it; outside both edit lists | Low |
| C-008 | New parity test has no non-empty guard | Not raised | Not raised | F6 Medium: plan line 91 "hard-codes no count" but asks for no `assert files`; a moved plugin folder makes the test pass on zero files; repo pattern `tests/agents/test_tavily_tool_parity.py:51` | Medium |
| C-009 | Task 7 insert point "(line 186)" | F4 Note: line 186 is the function's start; the new test goes after line 198 | Not raised | Checked: "the plan's line numbers are right: test lines 325 and 186" | Low |
| C-010 | Spec's stale "150" not flagged to the executor | F5 Note: the plan uses 194 correctly but never says the spec's 150 is stale | Checked: plan correctly uses 194 | Checked: plan rightly replaced 150 with 194 | Low |
| C-011 | Task 6 says "some end with a `tools:` list or other keys" | F6 Note: none of the 20 plugin copies has `tools:`, `effort:` or `permissionMode:`; each closes at line 5 or 6; instruction harmless | Not raised | Checked: all plugin files start with `---`, plain line endings | Low |
| C-012 | Coverage matrix has no row for the spec's edit-location constraint (source.md:25) | Not raised | F3 Note: the plan preserves the restriction; the omission affects only the record | Not raised | Low |
| C-013 | Task 1 writes a new sweep script instead of reusing part 1's | Not raised | Not raised | F9 Note (reuse): `.dev/issues/916/sweep-callers.sh:2-5` already runs a per-name sweep over skills and commands | Low |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Does the spec let the executor edit `src/superclaude/` outside `agents/`? | F2: "Plan Constraints (plan line 21) and the spec (source.md:25) limit edits to the listed paths, and `tiers.md` is not among them" | F3: the plan "does preserve this restriction" (cites source.md:25 and plan:21) | F3: "The plan allows edits under `src/superclaude/agents/` only. The spec allows all of `src/superclaude/`" | Medium |
| X-002 | Does the plan itself state "behaviour does not change"? | F3: "the plan carries over 'behaviour does not change'" | Not addressed | F4: "about the spec's premise, not a gap between the plan and the spec" | Medium |
| X-003 | Is the plan's "(line 186)" for Task 7 an error? | F4: Note, line 186 is the function's start, not the insert point | Not addressed | Checked section: line 186 is right | Low |

Orchestrator live-file notes (facts, not verdicts): source.md:25 reads "Edit `src/superclaude/`, `plugins/superclaude/agents/`, the one test file, `docs/reference/model-aliases.md` and `.dev/issues/916/` only." The plan has no sentence containing "behaviour", "ccsession", "tier workspace" or "E-TIER" (Grep, no match); the "behaviour does not change" sentence is at source.md:7. `test_every_agent_has_an_explicit_model_outcome` is defined at `test_model_alias_policy.py:186`, its body ends at line 198 and the next test starts at line 201; plan line 91 reads "directly after `test_every_agent_has_an_explicit_model_outcome` (line 186)".

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 1 | F2: `sc-issue-protocol/refs/tiers.md:68` becomes stale after Tasks 2 to 5 | Medium |
| U-002 | 1 | F6: checked the frontmatter of all 20 Task 6 plugin copies (no `tools:`, `effort:`, `permissionMode:`) | Low |
| U-003 | 1 | F5: the spec's line "150" is stale and the plan does not say so | Low |
| U-004 | 2 | F3: the coverage matrix had no row for the edit-location constraint (since added as INF-019) | Low |
| U-005 | 3 | F2: `docs/reference/model-aliases.md:39` and `:45` become false or stale, outside Task 8's reading list | Medium |
| U-006 | 3 | F3: cleanup-audit "(Sonnet)" texts and the doc guard that checks only "Haiku" (`test_model_alias_policy.py:323-330`) | Medium |
| U-007 | 3 | F5: developer guide line 414 contradicts the policy | Medium |
| U-008 | 3 | F6: missing non-empty guard in the new test, with the repo's own pattern (`test_tavily_tool_parity.py:51`) | Medium |
| U-009 | 3 | F9: reuse `.dev/issues/916/sweep-callers.sh` | Low |
| U-010 | 3 | Checked section: `pm-agent` allow-list matches by text, `test_tier_ids_appear_only_in_allowed_paths` scans `src/` only, no pinned hash, `make verify-sync` ignores plugin copies, every plugin file has a same-named source | Medium |

## Shared Assumptions

Agreement points scanned: all three cards (a) accept the 12 `model: sonnet` sources and the 22-file plugin folder as exact; (b) accept Task 1's per-name sweep with a proximity filter ("hits that sit within a few lines of a per-call `model` value") as the right method, apart from V2's retry.md point; (c) treat stale text outside the spec's named sentences as non-blocking; (d) accept Tasks 2 to 5 and the Task 3 assertion change; (e) do not run any command or test.

| A-NNN | Assumption | Source Agreement | Impact | Status | Classification |
|-------|-----------|------------------|--------|--------|----------------|
| A-001 | An acceptance check that passes while the required edit is missing (it cannot see the failure it exists to catch) is a Decision defect even when the task text names the line to edit | V1 and V3 grade the line-50 gap Blocking; V1 calls it borderline | High | Promoted | UNSTATED |
| A-002 | Task 1's sweep scope (`src/superclaude/skills` and others) includes `sc-implement-protocol/refs/retry.md`, so a no-hit for the 12 names there is the substance of the spec's "re-check" of lines 187 and 189 | V2 says the sweep "does not ensure" the adviser calls are inspected; V3 says nothing changes; neither states whether the sweep covers the file | Medium | Promoted | UNSTATED |
| A-003 | The proximity heuristic "within a few lines of a per-call `model` value" finds every caller that passes a per-call model to one of the 12 (a model passed as a computed value or set several lines away would be missed) | All three accept Task 1's method; no card tested it | Medium | Promoted | UNSTATED |
| (not promoted) | Every plugin file has a same-named source and the source README has no model line | V3 checked section and F7 | - | Documented | STATED (V3) |
| (not promoted) | Nothing named rests on doc sentences outside the spec's list | V1 F2 "Nothing named rests on it"; V3 F2 "nothing named depends on these two lines" | - | Documented | STATED (V1, V3) |
| (not promoted) | Inside a tier workspace the proxy serves tier 1b to an agent request for any role (PR 983) | Spec source.md:7; docs:23 | - | Documented | STATED (spec, docs) |

## Taxonomy Tags (AD-5)

| Point | Signals found | Level |
|-------|---------------|-------|
| S-001 | wording, presentation | L1 |
| S-002 | organization | L2 |
| S-003 | formatting | L1 |
| S-004 | organization | L2 |
| C-001 | guard, validation rule (acceptance grep) | L3 |
| C-002 | boundary, guard (README edge of the comparison) | L3 |
| C-003 | component, dependency (caller re-check) | L2 |
| C-004 | organization, component (edit scope) | L2 |
| C-005 | boundary (tier-workspace boundary), guard (E-TIER-UNAVAILABLE) | L3 |
| C-006 | wording | L1 |
| C-007 | wording | L1 |
| C-008 | guard, boundary (empty collection) | L3 |
| C-009 | wording | L1 |
| C-010 | wording | L1 |
| C-011 | wording | L1 |
| C-012 | organization | L2 |
| C-013 | component, module (reuse) | L2 |
| X-001 | organization (scope) | L2 |
| X-002 | none (default) | L2 |
| X-003 | wording | L1 |
| A-001 | guard, validation rule | L3 |
| A-002 | boundary | L3 |
| A-003 | boundary, guard | L3 |

Coverage: L1 = 8, L2 = 8, L3 = 7. Every level has points, so the taxonomy gate needs no forced round.

## Summary
- Total structural differences: 4
- Total content differences: 13
- Total contradictions: 3
- Total unique contributions: 10
- Total shared assumptions surfaced: 6 (UNSTATED: 3, STATED: 3, CONTRADICTED: 0)
- total_diff_points for convergence (S + C + X + A) = 4 + 13 + 3 + 3 = 23
- Highest-severity items: C-001, C-002, C-003
- Similarity check: differences far exceed 10% of comparable items; the debate is not skipped.
