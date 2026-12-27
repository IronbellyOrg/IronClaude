## Part 06: the crash recovery scan and its helper cannot be made to start a program by the scanned repository

## In plain words

Background: the crash recovery scan (`src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`) and the skill's git-state helper (`refs/investigators.md`) run version control commands inside a project that may not be trusted. A repository can carry settings that make git start a program. Part 04 (pull request 1912) closed six such ways one by one as the reviewers found them: content filters, lazy fetch, index writes, hooks, nested repositories, the signature checker. Nobody has shown that the list is complete. The owner chose to merge part 04 with that limit named (chat, 2026-12-26 03:29 UTC: "1912 fix and merge"); this part tracks the full hardening.
What each answer does: No answer needed. This is a work item, not a question.
Risks: until this part is done, a setting nobody has listed yet could still make the scan start a program of the scanned repository's choosing when a person runs crash recovery on an untrusted project.

## What is asked

1. One written list, with a source for each entry (the git documentation of the installed version), of every git setting and repository feature by which the commands the scan and the helper run can start a program or reach the network.
2. One shared, tested way to run git for both the scan and the helper (today the scan has its own guarded call and the helper's text lists its own flags), so a new protection is added in one place.
3. A decision, recorded with its reason, between two designs: keep neutralising settings one by one against the list of item 1, or run git with the repository's own configuration not trusted at all (for example reading only the files the answer needs). The cost of dropping the calls is already written down in `.dev/tasks/done/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/choice2-cost.md` of pull request 1912's branch.
4. A test per entry of the list that fails when the protection is removed.

## Acceptance

- The list of item 1 exists in the skill's folder and each entry names its test.
- The scan and the helper use the same guarded call; a test fails when either runs git without it.
- For each entry, a repository built in a temporary folder with that setting does not get its program started by the scan or by the helper's commands.
- The four fields the scan reports (changed files, unstaged changes, untracked files, last commit) are still reported for an ordinary repository, or each one that is no longer reported says "not checked" with the reason.

## Not in this part

Changes to what the scan reports beyond the four fields above; the other skills that run git.

## Constraints

Added by the worker from the coordinator's start message for part 06 (msg_d8f6be724198, 2026-12-26 09:18 UTC) and the worker brief; the text above is the issue comment, unchanged.

- This part tightens a guard. Every check must refuse at least everything the code refuses today. If a step would make a check refuse less, stop and report to the coordinator.
- Failing tests first for every behaviour.
- One plan, one pull request, with the body line "Refs IronbellyOrg/IronClaude#1779 (part 06)", no closing word, no new GitHub issue.
- Change only the source under `src/superclaude/skills/` and its tests and documentation. Nothing is installed, updated or checked with the doctor command by hand on this machine; nothing under `~/.claude/` is edited.
- Tests and probes use a temporary HOME and repositories built in temporary folders only; the scan and the helper's commands are never run against the real home folder or a real project.
- Installed primitives never tell an agent to read a `src/superclaude/...` path.
- Optional small documentation task, only if it fits this one pull request (otherwise it is named under Follow-ups): the Low finding of the GLM 5.4 review of part 05, that `src/superclaude/skills/ccsession-tag/README.md` line 738 and `docs/reference/model-aliases.md` line 186 are untrue for a retired model on a token count (since part 05 a "not found" answer parks a model only on a message request, not on a token count).

Source: review threads of pull request 1912 (Codex security reviews, rounds 2 to 6). Written by the coordinator session. No separate issue is opened: the parts of this issue are kept in this issue.

