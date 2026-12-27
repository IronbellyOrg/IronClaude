# Plan input 3 for issue 1264: the sender for sessions proven hung in a model request

## In plain words

Background: the sweep (the read-only scan of all agent sessions, run every 5 minutes by the engine) already marks sessions stuck in a loop of unanswered model requests. This input asks for a plan that adds the missing part: a fixed-rule engine job that presses Escape and types one resume line into a session that is proven hung.
What each answer does: No answer needed. The owner's answers are quoted below.
Risks: an Escape into a healthy session destroys work in progress. The plan must make the proof rule strict and must keep the sender switched off until one supervised live run has passed.

## Owner's answers (the authority for this plan)

Owner, in chat, 2026-12-26 22:03 UTC, verbatim, as relayed by the coordinator in the task of 2026-12-26 22:08 UTC: "B1 - yes.  For all sessions, engine job".

The coordinator's three questions were: (1) may a fixed-rule program press Escape and type one resume line in a session proven hung; (2) for which sessions; (3) who sends. The coordinator reads the answers as: yes; all sessions (coordinator, worker and person-started sessions); the engine job sends. The coordinator's order, verbatim: "A session that is not proven hung is never touched; state the proof rule in the plan."

## What is built today (merged as commit 1724d02ba, pull request 1852)

- `src/superclaude/cli/sweep/probes.py`, class `_RequestRunTracker`: reads the current run of `api-request` records of each session log and of up to 20 helper logs per session.
- `src/superclaude/cli/sweep/classify.py`, `retry_of`: gives each row a retry state `none`, `hung` or `helper_hung`. A row is marked when the run has at least 2 requests (`REQUEST_RUN_MIN`), the first at least 900 s old (`REQUEST_RUN_AGE_S`), the newest at most 420 s old (`REQUEST_GAP_MAX_S`), and the row does not wait on a person, has no open ask and is not settled.
- `src/superclaude/cli/sweep/report.py`: the report section "Sessions in a request loop" with its limits (`REQUEST_LOOP_LIMITS`).
- `src/superclaude/cli/coord_watch/`: the change watcher wakes the Run's coordinator once for a mark confirmed on a second scan, for worker rows only.
- `tests/skills/api_retry_hang_harness.py` and `tests/skills/fixtures/api_retry_hang/`: a test program that runs a real Claude Code client against a scripted stand-in gateway, with kept captures.
- Not built: any sender, any contract change, any live run (acceptance criteria REQ-1264002, REQ-1264004, REQ-1264007 in `.dev/issues/1264/criteria.md`).

## Facts the plan must rest on

