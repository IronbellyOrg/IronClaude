# Design: `/sc:iteration-clickup` command and `sc-iteration-clickup-protocol` skill

**Issue:** IronbellyOrg/IronClaude #1360.
**Source of truth:** `src/superclaude/skills/sc-iteration-clickup-protocol/` and `src/superclaude/commands/iteration-clickup.md`, copied to `.claude/` by `make sync-dev`.

## Purpose

The skill takes the iteration information from the planning skill (`/sc:iteration-plan`) and makes ClickUp items out of it: one feature item per feature, and under it one task item per person and feature, each with one assignee and the iteration's due date. It also reviews the previous iteration's items and settles them as the approver says. People used to do this by hand with throwaway scripts.

## The flow

One driver script (`iterclick.py`) with one verb per step; the session runs the verbs and writes the item text.

| Step | Verb | What happens |
|---|---|---|
| S0 | `intake` | Checks the team file, the token, the plan files, the list and the previous iteration; makes the run folder. |
| S1 | `read` | Reads the ClickUp list and the GitHub issues. Reads only. |
| S2 | `derive` | Works out the wanted items (a wanted item already in ClickUp is never made again), the review of the previous iteration and the hand-made tasks. |
| S3 | `texts` | The session fills a text file (what and why, and the acceptance lines of a task); the driver checks it. |
| S4 | `preview` | Writes `preview.md` and a plan code, then waits for the approver. |
| S5 | `apply` | Only on the approver's exact line: creates the items, reads each back, settles old items as approved. `--dry-run` lists the writes and sends none. |

`--resume <run id>` says which steps ended and which verb is next. The planning skill's close calls `--plan-run <run dir> --iteration <id>`.

## Decisions

- **Small on purpose.** One driver and seven small library modules. Tests: one per behaviour. The first version was ten times bigger and created nothing.
- **Approval is one exact line**: `approved <plan code> <words>`, where a word is `create`, `settle` or one hand-made action id. Any change to the preview changes the code, so an old approval goes stale. Only the team file's approver may give it.
- **No duplicates.** The driver writes a plain record line before and after each create. A lost answer is looked for by name in the list; if it is not there, nothing is sent again unless a person says `--resend`.
- **Every write is read back.** A task that does not read back as planned is listed as a finding; the run is then `partial`, never a success.
- **Old items.** A story's outcome comes from fixed rules over GitHub state and the two plans (done, cancelled, moved or duplicate, rolled over to the same or to another person, dropped, newly planned). A story the rules cannot settle is listed and its old item is left open. An old item is closed with a comment first, or only commented when already closed. Reassigning an old item is not offered.
- **Never deletes, never touches time.** The client sends only GET, POST and PUT, and refuses any time-entry path. Hand-made tasks are listed; one is changed only when its action id is in the approval line.
- **No shared state.** Each run keeps everything in its own folder under the team file's `state_root`. The previous iteration is a handoff folder given with `--previous`, or the newest earlier run whose apply ended.

## Not built

- Changing the assignee of an old item.
- A ruling file for stories the rules cannot settle: fix the issue on GitHub and run `read` again.
