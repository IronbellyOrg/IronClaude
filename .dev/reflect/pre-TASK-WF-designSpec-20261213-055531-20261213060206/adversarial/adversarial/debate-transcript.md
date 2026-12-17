# Adversarial Debate Transcript
## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: see Convergence Assessment (23 of 23 points agreed; status BLOCKED_BY_INVARIANTS)
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (sonnet), orchestrator and fault-finder: opus

## Round 1: Advocate Statements

### Variant 1 Advocate

# Round 1 statement: Advocate for Variant 1 (analyzer lens, 12 findings)

Path keys. PLAN = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`. SPEC = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`. MR = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`. REMED = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. REF = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. TESTR = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/skills/test_workflow_remediation.py`.

## Position summary

Variant 1 is the more complete and the more consequence-graded card. It carries every blocker Variant 2 found, plus the one finding that changes whether the new Medium route can run at all on real reports (C-004, findings-v1 against findings-v2), and it grades by consequence (Blocking, Medium, Note). Variant 1 has real flaws (see Concessions): it overstates two harms and over-attributes the issue 905 item to the pull request.

## Steelman of Variant 2

The strongest version of Variant 2:
- It is a tight, parser-valid card (S-003) that independently confirms the Tier 1 leads (F1, F2, F4 to F7) and finds the plugin byte-equality failure (F3) on its own.
- Its F6 names the four risks the spec says the plan must carry (parser risk and rollback, legacy-package refusals, a well-formed wrong path, the unreviewed-placement gate gap), which is more specific than Variant 1's "no risk section" (SPEC:211, PLAN:17-25).
- It splits the closeout items (OQ-1, OQ-2, the gate follow-up) into their own finding, so each is actionable (SPEC:213-217).
- Its tests-first finding rests on explicit spec text: "Order: tests first (red)" (SPEC:207). Task 7's acceptance, "The scenario test fails on the code before Tasks 3 to 6" (PLAN:124), is a red-run check. Task 7 depends on Tasks 4 to 6 (PLAN:119), so nothing schedules that run. A plan that silently departs from a stated spec order, and whose own acceptance depends on the departed-from order, is a Decision-level defect on that reading.
- Its coverage note is correct, and I verified it: the coverage matrix marks the final verification (INF-127, INF-128, ratio 0.8846 and 0.96, by "containment") as covered by Task 18, and OQ-2 (INF-131) as covered by Task 17. Both are false positives. Task 18 runs neither `make lint` nor `tests/skills tests/agents`, and Task 17 names no OQ-2 note (`.../artifacts/coverage-matrix.json:1632-1653, 1676-1685`). That supports the Missing findings of both cards.
- Its recommendation, to revise without reopening the settled design, is right and proportionate.

## Strengths claimed (Variant 1)