1. Claude Code 2.1.358 writes no retry record (`type: system`, `subtype: api_error`): 0 such records in 96 session logs changed in the 36 hours before 2026-12-26 22:10 UTC, against 47,607 `api-request` records in the same logs (counted with a read-only script). The detection therefore rests on `api-request` records only, and so must the proof.
2. The mark alone is not proof. In 30 days of logs (`.dev/tasks/done/TASK-WF-planInput2-20261225-073144/artifacts/false-mark-count-30d.txt`): 9 runs met the mark rule; 4 of them ended by a reply by themselves. Of the runs that lasted 1800 s or more, 3 of 3 ended in an error notice and none in a reply.
3. One Escape ended the busy state of a session stuck on a never-answered request; Escape wrote no log record; the old request text was put back into the input box, and the resume line typed afterwards was appended to it (`.dev/tasks/done/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md`, one run, one client version, scripted gateway). Whether clearing the input box first avoids that is not observed.
4. The engine tick has 5 s of room: 100 s (sweep) + 45 s (asks) + 60 s (watcher) + 30 s overhead = 235 s of 240 s (`src/superclaude/cli/engine/registry.py`, `validate`).
5. The only existing code that types into a terminal is `superclaude asks decide type-answer` (`src/superclaude/cli/asks/decide_commands.py` lines 745 and 759 on origin/integration: `orca terminal read --terminal <handle> --screen --json` and `orca terminal send --terminal <handle> --text <line> --enter`), allowed by `src/superclaude/cli/asks/policy.py`. Not verified: whether the installed Orca has a command that sends a bare Escape key. The plan must check this first and stop with a report if there is none.
6. Rules that forbid the sender today (origin/integration): `src/superclaude/core/WORKER-CONTRACT.md` line 202 (never interrupt, never type into a busy session), line 234 (the sweep never types or acquires a send verb), line 238 (never a busy or person-started session), line 160 (a person-started session is never messaged); `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (the coordinator never interrupts a worker). The S12 rule for a session idle at a prompt after an API error must stay as it is.
7. A helper (subagent) has no terminal of its own: an Escape goes to the parent session and stops its other running helpers.
8. The worktree of this plan is 230 commits behind origin/integration (2026-12-26). The first step of execution must bring the work branch up to date as the coordinator directs; the worker does not rebase.

## Required proof rule (state it in the plan, test every clause)

A session is proven hung only when every clause holds. Any clause that is false, unknown or unreadable means the session is not touched and nothing is typed.

1. Mark: the sweep row has retry state `hung` (the session's own log). A `helper_hung` row is never touched: it is reported only (fact 7).
2. Age: the run's first request is at least 1800 s old and its newest request at most 420 s old (fact 2). The existing mark thresholds stay unchanged.
3. Confirmed: the same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans.
4. Fresh log, immediately before acting: the session log is read again; it holds no `assistant` or `user` record after the run's first request, and the run is still the current one.
5. Fresh screen, immediately before acting: the terminal that the sweep pairs with the session is read again; the pairing is unchanged and the screen shows the client's busy status line (the text the hang test program already uses to decide). A screen that cannot be read or does not show it means not proven.
6. Protected states: the row does not wait on a person or a permission prompt, has no open ask, is not settled or replaced, has no declared wait or sleep, and no earlier attempt is recorded for this incident.
7. Uncertain delivery or evidence never counts as proof.

## Required behaviour of the sender

- A separate engine job with its own narrow command list (the reads of clause 4 and 5, one Escape, one fixed resume line). The sweep and the watcher stay read-only (REQ-1264005, REQ-1264006).
- It fits the tick: the plan must say where its seconds come from (fact 4) and keep `validate` passing.
- Per incident: record the attempt durably before sending; at most 2 Escapes and 1 resume line; an unknown send result counts as spent; at the cap, report once (through the sweep report and the existing wake), never retry.
- The resume line is fixed text that starts with `[coordinator`, never text copied from a log. For a person-started session the plan states the exact line and why the `[coordinator` prefix rule (contract line 207) still holds.
- The input box: a harness task observes, on the scripted gateway, whether clearing the input box before the resume line stops the old request text from being sent again; the sequence is fixed from that observation.
- Off by default behind one setting. Switching it on needs the supervised live run (REQ-1264007) and the owner's go in chat, recorded by the coordinator. The plan ends with the sender built, tested and off.
- Contract: change `WORKER-CONTRACT.md` and the coordinator skill in the same change, with a contract regression test that shows both cases: the narrow exception for a session proven hung, and the unchanged S12 rule for a session idle at a prompt (REQ-1264004). Edit under `src/superclaude/`, then `make sync-dev`; never stage `.claude/`.
- Docs: `docs/developer-guide/sweep-engine.md` and the engine runbook describe the job, the proof rule, the cap and the switch.

## Constraints

- No key is sent to any real session during the plan's execution, except to the throwaway session the hang test program starts itself.
- No `superclaude install` on this machine. Affected tests while building; the full test run once before the commit.
- Never merge, never force push, never rebase. The pull request refers to issue 1264; it closes it only if every acceptance criterion is delivered, which the live run prevents.
- The two adviser calls of the `/sc:implement` retry ladder use the sonnet alias (owner, same message, verbatim: "A6 -recomment sonnet"); line 1 of each advice file records the model.

## Out of scope

- Switching the sender on. The supervised live run itself.
- Acting on `helper_hung` rows.
- Changing the mark thresholds or the watcher's wake rule.

## Corrections from the first review (binding; where a line above disagrees, this section wins)

The first plan made from this input (package `TASK-WF-planInput3-20261226-221102`) failed its review with 16 blocking findings. The review report is `.dev/reflect/pre-issue1264-20261226221635/REPORT.md` (findings M-01 to M-21). The new plan replaces that plan. It must meet every rule below and must not repeat the defects listed at the end. Throughout: unknown, unreadable or missing always means the session is not touched.

### Blocking findings to fix

1. Row data (M-01). The plan lists every field the sweep row gains and where each value comes from: session id, path of the session's own log, the paired terminal, session kind (coordinator, worker or unknown), and "own log read completely". It defines "read completely" as: read without an error, and the part read either starts at the first byte or holds an `assistant` or `user` record before the run's first request. The published row today has none of these (`src/superclaude/cli/sweep/report.py` lines 1041 to 1069 and 1325 to 1344).
2. Checks between keys (M-02). Before every key after the first, the sender waits for the screen to settle and reads the session log again. A second Escape needs a positive busy status line. The resume line needs a positive empty idle prompt (reuse the existing check in `src/superclaude/cli/asks/decide_worker.py`, lines 222 to 245). "No status line found", a dialog, or anything else stops the step. One test per case.
3. A person's unsent text (M-03). The screen read before the first Escape must show that the input box holds no unsent text. Unsent or unknown text means nothing is sent. The harness task observes whether the terminal read reports unsent text while a session is busy; if it cannot be observed, the sender is not built and the task ends blocked.
4. The old request in the input box (M-04). Replaces the input-box bullet of "Required behaviour". After Escape the old request text is back in the input box (fact 3). The resume line is typed only into a box shown to be empty. The harness task finds a way, through the terminal program's own commands, to clear the box and to show it empty. If there is none, the sender is not built and the task ends blocked with a report. Typing without clearing is never allowed.
5. No continuation across ticks (M-05). The first Escape is sent only when the time left in this tick covers the whole sequence up to the resume line and its check. Every stop after the first Escape gets the final outcome "interrupted, not resumed" and is reported. On the next tick, an incident that has a recorded step and no final outcome is closed with that outcome and reported; nothing is sent for it.
6. State on quiet ticks (M-06). A tick with no candidate writes no output line and no attempt record; it does store the marks of this scan, because clause 3 of the proof rule needs them. The job never overwrites a damaged state file, sends nothing while one exists and names it in its output. Tested over two ticks.
7. Protected states (M-07). For each protected state of clause 6 (waits on a person, permission prompt, open ask, settled, replaced, declared wait or sleep) the plan names the published field that shows it and for which kinds of row that field exists. A state that has no source for a kind of row counts as unknown for that kind, so such rows are reported and not touched, unless the plan shows, with file and line, another clause of the proof rule that already excludes the state. One test case per state, and one for a run that is no longer the current one although no reply came.
8. Seconds (M-08). Replaces the "fits the tick" bullet. The plan counts every terminal call of the full sequence (reads, keys, the checks of rule 2, the report). The sender gets its own, shorter time limit per call through a parameter of the shared runner whose default leaves every other job unchanged. The tick budget of 240 s is not changed and `validate` must pass. If the counted calls cannot fit, the task ends blocked with the numbers; the budget is changed only on the owner's word.
9. Reporting (M-09). Replaces "report once (through the sweep report and the existing wake)" in "Required behaviour": the existing wake covers worker rows only, so it cannot report a coordinator or a person-started session. Every final outcome (resumed; interrupted, not resumed; limit reached; not sent, with the failed clause) is recorded by the sender. The sweep report shows it by reading that record, which sends nothing. The sender also sends one message per final outcome to the Run's coordinator through the existing coordinator message path, for every kind of session; when no coordinator Run is found the outcome stays in the report only. The plan states this route as a decision.
10. Contract tests (M-10). The acceptance check reads "every test file under `tests/` that reads `WORKER-CONTRACT.md`, directly or through a helper, passes"; no file count is quoted.
11. Helpers at work (M-11). New clause of the proof rule: no helper log of the session was written after the run's first request. Unknown means not touched. A test with a working helper under a stuck parent. This is a safe-side rule; what the client does in that case was not observed.
12. Reach (M-12). Only a session with exactly one recorded terminal can be acted on. The sweep marks a session "started by a person" only when it finds no terminal record, so such a session is reported and never typed into. The contract text, the documents and the report say so in plain words, session kind "unknown" is allowed, and the tests use rows the sweep really produces. This is the widest reading of the owner's "For all sessions" that the terminal records allow; the plan's report to the coordinator names this limit.
13. One sender per project (M-13). The job sends only when its checkout is the project's main checkout; a worktree checkout ends with sending off. Tested.
14. Same conversation (M-14). New part of clause 5: exactly one terminal record names the session, and no other session log of the same project folder was written after the run's first request (the existing typing command refuses in that case, `src/superclaude/cli/asks/decide_commands.py` lines 801 to 802). Otherwise nothing is sent.
15. Degraded sweep (M-15). Only a missing or unusable sweep output gives no candidate. A degraded output is used row by row: each row is judged by whether its own log was read completely. The documents say that a session the sweep did not read is not helped.
16. Proof of "resumed" (M-16). "Resumed" means: after the send, the session log holds a `user` record equal to the fixed resume line. Everything else is "interrupted, not resumed". The harness task tries the terminal program's forms of the Escape key and of the line (text and Enter in one command or in two) on the throwaway session and the sequence is fixed from what it observes.

### Defects the new plan must not repeat (Medium and Note findings)

- An incident whose fresh check failed goes behind the other candidates on the next tick (M-17).
- The new row fields go into neither `WATCH_CONSUMED_FIELDS` nor `QUIET_FINGERPRINT_FIELDS` of `src/superclaude/cli/sweep/contract.py` (M-18).
- The plan says how the screen lines of the terminal read become the input of the shared busy check and tests it with the kept screen pictures under `tests/asks/fixtures/decide_screen/` (M-19).
- One attempt per session until that session has had a real reply (an `assistant` record) after the attempt; the limit per incident of "Required behaviour" stays as well (M-20).
- Each task names the requirement ids it serves (REQ-1264002, REQ-1264004, REQ-1264005, REQ-1264006, REQ-1264007) (M-21).

## Revision 1

- Replaces package: TASK-WF-planInput4-20261226-231200 (archived under .dev/tasks/archive/TASK-WF-planInput4-20261226-231200/)
- Review report: .dev/reflect/pre-issue1264-20261226231901/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-planInput4-20261227-001722 (archived under .dev/tasks/archive/TASK-WF-planInput4-20261227-001722/)
- Review report: .dev/reflect/rereview-issue1264-d2/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-planInput4-20261227-003507 (archived under .dev/tasks/archive/TASK-WF-planInput4-20261227-003507/)
- Review report: .dev/reflect/pre-issue1264-budget290-20261227062849/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-planInput4-20261227-063116 (archived under .dev/tasks/archive/TASK-WF-planInput4-20261227-063116/)
- Review report: .dev/reflect/pre-issue1264-budget300-20261227063733/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-planInput4-20261227-063810 (archived under .dev/tasks/archive/TASK-WF-planInput4-20261227-063810/)
- Review report: .dev/reflect/coord-review-issue1264-helpers/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 6

- Replaces package: TASK-WF-planInput4-20261227-070116 (archived under .dev/tasks/archive/TASK-WF-planInput4-20261227-070116/)
- Review report: .dev/reflect/coord-review2-issue1264/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 7

- Replaces package: TASK-WF-planInput4-20261227-071225 (archived under .dev/tasks/archive/TASK-WF-planInput4-20261227-071225/)
- Review report: .dev/reflect/coord-review3-issue1264/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
