# Troubleshoot Report

**Target**: no tab-map entry is written for new Orca sessions (root cause and remediation); follow-on from the sweep join report
**Type**: bug
**Tier reached**: 1 (direct investigation; the agent waves were not run, see Grounding Gaps)
**Confidence**: 0.9 (my own estimate, NOT independently calibrated)
**Status**: success (two validation passes: 0 citations dropped; the second pass's three unmarked claims are reworded or marked as inference; see Grounding Gaps for the waves that were not run)
**Escalation reason**: none
**Test is wrong**: false
**Behavior is documented**: n/a
**Doc context card**: null (Wave 1.5 branches not run)
**Date**: 2026-12-11T01:38Z

## Summary

New Orca sessions are no longer entered in the tab map because the writer, `ccsession --orca-tab-session`, now takes longer than the 5 second limit its hooks run under, so it is killed before it writes the file. Claude Code's own record of this session shows the hooks timing out at 5.0 seconds, 7 times in this session and 3 times in the probe worker's. It takes 5.9 to 6.6 seconds on a copy of the real 1126-entry map, and the time grows roughly in proportion to the number of entries. Nothing in the map is stale today (all 1126 sessions still have a transcript), so the prune that would shrink it has nothing to remove, and (inference) the fault will persist until the writer is made cheap.

## Diagnosis

**Root cause**: the writer scans every existing tab file before it writes its own, and each file costs a `head -n 1` process plus a glob over all 625 project folders (`session_saved`, a shell builtin that scans each folder). The scan is O(tab files x project folders), about 700,000 folder lookups on this machine (an inference from the code; the measurement varies only the number of files), and the own-entry write comes last (`ccsession:764-772`). An entry is removed when its session's transcript is gone, or when the same session id turns up on another pane (`ccsession:767-768`); all 1126 entries (the oldest dated 2026-11-03) still have a transcript (the oldest transcript is dated 2026-10-24), so nothing is prunable today and (inference) the map grows with every new tab. The last successful write was 2026-12-10 14:42:02. By the straight-line fit the 5 second point is about 860 entries, but writes still succeeded when the map was larger than that by file count, so the exact moment the first run failed, and why earlier runs fit in 5 seconds, is not established (load on the machine moves the time; see Grounding Gaps).

**Cause class**: unbounded-growth performance regression against a fixed timeout.

**Detailed explanation**: the 5 second limit is set for all three hooks in the installer (`install.sh:110`) and in the live settings (`~/.claude/settings.json:38`, `:77` and the SessionEnd entry at `:337`). When the limit hits, (inference from item 5 and the code order) the kill lands before the write at `:771-772`, so no entry is written. The lock (`ccsession:544-557`, 4 second wait) adds a second failure path: concurrent session starts each hold it for the whole slow scan, so later ones give up.

## Evidence

1. `src/superclaude/skills/ccsession-tag/ccsession:764` — `for f in "$ORCA_TABS_DIR"/*; do`, then `:766` `other=$(head -n 1 "$f" ...)` and `:767` `! session_saved "$other"`; the own entry is written only at `:771-772`, after the loop.
2. `src/superclaude/skills/ccsession-tag/ccsession:413` — `compgen -G "$PROJECTS_DIR/*/$1.jsonl" >/dev/null` (one glob over every project folder per call).
3. `src/superclaude/skills/ccsession-tag/install.sh:110` — `"timeout": 5`; `~/.claude/settings.json:38` and `:77` — `"timeout": 5` for session-start.sh and session-name.sh.
4. Command: `ccsession --orca-tab-session` against temp copies of the real tab map (first N entries) → entries=280 1504 ms, 560 3546 ms, 840 4587 ms, 1126 6563 ms (an earlier run on the full map: real 5.862 s).
5. Command: the real `hooks/session-name.sh` on a copy of the 1126-entry map under `timeout 5` → exit 124, entry count 1126 before and after, file_written=0; under `timeout 30` → exit 0, file_written=1.
6. Command: count of tab files whose session has no transcript → entries=1126 stale_without_transcript=0; project folders: 625; transcripts: 3313.
7. Command: tab files per modification day, oldest first → 153 on 2026-12-10, 14 on 2026-12-09 (a rewrite also moves a file to a new day, so these are not counts of new entries); newest file mtime 2026-12-10T14:42:02Z; no file for this session's pane (`0ecf2a6b...`, 0 matches).
8. Command: one-process alternatives on the real map → `grep -lxF` for a session id 0.007 s, `head -q -n1 ./*` 0.006 s, `ls ~/.claude/projects/*/*.jsonl` 0.028 s, full dead-entry comparison with `sort` and `comm` 0.042 s.
9. Command: search of this session's transcript for hook records → `session-name.sh` `durationMs` 5010 `timedOut` true (3 records), 5009, 5008, 5007 (one each), and `session-start.sh` 5008 `timedOut` true (1 record); the probe worker's transcript holds 2 `session-name.sh` records at 5009 ms and 1 `session-start.sh` record at 5011 ms, all `timedOut` true.
10. Command: oldest tab file date 2026-11-03, oldest transcript date 2026-10-24, `cleanupPeriodDays` unset in `~/.claude/settings.json`; `cmp` reports the repo and installed copies of `ccsession` and both hooks identical.

## Proposed Fix

Make the hot path constant time and keep the bulk prune rare. All edits are in the source of truth `src/superclaude/skills/ccsession-tag/ccsession` (the installed copy at `~/.claude/skills/ccsession-tag/ccsession` is byte-identical and is refreshed by the installer).

**Files to change**:
- `src/superclaude/skills/ccsession-tag/ccsession` — in `orca_tab_session`: (1) write the own entry first, under the lock, before any scan; (2) replace the per-file loop's duplicate check with one `grep -lxF -- "$session" "$ORCA_TABS_DIR"/*` and `rm` the hits other than `$file`; (3) move the dead-session prune to a separate step that runs at most once per N minutes (stamp file in the tabs folder, checked with `find ... -mmin`) and is one pass: list transcript ids with one `ls`, list entry ids with one `head -q -n1`, compare with `sort` and `comm`.
- `tests/unit/test_ccsession_tag.py` — regression tests next to `test_orca_tab_record_follows_the_launch_folder_and_worktree` (line 2739).

**Test to verify**:
- a tab map of 1500 generated entries and 700 project folders: `--orca-tab-session` finishes well inside the 5 second hook limit and the own file exists;
- a killed run (simulated by stopping after the lock) still leaves the own entry;
- a duplicate session id on another pane is removed; a dead entry is removed by the prune and kept when the stamp is fresh.

**Apply with**: `/sc:troubleshoot --fix ...` (this run), then `/sc:implement <tasklist>`. Immediate relief without code, user-level and not applied: raise the three `"timeout": 5` values in `~/.claude/settings.json` to 30; the map is then written again, at 6 s per new session.

## Risk + Rollback

- **Likelihood of regression**: low to medium in the Orca tab reopen path (`orca_tab_reopen`, `ccsession:777-802`), which reads the same files. Keep the file format (session, folder, handle) unchanged.
- **Test coverage of the changed code**: partial today (no test names `--orca-tab-session`); the new tests close that.
- **Rollback**: `git revert` of the commit; the installed copy is overwritten by the installer.
- The earlier join fix in this branch does not depend on this change; it only becomes fully effective for new workers once this lands.

## Pipeline Hardening Closure

HC0 not run: applicability unassessed. `pipeline_hardening_verdict` is not_applicable by default and `waiver_status` is none. The change touches a hook-to-file boundary (a persisted tab map), so the plan's tests exercise the real hook entry point, not only the function.

## Grounding Gaps

- The agent waves were not run: no documentation discovery branches, no diagnosability audit, no hypothesis card or independent calibration. Evidence was read and measured directly this turn.
- The kill is observed (item 9) but its cause is attributed to the scan from the timing in items 4 and 5, not from a profile of the hook as Claude Code ran it.
- When the first run failed is not found. Runs up to 2026-12-10 14:42:02 wrote files although the map was already about as large as it is now; this is unexplained (machine load changes the time, and the time per entry is 5.8 ms only on the machine as measured today).
- Concurrency through the lock was reasoned from `ccsession:544-557`, not measured.
