# Diff Analysis: reviewer-card Comparison (reflect Tier 2, UC-1 plan review)

## Metadata
- Generated: 2026-12-22T20:20:00Z
- Variants compared: 2 (Variant A = variant-1-original.md, reviewer 1, analyzer, haiku class; Variant B = variant-2-original.md, reviewer 2, qa, opus class)
- Total differences found: 22 debate points (S 4, C 11, X 4, A 3) plus 6 unique contributions (U)
- Categories: structural (4), content (11), contradictions (4), unique (6), shared assumptions (3 promoted)
- Subject of both variants: a plan (17 tasks) against its design spec `.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md`; both variants graded the same 12 Tier 1 findings (F1 to F12) and added their own findings.
- Path aliases used by Variant A inside its card: PLAN = the plan file, SRC = source.md, REQ = `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md`.

## Structural Differences

| # | Area | Variant A | Variant B | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Finding count and ID scheme | 11 findings R1-1..R1-11 | 12 findings R2-1..R2-12 | Low |
| S-002 | Grade mix | all 11 findings graded Blocking (7 Missing, 4 Decision) and none Medium or Note | 8 Blocking (4 Missing, 4 Decision) and 4 Medium | Medium |
| S-003 | Top-level sections | persona, model, self-report, findings, t1_findings_verdicts, coverage_audit | same plus `notes_from_reviewer` | Low |
| S-004 | Identity record | self-report "OpenAI ChatGPT", disagrees with the pin claude-gw-tier2 | self-report claude-gw-tier1a, agrees with the pin | Low |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Task 1 limit scope (R1-2 / R2-1) | Blocking(Missing); separates summary caps from guard limits; asks recorded values or an insufficient-samples stop | Blocking(Missing); names summary caps, E2 margin, E3 limit, E5 budget; asks script to derive all and Task 2 to copy them | Low |
| C-002 | Task order: Tasks 9-10 before Tasks 11-13 (R1-3 / R2-2) | Blocking(Decision); move producer changes (11-13) before guard (9-10), make guard depend on them | Blocking(Decision); move Tasks 9-10 after 13 (renumber), or make Task 9 depend on Task 13 | Medium |
| C-003 | Task 15 plugin mirror that does not exist (R1-5 / R2-3) | Blocking(Decision); drop the mirror edit and the unconditional two-copy check | Blocking(Decision); change to "where one is tracked (none is today)" and drop the byte-identical clause | Low |
| C-004 | git skill `refs/commit.md` and `SKILL.md` sentence (R1-6 / R2-4) | Blocking(Missing); add to Task 9 with mirrors and wording checks | Blocking(Missing); add to Task 9 or 10 with mirrors and a wording test | Low |
| C-005 | Backup-ownership handoff (R1-4 / R2-5) | Blocking(Missing); add worker-handoff and coordinator-follow-up changes with checks for four backup states | Blocking(Missing); same, plus an `unavailable` reader rule and wording tests | Low |
| C-006 | `saved-paths.txt` lists spool members (R1-7 / R2-6) | Blocking(Missing); extend the 250-file test; admits existing code appears to populate the listing | Blocking(Missing); add an acceptance line; stop and report if it does not | Medium |
| C-007 | Per-slice `make test`/`make lint` gate (R1-8 / R2-7) | Blocking(Missing); map tasks to slices, require three checks per slice; no one-commit-per-task rule | Blocking(Decision); add the two checks to the per-task rule at plan line 19 | Medium |
| C-008 | Task 3 "no tab-free CR" (R1-9 / R2-8) | Blocking(Decision); replace with exact CR rule, add CRLF and lone-CR tests | Blocking(Decision); same fix | Low |
| C-009 | Retry-path test: 20,000-line attempt diff (R1-10 / R2-10) | Blocking(Missing) | Medium | Medium |
| C-010 | `check --limits <file>` option (R1-11) | Blocking(Missing) in its own finding | Verdict on T1 F7: Medium; no own finding | Medium |
| C-011 | Verdicts on the Tier 1 findings | F4 Note; F7 Blocking(Missing); F8 disagree/Note; F9 Blocking(Missing); F11 disagree/Note; F12 disagree/Note | F4 Note; F7 Medium; F8 Note; F9 Blocking(Decision); F11 Medium; F12 Medium | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Does the Task 15 range check risk refusing this branch's own history (F11, R2-9)? | "Neither the supplied evidence nor this read-only review establishes the future calibrated limits ... Refusal of this branch remains unverified" (Note) | "may be impossible to meet ... Rule E1 and rule E3 can therefore refuse commits that are already on the branch" (Medium, inferred) | Medium |
| X-002 | Is the policy lookup order a defect (F12, R2-12)? | "The lookup order ... matches the explicit order in SRC:68. No evidence establishes that an older installed policy file exists" (Note) | "An outdated installed copy decides the pre-commit hook ... no acceptance line tests the lookup order or the E-EVIDENCE-POLICY-MISSING stop" (Medium) | Medium |
| X-003 | Grade of the missing `--limits` interface | Blocking(Missing): "implementing the specified interface is not optional" | Medium: "a real interface gap, but no named task or check rests on it" | Medium |
| X-004 | Feasibility of Variant B's alternative fix for the order finding | n/a (Variant A's fix keeps numbering rules) | "make Task 9 depend on Task 13" | Medium |