1. **F4 (C-004) is the highest-consequence finding in either card, and the recorded data confirms it.**
   - PLAN:105 pins `medium-ids` to "the report's `findings-v1` block (format at `document_review_loop_prompts.md` lines 57-67)", and `document_review_loop_prompts.md:59` says the info string is `findings-v1` and `anchor` is required (line 61).
   - Workflow Wave 4 calls `/sc:reflect --mode pre` (`/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md:22, 40`). Reflect's default engine is panel, with "a findings-v2 block in every card" (`/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-reflect-protocol/SKILL.md:351-356`).
   - `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/cli/review/findings.py:149-155` accepts a finding with citations and no anchor, and `:253` parses only the `findings-v1` fence.
   - Variant 1 admitted it had not checked a recorded report. I checked two. The merged REPORT.md files `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188` and `.../pre-designSpec-20261211162724/REPORT.md:186` have "Findings block (merged, findings-v2)" with a ```` ```findings-v2 ```` fence. The first has zero `"anchor"` keys, only `citations`, and its Medium rows are `severity: MAJOR, blocking: false` (lines 191-194).
   - So the planned parser would see "missing findings block", count `unreadable`, and skip the Medium pass with an `unresolved` line. Anchor dedupe and `stale` cannot work on those lines. REQ-1319003 would never run in production, even though every Task 6 fixture test passes.
2. **Verified plan-to-code citations.** Variant 1 checked the line numbers of all 18 tasks and the five scenario sequences. Every line I re-read matches: `_cmd_route` at REMED:125-136, `place` at REMED:702-764 with the log at 750-757, the `main` catch at REMED:1417-1424, and TESTR:116-117, 132-185, 1091-1200. That makes its "what holds" section reliable context for the executor. Variant 2 states no such verification.
3. **Grading by consequence.** F7 (tests-first) is Medium, F10 and F12 are Notes, and F1 to F6 are Blocking, each tied to a named action. This is the grading rule's own method. Variant 2's table labels (HIGH, MEDIUM, "Drift") contradict its own body: F2, F3, F4 and F5 to F7 are "MEDIUM" in the table and "Blocking" in the text, and its findings block marks all 7 blocking (S-002).
4. **F6 and F5 are complete.** F6 finds that `make lint` appears nowhere in the plan (a Grep of the plan for "lint" returns only line 261 via "pull request"; I confirmed there is no "make lint"). It also finds the missing all-ids-rejected failure-injection case, which SPEC:188 and MR:332 both name and PLAN:121 omits. Variant 2 has the first only, and none of the failure-injection gap.
5. **Seven lower-grade but true findings Variant 2 misses** (F8 to F12, plus F4). F9 and F11 describe real code states (REMED:125-136 and 1417-1424; TESTR:132-185).

## Weaknesses identified in Variant 2

1. **It misses C-004 and, worse, scores the plan adherent on that unit.** Its "Fully adherent in the plan: 9" includes the Medium-id source (`variant-2-original.md:42`). On the panel path the plan would never read a real report.
2. **Its table severities contradict its findings.** F2 "MEDIUM", F3 "MEDIUM" and F4 "MEDIUM" are called "Blocking (Decision)" in the same row (`variant-2-original.md:29-35`). This is the S-002 inconsistency, and a downstream reader cannot tell what is gating.
3. **It grades tests-first as Blocking (Decision) while its own calibration is the lowest of its seven findings** (F4: 0.55, `variant-2-original.md:83`). The red-check is demonstrable against the base commit, so no named acceptance becomes unpassable (see X-001).
4. **F7 makes the issue 905 hand-off required plan work.** SPEC:218 says the coordinator closes or narrows it after the merge, so it is a post-merge duty of the coordinator, not a task of this plan.
5. **It uses the "Drift" category for plan-internal contradictions** (F1, F2, F3) that diverge from nothing in the spec. The F1 route-line conflict exists inside the plan and MR:184 (`variant-2-original.md:29`).
6. **It misses the Task 3 and Task 4 overlap, the `ValueError` gap, the stale REF text and the unlisted pin, and the Covers gap.** None of these is Blocking, but they are the cheap fixes an executor trips on.

## Concessions

- **F5 over-attributes.** It says SPEC:217 (the follow-up issue) and SPEC:218 (issue 905) "are to be named in the pull request". SPEC:213-214 say that for OQ-1 and OQ-2 only. SPEC:217 says the follow-up issue is "filed from ISSUE-BACKLOG.md". SPEC:218 gives issue 905 to the coordinator.
- **F8 overstates the harm on REF line 88.** MR:303 and PLAN:151 rewrite section 6 (the "caller passes the counter" sentence and the link-flag repetition). Line 83 is left unchanged on purpose because of the pin (MR:302). What remains real is the stale phrase "when `route` reads it" and an unlisted pin; the "overwrite `supersedes`" path is closed by Task 9.
- **F4 as written had not been checked against a recorded report.** The card said so itself. My verification above closes that gap, but the card did not.
- **F11 is graded Note, and that is too low.** By the grading rule it is Medium (see C-012).
- **F7 and Variant 2's F4 do point at a real departure from SPEC:207.** The disagreement is the grade only.
- **F9 and F10 have no acceptance that claims green at the interim point.** They are weaker than F2 and F3 (see A-001).
- **S-003.** The first findings block failed the parser (an 11-character quote and a stray empty fence). It is valid after the re-ask.

## Shared assumptions

- **A-001: QUALIFY.** An existing or new test that fails between two tasks is a plan defect only when a task states that it passes at that point, or when the ordering makes the failure permanent.
  - Task 12 states it (PLAN:194: the whole file "passes after Tasks 3 to 11", and the new wording tests "fail on the wording before Tasks 11, 14 and 15").
  - Task 13 states it (PLAN:210: "existing reviser tests pass unedited").
  - Task 14 shows the plan's own convention of declaring an interim failure (PLAN:224: `test_review_severity_rule.py` "fails only on the eleven copies until Task 15").
  - Tasks 8 to 11 also leave `tests/commands/test_workflow_command.py:93-103` (`test_plugin_mirror_matches_src`, which compares every `*.md` of the skill folder and `commands/workflow.md`) red until Task 18, but claim nothing, so they are not defects.
  - This condition keeps F2 and F3 Blocking and keeps F9 and F10 from being Blocking.
- **A-002: QUALIFY.**
  - "Risks that the plan must carry" (SPEC:211) binds the plan file, so its absence is Missing.
  - OQ-1, OQ-2 (SPEC:213-214) bind the pull request text. The plan must contain a step that produces them, as it already does for the wording dispositions (PLAN:261), so the absence of that step is Missing.
  - OQ-5 (SPEC:217) is a filing with no stated actor. SPEC:218 (905) binds the coordinator after merge and is not a plan deliverable.
- **A-003: QUALIFY.** "Order: tests first (red)" (SPEC:207) is binding only where a plan acceptance depends on it, and only Task 7's red check (PLAN:124) does. That check can be run against the base commit's `remediate.py`, so the departure is a real defect of Medium grade. It becomes Blocking only if the owner ruled red-first mandatory, which neither card shows. The plan also puts O8 (Task 16) after S2 and its copies (Tasks 14 and 15), against the spec order at SPEC:207, with no consequence, which shows the order was not treated as a hard sequence.

## Point-by-point table

| id | verified fact | proposed grade | winner |
|---|---|---|---|
| C-001 | PLAN:91 adds `- route: <surgical\|medium>` to the revision log for every `place`; PLAN:94 requires the default route to write package files "byte-identical to what it writes today". REMED:750-757 writes `revision-log.md` with no route line. MR:184 and SPEC:24, 185 hold the same two statements, so the contradiction is inherited, and the plan's acceptance check cannot pass as written. The "capture a golden baseline first" add-on in Variant 1 is a lower-weight extra. | Blocking (Decision) | Both right; Variant 1 slightly more complete |
| C-002 | PLAN:191 adds `test_workflow_wording_states_the_medium_pass`, asserting new text in `pragmatic.md` S2 and the Medium bullet. Only Task 14 writes it (PLAN:219). Task 12 depends on Tasks 8 to 11 (PLAN:189). PLAN:194 says the file passes after Tasks 3 to 11 and, in the same sentence, that the wording tests fail before Task 14. | Blocking (Decision): a named acceptance check and a dependency change | Both right |
| C-003 | `/home/coder/workspaces/worktrees/IronClaude/issue-1319/tests/agents/test_workflow_reviser_readonly.py:52-55` asserts the plugin twin equals the source byte for byte. The twin exists. Task 13 edits the source (PLAN:206-210) and says existing reviser tests pass (PLAN:210). Task 18 refreshes the twin (PLAN:267). | Blocking (Decision) | Both right |
| C-004 | See Strength 1. Task 6 reads only a `findings-v1` block with anchors (PLAN:105). Recorded panel-path REPORT.md files carry a `findings-v2` block with no anchors. Raised by Variant 1 only. The format claim is inherited from SPEC:112 (anchor, category), and the plan adds the literal `findings-v1`, but the consequence is in the plan: Task 6's fixtures pass and the production path skips. | Blocking (Decision): changes a named decision (the block format and dedupe key) and behaviour (the Medium route runs) | Variant 1 |
| C-005 | SPEC:207 puts tests first. PLAN puts `remediate.py` in Phases 1 to 3 and the whole-sequence tests in Phase 4. Tasks 1 to 6 do carry their own new tests, so unit tests exist beside the code. PLAN:124's red check is not scheduled but can be run on the base commit. No named acceptance becomes unpassable. | Medium | Variant 1 on grade; both found the departure |
| C-006 | SPEC:207 names eight test files, `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync` and an empty diff stat. PLAN:272-274 runs three test files, `make verify-sync` and a diff stat (three files). `make lint` is nowhere in the plan. SPEC:188 and MR:332 name an all-ids-rejected injection case that PLAN:121 omits. The coverage matrix false-positives (INF-127, INF-128) hide this. The all-ids-rejected case alone would be Medium (Task 8 already writes that behaviour into the protocol text), but the final-verification omission makes the finding Blocking. | Blocking (Missing) | Variant 1 (broader); Variant 2 right on the verification part |
| C-007 | SPEC:211 says "Risks that the plan must carry". PLAN:17-25 (constraints) has no risk text; a Grep of the plan for "risk" returns nothing. The coverage matrix has INF-129 unmatched (`coverage-matrix.json:1656-1663`). | Blocking (Missing) | Both right; Variant 2 more specific on the four risks |
| C-008 | SPEC:213-214 say OQ-1 and OQ-2 are "Named in the pull request". SPEC:217 files a follow-up issue. SPEC:218 gives issue 905 to the coordinator "after this merges". PLAN has no step for the first three and only the dispositions note at PLAN:261. | Blocking (Missing) for OQ-1, OQ-2 and the follow-up; the 905 hand-off is Not a defect of the plan | Neither fully: Variant 2 splits the items better, Variant 1 is right not to treat 905 as separate plan work |
| C-009 | REF:83 keeps "so the counter is on the new package when `route` reads it" and REF:88 keeps "repeats the link flags unchanged". The pin `TESTR:1158-1169` asserts both. MR:302 leaves `:83` unchanged on purpose and MR:303 rewrites only the last sentence of `:88` and lines 90 and 91; Task 9 (PLAN:151) states the "only when the final package is the regenerated package" rule. TESTR:1158-1169 is not enumerated in Task 12 (PLAN:191) but lies in its stated range 1091-1200. The overwrite harm Variant 1 describes is mostly closed; a stale sentence and an unlisted pin remain. | Medium | Variant 1 raised a real, smaller issue; Variant 2 silent |
| C-010 | PLAN:67 rewrites the route tests "lines 20-185" in Task 3; PLAN:81 rewrites the CLI tests "lines 132-185" in Task 4. TESTR:132-185 are subprocess CLI tests; `_cmd_route` still passes the old positional call until Task 4 (REMED:125-136). No acceptance claims green between the tasks, so no Blocking. Task 3's range cannot be fully met at Task 3. | Medium | Variant 1 |
| C-011 | PLAN:143 runs `rg "regenerations <n>\|regenerated-already"` on all of `refs/remediation.md`. REF:84 and REF:88 still contain the old flags until Task 9. The "in the routing text" wording saves the intent. | Note | Variant 1 |
| C-012 | `main` catches only `RemediateError` and `OSError` (REMED:1417-1424). `route()` raises `ValueError` for `medium_pass_used` with `first_review` (SPEC:55-57 of the interface). A contract with `medium_pass: used` and no `remediation_route` passes the strict reader. SPEC:90, 106 want exit 1 with `E-REMEDIATE-*`. PLAN:75 does not say how. Result: a traceback. Variant 1 graded it Note; the grading rule gives Medium (a real weakness that nothing named rests on). | Medium | Variant 1 raised it; its grade is one step low |
| C-013 | Task 18 (PLAN:265-269) has no `Covers:` line; Tasks 1 to 17 all have one. No REQ is affected. | Note | Variant 1 |
| X-001 | Variant 1 says Medium, Variant 2 says Blocking. SPEC:207 is explicit, but the departure breaks no named acceptance in a way that cannot be met: the red check can be run on the base commit. Variant 2's own calibration for it is 0.55. | Medium | Variant 1 |
| X-002 | Not a real contradiction. Both grade the missing final verification Blocking (Missing). Variant 2 notes the three test files and sync and diff checks the plan does run; that is true but does not cover `make lint` or the full `tests/skills tests/agents` run. | Blocking (Missing) for both; no grade conflict | Tie; Variant 1 broader |
| X-003 | SPEC:218: "the coordinator closes or narrows it after this merges". It is not a task of the plan and SPEC does not require naming it in the pull request. Variant 2 makes it required plan work, and Variant 1 lists it with the pull-request notes. Both over-read. | Not a defect | Neither; Variant 1 is closer (a note, not a task) |
| X-004 | SPEC:112 uses "findings-block line", `document_review_loop_prompts.md:57-67`, "same anchor", and "on the panel path, MAJOR with blocking false". The plan copies this and names `findings-v1`. The defect starts in the spec, and the plan inherits it. Recorded reflect reports show a `findings-v2` block with no anchors, so the plan's Task 6 does not deliver REQ-1319003 on the default path. Variant 2's "adherent" holds only as fidelity to the spec text. | Blocking (Decision) | Variant 1 |

### Variant 2 Advocate

# Round 1 statement, advocate for Variant 2 (qa persona, 7 findings)

Paths used below. P = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`. S = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`. MR = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`. REM = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. REF = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. All line numbers below were read in this run.

## Position summary

Variant 2 finds the right four plan-versus-spec blockers (F1 route line vs byte-identical, F2 Task 12 vs Task 14, F3 Task 13 vs plugin twin, F5 verification) and the two required-content omissions (F6 risks, F7 closeout), each with a correct citation. Variant 1 is broader (it finds six real extra points) and grades the tests-first order more accurately. Taking the best of both, the plan has 6 Blocking items (C-001, C-002, C-003, C-006, C-007, and the PR-notes half of C-008). It has 4 Medium items (C-004, C-005, C-009, C-012), and the rest are Note or not a defect.

## Steelman of Variant 1

Variant 1 is the more thorough audit.

- It lists what it checked, and it confirmed the plan's line numbers for Tasks 1 to 18. Variant 2 does not say it checked these.
- It gives a fix for every finding. Variant 2 gives none.
- It found real defects Variant 2 missed.
  - F8: `refs/remediation.md:83` and `:88` stay stale, and the pin test at `tests/skills/test_workflow_remediation.py:1158-1169` is not in Task 12's update list (P:191). I confirmed `REF:83` says "so the counter is on the new package when `route` reads it". I confirmed `REF:88` ends "so the cap can be reached". I confirmed the test at `:1166` and `:1168` pins those phrases.
  - F9: Task 3 (P:67) and Task 4 (P:81) both claim the CLI tests. I confirmed `_cmd_route` at `REM:125-136` still passes the old positional arguments.
  - F11: a `ValueError` out of `route()` has no path to an `E-REMEDIATE` code. I confirmed `main` catches only `RemediateError` and `OSError` (`REM:1417-1424`).
  - F4: the `medium-ids` input format is under-specified. `findings.py:35-36` and `:149-155` do accept a line with citations and no anchor, so anchor-based dedupe and `stale` (P:105) have an unspecified edge.
- It graded the tests-first order (F7) as Medium with the reason "cannot be shown after those tasks ran". That is closer to the grading rule than Variant 2's Blocking.
- It bundled the all-ids-rejected failure-injection case into F6. I confirmed S:188 names it and P:121 omits it.
- It treats issue 905 as a PR or closeout note, not plan work. That is nearer to S:218.

## Strengths claimed (Variant 2)

