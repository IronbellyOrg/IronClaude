# Findings for issue 814: Issue watcher W6, shadow-run acceptance check (every cycle ends with exit 0 or a named reason)

Read on 2026-11-24 against master at f2894fc44 (worktree `Analyze717`). Read-only: no GitHub write, no code change. Sources: issues 814, 717 (body, review, "Backlog review, 2026-11-24" comment), 450 (closing comment), 816 (W8), 820 (W12), 774; `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`; the plan files under `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`; this host's watcher state and cron log (read-only counts); the `/sc:analyze` report `/home/coder/workspaces/worktrees/IronClaude/Analyze717/.dev/issuecleanup/a717/2/analyze/analyze-report.md`.

## Relevancy

As a gate before switch-on it is obsolete. As a reusable read-only scan it is still a real, small gap.

Already on master:
- The reasons table is closed and complete for cycle lines: `src/superclaude/cli/issue_watch/audit.py:26-104` (`REASON_TABLE`, 59 names, each with an exit code; `docs/designs/issue-watcher-setup.md:345` also says 59). Every cycle line the code writes carries a name from it (`cycle.py:1259-1269`, `_cycle_reason`).
- The manual form of W6 exists: `docs/designs/issue-watcher-setup.md:223-233` (section 8.1) lists non-zero cycles with `grep '"kind": "cycle"' audit.jsonl | grep -v '"exit": 0'` and says each printed line's `reason` must be looked up in section 10. It reads only `audit.jsonl`, not the cron log, and is a command a person runs, not a script that fails.
- The cron log is one line per repo per sweep: `<repo>: ran <reason> exit=<n>` (`cli.py:389-396`) plus a `sweep:` line (`cli.py:418-425`); the sweep exits 1 on `sweep: error` or an unhealthy child (`cli.py:36`, `cli.py:418-423`). Cron itself records no exit codes.
- No code reads `audit.jsonl` for acceptance. The only reader is `slo_numbers` (`cycle.py:1497`), used by tests only (`tests/issue_watch/test_slo_helper.py`); `status` accepts the audit log and does not read it (`cycle.py:1419`).
- The premise "shadow run before switch-on" is gone. The owner replaced the shadow run, lock test and restart test with the automatic first-run check: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:44` (R18, "Owner 2026-11-18", built) and `:107`. The watcher has been live since 2026-11-23 (#450 closing comment, `crontab -l`).

What a scan over this host's real data shows (my read-only counts, 2026-11-24T21:05Z; UNVERIFIED beyond this host):
- `~/.local/state/superclaude/issue-watch/*/audit.jsonl`: 4459 cycle lines (298 dry runs). 10 are non-zero, all with table reasons: `lock_held` 75 (3 times, one each in Coder, IronOrca, orchestrator-sandbox), `gh_timeout` 3 (3), `lock_missing` 6 (2), `launch_unknown` 7 (2). No unexplained exit.
- `~/.aidev/logs/issue-watch.log` (384 KB): 4154 `exit=` lines: 4150 `exit=0`, `exit=3` x3, `exit=6` x2, `exit=7` x2. Also `sweep: error list_failed` x3, `sweep: error list_timeout` x2 and `sweep: unhealthy` x7. The two `list_*` names come from `repos.py:122-124` and `dispatch.py:381`; they are not in `REASON_TABLE`. A literal "named reason from the reasons table" check would flag them, so the item needs to say what counts as named.
- Log rotation: the managed crontab rotates `issue-watch.log` hourly when it passes 1 MiB, keeping one `.1` file. A scan must read both files.
- A crash (`cycle_crashed`, exit 1) is in the table (`audit.py:55-57`) but `once` writes it to stderr only (`cli.py:125-136`), so only the cron log can show it.

## Value

Gives: a repeatable, read-only answer to "did any cycle end in an exit nobody named?", over both the audit logs and the cron log. It catches faults that never reach `audit.jsonl` (a crash, an outer `flock -n` skip prints nothing, a missing binary under cron's thin `PATH`). It shares its reader with W8 (#816, alert after three bad cycles) and W12 (#820, SLO review).

Depends on it: nothing blocks on it. Without it: the manual `grep` in section 8.1 and ad hoc reads like the one in this analysis; nothing fails when a new unexplained exit appears.

## Contradictions

- `requirements.md:44` (R18) and `:107`: the shadow run is replaced by the automatic first-run check and switch-on is "no longer a manual gate". W6's "any other exit blocks switch-on" and "after the 24-hour shadow run" contradict that owner decision. Switch-on already happened.
- The item's "Watch out": "Cron hides exit 75 under the detach (D02 position, position-CLAY.md:19)". That is the losing position. `debates/D02/VERDICT.md:9` ("HYBRID. Cron with one dispatcher stays the scheduler") and `SPEC.md:200` (FR-10: cron under `flock -n`) keep cron, and under cron the dispatcher prints each child's `ran <reason> exit=<n>` line, so a held lock would show as `ran lock_held exit=75` (`cli.py:392`; `_CHILD_OK_EXITS` at `cli.py:380`; the live log has no `exit=75` line yet, UNVERIFIED in practice). So exit codes can be read from the cron log. The premise is stale; the conclusion (read the audit log and the cron log, not cron) still holds.
- `SPEC.md:45` and `:705` (a 24-hour `run-all --dry-run` cron shadow run before S17) and `SPEC.md:501`: the plan still lists a shadow run as an S17 pass item, "a proposal, UNVERIFIED". Master did not follow it; PR #729 (2026-11-23) says the merged watcher is the design. How much of SPEC.md still stands is UNVERIFIED.
- `FR-20` (`SPEC.md:210`) defines the reasons table "equal to the code": the code has 59 names and the sweep-level names above are outside it. Not a conflict, but the item's wording "named reason from the reasons table (FR-20)" leaves them unclassified.
- `WORKER-CONTRACT.md` has nothing on watcher exits. None found there.

## Conflicts with other open issues

- #816 (W8, alert after three bad cycles): overlap. Both need a reader of `audit.jsonl` that classifies exits 3 to 7; W8 adds "consecutive" and an alert sink that was never chosen. Build one reader and share it. Not a duplicate: W6 is a one-shot scan including the cron log, W8 changes `status`.
- #820 (W12, 7-day SLO review): shares the audit reader; no conflict.
- #813 (W5): same obsolete premise (pre-enable gate replaced by R18); should get the same decision.
- #823 (W15, runbook rewrite) and #774 (docs refresh): the runbook section 8.1 text would point at the script.
- #777 (map manual pieces and decide what to automate): W6 turns a manual check into a script, which fits.
- #717: umbrella; its comment of 2026-11-24 says W5/W6's "stronger manual gates" must be retained, amended or dropped.

## Recommended priority

P3 (Low): nothing blocks on it, the watcher is live with 10 named non-zero cycles in 4459, and the manual `grep` exists.

## Recommended complexity and size

Simple, S. A read-only script (read the audit logs and the cron log plus its `.1` file, classify each non-zero cycle against `audit.REASON_TABLE` and the sweep names) with a small fixture test. The one decision is what counts as "named".

## Suggested action

Keep open with changes: (1) drop "blocks switch-on" and the 24-hour shadow run, restate it as "a read-only scan that fails on any non-zero cycle whose reason is not named"; (2) define named as `REASON_TABLE` plus the dispatcher's sweep reasons (`list_failed`, `list_timeout`, `unreadable_list`, `unhealthy`); (3) read the cron log and its `.1` rotation as well as every `audit.jsonl`; (4) share the reader with W8 (#816) so it is written once; (5) delete the stale D02 sentence.
