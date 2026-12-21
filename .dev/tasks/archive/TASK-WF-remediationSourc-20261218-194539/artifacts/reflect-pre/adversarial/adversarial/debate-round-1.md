## Round 1: Advocate Statements

Path note: the advocates cited absolute paths; here the prefix `/home/coder/workspaces/worktrees/IronClaude/issue-1452/` is dropped, and `PLAN` = `.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md`, `SPEC` = `.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md`. Wording is otherwise the advocates' own.

### Variant 1 Advocate (haiku, analyzer lens)

#### Position summary

Variant 1 is right that the first task demands an impossible result from the sweep's open-question reader, and that the plan drops the required proposal for questions settled elsewhere. Variant 2 adds useful coverage, especially the missing split notice, but overstates the absence of size and regression checks: the plan already states the split rule, and the launch instructions separately require regression checks.

#### Steelman of the opposing variant

1. A requirement needs a clear home when work is split between pull requests. The plan puts the complete test, lint and copy-consistency checks in its last task, while its constraints say that task moves to a second pull request if the change exceeds 400 lines. Moving those checks to an unconditional completion step would make the first pull request's obligations clearer (PLAN:22, :93).
2. It correctly identifies a second missing pull request description duty: the spec requires a notice when the decision-ledger work is split off; the plan keeps the split rule but drops the notice (SPEC:41 against PLAN:22).
3. Its two Medium findings are useful test clarifications: the relay test does not say how repeated transcript questions become its input, and the forward-reader test list does not explicitly cover answering the original question after a duplicate was skipped (PLAN:73, :86-92).

#### Strengths claimed

1. Variant 1 finds a genuine Blocking acceptance contradiction. The plan directs Task 1's tests through the sweep helpers and demands two questions when a person replies between equal copies. The sweep detector removes any marker followed by a person's reply (src/superclaude/cli/sweep/asks.py:103-109), and the test helper `_all_asks` returns the sweep's open questions (tests/sweep/test_asks.py:1397-1398). The correction should distinguish one currently open question in the sweep from two historical questions in the decision ledger, which cuts the transcript at each reply (src/superclaude/cli/asks/decision_ingest.py:749-766). Required test and acceptance: PLAN:31-35.
2. Variant 1 correctly identifies a missing required deliverable: SPEC:7 says "the pull request description proposes one"; the plan keeps only the prohibition (PLAN:19-22). Blocking under the "required step is absent" rule; the plan must preserve that handoff item.
3. The first finding is stronger than a general demand for more tests: existing coverage shows the sweep's intended behavior after a reply (tests/sweep/test_asks.py:612-627). Changing the detector to satisfy the plan's two-open-question expectation would change existing reply handling.

#### Weaknesses identified in the opposing variant

1. The size-check finding confuses an unspecified procedure with an absent rule. The plan states the 400-line boundary, the split and which optional behavior is cut first (PLAN:22). An explicit checkpoint is a Medium execution clarification; "missing in substance" is too strong, since the executor reads global constraints before each task (~/.claude/skills/sc-implement-protocol/SKILL.md:111, :135).
2. The regression-check finding overlooks the launch instructions, which require the repository's test and lint commands before committing, saved output, and no commit or push after a failure (.dev/issues/1452/launch-prompt.md:21-24). Relocating the plan's check list is still useful; the claim that tests and lint never run is false against the launch instructions. Medium, not Blocking.
3. The opposing card misses the clearest impossible acceptance check (PLAN:31-35 against asks.py:106-109).
4. The pull request description finding must distinguish missing duties from an existing duty: the seven-outside-files notice is already present (PLAN:21-22), so it is not another omission.

#### Concessions

- Variant 1's "Drift" label is too broad for the impossible two-question expectation: the spec already contains that expectation (SPEC:11, :35) while also saying open markers occur after the last reply. It is an inherited specification contradiction made concrete by the plan's test helpers; the Blocking correction remains necessary but should be recorded as a clarification of the specification.
- Variant 2 has better breadth. Its split notice belongs with Variant 1's proposal as a Blocking documentation deliverable; its relay-input and later-reply test clarifications are worth Medium plan changes.
- The direct decision-ledger scan test is not a missing implementation step: that scan obtains its questions from the same own-project filter (decision_ingest.py:330-337); this supports Variant 2's Note grade.

