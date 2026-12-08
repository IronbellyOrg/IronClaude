# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (reviewer-3 card, opus:refactorer), `variant-3-original.md`
- Incorporating strengths from: Variant 1 (sonnet:analyzer), Variant 2 (haiku:qa), and one debate outcome raised by no card (A-003)
- Planned changes: 14
- Risk level: Medium overall (Changes 2, 4 and 6 modify base findings; the rest are additive or carry text over)
- Output: one merged reviewer card, `/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/reflect/pre-tiersScope-20261201065454/adversarial/merged-card.md`, findings numbered M1 to M10 in this order: M1 Blocking; M2-M7 Medium; M8-M10 Note. Every finding has: grade (with the Blocking clause when Blocking), claim, evidence as file:line, "What changes if corrected", fix, "Raised by" (source findings folded), and debate confidence.
- Card tags in the merged card: V1 = reviewer-1, V2 = reviewer-2, V3 = reviewer-3. Grades come from the debate (`debate-transcript.md`, Scoring Matrix), not from the labels the reviewers used.
- Format of the merged card: follow the shape of the previous run's merged card, `/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/reflect/pre-issue916Ironbell-20261201041318/adversarial/merged-card.md` (provenance header, metadata lines, Verdict, Findings, Folded or not carried, Probe notes, What the cards checked, Not checked), with requirement-level provenance tags `<!-- Source: ..., Change #N, Disposition: ... -->` on every finding block and every citation line.

## Planned Changes

### Change 1: M1 Blocking (Decision) — Task 8's acceptance grep cannot see docs line 50 (from V3 F1, with V1 F1)
- **Source**: V3 F1 (base); V1 F1 (per-line account and independent corroboration)
- **Target**: Merged card, M1 (restructure: base text kept, V1's per-line note appended)
- **Rationale**: C-001 unanimous, 97%; A-001 accepted by all three advocates. V2 conceded it missed this (R1 and R2). V1 withdrew its "borderline Medium" hedge (R2 response 3).
- **Integration point**: Grade line: "Blocking (Decision). Affected action: the Task 8 acceptance check (plan line 107)." Claim: V3 F1 text. Add from V1 F1: lines 3 and 33 are caught by `keep that alias` and `until`, line 194 by `after issue #932`; line 50 ("waiting for issue #932") matches no part of the pattern. Evidence: plan:107; docs/reference/model-aliases.md:50; source.md:18 [V1, V3]; plan:104 names line 50 [debate]. What changes if corrected: the check then fails until line 50 is rewritten. Fix: V3's pattern `wait(s|ing)? for \[?issue #?932` (keeps the issue-932 anchor; V1's bare `waiting for` was looser, V1 conceded). Add one cross-reference sentence, not a grade change: "Probe note INV-014 (raised by no card) shows that even the corrected pattern still passes a partial rewrite of lines 3 or 194, or a deletion of the four sentences; see Probe notes." Raised by: V1 F1, V3 F1; folds A-001.
- **Risk**: Low — additive to base text.

