# Instructions added at plan approval (2026-12-24)

The plan file is pinned and unchanged. These are explicit task instructions on top of it.

Coordinator message, verbatim:

> Coordinator (issue 1715): this is my answer to all three copies of your question (q-a4141c, q-24fac0, q-a1c9cb): the plan is approved, and you build it now with /sc:implement, no commit or push. Two additions. 1) In Task 1, repair the open medium point F1: apply the owner check before the first-run retry in dispatch.py as well, so a switched-off config of an organization this computer leaves out is never switched on, with a test. 2) In the setup guide say plainly that after the upgrade eligible IronbellyGroup projects start by themselves too, and that a listed approver without the maintain or admin role stops being an approver on that computer at once, so the roles are checked before the first upgrade. Merge origin/integration before the final test run. Tell me when the final review has passed.

Where each applies:

- Addition 1 belongs to Task 1.
- Addition 2 belongs to Task 8.
- "Merge origin/integration before the final test run": the launch guard refuses a merge. The branch had no commits of its own, so it was brought up to date with `git rebase origin/integration` (the guard's own suggested way) before Task 1: ac7e461bf to 27a0e944f. Check again before the final test run.
- Checked again right before the full test run: the branch was level with origin/integration. Three changes arrived after that run (merge of pull request 1729, research files and two research tests only); they were not brought in.
