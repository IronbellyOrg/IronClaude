# Wave 7: Merge gate

Scaffolding: this file is a placeholder. The wave body was moved out of issue 716: its first version is owned by issue 1158 and its full design by issue 1159.

Purpose: prepare and check the gate and show its output; on the owner's own pull requests (author ironbelly) the coordinator may merge under standing order O5 once CI is green, every Medium-or-higher reviewer finding is fixed and the review rule is met (every pull request into the development or release branch has needed one approving review, or the owner's admin bypass, since 2026-12-08, and into the staging branch from when its ruleset is applied; the roles are in `.github/branch-roles.conf`; the owner is the author of their own pull request and cannot approve it; see `docs/developer-guide/branch-protection.md`), and on every other pull request it waits for the person's typed go; it holds no other standing permission to merge.
Commands: `superclaude coordinator merge` (SPEC FR-26 and SEC-01; verb not built yet, marked as such). The read-only gate command once planned here was dropped with issue 797.
Template: none
Ends when: the gate output has been shown, with the pull request's `reviewDecision` and `mergeStateStatus`, and either the owner's own pull request meets the conditions of standing order O5 and the review rule above, or the person's typed go for that one pull request is recorded; any other pull request is never merged without that go. The message that waits for the go ends with one line that starts exactly `DECISION NEEDED:` followed by the question.
