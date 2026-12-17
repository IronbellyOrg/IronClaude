# Troubleshoot Report

**Target**: `superclaude sweep` links no Orca worker to its transcript: 0 of 16 workers in run_194a4f5c4a71 joined (sweep of 2026-12-10 21:42, /tmp/recheck/out/sweep-stdout.json); first test with a live worker whether the join works at all
**Type**: bug
**Tier reached**: 1 (direct investigation; see Grounding Gaps for the protocol steps that were not run)
**Confidence**: 0.85 (my own estimate, NOT independently calibrated)
**Status**: partial
**Escalation reason**: none (`--depth deep` was requested; the fan-out agents were not spawned, see Grounding Gaps)
**Test is wrong**: false
**Behavior is documented**: n/a
**Doc context card**: null (Wave 1.5 not run)
**Date**: 2026-12-11T00:50Z

## Summary

The join code itself works: with a live worker, once the tab map names its session and the transcript tail is complete, the worker joins ("joined by pane: latest session of the pane"). In the real sweep it fails for three independent reasons, each sufficient alone: (1) the workers' transcripts are never read, because their worktree folders were removed; (2) the join key is the terminal handle, which Orca changes when it relaunches a tab, while the stable pane key is never used; (3) a transcript larger than the tail window can never join. A fourth, separate fault means new sessions are no longer entered in the tab map at all, so a worker started today cannot join either.

## Diagnosis

**Root cause**: four causes stacked; the first three are in `src/superclaude/cli/sweep/`, the fourth is in the ccsession hook.

1. **Transcripts of finished workers are not read.** `collect` reads transcripts only for folders in `paths` (the root plus `orca worktree ps`), `probes.py:1901`, `probes.py:1922`, `probes.py:2252`; `_scope_guard` then keeps only those folders, `probes.py:1985-1987`. All 16 workers' worktree folders no longer exist and are absent from `orca worktree ps`. The sweep JSON contains none of the four worker session ids I checked (874c1887, a7f6f6da, 4709cab6, 603a96bb); its 387 transcript rows are only the 23 still-existing worktrees.
2. **Join key does not survive an Orca relaunch.** `session_join` is `dispatch.assigneeHandle` (`probes.py:579`); the tab-map keys are `file_name` and `terminal_handle` (`classify.py:835-836`). The pane key that `file_name` encodes is in `worker-show` as `assigneePaneKey` but nothing in `sweep/` reads it (grep: no match), so the `file_name` key can never match. Of the 16 workers, 12 have a tab file under their pane key, but only 9 have their handle in a tab file; 3 (ctx_ae2de7d92e38, ctx_374cde83a3f8, ctx_531a9fa3a3f6) have a pane file holding a later handle.
3. **Path B refuses any transcript larger than the tail.** `_join_path_b` returns "session start not observable: transcript tail only" when `tail_complete` is false (`classify.py:768-777`). Every candidate transcript was incomplete (issue 874c1887 is 21 MB; the live worker's is 842 KB; the tail is documented as 256 KiB, `probes.py:998`).
4. **The tab map has not been written since 2026-12-10 14:42:02.** No tab file exists for the live worker's pane or for this coordinator session. The writer, `ccsession --orca-tab-session`, loops over every tab file calling `session_saved` (`ccsession:764-770`); on a copy of the real 1126-entry map it took 5.86 s, while the hook is registered with a 5 s timeout (`~/.claude/settings.json:37-38`, `:76-77`). On an empty map the same hook wrote the file at once. The timeout kill itself was not observed (inferred from the timing).

The note "could not join Orca workers to transcripts (tab map empty or stale)" on all 387 transcripts is printed whenever no row joined (`classify.py:917-918`); it does not show that the map is empty.

**Cause class**: logic gap (join key and input set) plus a timeout in an external hook.

## Evidence

1. `/tmp/recheck/out/sweep-stdout.json` — 403 rows (16 `orca:` + 387 `transcript:`), `summary.counts` "could not determine": 401.
2. Command: `orca orchestration worker-list --run run_194a4f5c4a71` plus `worker-show` for each of the 16 → `assigneeHandle` present on 16/16; tab file containing that handle on 9/16; tab file named by `assigneePaneKey` on 12/16; worktree directory exists on 0/16.
3. Command: harness `/tmp/ts-join/harness.py` (real `collect` and `classify_all`, read-only) → `joined=0/16` both as run and with the 12 worker folders added to the transcript reader (410 transcripts read).
4. Command: harness `/tmp/ts-join/harness2.py` → with transcripts read, 9 rows are forced to "session start not observable: transcript tail only", 7 have no tab entry; every tail had `complete=False`.
5. Live test (temporary Orca run run_f4538285358c, one Haiku worker, dispatch ctx_e9e745c7195b, session 73d081ae-53cb-496e-adfa-7241ec0a287e): `sweep` collect → `orca_rows_with_session_join=1`, `joined=0/1`; no tab file for its pane (`ls` of `~/.local/state/ccsession/orca-tabs`, 0 matches).
6. Command: harness `/tmp/ts-join/harness3.py` (in memory only) → real tail plus injected tab entry: `joined=0`, forced tail-only; same transcript with `tail_complete=True`: `joined=1`, note "joined by pane: latest session of the pane".
7. Command: `ccsession --orca-tab-session test-sid-9999` against a temp copy of the 1126-entry map → `real 0m5.862s`; against an empty temp map the hook wrote the file.

## Proposed Fix

Not applied (`--fix` not set). In order of value:

- Parse `dispatch.assigneePaneKey` in `parse_worker_show` and join on the pane file name (`:` written as `+`); keep the handle as a second key. Fixes cause 2.
- Read transcript folders of every worker's worktree (path from `worker.worktreeId`) even when the folder is gone, still inside the project scope. Fixes cause 1.
- For path B, take the first record time from the head of the transcript, not the tail. Fixes cause 3.
- In ccsession (Coder template, not this repo): make the tab-map prune not run per hook, or raise the hook timeout, and prune the 1126 stale entries. Fixes cause 4.

**Test to verify**: a unit test with a worker whose handle changed but whose pane file matches, and a transcript larger than the tail, must join.

## Risk + Rollback

Joining on the pane key can attach a worker to an earlier session of the same pane; keep the existing window check for that. Changes are in two files, reverted with `git revert`.

## Grounding Gaps

- The protocol's agents were not spawned: no root-cause-analyst card, no confidence-calibrator, no evidence-validator, no Wave 1.5 documentation grounding, no Wave 1.6 diagnosability audit. Evidence was read directly this turn and the confidence above is mine.
- Cause 4's timeout kill was not observed; one timing run only.
- Side effects of the live test: Orca run run_f4538285358c remains (no remove command found); its worker terminal was released and its worktree ts-joinprobe removed; the session transcript stays under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-ts-joinprobe/`; scratch files in /tmp/ts-join/.
- The `--output-dir` was created in the Coordinator checkout, `.dev/troubleshoot/`, which is staged by repo rule.
