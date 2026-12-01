## Advocate: Variant 3 (opus:refactorer)

### Position Summary (1-3 sentences)
Variant 3 is the only card that finds the one real Blocking gap (the Task 8 grep cannot see `docs/reference/model-aliases.md:50`), states it without hedging, and grades every other point by what changes if the text is fixed. It also puts the plan's scope change on the right side (the plan narrowed the spec, not the other way round) and adds four Medium findings no other card has, each checked against the live files. Its weak spots are honest ones: no verdict line, an "affected action" field on F1 only, and a reuse note (F9) that overstates how alike the two sweep scripts are.

### Steelman: Variant 1
- **Strongest case.** V1 is the only other card that caught the line-50 grep gap (V1 F1). It also spells out which pattern part catches each of the other three lines ("Lines 3, 33 and 194 are caught by `until`, `keep that alias` and `after issue #932`"). That per-line check is correct: live lines 3 and 33 both contain "keep that alias until … issue #932", and line 194 contains "after issue #932" (`docs/reference/model-aliases.md:3, :33, :194`).
- **Two finds V3 lacks.**
  - V1 F2 names `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68` ("the issue workers and the issue judges are the files that pin a picker ID … the other agent, skill and command files … name an alias"). That sentence becomes false after Tasks 2 to 5.
  - V1 F3 points out that plugin users are the most exposed outside a tier workspace, because `plugins/superclaude/agents/workflow-reviser.md` moves too.
- **Good discipline.** V1 F3 says the spec, not the plan, made that call ("The spec decided this (D13 …), so I do not count it as a plan deviation").

### Steelman: Variant 2
- **Strongest case.** V2 reads the spec literally and holds the plan to every clause:
  - The spec says "(README excluded)" (`source.md:16`), and the plan's Task 7 drops it (plan:91).
  - The spec says "read these, re-check them" about `retry.md` lines 187 and 189 (`source.md:17`), and Task 1 does not mention `retry.md` (plan:28).
  - Both omissions are real. V2 is honest that no plugin README exists today ("not a claim that the current files would fail").
- **Best format.** V2's per-finding "What changes if corrected" field fits the grade rule of this debate best.
- **A finding that was acted on.** V2 F3 (no coverage-matrix row for the edit-location constraint) was taken up: `coverage-matrix.md:29` now has INF-019.
- **Clean shape.** V2 is the only complete, single-message card with an explicit verdict.

### Key Strengths Claimed (numbered, with evidence)
1. **C-001: correct, firm Blocking (Decision) with a scoped fix.**
   - Live `docs/reference/model-aliases.md:50` reads "(issue #916, waiting for issue #932)". In plan:107, `waits? for` needs "wait" followed by an optional "s" and then " for", so "waiting" fails, and no other part of the pattern occurs on line 50.
   - The check is Task 8's own acceptance criterion, so correcting it changes an acceptance check: the check would fail until line 50 is rewritten. That is Decision under the grade rule.
   - V3's fix `wait(s|ing)? for \[?issue #?932` keeps the issue-932 anchor that the other parts of the pattern use. V1's bare `waiting for` drops that anchor.
   - Calibration: V3 F1 0.85 against V1 F1 0.70 (`calibration.yaml:14, :28`).
2. **X-001 / C-004: the right side of the scope fact.** `source.md:25` says "Edit `src/superclaude/`, …". Plan:21 says "Edit `src/superclaude/agents/`, …". V3 F3 says exactly that. V1 F2 says the spec also excludes `tiers.md`, which is false: `tiers.md` is under `src/superclaude/skills/`, inside the spec's permission. V2 F3 says the plan "does preserve this restriction"; the plan is in fact narrower, as `coverage-matrix.md:29` now records ("narrower: `src/superclaude/agents/` only").
3. **X-002 / C-005: correct attribution.** A Grep of the plan for `behaviour|behavior|ccsession|tier workspace|E-TIER` finds nothing. The sentence "behaviour does not change" is at `source.md:7` only. V3 F4 calls this "about the spec's premise, not a gap between the plan and the spec". V1 F3 says "the plan carries over 'behaviour does not change'", which the plan text does not show. V3 also marks the exact failure mode as UNVERIFIED rather than asserting it.
4. **C-006 (unique): two more sentences on the same page become false.**
   - `docs/reference/model-aliases.md:39` says "… cleanup-audit pin and issue-chain alias guards remain unchanged". Task 3 changes that guard's expected value (plan:49; `test_model_alias_policy.py:325`).
   - Line 45 says "No production model field changes here." After this change, 13 production model lines change.
   - Task 8 points the executor only at lines 3, 33, 50 and 194 (plan:104).
