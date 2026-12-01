# Judge pass 1: qualitative base-selection scoring

Judge: independent, blind to the debate folder and debate-transcript.md. Each variant is a reviewer card auditing the plan `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md` against its spec `source.md` (same folder). Thirty binary criteria; Claim-Evidence-Verdict; no partial credit. Paths below are repo-relative to `/home/coder/workspaces/worktrees/IronClaude/issue-916`. "V1:12" means line 12 of `variant-1-original.md` (likewise V2, V3).

## Variant 1 (reviewer 1, analyzer)

Facts checked for this card: `docs/reference/model-aliases.md:50` reads "(issue #916, waiting for issue #932)", and no alternative of the plan:107 grep (`waits? for`, `until`, `after issue #932`, `keep that alias`) matches it, while lines 3, 33 and 194 are matched (F1 correct). `tests/skills/test_model_alias_policy.py:185-198` is the comment plus `test_every_agent_has_an_explicit_model_outcome`, next test at :201 (F4 correct). The 20 plugin copies have no `tools:`/`effort:`/`permissionMode:` line and close frontmatter at line 5 or 6 (F6 correct). `tiers.md:60` and test :26-28 match F3. `remediation.md:63` says the reviser "Fail closed" (F3 correct). **Error:** F2 says the spec (source.md:25) limits edits so `tiers.md` is not among them, but source.md:25 permits all of `src/superclaude/`, which contains `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`. Minor: F5 cites `model-aliases.md:129-142` for line 150, which lies outside that range (line 150 is a table header of the routes section, 127-158).

| Dimension | # | Verdict | Evidence |
|---|---|---|---|
| Completeness | 1 | NOT MET | Misses two explicit spec-to-plan omissions that the other cards found: the "(README excluded)" clause of source.md:16 absent from plan:91, and the "read these, re-check them" retry.md 187/189 instruction of source.md:17 absent from plan:28. Its "Checked" section is truncated (V1:3, V1:46 "rest of the list truncated"). |
| Completeness | 2 | MET | V1:11 "If an executor leaves line 50 untouched, the check still prints nothing and passes"; V1:23 failure outside a ccsession tier workspace. |
| Completeness | 3 | MET | V1:21-23 names the prerequisite (a ccsession tier workspace) on which "behaviour does not change" depends; V1:17 ties F2 to Tasks 2-5. |
| Completeness | 4 | MET | Per-finding grades plus V1:12 "The accepted outcome stays the same, but the check then covers all four lines." |
| Completeness | 5 | MET | V1:25 "The spec decided this (D13 and the plugin mirror), so I do not count it as a plan deviation." |
| Correctness | 1 | NOT MET | V1:17 "the spec (source.md:25) limit[s] edits to the listed paths, and `tiers.md` is not among them" is false: source.md:25 reads "Edit `src/superclaude/`, ...", which covers `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`. Also V1:34 cites 129-142 for line 150. |
| Correctness | 2 | MET | V1:12 "add `waiting for` to the pattern" works with `grep -E`; V1:18 one-line edit or follow-up note is feasible. |
| Correctness | 3 | MET | Consistent use of "picker ID", "ccsession tier workspace", grade labels (V1:7, :15, :21, :28). |
| Correctness | 4 | MET | No finding contradicts another; V1:13 "Borderline Medium" is a stated uncertainty on the V1:7 grade, not a reversal. |
| Correctness | 5 | NOT MET | The F2 scope claim cites source.md:25 as support, but that line contradicts it (see Correctness 1). |
| Structure | 1 | MET | Findings ordered Blocking (V1:7), Medium (V1:15, :21), Notes (V1:28-42), then Checked (V1:44), then confidence (V1:48). |
| Structure | 2 | MET | Every finding is a bold F-heading with bullet sub-points (V1:7-42). |
| Structure | 3 | MET | Separate "Findings", "Checked, no defect" and "Self-assessed confidence" sections (V1:5, :44, :48). |
| Structure | 4 | MET | IDs F1-F6; cross-references to plan line 107, source.md:18, model-aliases.md:50. |
| Structure | 5 | NOT MET | V1:49 "Not delivered (truncated)" for self-assessed confidence; Checked section truncated (V1:46). |
| Clarity | 1 | NOT MET | F1 is headed "Blocking (Decision)" (V1:7) yet the body says "Borderline Medium" (V1:13), leaving the grade ambiguous; V1:34 range is ambiguous. |
| Clarity | 2 | MET | Exact pattern, line numbers and counts (V1:8-10, :40-41, :45). |
| Clarity | 3 | MET | Each section has one job: findings, checked items, confidence (V1:5, :44, :48). |
| Clarity | 4 | NOT MET | "consumer-unknown" (V1:21), "Blocking (Decision)" (V1:7) and "picker ID" (V1:22) used without definition. |
| Clarity | 5 | MET | V1:12 "add `waiting for` to the pattern"; V1:30 "The new test goes after line 198". |
| Risk Coverage | 1 | MET | Three risks with impact: silent check pass (V1:11), stale `tiers.md:68` sentence survives (V1:16-17), 12 agents plus plugin `workflow-reviser` fail outside a tier workspace (V1:23-24). |
| Risk Coverage | 2 | MET | V1:12 fix; V1:18 edit or log follow-up; V1:25 orchestrator decides whether Task 8 states the limit. |
| Risk Coverage | 3 | MET | Failure modes "check ... passes" (V1:11) and "fail for users outside such a workspace" (V1:23), each with a recovery (V1:12, V1:25). |
| Risk Coverage | 4 | MET | External dependency on the ccsession tier workspace / gateway and its failure, E-TIER-UNAVAILABLE (V1:22-24). |
| Risk Coverage | 5 | MET | Identifies the Task 8 grep as the detection mechanism and repairs it (V1:8-12). |
| Invariant/Edge | 1 | NOT MET | No empty/single/maximum boundary analysed. No evidence found; searched V1:7-46 for empty, zero, vacuous, single. |
| Invariant/Edge | 2 | MET | V1:16 moving 12 agents makes a sentence in `sc-issue-protocol/refs/tiers.md:68` false; V1:23 agent frontmatter vs launcher environment. |
| Invariant/Edge | 3 | MET | V1:9 the grep guard misses the `waiting for` form. |
| Invariant/Edge | 4 | MET | V1:45 counts 12 sonnet, 32 inherit, 2 opus, 6 pins, 22 plugin files, matching the plan; V1:16 "twelve more agent files" changes the pinned-file count `tiers.md` asserts. |
| Invariant/Edge | 5 | MET | V1:23-24 interaction of a frontmatter pin with the session environment and the plugin's fail-closed reviser. |

