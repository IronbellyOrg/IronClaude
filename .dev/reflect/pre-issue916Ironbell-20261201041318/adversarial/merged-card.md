<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (reviewer-3, opus:refactorer) -->
<!-- Merge date: 2026-12-01 -->

merge_method: adversarial
cards_merged: reviewer-1 (V1, sonnet:analyzer), reviewer-2 (V2, haiku:qa), reviewer-3 (V3, opus:refactorer)
base_card: reviewer-3
debate_depth: standard
convergence_diff_points: 1.00
convergence_status: BLOCKED_BY_INVARIANTS (INV-001)
calibration_weights: {reviewer-1: 0.80, reviewer-2: 0.72, reviewer-3: 0.79}

# Merged card: plan audit for issue 916

Card tags: V1 = reviewer-1, V2 = reviewer-2, V3 = reviewer-3. The tag after a citation names the card or cards that gave it. Grades come from the debate, not from the labels the reviewers chose.

## Verdict

FAIL. One Blocking finding (M1). The other four surviving findings are Medium (M2, M3) or Note (M4, M5). All three cards return FAIL on the same Task 1 defect. Reviewer-3 adds that the 32 files are the right ones, the order works, and the only plugin mirror check is handled. <!-- Source: V3 verdict (base) + V1 verdict + V2 verdict, Change #9, Disposition: merged-from-multiple -->

## Findings

### M1. Blocking (Decision): Task 1 requires a false caller-override inventory
<!-- Source: V3 F1 (base) restructured with V1 F1 and V2 F1, V1 F2 folded in, live-proof clause removed, Change #1 #2 #7, Disposition: merged-from-multiple -->

Grade: Blocking (Decision). Correcting the text changes a required acceptance check. <!-- Source: V1 F1 + V2 F1 + V3 F1 (all grade it Blocking (Decision)); debate C-001 and A-001, Change #1, Disposition: merged-from-multiple -->

Statement: Task 1 requires the inventory file to say that only `merge-executor` among the 32 has a caller that can override the new `model: inherit` line. That is false. Two more of the 32, both in Task 5, have callers that pass a per-call model, and a per-call model beats frontmatter `inherit`. First, `implement-retry-adviser`: the retry protocol selects this agent type; on the primary ladder the call's `model` is `opus` for every adviser, on the fallback ladder it is the rung's own alias, and `launch` is the Agent `model` value actually passed. Second, `troubleshoot-analyst`: the troubleshoot skill spawns it and says to preserve its model override, and its `--models` flag is a per-tier model override (for example, `hypothesis:opus` forces all hypothesis agents to opus). The inventory missed both because its Grep covered only literal `model: "<alias>"` text, and these callers pass the model as a computed value. <!-- Source: V1 F1 (counterexamples), V1 F2 (why missed), V2 F1, V3 F1, Change #1 #2, Disposition: merged-from-multiple -->

Consequence: the executor either writes a false "no other override" sentence or fails the check. The acceptance check would pass while stating something false. The inventory is wrong about 2 of the 32 changed agents. Spec item (5) requires this pre-edit caller-override inventory, and the coverage matrix marks INF-008 covered, so an incomplete inventory is treated as satisfying the requirement. <!-- Source: V3 F1 consequence (live-proof clause removed) + V1 F1 + V2 F1, Change #1 #7, Disposition: merged-from-multiple -->

Raised by: reviewer-1 F1, reviewer-2 F1, reviewer-3 F1. M1 also folds reviewer-1 F2 (Medium, method gap) into its fix. Reviewer-3 listed the same gap as "not finished" in its checked section.

Debate confidence: 91% (C-001). The three cards' citation sets were reconciled at 89% (X-001). The folded method clause carries 64% (C-002).