5. **C-004 (unique part): the cleanup-audit docs and the guard that cannot see them.**
   - `sc-cleanup-audit-protocol/SKILL.md:68` and `:95` say "(Sonnet)" for all five audit agents. `:114` and `templates/final-report.md:77-79` say "Sonnet agents".
   - The guard meant to keep these docs in line with the pin checks only for "Haiku" (`test_model_alias_policy.py:330`), so it stays green while the docs and the pin disagree.
   - V3 grades this Medium, not Blocking, for a stated reason: tier 1b's first model is a Sonnet model. The docs page records the parent on `claude-sonnet-5-5` under `TIER tier1b: T1bModel01` (`model-aliases.md:140`).
6. **C-007 (unique).** `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414` says the policy test "requires `opus`, `sonnet`, `haiku` or `inherit`, except for the allow-listed issue workers". After this change, 12 more ordinary agents contradict it.
7. **C-008 (unique): a structural gap in the new test.**
   - Plan:91 asks for a test over `plugins/superclaude/agents/*.md` that "hard-codes no count" but has no non-empty check. If that folder is moved, the test passes on zero files.
   - The repo guards against this as a matter of routine: `tests/agents/test_tavily_tool_parity.py:51` (`assert files, "... (vacuous; M1)"`), and 85 "vacuous" guards across 37 test files (Grep count).
8. **Checked section (U-010).** It is the broadest set of verified negatives, and the ones I re-checked hold:
   - Line 186 is the function's `def` (`test_model_alias_policy.py:186`).
   - The source README has no frontmatter (`src/superclaude/agents/README.md:1`), so `_frontmatter_model` returns None (`test_model_alias_policy.py:124-125`).
   - The plugin folder has 22 `.md` files plus `__init__.py` and no README (Glob).
   - A same-line Grep of `tests/` finds `sonnet` asserted for one of the 12 only at `test_model_alias_policy.py:324-325`. A multi-line assertion is UNVERIFIED.

### Weaknesses in Variant 1 (numbered, with evidence)
1. **V1 F1 hedges a clear Decision case.** It says "Borderline Medium: the task text does name line 50". The check exists to prove the edit was made, so the task naming the line does not lower the grade (see A-001).
2. **V1 F2 gets the scope fact wrong.** "Plan Constraints (plan line 21) and the spec (source.md:25) limit edits to the listed paths, and `tiers.md` is not among them." `source.md:25` permits all of `src/superclaude/`, so `tiers.md` is in the spec's scope. Only the plan excludes it. The calibrator flags the same error (`calibration.yaml:15`).
3. **V1 F3 assigns the claim to the wrong document.** "The plan carries over 'behaviour does not change'" is not true of the plan's text (Grep, no match). It also asserts as fact that the 12 agents "fail for users outside such a workspace". The evidence it cites (`test_model_alias_policy.py:26-28`, `tiers.md:60`) is about the issue workers' protocol stop, not about these 12 agents.
4. **V1 F4 is not a defect.** Plan:91 says "directly after `test_every_agent_has_an_explicit_model_outcome` (line 186)". Line 186 is that function's `def` (`test_model_alias_policy.py:186`). The number labels the function, and the instruction "directly after" the function is right.
5. **V1 F6's premise is mostly false.** Task 6 says some copies "end with a `tools:` list or other keys". The "other keys" part is accurate:
   - `plugins/superclaude/agents/backend-architect.md:4-5` end with `category:` then `disallowedTools:`.
   - `deep-research.md:4` ends with `category:`.
   - `pm-agent.md:4-5` and `self-review.md:4-5` match the first pattern.
6. **Incomplete card.** It was truncated in transport, and its self-assessed confidence is "Not delivered" (V1 card lines 3, 46-49).

### Weaknesses in Variant 2 (numbered, with evidence)
1. **V2 missed the only Blocking gap (C-001).** The calibrator confirms it ("missed by the card: Task 8 grep cannot match docs line 50", `calibration.yaml:22`). So the "FAIL" verdict rests on the wrong two findings.
2. **V2 F1 is graded Blocking against its own words.** It says the issue is "not a claim that the current files would fail". Under the grade rule ("grade by what changes if the flawed text is corrected") that rules out Blocking:
   - A plugin README with no frontmatter gives None, and the source README gives None (`src/superclaude/agents/README.md:1`; `test_model_alias_policy.py:124-125`), so the outcome is the same.
   - `plugins/superclaude/agents/` is hand-maintained, and the build script copies it as a whole into `dist/` (`scripts/build_superclaude_plugin.py:76-77`). Nothing generates a README into it.
   - The calibrator scores V2 F1 at 0.45 with a "close call" Medium (`calibration.yaml:21-22`).
