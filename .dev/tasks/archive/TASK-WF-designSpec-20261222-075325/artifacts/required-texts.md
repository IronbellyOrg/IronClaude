# Required texts for the plan tasks

Word-for-word texts that the tasks of this plan insert into protocol files. They were fixed by the debate behind the design (`./source.md` sections 3 to 6) and corrected by Revision 1 of that file (final-review brief in T-R2 and T-R5). A task that names a section of this file inserts that text unchanged; where a section says "content", the task words it to meet every listed point.

## T-R1 remediation.md section 4, Rule 1 sentences

- Inputs bullet (the line that starts "Inputs:"): add "the `changed sections` line of the placed package's `artifacts/revision-log.md`, as input only".
- Scope bullet (the line that starts "Scope:"): add "a new finding outside that surface is never blocking, so it cannot start a fix cycle; a `Blocking (Safety):` finding blocks wherever it sits".
- Final-review bullet (the line that starts "The final review"): add the same outside-surface rule and the same Safety exception: a final-review finding outside the changed hunks and the dependencies they touch is tagged `origin=unchanged`, is not blocking and is listed under `unresolved`, except that a `Blocking (Safety):` finding stays blocking wherever it sits.
- `refs/return-contract.md` line 36: change "changed lines plus prior blockers" to "changed sections plus addressed blockers (blocking stays with the changed hunks of those sections)".

## T-R2 Wave 4 call-site sentence (SKILL.md)

The review applies the Simple-plan test-method exception of the review severity rule when the coordinator has stated "Simple plan: yes" for this plan from `REM complexity`, and the After-merge criteria rule of that severity rule for every plan.

Also state in the same paragraph, in plain sentences: before the reflect call the coordinator runs `REM complexity --package <pkg>` and states "Simple plan: yes" or "Simple plan: no", and states the same line in every re-review brief and in the final-review brief; a quick first review runs reflect Tier 1 at orchestrator level and does not read `reflect-reviewer.md`; the effect of this sentence on that review is UNVERIFIED and is shown by a recorded quick first-review run; `regraded` (a prior status of the re-review card) bounds a miss to one fix round. `sc-reflect-protocol` is not edited.

## T-R3 reflect-reviewer.md bullets (new bullets after line 124; lines 119 to 121 stay untouched)

Simple-plan bullet, word for word:

**Simple-plan test-method exception (`/sc:workflow` plan review only).** When the brief says "Simple plan: yes", a finding whose only defect is test method (how a check is worded, named, located or run: its command, test name, fixture, assertion phrasing or verification step) is graded `Medium:`, because correcting it changes no product file and no product behaviour. This holds also when the Broken plan check would grade it blocking, when the check fails loudly (it cannot start or it errors). These stay graded by the rules above: a check that would pass while the product is wrong, a wrong expected value (the implementer would build to it), a defect whose correction changes the product, and text that would lose or expose data. A `Blocking (Safety):` finding is never regraded by this exception. Without "Simple plan: yes" the exception does not apply.

Sentence appended to the end of the Broken plan check bullet (line 124):

When the brief says "Simple plan: yes", the Simple-plan test-method exception below is applied first, for a check that fails loudly.

After-merge bullet, word for word, placed after the Simple-plan bullet:

**After-merge criteria (`/sc:workflow` plan review only).** A criterion whose check needs the merged default branch, a state a deployed or remote service gets only from this merge, or time elapsed after merge is never graded blocking for being unrunnable before merge, also under the Broken plan check. Under `## After merge` it is not a finding. Inside a task's `Acceptance criteria:` it is graded `Medium:` with the fix: move it to `## After merge`. An `## After merge` item that could be checked before merge is graded `Blocking (Missing):` on its originating task, because that task lacks its local check. A `Blocking (Safety):` finding is never regraded by this rule.

## T-R4 shared review prompt (document_review_loop_prompts.md, new bullet after line 63; line 49 and line 62 are not edited)

Content: a bullet that scopes the `regraded` prior status and its pair line to "`/sc:workflow` plan re-reviews of a Simple plan only". It says: a prior line may carry status `regraded` (`{"prior": "L3", "status": "regraded"}`) only on a Simple plan, only for a prior blocking finding whose only defect is test method, never for a Safety or data-loss finding; each `regraded` prior line is paired with exactly one finding line of severity MAJOR, `blocking` false, with an `anchor` and `"regraded_of": "<n>:<id>"` (the same `n` rule as `repeat_of`), graded `Medium:`; the pair line never carries `repeat_of`. The same bytes go into the plugin twin of the prompt.

## T-R5 remediation.md section 4, Repeat links bullet (line 101), appended sentence

When the brief says "Simple plan: yes", mark a prior blocking finding `regraded` when the Simple-plan test-method exception of your severity rule covers it, and pair it with one non-blocking MAJOR finding line (graded `Medium:`) that carries `regraded_of`.

Also add to the bullet of section 4 that starts "The reviewer is read-only and runs no commands" (line 98, the one that describes the reviewer's brief; finding 2) one sentence: the brief carries one line, "Simple plan: yes" or "Simple plan: no", written by the coordinator only from the output of `REM complexity --package <dir>`. Add the same line to the final-review bullet (the line that starts "**The final review**"), written the same way.

## T-R6 remediation.md section 2, open owner decision paragraph (after the fix-cycles paragraph that holds the owner's quoted stop)

**Open owner decision (issue 1454, rule 3).** Issue 1454 asks that the same class of blocker in two consecutive rounds hand the plan to implementation with the open items listed. That would replace the stop quoted above. Until the owner answers, the stop stays as written: row R0 escalates and `mark --review-fail` writes `review_verdict: FAIL`. The handoff is a separate option, switched off and not built. If built, it would fire only at the routing of review 3: a repeat at review 4 goes to row R1 and still writes FAIL, and issue 1444 ended on R1 with `fix_cycles: 3`. Its trigger would stay the same plan citation and the same defect, not a looser class. Its `open_items` key would turn "The ten remediation fields are additive" in `return-contract.md` into eleven.

Constraint on this paragraph: no sentence of it may pair "same block" or "same blocker" with "by hand", "applied by the run" or "separately from `route`" (pins at `tests/skills/test_workflow_remediation.py:3637-3644`); the existing sentence quoting the owner ("keep the stop in place if it runs into the same block or twice") stays in section 2.

## T-R7 After merge section: template comment, gate body shape, final archive review

Content for `refs/00_mdtm_template_simple_task.md` line 32 (the comment line "Keep outputs and acceptance criteria inside each Task; ..."): keep the existing sentence and add one exception: one optional last section `## After merge`, after the last task, of plain `- ` bullets; each bullet has the shape `- Task <N>: <criterion>; why after merge: <reason>; runs: <role>; check: <command or observation>; expected: <result>`; the section holds only criteria whose check needs the merged default branch, a state a deployed or remote service gets only from this merge, or time elapsed after merge (a missing credential is not a reason); no `REQ-` or `LC-` id and no checkbox or numbered line in it; a mixed criterion keeps its locally testable part under its task, and each task keeps at least one local `Acceptance criteria:` bullet; `/sc:implement` never runs the section.

Content for `refs/quality-gates.md` line 18 (the "Body = ..." sentence): add ", and an optional last `## After merge` of plain bullets". No gate rule (lines 28, 30, 33) changes.

Content for `sc-implement-protocol/refs/managed-workspace.md` near line 55 (the final archive review): one sentence telling the full-plan final reviewer to skip a `## After merge` section: its bullets are checks that cannot run before merge and are not task acceptance criteria.
