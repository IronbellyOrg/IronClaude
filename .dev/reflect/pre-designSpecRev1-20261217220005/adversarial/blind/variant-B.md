card:
  reviewer: 2
  persona: qa
  model_requested: haiku
  reviewer_model_self_report: "OpenAI GPT (exact model identifier unavailable)"
  summary: |
    Of the 30 unmatched inferred rows, 28 are delivered by named tasks, one is a real gap (INF-049) and one is a label-only gap (INF-096).
    Two acceptance checks need correction (Task 2 torn-tail wording, Task 17 repair exits).
    Seven further spec details have no coverage row but are delivered by the plan (counted, not listed).
  gaps:
    - id: C13
      requirement: INF-049
      status: gap
      task: "20, 25"
      grade: "Blocking (Missing)"
      claim: "The spec says the coordinator then sends any Dispatch reply the worker waits for, and the human answer never waits for Decide, scoring or the mirror copy. Task 20 builds the recording command and forbids Orca calls in it, but no task supplies the coordinator-side step that sends the waiting reply after recording; Task 25 lists the five held contract edits without this sequence."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:173"
      evidence: "source.md:173 'The coordinator then sends any Dispatch reply the worker waits for; the human answer never waits for Decide, scoring or the mirror copy'. Task 20 (plan:287, 294) prohibits Orca calls in the command."
      fix: "Add coordinator caller instructions to Task 20's documentation work: after successful local recording, send the waiting Dispatch reply through the existing authorized route, without waiting for Decide, scoring or mirroring; keep Orca calls outside the ledger command; add a check that the recording command completes while Decide and mirroring are unavailable."
    - id: C25
      requirement: INF-096
      status: gap
      task: "10, 14, 20, 21, 23, 26"
      grade: Note
      claim: "Source section 14 says every plan task that follows from it carries the finding id in its text. Several affected tasks omit their finding labels (for example Task 23 has its dependency but not N-2, Task 26 has its read list but not N-3). Form only."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:328"
      evidence: "'Every plan task that follows from it carries the finding id in its text.' Revision precedence is at plan:19; Task 23 dependency at plan:329; Task 26 read list at plan:371."
      fix: "Append the finding labels N-1 (Tasks 10, 14, 20, 21), N-2 (Task 23) and N-3 (Task 26); no behaviour change."
    - id: C-delivered
      status: delivered
      note: "28 rows INF-001, 002, 003, 007, 010, 012, 013, 016, 022, 024, 041, 043, 056, 058, 070, 072, 077, 079, 080, 081, 086, 094, 095, 107, 117, 124, 125, 131 judged delivered, each with a task list and a quoted plan line (for example INF-117 at plan:23, INF-124 at plan:20, INF-107 at plan:24, INF-079 at plan:20, INF-041 at plan:182)."
  acceptance_issues:
    - id: A01
      requirement: "a torn final fragment"
      status: gap
      task: 2
      grade: "Blocking (Decision)"
      claim: "Task 2's acceptance requires 'a torn first, interior and final line each produce the torn_tail flag', but the task body and the spec restrict automatic torn-tail handling to a final fragment without LF; the requirements distinguish malformed terminated interior lines from a trailing fragment. Flagging interior corruption as torn_tail would let the damaged-source check stop failing without operator repair, so a correct implementation cannot satisfy the check as written."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48"
      evidence: "plan:48 'a torn first, interior and final line each produce the `torn_tail` flag with the right byte offset'; plan:43 and source.md:204 restrict the handling to a final fragment; merged-requirements.md:404 and :408 distinguish malformed terminated interior lines from a trailing fragment without LF."
      fix: "Replace the clause with two cases: a final fragment without LF is followed by LF and a `torn_tail` flag at its original offset; malformed terminated first or interior lines stay unacknowledged reader problems and make the outstanding command fail until operator repair; a one-line file's first fragment counts as a tail only when it is also final."
    - id: A02
      requirement: "checks exit 0, 2 and 3"
      status: gap
      task: 17
      grade: "Blocking (Decision)"
      claim: "Revision 1 requires the repair acceptance to check exits 0, 2 and 3; Task 17 says the command 'runs and exits 0, 2 or 3' with no separate cases, so one observed allowed exit passes."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:251"
      evidence: "source.md:333 'checks exit 0, 2 and 3'; plan:251 '`superclaude asks repair <source> <dir>` runs and exits 0, 2 or 3'."
      fix: "Replace with three isolated command tests: a damaged source repairs with exit 0; an explicitly refused input returns exit 2 without mutation; an injected lock or filesystem failure returns exit 3 without acknowledging success; verify source and evidence-copy bytes."
  omitted_spans_note: "Seven spec details with no coverage row are delivered: ValueError on a missing part (Task 1, plan:36), the three time-to-answer reason values (Task 7), no top-level coord_watch import (Task 5, plan:89), no Orca write (Task 26), state_write_failed after printing (Task 19), skip-and-count of newer-version lines (Tasks 1, 3, 18, 19), policy.py range (Task 3). Coverage-record notes only."
  checked: "Brief; whole plan and whole spec; coverage matrix and quotes; the earlier review; requirements for storage, authority, presentation and consumer rules; all 26 acceptance sections; package gates in Tasks 4, 8, 14, 17, 21, 25, 26; every Depends-on points backward. Nothing run."
  confidence: 0.9
