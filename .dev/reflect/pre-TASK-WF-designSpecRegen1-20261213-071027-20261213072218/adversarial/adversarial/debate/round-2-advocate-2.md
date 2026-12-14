# Round 2 advocate statement: Variant 2 (qa persona, 3 findings), rebuttal

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319` unless they start with `/`. Short names: "Plan" = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`; "Source" = `source.md` in that folder; "MR" = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`; "REF" = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`; "Test file" = `tests/skills/test_workflow_remediation.py`; "Matrix" = `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json`. Read in this round: Plan 1-317 (all Depends-on lines by grep), Source 134-137 and 232-255, MR 212-217, 236-243, 278-305, REF 56-95, Test file 10-190 and 1136-1201, `remediate.py` 120-140 and a grep for `prior-findings.md`, Matrix 1788-1815 and 1836-1851. No test was run.

## Response to criticisms

Criticisms from the other advocate's Round 1 (weaknesses of Variant 2) and Round 2.

**1. "Variant 2 misses C-005, C-006, C-007 and says it checked all 21 tasks."**
Conceded for C-005 and C-007. I re-checked both. REF:90 and REF:91 still tell the caller to repeat `--supersedes <old-id> --route regenerate --finding-counts '<json>'` in the final `mark`, and Plan:187 lists lines 83 (one clause), 88 and 93 only. The closure of Task 21's `Depends on` (Plan:308) is tasks 1 to 17, 19 and 20 and never reaches Task 18 (Plan:267, `Depends on: Task 4`). My "checked all 21 tasks" line overclaimed: I checked the acceptance bullets and the requirement coverage, not the dependency closure and not the REF line lists. C-006 is a Note, so my silence on it cost nothing. What I do not concede: both cards reach the same verdict (FAIL) on the same two blockers, so the missed Medium findings change the repair list, not the verdict.

**2. "F3 is about the audit tool, not the plan; MAJOR non-blocking counts as Medium and the reviser can only reject it."**
Conceded on the grade. The facts hold and I re-read them: Matrix row INF-139 is at source line 242 (Matrix:1793-1803) and the next row INF-140 at line 244 (Matrix:1806-1813), so source line 243 has no row; INF-143 quotes source line 247 only up to "nearest first;" (Matrix:1840-1849). The plan does cover the content: Task 3 (Plan:68, three report shapes and the `R<k>` order), Task 10 (Plan:158, both fences, anchor or citation key, block-less report), Task 11 (Plan:173, the Medium brief names every report path), Task 15 (Plan:228, several reports). So there is nothing for a reviser to change, and a Medium grade would inflate the Medium list with an item that can only be rejected. It belongs in the report's limits section as a Note. I hold one point: the limits section should carry it, because a reader of "coverage matrix: no gaps" would otherwise trust a matrix that skips a requirement line.