(X-004 is a point against Variant B's own fix text: the plan gate rule for `Depends on:` allows only a lower task number, so an earlier-numbered task cannot depend on Task 13. Evidence: plan Task headings and `Depends on:` lines all point to lower numbers; the rule is in the workflow quality gates the plan was generated under.)

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | R1-1: `superclaude evidence check` has only `--staged` and `--range`, but Tasks 12-13 need it on files written but not yet staged | High |
| U-002 | A | R1-11 as a finding: the `--limits` option named in the design is in no task | Medium |
| U-003 | B | R2-11: Task 9 omits the design rules "absent or directory path is skipped" and "detail capped at LIST_CAP" | Medium |
| U-004 | B | R2-12: no test of the policy lookup order or the `E-EVIDENCE-POLICY-MISSING` stop | Medium |
| U-005 | B | R2-9: the range check over branch history may refuse earlier commits of this branch; no allowed repair stated | Medium |
| U-006 | B | coverage_audit notes: `E-EVIDENCE-CONFLICT` code not named in Task 4; `HOOK_CLASSES` not-touched note missing in Task 10; "one line per problem" output not in an acceptance line; test file names differ from the design; the disposable-name exclusion clause in Task 7 cannot match a spool path | Low |

## Shared Assumptions

Agreement points scanned: C-001 to C-008 (both variants converge), plus the 12 verdicts on F1 to F12 where both agree (F1, F2, F3, F5, F6, F10).

Classified and promoted (UNSTATED, both variants depend on them without saying so):

| # | Assumption | Source Agreement | Impact | Status |
|---|-----------|-----------------|--------|--------|
| A-001 | Obligations that appear only in `merged-requirements.md` (S0 scope line 308, backup handoff line 273, retry-diff test line 298, saved-paths test line 314, slice gate line 306) bind a plan whose declared source is `source.md` | C-001, C-005, C-006, C-007, C-009 | High: five findings stand or fall with it | UNSTATED, promoted |
| A-002 | A rollout slice of the requirements (S0 to S6) corresponds to a task or phase of the plan, so "each slice passes make test, lint, verify-sync" can be imposed on tasks | C-007 | Medium | UNSTATED, promoted |
| A-003 | The executor that runs this plan loads the git helper from the copy this repository syncs, so landing the guard early blocks that executor's own evidence | C-002 | Medium (Variant A says outright it is not established) | UNSTATED, promoted |

Documented, not promoted:
- STATED (Variant A and B both write it): the executor runs the tasks in plan-number order (C-002, in the finding text "Running the tasks in number order").
- STATED (evidence in the card): the absence of a tracked plugin copy was established by the `NOT-TRACKED-IN-PLUGINS` rows of `artifacts/verify_refs.out` lines 64 to 69 (C-003).
- CONTRADICTED: none.

## Taxonomy tags (AD-5; one level per point, L3 > L2 > L1)

| Level | Points |
|-------|--------|
| L1 surface (wording, naming, formatting) | S-001, S-002, S-004 |
| L2 structural (component, interface, dependency, organization) | S-003, C-001, C-002, C-003, C-004, C-005, C-009, C-010, C-011, X-002, X-003, X-004, A-001, A-002, A-003 |
| L3 state mechanics (invariant, guard, validation rule, boundary, state) | C-006 (every spool member listed: invariant), C-007 (each slice passes: invariant), C-008 (byte rule for CR: validation rule), X-001 (history range boundary) |

## Summary
- Total structural differences: 4
- Total content differences: 11
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 2 documented, CONTRADICTED: 0)
- Highest-severity items: none rated High among differences; U-001 (High value) and A-001 (High impact)
- total_diff_points for convergence = S 4 + C 11 + X 4 + A 3 = 22
