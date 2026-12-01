<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (reviewer-3, opus:refactorer) -->
<!-- Merge date: 2026-12-01 -->

merge_method: adversarial
cards_merged: reviewer-1 (V1, sonnet:analyzer), reviewer-2 (V2, haiku:qa), reviewer-3 (V3, opus:refactorer)
base_card: reviewer-3
debate_depth: standard
convergence_diff_points: 1.00
convergence_status: BLOCKED_BY_INVARIANTS (INV-014)
calibration_weights: {reviewer-1: 0.60, reviewer-2: 0.73, reviewer-3: 0.82}
<!-- Source: artifacts/calibration.yaml (calibrated confidence V1 0.60, V2 0.73, V3 0.82) via adversarial/debate-transcript.md Metadata; convergence from adversarial/debate-transcript.md Convergence Assessment, Disposition: preserved-exact -->

# Merged card: plan audit for issue 916, second part (move the 12 sonnet agents to tier 1b)

Card tags: V1 = reviewer-1, V2 = reviewer-2, V3 = reviewer-3. The tag after a citation names the card or cards that gave it; [debate] marks a citation the debate added, not a card. Grades come from the debate (`adversarial/debate-transcript.md`, Scoring Matrix), not from the labels the reviewers used. "Plan" is `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md`; `source.md` is the spec in the same folder; "docs" is `docs/reference/model-aliases.md`; "test" is `tests/skills/test_model_alias_policy.py`.

## Verdict

FAIL. One Blocking finding (M1). Six Medium (M2-M7) and three Note (M8-M10) findings do not block. Probe note INV-014 (HIGH, raised by no card) is open and blocks convergence; see Probe notes. <!-- Source: V2 verdict line (form) + debate Scoring Matrix grades → Verdict, Change #11, Disposition: merged-from-multiple, Decision basis: debate S-001 and S-003 (unanimous); invariant-probe.md gate (INV-014) -->

Every finding below carries a "What changes if corrected" line, in V2's form. <!-- Source: V2 per-finding field "What changes if corrected" → every M finding, Change #11, Disposition: merged-from-multiple, Decision basis: debate S-003 (unanimous, 90%) -->

## Findings

### M1. Blocking (Decision): Task 8's acceptance grep cannot see docs line 50

<!-- Source: V3 F1 (base) restructured with V1 F1 (per-line account, corroboration) → M1, Change #1, Disposition: merged-from-multiple, Decision basis: debate C-001 (unanimous, 97%) and A-001 (accepted by all three advocates) -->

Grade: Blocking (Decision). Affected action: the Task 8 acceptance check (plan line 107). Correcting the text changes a required acceptance check: an acceptance check that cannot fail on the edit it guards is a Decision defect (A-001). V1's "borderline Medium" hedge is withdrawn. <!-- Source: V3 F1 grade and affected action + V1 F1 grade → M1 grade, Change #1, Disposition: merged-from-multiple, Decision basis: debate C-001 and A-001; V1 withdrew its hedge (R2 response 3) -->

Statement: The Task 8 grep cannot see the line-50 sentence it is meant to remove. Line 50 says "waiting for issue #932". The pattern `waits? for` matches only "wait for" or "waits for", and none of the other alternatives match line 50 either. So the grep prints nothing even if line 50 is never rewritten, while spec item 4 requires that sentence to be rewritten. <!-- Source: V3 F1 statement → M1 statement, Change #1, Disposition: preserved-exact -->

Per-line account (V1): lines 3, 33 and 194 are caught by the pattern: lines 3 and 33 by `keep that alias` and `until`, line 194 by `after issue #932`. Line 50 ("waiting for issue #932") matches no part of the pattern. <!-- Source: V1 F1 bullet 3 and V1 R2 part-by-part test → M1 statement, Change #1, Disposition: modified, Decision basis: debate C-001 (V1 R2 tested the pattern part by part against the live page) -->

What changes if corrected: the check then fails until line 50 is rewritten. <!-- Source: V3 F1 fix sentence ("the check ... fails until line 50 is fixed") → M1 What changes if corrected, Change #1 #11, Disposition: modified, Decision basis: debate S-003 (V2 field form) -->

Raised by: V1 F1, V3 F1. Folds A-001.

Debate confidence: 97% (C-001). <!-- Source: debate-transcript.md Scoring Matrix C-001, Change #1, Disposition: preserved-exact -->

Citations:
- Plan line 107, Task 8's acceptance grep [V1, V3]. <!-- Source: V1 F1 ("brief plan line 107") + V3 F1 (plan:107) → M1 citation, Change #1, Disposition: merged-from-multiple, Decision basis: debate C-001 -->
- `docs/reference/model-aliases.md:50`, "waiting for issue #932" [V1, V3]. <!-- Source: V1 F1 + V3 F1 → M1 citation, Change #1, Disposition: merged-from-multiple, Decision basis: debate C-001 -->
- `source.md:18`, spec item 4, which requires the sentence rewritten [V1, V3]. <!-- Source: V1 F1 + V3 F1 → M1 citation, Change #1, Disposition: merged-from-multiple, Decision basis: debate C-001 -->
- Plan line 104 (plan:104), which names line 50 in Task 8's text [debate]. <!-- Source: V1 F1 hedge ("the task text does name line 50"), line number from the refactor plan → M1 citation, Change #1, Disposition: modified, Decision basis: debate C-001 -->

Fix: change the pattern to `wait(s|ing)? for \[?issue #?932` (V3). It keeps the issue-932 anchor. That changes the check, which then fails until line 50 is fixed. <!-- Source: V3 F1 fix (pattern preserved exactly; "keeps the issue-932 anchor" added from the debate) → M1 fix, Change #1, Disposition: modified, Decision basis: debate C-001 (V1's looser fix, add bare `waiting for`, not carried; V1 conceded, R2 response 3) -->

Probe cross-reference (not a grade change): Probe note INV-014 (raised by no card) shows that even the corrected pattern still passes a partial rewrite of lines 3 or 194, or a deletion of the four sentences; see Probe notes. <!-- Source: adversarial/invariant-probe.md INV-014 → M1 cross-reference, Change #1, Disposition: modified, Decision basis: refactor plan Change 1 (one cross-reference sentence, not a grade change) -->

