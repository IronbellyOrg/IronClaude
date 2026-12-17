# Diff Analysis: reviewer-card comparison (sc:reflect Tier 2, Wave 4)

## Metadata
- Generated: 2026-12-01T21:31Z
- Variants compared: 2
  - Variant 1: reviewer-1-card.md (analyzer, haiku-class alias; self-reports OpenAI GPT). Blind calibration C 0.73.
  - Variant 2: reviewer-2-card.md (qa, opus-class alias). Blind calibration C 0.78.
- Audited artifacts: source.md (spec, 94 lines), TASK-WF-w10BSource-20261201-211753.md (plan, 87 lines), docs/designs/issue-watcher-setup.md, docs/designs/issue-pipeline-fu1.md.
- Depth: standard. Focus: correctness, coverage, deviation-classification.
- Grading definition in force: the caller's Blocking (Decision / Missing / Safety) / Medium / Note definition, including the conditional-defect rule. Card labels are information only.
- Total differences found: 20
- Categories: structural (2), content (11), contradictions (4), unique (6), shared assumptions (3 promoted)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Finding layout | 7 findings, each with Location / Claim / Consequence / Evidence / Confidence | 8 findings, each with Grade / Location / Claim / Runbook basis / Consequence / Evidence / Confidence | Low |
| S-002 | T1 check section | Adjusts or refutes F1 to F6 | Confirms F1 to F4, adds INF-row checks and a runbook-fact cross-check list; F5 and F6 not addressed | Low |

## Content Differences (same defect, different grade)

| # | Topic (dedup key) | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| C-001 | Acceptance reference = fu1.md:18 template (plan:44, :48) | R1-1 Blocking (Decision), conf 0.99 (cal 0.75) | R2-1 Blocking (Decision), conf 0.75 (cal 0.80) | Low (agree) |
| C-002 | Task 3 prescribes the live-reading result and plan:59 sum check; row 4 freezes "16" | R1-2 Blocking (Decision), self-described as conditional (cal 0.55) | R2-3 Medium (cal 0.60) | High |
| C-003 | Section 7 conflict list / amend request not carried by any task | R1-4 Blocking (Missing) (cal 0.80) | R2-6 Medium, ambiguity of "final report" (cal 0.60) | High |
| C-004 | `git diff --stat origin/integration -- src tests` scope check (plan:75) | R1-5 Blocking (Decision) (cal 0.60) | R2-7 Medium (cal 0.50) | High |
| C-005 | `grep -c "dangerously-skip-permissions"` check (plan:35) | R1-6 Blocking (Decision) (cal 0.70) | T1-F4 confirmed as Note (no R2 id) | High |
| C-006 | source.md:80 false "second approver" grep evidence | R1-7 Note (cal 0.90) | T1-F2 confirmed as Medium (no R2 id) | Medium |
| C-007 | `--settings {...}` quote vs "no --settings JSON" (T1-F3) | Refuted (elision, not content) | Confirmed as Note | Low |
| C-008 | Raw `ps -o args=` vs "never print the --settings JSON" (plan:22-23) | R1-3 Blocking (Safety) (cal 0.65) | Not raised | High |
| C-009 | Row 1 timestamp is date-only (plan:44 vs setup.md:631) | Not raised | R2-2 Medium (cal 0.80) | Medium |
| C-010 | "`enabled` stays `false`" stated but never read (plan:30) | Not raised | R2-4 Medium (cal 0.50) | Medium |
| C-011 | "No commit, no push. Do not stage .dev/issues/" (source.md:3) not carried | Not raised | R2-5 Medium (cal 0.85) | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Is a check that fails only after integration moves a Blocking wrong check? | "named scope acceptance must measure changes against a fixed baseline" (R1-5) | "Only the command changes" (R2-7) | High |
| X-002 | Does a conditional mis-statement in Task 3 block? | R1-2 says Blocking while also saying "This is a conditional defect" | R2-3: "No verdict depends on this context table" | High |
| X-003 | Whose "final report" carries section 7? | Executor's (R1-4: "The executor's final report gains the required conflict list") | Unclear, so Medium (R2-6) | High (orchestrator fact (d) bears on it) |
| X-004 | Is the grep -c weakness a defect of form or a wrong acceptance check? | Wrong acceptance check, Blocking (R1-6) | Note (T1-F4 check) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | R1-3: the prescribed raw argv read prints the `--settings` JSON the plan forbids printing | High |
| U-002 | 2 | R2-2: date-only timestamp in a field that requires timezone | Medium |
| U-003 | 2 | R2-4: unread claim that `enabled` stays `false`; runbook section 17 can set it true | Medium |
| U-004 | 2 | R2-5: dropped "No commit, no push / do not stage .dev/issues/" constraint | Medium |
| U-005 | 2 | R2-8: plan:21 paraphrase omits two never-take-a-verdict-from items (Task 1 copies the full list) | Low |
| U-006 | 2 | Cross-check list of runbook facts the plan quotes (all matched) | Medium (raises confidence that unlisted plan facts are right) |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | C-001 (both Blocking) | fu1.md records no acceptance anywhere for the worker kind (not only line 18); i.e. there is no other line the reference could point to | UNSTATED | Yes |
| A-002 | C-002, C-004 | The plan's executor will run `git fetch` or otherwise see a moved origin/integration, and live process state may change between plan and write time | UNSTATED | Yes |
| A-003 | C-003, C-011 | The source.md status line and section 7 bind the plan's executor rather than the planning run | UNSTATED | Yes |

Promoted [SHARED-ASSUMPTION] points:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | No line of fu1.md records an acceptance that covers the worker kind | C-001 | Decides whether row 1's acceptance reference must read "none" | Open for debate |
| A-002 | Write-time state (process set, origin/integration) differs from planning-time state | C-002, C-004 | Decides whether conditional defects are "expected" states | Open for debate |
| A-003 | source.md constraints and section 7 bind the executor | C-003, C-011 | Decides Missing vs Medium for R1-4 and R2-5 | Open for debate (orchestrator fact (d) relevant) |

## Summary
- Total structural differences: 2
- Total content differences: 11
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, C-004, C-005, C-008, X-001, X-002, X-003
- Similarity check: differences well above 10%; debate proceeds.
- Debate diff points (denominator for convergence): C-001 to C-011 plus A-001 to A-003 = 14.
