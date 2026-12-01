# Judge pass 2 (reverse order: Variant 3, Variant 2, Variant 1)

## Variant 3

Card: reviewer 3 (refactorer), F1 to F9. Every cited file:line below was re-read in the repo on 2026-12-01.

| Dimension | # | Verdict | Evidence |
|---|---|---|---|
| Completeness | 1 | NOT MET | Covers spec items 1-4, the constraints (F3) and the staged set ("final staged count of 33"), but nothing addresses spec item 5 / plan Task 9 (`blocker.md` `## Resolved`, source.md:19, plan:110-117). No evidence found: searched the card for "blocker", "Task 9", "Resolved". |
| Completeness | 2 | MET | F1 "the grep prints nothing even if line 50 is never rewritten"; F6 "If `plugins/superclaude/agents/` is moved or renamed, the test finds nothing and passes"; F7 handles a future plugin README. |
| Completeness | 3 | MET | Checked: "The parity test would pass after Tasks 2 to 6"; "`make verify-sync` compares `src/` with `.claude/` only"; F9 names the prior script `.dev/issues/916/sweep-callers.sh:2-5` (verified: it sweeps skills and commands for the 32 inherit names). |
| Completeness | 4 | MET | F1 "That changes the check, which then fails until line 50 is fixed"; every finding graded Blocking/Medium/Note, most with a Fix line. |
| Completeness | 5 | MET | F4 "This is about the spec's premise, not a gap between the plan and the spec ... The exact failure for these 12 agents is UNVERIFIED"; F5 "outside both the spec's and the plan's edit lists". |
| Correctness | 1 | MET | Verified: model-aliases.md:50 "waiting for issue #932" is not matched by the plan:107 pattern; :39 and :45 texts as quoted; plan:21 (`src/superclaude/agents/`) vs source.md:25 (`src/superclaude/`); SKILL.md:68, :95 and commands/cleanup-audit.md:46 say Sonnet; test :323-330 checks only "Haiku"; test :26-28; developer guide :414; test_tavily_tool_parity.py:51; plugin dir = 22 `.md` + `__init__.py`, no README, only implement-retry-adviser (inherit) and workflow-reviser (sonnet) have a model line; 12 sonnet / 32 inherit / 52 with a model line; no indented `model:` key. No error found. |
| Correctness | 2 | MET | F1 regex `wait(s\|ing)? for \[?issue #?932` matches line 50; F2's lines 39/45 are in `docs/reference/model-aliases.md`, inside plan:21's edit list; F6 `assert files` mirrors test_tavily_tool_parity.py:51. |
| Correctness | 3 | MET | `claude-gw-tier1b` / "tier 1b", Blocking/Medium/Note used consistently; "pinned" matches the test's own usage (test:26 "agents that pin a ccsession picker id"). |
| Correctness | 4 | MET | F7 (README drop harmless) and F8 (retry re-check harmless) agree with the Checked section; F3's Medium rationale agrees with F2's follow-up framing. No contradiction found. |
| Correctness | 5 | MET | Each of F1-F9 carries file:line evidence, all re-checked (see Correctness 1). |
| Structure | 1 | MET | Blocking F1, then Medium F2-F6, then Note F7-F9, then "Checked, no defect", then confidence. |
| Structure | 2 | NOT MET | F1-F6 use "- Evidence: / - Fix: / - Confidence:" sub-bullets; F7-F9 put evidence and confidence inline in one paragraph; F3 and F5 have no Fix bullet. Two formats in one findings list. |
| Structure | 3 | MET | Findings, "Checked, no defect" and confidence are separate; F4 separates spec premise from plan-vs-spec gap. |
| Structure | 4 | MET | IDs F1-F9; cross-references plan:91, :104, :107 and source.md lines. |
| Structure | 5 | MET | Graded findings, evidence per finding, "## Checked, no defect", "## Self-assessed confidence 0.7". |
| Clarity | 1 | MET | e.g. F1 "The pattern `waits? for` matches only 'wait for' or 'waits for'". |
| Clarity | 2 | MET | Exact regex, line numbers, file paths, counts (22, 32, 52, 33). |
| Clarity | 3 | MET | Three sections, each with an evident purpose. |
| Clarity | 4 | NOT MET | "consumer-unknown" (F4), "Blocking (Decision)", "E-TIER-UNAVAILABLE", "`_frontmatter_model`" are used without definition. |
| Clarity | 5 | MET | Fix lines in F1, F2, F4, F6; reuse suggestion F9. |
| Risk Coverage | 1 | MET | F1 (spec item 4 unmet while the check passes), F3 (docs say Sonnet, test still passes), F4 (agents stop outside a tier workspace), F6 (vacuous pass). |
| Risk Coverage | 2 | NOT MET | F3 (Medium) has no Fix; F5 (Medium) has no Fix, only "The file is outside both the spec's and the plan's edit lists". |
| Risk Coverage | 3 | MET | F1 failure (silent pass) and recovery (new pattern "fails until line 50 is fixed"); F6 failure (zero files pass) and recovery (`assert files`). |
| Risk Coverage | 4 | MET | F4: outside a ccsession tier workspace "an agent pinned to a gateway tier stops with E-TIER-UNAVAILABLE" (model-aliases.md:17; test:26-28, verified). |
| Risk Coverage | 5 | MET | F1 corrected grep and F6 non-empty assert are detection mechanisms. |
| Invariant and Edge Case | 1 | MET | F6 empty collection: "the test finds nothing and passes". |
| Invariant and Edge Case | 2 | MET | F3 agent frontmatter vs cleanup-audit docs vs policy test; F4 agent file vs launcher; Checked "`make verify-sync` compares `src/` with `.claude/` only". |
| Invariant and Edge Case | 3 | MET | F1 grep guard gap; F3 test guard checks only "Haiku" (test:330); F6 missing non-empty guard. |
| Invariant and Edge Case | 4 | MET | Checked: "32 `inherit` sources and 52 agent files ... final staged count of 33 (12 + 1 + 20)", "22 `.md` files" (verified). |
| Invariant and Edge Case | 5 | MET | F2 "Task 3 changes what that guard expects, so line 39 becomes false"; F3 narrowed edit scope combined with the Haiku-only test leaves stale docs passing. |