**3. "Narrower evidence: Variant 2 cites no code or REF line."**
Conceded in part. Both blockers prove from Plan text alone (Plan:119 is the plan's own statement that the CLI route tests stay red until Task 8). The code only adds scope. I read `_cmd_route` now: `remediate.py:125-136` still passes the seven old positional values (`regenerated_already`, `forced`, `regenerations`, `owner_order`), which is the old call Plan:119 says stays until Task 8. I concede the other advocate's scope point: bullet 2 of Task 6 (Plan:110, the `regenerations: 3` old-package case) fails for the same reason as bullet 1, and my card cited lines 106 to 109 only.

**4. "Provenance: the self-report (OpenAI ChatGPT) does not match the pin (`claude-haiku-5-5`)."**
Conceded as a fact (diff-analysis S-003). It changes no grade: both advocates re-read and confirmed F1 and F2, and the card's own calibration put F3 at 0.55, which matches the Note grade. The report should list S-003 as a limit and give the self-report no weight.

**5. Round 2, Task 6 fix.** The other advocate prefers striking Task 6 bullets 1 and 2 and letting Task 8 carry them (Plan:136-137) over naming the helpers. Agreed. I add that the plan already has an idiom for a forward result: "stays red until task N" (Plan:119, :233, :248, :261). Restating the two bullets in that idiom is an equal fix.

**6. Round 2, C-007 basis.** I asked for a sentence stating the execution model; the other advocate says the Depends lines already are the model. Conceded, with evidence I read: Task 4 has no Depends line (the Depends lines are at Plan:53, 66, 92, 104, 117, 130, 143, 156, 171, 185, 198, 211, 226, 241, 254, 267, 280, 293, 308, none between 75 and 86), Task 7 depends on Task 1 only (Plan:117), Task 18 on Task 4 only (Plan:267). A plan with these lines is a graph. I withdraw the request for a model sentence. The grade stays Medium.

**7. Round 2, X-001 merged with C-005.** Partly accepted, see "Remaining disagreements".

## Updated assessment per point

| id | grade | fix | whose treatment is right |
|---|---|---|---|
| C-001 | Blocking | Strike Task 19 bullet 3 (Plan:287) or restate it in the "until task 21" idiom; Task 21's last bullet (Plan:316) already holds the check | Tie on the grade. V2 gave the fix; V1 tied it to Plan:24. Source:242 allows "names the later task" for twin copies only, so the "(task 21)" tag does not rescue it |
| C-002 | Blocking | Strike Task 6 bullets 1 and 2 (Plan:109-110) and let Task 8 carry them (Plan:136-137), or restate them as "red until task 8" | V1 on scope (line 110 too), V2 on the fix |
| C-003 | Not a defect | None. `remediate.py:748` writes `artifacts/prior-findings.md` on a default `place` (grep confirms line 748) | V1 (code evidence) |
| C-004 | Not a defect | None | V1 recorded it; V2 silent, no harm |
| C-005 | Medium | In Task 12 name REF 90 and 91, and the last sentence of 83, beside 88; give the wording "repeat the link flags only when the final package is the regenerated package itself" (Source:136, MR:303); add one pin; drop the `missing-requirement` label | V1 found it; V2 missed it |
| C-006 | Note | None needed; optionally name REF:67 in Task 11 (MR:242 is in MR 4.2, which Task 11 cites for the Medium brief) | Neither exact: V1 right on the fact, over-graded; V2 silent, harmless |
| C-007 | Medium | Add Task 18 to Task 21's `Depends on` (Plan:308) | V1. I withdraw my "state the model" condition |
| C-008 | Note | Name the second report in Task 3 (Source:236 gives `.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/REPORT.md`) or say "the recorded report" | V1 |
| C-009 | Note | State the merge base in the `git diff --stat` check (Plan:315) | V1. I did not re-read Source:207, so I take the other advocate's correction (design names two files, plan four) on trust |
| C-010 | Note, not a plan defect | No plan change; put in the report's limits section | V2 noticed it; V1 is right on the grade; my own Medium grade is withdrawn |
| X-001 | Medium | Task 12 must give wording for the last sentence of REF:83 and say that Source:253 overrides MR:302 for line 83; fold into the C-005 repair | Neither card. The plan is right to rewrite line 83 and MR:302 is the stale side; the plan under-implements Source:253 |
| N-1 (new) | Blocking by the A-002 rule (confidence about 0.75) | Change Task 8's filter (Plan:137) so it does not select the Task 4 pin at Test file:1158, for example `-k "test_route or test_cli or reader"` plus the package tests by name | New, see "New evidence" 1 |

## Remaining disagreements

- Grades C-001 to C-010: none. Both advocates now agree on every grade above.
- X-001 shape. I accept one merged repair with C-005 (one enumeration, one pin), but not the claim that the precedence sentence is optional. Plan:19 says MR "must be applied word for word where a task names it"; Task 12 names "MR sections 4.3 and 6" (Plan:187); MR section 6 says REF `:83` is "unchanged" (MR:302); the same task text says line 83 changes. The task therefore tells the executor two things about line 83, and the plan has no precedence rule. One sentence in Task 12 removes the conflict. If the panel keeps two findings, both are Medium; if it merges them, the merged finding must carry both fixes.
- N-1 grade. I expect the other advocate to ask whether it is Blocking or Medium, because it depends on the Task 4 executor not renaming the test. By the A-002 rule both of us accepted (an acceptance check that cannot pass where stated is Blocking), it is Blocking. If the panel wants a milder reading, Medium is the floor.
- C-010 placement. We agree on no plan change. The leftover is only whether the report should mention it; I say yes, in the limits section.

## Task 7 filter check

Question: does `-k "test_route"` (Plan:122) select only the route unit tests, or also CLI tests that stay red until Task 8?

Answer: it selects only the route unit tests. Reasoning, from the names:

- pytest `-k` is a case-insensitive substring match on the test name and its parent names (directory, module, class). The only module is `test_workflow_remediation.py`; neither it nor `tests` or `skills` contains "test_route".
- Task 1 names four new tests (Plan:42): `test_route_rows`, `test_route_issue_cases`, `test_route_rejects_inconsistent_state`, `test_route_scenarios`. All contain "test_route". All call `route()` in process (the scenario driver is a plain function).
- Existing route unit tests in the file also match: `test_route` (Test file:47), `test_route_rejects_bad_counts` (:52), `test_route_more_than_six_blockers_are_bounded` (:112), `test_route_rejects_a_bad_regeneration_counter` (:121), `test_route_rejects_a_non_bool_owner_order` (:127). All call `rm.route(...)` in process.
- Task 2's CLI tests (Plan:55) are `test_cli_route_reads_lineage_from_the_package`, `test_cli_route_validates_the_package`, `test_cli_route_derives_the_cycle_count`, `test_cli_old_package_with_regenerations_3_routes_surgical`, plus the rewritten `test_cli_*` tests at Test file:132-182. The string "test_route" needs "test_" directly before "route"; in `test_cli_route_...` the "test_" is followed by "cli_". So none of them is selected. The grep of all names containing "route" in the Test file (and of the plan for `test_route`, `test_cli_route`) found no other match.

So Task 7's first bullet can pass at Task 7, which is why it differs from Task 6's bullets. Two caveats. First, the five existing tests above call the old signature (for example `rm.route(bad, 0, 0)` at :54 gives a `TypeError` for the missing keyword-only `first_review`, not the `ValueError` the test expects); Task 1 says "rewrite the route unit tests" without naming them, so a missed rewrite shows up red at Task 7. The filter guards itself there. Second, this rests on names; I did not run pytest.

## New evidence

1. **Task 8's filter has the Task 6 problem (N-1).** Plan:137 runs `-k "test_route or cli or reader or package"` and says it passes at Task 8. The existing pin `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` (Test file:1158) contains "package", so that filter selects it. Task 4 rewrites exactly this pin (lines 1158-1169) "to the rewritten sentences of task 12" (Plan:79), so it stays red until Task 12. Task 12 depends on Task 11 (Plan:185), and Task 11 depends on Task 8 (Plan:171), so Task 12 comes after Task 8 in every order. The Task 2 red-run filter (Plan:58) selects the same test, but there it passes on unchanged code, so only Task 8's bullet is hit. The fix is one filter change or one rename. Unverified risk beside it: Task 3 leaves its medium-ids refusal test and failure-injection tests unnamed (Plan:68); a name with "cli" or "package" would also be pulled into Task 8's filter before Task 10 makes it green. The plan should name those tests.
2. **Both blockers fail under every ordering.** Task 8 depends on Task 6 (Plan:130) and Task 21 depends on Task 19 (Plan:308), so the later task is downstream of the bullet's own task in every valid order. Only C-007 depends on the execution model. This makes A-001 irrelevant to C-001 and C-002.
3. **Source:253 names two false sentences, and line 83 holds both.** It says lines 83 and 88 "keep sentences the new rule makes false (the counter is read by `route`; the final `mark` always repeats the link flags)" and that the protocol-text task "rewrites both lines". REF:83 holds the first in its clause "so the counter is on the new package when `route` reads it" and the second in its last sentence "The final verdict call of section 6 repeats these flags unchanged"; REF:88 holds both too ("repeats the link flags unchanged", "so the cap can be reached"). Task 12 rewrites both sentences of line 88 but only the first of line 83 (Plan:187). So the plan under-implements Source:253 on line 83.
4. **MR contradicts itself on line 83.** MR:216 lists `REF:83,88,90,91` as the lines that carry the repeat rule, MR:282 lists the changed lines as `3,19,23,28,31,57,66,84,88,93` plus `:90`, `:91` (no 83), and MR:302 says `:83` is "unchanged". I read all three. So "apply MR section 6" is not a safe pointer for line lists, which also weakens the "covered by reference" defence for C-005.
5. **The unit pin does not read line 83's last sentence.** Test file:1168 asserts "repeats the link flags unchanged" in section 6 only (`sec6`, split at :1167). Line 83 sits in section 5 and says "repeats these flags unchanged". No pin reads it, and Task 12's acceptance (Plan:191) passes with that sentence left false. The old chain test at :1189-1199 repeats the link flags on the regenerated package itself, which the new rule still allows, so it does not conflict.
6. **The bad plan bullets are rare.** I re-scanned the acceptance bullets of Tasks 5 to 21 against their Depends lines. Besides Task 6, Task 19, Task 8's filter (N-1) and the Task 21 gap (C-007), I found no bullet that names a result an upstream task cannot reach. Tasks 7, 15, 16 and 17 use the "red until task N" idiom correctly (Plan:119, :233, :248, :261).
