# Task 10: three cases compared with GitHub

## The three cases and the rule that picked them

In the order of `seeded_order(cases, 1673)` over the last run's `cases.jsonl`: the first claim of the group "to be read" is 842; the first of the group "presumed good" is 599; the third is the first claim after those two with a non-empty `reopened_after` or `state_at_t` `closed`. No line in that order has either (0 matches), so the next claim in the order is taken: 1387. The one line of `cases.jsonl` with a non-empty `reopened_after`, issue 1392, is in the group "too young" and so is not in the order.

## The reads

Run by the coordinator (message `msg_e3cc69b34691`: "I ran your six reads for 842, 599 and 1387 (all exit 0)"), saved outside the repository in `/home/coder/.local/state/exp-reads/1673-task10/` (`issue-<N>.json`, `timeline-<N>.json`). Timelines held 10, 30 and 33 events. Round 1 ended 2026-12-27T05:30:59Z.

## Compared facts

| Case | Fact | Value in `cases.jsonl` / `prs.jsonl` | Value on GitHub | Result |
|---|---|---|---|---|
| 842 | `t` | 2026-11-25T16:45:48Z | `assigned` event 2026-11-25T16:45:48Z | agrees |
| 842 | `t_source` | assignment | the moment is an `assigned` event | agrees |
| 842 | `assignees_at_t` | ironbelly | ironbelly assigned at `t`, no `unassigned` event | agrees |
| 842 | `state_at_t` | open | no `closed` or `reopened` event at or before `t` (closed 2026-11-25T23:39:11Z) | agrees |
| 842 | `reopened_after` | empty | no `reopened` event | agrees |
| 842 | pull requests that cross-reference it | none in `prs.jsonl` | none in the timeline | agrees |
| 599 | `t` | 2026-11-26T11:56:39Z | `assigned` event 2026-11-26T11:56:39Z | agrees |
| 599 | `t_source` | assignment | the moment is an `assigned` event | agrees |
| 599 | `assignees_at_t` | clayphi | clayphi assigned at `t`, no `unassigned` event | agrees |
| 599 | `state_at_t` | open | no `closed` or `reopened` event at or before `t` (closed 2026-11-26T18:39:05Z) | agrees |
| 599 | `reopened_after` | empty | no `reopened` event | agrees |
| 599 | pull requests that cross-reference it | 889, 1181 | 889 (2026-11-26T15:53:51Z), 1181 (2026-12-03T23:28:33Z) | agrees |
| 1387 | `t` | 2026-12-15T05:36:47Z | `assigned` event 2026-12-15T05:36:47Z | agrees |
| 1387 | `t_source` | assignment | the moment is an `assigned` event | agrees |
| 1387 | `assignees_at_t` | clayphi | clayphi assigned at `t`, no `unassigned` event | agrees |
| 1387 | `state_at_t` | open | no `closed` or `reopened` event at or before `t` (closed 2026-12-17T21:45:00Z) | agrees |
| 1387 | `reopened_after` | empty | no `reopened` event | agrees |
| 1387 | pull requests that cross-reference it | 1390, 1401 | 1390 (2026-12-15T08:49:38Z), 1401 (2026-12-15T15:48:36Z) | agrees |

## Differences

### Explained by a later event

None.

### Slip of the hand read

None.

### Open

None.

All 18 compared facts agree. No text of an issue, pull request or comment is copied here.
