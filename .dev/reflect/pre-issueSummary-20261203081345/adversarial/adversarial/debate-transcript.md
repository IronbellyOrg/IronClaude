# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: see Convergence Assessment at the end
- Convergence threshold: 80%
- Focus areas: All (disputed points a to h, F1, A-001 to A-003)
- Advocate count: 2 (variant 1 advocate on opus, variant 2 advocate on haiku, fault-finder on sonnet)

## Round 1: Advocate Statements

### Variant 1 Advocate (opus, reviewer-1-card)
**Position**: Variant 1 is right on (a) the `sc:` prefix, (g) the `gh pr merge` conflict and (h) the D08 glossary line. Variant 2 is right on (b) the wrong test named at plan line 105 and (c) the missing writing-step check. Variant 2's kill-test Blocking (d) does not meet the bar the issue's Done-when sets.

**Steelman of Variant 2**: A QA reading that tests each acceptance line against what the tests would really do. It caught that plan line 105 names a test that cannot fail, and that the carried #806 rule "every writing step names a template" (accuracy-check.md:17) has no check enforcing it. Variant 1 missed or under-graded both although its card lists test_worker_contract.py:1922-1931 as read. It also fairly notes the Constraint and the plugin copy conflict.

**Per point**
- (a) Blocking (Decision), variant 1 right. `_OTHER_COMMANDS` holds `"sc:closeout"` etc. (tests/core/test_how_we_work_routing_table.py:27-37); the test captures `sc:closeout` from `` `/sc:closeout` `` and compares with `==` at line 288; `_POST_REFRESH_ADDITIONS` holds bare names (tests/recommend/test_routing_refresh.py:37). A bare `coordinator` in `_OTHER_COMMANDS`, as plan line 111 says, fails the plan's own acceptance run at line 114.
- (b) Blocking (Decision), variant 2 right, variant 1 missed it. `test_never_as_worker_check_fails_when_command_removed` (test_worker_contract.py:1922-1931) removes the command from a patched copy and expects the check to raise; if the real contract lacks the command, the check still raises and that test still passes. The test that fails is `test_never_as_worker_list_names_every_listed_command` (line 1362) through `_check_never_as_worker` (1190-1196). Plan line 105 is false as written.
- (c) Blocking (Missing), variant 2's grade is right. The requirement is accuracy-check.md:17 and source.md:11. The plan's tests check only the reverse direction (plan line 79); plan line 56 states the converse and nothing tests it; plan line 41 and Task 2 fix writing waves as 5, 8, 9 but no test asserts those rows name a template. R1-5's fix is right, its Note grade is too low.
- (d) Note at most. The kill test comes only from analyst row section-04.md:105 ("Done when (NOT-COVERED only)"), not the issue's Done-when. Section-04.md:108 assigns kill-and-restart tests to the persistence stages (FR-29, S15a). Plan line 24 records the deferral with a reason and names S15a, so it is valid. At most a Note: plan line 30 still lists S04-F10 as a source row without saying it is partly covered.
- (e) R1-3 Medium (holds); F3 drops to Note (concedes). Nothing breaks: test_closeout_protocol.py:3819-3825 requires `/sc:closeout` only on lines that also contain `/sc:agent`; the only test reading docs/user-guide/commands.md is test_worktrees_command.py:128, and its CHANGELOG check (line 138) reads only the worktrees entry. The developer guide line 982 claims to copy the contract list; after Task 7 it is stale and the Constraint at plan line 19 forbids fixing it: real defect, nothing named rests on it, Medium. A missing commands.md row is minor drift, Note.
- (f) Medium, variant 1 slightly better. An implementer obeying the Constraint literally skips the plugin copy and breaks test_routing_plugin_parity.py:38; Task 8's acceptance (line 115) catches it, so not Blocking.
- (g) Medium, variant 1 right. SPEC.md:157 holds `gh pr merge --match-head-commit` inside the range plan line 41 says to copy; plan line 46 forbids it; the acceptance line wins.
- (h) Medium, variant 1 right with a correction: DECISIONS.md:363 (item 9) says "HOW-WE-WORK.md and the command text, with a pinned test"; plan line 22 keeps it only in the command; plan line 66 carries item 7's content (DECISIONS.md:361), not item 9's family glossary. Done-when does not require it, so Medium.
- F1/X-003: Note, variant 1's Medium too high. The fallback "a later child of 716" contains 716 and passes the check at plan line 44; plan line 21 says names are labels.
- A-001: ACCEPT with a qualification (visible once tests run).
- A-002: QUALIFY, real risk neither card caught, Medium. The audit scans src/superclaude/skills, commands and agents (test_worker_contract.py:2698-2702) for `gh pr`, `gh api`, `git push`, `git commit` etc. (2706-2709); every hit must be classified (2763-2769); Will Not Do bullets such as "never `gh pr merge`" or a wave 6 `gh pr` line would hit; the closeout SKILL.md has none; the plan neither steers text away from these tokens nor adds rows, and Tasks 5 to 9 run only targeted test files.
- A-003: ACCEPT. Section-04 rows are analyst inputs; plan line 24 scopes out the kill test.

