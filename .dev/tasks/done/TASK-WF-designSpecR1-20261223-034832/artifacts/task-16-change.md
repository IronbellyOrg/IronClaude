# Coordinator-approved change to Task 16 (2026-12-23, question q-189a1a)

Answer, quoted: "skip releases, with a narrow rule. The check is skipped only when the pull request comes from this same repository (not from a fork) AND its head branch is itself a protected branch named in .github/branch-roles.conf (integration, staging or master), which also covers the merge-back of master into integration. Every other pull request is checked, also a fix branch that goes straight into master or staging. The skip prints one line saying why, and the job then ends green, so it can be made a required check later. The pre-push check follows the same idea: it looks only at commits that are on none of the protected remote branches. Tests: a release pull request, a merge-back, a feature branch into integration, a fix branch into master, and a fork whose branch is called integration (checked, not skipped). Record it as a coordinator-approved change to Task 16."

Addition, quoted: "skip the step, not the job, because a skipped job makes the Test Summary job fail. If the workflow names the branches instead of reading branch-roles.conf, add it to the branch-renaming steps in docs/developer-guide/branch-protection.md."

Applied after Task 16's own completion and after Task 17, outside any task window, with its own review.
