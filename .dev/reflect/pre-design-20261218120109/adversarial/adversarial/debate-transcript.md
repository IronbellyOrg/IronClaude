# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential) plus Round 2.5 invariant probe; Round 3 not run (depth standard)
- Convergence achieved: 95.8%
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant 1: sonnet:analyzer; Variant 2: haiku:qa); plus one fault-finder (sonnet) in Round 2.5
- Agent notes: advocates ran as read-only Explore agents; Round 2 advocates were fresh agents of the same model class; Round 1 advocate 1 sent its full report by SendMessage to a recipient called team-lead, so its transcript text was recovered from the agent's own log; no agent failed, so no retry or N-1 fallback was used
- Interactive: false

## Round 1: Advocate Statements

Both advocates ran read-only (Explore agent type) and were told to verify the evidence of every finding of both cards. Advocate 1 delivered its full report through a SendMessage call (to a recipient name 'team-lead') and a trimmed copy as its final text; the full SendMessage body is reproduced here as recorded in its transcript. Advocate 2 delivered everything as final text.

### Variant 1 Advocate (sonnet:analyzer, agent adv1-r1)

    ROUND 1 ADVOCATE REPORT, VARIANT 1 (reviewer-1, sonnet, analyzer)
    
    POSITION: V1 found the more defects and its evidence checks out almost everywhere. Its four blockers (F1 to F4) are real, though F2 and F3 overstate their consequences. V2 found two real blockers (F1 regression gate, F2 task ordering) and one real scope defect (F3 installer), and its F4 is not a finding about the plan. Under one consistent rule V1.F5 should be Blocking, and V1.F6 is partly wrong.
    
    STEELMAN OF VARIANT 2
    F1 (regression gate): the strongest form is that spec section 7 (source.md:198) names a gate of full pytest, lint, verify-sync and a clean-base comparison, and the plan's last acceptance (plan 168) only runs `make verify-sync`. It is right; I grepped the plan for "make lint", "full suite" and "origin/integration" and found none. V1.F4 is the same defect.
    F2 (ordering): the strongest form is that acceptance checks are hard gates in task order, and two of them need later work. Task 5 (plan 99) wants "every case 1 to 10" present, but Task 4 (plan 82) defers the test 3 default-value case to Task 6 (plan 111). Task 6 replaces the `gh workflow run` exemption with a "no text file holds it" test (plan 111) and needs the protocol tests to pass (plan 114). But refs/run.md:31 still holds both `gh workflow run` and `coder update` until Task 7 (plan 122). The test helper `text_files()` includes RUN_MD (test_release_testing_protocol.py:143-145), and the exemption it would lose sits at :1225. V2 is right on both halves. V2 cites only plan lines, so I supplied the run.md evidence.
    F3 (installer): the strongest form is that plan 152 conditionally sends the executor into `src/superclaude/cli/install_skill.py`, which is not in the allowed set (source.md:200-202), and source.md:202 says any file outside the list is not touched. By the letter of the Safety clause (act outside declared scope) that qualifies. Mitigation: install_skill.py:52 does `shutil.copytree` of the whole folder, so the branch is dead in practice.
    F4 (matrix): the strongest form is that coverage-matrix.json has only 42 inferred rows (lines 24 to 195). It has no rows for spec lines 178-185, 188-193, 198 or 200-202, so its percentage describes a subset. That is true. It is still a flaw in the reflect tool's artifact, not in the plan.
    
    PER-POINT TABLE
    S-001 | NOT REAL | Drop | Layout difference only; the one substantive part (V2 labels every deviation "Drift") is covered under V2 weaknesses | variant-2-original.md:14,19,24,30
    S-002 | PARTLY | Note | Labels differ (MAJOR+blocking flag vs prose grade); per the grading rule labels are information, only the grade counts. V1.F5 is MAJOR+blocking:false with category unpassable-check, which is internally odd | variant-1-original.md:30
    S-003 | REAL | Note | V1 cites repo files with quotes, V2 cites plan/spec lines only and ran nothing; a form difference | variant-2-original.md:11
    C-001 | REAL | Blocking (Missing) | Merges V1.F4 and V2.F1: the SAME defect, same grade. Plan carries no full pytest, no lint, no clean-base comparison | source.md:198; plan 165-169 (only verify-sync at 168); grep of plan: none
    C-002 | REAL | Blocking (Decision) | V1.F1 only. Interim cmd_run makes no gh call and exits 1 (plan 51), yet Task 2 requires a test that "reaches its first gh call" and a sleeping fake gh counted as failed read (plan 53), and acceptance 57 says every test shows an empty gh call log. Cannot pass as written. The plan pulled these from spec test 8b into Task 2 | plan 51,53,57
    C-003 | REAL | Blocking (Decision) | V1.F2 only. Plan 66 applies "zero lines gives version_missing, differing gives version_mismatch" in the scan, and plan 68 (header "design tests 6 version shape, 8, 8b") puts version_missing/mismatch cases in the scan task while also requiring "logs prove another commit give no resume". A log of another commit is by 3.6 a differing line, so both cannot hold; spec test 8 wants a normal dispatch. Fall-through after the scan is undefined. Overstated: the plan never says these end the call, so "never dispatches" is not literal | plan 66,68; source.md:85,183,185
    C-004 | REAL | Blocking (Decision), fallback Medium | V1.F3 only. SKILL.md:100 `\| PROMOTED \| Go to Wave 2 \|` is verified and plan 109 edits no such row; the spec's own F8 (source.md:18) names this row as the current-state problem, and decision D7 wants the build right after PROMOTED. The reactions table is worded as commands to the session (SKILL.md:85). No test pins the row (grep "Go to Wave 2" outside .dev: only SKILL.md:100). Overstated: step (e) sits right after (d) in Wave 1 and the Waves-table Ends-when includes the launch, so "build never starts" is too strong | SKILL.md:85,100; source.md:18,113-116
    C-005 | REAL | Blocking (Decision) | V2.F2 only. Verified both halves: Task 5 acceptance vs test 3 deferred to Task 6; Task 6 acceptance vs run.md:31 removed only in Task 7. V1 missed it | plan 82,99,111,114,122; run.md:31; protocol test :143-145,:1225
    C-006 | REAL | Blocking (Safety) by the letter | V2.F3 only. Plan 152 conditionally edits install_skill.py, outside source.md:200-202. Real scope breach in text; practical risk near zero because install_skill.py:52 copies the whole tree. Fix is one clause: "stop and report". V1 missed it | plan 152; source.md:200-202; install_skill.py:52
    C-007 | REAL | Blocking (Decision) (V1 said Medium; I argue up) | V1.F5 only. Task 6 backticks `CODER_REPO`, `CODER_WORKFLOW`, `CODER_REF` (plan 109). line_words() takes any backticked span whose first word matches [A-Z][A-Z_]{3,} and is not in NOT_OUTPUT, then needs printed_in_code() to find a quoted string starting with that word (test :996-1019, :984-988). DOCS_DRIFT is exempt only because it is listed in NOT_OUTPUT (:93). Plan 111 lists changed tests and omits NOT_OUTPUT, while acceptance 115 requires :1012-1019 to pass. Same class as C-002, so it should grade the same | test :81-93,:984-1019; plan 109,111,115
    C-008 | PARTLY | Medium | V1.F6 only. Test 3 limb is WRONG: Task 6 (plan 111, last sentence) carries the default-value test and Task 4 (plan 82) says so. What stands: "script text holds none of the three default strings" is only an acceptance bullet in Task 2 (plan 58), and test 10's "skill text states none of the numbers" has no task test, only the Task 5 catch-all (plan 99) | plan 58,82,99,111; source.md:180,189
    C-009 | REAL | Medium | V1.F7 only. "Three scripts ... All three take the role values" becomes false with a fourth script that takes no role flags (source.md:44); file is outside the allowed set | release-pipeline.md:107; source.md:44,202
    C-010 | REAL | Note | V1.F8 only. SKILL.md Will/Will Not change in Task 6 while command parity test (command test :173-182) stays red until Task 8; but no acceptance check names it, so nothing is unpassable | plan 114,142; command test :173-182
    C-011 | NOT REAL as a plan finding | Drop | V2.F4 only. Matrix facts are true (42 INF rows, none for spec 178-185, 188-193, 198, 200-202) but the matrix is neither plan nor spec; V2 also overstates: rows for spec lines 186 and 187 exist (INF-039, INF-040) | coverage-matrix.json:1-455
    X-001 | NOT REAL | Drop | V1.F7 asks for no out-of-set edit (its prose has no Fix line, it says plan and spec leave the file stale). No contradiction with V2.F3 | variant-1-original.md:21
    X-002 | PARTLY | Medium | V2 is right that test 3 exists, deferred to Task 6; V1.F6 is wrong on that limb (see C-008) | plan 82,111
    X-003 | PARTLY | Note | Fair criticism of V1: F5 is the same kind of unpassable check as F1 and F2 and should be Blocking. F8 is correctly a Note because no acceptance names the command test | variant-1-original.md:30,33
    X-004 | REAL | Blocking (Decision) | V1 is right, V2 simply did not raise Task 2 (same defect as C-002) | plan 51,53,57
    
    SHARED ASSUMPTIONS
    A-001 ACCEPT: the gate is named in spec section 7 and the plan carries only per-file runs and verify-sync.
    A-002 ACCEPT: every task has an acceptance list that runs pytest in task order, so a check needing later work cannot pass.
    A-003 QUALIFY: the allowed set binds the plan, including conditional edits (plan 152); but V1.F7 does not ask for an out-of-set edit, so "CONTRADICTED" is wrong. It is a spec gap to report, not a plan edit.
    A-004 QUALIFY: I checked every V1 line number and quote and all hold (SKILL.md:100, test :81/:996-1019, command test :173, release-pipeline.md:107, source.md:198); V2's plan/spec line numbers also hold; only V2's matrix cite lacks its folder path.
    A-005 ACCEPT: the rule grades by what correcting the text changes, not by what an executor might fix on the fly, but it must be applied evenly (see C-007).
    A-006 REJECT: coverage-matrix.json is a reflect-run output, not part of the plan or spec; a weakness in it is not a finding about the plan.
    
    CONCESSIONS
    1. V1.F6 test 3 limb is false: plan 111 and plan 82 carry it. Only the script-text bullet (plan 58) and test 10's skill-text half remain, so F6 is PARTLY, Medium.
    2. V1.F5 is under-graded: category unpassable-check but blocking:false (variant-1:30), and plan 115 requires the very test it breaks. Consistency with F1 says Blocking (Decision).
    3. V1.F2 overstates: "script never dispatches" is not what the plan says; the real defect is a contradictory test list plus an undefined fall-through.
    4. V1.F3 overstates: "build never starts" ignores Wave 1 step (e). Grade is at risk of Medium.
    5. V1 missed V2.F2 (ordering of Tasks 5 and 6) and V2.F3 (installer); both are real.
    
    WEAKNESSES IN VARIANT 2
    1. No repository evidence: "No commands or tests were run" (variant-2:11) and no repo file cited; F2's Task 6 half only holds because run.md:31 and test :1225 exist, which V2 never cited.
    2. F2 merges two separate defects (Task 5 vs test 3; Task 6 vs run.md) into one finding, which blurs the fix.
    3. F3 is graded Safety with no check of whether the branch can fire; install_skill.py:52 (`shutil.copytree`) and plan 152's own wording show it normally cannot.
    4. F4 is about a tool artifact (A-006) and is overbroad (rows exist for spec lines 186, 187).
    5. Missed C-002, C-003, C-004, C-007, C-009, C-010, including a plain contradiction inside Task 2 (plan 53 vs 57).
    6. Deviation classification does not discriminate: all four entries are "Drift" (variant-2:14,19,24,30) though F2 is an internal ordering defect and F4 is no plan deviation; prose labels HIGH/MEDIUM differ from findings-v2 MAJOR.
    7. Provenance mismatch: header says claude-haiku-5-5 (line 3), self-report says "OpenAI assistant" (lines 4, 42).
    
    Not checked: the real contents of build-template.sh (it does not exist yet), so C-007 rests on the test helper code, not on the script. I did not read the other files under .dev/reflect.