1. **F1 is correct and the evidence is exact.** The current revision log is built at `REM:750-757` with no route line. P:91 adds `- route: <surgical|medium>`. P:94 and S:24 require unchanged bytes. The same contradiction is in MR 2.2 (the line "The revision log gains a `- route:` line. `--route surgical` writes exactly what `place` writes today."). So Variant 2's note, "the companion requirements contain the same tension, which does not make Task 5's two conditions satisfiable together", is right.
2. **F2 cites the real internal contradiction.** P:189 lists Tasks 8 to 11 only. P:191's `test_workflow_wording_states_the_medium_pass` asserts `pragmatic.md` S2 text that only Task 14 writes (P:219). P:194 says the file passes "after Tasks 3 to 11", and in the same sentence says the new wording tests fail "before Tasks 11, 14 and 15".
3. **F3 is correct and verified.** `tests/agents/test_workflow_reviser_readonly.py:52-55` compares `plugins/superclaude/agents/workflow-reviser.md` bytes to the source. Task 13 edits the source (P:206) and says "existing reviser tests pass unedited" (P:210). The twin is refreshed only in Task 18 (P:267-269), which depends on Task 13.
4. **F5 and F6 are separate findings, each at the right grade.** F5 is the final verification. P:272-274 has three test files, `make sync-dev`, `make verify-sync`, and a three-file diff. It has no `make lint` and no `uv run pytest tests/skills tests/agents -q` (S:207). A search of the whole plan for "make lint" finds no hit. F6 is the missing risk list (S:211).
5. **F7 finds the PR-notes gap.** OQ-1 and OQ-2 are marked "Named in the pull request" (S:213-214). The follow-up issue is in S:217 and S:16. P:261 covers only wording dispositions.
6. **The coverage-matrix point (U-007) is true.** `artifacts/coverage-matrix.json:1632-1653` matches INF-127 and INF-128 to Task 18 (ratio 0.96 for INF-128, which includes `make lint`). `:1676-1685` matches INF-131 (the OQ-2 PR note) to Task 17. INF-129 (risks) and INF-130 (OQ-1) are unmatched (`:1656-1674`). So the tool's coverage claim is wrong for the verification and OQ-2 rows, and Variant 2 said so.
7. **It is tighter.** All 7 findings are real defects; none is a wrong claim about a file. I found no false statement in the seven. Variant 1's F4 relies on an unverified premise (see Weaknesses 1).

## Weaknesses identified in Variant 1

1. **F4 is graded Blocking on a premise it admits it did not verify.**
   - The card says "I did not verify whether a legacy-path `REPORT.md` contains a block" (variant 1, F4).
   - Its premise is that the default panel engine writes findings-v2 into the report that `medium-ids --review` reads. The evidence cited, `sc-reflect-protocol/SKILL.md:351-356`, says "a findings-v2 block in every card". That is the card files in `panel/cards/`. It does not say `REPORT.md` carries one. I found no text in `src/superclaude/skills` linking `REPORT.md` to a findings block.
   - The plan already handles the panel path: P:105 says "or, on the panel path, severity MAJOR with `blocking` false". REF:12-13 uses the same wording.
   - The risk is named by the design. MR 388 (K12) calls `medium-ids` parsing "the highest-risk change", with a rollback of "remove the subcommand ... skip the pass visibly". A wrong parse produces `unreadable`, a visible skip, not a silent loss.
   - So this is Medium, not Blocking (see C-004).
2. **F6 bundles two findings under one Blocking grade.** The final-verification omission is Blocking. The all-ids-rejected failure-injection case is a single missing test case. P:121 already covers "an interruption after `reserve` ... leaves the state `release` expects", which is the same `release` path. It is Medium alone.
3. **F5 bundles a Blocking omission (risks, S:211) with items of different weight.** It says "S:217 ... and :218 are to be named in the pull request". S:217 and S:218 do not say that. Only S:213-214 do (and MR 407). S:218 says the coordinator closes or narrows issue 905 after merge. So the 905 part is not plan work.
4. **F9 is graded Medium although no task states the CLI tests pass.**
   - Task 3's acceptance (P:63-67) asks that the route tests be rewritten and cover the rows. It never says the CLI tests pass at that point.
   - Task 4 depends on Task 3 (P:73) and owns the CLI tests.
   - The only real defect is the loose range "lines 20-185". The unit tests end at `test_workflow_remediation.py:130`, and the CLI tests are `:132-185`. That is a label problem, so Note.
5. **F11 is graded Note although it is a real unspecified behaviour.** P:75 says refusals exit 1 with an `E-REMEDIATE-*` code. `REM:1417-1424` catches only two exception types. A hand-edited contract with `medium_pass: used` and no `remediation_route` makes `route()` raise `ValueError` (P:61). That gives a traceback with no code. It is fail-closed and reachable only by hand-editing, so it is not Blocking. It is also more than a wording Note, so Medium.
6. **F10 and F12 are not defects that matter.** F10's own text says the phrase "in the routing text" "saves the intent". F12 says "No REQ is affected". `refs/quality-gates.md:30` requires only that every REQ appears on some `Covers:` line. It does not require one on each task.
7. **F1's added claim, "no golden baseline is captured first", is a suggestion.** P:97 says "New tests cover the three behaviours above", and the first of those is the byte-identical one. A test can embed the expected bytes. The addition is useful but not a second defect.
8. **Findings-block hygiene.** Variant 1's first block failed the parser (S-003: an 11-character quote and a stray empty fence). It is valid after one re-ask, so this is a small process point only.

## Concessions

1. **F4 (tests-first) is over-graded in Variant 2.** The spec order sits in a sequencing list (S:207). Task 7's red check (P:124, "fails on the code before Tasks 3 to 6") can still be shown by running the new test against the base commit, so it is checkable though unscheduled. No decision, number or data loss rests on it. Medium is right, and Variant 1 graded it correctly.
2. **The issue 905 part of F7 is overreach.** S:218 gives that step to the coordinator after merge, and MR 401 says Q1 is "settled by the coordinator". It is not plan work. F7 stands on the OQ-1, OQ-2 and follow-up-issue parts.
3. **S-002: the table and the findings block disagree.**
   - The table labels F2 to F7 "MEDIUM" and F1 "HIGH". The text and the findings block mark all seven Blocking. The labels should not differ.
   - All seven are tagged "Drift" from the post-execution taxonomy. In a pre-execution audit no implementation exists to drift from. The category adds nothing.
4. **Variant 2 missed real points.** It missed F8 (stale `REF:83`, `REF:88` and the unlisted pin at test lines 1158-1169), F9, F11, the findings-v2 and anchor-less edge (F4 of Variant 1), the all-ids-rejected case, and F10 and F12. A qa persona should have found the F11 error path and the F8 pin.
5. **Variant 2 gives no fix text** for any finding. Variant 1 does.
6. **Variant 2's F2 and F3 are labelled MEDIUM in its own table** although both break a stated acceptance check.
7. **Task 18's verification fix.** `refs/quality-gates.md:22` forbids a verification-only task ("Final verification belongs to the executor: no status field, no checkbox, no verification-only task"). So the right fix for F5 is to extend Task 18's acceptance bullets, not add a task. Neither card says this. It does not remove the omission, because the spec's list (S:207) is the only place `make lint` and the broad run appear.

## Shared assumptions