**Concessions**: missed (b); R1-5 Note is too low; F3 Medium and F1 Medium too high; R1-4 misread which D08 item the plan's glossary line carries; neither card ran the tests or caught A-002.

### Variant 2 Advocate (haiku, reviewer-2-card)
**Position**: Variant 2 contributes two strong blocking findings (the reversed removal-test outcome, the missing writing-step/template check). It withdraws its restart-test blocker, accepts variant 1's routing-token blocker, and retains FAIL on three verified grounds.

**Steelman of Variant 1**: Acceptance instructions must match the actual tests. The routing finding is concrete (expected set holds `sc:` names compared by exact equality; the other test uses bare names). It also notices the wave-7 command-source conflict and D08's second glossary destination.

**Per point**
- (a) ACCEPT, Blocking (Decision), variant 1 right; variant 2 missed it. Evidence tests/core/test_how_we_work_routing_table.py:27-37,287-288; tests/recommend/test_routing_refresh.py:37.
- (b) ACCEPT, Blocking (Decision), variant 2 right. The removal test passes when the checker raises; the positive membership test fails against a deficient real contract (test_worker_contract.py:1362-1363, 1922-1931; plan line 105).
- (c) ACCEPT, Blocking (Missing), variant 2 stronger. Required by source.md:11; Task 5 checks only that templates are referenced and references resolve, which pass when a writing wave says `none`; Task 2 already names writing waves 5, 8, 9 so the check is practical (plan lines 41, 56, 79).
- (d) REJECT the blocker, variant 2 overreaches. The kill/restart check is in an analyst row (section-04.md:104-108); plan line 24 defers runtime verification and keeps static stub-first checks; SPEC.md:499 assigns it to S15a.
- (e) QUALIFY. No inspected requirement mandates a user-guide or changelog entry (test_worktrees_command.py:124-141). The developer guide copy is incomplete, but the closeout test (test_closeout_protocol.py:3819-3825) checks only closeout, so no test failure is established.
- (f) QUALIFY, Note, variant 2's grade is better. Task 8 expressly requires the copy and byte equality (plan lines 111-115); variant 1 is correct that skipping it breaks parity.
- (g) ACCEPT, Medium, variant 1 right (SPEC.md:157; plan lines 41, 46).
- (h) ACCEPT, Medium, variant 1 right (DECISIONS.md:361-363; plan lines 22, 66, 89, 111).
- F1/X-003: REJECT, no finding, variant 2 right (plan lines 41, 44).
- A-001: QUALIFY. Literal differences matter when they alter a named acceptance outcome, as in (a) and (b); not every wording defect is blocking.
- A-002: REJECT the sufficiency assumption. The audit scans all skill, command and agent files (test_worker_contract.py:2683-2708, 2739-2769, 4192-4200) and even descriptive or prohibitory matching lines need classification; this is a conditional integration risk, not a verified inevitable failure before the new text exists.
- A-003: QUALIFY. The issue, corrected source requirements and task acceptance criteria define Missing; analyst rows inform interpretation but do not expand a skeleton into runtime implementation.

**Concessions**: withdraws R2-1; accepts variant 1's routing blocker; accepts the developer-guide, wave-7 and glossary concerns with the qualifications above. States that runtime recovery and full-suite compatibility remain unverified.