Subtotals: Completeness 4/5; Correctness 3/5; Structure 4/5; Clarity 3/5; Risk Coverage 5/5; Invariant and Edge Case 4/5. **Total 23/30.**

## Variant 2 (reviewer 2, qa)

Facts checked for this card: plan:91 says "For every `plugins/superclaude/agents/*.md`" with no README exclusion, against source.md:16 "(README excluded)" (F1 correct). `ls plugins/superclaude/agents/` shows 22 `.md` files plus `__init__.py`, no README (correct). Plan:28 names reflect section 7.1 and `remediation.md`, not `retry.md` 187/189, against source.md:17 "read these, re-check them" (F2 correct). `coverage-matrix.md:18` is INF-008 "covered" and :25 is INF-015 (sync and staging), consistent with F2 and F3 (rows 28-29 were added later "at Wave 3D from reviewer 2"). Every test path the plan names exists; `Makefile` has `lint:` (48), `sync-dev:` (109), `verify-sync:` (166); byte-equality tests exist at `tests/agents/test_workflow_reviser_readonly.py:53` and `tests/skills/test_task_workspace_lifecycle.py:920-921` (Checked list correct). No factual error found. Not found by this card: the Task 8 grep gap on `model-aliases.md:50`.

| Dimension | # | Verdict | Evidence |
|---|---|---|---|
| Completeness | 1 | MET | Walks the spec items against the plan: README clause (V2:9-13), caller re-check (V2:15-19), edit-location row (V2:21-25), counts and arithmetic (V2:29), test files and Make targets (V2:30), byte equality (V2:31), line 194 (V2:32), out-of-plan live proof (V2:33). |
| Completeness | 2 | MET | V2:10 the README edge case: "There is no plugin README today, so this is a required test-behaviour mismatch". |
| Completeness | 3 | MET | V2:30 "The named focused test files and Makefile targets exist"; V2:31 existing byte-equality tests. |
| Completeness | 4 | MET | V2:5 "Verdict: FAIL"; every finding has "What changes if corrected" (V2:12, :18, :24). |
| Completeness | 5 | MET | V2:33 "The live proof and pull-request work are explicitly outside the plan"; V2:39 "No commands or tests were run ... Runtime results remain unverified." |
| Correctness | 1 | MET | Every checked claim verified (see facts above); no hallucinated path or count. |
| Correctness | 2 | MET | Fixes are a README skip (V2:12), a read-and-record step (V2:18) and a matrix row (V2:24); all within the plan's edit list. |
| Correctness | 3 | MET | Uses "Blocking (Decision)", "Blocking (Missing)", "Note" consistently (V2:9, :15, :21). |
| Correctness | 4 | MET | No two statements conflict; V2:10 explicitly says F1 is "not a claim that the current files would fail". |
| Correctness | 5 | NOT MET | The Blocking grades and the "FAIL" verdict (V2:5) are not supported by the card's own evidence: source.md:17, which V2:17 cites, says the retry.md lines are for `implement-retry-adviser` "(already `inherit`, not one of the 12)", and V2:16 itself calls them "unrelated", yet F2 is Blocking at 0.98; V2:10 concedes no README exists, yet F1 is Blocking at 0.96. |
| Structure | 1 | MET | Verdict (V2:5), findings by severity (V2:9, :15, :21), Checked (V2:27), confidence (V2:35). |
| Structure | 2 | MET | Each finding is an H3 with identical Evidence / What changes / Confidence bullets (V2:9-25). |
| Structure | 3 | MET | Distinct Verdict, Findings, Checked and confidence sections (V2:5, :7, :27, :35). |
| Structure | 4 | MET | IDs F1-F3 and file:line cross-references (V2:11, :17, :23). |
| Structure | 5 | MET | Graded findings, evidence, "Checked, no defect" (V2:27) and "Self-assessed confidence 0.96" (V2:35-37). |
| Clarity | 1 | MET | Each finding states the gap in one sentence (V2:10, :16, :22). |
| Clarity | 2 | MET | Concrete file:line citations (V2:11, :17, :23). |
| Clarity | 3 | MET | Section purposes are explicit (verdict, findings, checked, confidence). |
| Clarity | 4 | NOT MET | "Blocking (Decision)", "Blocking (Missing)" (V2:9, :15) and "requirement-bearing span" (V2:16) are not defined. |
| Clarity | 5 | MET | V2:18 "Before editing, the executor reads the retry launch rules and records why ..."; V2:12, :24. |
| Risk Coverage | 1 | NOT MET | Fewer than three risks with impact: F3's impact is stated as none on the work, "affects the coverage record, not the planned implementation" (V2:22); F2 states no consequence beyond "does not ensure ... inspected" (V2:16). |
| Risk Coverage | 2 | MET | Each finding carries a "What changes if corrected" fix (V2:12, :18, :24). |
| Risk Coverage | 3 | NOT MET | No failure mode described; V2:10 disclaims one ("not a claim that the current files would fail"). No evidence found; searched V2:5-39 for fail, break, pass silently. |
| Risk Coverage | 4 | NOT MET | No external dependency (gateway, tier workspace, proxy) discussed. No evidence found; searched V2:5-39 for gateway, workspace, proxy, tier. |
| Risk Coverage | 5 | MET | V2:12 changes the plugin-parity test's behaviour; V2:31 names the existing byte-equality tests as checks. |
| Invariant/Edge | 1 | NOT MET | No empty/single/maximum boundary analysed. No evidence found; searched V2:5-39 for empty, zero, vacuous. |
| Invariant/Edge | 2 | MET | V2:31 source/plugin byte-equality across `src/` and `plugins/` for two agents. |
| Invariant/Edge | 3 | MET | V2:10 the parity test lacks the README exclusion guard. |
| Invariant/Edge | 4 | MET | V2:29 "exactly the 12 ... 22 plugin copies: 20 ... plus the two ... The 33-file staged-agent arithmetic is correct." |
| Invariant/Edge | 5 | MET | V2:30 "The audit-scanner assertion is still `sonnet`, and Task 3 changes it in the same batch" (coupled test and agent change). |

