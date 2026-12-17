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