3. **V2 F2 is graded Blocking (Missing) for a step whose substance the plan already covers.**
   - Task 1's sweep scope includes `src/superclaude/skills` (plan:28), which contains `sc-implement-protocol/refs/retry.md`. A Grep of that file for all 12 names finds 0 matches.
   - Lines 187 and 189 are the adviser "Launch alias" rules (`retry.md:187, :189`), which belong to `implement-retry-adviser`, as the spec itself says (`source.md:17`).
   - What is missing is one line of record, not a step whose result could change. The calibrator gives 0.30 (`calibration.yaml:21`).
4. **V2 F3 contains a false sub-claim.** "The plan does preserve this restriction": the plan narrows it (`source.md:25` against plan:21). The coverage-matrix point itself is valid and already acted on (`coverage-matrix.md:29`).
5. **Narrow coverage.** There are three findings, and none covers stale text the change makes false (C-004, C-006, C-007) or the new test's empty-folder gap (C-008).

### Concessions
1. **S-003: V2's format is better.** "What changes if corrected" on every finding fits the grade rule; V3 has "Affected action" on F1 only.
2. **S-001: V3 has no explicit verdict line.** V2's form is better there, though its basis is wrong.
3. **V1 has two points V3 missed.**
   - `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68` becomes false after Tasks 2 to 5.
   - V1 names the plugin-user exposure for `workflow-reviser` explicitly; V3 F4 does not mention the plugin copy.
   - Both belong in the merged C-004 and C-005.
4. **V3 F9 overstates the reuse.** `.dev/issues/916/sweep-callers.sh` is a similar per-name sweep, not "the same" one:
   - It matches only `(subagent_type|agent)` within 12 characters before the name (line 4).
   - It keeps only hits with "model" on the same line (line 5), where the plan wants "within a few lines".
   - It reads `--include=*.md` only, so it would miss `src/superclaude/cli/*.py`, and it hard-codes `cd` (line 1).
   - Reuse means adapting it. Note is still the right grade, but the fix is "adapt", not "rerun".
5. **V3 F8 (C-003) leaves out the record.** The spec's "read these, re-check them" (`source.md:17`) asks for a re-check that the inventory should record. If the panel treats that as a missing substantive step rather than a missing line of record, Medium (the calibrator's grade for V2 F2) is the fallback, not Blocking.
6. **V3 F6 overstates the convention.** It says "The repo's other parity tests guard against this." The neighbouring test `test_every_agent_has_an_explicit_model_outcome` (`test_model_alias_policy.py:193-198`) has no non-empty check either. The convention is common, not universal.
7. **Provenance.** V3's card was put together from two messages (first message plus a resent tail; V3 card line 3).

### Shared Assumptions (A-001, A-002, A-003: ACCEPT/REJECT/QUALIFY + reason)
- **A-001: ACCEPT.** The grade rule lists "acceptance check" under Decision. Task 8's grep (plan:107) is the plan's only proof that the four sentences were rewritten. Fixing it changes that check: it would fail on the live line 50 until the line is rewritten. The task naming line 50 (plan:104) makes a miss less likely but does not let a blind check pass as proof.
- **A-002: QUALIFY.** The scope fact is true: the sweep covers `src/superclaude/skills` (plan:28), and `retry.md` holds no name of the 12 (Grep count 0). So a no-hit is the substance of the re-check for the 12-agent migration, and nothing would change. But a sweep keyed to the 12 names leaves no trace in the inventory that lines 187 and 189 were read. The spec's "read these" (`source.md:17`) is therefore met in substance but not on record. Result: Note (V3 F8), not Blocking (Missing).
- **A-003: REJECT.** No card tested the proximity method, and a live case shows it is not shown to be complete:
  - `src/superclaude/skills/sc-reflect-protocol/SKILL.md` §11.3 (lines 1221-1233) launches `confidence-calibrator`, one of the 12 (`src/superclaude/agents/confidence-calibrator.md:6`, `model: sonnet`), with a model class computed by a rule: `LET calibrator_model_class ∈ {opus, sonnet, haiku, …} \ reviewer_model_classes`. That is six lines below the agent name, not a literal `model:` value.
  - This run's own calibration shows that override in action: `calibrator_class: opus` and "calibrators ran as opus" (`calibration.yaml:4, :11, :30`), although the agent file says `sonnet`. It is inferred, not proven, that this was a per-call `model` rather than a session override.
  - Plan:28 names §7.1 (`reflect-reviewer`) and the `workflow-reviser` start in `remediation.md` as required reads, but not §11.3.
  - Whether "within a few lines of a per-call `model` value" keeps the line-1221 hit depends on how the executor reads it. A computed or distant model value is exactly the miss this assumption ignores.
  - Plan:32 makes the inventory say "the list may be incomplete", which limits the damage. So the merged finding is Medium: add §11.3 to Task 1's named reads.
  - No card raised this; it comes from the debate.

### Per-Point Positions