Subtotals: Completeness 4/5, Correctness 5/5, Structure 4/5, Clarity 4/5, Risk Coverage 4/5, Invariant and Edge Case 5/5. **Total 26/30.**

## Variant 2

Card: reviewer 2 (qa), verdict FAIL, F1 to F3.

| Dimension | # | Verdict | Evidence |
|---|---|---|---|
| Completeness | 1 | NOT MET | Nothing on spec item 5 / Task 9 (source.md:19). Also misses the Task 8 acceptance-grep gap: plan:107's pattern does not match model-aliases.md:50 "waiting for issue #932" (verified), so item 4's check is not audited. Searched the card for "blocker", "Task 8", "grep", "line 50": none. |
| Completeness | 2 | MET | F1 treats a future plugin README as the edge case: "There is no plugin README today". |
| Completeness | 3 | MET | "The named focused test files and Makefile targets exist" (verified: tests/audit, tests/cli/reflect, tests/troubleshoot, tests/pr_submit and the named test files exist); "Task 3 changes it in the same batch". |
| Completeness | 4 | MET | "Verdict: FAIL"; every finding has "What changes if corrected". |
| Completeness | 5 | MET | "The live proof and pull-request work are explicitly outside the plan"; "No commands or tests were run ... Runtime results remain unverified." |
| Correctness | 1 | MET | Verified: plan:91 has no README exclusion vs source.md:16; plan:28 omits the retry.md re-check required by source.md:17; coverage-matrix.md INF-018/INF-019 are marked "added at Wave 3D from reviewer 2 F2/F3", confirming both omissions at review time; current matrix:18 is the inventory row marked covered; 22 plugin copies (20 + 2) and line 194 correct. No error found. |
| Correctness | 2 | MET | Add a README exclusion (test file in plan:21 scope); read the retry rules and record why they are out (`.dev/issues/916/`); add a matrix row. All feasible. |
| Correctness | 3 | MET | "Blocking (Decision)", "Blocking (Missing)", "Note", "plugin copy" used consistently. |
| Correctness | 4 | MET | F1 "not a claim that the current files would fail" is consistent with the verdict's basis ("required instructions are missing"). No contradiction found. |
| Correctness | 5 | MET | Each finding cites source.md, plan and coverage-matrix lines. |
| Structure | 1 | MET | Verdict, findings by severity, checked, confidence, disclosure. |
| Structure | 2 | MET | `### F1`-`### F3` under `## Findings`, each with identical Evidence / What changes if corrected / Confidence bullets. |
| Structure | 3 | MET | F3 "affects the coverage record, not the planned implementation". |
| Structure | 4 | MET | F1-F3 headings; cross-references to coverage-matrix.md:18 and :25. |
| Structure | 5 | MET | Graded findings, evidence, "## Checked, no defect", "## Self-assessed confidence 0.96". |
| Clarity | 1 | MET | Plain declarative findings, e.g. F1 "Task 7 directs the new test to compare every plugin Markdown file, without excluding `README.md`". |
| Clarity | 2 | MET | Exact paths and line numbers per finding. |
| Clarity | 3 | MET | Each section has an evident purpose. |
| Clarity | 4 | NOT MET | "requirement-bearing span", "Blocking (Missing)", "coverage matrix" used without definition. |
| Clarity | 5 | MET | "What changes if corrected" on F1-F3. |
| Risk Coverage | 1 | NOT MET | Only F2 carries a deliverable impact; F1 says "not a claim that the current files would fail"; F3 "affects the coverage record, not the planned implementation". Fewer than 3 risks with impact. |
| Risk Coverage | 2 | MET | F1-F3 each have a correction. |
| Risk Coverage | 3 | NOT MET | No concrete failure mode: F1 disclaims a failure, F2 concerns calls it itself calls "unrelated", F3 is record-only. |
| Risk Coverage | 4 | NOT MET | No evidence found: searched the card for gateway, ccsession, workspace, proxy, E-TIER, plugin install; no external dependency named. |
| Risk Coverage | 5 | NOT MET | No detection mechanism proposed: the fixes are a test skip, a manual read and a matrix row. |
| Invariant and Edge Case | 1 | NOT MET | No evidence found: no empty, single or maximum case (for example zero plugin files) discussed. |
| Invariant and Edge Case | 2 | MET | "Existing tests enforce byte equality for the workflow-reviser and retry-adviser plugin copies" (source vs plugin boundary). |
| Invariant and Edge Case | 3 | MET | F1: the new test lacks the README exclusion guard the spec requires. |
| Invariant and Edge Case | 4 | MET | "exactly the 12 named source agents ... 22 plugin copies: 20 ... plus the two ... The 33-file staged-agent arithmetic is correct" (verified). |
| Invariant and Edge Case | 5 | MET | "The audit-scanner assertion is still `sonnet`, and Task 3 changes it in the same batch." |

