# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 (invariant probe, see `invariant-probe.md`) plus one forced round for taxonomy level L1 (S-003, S-004)
- Convergence achieved: 100% of diff points (20 of 20 agreed or shared); status BLOCKED_BY_INVARIANTS (4 HIGH-severity UNADDRESSED invariants)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant A = reviewer 1, haiku class, analyzer lens; Variant B = reviewer 2, opus class, qa lens)
- Diff points: 20 (S-001 to S-004, C-001 to C-010, X-001 to X-003, A-001 to A-003)
- Taxonomy levels (AD-5): L1 surface S-003, S-004; L2 structural S-001, S-002, C-001, C-006 to C-010; L3 state mechanics C-002 to C-005, X-001 to X-003, A-001 to A-003
- Advocate transcripts are the advocates' returned texts, saved by the orchestrator; the advocates were read-only and wrote nothing.

## Round 1: Advocate Statements

### Variant A Advocate (haiku, analyzer lens; reviewer 1 card)

**Position**: Variant A is stronger on whether the plan can actually be followed: it identifies an acceptance check that runs before the files it checks are synchronized, and a resume instruction that the worker's own guard refuses. Its Blocking grade for the missing plan input is justified because the plan requires task counts from a ledger while requiring preflight to create no ledger. Variant B contributes a genuine additional blocker: the contract writer has no defined input for the explanation required when work stops.