| Point | Superior treatment (V1, V2, V3, or "merge V_+V_") | Proposed merged grade | Disposition | One-line evidence (file:line) |
|---|---|---|---|---|
| S-001 | merge V2+V3 | n.a. | MERGE | V2 card:5 has a verdict line but its basis is F1/F2; the only Blocking is C-001 (`model-aliases.md:50` against plan:107), which V3 F1 carries |
| S-002 | V3 | n.a. | KEEP | V3 has 9 findings incl. unique C-006/C-007/C-008 (`model-aliases.md:39,:45`; dev guide:414; `test_tavily_tool_parity.py:51`) |
| S-003 | V2 | n.a. | KEEP | V2's "What changes if corrected" fits the grade rule; V3 has "Affected action" on F1 only (V3 card:7) |
| S-004 | V3 | n.a. | KEEP | V3 complete with broad verified negatives (V3 card:42-53); V1 truncated (V1 card:3, :46-49); V3 put together from two messages (V3 card:3) |
| C-001 | V3 | Blocking (Decision) | MERGE | `model-aliases.md:50` "waiting for issue #932" against plan:107 `waits? for`; V1's per-line note (3, 33, 194 caught) merged in |
| C-002 | V3 | Note | KEEP | No plugin README (Glob); source README has no frontmatter (`agents/README.md:1`), None==None (`test_model_alias_policy.py:124-125`) |
| C-003 | V3 | Note | MERGE | `retry.md`: 0 hits for the 12 names; lines 187/189 are the adviser launch rules; sweep covers skills (plan:28); V2's matrix point now `coverage-matrix.md:28` (INF-018 partial) |
| C-004 | merge V1+V3 | Medium | MERGE | `source.md:25` `src/superclaude/` against plan:21 `src/superclaude/agents/`; stale `tiers.md:68` (V1), `sc-cleanup-audit-protocol/SKILL.md:68,:95` (V3); guard checks "Haiku" only (`test_model_alias_policy.py:330`) |
| C-005 | merge V1+V3 | Medium | MERGE | Premise at `source.md:7` only (plan Grep: no match); `model-aliases.md:17` (alias defaults outside tier mode); plugin `workflow-reviser` exposure (V1) |
| C-006 | V3 | Medium | KEEP | `model-aliases.md:39` "cleanup-audit pin … guards remain unchanged" against Task 3 (plan:49); `:45` "No production model field changes here"; Task 8 reads 3/33/50/194 only (plan:104) |
| C-007 | V3 | Medium | KEEP | Dev guide:414 "requires `opus`, `sonnet`, `haiku` or `inherit`, except … issue workers"; outside both edit lists (`source.md:25`, plan:21) |
| C-008 | V3 | Medium | KEEP | Plan:91 "hard-codes no count", no empty guard; repo pattern `test_tavily_tool_parity.py:51` (85 "vacuous" guards in 37 test files) |
| C-009 | V3 | Reject | DROP | `test_model_alias_policy.py:186` is the function's `def`; plan:91 says "directly after" the function |
| C-010 | merge V1+V3 | Note | MERGE | `source.md:18` says 150; plan:104 correctly uses 194 (`model-aliases.md:194`); V3 card:53 confirms; harmless, plan is right |
| C-011 | merge V2+V3 | Reject | DROP | Task 6's "or other keys" is true: `plugins/superclaude/agents/backend-architect.md:4-5` (`category:`, `disallowedTools:`), `deep-research.md:4` |
| C-012 | V2 | Note | KEEP | Acted on: `coverage-matrix.md:29` INF-019 (records the plan as narrower) |
| C-013 | V3 | Note | KEEP | `.dev/issues/916/sweep-callers.sh:2-5` is a similar per-name sweep; adapting it needs cli/*.py and a proximity filter (lines 4-5 differ) |
| X-001 | V3 | Medium | MERGE | `source.md:25` permits `src/superclaude/`; plan:21 narrows to `agents/`; folded into C-004 |
| X-002 | V3 | Medium | MERGE | Plan Grep `behaviour|ccsession|tier workspace|E-TIER`: no match; sentence at `source.md:7`; folded into C-005 |
| X-003 | V3 | Reject | DROP | `test_model_alias_policy.py:186` def, body ends :198, next test :201; plan:91's number labels the function |
| A-001 | V3 | Blocking (Decision) | KEEP | ACCEPT: plan:107 is Task 8's acceptance check and cannot see `model-aliases.md:50`; V1's "borderline" hedge rejected |
| A-002 | V3 | Note | KEEP | QUALIFY: sweep covers `src/superclaude/skills` (plan:28); `retry.md` has 0 hits for the 12 names; re-check met in substance, not on record |
| A-003 | none (all three accepted it) | Medium | KEEP | REJECT: `sc-reflect-protocol/SKILL.md:1221-1233` launches `confidence-calibrator` with a computed model class; `calibration.yaml:4,:30` ran as opus against `confidence-calibrator.md:6` sonnet; plan:28 names §7.1 only |