Citations (as given by the cards):
- Plan line 32, the second acceptance bullet of Task 1 [V2, V3]. Reviewer-1 quotes the same bullet without a line number. <!-- Source: V2 F1 + V3 F1 (+ V1 F1 quote), Change #1, Disposition: merged-from-multiple -->
- Plan line 28, the caller list [V3]. <!-- Source: V3 F1, Change #1, Disposition: preserved-exact -->
- `artifacts/codegraph-grounding.md:22-26`, where the claim sits [V1, V3]. <!-- Source: V1 F1 + V3 F1, Change #1, Disposition: merged-from-multiple -->
- The review brief, where the claim also sits; no line given [V1]. <!-- Source: V1 F1, Change #1, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187` [V1, V2]: the adviser's per-call `model` is `opus` on the primary ladder and the rung's own alias on the fallback ladder. Direct evidence. <!-- Source: V1 F1 + V2 F1, Change #1, Disposition: merged-from-multiple -->
- `src/superclaude/skills/sc-implement-protocol/refs/retry.md` line 189 [V1]: `launch` is the Agent `model` value actually passed. Direct evidence. <!-- Source: V1 F1, Change #1, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-implement-protocol/refs/retry.md:172`, `:176-179` [V3]: advisers launch on `opus` or their rung's alias. Direct evidence. <!-- Source: V3 F1, Change #1, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-implement-protocol/refs/retry.md:71` [V3]: indirect context only; this line does not state the override rule itself. <!-- Source: V3 F1, Change #1, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-implement-protocol/refs/retry.md:100` [V2]: shows only that the `implement-retry-adviser` agent type is selected, not the model override. <!-- Source: V2 F1, Change #1, Disposition: preserved-exact -->
- `docs/reference/model-aliases.md:180` [V3]: confirms the adviser override. <!-- Source: V3 F1, Change #1, Disposition: preserved-exact -->
- `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:406` [V1, V3]: "preserve its ... model override". <!-- Source: V1 F1 + V3 F1, Change #1, Disposition: merged-from-multiple -->
- `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:414` [V1, V3]: "If `--models` overrides per-tier, apply". <!-- Source: V1 F1 + V3 F1, Change #1, Disposition: merged-from-multiple -->
- `SKILL.md:39` in the troubleshoot skill [V1]; the card gives no description of this line. <!-- Source: V1 F1, Change #1, Disposition: preserved-exact -->
- `src/superclaude/commands/troubleshoot.md:55` [V1, V3]: defines `--models` as a "Per-tier model override". <!-- Source: V1 F1 + V3 F1, Change #1, Disposition: merged-from-multiple -->
- Spec item (5) and coverage-matrix row INF-008; no line given [V2]. <!-- Source: V2 F1, Change #1, Disposition: preserved-exact -->

Fix: In Task 1, list all three agents (`merge-executor`, `implement-retry-adviser`, `troubleshoot-analyst`) with caller file and line, and add both new callers to plan line 28. Change plan line 32 to name the three. The bullet says the list comes from a per-agent-name sweep and may be incomplete. The residual environment-variable risk line stays. Method (folded from reviewer-1 F2): Task 1 should require a per-agent caller check, not a pattern Grep, because a Grep for literal `model: "<alias>"` text cannot see a model passed as a computed value. <!-- Source: V3 F1 fix (lines 28 and 32) + V1 F1 fix (three agents, may be incomplete) + V1 F2 method clause, Change #1 #2, Disposition: merged-from-multiple -->

### M2. Medium: Task 11's test run leaves out tests that read the changed agent files
<!-- Source: V3 F2 (base), Change #3, Disposition: modified (statement preserved exact, one annotation added) -->

Grade: Medium. The gap is real but not blocking: no break was shown, and CI runs the full suite. <!-- Source: V3 F2 grade; debate C-003 (3 of 3 KEEP Medium), Change #3, Disposition: preserved-exact -->

Statement: Plan line 132 (Task 11 test run) covers only `tests/skills`, `tests/agents`, `tests/commands`. About 16 files in `tests/audit/` read `rf-qa.md`, `rf-qa-qualitative.md`, `rf-team-lead.md`, `rf-analyst.md` and their `.claude/agents/` copies; `tests/troubleshoot/test_diagnostic_worker_contract.py:33-43` checks the `troubleshoot-analyst` frontmatter; `tests/unit/test_cli_install.py`. Spot checks show no break (`test_severity_floor_unweakened.py:145-151`, `test_dnsp_all_agents_fail_bypass.py:376-394` find text by heading/anchor; `assert_profile` accepts an extra key). A break would first show in CI, which runs the full suite (`.github/workflows/test.yml:47`). <!-- Source: V3 F2, Change #3, Disposition: preserved-exact -->

Annotation from the debate (not a new citation): "about 16 files" is approximate. One advocate counted 17 files naming agent paths; the judges counted 15 test files. A break was not shown. <!-- Source: debate C-003 via refactor plan, Change #3, Disposition: modified -->

Raised by: reviewer-3 F2.

Debate confidence: 72% (C-003).