- **A-001. QUALIFY.** An existing test that fails between two tasks is a plan defect only when the task states that tests pass at that point. Task 12 (P:194) and Task 13 (P:210) state it, so C-002 and C-003 are defects. Task 3 states no such thing (P:63-67), and Tasks 8 to 11 (P:131-183) run no tests at their boundary. So C-010 is not a defect of the same kind, and the intermediate failures of the old pins (`test_workflow_remediation.py:1091-1200`) before Task 12 are not defects either.
- **A-002. QUALIFY.** The sentence "Risks that the plan must carry" (S:211) is binding on the plan file, because it names the plan as the carrier. The OQ lines are different. S:213-214 bind the pull request text, and the plan must at least schedule that step (as Task 17's third acceptance bullet, P:261, does for wording dispositions). S:217 (file the follow-up issue) is an action the plan should schedule. S:218 (issue 905) is the coordinator's job after merge and is not plan work. So A-002 holds for C-007, and holds for C-008 only for OQ-1, OQ-2 and OQ-5.
- **A-003. QUALIFY.** "Order: tests first (red)" (S:207) is a spec instruction on sequence. It binds only as far as the plan's own acceptance relies on it. The plan relies on it once, in Task 7 (P:124). A plan that reorders can still pass if the red check is shown against the base commit. The reorder alone loses no data and changes no named decision, so it is Medium, not Blocking.

## Point-by-point table

| id | verified fact | proposed grade | winner |
|---|---|---|---|
| C-001 | P:91 adds `- route: <surgical\|medium>` to the revision log. P:94 requires default `place` output byte-identical to today's. S:24 and S:185 say `--route surgical` writes today's bytes. `REM:750-757` builds the log with no route line. MR 2.2 carries the same two sentences. Variant 1's extra "no golden baseline" is a fix suggestion: P:97 requires a test for the byte-identical behaviour. | Blocking (Decision) | Tie. Both right. Variant 1 adds a useful fix. |
| C-002 | P:189 lists Depends on Tasks 8 to 11. P:191's `test_workflow_wording_states_the_medium_pass` asserts text only Task 14 writes (P:219). P:194 says the file passes after Tasks 3 to 11 and says the new wording tests fail before Tasks 11, 14, 15. | Blocking (Decision) | Tie. Both right. |
| C-003 | `tests/agents/test_workflow_reviser_readonly.py:52-55` compares the plugin twin's bytes to the source. Task 13 edits the source (P:206) and says existing reviser tests pass (P:210). The twin is refreshed in Task 18 (P:267), which depends on Task 13. | Blocking (Decision) | Tie. Both right. |
| C-004 | P:105 reads only a `findings-v1` block. It also names the panel path ("severity MAJOR with `blocking` false"). `findings.py:35-36` and `:149-155` allow a line with citations and no anchor, so P:105's anchor-based dedupe and `stale` have an unspecified edge. The claim that default-engine reports carry only findings-v2 is unverified: `SKILL.md:356` says "every card", not `REPORT.md`. MR 388 (K12) names the parse as the highest risk with a rollback. | Medium. It becomes Blocking (Decision) only if a panel-engine `REPORT.md` is shown to carry only findings-v2 lines with citations and no anchor. | Variant 1 on detection. Neither on grade: Variant 1 over-grades, and Variant 2 missed it. |
| C-005 | S:207 says "Order: tests first (red), then `remediate.py` ...". P:119 puts Task 7 after Tasks 4 to 6. P:124 says it "fails on the code before Tasks 3 to 6". Tasks 1 to 6 add their own tests inside each task (P:39, 53, 67, 81, 97, 111). The red check can be shown against the base commit. | Medium | Variant 1 on grade. Variant 2 on pointing at Task 7's acceptance as the place that is hurt. |
| C-006 | S:207 lists the eight-file run, `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync` and the diff. P:272-274 runs three files plus sync, verify-sync and a three-file diff. `make lint` appears nowhere in P. The all-ids-rejected case (S:188) is absent from P:121. Coverage matrix INF-128 (ratio 0.96) falsely matches Task 18. The fix is to extend Task 18's acceptance (`quality-gates.md:22`). | Blocking (Missing) for the verification. Medium for the all-ids-rejected case taken alone. | Tie. Variant 2 is more precise. Variant 1 is more complete. |
| C-007 | S:211 says "Risks that the plan must carry". P:17-25 holds no risk text, and a case-insensitive search of P for "risk" finds no hit. Coverage matrix INF-129 is unmatched. Mitigating behaviours exist (Tasks 2, 6, 8, 9) but the risks and the parser rollback are not stated. | Blocking (Missing) | Tie. Both right. |
| C-008 | S:213-214 say OQ-1 and OQ-2 are "Named in the pull request". S:217 is the follow-up issue. P:261 covers only wording dispositions. S:218 gives issue 905 to the coordinator after merge. The 905 element is not plan work. | Blocking (Missing) for the OQ-1, OQ-2 and follow-up-issue steps. Note for the 905 element. | Variant 2 on the PR items (separate finding, right grade). Variant 1 on the 905 element. |
| C-009 | `REF:83` says "so the counter is on the new package when `route` reads it". `REF:88` ends "so the cap can be reached". MR 302 keeps `:83` unchanged because `test_workflow_remediation.py:1162-1166` pins it. The pin test `:1158-1169` also pins "repeats the link flags unchanged" in section 6. P:191 does not list `:1158-1169`. | Medium | Variant 1. Variant 2 did not raise it. |
| C-010 | Test file `:20-130` are route unit tests. `:132-185` are CLI tests. P:67 rewrites "lines 20-185". P:81 rewrites `:132-185`. `_cmd_route` (`REM:125-136`) keeps the old call until Task 4. Task 3's acceptance (P:63-67) does not say the CLI tests pass. | Note (mislabelled range, no unpassable check) | Variant 1 detected it. Its Medium grade is too high. |
| C-011 | P:143 runs `rg "regenerations <n>\|regenerated-already"` on the whole file. `REF:84` and `REF:88` still match after Task 8. The criterion says "in the routing text", so the intent is clear. | Note | Variant 1. |
| C-012 | P:75 says refusals exit 1 with an `E-REMEDIATE-*` code. `REM:1417-1424` catches `RemediateError` and `OSError` only. `route()` raises `ValueError` for `first_review` with `medium_pass_used` (P:61). Reachable only through a hand-edited contract. The result is still exit 1 with no write, but no code. | Medium (low) | Variant 1 on detection. Its Note grade is too low. |
| C-013 | P:265-269 has no `Covers:` line in Task 18. `quality-gates.md:30` requires every REQ id to appear on some `Covers:` line. It does not require a line on every task. All REQ-1319001 to 010 appear on Covers lines in other tasks. | Not a defect | Neither. Variant 1's Note is harmless but unnecessary. |
| X-001 | See C-005. Variant 1 Medium, Variant 2 Blocking (Decision). | Medium | Variant 1. |
| X-002 | Both Blocking (Missing). Variant 2's acknowledgement that Task 18 runs three files and the sync and diff checks is accurate (P:272-274) and does not change the grade. | Blocking (Missing) | Tie. |
| X-003 | S:218 says "the coordinator closes or narrows it after this merges". MR 401 says Q1 is "settled by the coordinator closing or narrowing 905". It is not a plan task. S:218 does not say it is named in the PR. | Note | Variant 1 is closer. Variant 2 overreaches. |
| X-004 | P:105 follows S:112 and MR 160 (`medium-ids` format reference to `document_review_loop_prompts.md:57-67`). So the plan faithfully copies the spec. The weakness is in the under-specified format, which the plan inherits. A UC-1 audit also covers best practice, so it is worth reporting. Variant 2's coverage summary calls the unit adherent, which is true of spec adherence. | Medium | Variant 1 on detection. Its Blocking grade is too high. |

## Round 2: Rebuttals

### Variant 1 Advocate

# Round 2 statement: Advocate for Variant 1 (analyzer lens), rebuttals

Path keys. PLAN = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`. SPEC = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`. MR = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`. REF = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. WSKILL = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md`. REMED = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. DRP = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md`. RT = `/home/coder/.claude/skills/sc-reflect-protocol/refs/report-template.md`. REC1 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-designSpec-20261211162724/REPORT.md`. REC2 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md`. Every line number below was read in this run.

## Responses to criticisms

The eight weaknesses Variant 2's advocate raised against Variant 1:

1. **"F4 is Blocking on a premise it admits it did not verify; `SKILL.md:356` says cards, not `REPORT.md`; the failure is visible, not silent."**
   - Conceded: the Variant 1 card did not check a recorded report, and `sc-reflect-protocol/SKILL.md:356` is about cards.
   - Answered with new evidence (next section). The two recorded panel-engine reports REC1:184-186 and REC2:186-188 carry a `findings-v2` fence under `## Findings block (merged, findings-v2)`, with zero `"anchor"` keys. A Grep for a `findings-v1` fence across every `REPORT.md` under `.dev/reflect/` returns 0 files.
   - Variant 2 set its own bar: Medium "becomes Blocking (Decision) only if a panel-engine `REPORT.md` is shown to carry only findings-v2 lines with citations and no anchor". That is shown.
   - Conceded: it is not a Safety defect and it is not silent. The skip is visible through `unreadable` and an `unresolved` line (MR:388, K12). The consequence is a lost behaviour (a Decision), not lost data.
2. **"F6 bundles two findings under one Blocking grade."** Conceded in part. The all-ids-rejected case (SPEC:188, MR:332, absent from PLAN:121) is Medium alone. I have also moved the verification omission (see C-006 below).
3. **"F5 over-attributes SPEC:217 and :218."** Conceded, as in Round 1. Only SPEC:213-214 say "Named in the pull request". SPEC:218 (issue 905) is the coordinator's job after the merge and is not plan work.
4. **"F9 is graded Medium although no task states the CLI tests pass."** Conceded; the grade moves to Note (see C-010 below). I checked the executor: `sc-implement-protocol/SKILL.md:13` says "Lint/tests are extras, never the verdict", so a transient red between Task 3 and Task 4 is not graded by per-task QA. The remaining defect is a range label.
5. **"F11 is graded Note although it is a real unspecified behaviour."** Conceded in Round 1 and agreed. Medium. Detail: `main` catches only `RemediateError` and `OSError` (REMED:1417-1424). `route()` raises `ValueError` for `first_review` with `medium_pass_used` (SPEC:55-57 of section 4.1 and PLAN:61). `place --route medium` writes both keys, so only a hand-edited contract reaches the state. The result is a Python traceback with exit 1 and no `E-REMEDIATE-*` code, which SPEC:90 and :106 ask for. Nothing is written.
6. **"F10 and F12 are not defects that matter."**
   - F10: conceded, Note. The criterion says "in the routing text", which saves the intent.
   - F12: conceded, not a defect. `refs/quality-gates.md:30` and the template rule at `refs/00_mdtm_template_simple_task.md:14` require every block REQ id on some task's `Covers:` line, and a task lists only the ids it delivers. Task 18 delivers none. I withdraw F12.
7. **"F1's golden-baseline add-on is a suggestion."** Conceded; it is a fix, not a second defect. The contradiction itself is untouched. New check: existing tests do not pin the `revision-log.md` bytes (`tests/skills/test_workflow_remediation.py:289-290` only asserts `is_file()`). So the failure would appear only when the new byte-equal test required at SPEC:185 is written, and it cannot pass against PLAN:91 (`- route:` added to every `place`), because today's log (REMED:743-757) has no such line. This is why Blocking stands.
8. **"S-003 findings-block hygiene."** Conceded as a process point. The block is valid after the re-ask and nothing rests on it.

## New evidence

### C-004 / X-004: what Wave 4R actually feeds to `medium-ids`

- **Which report.** WSKILL:91 runs `/sc:reflect --mode pre ... ` at Wave 4 and records `report_path` from reflect's contract. The first-review report is therefore reflect's `REPORT.md`. REF:37 (`--revise ... --review <REPORT.md>`) and PLAN:105 (`--review <REPORT.md>`) use the same kind of file. `place --review` saves it as `prior-findings.md` (SPEC:112, REMED:748), which `medium-ids` reads for the earlier Medium findings.
- **What reflect writes (panel engine, the default per `sc-reflect-protocol/SKILL.md:351-356`).** REC1:184-186 and REC2:186-188 end with `## Findings block (merged, findings-v2)` and a ```` ```findings-v2 ```` fence. In both, the `"anchor"` key appears 0 times. Lines carry `citations` (REC2:190-205), and the non-blocking rows are `severity: MAJOR, blocking: false`. These are the only two `REPORT.md` files under `.dev/reflect/` with any `findings-` fence. All older reports have none.
- **What the legacy engine writes.** RT (the whole file, 235 lines) defines no findings block. Medium rows exist only as graded Deviations-table rows, which `medium-ids` as planned cannot parse either.
- **Where `findings-v1` does exist.** Only in re-review reports. DRP:50 and DRP:59-61 tell the re-reviewer to end with a `findings-v1` block with anchors. So Task 6's format works for the re-review of the placed plan and fails for the first review.
- **Why the format is the plan's own decision.** `remediate.py` stays standard-library only (PLAN:22). It cannot import `findings.py` or `findings_v2.py`, so which fences it accepts is whatever PLAN:105 writes.
  - `findings.py:253` reads only the `findings-v1` fence.
  - `findings_v2.py:28` sets `INFO = "findings-v2"`.
  - `findings.py:149-155` and `findings_v2.py:96` accept a line with citations and no anchor, so anchor dedupe and `stale` (PLAN:105) have nothing to key on for such lines.
- **The spec text is generic, the plan narrows it.** SPEC:112 and MR:160 say "a findings-block line ... graded `Medium:` or, on the panel path, MAJOR with `blocking` false". PLAN:105 adds the literal "the report's `findings-v1` block". The token "graded `Medium:`" exists in no findings block (findings lines carry `severity` and `blocking`, DRP:61). So the spec sentence cannot be implemented without choosing a format, and the plan chose the one that misses the default engine.
- **What follows in the flow** (a reading of SPEC:87 and MR:201, not an executed run).
  - At `B == 0`, the `--medium` count passed to `route` is the `medium` printed by `medium-ids`. For a first-review `REPORT.md` with only a v2 block, `medium-ids` reports a missing `findings-v1` block, so `unreadable >= 1` and `n >= 1`.
  - First review, zero blockers, real M of 3 to 9: `route` prints `medium`; step 6 finds no readable id and skips with one `unresolved` line. REQ-1319003 does not run on the default engine.
  - First review, zero blockers, real M of 10 or more: `n` is 1, so R7 prints `medium` and never `regenerate`. The owner's "ten or more Medium findings" regeneration clause (REQ-1319008) is not reached, and the `unresolved` line speaks of a skipped Medium pass, not of a missed regeneration.
  - First review, zero blockers, zero Medium (a clean plan): the v2 block is present but not recognised, so `unreadable` is 1 and the route is `medium`, not `none`. REQ-1319007 (zero and zero still routes to `none`) gets a spurious route and `unresolved` line.
  - Task 6's own acceptance (PLAN:108: first review with two blockers and five Medium findings, scoped re-review with none, yields `medium: 5`) passes on `findings-v1` fixtures and fails on a real first-review report.
- **Fail visibly or silently?** Visibly, for the pass (unreadable, skip, `unresolved`; MR:388 K12 designs this rollback). Not visibly for the route label in the 10-Medium case. No file is lost, so it is not Safety.
- **Grade.** Correcting it changes a named decision and acceptance (the block format Task 6 pins, PLAN:105 and :108, and the sources of `--medium` at `B == 0`) and a named behaviour (REQ-1319003, 007, 008 on the default path). Blocking (Decision). The defect is shared by the spec and the plan, and the plan is where it becomes executable text.

### C-006 / X-002: final verification

- **What Task 18 runs** (PLAN:272-274): three test files (`tests/commands/test_workflow_command.py`, `tests/agents/test_workflow_reviser_readonly.py`, `tests/skills/test_workflow_remediation.py`), `cmp` of six twin pairs, `make sync-dev` and `make verify-sync`, a three-file `git diff --stat`. Other tasks run the other pins: Task 12 (remediation file), Task 14 (two severity files), Task 15 (`test_review_severity_rule.py`), Task 16 (`test_worker_contract.py`). `test_plan_gate.py` is only kept unedited (PLAN:21, :274), never run.
- **What SPEC section 10 lists** (SPEC:207): an eight-file run, `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`, an empty diff stat. Absent from the plan: `make lint` (a search of PLAN for "make lint" finds nothing), the broad two-folder run, and `test_plan_gate.py` in a run.
- **Who else enforces it.** The launch prompt of this issue is Level full with `--submit` (`.dev/issues/1319/launch-prompt.md`, step 2). Before any commit or push the worker runs the test and lint commands that the `Makefile`, `CLAUDE.md` or `README` names, saves the output, and on any failure or missing command makes no commit and no push and writes outcome `failed` or `blocked`. The issue body names `uv run pytest`, `make lint` and `make verify-sync` (`.dev/issues/1319/issue-body.md:65-68`). The brief template has the same gate (`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `[handoff]` section). `CLAUDE.md` names `make test`, `make lint`, `make verify-sync`.
- **What the executor does.** `sc-implement-protocol/SKILL.md:13`: "Lint/tests are extras, never the verdict". `refs/quality-gates.md:22`: "Final verification belongs to the executor ... no verification-only task". So the right fix is extra bullets in Task 18's acceptance, not a new task.
- **Grade.** The spec-named list is not in the plan, and the coverage matrix hides that with false matches (INF-127, INF-128 against Task 18, `coverage-matrix.json:1632-1653`; INF-131 against Task 17, `:1676-1685`). But the substance (full suite, lint, sync check, before any commit) is delivered by a mandatory, fail-closed gate outside the plan, and the omitted checks cannot ship a wrong change silently. By consequence this is Medium, not Blocking. I move down from my Round 1 Blocking. If the reconciler holds that the plan must be self-sufficient whatever the launch level, Blocking (Missing) is the fallback reading, and I record that as the only way the other side's grade is right.
- **The all-ids-rejected case** (SPEC:188, MR:332, absent from PLAN:121): Medium. Task 8 writes the behaviour into the protocol text (PLAN:137, "all-rejected `release`") and PLAN:121 covers the same `release` path after an interruption.