### Change 2: M2 Medium — the plan narrows the spec's edit scope and leaves sentences it makes false (from V3 F3, with V1 F2)
- **Source**: V3 F3 (base); V1 F2 (`tiers.md:68`); debate Round 2 (full list of eight cleanup-audit lines)
- **Target**: Merged card, M2 (modify base: evidence list grows, fix added, V1's spec attribution dropped)
- **Rationale**: C-004 unanimous Medium, 93%; X-001 unanimous for V3 (source.md:25 allows `src/superclaude/`; plan:21 allows `src/superclaude/agents/` only). V1 conceded its claim that the spec also excludes `tiers.md` (R1 concession 3, R2 response 1). V3 conceded the undercount (R2 response 4).
- **Integration point**: Claim: plan line 21 narrows source.md:25; three groups of text under `src/superclaude/` become stale after Tasks 2 to 5 and cannot be fixed under the plan: (a) `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68` (only issue workers and judges pin a picker ID; "the other agent, skill and command files ... name an alias") [V1]; (b) eight cleanup-audit lines that call the audit agents "Sonnet": `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68, :95, :114`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md:77, :78, :79`, `src/superclaude/commands/cleanup-audit.md:46, :56` [V3 named 68, 95, 46; debate added the rest]; (c) the guard `tests/skills/test_model_alias_policy.py:323-330` checks only "Haiku", so it stays green [V3]. Keep V3's grade reason: tier 1b's first model is a Sonnet model in this workspace (docs:140), so (b) is stale rather than plainly false. What changes if corrected: the executor may fix these lines, or logs them as follow-up; no named check or decision changes. Fix (V3 F3 gave none; derived from the debate): either widen plan line 21 to the spec's `src/superclaude/` and name these files, or have the plan log them as follow-up. Add one sentence pointing to probe notes INV-009, INV-010 and INV-011 (the fix must not put picker-ID text in the cleanup-audit files, must not break Task 3's "only test line changed" criterion, and must widen Task 10's staging list too). Raised by: V1 F2, V3 F3; folds X-001.
- **Risk**: Medium — modifies the base finding (evidence list, fix, attribution).

### Change 3: M3 Medium — docs line 39 becomes false and Task 8 does not point at it (from V3 F2, line 45 removed)
- **Source**: V3 F2 (base)
- **Target**: Merged card, M3 (modify: line 45 removed)
- **Rationale**: C-006 unanimous Medium on line 39, 90%. V3 dropped line 45 in Round 2 (allow-list context, docs:41-45; the plan leaves those entries alone, plan:19); V1 and V2 agreed.
- **Integration point**: Claim: docs/reference/model-aliases.md:39 says the "cleanup-audit pin ... guards remain unchanged"; Task 3 changes that guard's assertion (plan:49; tests/skills/test_model_alias_policy.py:325); Task 8 points the executor only at lines 3, 33, 50 and 194 (plan:104) and its check cannot see line 39 (plan:107). What changes if corrected: the executor reads and rewrites line 39. Fix: add line 39 to Task 8's reading list. Note in one line that line 45 was dropped.
- **Risk**: Low.

### Change 4: M4 Medium — the parity test drops the spec's "(README excluded)" (from V2 F1, with V3 F7 facts)
- **Source**: V2 F1 (statement and "What changes if corrected"); V3 F7 (present-file facts)
- **Target**: Merged card, M4 (replaces V3 F7's Note and its reasoning)
- **Rationale**: C-002 majority 2 of 3 Medium, 72%. V2 withdrew Blocking (R2 response 1); V3 conceded F7's reasoning was conditional and moved to Medium (R2 response 1); V1 holds Note (recorded as a dissent).
- **Integration point**: Claim: source.md:16 says the new test covers every plugin agent copy "(README excluded)"; plan:91 compares every `plugins/superclaude/agents/*.md`. Facts: there is no plugin README today; `src/superclaude/agents/README.md` exists with no frontmatter; a plugin README with no frontmatter would compare None with None and pass, but one carrying a `model:` frontmatter line would fail, and plan:91 also fails a plugin file "whose source is missing" (`tests/skills/test_model_alias_policy.py:122-131`). What changes if corrected: the test skips `README.md` as the spec says. Fix: `path.name != "README.md"`, as the sibling test does (test:196, docstring :191). Dissent: the V1 advocate holds Note. Raised by: V2 F1, V3 F7.
- **Risk**: Medium — replaces a base finding's grade and reasoning.

### Change 5: M5 Medium — the parity test has no guard against finding zero files (from V3 F6)
- **Source**: V3 F6 (base)
- **Target**: Merged card, M5 (preserve)
- **Rationale**: C-008 unanimous Medium, 90%. V3 conceded in R1 that the convention is common, not universal (test:193-198 has no such check).
- **Integration point**: Keep V3 F6 text and evidence (plan:91 "hard-codes no count"; `tests/agents/test_tavily_tool_parity.py:51`). Change "The repo's other parity tests guard against this" to "Other tests in the repo guard against this (for example `tests/agents/test_tavily_tool_parity.py:51`)". What changes if corrected: a moved or renamed plugin folder makes the test fail instead of pass. Fix: `assert files`, checked on the list after any README skip (probe note INV-012).
- **Risk**: Low.

### Change 6: M6 Medium — the spec's "behaviour does not change" holds only in a tier workspace, and nothing says so (from V3 F4, with V1 F3)
- **Source**: V3 F4 (base); V1 F3 (plugin-user exposure)
- **Target**: Merged card, M6 (modify: V1's exposure appended; tag dropped)
- **Rationale**: C-005 unanimous Medium, 90%; X-002 for V3 (the plan has no such sentence; it is source.md:7). V1 withdrew "the plan carries over" and "fail" (R2 response 2). The `consumer-unknown` tag is not carried: the consumer is Task 8's docs rewrite.
- **Integration point**: Keep V3 F4's framing: a caveat about the spec's premise, not a plan-spec gap; the plan states no such sentence. Evidence: source.md:7; docs/reference/model-aliases.md:12, :17; the issue-worker stop at tests/skills/test_model_alias_policy.py:26-28 and src/superclaude/skills/sc-issue-protocol/refs/tiers.md:60 covers the issue workers and judges only. Outcome for the 12 outside a tier workspace: UNVERIFIED (no failure claimed). Add from V1: the plugin mirror `plugins/superclaude/agents/workflow-reviser.md` moves too, and plugin users are the group most likely outside a tier workspace. What changes if corrected: Task 8's rewrite states the limit, or the owner decides it need not. Fix: decide whether Task 8 states the limit. Add one sentence pointing to probe note INV-005 (the boundary is "an owner whose role includes tier1b", not "inside a tier workspace"). Raised by: V1 F3, V3 F4; folds X-002.
- **Risk**: Medium — modifies the base finding.

### Change 7: M7 Medium — Task 1's named reads omit the computed model choice for `confidence-calibrator` (debate A-003, raised by no card)
- **Source**: Debate, shared assumption A-003 (V3 advocate R1; all three advocates REJECT, Medium, in R2)
- **Target**: Merged card, M7 (new finding; label it "raised in the debate, not by a card")
- **Rationale**: A-003 unanimous, 92%. Orchestrator verified `sc-reflect-protocol/SKILL.md:1219-1233` after Round 1.
- **Integration point**: Claim: plan line 28 names `sc-reflect-protocol/SKILL.md` section 7.1 and the `workflow-reviser` start as required reads. Section 11.3 of the same skill (lines 1219-1233) picks a model class for `confidence-calibrator`, one of the 12 (`src/superclaude/agents/confidence-calibrator.md:6` says `model: sonnet`), by a computed rule (`LET calibrator_model_class ∈ {opus, sonnet, haiku, ...} \ reviewer_model_classes`, line 1227). The rule is copied at `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:139`; `SKILL.md:344` filters the calibrator pick without naming the agent; `SKILL.md:619` pairs the name with "calibrator-model". This run's calibration ran as opus (`.dev/reflect/pre-tiersScope-20261201065454/artifacts/calibration.yaml:30`). Neither source.md:17 nor plan:28 names section 11.3. UNVERIFIED: the literal Agent-call argument, and whether the proximity filter would keep the hit. What changes if corrected: the inventory records that tier 1b does not apply to `confidence-calibrator` on the reflect path. Fix: Task 1 also reads and cites section 11.3 and its copy at `refs/reflection-rubric.md:139`, and treats a computed or distant model choice as a per-call model, not "none found". Grade reason: plan:28 already says the list may be incomplete, and no later task reads the inventory's content. Add one sentence pointing to probe note INV-004 (Task 1's criteria would not check this read). Raised by: no card; debate A-003.
- **Risk**: Low — additive.

### Change 8: M8 Note — Task 1 leaves no record of the spec's re-check of retry.md lines 187 and 189 (from V3 F8, with V2 F2)
- **Source**: V3 F8 (base); V2 F2 (record point, evidence)
- **Target**: Merged card, M8 (modify: grade Note confirmed; V2's evidence added)
- **Rationale**: C-003 unanimous Note, 95%; A-002 QUALIFY by all three. V2 withdrew Blocking (Missing) (R2 response 2).
- **Integration point**: Claim: source.md:17 says "read these, re-check them" for `src/superclaude/skills/sc-implement-protocol/refs/retry.md` lines 187 and 189; plan:28 does not name them. Substance is met: retry.md is under `src/superclaude/skills`, which Task 1 sweeps, it names none of the 12 (Grep: 0 matches), and lines 187-189 are the adviser launch rules for `implement-retry-adviser` (already `inherit`). What is missing is the record. Keep V3's second sentence (the plugin skills and commands folders only widen the sweep). What changes if corrected: the inventory records that the lines were read and concern only the adviser. Fix: one line in Task 1. Evidence: source.md:17; plan:28; retry.md:187, :189; coverage-matrix.md:18 [V2]. Raised by: V2 F2, V3 F8; folds A-002.
- **Risk**: Low.

### Change 9: M9 Note — the developer guide's model-line sentence is stale and outside both edit lists (from V3 F5, grade lowered)
- **Source**: V3 F5 (base)
- **Target**: Merged card, M9 (modify: grade Medium to Note)
- **Rationale**: C-007 unanimous Note after Round 2, 92%; V3 conceded (R2 response 2).
- **Integration point**: Keep V3 F5's evidence (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414`). Add: already wrong before this plan (ordinary agents may name gateway IDs, tests/skills/test_model_alias_policy.py:159-161; its example `claude-gw-tier3` is none of the worker pins, docs:43); outside source.md:25 and plan:21, so the plan cannot fix it. What changes if corrected: nothing in the plan; a follow-up line in the pull request or a backlog issue.
- **Risk**: Low.

### Change 10: M10 Note — Task 1 could adapt the part-1 sweep script (from V3 F9, claim corrected)
- **Source**: V3 F9 (base)
- **Target**: Merged card, M10 (modify claim)
- **Rationale**: C-013 unanimous Note, 90%; V3 conceded "adapt, not rerun" (R1 concession 4, R2 response 5).
- **Integration point**: Replace "already runs the same per-name sweep" with: `.dev/issues/916/sweep-callers.sh:2-5` lists the 32 agents moved to `inherit` (not the 12), searches only skills and commands Markdown with a same-line "model" filter and a fixed `cd` (line 1); its regex can be copied, the script cannot be rerun as is. What changes if corrected: less new code in Task 1; no behaviour changes.
- **Risk**: Low.

### Change 11: Verdict line and per-finding "What changes if corrected" (from V2 form)
- **Source**: V2 verdict line and finding fields (S-001, S-003)
- **Target**: Merged card, Verdict section and every finding
- **Rationale**: S-001 and S-003 unanimous.
- **Integration point**: Verdict: "FAIL. One Blocking finding (M1). Six Medium (M2-M7) and three Note (M8-M10) findings do not block." Add that INV-014 (probe, HIGH, raised by no card) is open and blocks convergence. Every finding carries "What changes if corrected" (Changes 1-10 give the text).
- **Risk**: Low.

### Change 12: "Folded or not carried" section
- **Source**: debate-transcript.md "Rejected or not carried"
- **Target**: Merged card, new section after Findings
- **Integration point**: List every source finding not carried as its own M item, with the reason: V1 F4, V1 F5, V1 F6 rejected (each with its one-line reason); V1 F2's spec attribution, V1 F3's "plan carries" and "fail" claims and its `consumer-unknown` tag; V2 F1 and V2 F2 Blocking grades withdrawn; V2 F3 resolved by coverage-matrix INF-019 and its "the plan does preserve this restriction" sub-claim false; V3 F2's line 45; V3 F5's Medium grade; V3 F7's conditional reasoning; V3 F9's "same sweep" claim.
- **Risk**: Low.

### Change 13: "Probe notes (raised by no card)" section
- **Source**: invariant-probe.md
- **Target**: Merged card, new section
- **Integration point**: State that these are not findings, carry no grade, and that the invariant gate is blocked by INV-014 (depth standard, no Round 3, no person to accept the risk). One line each for INV-014 (HIGH), INV-004, INV-005, INV-009, INV-010, INV-011 (MEDIUM); list the LOW IDs (INV-001, -002, -003, -006, -007, -008, -012, -013) with a pointer to the table.
- **Risk**: Low.

### Change 14: "What the cards checked" and "Not checked"
- **Source**: the "Checked, no defect" sections of V1, V2, V3; V2's and V1's disclosures
- **Target**: Merged card, final two sections
- **Integration point**: Union of the three checked sections with card tags (V3's list in full; V1's counts, noting its list was truncated after "12 + 21"; V2's checks). Not checked: V1 truncated and its self-confidence not delivered; V2 ran no commands or tests; no card audited spec item 5 (Task 9, `blocker.md`) (judges, Completeness 1); the outcome for the 12 outside a tier workspace is UNVERIFIED.
- **Risk**: Low.

## Threshold and Anchor Preservation

Every number and named anchor below must appear in the merged card with its exact value, or carry a merge-log entry.

| Anchor | Source variant | Value | Target disposition |
|---|---|---|---|
| Task 8 grep line | V1, V3 | plan line 107 | preserved-exact (M1) |
| Unmatched docs line | V1, V3 | docs/reference/model-aliases.md:50, "waiting for issue #932" | preserved-exact (M1) |
| Lines caught by the pattern | V1 | 3, 33, 194 | preserved-exact (M1) |
| Fix pattern | V3 | `wait(s|ing)? for \[?issue #?932` | preserved-exact (M1) |
| V1's looser fix | V1 | add `waiting for` | dropped-with-rationale (V1 conceded; listed in Folded or not carried) |
| Spec line for item 4 | V1, V3 | source.md:18 | preserved-exact (M1) |
| Edit scope lines | V1, V3 | plan line 21; source.md:25 | preserved-exact (M2) |
| Stale tiers sentence | V1 | src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68 | preserved-exact (M2) |
| Cleanup-audit lines | V3 (3), debate (8) | SKILL.md:68, :95, :114; templates/final-report.md:77, :78, :79; commands/cleanup-audit.md:46, :56 | modified-with-rationale: V3 named 3, the debate verified 8 (R2-V3 response 4) |
| Haiku-only guard | V3 | tests/skills/test_model_alias_policy.py:323-330 | preserved-exact (M2) |
| Docs line 39 | V3 | docs/reference/model-aliases.md:39 | preserved-exact (M3) |
| Docs line 45 | V3 | docs/reference/model-aliases.md:45 | dropped-with-rationale (allow-list context; R2-V3 response 3) |
| Task 8 reading list | V3 | lines 3, 33, 50, 194 (plan:104) | preserved-exact (M3) |
| README clause | V2, V3 | source.md:16; plan:91 | preserved-exact (M4) |
| Sibling README skip | debate | tests/skills/test_model_alias_policy.py:196, :191 | preserved-exact (M4) |
| Non-empty guard precedent | V3 | tests/agents/test_tavily_tool_parity.py:51 | preserved-exact (M5) |
| Spec premise | V1, V3 | source.md:7 | preserved-exact (M6) |
| Docs tier-mode limits | V3, debate | docs/reference/model-aliases.md:12, :17 | preserved-exact (M6) |
| Issue-worker stop evidence | V1, V3 | tests/skills/test_model_alias_policy.py:26-28; tiers.md:60 | preserved-exact (M6), scoped to issue workers and judges |
| Section 11.3 | debate | sc-reflect-protocol/SKILL.md:1219-1233, :1227; refs/reflection-rubric.md:139; SKILL.md:344, :619; confidence-calibrator.md:6; calibration.yaml:30 | preserved-exact (M7) |
| retry.md lines | V2, V3 | retry.md:187, :189; source.md:17; plan:28; coverage-matrix.md:18 | preserved-exact (M8) |
| Developer guide line | V3 | SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414 | preserved-exact (M9) |
| Part-1 sweep script | V3 | .dev/issues/916/sweep-callers.sh:2-5 | preserved-exact (M10), claim corrected |
| Counts | V1, V2, V3 | 12 `sonnet` sources; 32 `inherit`; 2 `opus`; 6 pins; 52 agents with a model line; 22 plugin `.md` files; 20 copies gaining a line; 33 staged agent files | preserved-exact (What the cards checked) |
| Calibrated confidence | calibration.yaml | V1 0.60, V2 0.73, V3 0.82 | preserved-exact (metadata) |
| Debate confidence per point | debate-transcript.md | C-001 97%, C-004 93%, C-006 90%, C-002 72%, C-008 90%, C-005 90%, A-003 92%, C-003 95%, C-007 92%, C-013 90% | preserved-exact (each finding) |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001 | V1's fix: add bare `waiting for` | V3's pattern keeps the issue-932 anchor; V1 conceded (R2-V1 response 3) |
| C-001 | V1's "borderline Medium" | A-001 accepted by all three; V1 withdrew the hedge |
| C-004 / X-001 | V1: the spec also excludes `tiers.md` | false: source.md:25 allows `src/superclaude/`; V1 conceded |
| C-004 / X-001 | V2 F3: the plan "does preserve this restriction" | false: plan:21 is narrower; V2 conceded |
| C-005 / X-002 | V1: the plan carries "behaviour does not change"; the 12 "fail" | the plan has no such sentence; failure unverified; V1 withdrew both |
| C-005 | V1's `consumer-unknown` tag | the consumer is Task 8's docs rewrite; calibrator called the tag misapplied |
| C-003 | V2: Blocking (Missing) | substance covered by the sweep; V2 withdrew |
| C-002 | V2: Blocking (Decision) | no present file or named outcome rests on it; V2 withdrew; Medium kept |
| C-009 / X-003 | V1 F4: Task 7 "line 186" is wrong | line 186 is the `def`; V1 conceded; rejected |
| C-010 | V1 F5: spec's stale 150 not flagged | the plan already uses 194; V1 conceded; rejected |
| C-011 | V1 F6: Task 6's `tools:` warning does not match | "or other keys" is true; V1 conceded; rejected |
| C-012 | V2 F3: coverage matrix lacks an edit-location row | resolved by INF-019; about the review's own record, not the plan |
| C-007 | V3 F5 graded Medium | outside both edit lists and pre-existing; all three advocates Note |
| C-006 | V3 F2 line 45 | true in its allow-list context; V3 dropped it |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | M1 loses V1's per-line account | Revert to V3 F1 text |
| 2 | Medium | Evidence list or attribution wrong in M2 | Revert to V3 F3 plus V1 F2 as separate items |
| 3 | Low | Line 45 reappears | Revert to V3 F2 with line 45 marked dropped |
| 4 | Medium | M4 keeps V3 F7's conditional reasoning | Revert to V2 F1 text with grade Medium |
| 5 | Low | Wording change lost | Keep V3 F6 verbatim |
| 6 | Medium | V1's withdrawn claims leak into M6 | Revert to V3 F4 text |
| 7 | Low | A finding raised by no card is mislabelled as a card finding | Move M7 to Probe notes |
| 8-10 | Low | Grade or claim not updated | Revert to base text with grade from the scoring matrix |
| 11-14 | Low | Missing section | Add the section from the transcript |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-01T08:06:33Z
