# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

- Observed session OS is Linux 6.8.0-151-generic (session environment context).
- High priority and high severity: other work is blocked by missing owner decisions, despite a partial workaround (priority rules `~/.claude/skills/sc-issue-protocol/refs/create.md:75-82`; description cases).
- Worker-run identity and WC-14 turn-end rules (`src/superclaude/core/WORKER-CONTRACT.md:11,70`).
- Inbox handling, sweep ordering, S3/S4/S5 and answer acknowledgement (`src/superclaude/core/WORKER-CONTRACT.md:106-144`).
- Sweep reads Orca lists, worker-show, contracts and transcript tails, and classifies blocked contracts and agent-wait (`src/superclaude/cli/sweep/probes.py:763-783,819-867,1114-1123`; `src/superclaude/cli/sweep/classify.py:168-186,231`).
- Issue worktree launch uses agent launch; supervised starts have an adoption reservation and uncertain outcome handling (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:48-61`; `src/superclaude/core/WORKER-CONTRACT.md:303-304`).
- #950 issue draft describes a worker-scoped Stop hook and fail-open identity safeguards; owner grant names a cap-reached probe (`.dev/issues/950/issue-body.md:15-32`; `.dev/issues/950/owner-grant.md:2`).
- The requested #950 worker-design directory was unavailable; only the issue draft and owner grant were inspected (Glob of `.dev/issues/950/worker-design/`).
- Codegraph fresh at 2026-12-01T05:38:18Z, graph:unlisted; Auggie unavailable and no live test run (codegraph status; available tool list).
- Additional related issues #781, #757, #791 and #800 and their relationship (scout.md:51-61).
- Repo and base plus ordered workflow and regression gate were specified by the drafting brief.
- Assumption: the brainstorm will select and document a measurable delivery time limit before implementation; no design is preselected here.
- Assumption: the brainstorm specifies the delivery time bound and test setup; live paid runs require the appropriate authorization and resources.

## Contradictions

- None