Subtotals: Completeness 4/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk Coverage 1/5, Invariant and Edge Case 4/5. **Total 23/30.**

## Variant 1

Card: reviewer 1 (analyzer), F1 to F6; "Checked" section and confidence truncated in transport.

| Dimension | # | Verdict | Evidence |
|---|---|---|---|
| Completeness | 1 | NOT MET | No audit of spec item 3 (caller-override inventory, source.md:17 / plan Task 1) or item 5 (blocker.md, Task 9); Checked section truncated. Searched the card for "inventory", "Task 1", "retry", "blocker": none. |
| Completeness | 2 | MET | F1 "If an executor leaves line 50 untouched, the check still prints nothing and passes"; F3 users outside a tier workspace. |
| Completeness | 3 | MET | F3 "only holds inside a ccsession tier workspace"; F4 insertion point relative to the function at test:186-198 and the next test at :201 (verified). |
| Completeness | 4 | MET | F1 "The accepted outcome stays the same, but the check then covers all four lines." |
| Completeness | 5 | MET | F3 "The spec decided this (D13 and the plugin mirror), so I do not count it as a plan deviation." |
| Correctness | 1 | NOT MET | F2: "Plan Constraints (plan line 21) and the spec (source.md:25) limit edits to the listed paths, and `tiers.md` is not among them." source.md:25 reads "Edit `src/superclaude/`, ...", which contains `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`; only the plan (plan:21, `src/superclaude/agents/`) excludes it. Verified factual error. |
| Correctness | 2 | MET | F1 add `waiting for` to the pattern; F2 "a one-line edit is added, or the executor is told to log it as follow-up". Both feasible. |
| Correctness | 3 | MET | "picker ID", "claude-gw-tier1b", Blocking/Medium/Note used consistently. |
| Correctness | 4 | MET | No direct contradiction; F1's severity hedge is scored under Clarity 1. |
| Correctness | 5 | NOT MET | F5 cites `model-aliases.md:129-142` for line 150, which lies outside that range (line 150 is the per-call table header inside the routes section, 127-158); F3 "`workflow-reviser` is documented as failing closed" has no citation (support exists at sc-workflow-protocol/refs/remediation.md:63, not cited); F2's own citation source.md:25 contradicts its claim. |
| Structure | 1 | MET | Blocking F1, Medium F2-F3, Note F4-F6, then Checked. |
| Structure | 2 | MET | Every finding: bold heading plus bullets. |
| Structure | 3 | MET | F3 separates the spec's decision from a plan deviation. |
| Structure | 4 | MET | IDs F1-F6; cross-references to plan line 107, source.md:18, :25. |
| Structure | 5 | NOT MET | "## Self-assessed confidence: Not delivered (truncated)"; Checked ends "12 + 21 (rest of the list truncated in transport)". |
| Clarity | 1 | NOT MET | F1 is headed "Blocking (Decision)" but its body says "Borderline Medium"; "brief plan line 107" is unclear. |
| Clarity | 2 | MET | Exact lines, counts and files (e.g. F6 "Each of the 20 closes its frontmatter at line 5 or 6", verified). |
| Clarity | 3 | MET | Findings and Checked sections have evident purposes. |
| Clarity | 4 | NOT MET | "consumer-unknown", "D13", "brief plan" used without definition. |
| Clarity | 5 | MET | F1 fix, F2 two options, F3 "The orchestrator should decide whether Task 8 states the limit." |
| Risk Coverage | 1 | MET | F1 (line 50 unrewritten but check passes), F2 (tiers.md:68 becomes false), F3 (agents fail for users outside a tier workspace). |
| Risk Coverage | 2 | MET | F1 pattern fix; F2 edit-or-log; F3 orchestrator decision on a doc warning. |
| Risk Coverage | 3 | MET | F1 failure mode (silent pass) and recovery (pattern covers all four lines). |
| Risk Coverage | 4 | MET | F3: ccsession tier workspace and E-TIER-UNAVAILABLE (test:26-28, tiers.md:60, verified); "Plugin users are the most exposed". |
| Risk Coverage | 5 | MET | F1 corrected grep detects a missed line 50. |
| Invariant and Edge Case | 1 | NOT MET | No evidence found: no empty, single or maximum case discussed. |
| Invariant and Edge Case | 2 | MET | F2 agent files vs tiers.md:68 text; F3 source agent vs plugin copy `workflow-reviser`. |
| Invariant and Edge Case | 3 | MET | F1 acceptance-grep guard gap. |
| Invariant and Edge Case | 4 | MET | Checked "32 `inherit`, 2 `opus` and 6 pins" (verified); F1 four sentences vs three caught; F5 line 150 vs 194. |
| Invariant and Edge Case | 5 | MET | F2 "After Tasks 2-5, twelve more agent files name `claude-gw-tier1b`", which makes tiers.md:68 false. |

Subtotals: Completeness 4/5, Correctness 3/5, Structure 4/5, Clarity 3/5, Risk Coverage 5/5, Invariant and Edge Case 4/5. **Total 23/30.**

## Totals

| Variant | Total (of 30) | Invariant and Edge Case subtotal (of 5) |
|---|---|---|
| Variant 3 | 26 | 5 |
| Variant 2 | 23 | 4 |
| Variant 1 | 23 | 4 |
