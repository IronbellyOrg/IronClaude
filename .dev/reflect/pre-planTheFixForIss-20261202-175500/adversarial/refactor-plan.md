# Refactoring Plan: Merge into Base (Variant 2, reviewer-2-card)

## Overview
- Base variant: Variant 2 (reviewer-2-card, qa)
- Incorporated: Variant 1 (reviewer-1-card, analyzer)
- Output: `merged-verdict.md` in this folder: one merged review verdict listing every finding once with a single final grade, the plan tasks it affects, and the merged evidence.
- Changes planned: 12
- Overall risk: Low (a 20-line card is rebuilt into a new table; no plan or spec file is touched)

All plan (plan:N = `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md`) and spec (source.md:N = `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/source.md`) line numbers below were re-read by the orchestrator in this run. The merge executor must re-Read each cited line before keeping it, and drop any citation whose lines do not say what the finding claims.

## Planned Changes

### Change 1: Output format (from Variant 1, S-001 and S-002)
- Target: the whole merged verdict.
- Approach: restructure. One findings table with columns: `id`, `final grade`, `class`, `plan tasks affected`, `finding`, `evidence (plan and spec lines)`, `source`. Grade values only: `Blocking (Decision)`, `Blocking (Missing)`, `Blocking (Safety)`, `Medium`, `Note`.
- Risk: Low.