### Variant 2 Advocate (haiku:qa, agent adv2-r1)

    POSITION:
    FAIL. Variant 2 correctly identifies the missing final checks, two impossible task-order checks, and the instruction to edit outside the allowed files. Its coverage-matrix finding describes a weakness in the review evidence, not a defect in the implementation plan.
    
    STEELMAN OF VARIANT 1:
    
    F1: The strongest argument is exact: the interim script exits before making a GitHub call, while two required tests need that call. This is Blocking (Decision), because the acceptance check cannot pass. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md:51-57.
    
    F2: The strongest argument is that the scan treats an older build for another commit as a version error instead of continuing. The spec explicitly requires a normal dispatch after such runs. Keep Blocking (Decision), but “never dispatches” is too broad: empty lists can still reach dispatch. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md:185.
    
    F3: The unchanged reaction row is genuinely terse and predates the new build step. However, the plan adds both the explicit build step and a Wave 1 completion condition requiring launch. The claim that the build necessarily disappears ignores those instructions. Medium ambiguity, not a proven blocking omission. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md:109.
    
    F4: This is the same defect as Variant 2’s first finding. The spec requires full-suite, lint and clean-base checks, and the plan’s ending checks omit them. Keep Blocking (Missing). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md:198.
    
    F5: The existing test really interprets backticked capital names as script output unless exempted. The plan adds three such names but omits the exemption change while requiring that test to pass. This is stronger than Medium: it changes a named acceptance check. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_release_testing_protocol.py:991-1019.
    
    F6: Explicitly naming each assertion would improve traceability. But the claim overstates absence: the no-default-strings check already appears in Task 2, the table-default test explicitly appears in Task 6, and Task 5 requires every design test. Only the bounds-text assertion lacks a clear individual instruction. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md:58,99,111.
    
    F7: The overview will become incomplete when a fourth script arrives. That is a real documentation follow-up, but the spec explicitly excludes this file. It cannot justify an unauthorized plan edit. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/docs/developer-guide/release-pipeline.md:107.
    
    F8: The command and skill boundaries temporarily differ. However, Task 6 does not require the command test, and Task 8 explicitly updates the command and runs both test files. Temporary incompleteness is not an impossible acceptance check. Drop. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md:137-142.
    
    PER-POINT TABLE:
    
    Citation keys below name these absolute files:
    P = /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md
    S = /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md
    T = /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_release_testing_protocol.py
    D = /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/docs/developer-guide/release-pipeline.md
    M = /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/reflect/pre-design-20261218120109/artifacts/coverage-matrix.json
    
    S-001 | verdict: REAL | grade: Note | Different card layouts do not change any plan requirement. | UNVERIFIED for freshness: card layout only.
    S-002 | verdict: REAL | grade: Note | Severity words do not override consequence-based grading. | UNVERIFIED for freshness: card vocabulary only.
    S-003 | verdict: PARTLY | grade: Note | Variant 1 supplies more direct repository evidence; neither card supplies observed test results, and its citations do not establish six external files. | UNVERIFIED for freshness: card citation inventory.
    C-001 | verdict: REAL | grade: Blocking (Missing) | Merges V1.F4 and V2.F1, the same missing regression gate. | S:198; P:165-169.
    C-002 | verdict: REAL | grade: Blocking (Decision) | V1.F1 only: immediate interim exit cannot satisfy tests requiring GitHub calls. | P:51-57.
    C-003 | verdict: REAL | grade: Blocking (Decision) | V1.F2 only: scan-time mismatch expectations conflict with dispatch after another commit’s build. | P:66-68; S:185.
    C-004 | verdict: PARTLY | grade: Medium | V1.F3 only: reaction shorthand remains, but the new completion condition and explicit step already require launch. | P:109; S:112-113.
    C-005 | verdict: REAL | grade: Blocking (Decision) | V2.F2 only: Task 5 requires the table test before Task 6 creates it; Task 6 bans text that Task 7 removes. Related to, but distinct from, V1.F5/F8. | P:82,99,111,114,124.
    C-006 | verdict: REAL | grade: Blocking (Safety) | V2.F3 only: conditional installer repair explicitly crosses the allowed-file boundary. | P:152; S:202.
    C-007 | verdict: REAL | grade: Blocking (Decision) | V1.F5 only: new parameter names need exemption from the required script-output check. Not the same defect as V2.F2’s deferred prerequisites. | P:109-115; T:991-1019.
    C-008 | verdict: PARTLY | grade: Medium | V1.F6 only: no-default-strings is already explicit; the skill-bounds assertion is only covered through the catch-all requirement. Do not merge with V2.F2. | P:58,94,99,111; S:189.
    C-009 | verdict: PARTLY | grade: Medium | V1.F7 only: the overview becomes incomplete, but updating it requires a scope change, not silent plan expansion. | D:107; S:202.
    C-010 | verdict: NOT REAL | grade: Drop | V1.F8 only: the later task deliberately restores parity and runs the command check; no earlier acceptance requires it. | P:114,137-142.
    C-011 | verdict: PARTLY | grade: Medium | V2.F4 only: the matrix omits requirement-bearing spans, but this is review-evidence weakness, not plan drift; no merge with C-001. | M:401-455; S:178-202.
    X-001 | verdict: PARTLY | grade: Medium | Stale documentation and unauthorized edits can both be real; only the latter is a plan safety blocker. | D:107; P:152; S:202.
    X-002 | verdict: REAL | grade: Blocking (Decision) | The table-default test is present but deferred, not absent; its Task 5 deadline is wrong. | P:82,99,111.
    X-003 | verdict: REAL | grade: Blocking (Decision) | Upgrade V1.F5 because its named check fails; do not upgrade V1.F8, whose check is not required until Task 8. | P:114-115,139-142; T:1019.
    X-004 | verdict: PARTLY | grade: Blocking (Decision) | Task 2 is unpassable; Variant 2’s silence is an omission, not evidence that it judged the task sound. | P:51-57.
    
    SHARED ASSUMPTIONS:
    
    A-001 ACCEPT: The spec names the final checks as a regression gate, so a complete execution plan must preserve them (S:198).
    
    A-002 QUALIFY: Explicit dependencies and per-task passing checks establish ordering, but tests not required by a task need not all pass at that intermediate stage (P:107,114,135,142).
    
    A-003 ACCEPT: “Any file outside this list” makes the scope boundary explicit, including conditional repairs (S:202).
    
    A-004 QUALIFY: The load-bearing plan and spec citations checked out, but accurate line references do not prove the conclusions drawn from them.
    
    A-005 ACCEPT: An obvious repair does not make contradictory written acceptance requirements passable (P:51-57).
    
    A-006 REJECT: The matrix is a review artifact, not a deliverable the plan is required to change; the spec’s allowed set does not identify that review artifact (S:202).
    
    CONCESSIONS:
    
    Variant 2’s fourth finding must not be classified as plan Drift or sent to a plan reviser. The matrix really skips tests and final constraints, but those omissions belong to the review’s evidence inventory (M:401-455; S:178-202).
    
    Variant 2’s first three findings remain blocking. The installer condition is not evidence that installation currently fails; it is an unauthorized repair instruction if that condition occurs (P:152; S:202).
    
    WEAKNESSES IN VARIANT 1:
    
    1. It overlooks two concrete prerequisite-order failures that Variant 2 identifies (P:82,99,111,114,124).
    2. It grades the script-output test failure too low despite a named acceptance requirement that it pass (T:1019; P:115).
    3. It treats build launch as absent while the plan explicitly adds both the launch and the condition preventing Wave 1 completion before launch (P:109).
    4. It overstates missing default coverage: the script-string check and table-default test are explicit (P:58,111).
    5. It reports temporary boundary mismatch as a defect despite the planned later repair and verification (P:137-142).
    
    No tests were run and no files were changed. Runtime behavior remains unchecked; these conclusions concern the written plan and verified existing checks.