Citations (as given by the cards):
- Plan line 132 [V3]. <!-- Source: V3 F2, Change #3, Disposition: preserved-exact -->
- `tests/troubleshoot/test_diagnostic_worker_contract.py:33-43` [V3]. <!-- Source: V3 F2, Change #3, Disposition: preserved-exact -->
- `tests/unit/test_cli_install.py`; no line given [V3]. <!-- Source: V3 F2, Change #3, Disposition: preserved-exact -->
- `test_severity_floor_unweakened.py:145-151` [V3]. <!-- Source: V3 F2, Change #3, Disposition: preserved-exact -->
- `test_dnsp_all_agents_fail_bypass.py:376-394` [V3]. <!-- Source: V3 F2, Change #3, Disposition: preserved-exact -->
- `.github/workflows/test.yml:47` [V3]. <!-- Source: V3 F2, Change #3, Disposition: preserved-exact -->

Fix: Reviewer-3 gave no fix text. Its finding points to one: the Task 11 run at plan line 132 should also cover the tests that read the changed agent files, for example by running the full suite as CI does. <!-- Source: derived from the V3 F2 statement (no card fix text), Change #3, Disposition: modified -->

### M3. Medium: the plan's local checks skip the CI format check
<!-- Source: V3 F3 (base), Change #4, Disposition: preserved-exact -->

Grade: Medium. The new test code could pass every plan check and still fail CI on formatting. <!-- Source: V3 F3 grade; debate C-004 (3 of 3 KEEP Medium), Change #4, Disposition: preserved-exact -->

Statement: Plan lines 104 and 132. CI runs `ruff format --check src/ tests/` (`.github/workflows/test.yml:106`; pre-commit hook `.pre-commit-config.yaml:126-134`); the plan runs only `make lint` (`ruff check .`, `Makefile:48-50`), which does not check formatting. The new test could pass every plan check and fail CI on formatting. <!-- Source: V3 F3, Change #4, Disposition: preserved-exact -->

Raised by: reviewer-3 F3.

Debate confidence: 85% (C-004).

Citations (as given by the cards):
- Plan lines 104 and 132 [V3]. <!-- Source: V3 F3, Change #4, Disposition: preserved-exact -->
- `.github/workflows/test.yml:106` [V3]. <!-- Source: V3 F3, Change #4, Disposition: preserved-exact -->
- `.pre-commit-config.yaml:126-134` [V3]. <!-- Source: V3 F3, Change #4, Disposition: preserved-exact -->
- `Makefile:48-50` [V3]. <!-- Source: V3 F3, Change #4, Disposition: preserved-exact -->

Fix: Reviewer-3 gave no fix text. Its finding points to one: add the CI format check, `ruff format --check src/ tests/`, to the plan's local checks at plan lines 104 and 132. <!-- Source: derived from the V3 F3 statement (no card fix text), Change #4, Disposition: modified -->

### M4. Note: "Depends on" lines are incomplete for Tasks 6, 8 and 9
<!-- Source: V3 F4 (base) + V1 F3 appended, Change #5, Disposition: merged-from-multiple -->

Grade: Note. Form only: `/sc:implement` runs tasks in file order, so the gaps have no effect when the plan runs. <!-- Source: V3 F4 + V1 F3 (both Note); debate C-005 (3 of 3 MERGE Note), Change #5, Disposition: merged-from-multiple -->

Statement: Plan lines 75, 81, 97: "Depends on" lines are incomplete (Task 6 depends only on Task 1 but its `grep -L` check needs Tasks 2 to 5; Task 8 depends only on Task 6 but needs Tasks 2 to 6). `/sc:implement` runs tasks in file order (`sc-implement-protocol/SKILL.md:97`, `:115`), so no effect when run. <!-- Source: V3 F4, Change #5, Disposition: preserved-exact -->

In addition (reviewer-1 F3): Task 9 (`.md:108`) says `Depends on: Task 6` but names `test_every_agent_has_an_explicit_model_outcome`, which Task 8 creates. Practical effect small; the dependency should name Task 8. <!-- Source: V1 F3, Change #5, Disposition: preserved-exact -->

Raised by: reviewer-1 F3, reviewer-3 F4.

Debate confidence: 87% (C-005).

Citations (as given by the cards):
- Plan lines 75, 81, 97 [V3]. <!-- Source: V3 F4, Change #5, Disposition: preserved-exact -->
- `sc-implement-protocol/SKILL.md:97`, `:115` [V3]. <!-- Source: V3 F4, Change #5, Disposition: preserved-exact -->
- `.md:108`, Task 9 in the plan, as reviewer-1 gives it [V1]. <!-- Source: V1 F3, Change #5, Disposition: preserved-exact -->

