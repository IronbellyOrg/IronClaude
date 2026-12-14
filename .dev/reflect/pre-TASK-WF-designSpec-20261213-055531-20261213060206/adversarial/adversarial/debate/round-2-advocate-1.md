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
