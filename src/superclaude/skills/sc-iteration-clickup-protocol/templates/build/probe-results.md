# Probe results for run {{PROBE_RUN}}

This file is filled only by the write half of the C-0 probe. It reports what the probe recorded. Nothing here changes ClickUp.

## What the probe recorded

{{FACTS}}

## The scratch task

Id: {{TASK_ID}}
Link: {{TASK_LINK}}
List: {{LIST_NAME}} ({{LIST_ID}})

## What deleting it removes

The one scratch task and any time logged on it for the probe. Nothing else is deleted, now or later.
No read shows a subtask that another person made private. That is why the scratch list must be one only you can open.

<!-- approval-lines -->
When you have read the results above and want the scratch task removed, send this line exactly:

{{CODE_LINES}}
  Deletes the one scratch task {{TASK_ID}} ({{TASK_LINK}}) in list {{LIST_NAME}} ({{LIST_ID}}), with any time logged on it for the probe; nothing else is deleted, now or later.
  It is deleted only if, read just before, it has no subtask, open, closed or archived, sits in no other list, and still has the name and the Sync reference line the probe gave it, and only once a recorded C-0 read has shown that this read lists closed and archived subtasks; otherwise nothing is sent and you remove it by hand.
  A subtask that another person made private cannot be seen by any read; that is why the scratch list must be one only you can open.
No answer: the scratch task stays as it is, closed.
<!-- /approval-lines -->