Fix: Make each "Depends on" line name what the task needs. Task 6 names Tasks 1 to 5. Task 8 names Tasks 2 to 6. Task 9 names Task 8. <!-- Source: V3 F4 (what Tasks 6 and 8 need) + V1 F3 (Task 9 should name Task 8), Change #5, Disposition: merged-from-multiple -->

### M5. Note: Task 9's pointers into `docs/reference/model-aliases.md`
<!-- Source: V3 F5 (base) + V1 F4 appended, Change #6, Disposition: merged-from-multiple -->

Grade: Note. Neither point changes the line that Task 9 replaces. <!-- Source: V3 F5 + V1 F4 (both Note); debate C-006, Change #6, Disposition: merged-from-multiple -->

Statement: Plan line 110: Task 9 says to read "line 17" of `docs/reference/model-aliases.md` first; line 17 is about launcher tier access. Lines 3, 50, 150 mention issue 916's migration. Only the pointer is wrong. <!-- Source: V3 F5, Change #6, Disposition: preserved-exact -->

In addition (reviewer-1 F4): `docs/reference/model-aliases.md:3`, `:50`, `:150` also say issue 916 owns migration; they stay true after the change. Task 9's acceptance wording "no longer says issue 916 'owns migration'" should be pinned to line 33. <!-- Source: V1 F4, Change #6, Disposition: preserved-exact -->

Dispute: the reviewer-2 advocate holds that "read line 17 first" is a contextual-reading instruction and that the replacement target (line 33) is correct, while the reviewer-1 and reviewer-3 advocates hold that the pointer is unrelated to the edit; all agree it has no effect on the replaced line. <!-- Source: debate C-006 via refactor plan, Change #6, Disposition: modified -->

Raised by: reviewer-1 F4, reviewer-3 F5.

Debate confidence: 86% (C-006).

Citations (as given by the cards):
- Plan line 110 [V3]. <!-- Source: V3 F5, Change #6, Disposition: preserved-exact -->
- `docs/reference/model-aliases.md` line 17 [V3]. <!-- Source: V3 F5, Change #6, Disposition: preserved-exact -->
- `docs/reference/model-aliases.md` lines 3, 50, 150 [V3]; `docs/reference/model-aliases.md:3`, `:50`, `:150` [V1]. <!-- Source: V3 F5 + V1 F4, Change #6, Disposition: merged-from-multiple -->
- `docs/reference/model-aliases.md:33`, the line the acceptance wording should be pinned to [V1]. <!-- Source: V1 F4 and V1 checked section, Change #6, Disposition: preserved-exact -->

Fix: Correct or remove the "line 17" pointer at plan line 110 (reviewer-3). Pin Task 9's acceptance wording to line 33, so it cannot be read against lines 3, 50 or 150, which stay true (reviewer-1). <!-- Source: V3 F5 + V1 F4, Change #6, Disposition: merged-from-multiple -->

## Folded or not carried

<!-- Source: refactor plan "Changes NOT Being Made", Change #2 #5 #6 #7 #8 #9, Disposition: merged-from-multiple -->
- Reviewer-1 F2 (Medium, method gap): folded into M1's fix as the method clause, not kept as its own finding. All three advocates chose MERGE, and their re-sweeps found no third override (debate confidence 64%, C-002).
- Reviewer-1 F2's list of `src/superclaude/cli/` files that pass a model value: not carried. The correctness judges found its "only" claim incomplete. The method clause is kept.
- Reviewer-1 F3 is merged into M4. Reviewer-1 F4 is merged into M5.
- Reviewer-2 F1 is merged into M1. Its single-counterexample framing is not the main framing, because reviewer-1 and reviewer-3 each found two counterexamples. Its citations are kept as supporting evidence.
- Reviewer-2 F1's own category and severity label (the parenthetical under its finding): not carried. It is form only, and grades in this card come from the debate. Reviewer-2's grade by consequence, Blocking (Decision), matches M1.
- Reviewer-3 F1's consequence clause about the live proof: dropped. `source.md` puts the live proof outside the plan (X-002, debate confidence 87%, all three advocates DROP).
- Reviewer-3's checked-section premise about how the `tools:` lines are written: dropped. The correctness judges found it false for two Task 5 agent files. Its conclusion, that a trailing `model: inherit` line keeps the frontmatter valid, is kept below.

## Probe notes (raised by no card)

<!-- Source: adversarial/invariant-probe.md (Round 2.5 fault-finder), not a card, Change #11, Disposition: modified (IDs and one-line statements only) -->
These are not findings. No card raised them, so they carry no grade and no citation. The invariant gate is blocked by INV-001. At depth standard there is no Round 3 and no user to accept the risk, so INV-001 stays open. The full table is in `adversarial/invariant-probe.md`.

