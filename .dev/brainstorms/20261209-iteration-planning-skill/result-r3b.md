Status: complete

# Result, revision 3e (called "r3b" in the request): owner decisions applied to the planning design

Written 10 December 2026, 4:32 PM Central. Design only: nothing built, committed, pushed, or written to GitHub or ClickUp. The planning design is `design-spec.md` (now 1,165 lines) in `.dev/brainstorms/20261209-iteration-planning-skill/`. The edit log is `review-r3/revise-log.md` (section "3e"); the brief for the edit is `review-r3/revise-brief-3e.md`.

| Status | Result |
|---|---|
| DONE | Clay's decisions on `result-r3.md` are applied: keep the `features` list, keep the largest-task rule with the default off, apply the two small follow-ups and the ClickUp status line, and point the last step and open question 21 at the nested ClickUp skill. |
| DONE | The name-set check prints PASS (46 config fields, HND up to 17, 25 templates, "epic" only on allowed lines, no dashes). |
| NEXT | The two things below need your yes or no. The nested ClickUp skill itself is being designed in `.dev/brainstorms/20261210-iteration-clickup-skill/`. |

## What changed

- **Task id uniqueness (follow-up M-1):** the config check now refuses two different (feature id, person id) pairs that join to the same task id (for example feature `a-b` with person `c`, and feature `a` with person `b-c`). The config test list has that case and a passing case beside it.
- **The word "epic" in handoff checks (follow-up M-2):** the check now looks only at file kinds, folder names and level labels the skill writes from its own templates. An issue title or a theme name that happens to contain the word no longer fails a valid plan.
- **ClickUp status (follow-up M-4):** section 11.3 says a task's status starts at to do and moves to done when every linked issue is closed or carried over with a note. That later update is a write by the nested skill's rollover step, never by the planning skill.
- **The nested ClickUp skill (answer to question 1):** a new config field `clickup_skill` (default `iteration-clickup`; the value `none` means call nothing; any other value must be a lowercase skill name). The planning skill's last step (wave 13) calls the skill that field names, passing the run folder and the iteration id, and reads back only that skill's own report file (status and path). No skill name is written into the planning skill's steps.
- **The skip path:** if the field is `none`, or the skill is not installed, or the call fails, the planning run is still complete and valid. The record gets one line "ClickUp: not called (reason)" and a person can run `/sc:iteration-clickup` later.
- **ClickUp stays a non-goal of the planning skill:** it still writes nothing to ClickUp. The nested skill is the only writer and has its own approval lines and receipt (decision D20, sections 1, 11.3 and 19 say so). Open question 21 and decision 12 are now answered: yes, as a separate skill, not part of build increments I-1 to I-3 of the planning skill except the parameter, the wave 13 call and the skip path (in I-3).
- **Not changed:** the `features` list (your answer to question 2) and the largest-task rule with the default off (question 3) were already in the design, so no text changed for them. The ten release write kinds and their safety design are untouched.

## Two things the edit changed that you should confirm

1. **The planning skill's tool list now includes `Skill`.** Before, the list was `Read, Write, Edit, Bash, Task` with `Task` only for the worker agent. Without `Skill` the skill could not call another skill at all. The design limits its use to the one wave 13 call named by `clickup_skill`, but the tool list itself is coarse (it allows invoking any skill; the limit is in the skill's own rule and a test).
   - Yes: the tool list stays as written, with a test that fails if any other call to `Skill` appears.
   - No: the call has to be a printed command for the person to run, not an automatic call.
   - **Recommendation:** yes.
2. **A ClickUp wait makes the planning outcome `partial`.** The planning skill's result block has exactly nine keys (fixed by the requirements, rule R15, and a test) and no `artifacts` key, so I did not add one. The called skill's status and report path go into one line of the run record, and a wait at the nested skill's preview approval is shown as one `escalations` entry "ClickUp preview waits for the owner". By the existing rule a non-empty `escalations` makes the outcome `partial`, so a run that stops at that wait ends `partial`, not `succeeded`.
   - Yes: accept `partial` while the owner has not yet approved the ClickUp preview.
   - No: add a tenth key to the result block (a change to the requirements and the return contract test).
   - **Recommendation:** yes, accept `partial`.

## Notes

- Follow-up M-3 (where a merged tiny task's stories are listed) is still open; the default is off, so no run meets it.
- No new review has judged these 3e edits (they are follow-up fixes and one call to another skill). If you want one, a fresh review of the changed passages (sections 5, 6, 11.3, 12, 17 and line 3) is small.