**Steelman of Variant B**:
Variant B's strongest argument is that a status report must preserve the executor's actual explanation, not manufacture one from a stop code. The existing review instructions require an explanation of the proposed acceptance, reason and cost if wrong, while the ledger's blocked and halt records contain no dedicated fields for those explanations. The plan nevertheless requires that explanation in the written contract without defining how the writer receives it. This is a requirement-coverage defect, so B's Blocking grade is right. B also correctly identifies the missing nested-command test updates (the plan adds implement's nested impact call, but the existing test compares that registration with a separate expected map and then checks that map against another literal list). B explicitly leaves the existing implement tests unread, which limits its conclusions about intermediate acceptance checks.

**Key strengths claimed**:
1. A finds a concrete ordering failure, not a wording problem. The existing test requires the plugin command and skill to equal their source copies byte for byte (tests/skills/test_implement_commit_option.py:136-138). The skill-editing task requires the implement tests to pass (plan:124-136), but the plugin refresh comes only after the later static-test task (plan:225-233). Blocking is justified.
2. A traces the approval-resume route through the guard that runs first. The plan preserves a flag-free resume command (plan:185-191). The worker contract says converted commands without the flag are refused before anything runs, and places the approval-recording step after the guard passes (WORKER-CONTRACT.md:16-22, 349-351). Blocking is justified because the repair changes the approval-resume behaviour.
3. A treats the missing plan input as more than an optional detail: the writer must obtain total task counts from the ledger, "never from arguments" (plan:64-73), yet preflight must return the plan hash and total task count without creating a ledger (plan:95-102).
4. A's nested-command finding has a directly checkable failure (test_worker_contract.py:2480-2494, 2551-2578); both variants grade it Blocking.

**Weaknesses identified in Variant B**:
1. B undergrades the missing plan input as Medium; ease of repair does not make it non-blocking.
2. B misses an existing acceptance-check obstacle: it did not read the existing implement tests, so it missed the byte-equality test.
3. B misses the guard-before-recording dependency in the resume route.

**Concessions**:
- A is incomplete: B's missing explanation-input finding should be retained as Blocking.
- The "Decision" label A gave the mirror problem means execution order, not a new owner ruling.
- B's unread-test declaration is an evidence gap, not a claim that those tests pass; its silence on the resume conflict is not an opposing argument.

**Shared assumptions**:
- A-001 QUALIFY: all nesting checks live in one test file; a search of tests/ for the two map names found only the worker-contract test file, which supports the narrow claim, not the claim that no indirect consumer exists.
- A-002 QUALIFY: workflow repairs blocking findings on a copy, at most two fix cycles; findings concern plan tasks, not the source issue; "every failed review is automatically revised" is too broad (src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3,19-23,41-57).
- A-003 REJECT: executor text must be neither prohibited nor trusted as authority; descriptive blocked text can be accepted as report content without authorizing continuation or controlling status (source.md:143-148).

**Per-point view**:
- C-002: A wins, 95%. C-003: B wins, 95%. C-004: A wins, 99%. C-005: A wins, 98%. X-001: A wins, 95%. X-002: A wins, 99%. X-003: A wins, 98%.

### Variant B Advocate (opus, qa lens; reviewer 2 card)

**Position**: Variant B is the more complete card. It alone catches the missing input for the question text the contract must carry (R2-F2), and its grades follow the severity rule more closely than A's uniform "all Blocking". But the repository shows Variant A is right on all three disputed points: the mirror-ordering failure, the conflict between the resume route and the brief guard, and the grade of the missing plan input. The merged card should take B's R2-F2 and its coverage audit together with A's R1-1 grade, R1-3 and R1-4.

**Steelman of Variant A**:
A's strongest case is that every one of its four findings is a defect that stops execution, proved from text on disk. R1-3: tests/skills/test_implement_commit_option.py:136-138 requires the plugin command and SKILL.md to be byte-identical to the src copies; Task 6 edits src (plan:110); Task 7's check runs `-k "implement"` (plan:136), which selects that module; the copy happens only in Task 14 (plan:229). R1-4: guard case 1 (WORKER-CONTRACT.md:17) refuses a flag-free `Command:` line once every copy has the section; Task 11 keeps the resume line flag-free (plan:185, 191; current text at WORKER-CONTRACT.md:351). R1-1: refs/ledger.md:129 reads "for each id in T1..TN (source order)": the task list comes from the plan, not the ledger; plan:66 says `tasks_total` comes from the ledger "never from arguments", which cannot give a correct total for any run that stops early nor for `--plan-only`. A looked at test files outside test_worker_contract.py and treated "the acceptance check cannot pass as written" as Blocking.

**Key strengths claimed**:
1. R2-F2 is a real Blocking defect A missed. UI-10 (source.md:83) and UI-11 (source.md:89) require executor-authored `blocked_question` text (proposed acceptance, reason, cost-if-wrong, fix-or-resume wording for no-snapshot, head-moved, no-evidence). That text exists only as the executor's explanation (refs/qa.md:254). The ledger patterns hold none of it (archive_workspace.py:49-53, 61). Plan:66 gives `write` no text input yet plan:88 makes the text an acceptance criterion. The stakes are safety, not wording: WORKER-CONTRACT.md:351 copies "the reason and cost-if-wrong" from the confirmed explanation into Ruling lines, so boilerplate invented by the helper would flow into a Ruling the person approves (qa.md:256).
2. R2-F1 equals A's R1-2 and is correctly Blocking (test_worker_contract.py:2492-2494, 2480-2489, 2551-2561).
3. Graded findings rather than a uniform grade: Medium for R2-F4 (index.lock token) and R2-F5 (grammar examples), Note for R2-F6 and R2-F7. A's calibrator scored A's classification clarity 0.72 against B's 0.90.
4. R2-F5 is not covered elsewhere: the only use of `ledger-grammar-block` in tests is test_implement_severity_static.py:211-213, which pins the regex text inside ledger.md; no test parses the grammar examples with archive_workspace.py's patterns.
5. The coverage audit (14 matrix_gaps) is the only check of the spec body against the matrix; it found source.md:256 absent from the plan.

**Weaknesses identified in Variant A**:
1. A misses R2-F2 entirely, leaving a safety-relevant text without a source.
2. A labels R1-3 "Decision" when it is an ordering defect.
3. A's all-Blocking card gives no signal on the lower-cost gaps B found.
4. A's R1-1 citations are indirect (ledger.md:129-130 is resume pseudocode); source.md:166 is the strongest anchor.
5. A missed a second defect next to R1-3: test_implement_commit_option.py:19 and :131 cap SKILL.md at 230 lines (SKILL_LINE_CAP = 215 + 15) and it already has 221; Task 7's ten-statement section plus Task 8's clauses will exceed 9 lines, so even after the mirror is fixed the `-k implement` check and Task 14's full run fail on the cap.

**Concessions**:
1. C-004 / X-002: B missed the mirror-ordering failure; it listed "did not read test_implement_*.py" as unverified instead of reading them. B also missed the line-cap failure, as A did.
2. C-005 / X-003: B missed the guard conflict; B read WORKER-CONTRACT.md:341-365 and reported no defect, but :351 together with guard case 1 at :17 makes the flag-free resume Task refusable once Task 6 lands; source.md:303 names line 351 as needing a reconciling edit.
3. C-002 / X-001: B under-graded R2-F3 as Medium. Plan:66 fixes a design rule that cannot yield `tasks_total` from the ledger (the ledger lists only started tasks, ledger.md:129; legacy ledgers have no PLAN: line for plan_sha256, archive_workspace.py:47). Correcting it changes a named design statement and the `write` interface every exit path uses: Blocking.

**Shared assumptions**:
- A-001 ACCEPT: a grep of tests/ finds UNATTENDED_EXPECT only in test_worker_contract.py; caveat: other test files pin the implement command and skill files.
- A-002 QUALIFY: most findings are plan-level; but the fix for C-005 must choose between changing the brief guard (WORKER-CONTRACT.md:17, a cross-command safety boundary) and carrying `--unattended` on the resume Task (which conflicts with "never writes a Ruling", UI-11); that touches owner decisions D2 and O5 (source.md:217) and may need the owner's ruling.
- A-003 QUALIFY: the spec already expects executor-authored question text (source.md:83, 89); the rule is not "no free text" but "the helper treats that text as untrusted data and never parses it for status" (source.md:148; gate refusals admit counts and the report path only, source.md:127).

**Per-point view**:
- C-002: A wins, 75%. C-003: B wins, 85%. C-004: A wins, 90%. C-005: A wins, 85%. X-001: A wins, 75%. X-002: A wins, 90%. X-003: A wins, 85%.
- Limits: pytest was not run; `-k "implement"` selecting the module rests on standard module-name matching; the line-cap overflow is inferred from 221 lines and the size of the planned additions.
## Round 2: Rebuttals

### Variant A Rebuttal

**Response to criticisms.** Variant A remains right about its four execution blockers, but its card was incomplete and two classifications need correcting.

1. The missing explanation input (R2-F2) is a real omission in A. The helper must preserve the executor's proposed acceptance, reason and cost if wrong; the plan requires that content (plan:66, :88; source.md:83-89) but defines no input for it. Accepting descriptive text does not mean trusting it to authorize continuation or choose the status. Keep it as a separate Blocking finding.
2. The missing plan input stays Blocking, not Medium. The plan requires the total task count to come from the ledger (plan:66) while preflight forbids creating a ledger and still requires the plan hash and total count (plan:95-100). Following both is impossible; repair changes the stated source of those facts and defines the no-ledger path.
3. The mirror problem is an ordering defect, not an owner decision (test_implement_commit_option.py:136-138; plan:136, :225-233). A's Blocking grade stands; its "Decision" label does not.
4. A's four Blocking grades do not justify making every merged finding Blocking. B found smaller coverage and interface gaps that deserve Medium or Note. A also missed the line-budget risk; B's claim that overflow is inevitable needs qualification.

**Updated assessment** (merged retains the evidence under one finding, not counted twice):

| Finding | Keep | Grade | Merge note |
|---|---|---|---|
| R1-1 missing plan input and no-ledger handling | Yes | Blocking | Merge with R2-F3; cover early refusals, preflight and incomplete ledgers |
| R1-2 nested-command test updates | Yes | Blocking | Merge with R2-F1; both expected-nesting definitions |
| R1-3 mirror refresh after tests that need it | Yes | Blocking | Separate ordering defect; replace "Decision" with an execution-order classification |
| R1-4 resume command versus the guard | Yes | Blocking | Separate plan fix; preserve the existing confirmation-recording checks; do not weaken the guard |
| R2-F1 | Yes, merged | Blocking | Duplicate of R1-2 |
| R2-F2 no input for the stop explanation | Yes | Blocking | Separate; define the descriptive-text input; test fix-or-resume wording when acceptance is ineligible |
| R2-F3 | Yes, merged | Blocking | Duplicate of R1-1; raised from Medium |
| R2-F4 index.lock input | Yes | Medium | Define how the caller supplies the outcome and lock path without a new STOP code; keep the wait-and-recheck rule (WORKER-CONTRACT.md:46) |
| R2-F5 grammar-example test | Yes | Medium | Required by source.md:256; plan:69 compares only shared patterns |
| R2-F6 model-run behaviour proved by text pins | Yes | Note | Verification limit, not a demand for a live run in this plan |
| R2-F7 banned `=` prefix forms in parse | Yes | Note | Wave 0 still rejects them afterwards |

**Open disagreements.** The grade dispute over the missing plan input is resolved (both support Blocking). Two conclusions need agreement: (a) whether the resume repair needs the owner; A: no new owner decision, because the existing contract already separates recording the person's confirmation from executing the command (WORKER-CONTRACT.md:349-351); (b) whether line growth is a demonstrated blocker; A: the cap and remaining space are verified (cap 230 = 215 + 15, test_implement_commit_option.py:18-19, :129-131; SKILL.md has 221 lines, leaving 9) but "ten statements necessarily mean ten added physical lines" is not accepted; keep an explicit line-budget concern as a Medium finding, do not claim an observed failure, and do not silently raise the cap.

**New evidence.** A normally formatted Task 7 adds a heading, ten statement lines and a STOP row (12 lines, reaching 233 before Task 8's clauses). A mechanically compressed layout can fit at 230 (one heading, one long paragraph, one STOP row, six single-line clauses, no blank lines): physically possible, not readable or tested. The resume conflict needs a plan fix: (1) the guard runs first and refuses a converted command without the flag; a worker cannot repair its brief after refusal (WORKER-CONTRACT.md:16-22); (2) confirmation recording is already a separate preparation step: after the guard passes, the designated worker checks and records the person's relayed confirmation before running its command line (WORKER-CONTRACT.md:349-351); (3) the unattended command can consume the existing record without writing it (source.md:89). Therefore repair the plan's requirement to keep the resume command flag-free: keep the authorized preparation step outside the unattended invocation, then run the command with its required unattended arguments, preserving every eligibility check, refusal outcome and same-worktree requirement (WORKER-CONTRACT.md:355-365). An owner decision would be needed to weaken those protections, not to reconcile the plan with this separation.

**Final concessions.** A missed the explanation-input blocker and B's smaller gaps. A's "Decision" labels overstated the need for an owner ruling. Both original cards missed the line budget; B correctly raised the risk but overstated the proof of unavoidable overflow. B's coverage audit should survive the merge without turning already-covered matrix omissions into duplicate findings. No files were changed and no tests were run.

### Variant B Rebuttal

**Response to A.**

1. R1-1 merged with R2-F3 is Blocking; agreed.
2. The mirror-ordering defect (R1-3) is wider than either card said. Four tasks fail their own acceptance checks, not only Tasks 7 and 8: Tasks 7 and 8 (`tests/skills/test_implement_commit_option.py:136-138` compares the plugin SKILL.md and command with their sources); Task 9, whose check `-k "implement or ledger or retry"` (plan:162) selects `tests/skills/test_implement_saved_prompt_rule.py:91-93` (checks qa.md, ledger.md and managed-workspace.md against the plugin refs, `_REFS` at :20) and `tests/skills/test_confirmation_channels.py:314-318`; Task 10, whose check `-k "implement or archive"` (plan:175) selects the same saved-prompt test. The plan also contradicts itself: Constraints say the plugin copies are refreshed "only in Task 13" (plan:20) but the copy step is in Task 14 (plan:229). The fix is not a simple reorder: each editing task must copy its own changed files to `plugins/superclaude/` in the same task; Task 14 keeps only the parity pin, `make sync-dev` and the full run.
3. A's resume repair (R1-4) is right and the contract already supports it. WORKER-CONTRACT.md:64 (the "Recording" bullet) says the agent in the session that holds the confirmation records the Ruling line, and ends: "An `--unattended` run never writes a Ruling line itself." Recording is a worker-session step and the command run is a separate step; the plan's stated reason for the flag-free resume command (plan:185) mixes the two. B withdraws its round-1 claim that the fix forces a choice between weakening the guard and breaking the "never writes a Ruling" rule.
4. A's claim about `index.lock` at WORKER-CONTRACT.md:46 is accurate (waits 1, 2, 3, 4 seconds, then reports blocked with the lock's real path and age). This makes R2-F4 concrete: the blocked report must carry the path and the age, but the helper "runs no git command and reads only the ledger and the named files" (plan:66), so the caller must pass them in; `--stop` has no slot for them.
5. Line budget: B accepts that overflow is not proved inevitable. Minimum allocation: Task 7 needs a heading, one long paragraph and a STOP row; Task 8 needs five one-line clauses (Parallel, Q1, Q6, Extras, Whole-list review with Done), each next to the line it modifies (plan:147): 8 lines, ending at 229 of 230. It fits only as a one-line ten-statement paragraph. Keep Medium with a required plan fix.

**Updated assessment** (base: A's table; changes marked):

| Finding | Keep | Grade | Merge note |
|---|---|---|---|
| R1-1 | Yes | Blocking | Merge with R2-F3. Name a `--plan` input and count tasks with the existing `_TASK_HEADING` pattern; cover early refusals, the `--plan-only` preflight and incomplete ledgers |
| R1-2 | Yes | Blocking | Merge with R2-F1; both expected-nesting definitions |
| R1-3 | Yes | Blocking | Widened: Tasks 7, 8, 9 and 10 fail their own checks (test_implement_commit_option.py:136-138; test_implement_saved_prompt_rule.py:91-93; test_confirmation_channels.py:314-318); each editing task copies its own files to the plugin folder; fix the "Task 13" versus Task 14 contradiction (plan:20, :229); execution order, not an owner decision |
| R1-4 | Yes | Blocking | Separate plan fix: A's route plus five edits (below); Task 11 must also keep the pins in test_confirmation_channels.py:84-97 and run that file |
| R2-F1 | Yes, merged | Blocking | Duplicate of R1-2 |
| R2-F2 | Yes | Blocking | One input for descriptive text (for example `--question-file`), treated as data and never parsed for status; test the fix-or-resume wording for `no-snapshot`, `head-moved`, `no-evidence` |
| R2-F3 | Yes, merged | Blocking | Duplicate of R1-1 |
| R2-F4 | Yes | Medium | Corrected: a stop token that exists only in the helper (for example `index-locked`, already a reason token at SKILL.md:75) plus the lock path and age through the R2-F2 text input; no new `E-*` code in the STOP table (the completeness test allows extra helper codes, plan:85; Task 13's pin forbids only new table codes, plan:216) |
| R2-F5 | Yes | Medium | Required by source.md:256; plan:69 compares only shared patterns |
| R2-F6 | Yes | Note | A limit on what the tests prove |
| R2-F7 | Yes | Note | Wave 0 still rejects the forms afterwards |
| New: line budget | Yes | Medium | SKILL_LINE_CAP 230 (test_implement_commit_option.py:18-19, :129-131), SKILL.md 221 lines; do not raise the cap |
| New: asking the coordinator versus one contract per directory | Yes | Note | WORKER-CONTRACT.md:57 re-runs the command in the same report directory and the second contract replaces the first; the plan's `check-dir` and `write` refuse a directory that already holds a contract (plan:36, :66); the plan should say every implement `blocked` outcome is reported, never asked, under any blocked-gate policy |

**Settled points.**

Resume route (R1-4): A's route works as written with five plan edits and needs no new owner decision. How it runs: the brief guard runs first (WORKER-CONTRACT.md:16-22) and passes once the line carries `--unattended`; the worker session then records the Ruling (line 351, line 64); the unattended command starts and row R (refs/ledger.md:158, before row H) appends the post-ruling `complete`, matching source.md:89; the result is `partial` ("a task completed under an earlier Ruling", plan:81), which the coordinator already reads before admitting (line 335) and checks after the Task settles (line 364); "Ruling relayed" already lifts the freeze without a ledger match (line 349). Plan edits: (1) line 351: the resume `Command:` line carries `--unattended`, a new `--report-dir` and the same `--plan-review` report; the gate runs again and passes because the plan is unchanged; replace the stated reason; invert Task 11's acceptance line at plan:191; (2) a fresh report directory per Task (WC-6): `check-dir` refuses a directory holding a contract (plan:36), and line 348 says E-RESUME-NEEDED re-runs "as the same command in the same worktree"; it must say "with a new report directory" as UI-13 does (source.md:93); (3) "Ruling written" resume Tasks (item 3, line 355) need the same flagged command line; (4) the `--commit-tasks` clause at the end of line 351 becomes unreachable because `--commit-tasks` is refused under `--unattended` (line 43); rewrite it keeping the pinned words "never supplies it"; (5) keep the existing pins: tests/skills/test_confirmation_channels.py:84-97 requires "Ruling relayed" twice, `relay record refused:` twice, "first step of the resume Task" and "never supplies it" inside the freeze section, and "An `--unattended` run never writes a Ruling line itself." on line 64; Task 11 must keep them and run that file. Why no owner decision: O5 (source.md:217) authorizes `--unattended` on implement briefs; source.md:303 calls for a reconciling edit of line 351; the recording step of decision D2 stays in the worker session; the `--commit-tasks` change removes nothing deliverable after conversion; the coordinator should mention it in the pull request text.

Line budget: a new on-demand ref `refs/unattended.md` holds the ten Task 7 statements and all of Task 8's clauses; SKILL.md gets four lines (ending at 225 of 230): one load line after SKILL.md:18 (precedent: SKILL.md:20 loads refs/managed-workspace.md), the `E-PLAN-NOT-REVIEWED` STOP row (it must stay in SKILL.md because Task 4's completeness test reads that table), and two pointer lines inside the loop block at Q1 (SKILL.md:139-141) and Q6 (SKILL.md:153); Wave 0 step 1 and the "No other `E-*` codes" sentence are edited in place. Tasks 7, 8 and 13 change their acceptance text to point at the ref; Task 14's copy list adds the ref. Tests that read the new ref: test_implement_commit_rules.py:216, :235, :241 scan every file in refs/ and require the exact allowed set of `/sc:git` mentions, so the ref must not mention `/sc:git` or `sc:git-protocol`; test_worker_contract.py:2869-2870 scans files under the audited roots for git write commands, so the ref needs the same "stage nothing" wording; `--commit-tasks` may appear in the ref (test_implement_commit_rules.py:63-66); tests with fixed file lists do not see the ref (test_implement_saved_prompt_rule.py:20, test_confirmation_channels.py:315); no test lists the complete set of implement refs.

**Remaining disagreements.** Line-budget grade: both Medium; B holds that the plan must name the allocation before it runs because plan:133 and :147 fix where the text goes. R2-F4: A's "without a new STOP code" is compatible only if the token lives in the helper alone; A has not said where the path and age travel. The asking-the-coordinator Note has not yet been weighed by A.

**Final concessions.** B missed R1-3 and R1-4 in round 1 (R1-3 is wider than A showed); B under-graded R1-1; B overstated the line overflow as inevitable; B wrongly said the resume fix might need the owner's ruling (line 64 and decision O5 settle it). A's citation at WORKER-CONTRACT.md:46 is accurate. B changed no files and ran no tests; the claim that `-k` selects these tests by module and test name is standard pytest behaviour, not run here.
## Round 2.5: Invariant Probe (reference)

A single independent fault-finder (sonnet class, neither advocate) probed the emerging consensus in six categories; the full table is `invariant-probe.md` (25 findings: 22 UNADDRESSED, 3 ADDRESSED; HIGH UNADDRESSED: INV-001, INV-008, INV-021, INV-022). The orchestrator re-Read the repository text behind the four HIGH items before relying on them: tests/skills/test_implement_commit_rules.py:119-120 (`hint.endswith("[--commit-tasks]")`), tests/skills/test_implement_severity_static.py:21-27 and :439-453 (every halt/Ruling site line of five protocol files must match exactly one `_ALLOW` entry), src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1644-1660 and :260-285 (with `--spec` and a matching spec hash, `check` re-reads each evidence file from disk against `--root`, default the current directory), and the plan lines the probe cites for `tasks_total`.

## Forced Round (taxonomy level L1, AC-AD5-1)

Level L1 had zero coverage after Round 2 (S-003 and S-004 were not debated). A forced round was dispatched to both advocates.

### Variant A Advocate (forced round)

Variant B's repository-relative citations stay readable when the review moves between checkouts; its explicit file ranges and specification spans give later readers and the evidence validator clearer boundaries for what was examined.

S-003: prefer Variant B's consistent repository-relative form (confidence 98%). The stated contrast is not supported by the saved card: variant-1-original.md line 38 begins its plan citation with `.dev/tasks/to-do/`, not an absolute path; A cannot claim an absolute-path advantage the saved text does not show.

S-004: prefer Variant B's explicit ranges (confidence 96%). variant-2-original.md line 14 states "(236-244) and every Test plan bullet (250-275)." Variant A's category paragraph is easier to skim, but categories alone give the validator less precise reading boundaries. Only these two presentation choices were assessed.

### Variant B Advocate (forced round)

Steelman of A: A's scope paragraph is short, easy to read and names areas B never lists (the plugin build script, the user guide, the development sync rules); line ranges in a scope statement can look more precise than they are, and the validator checks citations, not scope text.

S-003: B's approach is better (confidence 65%): every path relative to the repository root resolves in any checkout. The point is mostly moot: in the stored card A's citations are already repo-relative (variant-1 line 38); the absolute path described by diff row S-003 does not appear in either saved card (the orchestrator normalized paths when it saved the cards).

S-004: B's approach is better (confidence 75%): explicit ranges let a later reader test what "read" means (variant-2 line 16). Concessions: B mixes conclusions into its scope (line 28), some entries have no ranges, and it covers fewer areas than A.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Variant B | 80% | B's matrix_gaps audit is the only spec-body-versus-matrix check; A concedes it survives the merge (round 2, concessions) |
| S-002 | Variant B | 85% | Graded Blocking/Medium/Note tiers follow the severity rule; A concedes its all-Blocking card gives no lower tier (round 2, response 4) |
| S-003 | Variant B | 65% | Both advocates prefer repository-relative paths in the forced round; the difference is moot in the saved cards |
| S-004 | Variant B | 85% | Both advocates prefer explicit ranges (A 96%, B 75%) |
| C-001 | Both (shared) | 95% | Same finding, same grade; merged into one (R1-2 = R2-F1) |
| C-002 | Variant A | 85% | Both advocates support Blocking: plan:66 requires `tasks_total` from the ledger while preflight forbids a ledger (plan:95-100); B concedes the under-grade |
| C-003 | Variant B | 90% | No input carries the executor's blocked text (plan:66, :88; qa.md:254); A concedes and keeps it Blocking |
| C-004 | Variant A | 95% | test_implement_commit_option.py:136-138 byte-compares plugin and source copies; Tasks 7 to 10 fail their own checks; B widens it to Tasks 9 and 10 |
| C-005 | Variant A | 92% | Guard case 1 (WORKER-CONTRACT.md:16-22) refuses the flag-free resume line; repair via the worker-session recording step (line 64, 349-351); both agree no owner decision (after round 2) |
| C-006 | Variant B | 80% | index.lock has no input token; the lock path and age must be passed in (WORKER-CONTRACT.md:46); A keeps it Medium |
| C-007 | Variant B | 80% | The ledger grammar-example test is required by source.md:256 and planned only as an object-identity check (plan:69) |
| C-008 | Variant B | 75% | Model-run acceptance proved only by text pins; Note |
| C-009 | Variant B | 85% | Banned `=` prefix forms missing from parse; Note |
| C-010 | Variant B | 80% | The matrix audit survives the merge without duplicating covered rows |
| X-001 | Variant A | 85% | Blocking grade for the missing plan input stands |
| X-002 | Variant A | 95% | B never read the implement tests; the intermediate checks fail |
| X-003 | Variant A | 92% | The resume line conflicts with the guard once the section exists |
| A-001 | Agreed (accept, qualified) | 80% | UNATTENDED_EXPECT and EXPECTED_NESTING live only in test_worker_contract.py; other test files pin the implement files |
| A-002 | Agreed (qualified) | 80% | Findings are plan-level repairs; the resume repair needs no new owner decision (round 2) |
| A-003 | Agreed | 80% | The helper must receive executor text and treat it as data, never parse it for status |

Points won: Variant A 6 (C-002, C-004, C-005, X-001, X-002, X-003); Variant B 10 (S-001 to S-004, C-003, C-006 to C-010); shared or agreed 4 (C-001, A-001, A-002, A-003).

## Convergence Assessment
- Points resolved: 20 of 20
- Alignment: 100% of diff points
- Threshold: 80%
- Taxonomy coverage gate: L1 covered by the forced round, L2 and L3 covered in Rounds 1 and 2
- Invariant probe gate: BLOCKED. 4 HIGH-severity UNADDRESSED invariants (INV-001, INV-008, INV-021, INV-022); MEDIUM UNADDRESSED items are warnings (see `invariant-probe.md`)
- Status: BLOCKED_BY_INVARIANTS (agreement 100% at or above the threshold, taxonomy covered, HIGH invariants unaddressed). Standard depth has no Round 3; the four items are carried into the merged verdict as findings (see `refactor-plan.md`) and listed in `unaddressed_invariants` of the return contract
- Unresolved points: none among the 20 diff points; unaddressed invariants INV-001, INV-008, INV-021, INV-022