#### Shared assumptions

- A-001 QUALIFY: accept when the spec explicitly requires the duty (SPEC:7, :41); the plan can preserve these as handoff instructions without making pull request creation an implementation task; the plan already does so for the outside-files notice (PLAN:21).
- A-002 REJECT: the executor reads global constraints before each task (SKILL.md:111, :135); the missing proposal is absent from the Constraints too, while the split rule is present there (PLAN:19-22).
- A-003 REJECT: the launch instructions independently require test and lint checks before committing (launch-prompt.md:24); this does not prove size, file-list or copy-consistency checks happen automatically, but it disproves the blanket assumption.

#### Per-point positions

| Point | Superior variant | Confidence % | Evidence |
|---|---|---:|---|
| S-001 | Variant 2 | 94 | adds the omitted split notice (SPEC:41) |
| S-002 | Variant 1, for Blocking precision | 90 | its acceptance check is contradicted by asks.py:108-109; Variant 2's "never runs" claim conflicts with launch-prompt.md:24 |
| S-003 | Variant 1 | 99 | absolute citations and an explicit `limitations` block |
| C-001 | Variant 2 | 98 | proposal and split notice both required (SPEC:7, :41) |
| C-002 | Variant 1 | 99 | asks.py:106-109 |
| C-003 | Variant 2, regraded Medium | 88 | checkpoint clarifies execution; split rule already at PLAN:22 |
| C-004 | Variant 2, regraded Medium | 90 | checks in the splittable task (PLAN:93); regression checks also in launch-prompt.md:24 |
| C-005 | Variant 2, Medium | 96 | PLAN:73; relay.py:489-513 |
| C-006 | Variant 2, Medium | 94 | PLAN:88-92 |
| C-007 | Variant 2, Note only | 97 | decision_ingest.py:330-337 |
| C-008 | Variant 2, Notes only | 92 | grounding note says "among them" (codegraph-grounding.md:31) |
| X-001 | Variant 1 | 99 | sweep returns open questions only; the historical reader keeps both (decision_ingest.py:749-766) |

