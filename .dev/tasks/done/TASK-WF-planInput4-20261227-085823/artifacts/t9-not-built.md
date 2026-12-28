# Task 9: what this build does not do

The sender is built and off. Two things are not done, and each needs the owner's go in chat:

1. **Switching it on.** No machine has `SUPERCLAUDE_UNSTICK_SEND` set by this work, and nothing was installed. Why: the plan leaves the switch to the owner.
2. **The supervised live run on a real hung session.** The runbook entry is text and its results row reads "Not run". Why: it needs the merged job on the cron tick and the owner present.

The pull request therefore refers to issue 1264 and does not close it.

Reach, for the coordinator, in one sentence: the job can act only on a session with exactly one recorded terminal whose log the sweep read completely, and in the report read on the build machine no running worker row carried a session log (`t9-worker-logs.md`), so it would not have acted on a worker there.

Also open before any switch-on: a worker session resumed in another terminal pane can read as not replaced, and nothing excludes it.
