# Containers do not run on this workspace: code only

Measured on 2026-12-27 on this workspace: `docker build` and `docker run` fail with `function not implemented` (overlay mount, remount of `/`), with and without BuildKit; mount namespaces are refused, also with sudo.

Coordinator, message msg_848524465c5b, word for word: "code-only: build and unit test tasks 1 to 6 with the confined container command as approved; do not use the nobody user instead. Tasks 7 to 11 wait for a machine where containers run, which I raise with the owner. Open the part's pull request for tasks 1 to 6 and say what is not run. This is a /sc:decide pick (20261227T111121Z-1670-sandbox), not an owner ruling. The task is still yours."

What this means for the ledger: no owner ruling exists, so no `Ruling:` line is written and no task is marked complete while one of its criteria is unmet. Not run anywhere: the image build, the real-container test of Task 1, any `check-env` of a real case, any check pack, the judge trial.