No files were changed and no tests were run (advocate's own statement).

### Variant 2 Advocate (opus, qa lens)

#### Position summary

Variant 2 finds more true defects: its diff-cap finding (F1), test-gap findings (F4, F5, F6) and the full pull-request-description finding (F3) are confirmed in the files. However, it missed the one high-severity defect, and Variant 1's F1 is right about it: the plan's Task 1 test "a person's reply between two equal copies gives two asks" cannot pass through the sweep test helpers.

#### Steelman of the opposing variant

1. The test cannot pass: `_marker_asks` skips every marker with a later person's reply (asks.py:108); the sweep test helper `_all_asks` is `_tail(...).asks`, open asks only (tests/sweep/test_asks.py:1397-1398); a run of marker A, reply, marker A yields one ask, not two (plan requires two, PLAN:31, :35).
2. The plan's own citation says so: the existing test it points to asserts exactly one ask after a person's reply (test_asks.py:612-627).
3. Two asks exist only in the decision-ledger reader, which cuts the transcript at each reply (decision_ingest.py:749-766). Fixing this changes Task 1's acceptance check, so Blocking is right. Variant 1 also correctly finds the missing proposal for the settled-elsewhere rule (SPEC:7 against PLAN:19, :21). Both its findings are true and correctly graded.

#### Strengths claimed

1. F1, the diff cap, is true: SPEC:41 requires under 400 lines or a split; the plan expects 410 to 470 and states the split rule only in Constraints (PLAN:22); no task counts the diff; Task 5 depends only on Task 1 (PLAN:84) so its code lands before anyone measures. The executor's late checks run lint and tests as extras plus a final review; none counts lines or decides a split (SKILL.md:178-198).
2. F2, the full check suite, is true: `make test`, `make lint`, `make verify-sync` appear only in Task 5's acceptance (PLAN:93); Tasks 1 to 4 run targeted pytest only (PLAN:37, :52, :63, :78); `verify-sync` is not among the executor's extras (SKILL.md:184-186).
3. F3 is wider than Variant 1's F2: it covers the rule proposal (SPEC:7, rulings.md:12) and the split notice (SPEC:41), which PLAN:22 drops.
4. F4 is true: `send` relays every pending row (relay.py:489-513); `observe` stores one row per ask id (store.py:174-180); a hand-made payload with five ids sends five messages.
5. F5 is true: Task 5's acceptance says the old pending view is still settled by a later reply (PLAN:92); none of the three listed tests (PLAN:88) covers it.
6. F6 is true: `record_scan` filters through `relay.own_project_asks` (decision_ingest.py:331-335), so the guarantee is tested only indirectly.
7. F8 is true: the grounding note says "38 test callers, among them" and names three (codegraph-grounding.md:31).

#### Weaknesses identified in the opposing variant

1. Wrong deviation label: F1 calls the problem "Drift", but the plan copies the spec, which itself says "A person's reply between two copies still leaves two asks, because an open marker lies after the last reply" (SPEC:11, :35): a spec error the plan inherited. The grade still stands.
2. The same labelling error in F2: it is an omission ("Missing"); Variant 1 also labels it "Drift".
3. Narrow coverage: Variant 1 misses the absent measuring step for the diff cap (SPEC:41), the full checks in the split case (SPEC:40 against PLAN:93), the split notice, and the two test gaps (PLAN:73, :92).
4. Overstated confidence: `self_confidence: 0.96` with two findings while its own `limitations` block says nothing was run.

#### Concessions

- X-001 and C-002 go to Variant 1. Variant 2's F7 says the plan carries spec line 11 (PLAN:29): literally true, but it misses that the carried text cannot pass at the sweep level.
- F2 is borderline: the executor's final review checks the full spec (SKILL.md:196-198) and lint and tests run as extras; Medium is defensible; Blocking held at about 55%.
- Part of F3 is not a gap: the seven outside files are already a pull-request-description duty (PLAN:21); only the proposal and the split notice are missing.
- F9 is outside the plan-against-spec check: the owner's words "Questions should be repeated until they are answered" (rulings.md:6) sit against the spec's "exactly one message" (SPEC:34); it stays a Note.

#### Shared assumptions

- A-001 QUALIFY: the plan already treats pull request description duties as plan content (PLAN:21); the proposal is a required deliverable because the owner ruling names it (rulings.md:12), so Blocking; the split notice alone would be Medium since it applies only if the split happens.
- A-002 QUALIFY: false as a general rule since PLAN:19 says the Constraints bind the plan; it holds only for conditional rules that need an action ("If it passes 400...", PLAN:22) because no task is assigned to measure the diff; the missing proposal does not depend on A-002.
- A-003 QUALIFY: the executor also runs lint and tests as non-gating extras and a final review against the full spec (SKILL.md:178-198), so C-004 is softer than "never run"; C-003 still holds: nothing counts lines or decides the split before Task 5 is built, and `verify-sync` is not an extra.

#### Per-point positions

| Point | Superior variant | Confidence | Evidence |
|---|---|---|---|
| S-001 | Variant 2 | 70% | F4, F5, F6, F8 confirmed |
| S-002 | Variant 2 | 60% | V1's two Blocking findings are right but it has no Medium or Note grades; V2's F2 grade is borderline |
| S-003 | Variant 1 | 55% | absolute paths plus an honest `limitations` block |
| C-001 | Variant 2 | 75% | adds the split notice (SPEC:41) and the ruling (rulings.md:12); PLAN:22 omits it |
| C-002 | Variant 1 | 90% | asks.py:108 drops the earlier marker; test_asks.py:612-627 asserts one ask |
| C-003 | Variant 2 | 85% | SPEC:41 against PLAN:22, :84; no measuring step |
| C-004 | Variant 2 | 60% | full checks only at PLAN:93; executor extras soften it |
| C-005 | Variant 2 | 80% | relay.py:489-513; store.py:174-180 |
| C-006 | Variant 2 | 85% | PLAN:92 claim has no test among PLAN:88 |
| C-007 | Variant 2 | 75% | decision_ingest.py:331-335; PLAN:73 tests `own_project_asks` only |
| C-008 | Variant 2 | 60% | F8 true; F7 partly wrong about spec line 11; F9 out of scope |
| X-001 | Variant 1 | 90% | asks.py:108, test_asks.py:1397-1398; two asks exist only in decision_ingest.py:749-766 |

I did not run any tests (advocate's own statement); the fix for X-001 should keep the "two asks" check in the decision-ledger reader and assert only one open (the later) ask at the sweep level.