### C-010: Task 3 and Task 4 overlap

- The test file has the route unit tests at lines 20-130 and the CLI tests at lines 132-185 (`test_cli_*`, using `_run` at line 57). After Task 3, `_cmd_route` still makes the old seven-argument call (REMED:125-136) into a `route` whose `first_review` is required and keyword-only, so any CLI test, old or rewritten, is red until Task 4.
- No Task 3 acceptance bullet says the file passes, and the executor treats tests as extras. The harm is a labelled range that Task 3 cannot meet in full and that Task 4 claims again. Form only. Note.

### C-012, C-013

- C-012: Medium, as in Response 5.
- C-013: not a defect, as in Response 6.

### C-001, C-002, C-003, C-005, C-007, C-008, C-009, C-011

- No new evidence changes the grades; they are agreed with Variant 2 or conceded by it. The two checks I made again: PLAN:91 and PLAN:94 still contradict each other for the default route; PLAN:194 still says the remediation file passes after Tasks 3 to 11 while the wording test it lists is satisfied only by Task 14 (PLAN:219).

## Updated assessment of Variant 2

- Its seven findings are all real and correctly cited. I found no false statement in them.
- Its F4 (tests-first) is graded one step high, and Variant 2's own advocate concedes that. Its F7 contains the issue 905 overreach, also conceded.
- It missed C-004 and scored the Medium-id source "adherent". It is adherent to the spec's generic sentence, and that sentence cannot be implemented as written. That is a gap in a qa lens that checks only plan-versus-spec text and never opens a recorded report.
- It missed C-009 (stale REF:83, REF:88 and an unlisted pin), C-012 and the all-ids-rejected case. Its table severities (MEDIUM) disagree with its findings block (all blocking), as it concedes.
- Its calibration that C-004 becomes Blocking on a shown v2-only report was right, and I met it.
- Its C-006 grade (Blocking, Missing) is the one point where its card is the stricter reading. I have gone to Medium on the launch-gate evidence, so the two cards now differ on that point in the opposite direction from Round 1.

## Final point table

Other side's grade is Variant 2's Round 1 grade.

| id | final grade | reason | AGREED or DISPUTED |
|---|---|---|---|
| C-001 | Blocking (Decision) | PLAN:91 adds a route line to every `place` log; PLAN:94 and SPEC:185 require today's bytes; the new byte-equal test cannot pass | AGREED |
| C-002 | Blocking (Decision) | Task 12 acceptance (PLAN:194) needs Task 14's text (PLAN:219) but depends only on Tasks 8 to 11 (PLAN:189) | AGREED |
| C-003 | Blocking (Decision) | `tests/agents/test_workflow_reviser_readonly.py:52-55` compares the twin; Task 13 edits the source and claims the reviser tests pass; the twin changes only in Task 18 | AGREED |
| C-004 | Blocking (Decision) | Recorded panel reports carry only a `findings-v2` fence with no anchors (REC1:184-186, REC2:186-188); no recorded report has a `findings-v1` fence; Task 6 and the `B == 0` sources of `--medium` rest on the wrong format; visible skip, not Safety | DISPUTED (Variant 2: Medium, Blocking only if v2-only anchor-less reports are shown; they now are) |
| C-005 | Medium | SPEC:207 order is departed from; Task 7's red check (PLAN:124) can be run on the base commit | AGREED |
| C-006 | Medium | Spec list (SPEC:207) is missing from Task 18, but the launch regression gate runs full tests and lint before any commit and fails closed; all-ids-rejected case is Medium alone | DISPUTED (Variant 2: Blocking (Missing) for the verification) |
| C-007 | Blocking (Missing) | SPEC:211 names the risks the plan must carry; PLAN:17-25 has none | AGREED |
| C-008 | Blocking (Missing) for OQ-1, OQ-2 and the follow-up issue; issue 905 not plan work | SPEC:213-214 require the pull request to name OQ-1 and OQ-2; PLAN:261 covers only wording dispositions | AGREED |
| C-009 | Medium | REF:83 and REF:88 keep stale phrases; pin `tests/skills/test_workflow_remediation.py:1158-1169` is not listed in Task 12; the overwrite harm is closed by Task 9 | AGREED (Variant 2 graded Medium) |
| C-010 | Note | Range label only; no acceptance claims green at Task 3; tests are extras for the executor | AGREED |
| C-011 | Note | The criterion says "in the routing text", which saves the intent | AGREED |
| C-012 | Medium | `ValueError` from `route()` is a traceback, not an `E-REMEDIATE-*` code, reachable only by a hand-edited contract | AGREED |
| C-013 | Not a defect | Quality gate requires each REQ on some `Covers:` line, not a line on each task | AGREED |
| X-001 | Medium | Same as C-005 | AGREED |
| X-002 | Medium | Same as C-006 | DISPUTED (Variant 2: Blocking (Missing)) |
| X-003 | Not a defect of the plan | SPEC:218 gives issue 905 to the coordinator after the merge | AGREED |
| X-004 | Blocking (Decision) | Same as C-004: the plan, not only the spec, fixes the wrong literal format | DISPUTED (Variant 2: Medium) |