Subtotals: Completeness 5/5; Correctness 4/5; Structure 5/5; Clarity 4/5; Risk Coverage 2/5; Invariant and Edge Case 4/5. **Total 24/30.**

## Variant 3 (reviewer 3, refactorer)

Facts checked for this card: F1 as for V1 (correct); `grep -E 'wait(s|ing)? for'` matches "waiting for". `model-aliases.md:39` "cleanup-audit pin ... guards remain unchanged" and :45 "No production model field changes here" (F2 correct). Plan:21 "Edit `src/superclaude/agents/`" against source.md:25 "Edit `src/superclaude/`" (F3 correct); `sc-cleanup-audit-protocol/SKILL.md:68, :95` and `commands/cleanup-audit.md:46` say Sonnet; test :323-330 checks only "Haiku" (F3 correct); `model-aliases.md:140` shows tier1b's first model is `claude-sonnet-5-5` (F3 grade reason correct). source.md:7, `model-aliases.md:17`, test :26-28 (F4 correct). Developer guide :414 says the test requires an alias "except for the allow-listed issue workers" (F5 correct). `tests/agents/test_tavily_tool_parity.py:51` `assert files, "parity guard scanned 0 .md files (vacuous; M1)"` (F6 correct). `src/superclaude/agents/README.md` has no frontmatter, so `_frontmatter_model` (test :122-135) returns None for it (F7 correct). `retry.md:187, :189` are adviser launch rules (F8 correct). `.dev/issues/916/sweep-callers.sh:2-5` is a per-name sweep of skills and commands (F9 correct). Checked list: 52 agent files with a model line, 32 inherit, 22 plugin `.md` plus `__init__.py`, no README, `test_review_severity_rule.py:419-431` keys by line text, `test_tier_ids_appear_only_in_allowed_paths` scans `SRC` only (test :228-243) — all correct. No factual error found.

