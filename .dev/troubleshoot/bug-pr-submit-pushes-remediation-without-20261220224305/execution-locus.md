# Execution locus card

Derived 2026-12-20T22:43:05Z for this invocation (not carried over).

- PRINT-SITE: GitHub issue 1153 and `.dev/issues/1153/issue-summary.md`. There is no runtime log: the symptom is a described unsafe push path, not a captured failing line.
- RUN-SITE: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338` (the Wave 6 pre-push head guard step, in prose) @ the agent session that follows the protocol at monitor level 3. The push itself is `git push origin <target_sha>:<HEAD_BRANCH>` run from that session's checkout (or from `$WT` under `--worktree`).
- SAME-ENV: yes (one process: the agent session reading and following the protocol; the tests run in the same local shell).
- OBSERVE-VIA: same-shell (the source reads and the local test driver; no live pull request is read or pushed to, because this worker takes no outward action).

Only one arm is named, so there is no passing-arm control to prove.