## Round 2: Rebuttals
### Variant 1 Rebuttal (opus)
Paths relative to the repo root; "plan" = TASK-WF-issueSummary-20261203-080938.md.
- POINT 1, (d): Note. Section-04.md:105 has two parts: the incomplete-file label (covered statically by Task 1, plan line 30, and the stub-first rule at plan line 52) and "a re-run finishes without a second file" (not in the plan's rule text). Statically testable only as a rule sentence in SKILL.md. Only a Note: analyst row, not the issue's Done-when; section-04.md:108 assigns restart tests to FR-29 and S15a; plan line 24 defers with a reason and names S15a. Fix: add one sentence "a re-run finishes the existing incomplete file; it never starts a second one".
- POINT 2, (f): Medium. Plan line 19 "Edit only under src/superclaude/ and tests/" versus plan line 111 (byte copy into plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md). Task 8's acceptance at line 115 catches a skipped copy, so not Blocking. Task 9's `.claude/` writes come from `make sync-dev`, which line 19 allows. The same Constraint also bars the R1-3 fix (developer guide). Medium because the scope rule is wrong in substance on one required path and one needed fix.
- POINT 3, (e) F3: Note. docs/user-guide/commands.md lists every peer command (`/sc:impact` line 64; `/sc:graph`, `/sc:issue`, `/sc:closeout`, `/sc:sweep`, `/sc:worktrees` lines 101-105); CHANGELOG mentions them 23 times. A convention, not a requirement: the only test reading commands.md is test_worktrees_command.py:128-141 and checks only worktrees text; the Done-when names no docs.
- POINT 4, F1: Note, not dropped. "the nearest of ... that the issue 716 review assigns" depends on a review the implementer may not have; the fallback "a later child of 716" passes the check at plan line 44; line 21 says names are labels.
- POINT 5, A-002: Medium. Plan line 104 (Task 7) runs tests/skills/test_worker_contract.py, which holds `test_every_write_verb_hit_is_classified` (4192-4193 calling `_check_all_classified`, 2763-2770); the audit scans every line of src/superclaude/skills, commands and agents (2698-2702, 2739-2760) for `gh pr`, `gh api`, `git add|commit|push|merge|stash|update-ref|worktree add|remove` (2706-2709), read-only and prohibiting prose included (2694-2695). Plausible hits: wave 7 Commands cell in SKILL.md copied from SPEC:157 (Task 2's ban on `gh pr merge`, plan line 46, covers refs only; Task 3's ban at line 57 names instructions, not the token); a Will Not Do bullet naming `gh pr merge`, copied word for word into commands/coordinator.md by Task 4 (line 66), so the hit appears twice; wave 6/7 commands written out as `git add`, `git commit`, `git push`; a wave 8 `gh pr view`. The closeout SKILL.md and command have no hits (only scripts/). The plan gives no guidance. Medium not Blocking: caught by the named acceptance at line 104 with a message listing each line; fix is mechanical (a `never-worker` row is valid once Task 7 puts `/sc:coordinator` on the list); no decision, number or Done-when item changes. Fix: in Task 7 add WRITE_VERB_CLASSIFICATION rows or tell Tasks 3 and 4 to name the merge command without the literal `gh pr merge`.
- POINT 6: accepts the withdrawal of the (d) blocker and F3 as Note; rejects (f) as Note and F1 as "no finding".
- Concessions: (d) rests on a precise gap (the re-run half of section-04.md:105); A-002 stays Medium.
- Final grades: (a) (b) (c) Blocking; (f) (g) (h) R1-3 A-002 Medium; (d) F3 F1 Note.

### Variant 2 Rebuttal (haiku)
- POINT 1, A-002: Medium; variant 1's revised reading holds with qualifications. Task 7's acceptance (plan line 104) runs the whole test_worker_contract.py file, so it includes `test_every_write_verb_hit_is_classified` (test_worker_contract.py:4192-4193); audit roots at 2698-2702; matching at 2706-2709, 2739-2770; prohibitory prose also needs classification. A matching token is likely, not inevitable: SPEC.md:157 holds `gh pr merge`, plan lines 41, 46, 52, 66 copy command lists and boundary bullets, but FR-24 to FR-26 do not themselves force the literal token into a bullet. Keep A-002 as a new Medium finding cross-referenced to R1-2 (R1-2 is about conflicting wave instructions, A-002 about classification of matching lines anywhere in the new primitives). Task 7 catches it.
- POINT 2, (f): changed to Medium; variant 1's reading holds. Plan line 19 literally excludes both the plugin destination required at line 111 and the developer-guide repair (docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982). Plan lines 111-115 keep it from Blocking. Widen the permitted paths; keep R1-3 separate for the stale documentation, without counting the Constraint twice.
- POINT 3, (d): Note; variant 1's narrower reading holds. The re-run clause exists at section-04.md:105; neither Task 1 nor the stub-first rule (plan lines 30, 52) includes it. The live issue body's Done-when requires the layout and structural tests, and its stub-first feature requires readable partial files, not same-file completion on re-run. The runtime test is deferred at plan line 24.
- POINT 4, F1: drop. Plan line 41's fallback "a later child of 716" handles an unavailable review, satisfies the check at line 44; line 21 calls names labels. No verified defect remains.
- POINT 5, (c): Blocking (Missing), both advocates agree. Required at source.md:11; neither Task 3's acceptance (plan lines 55-58) nor Task 5's list (line 79) enforces writing-wave to template; line 56 states the converse. Writing waves need no language detection: plan line 41 fixes them as 5, 8, 9. Final fix: state the writing-wave/template mapping in acceptance, assert it in Task 5, add a negative case replacing a required template with `none`. R1-5 and R2-2 are one finding.
- POINT 6: changes (f) from Note to Medium and accepts A-002 as a separate Medium integration finding.
- Concessions: accepts the re-run omission as a Note; F1 remains dropped.

## Round 2.5: Invariant Probe
Run by one independent fault-finder (sonnet). Full table in invariant-probe.md: 9 findings, 2 HIGH UNADDRESSED (INV-001 write-verb audit, INV-009 sufficiency), 3 MEDIUM UNADDRESSED, 1 LOW UNADDRESSED, 3 ADDRESSED. Round 3 does not run at depth standard.

## Round 3: Final Arguments
Skipped: depth=standard.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | agreed (equal) | 95% | same card layout |
| S-002 | Variant 1 on grade accuracy, Variant 2 on (b), (c) | 80% | final grades: 3 Blocking (a, b, c), none from R2-1 |
| S-003 | agreed | 90% | identity of reviewer 2 stays unverified; no effect on merged grades |
| C-001 (a) | Variant 1 | 97% | tests/core/test_how_we_work_routing_table.py:27-37, 287-288; variant 2 advocate conceded |
| C-002 (b) | Variant 2 | 97% | tests/skills/test_worker_contract.py:1362-1363, 1922-1931; variant 1 advocate conceded |
| C-003 (c) | Variant 2 (grade), Variant 1 (fix shape) | 95% | source.md:11 versus plan lines 56, 79; one finding, R1-5 merged into R2-2 |
| C-004 (d) | Variant 1 | 92% | section-04.md:105 is an analyst row; plan line 24 defers; variant 2 withdrew the blocker; residual Note |
| C-005 (e, R1-3) | Variant 1 | 88% | docs/developer-guide/...:982; no test consequence; Medium |
| C-006 (e, F3) | Variant 2 on "not required", Variant 1 on convention | 80% | docs/user-guide/commands.md:101-105; no test requires an entry; Note |
| C-007 (f) | Variant 1 | 85% | variant 2 advocate moved from Note to Medium; plan line 19 versus 111 and 982 |
| C-008 (g) | Variant 1 | 95% | plan-sources/SPEC.md:157 versus plan line 46 |
| C-009 (h) | Variant 1 | 90% | DECISIONS.md:363 versus plan line 22 |
| C-010 (F1) | Split (Note versus drop) | 55% | orchestrator rules drop: fallback at plan line 41 and check at line 44 |
| C-011 (F4, R2-5) | agreed | 95% | plan line 52 sentence is garbled |
| C-012 (F5) | agreed | 95% | both reject |
| X-001 | Variant 1 (Medium) | 85% | same as C-007 |
| X-002 | agreed | 85% | same as C-006 |
| X-003 | Split | 55% | same as C-010 |
| A-001 | agreed (qualified) | 85% | literal wrongness matters when an acceptance outcome changes |
| A-002 | agreed | 85% | Medium merged finding; probe rated HIGH |
| A-003 | agreed | 90% | the Done-when, not analyst rows, sets the Missing bar |

## Convergence Assessment
- Points resolved: 19 of 21 (S 3, C 12, X 3, A 3; the two split points are C-010 and X-003, the same F1 question counted twice)
- Alignment: 90%
- Threshold: 80%
- Taxonomy gate: L1, L2 and L3 all covered (no forced round)
- Invariant gate: BLOCKED_BY_INVARIANTS (INV-001 and INV-009 are HIGH and UNADDRESSED per the probe); disposition in invariant-probe.md (carried as merged finding M5, risk accepted and listed in the return contract)
- Status: CONVERGED on diff points (0.90); invariant gate blocked and acknowledged
- Unresolved points: C-010 and X-003 (F1; the orchestrator ruled "dropped")
