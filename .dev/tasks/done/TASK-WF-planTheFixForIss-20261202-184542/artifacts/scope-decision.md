# Scope decision record for issue 1094 (Task 1)

Source: `./source.md`. This record fixes the option, the meaning of "own project" and the clause list that Tasks 3 to 7 reuse.

## The three options

| Option | What changes | Effort | Weakness |
|---|---|---|---|
| A. Wording only | Add a project-scope rule to `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/core/HOW-WE-WORK.md`, pinned by tests | about 8 hours (the issue's estimate) | A coordinator that ignores the wording still sees foreign rows; nothing enforces it |
| B. Wording plus a project filter in the sweep CLI | A also changes `src/superclaude/cli/sweep/probes.py` (`_worktree_paths`, `collect`) and `tests/sweep/test_readonly.py` | clearly more than 16 hours, another subsystem, needs two-project fixtures | `/sc:sweep` is a different subsystem from the instructions this issue covers; the summary says to reassess effort and scope rather than expand silently |
| C. Wording plus a recorded Coder launch-prompt requirement | A, plus a note of what the Coder-owned standing prompt must say (Task 7) | A plus a small note | The Coder change is made elsewhere and is not verified here |

**Chosen: C** (which includes A). The sweep CLI isolation of B is named as a separate follow-up and is **an owner decision**, not made here: no file under `src/superclaude/cli/` changes in this work.

Why the CLI stays out: `src/superclaude/cli/sweep/probes.py` builds its path list in `_worktree_paths` from the checkout root plus every canonical path that the host-wide `orca worktree ps --json` call returns (called from `collect`), then reads those worktrees and their transcripts. Run-specific `worker-list` reads are scoped, but filesystem discovery is not, so the sweep is not limited to the checkout it is given. Because that is true, the contract wording must also tell a coordinator to ignore other-project rows in a `/sc:sweep` report.

## Corrections from the accuracy check (followed, not the issue text)

- The sweep CLI is **not** checkout-scoped (above). Nothing written for this issue calls it checkout-scoped or says `--root` filters by project.
- Pull request 1087 (command frontmatter fix) is unrelated to project scope and is cited nowhere.

## "Own project" per listing

Provisional until Task 2 records the live fields in `./artifacts/live-listing-fields.md`; Task 3 uses what Task 2 settles.

- Inbox messages: the Run the coordinator is bound to. A message is kept only when its `run_id` equals the output of `orca orchestration run-current`.
- Terminals, worktrees and prompt-wait rows (`orca terminal list`, `orca worktree ps`, `orca worktree ps --agent-wait`): the project's own worktree folder (primary), with the repo id only as a second check. A row whose project cannot be established is treated as foreign.
- `orca orchestration worker-list`: always with `--run <the bound Run>`.
- A `/sc:sweep` report: its rows are filtered the same way; rows of another project are ignored.

## Clause list (single source for Tasks 3 to 7)

One clause per line. Task 3 writes each in MUST wording; Tasks 5 and 6 pin each.

- own-project-only: a coordinator reads only its own project's sessions.
- inbox-own-run: it keeps only inbox messages whose `run_id` equals the Run it is bound to and never reads, relays or acts on any other message.
- listings-own-project: it keeps only terminal, worktree and prompt-wait rows of its own project (worktree folder, repo id as second check) and a row whose project cannot be established is treated as foreign.
- filter-before-read: it filters before any screen, transcript or worker read and before any relay.
- sweep-report-filtered: the `/sc:sweep` report is filtered the same way, because its discovery is host-wide.
- title-not-identity: a title match such as `issue-` never establishes a project.
- foreign-ignored: a foreign session is ignored and never monitored, relayed for, resumed or started.
- wc18-only-exception: the only exception is the read-only peer question of WC-18.
- no-foreign-relay: a foreign worker's question is never relayed as the coordinator's own project's.

## Open for the owner

Whether to add project isolation to the sweep CLI (option B) as its own issue. Not decided here.
