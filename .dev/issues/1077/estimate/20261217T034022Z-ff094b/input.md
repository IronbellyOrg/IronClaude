# [FEATURE] Watcher: run an unattended implement at level none (option b2 of issue 772)

## Issue body

## What was tried
Nothing is built. Issue 772 (the stage flow of the issue watcher, pull request 1059) asked whether the Implement stage should answer "should a build step exist" at pipeline level none. The owner chose option b2 on 2026-12-02: add a build at level none. The `--unattended` mode of `/sc:implement` itself is issue 733 (open, owner decision O5 approved), so this issue covers only the watcher side. Today the watcher ends an Implement claim at Pipeline None or empty with the closed reason `implement_level_none` (`docs/designs/issue-watcher-status-pipelines.md`, section 14.3), because no unattended implement worker exists.

## Relevant files and links
- Parent issue: 733 (Unattended mode for /sc:implement). This issue is a sub-issue of it and waits for its mode.
- Decision: owner message of 2026-12-02 on issue 772's question (b), option b2; design in `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` section 10 (pull request 1059, open).
- Watcher design: `docs/designs/issue-watcher-status-pipelines.md` section 14.3 (`implement_level_none`) and section 14.7 (no tasklist).
- Worker contract: `src/superclaude/core/WORKER-CONTRACT.md`.
- Related: issue 891 (Implement status), issue 1057 (Ready status, pull request 1066).

## Done when
The watcher no longer ends an Implement claim at level none with `implement_level_none` when a tasklist exists; it starts a level none worker that runs `/sc:implement --unattended` (the mode built in issue 733) to completion without a commit or push. With no tasklist the claim still ends as before (design section 14.7). Tests pin the new level none path, the unchanged no-tasklist path and the unchanged behavior at the other levels. The design of issue 772 records this issue as the home of option b2.

## Pick-up note
Do not build the `--unattended` mode here: that is issue 733. One conflict to settle first: issue 733 refuses to build without a passing review-panel verdict (`--plan-review`, rule UI-26, no waiver flag), and a level none claim has none today. Decide whether the watcher requires a verdict before it starts the worker, or whether 733's rule changes; do not weaken UI-26 inside this issue. Do not widen the watcher's levels. Base branch `integration`; the pull request goes through `/sc:pr-submit --monitor 3`.

## Comments

### Comment 1

### Relevancy scan 2026-12-16

Still open work, but the blocker has cleared.

- Issue #733 is closed and `/sc:implement --unattended` merged in #1365 (2026-12-14). The issue text says this waits on 733; it no longer does.
- #1371 now makes the unattended `write` refuse a finished run without plan-review proof or the waiver. The conflict named in the pick-up note (a level none claim has no review verdict) therefore applies in full and still needs a decision.
- On `integration`, `cycle.py` `_status_gate` still ends an Implement item at Pipeline None or empty with `implement_level_none`, and `docs/designs/issue-watcher-status-pipelines.md` section 14.3 still says no unattended implement exists (now stale).

Not verified: whether the worker brief for `/sc:implement` has been drafted anywhere.

---
_Posted by Claude Code for @ironbelly at their request: a read-only relevancy scan of this issue against merged pull requests and closed issues in IronClaude and Coder (2026-12-16). Claims were checked against the linked items; items marked "Not verified" were not._

<!-- sc:relevancy-scan:20261216 -->

## Merged pull requests

- #1378 | Raise the review-loop cap | 2026-12-15T01:46:03Z | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/refs/unattended.md, src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
- #1371 | Require plan-review proof for a finished unattended run | 2026-12-14T23:16:14Z | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/refs/unattended.md, src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
- #1365 | Unattended mode for /sc:implement | 2026-12-14T21:27:51Z | none
- #1177 | Stop sends and advances for a closed, reassigned or edited issue | 2026-12-03T23:28:56Z | docs/designs/issue-watcher-status-pipelines.md, src/superclaude/core/WORKER-CONTRACT.md
- #1130 | Stage-claim check and corrected relaunch rule | 2026-12-03T13:01:10Z | docs/designs/issue-watcher-status-pipelines.md, src/superclaude/core/WORKER-CONTRACT.md

## Commits

- 4603c338c | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/SKILL.md, src/superclaude/skills/sc-implement-protocol/refs/unattended.md, src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
- c575feec4 | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/refs/unattended.md, src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
- ab6c39131 | src/superclaude/skills/sc-implement-protocol/refs/unattended.md, src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
- b0b97a288 | docs/designs/issue-watcher-status-pipelines.md
- c3d3638d3 | docs/designs/issue-watcher-status-pipelines.md, src/superclaude/core/WORKER-CONTRACT.md
- 9fc98a9af | docs/designs/issue-watcher-status-pipelines.md, src/superclaude/core/WORKER-CONTRACT.md
- 86d3cfa21 | docs/designs/issue-watcher-status-pipelines.md, src/superclaude/core/WORKER-CONTRACT.md