## Round 2: Rebuttals

Sequential: the Variant 1 advocate rebuts first, then the Variant 2 advocate, who sees the Variant 1 rebuttal. Round 2 advocates were fresh read-only agents (same model class) given the Round 1 transcript.

### Variant 1 Rebuttal (sonnet:analyzer, agent adv1-r2)

    **Round 2 rebuttal, Variant 1 advocate (reviewer-1 card, sonnet class)**
    
    Nothing was edited. Paths are relative to the checkout. P = the plan, S = `.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md` (the spec). T = `tests/skills/test_release_testing_protocol.py`.
    
    **1. Concessions to the Variant 2 advocate**
    
    - **V1.F5 was under-graded.** It is the same kind of unpassable check as F1, so it moves to Blocking (Decision). See C-007.
    - **V1.F2 overstated.** "Never dispatches" is not literal. The real defect is narrower (C-003).
    - **V1.F3 overstated.** Wave 1 step (e) and the new Ends-when already require the launch, so the build does not vanish. It moves to Medium (C-004).
    - **V1.F6's test-3 limb is wrong.** Task 6 carries it (P:111) and Task 4 says so (P:82). What remains is narrower (C-008).
    - **V1.F8 is not a defect.** No acceptance check before Task 8 runs the command test. Task 6 (P:114) and Task 7 (P:129) run only the protocol tests, and Task 8 runs the command test (P:142).
    - **V1 missed two real defects.** These are the Task 5 and Task 6 ordering problems and the Task 9 installer clause. I grade the installer clause Medium, not Blocking.
    
    **2. Contested points**
    
    **C-004 (SKILL.md:100 PROMOTED row): Medium.**
    - SKILL.md:100 still reads `| PROMOTED | Go to Wave 2 |`, and SKILL.md:85 says each row is a command to the session.
    - Spec 4.1 (S:109-118) lists every SKILL.md edit and does not name this row. S:18 (F8) describes it only as the current-state problem. The plan follows the spec.
    - The plan's own new text keeps the row consistent. SKILL.md:59 says "A wave is over only when its Ends when cell is true". The planned Wave 1 Ends-when requires the launch (S:112, P:109). So "Go to Wave 2" cannot be followed before step (e).
    - Rewording the row would change no decision, behavior or acceptance check.
    - No test pins "Go to Wave 2". The only other hit is the other skill's test, `tests/skills/test_release_prep_protocol.py:189`. The `PROMOTED` key itself is pinned (T:1032), so any reword must keep that span.
    - It is a real ambiguity, so Medium.
    
    **C-006 (Task 9 installer clause): Medium.**
    - P:152 says "the installer copies the whole skill folder; if it does not, read `src/superclaude/cli/install_skill.py` and fix only what makes the file reach the installed folder". S:202 says any file outside the list is not touched.
    - The condition cannot fire. `install_skill.py:52` is `shutil.copytree(skill_source, skill_target)`, and the install test calls exactly that function (`tests/skills/test_release_testing_e2e_install.py:821-824`).
    - The Safety limb needs "following the text would act outside the declared scope". Following P:152 means reading the installer and stopping when the premise holds, and the premise is verified true. The weakness is a standing permission for an out-of-set edit, and the fix is one clause ("stop and report").
    - A neutral judge should grade it Medium. Reading the clause alone would have made me say Blocking, which is why I said so in Round 1.
    
    **C-007 (NOT_OUTPUT): Blocking (Decision). Re-verified.**
    - `line_words` (T:991-1009) takes each backtick span, and `spans` (T:152-154) finds them anywhere in a text file. The span's first word must fully match `[A-Z][A-Z_]{3,}` and not be in `NOT_OUTPUT` (T:81-102).
    - `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` all match, and none is in `NOT_OUTPUT`. `DOCS_DRIFT` is exempt only because it is listed at T:93. A one-word span becomes the key `("CODER_REPO",)`.
    - `printed_in_code` (T:984-988) then needs a quoted literal in a script code line that starts with that word. The script holds no default and never writes the names (P:49). So T:1012-1019 fails.
    - P:115 requires that test to pass. P:111 lists the test changes "each on purpose" and omits `NOT_OUTPUT`.
    - This is the same class as C-002 and C-005. An executor who patches it on the fly does not make the written check passable.
    
    **C-005 (V2.F2): two findings, both Blocking (Decision).**
    - **Task 5 half.**
      - P:99 requires every case of design tests 1 to 10, 8b and 8c to be present, and test 3 is among them.
      - P:82 defers test 3 to Task 6 "when the table exists". Task 5 cannot pass.
      - The fix is one word in Task 5's acceptance.
    - **Task 6 half.**
      - P:111 replaces the `gh workflow run` exemption with a test that no text file holds that span or a `coder update` span. P:114 requires the protocol tests to pass.
      - `text_files()` includes `RUN_MD` (T:143-145), and `refs/run.md:31` holds both spans until Task 7 (P:122).
      - Without the exemption, the existing loop (T:1218-1229) would also fail on `--repo <coder-repo>`, because only `--repo <R>` is accepted.
      - The fix differs: scope the new test to SKILL.md in Task 6 and widen it in Task 7, or reorder.
    - Different tasks and different fixes, so keep two findings.
    
    **C-009: Medium.** `docs/developer-guide/release-pipeline.md:107` says "Three scripts ... All three take the three role values". It goes stale with a fourth script that takes no role flags (S:44). The file is outside the set (S:202), so this is a spec-level gap for the follow-up list, not a plan edit.
    
    **C-010: Drop.** No acceptance check names the command test before Task 8 (see above).
    
    **C-011: Drop.** The coverage matrix is a reflect-run artifact, not the plan or the spec. The rule grades the plan. I did not read `coverage-matrix.json`, per the instruction, so its contents are UNVERIFIED by me.
    
    **S-001: Drop.** It is layout only, and the card-vocabulary difference is already S-002.
    
    **X-001: Drop.** V1.F7 asks for no out-of-set edit. Its real content is already covered by C-009, and the scope issue by C-006.
    
    **C-002: real.**
    - P:51 says the interim `cmd_run` prints `uncertain` and exits 1, with no `gh` call.
    - P:53 requires "a valid call still reaches its first `gh` call" and a sleeping fake `gh` "counted as a failed read".
    - P:57 requires "every one of them shows an empty `gh` call log".
    - The `timeout`-hidden case contradicts that: it must reach a `gh` call and also show an empty call log. The sleeping-`gh` case is unobservable because no call is made. Blocking (Decision).
    
    **C-003: real, narrower than I first wrote.**
    - Nothing says the scan never dispatches. The defect is a contradictory and undefined scan.
    - P:66 gives the scan the outcomes `version_missing` and `version_mismatch`. The spec's scan step (S:85) says only "look for a version line ... at the first proof print `resumed`". Missing and mismatch belong to the judge path (S:89, S:95), and the spec's test 6 (S:183) puts them in the success report.
    - P:68 puts "a wrong-commit line gives `version_mismatch`" in Task 3. The same fixture, a log with a valid line for another commit, is the ordinary other-commit run. For that run P:68 needs "no resume", and S:185 needs "a normal dispatch".
    - Task 3 has no dispatch to fall through to, and the plan does not say what the scan does after a non-proving log.
    - Blocking (Decision).
    
    **3. Missed by both cards**
    
    I found nothing further that I can prove as Blocking or Medium. I spot-checked these:
    - P:111's `len(arms)` change (T:896-900).
    - The `PROMOTED` fixtures (`tests/skills/test_release_testing_promote.py:913` and others).
    - That `make_merge`, `on_seq` and `fail` exist (`tests/skills/release_testing_fakes.py`).
    - That `unscoped_gh_lines` exists (`tests/skills/test_release_testing_baselines.py:207`).
    
    **4. Final position table**
    
    ```
    M1 | merges: V1.F4 + V2.F1 | Blocking (Missing) | Regression gate of spec section 7 (full pytest, make lint, clean-base comparison) is in no task; the last acceptance runs only verify-sync | S:198; P:165-169 (verify-sync at 168); grep of plan for lint, full pytest, origin/integration, clean checkout: no match
    M2 | merges: V1.F1 | Blocking (Decision) | Task 2 interim cmd_run makes no gh call but Task 2 needs a first gh call and an empty gh log together | P:51,53,57
    M3 | merges: V1.F2 | Blocking (Decision) | Task 3 puts version_missing/mismatch in the scan; the same other-commit fixture must give version_mismatch and no resume and (spec) a normal dispatch; fall-through undefined | P:66,68; S:85,95,183,185
    M4 | merges: V2.F2 (Task 5 half) | Blocking (Decision) | Task 5 acceptance needs test 3, which Task 6 writes | P:99,82; S:180
    M5 | merges: V2.F2 (Task 6 half) | Blocking (Decision) | Task 6 acceptance needs no gh workflow run / coder update text in any text file, but refs/run.md:31 keeps both until Task 7 | P:111,114,122; run.md:31; T:143-145,1218-1229
    M6 | merges: V1.F5 | Blocking (Decision) | Backticked CODER_REPO/WORKFLOW/REF fail the line-word test; NOT_OUTPUT not edited; P:115 requires that test to pass | T:81-102,984-1019; P:109,111,115
    M7 | merges: V1.F3 | Medium | PROMOTED row still says "Go to Wave 2"; ambiguous beside step (e), no behavior change | SKILL.md:59,64,100; S:18,109-118; T:1032
    M8 | merges: V2.F3 | Medium | Task 9 gives standing permission to edit install_skill.py outside the allowed set; the condition cannot fire | P:152; S:202; install_skill.py:52; e2e install test:821-824
    M9 | merges: V1.F6 (narrowed) | Medium | "Script text holds none of the three defaults" is a one-time acceptance bullet in Task 2, not a kept test; test-3 and test-10 limbs otherwise covered | P:58,111; S:180
    M10 | merges: V1.F7 | Medium | release-pipeline.md says "Three scripts ... All three take the role values"; stale; outside the set; spec-level, follow-up list | docs/developer-guide/release-pipeline.md:107; S:44,202
    ```
    
    **Dropped:**
    - V1.F8: no acceptance check before Task 8 names the command test.
    - V2.F4: it is about a reflect artifact, not the plan.
    - S-001: layout only.
    - X-001: not a real contradiction, as covered above.
    
    **5. Per-point agreement**
    
    - S-001: AGREE-WITH-OTHER-ADVOCATE (Note; immaterial).
    - S-002: AGREE (Note).
    - S-003: AGREE (Note).
    - C-001: AGREE (Blocking, Missing).
    - C-002: AGREE (Blocking, Decision).
    - C-003: AGREE (Blocking, Decision, narrowed).
    - C-004: AGREE (Medium; I moved off Blocking).
    - C-005: AGREE (Blocking, Decision; I propose two findings).
    - C-006: STILL-DISAGREE (me Medium; V2 Blocking, Safety).
    - C-007: AGREE (Blocking, Decision).
    - C-008: AGREE (Medium).
    - C-009: AGREE (Medium).
    - C-010: AGREE (Drop; I moved off Note).
    - C-011: STILL-DISAGREE (me Drop; V2 Medium).
    - X-001: STILL-DISAGREE (me Drop; V2 Medium).
    - X-002: AGREE (Blocking, Decision, as the Task 5 half of C-005; V1.F6's absence claim is wrong).
    - X-003: AGREE (V1.F5 up to Blocking; V1.F8 dropped).
    - X-004: AGREE (Blocking, Decision).
    - A-001: AGREE (accept).
    - A-002: AGREE (qualify). A check binds only if that task's own acceptance runs it. That is why C-010 drops and C-005 stands.
    - A-003: AGREE (accept). V1.F7 asks for no out-of-set edit.
    - A-004: AGREE (qualify).
    - A-005: AGREE (accept).
    - A-006: AGREE (reject).
    
    **Not checked:** I did not read `coverage-matrix.json` or other folders under `.dev/reflect`. I did not run any test. M6 rests on reading the test helper code, because `build-template.sh` does not exist yet.

### Variant 2 Rebuttal (haiku:qa, agent adv2-r2)

    | Status | Result |
    |---|---|
    | DONE | Rechecked both cards, the rebuttal, the plan, the spec and the cited repository evidence. Verdict: **FAIL**. |
    | NEXT | Merge the verified findings below. Only the installer-clause grade remains disputed. |
    
    **Citation keys, each naming an absolute path**
    
    - **P**, implementation plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md`
    - **S**, driving spec: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md`
    - **T**, protocol tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/tests/skills/test_release_testing_protocol.py`
    - **K**, current skill instructions: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/skills/sc-release-testing-protocol/SKILL.md`
    - **R**, current running instructions: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/skills/sc-release-testing-protocol/refs/run.md`
    - **I**, installer: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/src/superclaude/cli/install_skill.py`
    - **D**, pipeline overview: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/docs/developer-guide/release-pipeline.md`
    
    **1. Steelman and concessions**
    
    The other advocate’s strongest rebuttal is that grades must follow actual consequences, not alarming wording. The installer already copies the whole folder; the explicit launch step and completion condition prevent the old promotion reaction from necessarily skipping the build; the coverage matrix is not a required plan deliverable; and an intermediate failing test matters only when that task requires it to pass. Those distinctions are supported by I:52, P:109, P:114, P:142 and S:202.
    
    I concede these Variant 2 weaknesses:
    
    - Its installer finding does **not** establish an existing installation defect or an edit that will occur on the current path. I:52 copies the whole folder.
    - Its matrix finding should be **dropped from the plan review**, not retained as Medium. Neither the complete plan nor the spec requires that matrix.
    - Its combined task-order finding should become **two findings**, because the failing prerequisites and repairs differ. P:82,99,111,114,122-124.
    - Variant 1’s stale-overview finding does not request an unauthorized edit. D:107 and S:202 establish a follow-up gap, not a contradiction between the cards.
    
    **2. Remaining contested points**
    
    **Installer permission (C-006): Blocking (Decision), rather than a demonstrated present Safety breach.**
    
    The decisive wording is P:152: **“if it does not, read `src/superclaude/cli/install_skill.py` and fix only what makes the file reach the installed folder.”** S:202 says **“Not touched: ... any file outside this list”** and does not include the installer.
    
    Yes, the plan expressly permits an out-of-scope edit, even though I:52 makes the contingency unnecessary in this checkout. Replacing “fix” with “stop and report” changes a **named conditional behavior**, which satisfies the Decision clause directly. A neutral judge need not assume the condition will occur or claim installation is broken.
    
    I therefore narrow Variant 2’s original basis, but do not accept Medium: the issue is an explicit repair instruction, not merely an inaccurate description of copying.
    
    **Coverage matrix (C-011): Drop.**
    
    The grading rule asks whether a required deliverable or behavior named by the spec is absent. The plan and spec require tests, final checks and an allowed-file boundary, not this matrix. S:174-202. Its incomplete inventory is a weakness in review evidence, not a plan defect.
    
    **Claimed scope contradiction (X-001): Drop.**
    
    Leaving excluded documentation stale and forbidding an excluded installer edit are compatible positions. The documentation weakness remains under C-009; the repair permission remains under C-006. D:107; P:152; S:202.
    
    **Promotion reaction (C-004): Medium.**
    
    K:100 still says “Go to Wave 2,” but K:59 requires the current wave’s completion condition first. P:109 adds both the launch step and launch condition. The shorthand is confusing; the claim that the build necessarily disappears is false.
    
    **Scan behavior (C-003): Blocking (Decision), narrowed.**
    
    P:66-68 places missing-version and wrong-commit error expectations in the scan task without defining continuation after readable logs that prove another commit. S:185 expressly requires a normal dispatch for those logs; S:183 places the error cases under the success report. Correcting this changes the required test outcomes and scan behavior. “Never dispatches” remains dropped.
    
    **Task-order failures (C-005): accept two Blocking (Decision) findings.**
    
    - **Task 5:** P:99 requires every design case, but P:82 explicitly defers the table-default case to Task 6, where P:111 adds it.
    - **Task 6:** P:111 bans manual workflow and workspace-update spans across text files, and P:114 requires the protocol tests to pass. T:143-145 includes R, whose line 31 contains both spans. Their removal belongs to Task 7, which depends on Task 6 at P:122 and edits the row at P:124. The dependency line is 122; the edit instruction is 124.
    
    **Capital parameter names (C-007): Blocking (Decision).**
    
    T:996-1008 treats the new backticked capital parameter names as script-output words unless exempted. T:81-102 exempts the existing documentation parameter but not the three new names. T:1019 requires matching quoted script output. P:109 introduces the names, P:111 omits that exemption change, and P:114-115 requires the tests to pass. A fresh search found no existing occurrences of the three names in the skill’s scripts.
    
    **Temporary command mismatch (C-010): Drop.**
    
    P:114 requires protocol and build tests only; P:142 deliberately brings in the command test after updating the command. No earlier named acceptance check is impossible because of that temporary mismatch.
    
    **3. One verified omission from both cards**
    
    **Universal role-argument instructions survive: Medium.**
    
    K:71 says every later script command takes the three role values; K:158 says to pass them to every script. The new helper expressly takes no role flags in S:44, and P:51 allows only the commit and Coder settings. P:109 and S:118 do not update either universal instruction.
    
    This leaves contradictory operating guidance. I grade it Medium because the explicit new command in S:113 supplies the correct arguments, so a wrong invocation is not inevitable. The text needs the same exception that P:111 already gives the role-argument test.
    
    **4. Final position table**
    
    | Finding | Merges | Grade | One-line claim | Evidence |
    |---|---|---|---|---|
    | M1 | V1.F4 + V2.F1 | Blocking (Missing) | Final full-suite, lint and clean-base checks are absent. | S:198; P:154-169 |
    | M2 | V1.F1 | Blocking (Decision) | Task 2’s no-call interim body cannot satisfy its call-dependent tests. | P:51,53,57 |
    | M3 | V1.F2, narrowed | Blocking (Decision) | Scan tests mix error outcomes with required continuation after other-commit logs. | P:66-68; S:183,185 |
    | M4 | V2.F2, Task 5 half | Blocking (Decision) | Task 5 requires the default-table test before Task 6 creates it. | P:82,99,111 |
    | M5 | V2.F2, Task 6 half | Blocking (Decision) | Task 6 bans text that Task 7 removes. | P:111,114,122-124; T:143-145; R:31 |
    | M6 | V1.F5 | Blocking (Decision) | New parameter names break the required script-output-word check. | P:109-115; T:81-102,996-1019 |
    | M7 | V1.F3, narrowed | Medium | The old promotion reaction is confusing beside the explicit launch requirement. | K:59,100; P:109 |
    | M8 | V2.F3, narrowed basis | Blocking (Decision) | Task 9 expressly permits an installer repair outside the allowed set. | P:152; S:202; I:52 |
    | M9 | V1.F6, narrowed | Medium | The no-default-strings requirement is a one-time acceptance bullet without an individually named retained test. | P:58,99,111; S:180 |
    | M10 | V1.F7 | Medium, spec-level follow-up | The three-script overview becomes incomplete but is excluded from scope. | D:107; S:44,202 |
    | M11 | New | Medium | Universal role-argument instructions contradict the new helper’s exception. | K:71,158; P:51,109,111; S:44,113,118 |
    
    **Dropped:** V1.F8/C-010, because its test is required only after its repair; V2.F4/C-011, because the matrix is not a plan deliverable; X-001, because no contradiction exists; V1.F6’s missing-table-test claim, because P:111 explicitly includes it; S-001 as a finding, because layout changes no substance.
    
    **5. Per-point convergence**
    
    | Point | Position |
    |---|---|
    | S-001 | AGREE-WITH-OTHER-ADVOCATE: Drop, following their explicit Round 2 discussion rather than its inconsistent “Note” summary. |
    | S-002 | AGREE-WITH-OTHER-ADVOCATE: Note. |
    | S-003 | AGREE-WITH-OTHER-ADVOCATE: Note. |
    | C-001 | AGREE-WITH-OTHER-ADVOCATE: Blocking (Missing). |
    | C-002 | AGREE-WITH-OTHER-ADVOCATE: Blocking (Decision). |
    | C-003 | AGREE-WITH-OTHER-ADVOCATE: Blocking (Decision), narrowed. |
    | C-004 | AGREE-WITH-OTHER-ADVOCATE: Medium. |
    | C-005 | AGREE-WITH-OTHER-ADVOCATE: two Blocking (Decision) findings. |
    | C-006 | STILL-DISAGREE: mine Blocking (Decision); theirs Medium. |
    | C-007 | AGREE-WITH-OTHER-ADVOCATE: Blocking (Decision). |
    | C-008 | AGREE-WITH-OTHER-ADVOCATE: Medium, narrowed. |
    | C-009 | AGREE-WITH-OTHER-ADVOCATE: Medium, spec-level follow-up. |
    | C-010 | AGREE-WITH-OTHER-ADVOCATE: Drop. |
    | C-011 | AGREE-WITH-OTHER-ADVOCATE: Drop; I changed position. |
    | X-001 | AGREE-WITH-OTHER-ADVOCATE: Drop; I changed position. |
    | X-002 | AGREE-WITH-OTHER-ADVOCATE: Blocking (Decision), Task 5 ordering, not absence. |
    | X-003 | AGREE-WITH-OTHER-ADVOCATE: upgrade V1.F5; drop V1.F8. |
    | X-004 | AGREE-WITH-OTHER-ADVOCATE: Blocking (Decision); silence was not approval. |
    | A-001 | AGREE-WITH-OTHER-ADVOCATE: accept. |
    | A-002 | AGREE-WITH-OTHER-ADVOCATE: qualify by each task’s named checks. |
    | A-003 | AGREE-WITH-OTHER-ADVOCATE: accept the scope boundary. |
    | A-004 | AGREE-WITH-OTHER-ADVOCATE: qualify; accurate citations do not prove conclusions. |
    | A-005 | AGREE-WITH-OTHER-ADVOCATE: accept. |
    | A-006 | AGREE-WITH-OTHER-ADVOCATE: reject matrix weakness as plan drift. |
    
    **Recommendation:** Merge these findings, keeping the installer permission blocking under the Decision clause.
    
    No tests were run and no files were changed. These are verified defects in the written plan, not observed failures of the unbuilt helper.

## Round 2.5: Invariant Probe (fault-finder, sonnet class, not an advocate)

Full report as returned; the structured table is in `invariant-probe.md`.

    | Status | Result |
    |---|---|
    | DONE | I read the plan, spec, transcript and the repo files the consensus rests on. The consensus has one missed blocker (INV-001), and M8 and M11 each have a verdict. |
    | NEXT | The lead adds INV-001 as a Blocking (Decision) finding and decides the grade of M8. |
    
    **ID:** INV-001
    **CATEGORY:** sufficiency_challenge
    **ASSUMPTION:** Fixing M1 to M6 alone leaves a plan whose Task 6 acceptance (`test_release_testing_protocol.py` passes) can be met.
    **STATUS:** UNADDRESSED
    **SEVERITY:** HIGH. This is a new Blocking (Decision) finding, the same kind as M6.
    **EVIDENCE:**
    - `tests/skills/test_release_testing_protocol.py:56-60` sets `CODE_FILES = (*SCRIPTS, *LIBRARIES)`. Plan line 111 adds `build-template` to `SCRIPTS`.
    - `:936-937`, at the end of `test_every_refusal_token_of_the_scripts_is_named_in_the_text`, runs `for name, own in refusal_tokens().items(): assert own, name`.
    - `refusal_tokens()` (`:197-209`) only counts `refuse <token>` and `printf 'REFUSE <token>`. The spec says the new script prints no `REFUSE` line and adds no token (`source.md:80`, `:60`).
    - So that assertion fails for `build-template.sh`. Plan line 111 lists the changed tests "each on purpose" and omits it. Acceptance at line 114 requires the file to pass.
    - Enumeration used: every use of `SCRIPTS`, `CODE_FILES` and `LIBRARIES` in that file (grep, lines 56-60, 203, 225, 506-518, 530, 549-550, 936, 988, 1104, 1258, 1306, 1331-1337, 1640). Only `:936-937` breaks. The others are the dispatcher arms (`len(arms)` 10 to 11, covered), the SELF_DIR and USAGE_LINES check, the helpers-defined-twice check and `refusal_tokens()["record.sh"]`.
    - Fix: the loop must skip `build-template.sh`, or require a token only for scripts that refuse.
    
    **ID:** INV-002
    **CATEGORY:** guard_conditions
    **ASSUMPTION:** M8, the conditional edit of `install_skill.py` in Task 9, is live or dead.
    **STATUS:** ADDRESSED. The consensus has it but disputes the grade, so this is my verdict.
    **SEVERITY:** LOW
    **EVIDENCE:**
    - Verdict: the condition is dead, so M8 is Medium.
    - `src/superclaude/cli/install_skill.py:52` is `shutil.copytree(skill_source, skill_target)`, which copies the whole folder. The e2e test calls that function (`test_release_testing_e2e_install.py:821-824`).
    - There is no plugin mirror (`plugins/superclaude/**/*release-testing*` has no files). No Makefile, pyproject or script names the skill's files.
    - The Safety limb needs "following the plan acts outside scope". Following the plan reads the installer, finds the premise true and stops, so it never acts outside scope.
    - The wording stays a standing out-of-set permission. A one-clause fix ("stop and report") is enough.
    
    **ID:** INV-003
    **CATEGORY:** guard_conditions
    **ASSUMPTION:** M11 is real, and it covers only `SKILL.md:71` and `:158`.
    **STATUS:** UNADDRESSED. The finding is real, but the consensus names too few places.
    **SEVERITY:** MEDIUM
    **EVIDENCE:**
    - Verdict: M11 is real and Medium.
    - The conflicting text is at `SKILL.md:17` (ROLES defined as the three values), `:71` ("every script command below takes the three values as `ROLES`") and `:158` ("pass the three role values to every script").
    - The same bullet is at `src/superclaude/commands/release-testing.md:60`. `test_release_testing_command.py:173-182` requires the two bullet lists to be equal. A fix to `:158` therefore has to be copied to the command file in Task 8.
    - `SKILL.md:40` says "the three scripts share" `common.sh`. The `common.sh` header comments at lines 2 and 9 say "three scripts" too.
    - No test pins any of these sentences, so Medium holds.
    
    **ID:** INV-004
    **CATEGORY:** interaction_effects
    **ASSUMPTION:** M2, M4 and M5 can each be fixed by reordering tasks or moving a test.
    **STATUS:** UNADDRESSED. The consensus gives the problems but not the fix shape.
    **SEVERITY:** MEDIUM
    **EVIDENCE:**
    - Reordering Task 6 and Task 7 is impossible. Task 7's text test needs the SKILL.md once-per-cycle rule that Task 6 writes (plan line 126).
    - The real fix for M5 is one of two things. Either move the `refs/run.md:31` row edit into Task 6, or scope the new "no `gh workflow run` span" test to `SKILL.md` in Task 6 and widen it in Task 7.
    - `text_files()` includes `RUN_MD` (`:143-145`). The exemption at `:1225` is what keeps `run.md:31` green today.
    - Task 8's acceptance (plan line 142) runs the protocol tests, but its `Depends on` names only Task 6. It works only in numeric order, or if the M5 fix scopes the test to SKILL.md.
    - The M4 fix (move test 3 to Task 6) has to change the Task 5 acceptance wording ("1 to 10, 8b, 8c"). It also has to say which file holds test 3: Task 6 puts it in the protocol test file, while Task 5's check reads the build_template file.
    - The M2 fix (move the two gh-reaching cases to Task 3) also edits Task 3's test list. M3 edits that list too, so the fixes touch the same lines.
    
    **ID:** INV-005
    **CATEGORY:** state_variables
    **ASSUMPTION:** The repeat guard in `parse_flags` starts clean on every call.
    **STATUS:** UNADDRESSED
    **SEVERITY:** MEDIUM
    **EVIDENCE:**
    - Plan line 30 and spec 3.3 say "a string of flag names already seen" next to the global `NO_REPEAT`. Neither says the string is reset at the start of `parse_flags`.
    - Task 1's tests source `common.sh` in one bash subprocess and call `parse_flags` directly, several times (plan line 32). With `NO_REPEAT=1` a leftover seen-string would refuse a flag on the second call.
    - `common.sh:84-87` shows `parse_flags` has no such reset today. The State block (`:24-39`) is where the new variables go.
    - Under `set -u`, the three `CODER_*_ARG` variables must be set to empty in that block. Plan line 30 says so.
    
    **ID:** INV-006
    **CATEGORY:** count_divergence
    **ASSUMPTION:** The line numbers and counts the plan relies on are right.
    **STATUS:** ADDRESSED
    **SEVERITY:** LOW
    **EVIDENCE:** All of these match the files as read:
    - `common.sh` lines 52, 84, 89, 102, 156 and 189.
    - `a6-baseline.md:27-29` against `common.sh:239`, `:243` and `:249`. Line 249 starts a backslash continuation, which is why it is listed.
    - The `parse_flags` call lines: promote.sh 230, 534, 573; file-tests.sh 372, 659, 824; record.sh 445, 830, 878, 966.
    - Dispatcher arms are 3 + 3 + 4 = 10, so 11 with `run`. `promote.sh:586-595` has the arm form `run) cmd_run`.
    - `run.md:31`, `SKILL.md:44, 48, 51-55, 64, 78-80, 100`, and `test_release_testing_protocol.py:56, 106-118, 119, 623-627, 899, 917-920, 1225`.
    - Task 9's "five" is five files, including `common.sh`, which is a library and not a script. The wording is harmless.
    
    **ID:** INV-007
    **CATEGORY:** count_divergence
    **ASSUMPTION:** `HOW-WE-WORK.md:308` can be handled by the plan's rule "change only if it holds the same option list".
    **STATUS:** UNADDRESSED
    **SEVERITY:** LOW
    **EVIDENCE:**
    - `src/superclaude/core/HOW-WE-WORK.md:308` names the options in prose: "with optional `--commit <sha>` and `--team <path>`". It is not the bracket list of line 239. The plan's condition is therefore ambiguous.
    - Skipping it leaves line 308 stale. No test pins either line: the checks in `tests/core/test_how_we_work_post_release_route.py` are a byte copy and row phrases that the edit does not touch.
    - The plugin copy has the same lines (239, 308).
    
    **ID:** INV-008
    **CATEGORY:** collection_boundaries
    **ASSUMPTION:** The `Depends on` lines match what each task needs, and the tasks before Task 6 stay green.
    **STATUS:** ADDRESSED
    **SEVERITY:** LOW
    **EVIDENCE:**
    - From Task 2 on, `scripts/build-template.sh` is on disk. Until Task 6 it is not in the Files table, so `test_files_table_names_every_file_and_every_named_path_exists` (`:568-573`) is red during Tasks 2 to 5. No acceptance of those tasks runs it, so this is allowed, as the debate's A-002 agreed.
    - Task 9 depends on Task 7 (it needs the protocol tests green). Task 10 depends on Task 8. Both are consistent with their acceptance checks.
    - Empty-list and single-run cases are in the plan's test lists: the 25-run fixture, the empty list giving `run_not_found`, and one run.
    
    **ID:** INV-009
    **CATEGORY:** sufficiency_challenge
    **ASSUMPTION:** The Blocking and Medium grades are consistent with the grading rule.
    **STATUS:** UNADDRESSED. Only INV-001 is a missing grade.
    **SEVERITY:** LOW
    **EVIDENCE:**
    - Enumerated: M1 to M11 against the unpassable-check test. M1 to M6 are all unpassable or missing, so they are correctly Blocking. M7, M10 and M11 have no check pinning the text. M9 and M8 are Medium for the reasons above.
    - M9 has one caveat. Task 2's "none of the three default strings" (plan line 58) is passable only as a word-level check. A plain substring check of `main` would hit words like "remaining" or "domain" in the script.
    - `test_release_testing_promote.py:506-510` already uses `\bmain\b`, so the word-level reading is the existing convention. Medium holds.
    - Task 1's acceptance "`common.sh` contains no `jq` check" (plan line 40) is false as literally written, because `common.sh:209` and `:227` already use `jq`. It means "none added". This is wording only.
    
    **ID:** INV-010
    **CATEGORY:** guard_conditions
    **ASSUMPTION:** Folder-wide script scans from other test files will accept `build-template.sh`.
    **STATUS:** ADDRESSED. Task 9's glob run catches them.
    **SEVERITY:** LOW
    **EVIDENCE:** `test_release_testing_promote.py:497-536` scans every file in `scripts/` for:
    - `\bmain\b`, `origin/[A-Za-z0-9]` and banned flags (plain substring, including `--auto`);
    - `branch-roles` and `.github/`;
    - `src/superclaude/skills`;
    - em and en dashes.
    
    A header comment in the new script that mentions `.github/workflows/...` would fail. The plan names only the three default strings.
    
    **ID:** INV-011
    **CATEGORY:** state_variables
    **ASSUMPTION:** The fake `gh` can sleep, and `timeout` can be hidden from `PATH`, without changing the harness.
    **STATUS:** UNADDRESSED
    **SEVERITY:** LOW
    **EVIDENCE:**
    - `release_testing_fakes.py:121-122` runs `resp["run"]` commands before answering, so `run=[["sleep","5"]]` makes a sleeping fake. `FakeGh` needs no change.
    - `ScratchRepo.env()` (`:430-437`) always puts `/usr/bin:/bin` on `PATH`, and GNU `timeout` lives there. The hidden-`timeout` case needs a custom `PATH` passed through `run(env=...)`, with the other tools linked in. The plan does not say so.
    - The fake `gh` records each call before answering (`:101-102`), so a timed-out call still shows in the call log.
    
    Skipped: I did not run any tests, read `.dev/reflect/` folders other than the transcript, or read the Coder workflow itself. Everything above comes from reading files.
    
    SUMMARY: total 11, ADDRESSED 4, UNADDRESSED 7 (HIGH 1, MEDIUM 3, LOW 7)

## Scoring Matrix

Winner means the variant whose card position stood after the debate (grade and claim); "none" means the point was dropped as not a finding. Confidence follows the skill calibration (unanimous 90-100, majority 70-89, contested 50-69).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | none (drop) | 85% | Layout difference only; both advocates settled on Drop |
| S-002 | none (Note on cards, not a plan finding) | 85% | Vocabulary differs; the grading rule decides, not the label |
| S-003 | Variant 1 | 80% | Variant 1 cites repository lines and quotes; Variant 2 cites plan and spec spans only and ran nothing (variant-2-original.md:11) |
| C-001 | both (same defect) | 97% | V1.F4 = V2.F1; spec source.md:198 vs plan 165-169; unanimous Blocking (Missing) |
| C-002 | Variant 1 | 92% | Plan 51 vs 53 and 57: interim body makes no gh call yet tests need one; unanimous Blocking (Decision) |
| C-003 | Variant 1 (narrowed) | 88% | Plan 66 and 68 mix version_missing/mismatch into the scan; source.md:185 wants a normal dispatch; "never dispatches" dropped by both |
| C-004 | Variant 2 advocate (Medium) | 88% | Variant 1 advocate conceded: Wave 1 step (e) and the Ends-when cell (plan 109, SKILL.md:59) keep the row usable; SKILL.md:100 is ambiguous, not blocking |
| C-005 | Variant 2 (split into two) | 92% | Task 5 needs test 3 that Task 6 writes (plan 82, 99, 111); Task 6 needs no gh workflow run text while refs/run.md:31 keeps it until Task 7 (test :143-145, :1225) |
| C-006 | unresolved | 55% | Real finding. V1 advocate and fault-finder: Medium (install_skill.py:52 copytree, condition dead); V2 advocate: Blocking (Decision) (plan 152 "fix" is a standing out-of-set permission). Settled by the orchestrator as Medium, see merge-log |
| C-007 | Variant 1 (grade raised) | 92% | Both advocates re-verified test :81-102, :991-1019: backticked CODER_* names fail the line-word test; Blocking (Decision) |
| C-008 | Variant 1 (narrowed) | 85% | Test 3 limb false (plan 82, 111); script-text bullet only in Task 2 acceptance (plan 58) and test 10 only via catch-all (plan 99); Medium |
| C-009 | Variant 1 | 85% | release-pipeline.md:107 goes stale; outside allowed set (source.md:202); Medium |
| C-010 | none (drop) | 88% | No acceptance check before Task 8 runs the command test (plan 114, 129, 142) |
| C-011 | none (drop) | 92% | The matrix is a reflect-run artifact, not plan or spec; V2 advocate changed position |
| X-001 | none (drop) | 88% | V1.F7 asks for no out-of-set edit; no contradiction with V2.F3; V2 advocate changed position |
| X-002 | Variant 2 | 90% | Test 3 is present but deferred (plan 82, 111); V1.F6's absence claim is wrong |
| X-003 | Variant 2 | 90% | Grading inconsistency real; V1.F5 raised to Blocking (Decision), V1.F8 dropped |
| X-004 | Variant 1 | 92% | Task 2 is unpassable; Variant 2's silence is an omission |
| A-001 | accept | 97% | Spec section 7 gate is a plan deliverable |
| A-002 | accept, qualified | 85% | Checks bind in task order only where the task's own acceptance runs them (why C-010 drops, C-005 stands) |
| A-003 | accept | 90% | Allowed set binds the plan; V1.F7 asks for no out-of-set edit, so not CONTRADICTED |
| A-004 | qualify | 85% | Cited lines hold; accurate lines do not prove conclusions; V2's matrix cite lacks its folder |
| A-005 | accept | 90% | Rule grades what correcting the text changes, applied evenly |
| A-006 | reject | 95% | coverage-matrix.json is a reflect artifact, not a plan finding |

## Convergence Assessment
- Points resolved: 23 of 24 (all except C-006, whose grade split Medium versus Blocking (Decision) remains between the advocates)
- Alignment: 95.8% (23/24; denominator = 3 S + 11 C + 4 X + 6 A)
- Threshold: 80%
- Taxonomy coverage gate: L1 (S-001, S-002, S-003, A-004), L2 (C-002, C-005, C-007, and others), L3 (C-001, C-003, C-004, C-006, X-003, A-001, A-002, A-005) all covered; no forced round needed
- Invariant probe gate: 1 HIGH UNADDRESSED item (INV-001), so convergence is BLOCKED_BY_INVARIANTS despite the score
- Status: BLOCKED_BY_INVARIANTS (agreement 95.8% >= 80% and taxonomy covered, but INV-001 was found after the last debate round and no advocate round follows at depth standard; it is verified by the orchestrator and carried into the merged review as MR-7)
- Unresolved points: C-006
- Position changes in Round 2 (not sycophancy: each came with new file evidence): V1 advocate moved C-004 Blocking to Medium, C-006 Blocking (Safety) to Medium, C-010 Note to Drop, C-005 to two findings; V2 advocate moved C-011 Medium to Drop, X-001 Medium to Drop, C-004 stayed Medium, C-006 Blocking (Safety) to Blocking (Decision) and added M11.