### M2. Medium: the plan narrows the spec's edit scope and leaves text it makes false or stale

<!-- Source: V3 F3 (base) + V1 F2 (tiers.md:68) + debate Round 2 (full list of eight cleanup-audit lines) → M2, Change #2, Disposition: merged-from-multiple, Decision basis: debate C-004 (unanimous Medium, 93%) and X-001 (unanimous for V3); V1's spec attribution dropped (V1 conceded, R1 concession 3, R2 response 1); V3 conceded the undercount (R2 response 4) -->

Grade: Medium, not Blocking: tier 1b's first model is a Sonnet model in this workspace (`docs/reference/model-aliases.md:140`), so the text in (b) is stale rather than plainly false. No named check or decision changes. <!-- Source: V3 F3 grade reason + debate R2-V3 (docs:140) → M2 grade, Change #2, Disposition: modified, Decision basis: debate C-004 -->

Statement: Plan line 21 narrows source.md:25. The plan allows edits under `src/superclaude/agents/` only; the spec allows all of `src/superclaude/`. Three groups of text under `src/superclaude/` become stale after Tasks 2 to 5 and cannot be fixed under the plan: <!-- Source: V3 F3 ("The plan allows edits under `src/superclaude/agents/` only. The spec allows all of `src/superclaude/`") → M2 statement, Change #2, Disposition: modified, Decision basis: debate X-001 (source.md:25 allows `src/superclaude/`; plan:21 narrows) -->
- (a) `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68` says only the issue workers and judges pin a picker ID, and "the other agent, skill and command files ... name an alias". After Tasks 2 to 5, twelve more agent files name `claude-gw-tier1b` [V1]. <!-- Source: V1 F2 → M2 statement (a), Change #2, Disposition: modified, Decision basis: debate C-004 and X-001 (V1's claim that the spec also excludes `tiers.md` dropped) -->
- (b) Eight cleanup-audit lines call the audit agents "Sonnet": `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68, :95, :114`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md:77, :78, :79`, `src/superclaude/commands/cleanup-audit.md:46, :56` [V3 named 68, 95 and 46; the debate added the rest]. <!-- Source: V3 F3 (SKILL.md:68, :95; commands/cleanup-audit.md:46) + debate R1-V1 and R2-V3 response 4 (SKILL.md:114; final-report.md:77, :78, :79; commands/cleanup-audit.md:56) → M2 statement (b), Change #2, Disposition: merged-from-multiple, Decision basis: debate C-004 (V3 conceded the undercount; live Grep found 8 lines in 3 files) -->
- (c) The guard `tests/skills/test_model_alias_policy.py:323-330` checks only "Haiku", so after Task 3 it stays green while the docs say Sonnet and the agent names tier 1b [V3]. <!-- Source: V3 F3 → M2 statement (c), Change #2, Disposition: preserved-exact -->

What changes if corrected: the executor may fix these lines, or logs them as follow-up; no named check or decision changes. <!-- Source: refactor plan Change 2 integration point; V1 F2 ("Nothing named rests on it") → M2 What changes if corrected, Change #2 #11, Disposition: modified, Decision basis: debate C-004 and S-003 -->

Raised by: V1 F2, V3 F3. Folds X-001.

Debate confidence: 93% (C-004). <!-- Source: debate-transcript.md Scoring Matrix C-004, Change #2, Disposition: preserved-exact -->

Citations:
- Plan line 21, the plan's edit list [V1, V3]. <!-- Source: V1 F2 + V3 F3 → M2 citation, Change #2, Disposition: merged-from-multiple, Decision basis: debate X-001 -->
- `source.md:25`, the spec's edit list, which allows `src/superclaude/` [V1, V3]. <!-- Source: V1 F2 + V3 F3 → M2 citation, Change #2, Disposition: merged-from-multiple, Decision basis: debate X-001 (V1's reading of this line dropped; the line itself kept) -->
- `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68` [V1]. <!-- Source: V1 F2 → M2 citation, Change #2, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68`, `:95` [V3]. <!-- Source: V3 F3 → M2 citation, Change #2, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:114` [debate]. <!-- Source: debate R1-V1 and R2-V3 response 4 → M2 citation, Change #2, Disposition: modified, Decision basis: debate C-004 -->
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md:77`, `:78`, `:79` [debate]. <!-- Source: debate R2-V3 response 4 → M2 citation, Change #2, Disposition: modified, Decision basis: debate C-004 -->
- `src/superclaude/commands/cleanup-audit.md:46` [V3]. <!-- Source: V3 F3 → M2 citation, Change #2, Disposition: preserved-exact -->
- `src/superclaude/commands/cleanup-audit.md:56` [debate]. <!-- Source: debate R1-V1 and R2-V3 response 4 → M2 citation, Change #2, Disposition: modified, Decision basis: debate C-004 -->
- `tests/skills/test_model_alias_policy.py:323-330` [V3]. <!-- Source: V3 F3 → M2 citation, Change #2, Disposition: preserved-exact -->
- `docs/reference/model-aliases.md:140`, tier 1b's first model [debate]. <!-- Source: debate R2-V3 (C-004 grade reason) → M2 citation, Change #2, Disposition: modified, Decision basis: debate C-004 -->

Fix: V3 F3 gave none; derived from the debate. Either widen plan line 21 to the spec's `src/superclaude/` and name these files, or have the plan log them as follow-up. <!-- Source: refactor plan Change 2 (fix derived from the debate) + V1 F2 fix ("a one-line edit is added, or the executor is told to log it as follow-up") → M2 fix, Change #2, Disposition: merged-from-multiple, Decision basis: debate C-004 and X-001 -->

Probe cross-reference: probe notes INV-009, INV-010 and INV-011 bear on this fix. It must not put picker-ID text in the cleanup-audit files, must not break Task 3's "only test line changed" criterion, and must widen Task 10's staging list too; see Probe notes. <!-- Source: adversarial/invariant-probe.md INV-009, INV-010, INV-011 → M2 cross-reference, Change #2, Disposition: modified, Decision basis: refactor plan Change 2 (one pointer sentence) -->

### M3. Medium: docs line 39 becomes false and Task 8 does not point at it

<!-- Source: V3 F2 (base), line 45 removed → M3, Change #3, Disposition: modified, Decision basis: debate C-006 (unanimous Medium on line 39, 90%); V3 dropped line 45 in Round 2 (R2-V3 response 3), V1 and V2 agreed -->

Grade: Medium. The spec names only the sentences pull request 979 added, so nothing named depends on this line. <!-- Source: V3 F2 grade reason ("nothing named depends on these two lines") → M3 grade, Change #3, Disposition: modified, Decision basis: debate C-006 (line 45 dropped, so one line remains) -->

Statement: `docs/reference/model-aliases.md:39` says the "cleanup-audit pin ... guards remain unchanged". Task 3 changes that guard's assertion (plan:49; `tests/skills/test_model_alias_policy.py:325`), so line 39 becomes false. Task 8 points the executor only at lines 3, 33, 50 and 194 (plan:104), and its check cannot see line 39 (plan:107). <!-- Source: V3 F2 statement (line 45 removed) + debate C-006 (plan:49) → M3 statement, Change #3, Disposition: modified, Decision basis: debate C-006 -->

What changes if corrected: the executor reads and rewrites line 39. <!-- Source: refactor plan Change 3 integration point → M3 What changes if corrected, Change #3 #11, Disposition: modified, Decision basis: debate C-006 and S-003 -->

Raised by: V3 F2.

Debate confidence: 90% (C-006). <!-- Source: debate-transcript.md Scoring Matrix C-006, Change #3, Disposition: preserved-exact -->

Citations:
- `docs/reference/model-aliases.md:39` [V3]. <!-- Source: V3 F2 → M3 citation, Change #3, Disposition: preserved-exact -->
- Plan line 49 (plan:49), Task 3's change to the guard's assertion [debate]. <!-- Source: debate C-006 Scoring Matrix ("becomes false after Task 3 (plan:49)") → M3 citation, Change #3, Disposition: modified, Decision basis: debate C-006 -->
- `tests/skills/test_model_alias_policy.py:325`, the assertion Task 3 changes [V3]. <!-- Source: V3 "Checked, no defect" (test_model_alias_policy.py:325) → M3 citation, Change #3, Disposition: preserved-exact -->
- Plan line 104 (plan:104), Task 8's reading list: lines 3, 33, 50 and 194 [V3]. <!-- Source: V3 F2 (plan:104) → M3 citation, Change #3, Disposition: preserved-exact -->
- Plan line 107 (plan:107), Task 8's check [V3]. <!-- Source: V3 F2 (plan:107) → M3 citation, Change #3, Disposition: preserved-exact -->

Fix: add line 39 to Task 8's reading list. <!-- Source: V3 F2 fix ("add lines 39 and 45") → M3 fix, Change #3, Disposition: modified, Decision basis: debate C-006 (line 45 dropped) -->

Dropped: line 45 ("No production model field changes here") is true in its allow-list context (docs:41-45; the plan leaves those entries alone, plan:19); V3 dropped it in Round 2. <!-- Source: V3 F2 (line 45) → dropped, Change #3, Disposition: modified, Decision basis: debate C-006, R2-V3 response 3 -->

### M4. Medium: the parity test drops the spec's "(README excluded)"

<!-- Source: V2 F1 (statement, What changes if corrected) + V3 F7 (present-file facts) → M4, replaces V3 F7's Note and its reasoning, Change #4, Disposition: merged-from-multiple, Decision basis: debate C-002 (majority 2 of 3 Medium, 72%); V2 withdrew Blocking (R2 response 1); V3 conceded F7's reasoning was conditional and moved to Medium (R2 response 1) -->

Grade: Medium. The dropped clause decides which files the test evaluates; no present file or named outcome rests on it. <!-- Source: V2 R2 rebuttal (C-002: "holds Medium ... no present file or named outcome depends on it") → M4 grade, Change #4, Disposition: modified, Decision basis: debate C-002 (majority 2 of 3) -->

Statement: source.md:16 says the new test covers every plugin agent copy "(README excluded)"; plan:91 compares every `plugins/superclaude/agents/*.md`. This is a required test-behaviour mismatch, not a claim that the current files would fail. <!-- Source: V2 F1 statement + refactor plan Change 4 claim → M4 statement, Change #4, Disposition: modified, Decision basis: debate C-002 -->

Facts: there is no plugin README today; `src/superclaude/agents/README.md` exists with no frontmatter. A plugin README with no frontmatter would compare None with None and pass, but one carrying a `model:` frontmatter line would fail, and plan:91 also fails a plugin file "whose source is missing" (`tests/skills/test_model_alias_policy.py:122-131`). <!-- Source: V3 F7 (no plugin README today; None vs None) + V2 R1 (README with frontmatter `model:` would fail) + V3 R2 response 1 (second failure path) + diff-analysis live-file check (source README exists, no frontmatter) → M4 facts, Change #4, Disposition: merged-from-multiple, Decision basis: debate C-002 (V3 F7's "the outcome is the same" reasoning was conditional) -->

What changes if corrected: the test explicitly skips `README.md`, as the spec says, instead of treating README documentation as an agent definition. <!-- Source: V2 F1 What changes if corrected → M4, Change #4 #11, Disposition: modified, Decision basis: refactor plan Change 4 ("the test skips `README.md` as the spec says") -->

Raised by: V2 F1, V3 F7.

Debate confidence: 72% (C-002), majority 2 of 3. <!-- Source: debate-transcript.md Scoring Matrix C-002, Change #4, Disposition: preserved-exact -->

Dissent: the V1 advocate holds Note. <!-- Source: debate R2 final positions (C-002: V1 advocate "V3, Note") → M4 dissent, Change #4, Disposition: preserved-exact -->

Citations:
- `source.md:16`, "(README excluded)" [V2, V3]. <!-- Source: V2 F1 + V3 F7 → M4 citation, Change #4, Disposition: merged-from-multiple, Decision basis: debate C-002 -->
- Plan line 91 (plan:91), which compares every `plugins/superclaude/agents/*.md` [V2, V3]. <!-- Source: V2 F1 + V3 F7 → M4 citation, Change #4, Disposition: merged-from-multiple, Decision basis: debate C-002 -->
- `src/superclaude/agents/README.md`, which exists with no frontmatter; no line given [debate]. <!-- Source: diff-analysis.md orchestrator live-file checks → M4 citation, Change #4, Disposition: modified, Decision basis: debate C-002 -->
- `tests/skills/test_model_alias_policy.py:122-131`, the frontmatter helper that returns None when there is no frontmatter or no model key [debate]. <!-- Source: debate R1-V1 (test:124-125) and invariant-probe INV-008 (test:122-131) → M4 citation, Change #4, Disposition: modified, Decision basis: debate C-002 -->
- `tests/skills/test_model_alias_policy.py:196` (the README skip) and `:191` (its docstring) [debate]. <!-- Source: debate R2-V3 response 1 → M4 citation, Change #4, Disposition: modified, Decision basis: debate C-002 -->

Fix: `path.name != "README.md"`, as the sibling test does (`tests/skills/test_model_alias_policy.py:196`, docstring `:191`). <!-- Source: debate R2-V3 response 1 → M4 fix, Change #4, Disposition: modified, Decision basis: debate C-002 -->

### M5. Medium: the parity test has no guard against finding zero files

<!-- Source: V3 F6 (base) → M5, Change #5, Disposition: modified (one sentence reworded), Decision basis: debate C-008 (unanimous Medium, 90%); V3 conceded in R1 that the convention is common, not universal (test:193-198 has no such check) -->

Grade: Medium. <!-- Source: V3 F6 grade → M5 grade, Change #5, Disposition: preserved-exact -->

Statement: The new plugin-parity test has no guard for finding zero files. If `plugins/superclaude/agents/` is moved or renamed, the test finds nothing and passes. Plan line 91 says the test "hard-codes no count" but asks for no non-empty check. Other tests in the repo guard against this (for example `tests/agents/test_tavily_tool_parity.py:51`). <!-- Source: V3 F6 statement and evidence; "The repo's other parity tests guard against this" replaced → M5 statement, Change #5, Disposition: modified, Decision basis: debate C-008 (V3 R1 concession: common, not universal) -->

What changes if corrected: a moved or renamed plugin folder makes the test fail instead of pass. <!-- Source: refactor plan Change 5 integration point → M5 What changes if corrected, Change #5 #11, Disposition: modified, Decision basis: debate C-008 and S-003 -->

Raised by: V3 F6.

Debate confidence: 90% (C-008). <!-- Source: debate-transcript.md Scoring Matrix C-008, Change #5, Disposition: preserved-exact -->

Citations:
- Plan line 91 (plan:91), "hard-codes no count" [V3]. <!-- Source: V3 F6 → M5 citation, Change #5, Disposition: preserved-exact -->
- `tests/agents/test_tavily_tool_parity.py:51` (`assert files, "... (vacuous; M1)"`; that "M1" is the test file's own label, not this card's M1) [V3]. <!-- Source: V3 F6 → M5 citation, Change #5, Disposition: preserved-exact (clarifying clause added) -->

Fix: add `assert files`, checked on the list after any README skip (probe note INV-012). <!-- Source: V3 F6 fix + adversarial/invariant-probe.md INV-012 → M5 fix, Change #5, Disposition: merged-from-multiple, Decision basis: debate C-008; INV-012 (a guard on the raw list passes a folder holding only `README.md`) -->

### M6. Medium: the spec's "behaviour does not change" holds only in a tier workspace, and nothing says so

<!-- Source: V3 F4 (base) + V1 F3 (plugin-user exposure) → M6, Change #6, Disposition: merged-from-multiple, Decision basis: debate C-005 (unanimous Medium, 90%) and X-002 (the plan has no such sentence; it is source.md:7); V1 withdrew "the plan carries over" and "fail" (R2 response 2); the `consumer-unknown` tag not carried -->

Grade: Medium. This is about the spec's premise, not a gap between the plan and the spec: the plan states no such sentence. <!-- Source: V3 F4 framing → M6 grade, Change #6, Disposition: modified (consumer-unknown tag dropped), Decision basis: debate C-005 and X-002 -->

Statement: The spec says "behaviour does not change: `sonnet` resolves to `claude-gw-tier1b`" (source.md:7). That holds only inside a ccsession tier workspace (`docs/reference/model-aliases.md:12`, `:17`). Outside one, `sonnet` keeps Claude Code's own default. The issue-worker stop with E-TIER-UNAVAILABLE (`tests/skills/test_model_alias_policy.py:26-28`; `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:60`) covers the issue workers and judges only. The outcome for the 12 outside a tier workspace is UNVERIFIED; no failure is claimed. The issue-worker pins carry that warning on the docs page; Task 8 adds no such warning for the 12 newly pinned agents. <!-- Source: V3 F4 statement + debate R2-V1 (docs:12, :17; evidence scoped to issue workers and judges) → M6 statement, Change #6, Disposition: modified, Decision basis: debate C-005 (V1 withdrew its "fail" claim; failure UNVERIFIED) -->

Plugin exposure (V1): the plugin mirror `plugins/superclaude/agents/workflow-reviser.md` moves too, and plugin users are the group most likely outside a tier workspace. <!-- Source: V1 F3 bullets 2-3 → M6 statement, Change #6, Disposition: modified, Decision basis: debate C-005 (V1's "make them fail" claim not carried) -->

What changes if corrected: Task 8's rewrite states the limit, or the owner decides it need not. <!-- Source: refactor plan Change 6 integration point → M6 What changes if corrected, Change #6 #11, Disposition: modified, Decision basis: debate C-005 and S-003 -->

Raised by: V1 F3, V3 F4. Folds X-002.

Debate confidence: 90% (C-005). <!-- Source: debate-transcript.md Scoring Matrix C-005, Change #6, Disposition: preserved-exact -->

Citations:
- `source.md:7`, the spec's premise [V1, V3]; V1 quotes the sentence without a line. <!-- Source: V3 F4 (source.md:7) + V1 F3 (quoted sentence) → M6 citation, Change #6, Disposition: merged-from-multiple, Decision basis: debate X-002 (the sentence is the spec's, not the plan's) -->
- `docs/reference/model-aliases.md:12` [debate]. <!-- Source: debate R2-V1 (C-005: "premise holds inside a tier workspace (docs:12, :17)") → M6 citation, Change #6, Disposition: modified, Decision basis: debate C-005 -->
- `docs/reference/model-aliases.md:17` [V3]. <!-- Source: V3 F4 → M6 citation, Change #6, Disposition: preserved-exact -->
- `tests/skills/test_model_alias_policy.py:26-28`, which covers the issue workers and judges only [V1, V3]. <!-- Source: V1 F3 + V3 F4 → M6 citation, Change #6, Disposition: merged-from-multiple, Decision basis: debate C-005 (scoped to issue workers and judges) -->
- `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:60`, which covers the issue workers and judges only [V1]. <!-- Source: V1 F3 → M6 citation, Change #6, Disposition: modified, Decision basis: debate C-005 (scoped to issue workers and judges) -->
- `plugins/superclaude/agents/workflow-reviser.md`; no line given [V1]. <!-- Source: V1 F3 → M6 citation, Change #6, Disposition: preserved-exact -->

Fix: decide whether Task 8 states the limit. <!-- Source: V3 F4 fix ("decide whether the docs should state this limit") + V1 F3 ("The orchestrator should decide whether Task 8 states the limit") → M6 fix, Change #6, Disposition: merged-from-multiple, Decision basis: debate C-005 -->

Probe cross-reference: probe note INV-005 narrows this: the boundary is "an owner whose role includes tier1b", not "inside a tier workspace"; see Probe notes. <!-- Source: adversarial/invariant-probe.md INV-005 → M6 cross-reference, Change #6, Disposition: modified, Decision basis: refactor plan Change 6 (one pointer sentence) -->

### M7. Medium: Task 1's named reads omit the computed model choice for `confidence-calibrator`

<!-- Source: debate shared assumption A-003 (V3 advocate R1; all three advocates REJECT, Medium, R2) → M7 (new finding, no card source), Change #7, Disposition: merged-from-multiple, Decision basis: debate A-003 (unanimous, 92%); orchestrator verified sc-reflect-protocol/SKILL.md:1219-1233 after Round 1 -->

Raised in the debate (shared assumption A-003), not by a card.

Grade: Medium. Plan:28 already says the list may be incomplete, and no later task reads the inventory's content. <!-- Source: refactor plan Change 7 grade reason → M7 grade, Change #7, Disposition: modified, Decision basis: debate A-003 (REJECT, Medium, all three advocates) -->

Statement: Plan line 28 names `sc-reflect-protocol/SKILL.md` section 7.1 and the `workflow-reviser` start as required reads. Section 11.3 of the same skill (lines 1219-1233) picks a model class for `confidence-calibrator`, one of the 12 (`src/superclaude/agents/confidence-calibrator.md:6` says `model: sonnet`), by a computed rule (`LET calibrator_model_class ∈ {opus, sonnet, haiku, ...} \ reviewer_model_classes`, line 1227). The rule is copied at `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:139`; `SKILL.md:344` filters the calibrator pick without naming the agent; `SKILL.md:619` pairs the name with "calibrator-model". This run's calibration ran as opus (`.dev/reflect/pre-tiersScope-20261201065454/artifacts/calibration.yaml:30`). Neither source.md:17 nor plan:28 names section 11.3. UNVERIFIED: the literal Agent-call argument, and whether the proximity filter would keep the hit. <!-- Source: debate R1-V3 (A-003 live case), R2-V1 (reflection-rubric.md:139), R2-V3 (SKILL.md:344, :619; calibration.yaml:30), orchestrator verification after Round 1 → M7 statement, Change #7, Disposition: merged-from-multiple, Decision basis: debate A-003 -->

What changes if corrected: the inventory records that tier 1b does not apply to `confidence-calibrator` on the reflect path. <!-- Source: refactor plan Change 7 integration point → M7 What changes if corrected, Change #7 #11, Disposition: modified, Decision basis: debate A-003 and S-003 -->

Raised by: no card; debate A-003.

Debate confidence: 92% (A-003). <!-- Source: debate-transcript.md Scoring Matrix A-003, Change #7, Disposition: preserved-exact -->

Citations:
- Plan line 28 (plan:28), Task 1's named reads [debate]. <!-- Source: debate R1-V3 (A-003) → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219-1233`, section 11.3 [debate]. <!-- Source: debate R1-V3 and orchestrator verification after Round 1 → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1227`, the computed rule [debate]. <!-- Source: refactor plan Change 7 (line 1227) and orchestrator verification after Round 1 → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `src/superclaude/agents/confidence-calibrator.md:6`, `model: sonnet` [debate]. <!-- Source: debate R1-V3 → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:139`, a copy of the rule, not a second caller [debate]. <!-- Source: debate R2-V1 and R2-V3 → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:344`, which filters the calibrator pick without naming the agent [debate]. <!-- Source: debate R2-V3 → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:619`, which pairs the name with "calibrator-model" [debate]. <!-- Source: refactor plan Change 7 (SKILL.md:619) and invariant-probe INV-004 (`:619`) → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `.dev/reflect/pre-tiersScope-20261201065454/artifacts/calibration.yaml:30`, this run's calibration as opus [debate]. <!-- Source: debate R2-V3 → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->
- `source.md:17`, which does not name section 11.3 [debate]. <!-- Source: refactor plan Change 7 → M7 citation, Change #7, Disposition: modified, Decision basis: debate A-003 -->

Fix: Task 1 also reads and cites section 11.3 and its copy at `refs/reflection-rubric.md:139`, and treats a computed or distant model choice as a per-call model, not "none found". <!-- Source: debate R1-V3 (add §11.3 to Task 1's named reads) + refactor plan Change 7 → M7 fix, Change #7, Disposition: merged-from-multiple, Decision basis: debate A-003 -->

Probe cross-reference: probe note INV-004 shows that Task 1's criteria would not check this read; see Probe notes. <!-- Source: adversarial/invariant-probe.md INV-004 → M7 cross-reference, Change #7, Disposition: modified, Decision basis: refactor plan Change 7 (one pointer sentence) -->

### M8. Note: Task 1 leaves no record of the spec's re-check of retry.md lines 187 and 189

<!-- Source: V3 F8 (base) + V2 F2 (record point, evidence) → M8, Change #8, Disposition: merged-from-multiple, Decision basis: debate C-003 (unanimous Note, 95%) and A-002 (QUALIFY by all three); V2 withdrew Blocking (Missing) (R2 response 2) -->

Grade: Note. The substance is met; only the record is missing. <!-- Source: V3 F8 grade + V2 R2 (accepts Note) → M8 grade, Change #8, Disposition: merged-from-multiple, Decision basis: debate C-003 and A-002 -->

Statement: source.md:17 says "read these, re-check them" for `src/superclaude/skills/sc-implement-protocol/refs/retry.md` lines 187 and 189; plan:28 does not name them. Substance is met: retry.md is under `src/superclaude/skills`, which Task 1 sweeps, it names none of the 12 (Grep: 0 matches), and lines 187-189 are the adviser launch rules for `implement-retry-adviser` (already `inherit`). What is missing is the record. The plan also adds the plugin skills and commands folders to the sweep; that only finds more, so it is harmless. <!-- Source: V2 F2 (record point) + V3 F8 (adviser lines; second sentence kept) + diff-analysis live check (no name of the 12 in retry.md) → M8 statement, Change #8, Disposition: merged-from-multiple, Decision basis: debate C-003 and A-002 -->

What changes if corrected: the inventory records that the lines were read and concern only the adviser. <!-- Source: V2 F2 What changes if corrected, narrowed by refactor plan Change 8 → M8, Change #8 #11, Disposition: modified, Decision basis: debate C-003 and S-003 -->

Raised by: V2 F2, V3 F8. Folds A-002.

Debate confidence: 95% (C-003). <!-- Source: debate-transcript.md Scoring Matrix C-003, Change #8, Disposition: preserved-exact -->

Citations:
- `source.md:17`, "read these, re-check them" [V2, V3]. <!-- Source: V2 F2 + V3 F8 → M8 citation, Change #8, Disposition: merged-from-multiple, Decision basis: debate C-003 -->
- Plan line 28 (plan:28), Task 1's named reads [V2]. <!-- Source: V2 F2 → M8 citation, Change #8, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187`, `:189`, the adviser launch rules [V3]. <!-- Source: V3 F8 (lines 187 and 189) → M8 citation, Change #8, Disposition: preserved-exact -->
- `.dev/reflect/pre-tiersScope-20261201065454/artifacts/coverage-matrix.md:18` [V2]. <!-- Source: V2 F2 → M8 citation, Change #8, Disposition: preserved-exact -->

Fix: one line in Task 1 that records the re-check. <!-- Source: refactor plan Change 8 ("one line in Task 1") → M8 fix, Change #8, Disposition: modified, Decision basis: debate C-003 -->

### M9. Note: the developer guide's model-line sentence is stale and outside both edit lists

<!-- Source: V3 F5 (base), grade lowered Medium to Note → M9, Change #9, Disposition: modified, Decision basis: debate C-007 (unanimous Note after Round 2, 92%); V3 conceded (R2 response 2) -->

Grade: Note. The file is outside both edit lists and was already wrong before this plan. <!-- Source: V3 F5 ("Medium (follow-up)") → M9 grade, Change #9, Disposition: modified, Decision basis: debate C-007 -->

Statement: The developer guide says the policy test allows only `opus`, `sonnet`, `haiku` or `inherit` in agent files, apart from the issue workers. It was already out of date since pull request 935. After this change, 12 ordinary agents contradict it directly. Why it was already wrong before this plan: ordinary agents may name gateway IDs (`tests/skills/test_model_alias_policy.py:159-161`), and its example `claude-gw-tier3` is none of the worker pins (docs:43). The file is outside source.md:25 and plan:21, so the plan cannot fix it. <!-- Source: V3 F5 statement + debate R2-V3 response 2 (test:159-161; docs:43) → M9 statement, Change #9, Disposition: modified, Decision basis: debate C-007 -->

What changes if corrected: nothing in the plan; a follow-up line in the pull request or a backlog issue. <!-- Source: refactor plan Change 9 integration point → M9 What changes if corrected, Change #9 #11, Disposition: modified, Decision basis: debate C-007 and S-003 -->

Raised by: V3 F5.

Debate confidence: 92% (C-007). <!-- Source: debate-transcript.md Scoring Matrix C-007, Change #9, Disposition: preserved-exact -->

Citations:
- `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414` [V3]. <!-- Source: V3 F5 → M9 citation, Change #9, Disposition: preserved-exact -->
- `tests/skills/test_model_alias_policy.py:159-161`, ordinary agents may name gateway IDs [debate]. <!-- Source: debate R2-V3 response 2 → M9 citation, Change #9, Disposition: modified, Decision basis: debate C-007 -->
- `docs/reference/model-aliases.md:43`, the worker pins [debate]. <!-- Source: debate R2-V3 response 2 → M9 citation, Change #9, Disposition: modified, Decision basis: debate C-007 -->
- `source.md:25`, the spec's edit list [debate]. <!-- Source: debate R2-V3 response 2 → M9 citation, Change #9, Disposition: modified, Decision basis: debate C-007 -->
- Plan line 21 (plan:21), the plan's edit list [debate]. <!-- Source: debate R2-V3 response 2 → M9 citation, Change #9, Disposition: modified, Decision basis: debate C-007 -->

Fix: none inside the plan. Record a follow-up line in the pull request or a backlog issue. V3 F5 gave no fix text. <!-- Source: refactor plan Change 9 ("a follow-up line in the pull request or a backlog issue") → M9 fix, Change #9, Disposition: modified, Decision basis: debate C-007 -->

### M10. Note: Task 1 could adapt the part-1 sweep script

<!-- Source: V3 F9 (base), claim corrected → M10, Change #10, Disposition: modified, Decision basis: debate C-013 (unanimous Note, 90%); V3 conceded "adapt, not rerun" (R1 concession 4, R2 response 5) -->

Grade: Note (reuse). <!-- Source: V3 F9 grade → M10 grade, Change #10, Disposition: preserved-exact -->

Statement: Task 1 writes a new sweep script. `.dev/issues/916/sweep-callers.sh:2-5` lists the 32 agents moved to `inherit` (not the 12), searches only skills and commands Markdown with a same-line "model" filter and a fixed `cd` (line 1); its regex can be copied, the script cannot be rerun as is. V3 named the adaptation: the 12 names plus `src/superclaude/cli`. <!-- Source: V3 F9 ("already runs the same per-name sweep" replaced) + debate R2-V3 response 5 → M10 statement, Change #10, Disposition: modified, Decision basis: debate C-013 -->

What changes if corrected: less new code in Task 1; no behaviour changes. <!-- Source: refactor plan Change 10 integration point → M10 What changes if corrected, Change #10 #11, Disposition: modified, Decision basis: debate C-013 and S-003 -->

Raised by: V3 F9.

Debate confidence: 90% (C-013). <!-- Source: debate-transcript.md Scoring Matrix C-013, Change #10, Disposition: preserved-exact -->

Citations:
- `.dev/issues/916/sweep-callers.sh:2-5` [V3]. <!-- Source: V3 F9 → M10 citation, Change #10, Disposition: preserved-exact -->
- `.dev/issues/916/sweep-callers.sh:1`, the fixed `cd` [debate]. <!-- Source: refactor plan Change 10 and debate R2-V3 response 5 → M10 citation, Change #10, Disposition: modified, Decision basis: debate C-013 -->

Fix: Task 1 copies the script's regex and adapts it with the 12 names plus `src/superclaude/cli`, instead of rerunning the script. <!-- Source: V3 F9 ("could be reused with the 12 names plus `src/superclaude/cli`") → M10 fix, Change #10, Disposition: modified, Decision basis: debate C-013 ("adapt", not "rerun") -->

## Folded or not carried

<!-- Source: adversarial/debate-transcript.md "Rejected or not carried" + refactor plan "Changes NOT Being Made", Change #12, Disposition: merged-from-multiple, Decision basis: debate Round 2 concessions and Scoring Matrix -->
- V1 F1's looser fix (add bare `waiting for` to the pattern): not carried. V3's pattern keeps the issue-932 anchor; V1 conceded (R2 response 3). V1 F1's "borderline Medium" hedge: withdrawn (A-001 accepted by all three). V1 F1 itself is folded into M1.
- V1 F2's spec attribution (that source.md:25 also excludes `tiers.md`): false; source.md:25 allows `src/superclaude/`. V1 conceded. The finding survives in M2, re-attributed to the plan (X-001).
- V1 F3's claim that the plan carries "behaviour does not change": false; the plan has no such sentence, which is at source.md:7 (X-002). Its claim that the 12 "fail" outside a tier workspace: unsupported; the cited evidence covers issue workers and judges only. V1 withdrew both. The finding survives in M6 as a spec-premise caveat.
- The `consumer-unknown` tag on V1 F3 (and on V3 F4, the base of M6): not carried. The consumer is Task 8's docs rewrite; the calibrator called the tag misapplied.
- V1 F4 (Task 7 "line 186"): rejected. test:186 is the function's `def`; plan:91 says "directly after" the function. V1 conceded (C-009, X-003).
- V1 F5 (the spec's stale "150" not flagged): rejected. The plan already uses the live line 194; source.md:18 gives 150 "at the time of writing". V1 conceded (C-010).
- V1 F6 (Task 6's `tools:` warning does not match): rejected. "or other keys" is true for all 20 copies (`category:`, `disallowedTools:`). V1 conceded (C-011).
- V2 F1's Blocking (Decision) grade: withdrawn by its advocate; Medium (M4, C-002).
- V2 F2's Blocking (Missing) grade: withdrawn by its advocate; Note (M8, C-003).
- V2 F3 (coverage matrix had no edit-location row): resolved by coverage-matrix INF-019; it concerns the review's own record, not the plan. Its sub-claim that the plan "does preserve this restriction" is false: plan:21 is narrower than source.md:25 (C-012, X-001).
- V3 F2's line 45: dropped. It is true in its allow-list context (docs:41-45); the plan leaves those entries alone (C-006).
- V3 F5's Medium grade: lowered to Note (M9, C-007). Outside both edit lists and pre-existing.
- V3 F7's reasoning that a future README always compares None with None: conditional. Its Note grade moved to Medium; M4 replaces V3 F7 (C-002).
- V3 F9's claim that the part-1 script runs "the same per-name sweep": wrong on names, folders and filter. Kept as a Note to adapt it (M10, C-013).

## Probe notes (raised by no card)

<!-- Source: adversarial/invariant-probe.md (Round 2.5 fault-finder), not a card, Change #13, Disposition: modified (IDs and one-line statements only), Decision basis: refactor plan Change 13 -->
These are not findings. No card raised them, so they carry no grade. The invariant gate is blocked by INV-014: depth is standard, so there is no Round 3, and no person is present in this run to accept the risk, so INV-014 stays open. The full table is in `adversarial/invariant-probe.md`.

- INV-014 (HIGH, unaddressed): with M1's corrected pattern, Task 8's check still passes if docs:194 loses only ", after issue #932", if docs:3 loses only its "keep that alias until ..." clause, or if all four sentences are deleted. There is no positive check that the page says the 12 name `claude-gw-tier1b` or cites PR 983 (plan:104 requires both), and a bare `claude-gw-tier1b` grep passes already (docs:12, :43).
- INV-004 (MEDIUM, unaddressed): Task 1's acceptance criteria check neither the inventory's completeness nor the reads M7 adds (plan:33 checks script-inventory agreement only; plan:32 checks only the section 7.1 citation).
- INV-005 (MEDIUM, unaddressed): narrows M6. Inside a tier workspace an owner without tier1b (the Member rule, source.md:30) does not get `sonnet` replaced by tier 1b (docs:7, :17), so the boundary is "an owner whose role includes tier1b", not "inside a tier workspace".
- INV-009 (MEDIUM, unaddressed): `test_tier_ids_appear_only_in_allowed_paths` (test:228-243, allowed paths :46-56) fails any `claude-gw-` text under `skills/sc-cleanup-audit-protocol/` or `commands/`, so M2's fix must use words such as "tier 1b".
- INV-010 (MEDIUM, unaddressed): Task 3's criterion says "the only test line changed is the audit-scanner assertion and its docstring" (plan:52), so the guard part of M2 cannot be fixed inside Task 3 as written.
- INV-011 (MEDIUM, unaddressed): Task 10 stages only the listed paths (plan:123) and its staged-set check reads only the two agent folders (plan:128), so widening plan line 21 alone would leave skill and command edits unstaged while every check passes.
- LOW items, all unaddressed: INV-001, INV-002, INV-003, INV-006, INV-007, INV-008, INV-012, INV-013. See the full table.

## What the cards checked

<!-- Source: union of the V1, V2 and V3 "Checked, no defect" sections (V3's list in full), Change #14, Disposition: merged-from-multiple, Decision basis: refactor plan Change 14 -->
- Agent counts [V3]: the 12 `model: sonnet` sources each have exactly one `model:` line. The counts of 32 `inherit` sources and 52 agent files with a model line are right, and the final staged count of 33 (12 + 1 + 20) is right. <!-- Source: V3 checked section, Change #14, Disposition: preserved-exact -->
- Agent counts [V1]: exactly the 12 named source agents say `model: sonnet`; no other file under `src/superclaude/agents` does. The rest of the 52 agents are 32 `inherit`, 2 `opus` and 6 pins (3 workers, 3 judges). The plugin directory has 22 `.md` files: the 20 named in Task 6, plus `implement-retry-adviser` (already `inherit`) and `workflow-reviser` (`sonnet`). <!-- Source: V1 checked section, Change #14, Disposition: preserved-exact -->
- Agent counts [V2]: repository searches found exactly the 12 named source agents on `sonnet`, and 22 plugin copies: 20 without a model line plus the two existing model-bearing copies. The 33-file staged-agent arithmetic is correct. <!-- Source: V2 checked section, Change #14, Disposition: preserved-exact -->
- Task 10 arithmetic [V1]: "12 + 21"; the rest of V1's checked list was truncated in transport after this point. <!-- Source: V1 checked section, Change #14, Disposition: preserved-exact -->
- Parity test after Tasks 2 to 6 [V3]: the test would pass. `plugins/superclaude/agents/` holds 22 `.md` files plus `__init__.py` and no README, and every plugin file has a source with the same name. All plugin files use plain line endings and start with `---`. Only `implement-retry-adviser` (inherit) and `workflow-reviser` (sonnet) have a model line today. All 20 sources named in Task 6 say `inherit`, and no file on either side has a nested `model:` key that `_frontmatter_model` could misread. <!-- Source: V3 checked section, Change #14, Disposition: preserved-exact -->
- Tests the plan changes [V3]: the only test asserting `sonnet` for these agents is test_model_alias_policy.py:325, which the plan handles. The two byte-equality tests (for `workflow-reviser` and `implement-retry-adviser`) are handled. <!-- Source: V3 checked section, Change #14, Disposition: preserved-exact -->
- Tests the plan changes [V2]: the named focused test files and Makefile targets exist. The audit-scanner assertion is still `sonnet`, and Task 3 changes it in the same batch. Existing tests enforce byte equality for the workflow-reviser and retry-adviser plugin copies, and the plan includes those checks. <!-- Source: V2 checked section, Change #14, Disposition: preserved-exact -->
- Other tests [V3]: the `pm-agent` allow-list in test_review_severity_rule.py matches by line text, not line number, so an added frontmatter line does not break it. The `pm-agent` checks in test_help_text_fixes.py are also unaffected. `test_tier_ids_appear_only_in_allowed_paths` scans `src/` only, and `src/superclaude/agents/` is allowed there. <!-- Source: V3 checked section, Change #14, Disposition: preserved-exact -->
- Install and sync [V3]: no hash of any of these agent files is pinned. The install code and `scripts/build_superclaude_plugin.py` do not read model lines or compare plugin copies with sources, and `make verify-sync` compares `src/` with `.claude/` only. <!-- Source: V3 checked section, Change #14, Disposition: preserved-exact -->
- Line numbers [V3]: the plan's line numbers are right: test lines 325 and 186, doc lines 3, 33, 50 and 194 (the plan rightly replaced the spec's stale 150 with 194). Every test folder the plan names exists. <!-- Source: V3 checked section, Change #14, Disposition: preserved-exact -->
- Line numbers [V2]: the stale final documentation sentence is at line 194, not the spec's historical line 150; the plan correctly uses 194. <!-- Source: V2 checked section, Change #14, Disposition: preserved-exact -->
- Scope [V2]: the live proof and pull-request work are explicitly outside the plan, so their absence from its tasks is not a defect. <!-- Source: V2 checked section, Change #14, Disposition: preserved-exact -->

## Not checked

<!-- Source: V1 and V2 disclosures + base-selection.md judges (Completeness 1) + M6, Change #14, Disposition: merged-from-multiple, Decision basis: refactor plan Change 14 -->
- [V1] The card was truncated in transport after "12 + 21" in its checked section; its self-assessed confidence was not delivered.
- [V2] No commands or tests were run, and no files were changed; runtime results remain unverified.
- No card audited spec item 5 (Task 9, `blocker.md`; source.md:19, plan:110-117). Source: the judges, Completeness criterion 1 in `adversarial/base-selection.md`.
- The outcome for the 12 agents outside a tier workspace is UNVERIFIED (M6).
