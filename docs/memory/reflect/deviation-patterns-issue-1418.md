# Reflect deviation patterns: issue-1418

## pre-issueSummary-20261226003905 (UC-1, issue 1418 branch naming plan, 2026-12-26)
- New pattern: a plan that adds a sentence to a file a test locks with a whole-file checksum, and also forbids changing any existing assertion, cannot pass its own check (`tests/skills/test_issue_protocol.py:2816-2840`). Grep the tests for a checksum of every file the plan edits and state the refresh as a written exception.
- New pattern: an edit list for `CLAUDE.md` that names line numbers without checking the locked section (starts at `CLAUDE.md:139`) and the byte limit (`tests/core/test_project_claude_md_absolute_rules.py:93`). Measure the room in bytes before writing the edit, and put that test in the task's check.
- New pattern: an acceptance check that excuses "files changed by Tasks X to Y" with a range one task short of the task that makes the last edit. List the task of every file in the pointer list before writing the range.
- New pattern: trimming a guide section to stay under a tested word limit drops a rule that no test covers. Count the words of the draft with every rule kept, then trim wording only.
- Process note: reviewer 1 (checks against today's files) found the three locked-file blockers; reviewer 2 (plan against the source) found the uncarried lint, formatting and diff-review row. Neither found the other's kind.

## pre-issueSummary-20261226013500 (UC-1, regenerated plan for issue 1418, 2026-12-26)
- Repeat of the "uncarried row" kind: a plan that says "follow-ups go into the pull request text, not a task" also dropped two statements the coordinator's decisions require in that text. Every decision that names the pull request text gets one Constraints sentence naming who writes it.
- New pattern: a new prose line in a skill that names a pull request command trips the line-keyed write-verb audit (`tests/skills/test_worker_contract.py:3282-3346`). A task that adds a line under `src/superclaude/skills`, `commands` or `agents` runs that test itself and words the line without command text.
- New pattern: a warning about branch names that runs on every pull request also runs on release pull requests, whose source is a protected branch. Exempt the role values of `.github/branch-roles.conf`.
- The five blockers of the first run did not return.