### Change 2: M1, settle rule (base D3, C-010) — Blocking (Decision)
- Tasks: 5, 6, 8.
- Evidence: plan:78 "no later user record exists"; plan:82 acceptance "whose last record is a user record, yields none"; plan:89 "a settled ask (a later user record or a matching answer) yields none"; source.md:9 "wrongly treated as already answered rather than relayed"; source.md:13 "every real ask reaches the coordinator". Debate addition: in a Claude Code transcript a tool result is a user-type record (orchestrator checked a real transcript), and a typed nudge or unrelated input is a user record too, so an unanswered marker ask can be settled with no answer.
- Correction direction: an ask settles only on evidence that answers that ask id (a matching answer, or the selection's own tool result); fix acceptance at plan:82 and the settle clause at plan:89.

### Change 3: M2, safety net (base D4 + Variant 1 D2, C-001) — Blocking (Missing)
- Tasks: 11 (and 15, whose gate would pass without it).
- Evidence: source.md:20 decision 4; plan:143 Task 11 only adds contract wording and a footer/header lapse line; plan:146 acceptance tests only the wording and the lapse line; plan:24 non-goal excludes the dashboard; WORKER-CONTRACT.md:324 "Phase 1 adds this duty, not a scheduler." (no scheduler exists). Variant 1 argument: a lapse line prints only when a later sweep runs, so it cannot reveal a stopped monitor.
- Correction direction: a task that creates (or names and reuses) a self-re-arming scheduled sweep, with a test that it re-arms after expiry, or a stated dashboard route.

### Change 4: M3, paid run tests unsynced and unordered work (Variant 1 D1, C-002) — Blocking (Missing)
- Tasks: 13, 14, 15; dependency lines of Tasks 14 and 15.
- Evidence: plan:175 Task 14 depends only on Task 13; plan:187 Task 15 on Tasks 11 and 14; ancestors of Task 14 are 13, 12, 8, 7, 6, 5, 1 (plan:164, :153, :107, :97, :87, :76); Tasks 2, 3, 4, 9, 10 (plan:43, :54, :64, :119, :129) are ancestors of neither; `make sync-dev` only at plan:189, after the paid run; plan:166 runs in "one scratch worktree at Orca's default location", which does not carry this worktree's uncommitted edits; plan:177 repair loop ("fix the mechanism ... and rerun") assumes the paid sessions read the edited files; source.md:1 the paid suite proves the four decisions; source.md:18 marker in contract and launch prompt.
- Correction direction: Task 14 depends on Tasks 2 to 11; a step before the paid run that makes the edited contract, launch prompt and sweep code what the paid sessions actually load (sync or install into the scratch worktree), stated per session.

### Change 5: M4, brainstorm options and #950 inspection (base D1, C-008) — Medium (override)
- Task: 1.
- Evidence: source.md:28 lists "create a Dispatch for each typed task" and "Inspect the #950 worker design in its actual location when available"; plan:31 lists five options without the first and points only to the S13 row.
- Grade note: both advocates said Blocking (Missing); set to Medium by calibrator weighting. Reason: the inspection is conditional ("when available"), the #950 route is already among the compared options (plan:31), and the four decisions are fixed (source.md:22); the correction changes the brainstorm brief but no named decision, acceptance check or number.

### Change 6: M5, brainstorm publication (base D2, C-009) — Medium
- Task: 1.
- Evidence: source.md:28 "Post the completed brainstorm output to the issue."; plan:31 "Post the brainstorm result to issue 980 only when the owner asks; the coordinator owns issue writes."
- Class: Necessary deviation in part (worker issue writes are coordinator-owned) plus Drift (the deliverable is made conditional). Correction: a handoff asking the coordinator to post it.

### Change 7: M6, paid-suite collection check (base D5, C-011) — Medium (override)
- Tasks: 12, 13.
- Evidence: plan:155 module skipped unless both switches and `paid_real` deselected by default; plan:158 acceptance expects "collects and skips every paid test with a message naming the two switches" (a deselected test gets no skip message); plan:159 adds `tests/paid/test_budget.py` in the same folder; plan:171 `uv run pytest tests/paid --collect-only -q` "lists six tests".
- Grade note: both advocates said Blocking (Decision); set to Medium by calibrator weighting. Reason: the defect is real, but the dry-collection count is a sanity check, not one the plan's proof rests on; correcting it changes no mechanism, decision or quoted budget number.

### Change 8: M7, reviewer run and inspection (base D6, C-012) — Medium (override)
- Task: 14.
- Evidence: source.md:34 "A reviewer runs the paid suite with real worker and coordinator sessions and inspects timing and owner-visible evidence for all three cases."; plan:177-181 the executing agent runs and saves evidence; no reviewer step.
- Grade note: both advocates said Blocking (Missing); set to Medium by calibrator weighting. Reason: the run with real sessions and the evidence capture exist (plan:177, :180); what is missing is an independent inspection, an added review step that changes no decision, check or number.

### Change 9: M8, later tasks hardcode the Task 1 outcome (Variant 1 D3, C-003) — Medium
- Tasks: 5, 6, 7, 8, 11 (against Task 1).
- Evidence: plan:31 compares five mechanisms; plan:78 hardcodes `TranscriptTail` and `probes._tail_from_bytes`; plan:89 `_rule_terminal_ask`; plan:34-37 Task 1 acceptance does not require the transcript route; source.md:28 "Compare without choosing in advance"; source.md:38 the prior brainstorm recommended the transcript route.
- Correction: a re-plan gate after Task 1 if another mechanism is chosen.

### Change 10: M9, ask id origin on the Dispatch channel (Variant 1 D4, C-004) — Medium
- Tasks: 2, 6, 9.
- Evidence: source.md:17 one id per ask across both channels; plan:31 Task 1 settles the id format; plan:121 the preamble's `ask` "carries the ask id" without saying who creates it; plan:89 and :92 dedupe by id.

### Change 11: Notes (Variant 1 D5, D6, D7; C-005, C-006, C-007) — Note
- M10 (Task 13): plan:166 the coordinator brief prints `[ASK-RELAY]`; source.md:40 the spec's own design prescribes this brief, so this is not drift; keep as a caution that the brief should set the output format only, not tell the coordinator where to look.
- M11 (Tasks 10, 13): no claimed-session case among C1 to C6 (plan:166); the spec's three required paid cases (source.md:34) do not include one, and decision 3 (source.md:19) is pinned by text only in Task 10 (plan:131). Class corrected from "Authorized expansion" to none (coverage note).
- M12 (Task 6): plan:89 "after `fenced` and before `working`"; classify.py:349-351 order is `fenced`, `waiting_signal`, `working`; name the position against `waiting_signal`.

### Change 12: Verdict line and cleared checks
- Verdict: "Sound with fixes": 3 Blocking, 6 Medium, 3 Note; the 3 Blocking findings must be corrected in the plan before `/sc:implement` starts. Do not repeat Variant 1's false claim that all four decisions are carried through (X-002); state that decision 4 is not implemented (M2) and that the paid proof of decisions 1 to 3 is not ordered after them (M3).
- Cleared, not findings: Task 11 reaches Task 1's owner go through Tasks 7, 6, 5 (plan:141, :97, :87, :76, :36), both cards; generating dev copies while excluding them from staging is not contradictory (plan:189, :193), Variant 2.
- A short "Grades set against the debate" section naming M4, M6, M7 and the calibrator weighting, so the owner can raise them.

## Changes NOT Being Made
| Diff point | Non-base approach | Rationale |
|---|---|---|
| C-005 | Variant 1 graded Medium (Drift) | source.md:40 prescribes the brief; Variant 1's advocate conceded Note; calibrator: weak |
| C-006 | Variant 1 class "Authorized expansion" | Wrong class for an absence; calibrator: class wrong |
| X-002 | Variant 1 verdict "four decisions carried through" | Contradicted by its own D2 |
| C-008 | Variant 1 advocate split (Blocking for the inspection, Medium for the option) | One finding, one grade; the calibrator-weighted Medium applies to both parts |
| (none) | Variant 1 D8 "R2 and R4 largely covered" as a finding row | It clears a check; listed under cleared checks, not as a finding |

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1 | Low | Format only | Revert to base table |
| 2 to 4 | Low | Blocking findings carried with re-verified lines | Drop a citation that fails re-Read |
| 5, 7, 8 | Medium | Grades set against unanimous advocates | Owner can raise to Blocking; reasons are stated |
| 6, 9 to 12 | Low | Additive | Remove row |

## Review Status
- Approval: auto-approved (non-interactive)
- Timestamp: 2026-12-02T18:05:00Z
