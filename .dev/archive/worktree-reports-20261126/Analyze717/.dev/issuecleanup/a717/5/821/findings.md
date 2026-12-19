# Findings: issue 821 (W13, size bound for the dispatch store, FU-11)

Checked 2026-11-24 against master f2894fc44 in `/home/coder/workspaces/worktrees/IronClaude/Analyze717`. Command run: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick` (report: `.dev/issuecleanup/a717/5/analyze/analyze-report.md`).

## Relevancy

The need is real in principle but not yet urgent. Nothing bounds the store on master:
- `src/superclaude/cli/issue_watch/record.py:34-37` lists the six entry states (`pending`, `launched`, `unknown`, `failed`, `abandoned`, `claimed`); `record.py:370-378` rewrites the whole `dispatch.json` on every save.
- The only function that removes an entry is `reset_entry` (`record.py:706-720`), and only for `abandoned` or `unknown`. A grep of `src/superclaude/cli/issue_watch` for a 1 MiB constant finds only the approvers-file cap (`cycle.py:78`, 1 MiB) and the audit-log rotation (`audit.py:108`, 5 MiB), neither of which touches the store.
- The runbook already records the item as not built: `docs/designs/issue-watcher-setup.md:678` ("FU-11 ... grow by about 2,200 a year at the day cap ... When the store is above 1 MiB"). The design lists the same trigger (`docs/designs/issue-watcher.md:870`).
- The trigger has not happened. 2,200 entries a year is the runbook's own figure (6 launches per day, per repo); the byte size of one entry is UNVERIFIED (no measurement found), so when a store would reach 1 MiB is UNVERIFIED. No store above 1 MiB was reported anywhere I read (issue 717 comments, issue 450 closure text as quoted in the 717 backlog review).
- No pull request builds it. The 717 backlog review (2026-11-24) lists PRs 447, 448, 485, 548, 707, 759 and none touches pruning.

## Value

- What it gives: keeps `dispatch.json` small, so each cycle's load, validate and atomic rewrite stays cheap on a store that otherwise only grows.
- What depends on it: nothing. It is a trigger-based follow-up; no other W or C item lists it as a prerequisite.
- Without it: the store grows by about 2,200 entries a year per repo at the day cap. The slowdown is a longer load and rewrite of one local file; no failure mode is documented. The cost of building it wrongly is higher than the cost of waiting (see Contradictions: a wrong prune allows a second launch).

## Contradictions

- Conflict with the at-most-once guarantee if "finished tombstones" is read loosely. An entry stays in the store after the issue is done, and that entry is what stops a second launch for the same issue (`record.py:668` shows `claimed` can only be reached from listed states; `record.py:545` shows `mark_pending` requires no entry or `failed`). Removing a `claimed`, `abandoned` or `failed` entry for an issue that is still open and still approved lets the next cycle start it again. The issue's own "Done when" says "without losing any entry that blocks a second launch", which is correct, but "What to build" ("bound finished tombstone entries") does not say which states are finished. Which states count as finished is not defined anywhere I read; UNVERIFIED.
- Conflict with the plan's counting rule. SPEC.md:235 (FR-33, `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`) counts pending, launched, claimed, woken, acked and unknown entries for the in-flight cap, "an unreadable file counts", and says "The poll closes a store entry from the per-issue phase". Master has no `max_in_flight` cap; its open-launch check is narrower (`dispatch.py:103` `_OPEN_STATES = ("pending", "launched", "unknown")`; `dispatch.py:223-238`). So what "still counts" will change when FR-33 lands; a prune rule written now could be wrong after it.
- The day cap reads entry times (`record.py:699-703`); `reset_entry` moves `consumed_at` into `consumed_log` before deleting (`record.py:717-720`). A prune that skips that step lowers the day count and lets a sixth-or-later launch through.
- The approval check is bound to the store's `created_at` (runbook `issue-watcher-setup.md:543`: a new store voids earlier approvals), so rebuilding the store is not a prune route.
- No conflict with a DECISIONS.md decision or a VERDICT.md: a grep of the plan folder for FU-11 finds only the technical reference rows (`techref/ISSUE-TO-WORK-PIPELINE-TECHNICAL-REFERENCE.md:944, 1965, 1990`), which say NOT BUILT and deferred. No conflict with WORKER-CONTRACT.md.

## Conflicts with other open issues

Checked with `gh issue list --state open` (IronbellyOrg/IronClaude).
- #717 (umbrella): parent; W13 is one of its boxes. Its 2026-11-24 backlog review says W13 needs "a measured size trigger".
- #716 (coordinator follow-ups, open): overlap. The coordinator items change what a store entry means and who closes it (FR-33 "poll closes a store entry"); a prune rule should wait for that definition. This is a soft "blocked by", not a hard one.
- #770 (watcher hands each claim to the coordinator, open): overlap. Per the reviewer's reading of its text it treats the `claimed` entries in `dispatch.json` as the list the coordinator adopts, so a prune must not drop `claimed` entries the coordinator still has to adopt (action (1) below covers it). #761 (gap list): not read in full, UNVERIFIED.
- No duplicate open issue found for pruning `dispatch.json`.

## Recommended priority

P3: the trigger (store above 1 MiB) is unmet and unmeasured, nothing depends on it, and a wrong prune is worse than none.

## Recommended complexity and size

medium, S: the code is small (one pure function over the store plus tests), but it has to prove the at-most-once, in-flight and day-cap rules still hold after pruning, which is where the care goes.

## Suggested action

keep open with changes: (1) say in the item which states are "finished" and require that an entry is dropped only when its issue is closed (never on age alone: an open, approved issue whose entry is gone would be launched again, `cycle.py:981-998`, `record.py:545`), that the entry's `consumed_at` is first moved to `consumed_log` as `reset_entry` does (`record.py:717-720`) so the day cap stays correct, and that `claimed` entries the coordinator still has to adopt (#770) are kept; (2) add a measurement step (log the store's size in `status`) so the 1 MiB trigger can be seen; (3) mark it as waiting on #716's definition of store entry closing. The owner decides.