## Missed points

Both Round 1 statements missed one point, which I verified as a reading of the text and not as an executed run.

- **M-1 (part of C-004, Blocking (Decision)): the same wrong format also breaks the clean-plan route.** SPEC:87 and MR:201 take `--medium` from `medium-ids` whenever `B == 0`. On the default panel engine a first-review report with an empty or non-empty `findings-v2` block is "missing a `findings-v1` block", so `unreadable` is at least 1 and `n` is at least 1 (PLAN:105: "a missing findings block ... adds to `unreadable` (never zero)"). A clean plan (zero blockers, zero Medium) then routes `medium` and ends with a skip and an `unresolved` line instead of `none`, against REQ-1319007 (SPEC:228). Fix text for C-004 must therefore cover both fences and the anchor-less case together: accept the `findings-v1` and `findings-v2` fences, use `citations` (path and line range) as the dedupe and `stale` key when `anchor` is absent, and treat an empty recognised block as zero.
- No other new point: I checked the plan's Task 18 `Depends on` list, the Task 14 interim-failure note (PLAN:224), and the `quality-gates.md` Covers rule, and found nothing further that a named acceptance rests on.

### Variant 2 Advocate

# Round 2 statement: Advocate for Variant 2 (qa persona), rebuttals

Path keys (full paths).
- PLAN = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- SPEC = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`
- MR = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`
- DRP = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md`
- WSKILL = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md`
- ISKILL = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-implement-protocol/SKILL.md`
- RSKILL = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-reflect-protocol/SKILL.md`
- REC1 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-designSpec-20261211162724/REPORT.md`
- REC2 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md`
- T1 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/t1-card.md`
- LAUNCH = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/issues/1319/launch-prompt.md`
- ISSUE = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/issues/1319/issue-body.md`

Every line number below was read in this run. Where I describe how the routing flows, I read the text; I did not execute anything.

## Responses to criticisms

The criticisms of Variant 2 in Variant 1's Round 2 statement ("Updated assessment of Variant 2"):

1. **"It missed C-004 and scored the Medium-id source adherent."**
   - Conceded that I missed it as a defect. My Round 1 calibration said the grade becomes Blocking if a panel-engine `REPORT.md` is shown with only findings-v2 lines and no anchor. It is shown (next section), so I move to Blocking.
   - One correction to Variant 1's framing. "Adherent to the spec's generic sentence" is not quite the right defence. SPEC:112 and MR:160 never name a fence. They say "a findings-block line ... graded `Medium:` or, on the panel path, MAJOR with `blocking` false". The literal "the report's `findings-v1` block" appears only at PLAN:105. So the plan narrowed a generic sentence to the one format the default engine does not write. That makes it a plan defect (shared with a spec gap about anchor-less lines), not only the spec's own gap.
2. **"Its F4 (tests-first) is graded one step high."** Conceded in Round 1 (C-005 Medium). No change.
3. **"Its F7 contains the issue 905 overreach."** Conceded in Round 1 (C-008: issue 905 is not plan work, SPEC:218). No change.
4. **"It missed C-009, C-012, C-010 and the all-ids-rejected case."** Conceded in Round 1. The all-ids-rejected case stays Medium alone (Task 8 writes the behaviour, PLAN:137).
5. **"Its table severities disagree with its findings block."** Conceded (S-002). Nothing rests on the label; the grades in the point table below are the ones that count.
6. **"Its C-006 grade (Blocking, Missing) is the stricter reading."** I held it in Round 1. After checking the executor protocol I now concede Medium. Reasons are in "New evidence", C-006. This is a concession on evidence Variant 1 only half-cited: its launch-gate argument alone does not carry the point (the launch prompt is not part of the plan), but the executor's own extras step does.

## New evidence

### C-004 / X-004: can the Task 6 parser deliver the Medium pass on the default path?

What I opened and read:

- **REC1, lines 184-203 and REC2, lines 186-203.** Both end with `## Findings block (merged, findings-v2)` and a fence whose info string is `findings-v2`. Lines carry `severity`, `blocking`, `category`, `lens`, `claim`, `refs` and `citations`. A Grep of `"anchor"` over every `REPORT.md` under `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/` returns no match. Non-blocking rows are `severity: MAJOR, blocking: false` (REC2 lines 191-194).
- **Which reports carry which fence.** A Grep for a line-start `findings-v` fence over `REPORT.md` files finds exactly those two files, both v2. The re-review reports carry `findings-v1`, for example `.dev/reflect/pre-briefFixSource-20261208152948/re-review-2.md:32` and `.dev/reflect/pre-designSpec-20261204055824/rereview/review-2.md:61`. So v1 belongs to re-reviews (DRP:57-59, DRP:50) and v2 to the panel-engine first review. This confirms Variant 1's claim.
- **Tier 1.** The Tier 1 card of this very run (T1) holds no findings fence at all. A first review that stays in Tier 1 (WSKILL:91 passes `--depth quick` for a quick run) yields no block.
- **Scope of the two recorded reports.** They review other plans (the closeout design). They are the output of the same engine that WSKILL:91 calls for a workflow first review (`/sc:reflect --mode pre`, default engine; RSKILL:356 "a findings-v2 block in every card"; RSKILL:851 says `medium` counts "severity MAJOR not blocking" on the panel path). That is evidence of format, which is what matters here.
- **What the spec says and what the plan says.** SPEC:112 and MR:160 are generic and point at DRP:57-67 for line shape. PLAN:105 adds "the report's `findings-v1` block". The same sentence adds "or, on the panel path, severity MAJOR with `blocking` false", which an implementer could read as covering v2 severity. But the plan then keys dedupe and `stale` on `anchor` (PLAN:105, PLAN:109), and v2 lines carry `citations`, with `quote` optional (REC2 line 190 has citations with no quote). So even a lenient reader has no stated key for anchor-less lines.
- **Flow (reading of PLAN:105 with SPEC:87, not an executed run).**
  - First review, zero blockers, real M of 3 to 9: `--medium` comes from `medium-ids` (SPEC:87). The v2 fence is "a missing findings block" to a v1-only parser, so `unreadable` is 1 and `n` is 1. `route` prints `medium`; step 6 finds no readable id and skips with one `unresolved` line. The pass of REQ-1319003 does not run.
  - First review, zero blockers, M of 10 or more: `n` is 1, so R7 prints `medium`, not `regenerate`. REQ-1319008's ten-Medium clause is not reached.
  - Clean plan (zero and zero): `unreadable` is 1, route is `medium`, not `none`. This is REQ-1319007 (SPEC:228). Variant 1's M-1 is right.
  - PLAN:108's acceptance (first review two blockers and five Medium, scoped re-review none, gives `medium: 5`) passes on v1 fixtures and fails on a real first-review report.
- **Fail visibly and safely?** The pass skip is visible (`unreadable`, `unresolved` line; MR K12 designs the rollback). The two route mislabels are not announced as such. No data is lost and nothing outside scope is touched, so it is not Safety.

**Ruling: Blocking (Decision).** It is a defect of the plan, shared with a spec gap, and not only the spec's. Correcting it changes the input format that Task 6 pins (PLAN:105), the acceptance fixtures (PLAN:108), and the behaviour of REQ-1319003, 007 and 008 on the default path. That meets the rule's Decision test (named decision, acceptance check, required behaviour), and my own Round 1 calibration is satisfied. It is not Medium: Medium would hold only if the plan's default path still ran the pass, and it does not.

What the plan author would have to change (all in the plan; no change to SPEC or MR is required, because both are generic and the anchor rule is extended, not contradicted):