| Dimension | # | Verdict | Evidence |
|---|---|---|---|
| Completeness | 1 | MET | Covers spec item 4 (V3:7, :12), the edit-location constraint (V3:17), the spec premise (V3:22), item 2's README clause (V3:36), item 3's retry.md re-check (V3:38), item 1's test change (V3:49) and counts (V3:43). |
| Completeness | 2 | MET | V3:31 "If `plugins/superclaude/agents/` is moved or renamed, the test finds nothing and passes"; V3:7 silent pass; V3:36 future README. |
| Completeness | 3 | MET | V3:49-52 checks dependent tests, install code, `scripts/build_superclaude_plugin.py` and `make verify-sync`; V3:22 tier-workspace prerequisite. |
| Completeness | 4 | MET | V3:9 "That changes the check, which then fails until line 50 is fixed."; every Medium has a Fix or follow-up label (V3:14, :18, :25, :27, :33). |
| Completeness | 5 | MET | V3:22 "This is about the spec's premise, not a gap between the plan and the spec ... The exact failure for these 12 agents is UNVERIFIED."; V3:12 "nothing named depends on these two lines". |
| Correctness | 1 | MET | Every finding and checked claim verified (see facts above). |
| Correctness | 2 | MET | V3:9 regex works with `grep -E`; V3:33 `assert files` mirrors `test_tavily_tool_parity.py:51`; V3:14 adds two lines to a reading list. |
| Correctness | 3 | MET | Grade labels, "tier 1b", "picker" used consistently (V3:7, :12, :17, :22). |
| Correctness | 4 | MET | F7 and F8 (V3:36, :38) agree with the Checked section (V3:45, :49); V3:19 explains why F3 is Medium, not Blocking. |
| Correctness | 5 | MET | Each finding lists Evidence with file:line (V3:8, :13, :18, :23, :28, :32); the one unverifiable point is marked UNVERIFIED (V3:22). |
| Structure | 1 | MET | Blocking (V3:7), Mediums (V3:12-34), Notes (V3:36-40), Checked (V3:42), confidence (V3:55). |
| Structure | 2 | MET | Every finding is a bold F-heading at one level, with Evidence / Fix / Confidence (V3:7-40). |
| Structure | 3 | MET | Findings, "Checked, no defect" and "Self-assessed confidence" separate (V3:5, :42, :55); V3:22 separates spec-premise from plan gap. |
| Structure | 4 | MET | IDs F1-F9; "Affected action: the Task 8 acceptance check" (V3:7); plan:104, :107 cross-references. |
| Structure | 5 | MET | Graded findings, evidence, Checked section (V3:42-53) and "Self-assessed confidence 0.7" (V3:55-56). |
| Clarity | 1 | MET | V3:19 "Graded Medium, not Blocking: ..." states the grade and its reason; findings are one claim each. |
| Clarity | 2 | MET | V3:9 exact replacement regex; V3:33 exact assertion. |
| Clarity | 3 | MET | Each section and finding has one stated subject. |
| Clarity | 4 | NOT MET | "consumer-unknown" (V3:22) and "follow-up candidate" (V3:12) are not defined. |
| Clarity | 5 | MET | V3:9, :14, :25, :33 each give a concrete next step. |
| Risk Coverage | 1 | MET | Six risks with impact: silent check pass (V3:7), two stale doc lines (V3:12), docs say Sonnet while the test still passes (V3:17), agents stop outside a tier workspace (V3:22), developer guide contradicted (V3:27), vacuous parity test (V3:31). |
| Risk Coverage | 2 | MET | Fix lines at V3:9, :14, :18 (scope), :25, :33; V3:27 labelled follow-up. |
| Risk Coverage | 3 | MET | V3:31 failure mode (folder moved, test passes on zero files) and recovery (V3:33); V3:7-9 likewise. |
| Risk Coverage | 4 | MET | V3:22 the gateway tier workspace and E-TIER-UNAVAILABLE outside it; V3:19 "tier 1b's first model is a Sonnet model in this workspace". |
| Risk Coverage | 5 | MET | V3:33 `assert files` as a detection guard; V3:9 a check that "then fails until line 50 is fixed". |
| Invariant/Edge | 1 | MET | V3:31 the empty-collection case: "the test finds nothing and passes". |
| Invariant/Edge | 2 | MET | V3:12 Task 3's test change makes `model-aliases.md:39` false; V3:17 agent change vs cleanup-audit docs vs test; V3:52 install code and build script. |
| Invariant/Edge | 3 | MET | V3:17 the guard only checks "Haiku"; V3:31 no non-empty guard; V3:7 grep guard gap. |
| Invariant/Edge | 4 | MET | V3:43 "32 `inherit` sources and 52 agent files ... 33 (12 + 1 + 20)"; V3:12 "13 model fields change". |
| Invariant/Edge | 5 | MET | V3:17 narrow plan scope plus Task 3's weaker guard combine to leave stale docs passing; V3:50 an added frontmatter line vs the `pm-agent` allow-list. |

Subtotals: Completeness 5/5; Correctness 5/5; Structure 5/5; Clarity 4/5; Risk Coverage 5/5; Invariant and Edge Case 5/5. **Total 29/30.**

## Totals

| Variant | Completeness | Correctness | Structure | Clarity | Risk Coverage | Invariant and Edge Case | Total of 30 |
|---|---|---|---|---|---|---|---|
| Variant 1 | 4 | 3 | 4 | 3 | 5 | 4 | **23** |
| Variant 2 | 5 | 4 | 5 | 4 | 2 | 4 | **24** |
| Variant 3 | 5 | 5 | 5 | 4 | 5 | 5 | **29** |

- Variant 1: 23/30; Invariant and Edge Case subtotal 4/5.
- Variant 2: 24/30; Invariant and Edge Case subtotal 4/5.
- Variant 3: 29/30; Invariant and Edge Case subtotal 5/5.

Verified factual error: Variant 1 only (F2's claim that the spec's edit list excludes `tiers.md`). Variant 2 has no factual error but over-grades two no-effect omissions as Blocking. Variant 3 has no factual error found.