- INV-001 (HIGH, unaddressed): the troubleshoot skill lets the parent read a specialist agent's model metadata, and its specialist lenses are among the 32, so a parent could forward that value per call. The three-agent list in M1 may therefore be incomplete. Nobody observed this forwarding at runtime.
- INV-002 (MEDIUM, unaddressed): nothing defines what counts as "a caller that passes a per-call model", so the list of three is not fixed.
- INV-006 (MEDIUM, unaddressed): Task 9's sentence that every agent file except README.md now states one explicit model needs scoping to the source agents folder, because other tracked agent copies will lack the line.
- INV-008 (MEDIUM, unaddressed): tests that read agent files also sit outside `tests/audit`, so the M2 gap is wider than the `tests/audit` count. No test breaks today.
- LOW items: INV-003 and INV-009 are unaddressed; INV-004, INV-005, INV-007 and INV-010 are addressed. See the full table.

## What the cards checked

<!-- Source: union of the V1, V2 and V3 "What I checked" sections, Change #8 #10, Disposition: merged-from-multiple -->
- Agent set [V3]: 50 files, 49 agents, 17 with a model line, 32 match Tasks 2 to 6; every agent starts with `---`, no CRLF, no nested `model:` key.
- Agent set [V1]: 17 with a model line (12 sonnet, 2 opus, 3 pins); 50 files minus README minus 17 = 32; task groups 9+7+4+4+8 = 32, every name matches a file; frontmatter shapes of nine sample agents.
- Agent set [V2]: the five edit groups total 32 with existing selections excluded.
- Completeness test [V3]: it can work (`_frontmatter_value`/`_frontmatter_model` at `test_model_alias_policy.py:117-130`, `inherit` in `ALIASES` line 24, README excluded because it has no frontmatter). <!-- Source: V3 What I checked, Change #10, Disposition: preserved-exact -->
- Completeness test [V1]: helpers and tests in `tests/skills/test_model_alias_policy.py` (line 302 pin test); `inherit` is in `ALIASES`. [V2]: checked against the existing frontmatter helper and policy test. <!-- Source: V1 + V2 What I checked, Change #10, Disposition: merged-from-multiple -->
- Plugin copies [V3]: only `test_task_workspace_lifecycle.py:919-922` and `test_workflow_reviser_readonly.py:52-54` require byte equality; `make verify-sync` `Makefile:166-279` does not compare plugin copies. <!-- Source: V3 What I checked, Change #10, Disposition: preserved-exact -->
- Plugin copies [V1]: `test_task_workspace_lifecycle.py:919-923`. [V2]: the byte-equality test as the reason for the `implement-retry-adviser` plugin update. <!-- Source: V1 + V2 What I checked, Change #10, Disposition: merged-from-multiple -->
- Frontmatter [V3]: a trailing `model: inherit` line keeps the frontmatter valid (conclusion only; the premise is not carried). <!-- Source: V3 What I checked, Change #8, Disposition: modified -->
- Task 10 [V3]: the grep matches exactly 12.
- Staging [V3]: repository staging rules agree with CLAUDE.md. [V2]: the staging restriction. [V1]: `.gitignore` does not ignore `.dev/issues/`.
- Other lines [V1]: `sc-adversarial-protocol/SKILL.md:1972` and `sc-recommend/SKILL.md:73` match; `--revagent` concerns `auggie-reviewer` only; `docs/reference/model-aliases.md:33`. <!-- Source: V1 What I checked, Change #10, Disposition: preserved-exact -->
- Plan coverage [V2]: the complete one-line spec against all 12 matrix rows and all 11 tasks; the conditional docs update, blocker deliverable and local verification steps. Live proof is explicitly outside the plan, so its absence from the task list is not a missing deliverable. No other omitted in-plan requirement group was established.

## Not checked

<!-- Source: union of the V1, V2 and V3 not-checked disclosures, Change #10, Disposition: merged-from-multiple -->
- [V3] Not finished [INFERRED]: other callers passing a per-call model to the rest of the 32 (rf-*, deep-research); full bodies of `tests/audit` tests; issue 932 and HTTP 400 facts in Task 10.
- [V1] Issue 932 state and the HTTP 400 claim, which sit outside the repository [INFERRED]. Also not established [INFERRED] (reviewer-1 F2): whether `sc-adversarial` `--agents` or the `sc-brainstorm` model rotation dispatch named agents such as `debate-orchestrator`.
- [V2] No commands run. Runtime model selection, environment overrides and live gateway behavior not verified.