- Task 6 accepts both the `findings-v1` and the `findings-v2` fence. A recognised empty block is zero; a report with no recognised fence (Tier 1) is `unreadable`, and the plan says so.
- Task 6 names a key for a v2 line with no `anchor` (for example the first citation's `quote`, else `path:line_start`) for dedupe and `stale`, and says what `stale` means when neither exists.
- PLAN:108 gets a fixture that is a real v2 first-review report, plus a clean-plan v2 fixture that routes `none`.
- Task 8 (section 2a) states which report is passed to `--review` at a first review.

That is a text change to one task's pinned format and its acceptance, so it is a Decision-level correction, but a small one. A one-sentence clarification in SPEC:112 and MR:160 is optional.

### C-006 / X-002: is the launch regression gate part of this plan's acceptance?

- **No, it is not.** LAUNCH step 2 (lines 21-24) makes the test and lint gate fail-closed before any commit, and ISSUE:65-68 names `uv run pytest`, `make lint`, `make verify-sync`. But the launch prompt is a per-run file written by `/sc:issue --claim`, active only because `--submit` was passed. It is not in PLAN, and not in SPEC section 10. The ten quoted criteria at SPEC:222-231 do not hold it either. So Variant 1's launch-gate argument, taken alone, does not show that the plan carries the step.
- **But the executor delivers the substance.** ISKILL:175-189 ("Extras") says to detect and run `make lint` (also `ruff`), `make test` or `uv run pytest`, per task, recording pass or fail, never the verdict. ISKILL:13 says the same. `refs/quality-gates.md:22` says final verification belongs to the executor, with no verification-only task. So lint and a test run happen for every task of this plan under `/sc:implement`, and again at the launch gate for this issue.
- **What is still absent.** The spec's literal list (SPEC:207): the broad `uv run pytest tests/skills tests/agents -q`, `make lint` as a named step, and the eight-file run (`test_plan_gate.py` and two severity files are only kept unedited). The plan's Task 18 states a subset. The extras step is scoped to the cheapest command for the task's files (ISKILL:185), so the broad run is not guaranteed by it, but the launch gate runs the full suite for this issue.
- **Ruling: Medium.** Nothing named rests on it, the substance is delivered by two mechanisms, and a failure cannot ship silently here. The fix is two extra acceptance bullets in Task 18 (not a new task, per `quality-gates.md:22`). Missing would require the plan to be the only carrier; it is not. I concede.
- The all-ids-rejected case (SPEC:188, MR:332, absent from PLAN:121) stays Medium alone.

## Updated assessment of Variant 1

- Its C-004 is the highest-value finding in either card, and the recorded reports confirm it. My Round 1 doubt (that `SKILL.md:356` speaks only of cards) is answered by REC1 and REC2.
- Its M-1 (a clean plan misroutes to `medium`) is a real extension of C-004 and follows from SPEC:87 and PLAN:105. Its 10-Medium variant is also sound.
- Its launch-gate evidence for C-006 is accurate as a fact about this launch (LAUNCH lines 21-24) but is not part of the plan; the stronger support for Medium is the executor's extras step (ISKILL:175-189), which Variant 1 only partly cited (ISKILL:13).
- Its other grades (C-001, C-002, C-003, C-005, C-007, C-008 and the lower ones) match what I verified. I re-checked that PLAN has no match for "risk", "OQ-", "follow-up", "ISSUE-BACKLOG" or "rollback": C-007 and C-008 stand (Missing; nothing else in the pipeline carries a risk list or the OQ-1 and OQ-2 pull request notes).
- One overstatement: "no recorded report has a `findings-v1` fence" is true only of first-review `REPORT.md` files. Re-review reports do carry it (listed above). That strengthens, not weakens, the point: Task 6's format fits the re-review and fails the first review.

## Final point table

Other side = Variant 1's final grade in Round 2.

| id | final grade | reason | AGREED or DISPUTED |
|---|---|---|---|
| C-001 | Blocking (Decision) | PLAN:91 adds a route line to every `place` log; PLAN:94 and SPEC:185 require today's bytes; both cannot hold | AGREED |
| C-002 | Blocking (Decision) | Task 12 acceptance (PLAN:194) needs Task 14's wording (PLAN:219) but depends only on Tasks 8 to 11 (PLAN:189) | AGREED |
| C-003 | Blocking (Decision) | `tests/agents/test_workflow_reviser_readonly.py:52-55` compares the twin; Task 13 says reviser tests pass; the twin changes only in Task 18 | AGREED |
| C-004 | Blocking (Decision) | First-review reports carry only a `findings-v2` fence with no anchors (REC1, REC2); PLAN:105 pins `findings-v1`; Medium pass, clean-plan `none` and ten-Medium regenerate are lost on the default path; visible skip, not Safety | AGREED (conceded from Medium) |
| C-005 | Medium | SPEC:207 order departed from; Task 7's red check can be shown on the base commit | AGREED |
| C-006 | Medium | Spec list is not in Task 18, but the executor's extras step runs lint and tests per task and the launch gate runs the full suite; all-ids-rejected case is Medium alone | AGREED (conceded from Blocking (Missing)) |
| C-007 | Blocking (Missing) | SPEC:211 says the plan must carry the risks; PLAN has no risk text | AGREED |
| C-008 | Blocking (Missing) for OQ-1, OQ-2 and the follow-up issue; issue 905 not plan work | SPEC:213-214 name the pull request notes; PLAN:261 covers only wording dispositions | AGREED |
| C-009 | Medium | `refs/remediation.md:83` and `:88` keep stale phrases; pin `tests/skills/test_workflow_remediation.py:1158-1169` is not listed in Task 12 | AGREED |
| C-010 | Note | Range label only; no acceptance claims green at Task 3 | AGREED |
| C-011 | Note | The criterion says "in the routing text", which saves the intent | AGREED |
| C-012 | Medium | `ValueError` from `route()` becomes a traceback, not an `E-REMEDIATE-*` code; hand-edited contract only | AGREED |
| C-013 | Not a defect | Quality gate needs each REQ on some `Covers:` line, not on every task | AGREED |
| X-001 | Medium | Same as C-005 | AGREED |
| X-002 | Medium | Same as C-006 | AGREED (conceded from Blocking (Missing)) |
| X-003 | Not a defect of the plan | SPEC:218 gives issue 905 to the coordinator after the merge | AGREED |
| X-004 | Blocking (Decision) | Same as C-004: the plan added the literal `findings-v1` to a generic spec sentence | AGREED (conceded from Medium) |

No point remains DISPUTED.

## Missed points

I found no new defect beyond the two in Variant 1's card. Three refinements that I verified and that belong with C-004:

- **Tier 1 first reviews have no block at all.** T1 holds no findings fence. With `--depth quick` (WSKILL:91) every first review reaches Task 6 as an unrecognised report, so `unreadable` is at least 1 even for a parser that accepts both fences, unless the plan says what a block-less report means. The fix list above covers it (Task 6 states that case); it is not a separate finding.
- **The narrowing is plan-introduced.** SPEC:112 and MR:160 do not say `findings-v1`; PLAN:105 does. This decides the answer to "plan defect or spec gap": it is both, and the correction is local to PLAN Task 6, Task 8 and PLAN:108.
- **Executor extras.** ISKILL:175-189 is the evidence that moves C-006 and X-002 to Medium. It is not a defect.

## Round 2.5: Invariant probe

See invariant-probe.md in this directory.

## Scoring Matrix and Convergence Assessment

# Scoring and convergence (Step 2 close): reflect reviewer cards, UC-1, plan TASK-WF-designSpec-20261213-055531

Orchestrator: debate-orchestrator (process manager; took no side in the debate). Mode A, depth standard, 2 variants, 2 rounds plus the Round 2.5 invariant probe.

Inputs: `variant-1-original.md` (analyzer lens, 12 findings), `variant-2-original.md` (qa lens, 7 findings), `diff-analysis.md`, `debate/round-1-advocate-1.md`, `debate/round-1-advocate-2.md`, `debate/round-2-advocate-1.md`, `debate/round-2-advocate-2.md`, `invariant-probe.md`. Positions are taken from the two Round 2 final point tables. All paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319`.

## 1. Per-point scoring matrix (23 diff points)

Taxonomy levels: L1 surface (form, wording, labels), L2 structural (task order, dependencies, sections, coverage), L3 state mechanics (runtime behaviour, data formats, contract state, parser validity). Confidence is calibrated: 100 is never used; 90 to 95 means both advocates held the position from Round 1; 80 to 89 means one side conceded on new evidence; 60 to 75 means the point was never argued directly or rests on a reading of the text.

| Diff point | Level | Winner | Confidence % | Final grade | Evidence summary |
|---|---|---|---|---|---|
| S-001 card layout | L1 | Both (form only) | 60 | n/a | Narrative card against table card; neither advocate argued that layout changes a finding. Not contested. |
| S-002 grading vocabulary | L1 | Variant 1 | 90 | n/a | Variant 2's table labels HIGH/MEDIUM and "Drift" disagree with its body and block (all Blocking); its own advocate conceded (R2A2 response 5). |
| S-003 findings-block validity | L3 | Variant 2 | 90 | n/a | Variant 1 failed the first parse (11-character quote, stray fence), valid after one re-ask; conceded by its advocate (R2A1 response 8). |
| C-001 Task 5 route line vs byte-identical output | L3 | Both (V1 slightly fuller) | 95 | Blocking (Decision) | PLAN:91 adds `- route:` to every log; PLAN:94 and source.md:185 require today's bytes; `remediate.py:750-757` has no such line. AGREED in both final tables. |
| C-002 Task 12 vs Task 14 | L2 | Both | 95 | Blocking (Decision) | PLAN:189 depends on Tasks 8-11 only; PLAN:191 asserts text Task 14 writes (PLAN:219); PLAN:194 claims a pass after Tasks 3-11. AGREED. |
| C-003 Task 13 vs plugin twin | L2 | Both | 95 | Blocking (Decision) | `tests/agents/test_workflow_reviser_readonly.py:52-55` compares twin bytes; PLAN:210 claims the reviser tests pass; twin copied only in Task 18 (PLAN:267). AGREED. |
| C-004 findings-v1 vs findings-v2 | L3 | Variant 1 | 88 | Blocking (Decision) | Recorded panel REPORT.md files carry only a `findings-v2` fence with no `anchor` keys (`.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188`); PLAN:105 pins `findings-v1`. Variant 2 conceded from Medium in Round 2 when its own stated bar was met. |
| C-005 tests first (red) | L2 | Variant 1 | 90 | Medium | source.md:207 orders tests first; Task 7's red check (PLAN:124) is unscheduled but runnable on the base commit. Variant 2 conceded in Round 1. |
| C-006 final verification list | L2 | Variant 1 | 75 | Medium | PLAN:272-274 omits `make lint`, the broad `tests/skills tests/agents` run and the eight-file run (source.md:207); both moved to Medium in Round 2 on the executor extras and the launch gate. The probe (INV-010) says the rationale is too easy because the broad run is what exposes INV-001; grade kept, rationale noted. The all-ids-rejected case (source.md:188, absent at PLAN:121) is Medium alone. |
| C-007 risks the plan must carry | L2 | Both (V2 more specific) | 85 | Blocking (Missing) | source.md:211 names the risks; the plan has no risk text. AGREED. INV-011 (LOW) argues part of the substance is in task text; the over-grade, if any, is in the safe direction. |
| C-008 pull-request notes | L2 | Both, split | 85 | Blocking (Missing) for OQ-1, OQ-2 and the OQ-5 follow-up; issue 905 not plan work | source.md:213-214 require the PR to name OQ-1 and OQ-2; source.md:217 files the follow-up; source.md:218 gives 905 to the coordinator. V2 split the items better; V1 was right on 905. |
| C-009 stale `refs/remediation.md` lines and unlisted pin | L3 | Variant 1 | 85 | Medium | REF:83 and :88 keep old phrases, pinned at `tests/skills/test_workflow_remediation.py:1166-1168`, not listed in Task 12 (PLAN:191). AGREED. INV-009 adds that the fix must update the pin. |
| C-010 Task 3 / Task 4 test overlap | L2 | Variant 1 (detection) | 85 | Note | PLAN:67 and PLAN:81 both claim lines 132-185; no acceptance claims green at Task 3. Variant 1 conceded the grade from Medium. |
| C-011 Task 8 literal `rg` check | L1 | Variant 1 | 90 | Note | PLAN:143 scans the whole file; REF:84 and :88 match until Task 9; "in the routing text" keeps the intent. AGREED. |
| C-012 uncaught `ValueError` | L3 | Variant 1 (detection; grade raised) | 90 | Medium | `remediate.py:1417-1424` catches only `RemediateError` and `OSError`; reachable by a hand-edited contract (INV-022 confirms). AGREED at Medium. |
| C-013 Task 18 has no `Covers:` line | L1 | Neither | 90 | Not a defect | The quality gate requires each REQ on some `Covers:` line, not a line on each task; Variant 1 withdrew F12. |
| X-001 grade of tests-first | L2 | Variant 1 | 90 | Medium | Same as C-005. |
| X-002 grade of final verification | L2 | Variant 1 (final position) | 75 | Medium | Same as C-006; both conceded to Medium in Round 2 on different evidence. |
| X-003 issue 905 hand-off | L2 | Neither (V1 closer) | 90 | Not a defect of the plan | source.md:218: the coordinator closes or narrows it after the merge. |
| X-004 plan defect or spec defect | L3 | Variant 1 | 88 | Blocking (Decision) | The literal `findings-v1` appears only at PLAN:105; source.md:112 and MR:160 name no fence. A plan defect shared with a spec gap. |
| A-001 interim test failure is a plan defect | L2 | Both | 90 | V1: QUALIFY; V2: QUALIFY | Both: a defect only when the task states the tests pass at that point. Keeps C-002 and C-003 Blocking and C-010 a Note. |
| A-002 "Risks that the plan must carry" binds the plan | L2 | Both | 90 | V1: QUALIFY; V2: QUALIFY | Both: binding on the plan for risks; OQ-1/OQ-2 bind the PR text, which the plan must schedule; 905 is the coordinator's. |
| A-003 "tests first (red)" is binding | L2 | Both | 90 | V1: QUALIFY; V2: QUALIFY | Both: binding only where an acceptance rests on it (Task 7); Medium. |

## 2. Convergence

- Agreed points: 23 of 23. Every C and X point is AGREED in both Round 2 final tables (Variant 2's table says "No point remains DISPUTED"; the four points Variant 1 marked DISPUTED were disputed against Variant 2's Round 1 grades, which Variant 2 then conceded). The S points were conceded or uncontested; the A points carry the same QUALIFY reading from both advocates.
- Convergence = 23 / 23 = 1.00.
- Caveat: S-001 counts as agreed only because nobody contested it (confidence 60).

## 3. Taxonomy coverage gate

| Level | Points addressed | Result |
|---|---|---|
| L1 | S-001, S-002, C-011, C-013 | addressed |
| L2 | C-002, C-003, C-005 to C-008, C-010, X-001 to X-003, A-001 to A-003 | addressed |
| L3 | S-003, C-001, C-004, C-009, C-012, X-004 | addressed |

Gate: PASS (every level has addressed points).

## 4. Invariant gate

Parsed from `invariant-probe.md`: 23 items; ADDRESSED 10; UNADDRESSED 13 (HIGH 3, MEDIUM 7, LOW 3).

### 4.1 HIGH UNADDRESSED, verified by the orchestrator

| ID | Verdict | Evidence read in this step |
|---|---|---|
| INV-001 | CONFIRMED | `tests/agents/test_agent_frontmatter_policy.py:242-243` hashes the body (text after the frontmatter), `:294-295` computes it, `:307-313` asserts it with the message `_OWNER_YES` defined at `:50` ("the change needs the issue 769 owner's yes before the pin is refreshed"). Pins exist for `reflect-reviewer` (`:277`), `rf-qa-qualitative` (`:281`), `rf-qa` (`:282`) and `workflow-reviser` (`:290`). Task 13 edits body lines of `src/superclaude/agents/workflow-reviser.md` (Triggers `:15`, Role `:19`, Method `:30`, Output `:35`; line 3 is frontmatter and is not hashed). Task 15 edits the S2 line in the bodies of `agents/rf-qa.md:109`, `agents/rf-qa-qualitative.md:109`, `agents/reflect-reviewer.md:120` (Grep). A Grep of the plan package and of the brainstorm folder for `frontmatter_policy` or `769` returns nothing. Task 13 says "the existing four tests stay unedited" (PLAN:206) and Task 15 says "No file outside the eleven is touched by this task" (PLAN:237). Four `test_agent_body_is_unchanged` cases go red, and the spec's own verification run `uv run pytest tests/skills tests/agents -q` (source.md:207) fails. |
| INV-002 | CONFIRMED | `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91` passes `--depth quick` for a quick run "so the review stays in Tier 1"; reflect `SKILL.md:415` makes `--depth quick` "STOP at T1". The findings-v2 instruction is appended only to Tier 2 reviewer briefs under the shadow or panel engine (`refs/reviewer-spec.md:39`); the Tier 1 card of this very run (`.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/t1-card.md`) has no `findings-` fence (Grep count 0). PLAN:105 makes "a missing findings block" add to `unreadable` (never zero), and source.md:87 takes `--medium` from `medium-ids` whenever B == 0, so a clean quick-depth plan routes `medium`, not `none`, even with a two-fence parser. Reflect's `--depth standard` is "Tier-1-then-rubric" (reflect `SKILL.md:84`), so a standard first review can also end at Tier 1. The fix is a defined rule for a block-less report (for example fall back to reflect's `finding_counts.medium`, reflect `SKILL.md:851`). |
| INV-003 | PARTLY | Confirmed: `medium-ids` prints ids as `R<k>:<id>` "with k the report order" (PLAN:105) and its output `{"medium","ids","stale","unreadable"}` carries no map from k to a file; its sources include `artifacts/prior-findings.md` files it finds itself. The reviser "sees only the copy, the review report and this brief" (`refs/remediation.md:64`, unchanged by Tasks 8 and 9); the new Triggers text names "the review report" (MR:231); the Medium brief applied word for word (MR:241, PLAN:137) names `{{IDS}}` and `{{CANDIDATE}}` and no report path. In Task 6's own case (PLAN:108) the five ids come from `prior-findings.md`, not from the re-review report being routed. Not confirmed as stated: the probe says the ids sit in an ancestor the reviser is "never given" and "come back rejected". In that case the file is the placed package's own `artifacts/prior-findings.md`, the coordinator could choose to pass it, and the reviser has Read. The plan never says which report to pass, and with ids from two or more reports no single report can carry them all. The defect is real; its certain outcome is overstated. |

### 4.2 MEDIUM UNADDRESSED (warnings)

| ID | Orchestrator check | Disposition |
|---|---|---|
| INV-004 | CONFIRMED: the re-review format states only a held count of critical or major findings (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`), no Medium count; PLAN:105 reconciles "each report's stated Medium count". | Medium finding |
| INV-005 | CONFIRMED as an ambiguity: PLAN:105 names "a placed ancestor without `prior-findings.md`"; only `place` writes that file (`remediate.py:748`); a regenerated package never uses `place` (`refs/remediation.md:81`). | Medium finding |
| INV-006 | CONFIRMED: `refs/remediation.md:51` "After the re-review, call `mark` exactly once"; PLAN:157 keeps section 2's steps unchanged; the Medium pass needs the mark after the final review. | Medium finding |
| INV-007 | CONFIRMED: `src/superclaude/commands/workflow.md:100` "repair only blocking findings (surgical route, at most 2 fix cycles)" and `:44` "printed as forced"; Task 11 lists only lines 54 and 102 (PLAN:178). | Medium finding |
| INV-008 | CONFIRMED: PLAN:261 needs a PR description that no task writes. | Folded into the pull-request-notes finding |
| INV-009 | CONFIRMED: `tests/skills/test_workflow_remediation.py:1168` pins "repeats the link flags unchanged". | Folded into the C-009 finding |
| INV-010 | CONFIRMED as a rationale note: the omitted broad run is the run that would expose INV-001. | Folded into the C-006 finding (grade stays Medium) |

LOW UNADDRESSED: INV-011 (grade note on C-007; kept Blocking), INV-017 (Task 4 literal `--fix-cycles 1`; confirmed at PLAN:78, Note finding), INV-018 (truth-table rows 18-19 include rejected combinations; not taken into the merge, see the refactor plan).

### 4.3 Gate result

- Blocking invariants: INV-001 (CONFIRMED), INV-002 (CONFIRMED), INV-003 (PARTLY, real part confirmed).
- Status: **BLOCKED_BY_INVARIANTS**. Point convergence is 1.00 and the taxonomy gate passes, but the debate consensus does not handle three verified HIGH items.
- Disposition: no third debate round (depth standard). The three items go into the merged review as findings (INV-002 folded into the Task 6 report-format finding; INV-001 and INV-003 as their own Blocking findings), so the merged artifact addresses them. The MEDIUM warnings are carried as Medium findings or folded into existing ones.
