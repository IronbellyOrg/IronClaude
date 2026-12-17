# Hypothesis: the 22 sessions are 21 old Orca tabs restored in bulk plus one launch by coordinator-ensure; they were never new launches, so "resume the previous session" has no single answer until the script records which session is the standing one

**Agent**: root-cause-analyst (run as troubleshoot-analyst, lens root-cause-analyst, second independent view)
**Tier**: 2
**Timestamp**: 2026-12-15T15:21:38Z
**Cause class**: Stale state / cache (the saved set of Orca tabs in the Coordinator worktree is never pruned and is replayed in bulk), with a Race between the 600 s grace and an unpredictable restore time
**Claim class**: `mixed` (the tab and session counts are read from logs; why Orca restores when it does is runtime behaviour)
**Evidence class**: `log_evidence` (daemon.log, coordinator-ensure.log, session files, all read by the worker in its run) plus `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts (script header :16-20 and `docs/user-guide/ccsession.md:108` assume one old tab reopens inside the wait; `WORKER-CONTRACT.md:442` says one coordinator per project; the logs show about 20 saved tabs restored hours later)
runs-in=Orca's own tab restore @ Orca runtime of the IronClaude workspace (daemon pid 3491), and /usr/local/bin/coordinator-ensure:155 @ cron of the IronClaude workspace

<!-- persisted by the parent; the worker had no clock, the Timestamp is the parent's date -u value. Note for the reader: this card's counts (17 creations in the 16:39 burst, not 13) differ from wave1_6-branch-B.md (13). Both are recorded; see the contradiction marker in REPORT.md Grounding Gaps. -->

## Claim

The pile is a pile of Orca tabs, not of new launches. Of the 22 connected terminals at 2026-12-14T16:40, exactly one (tab `c4bce4dd`) is a new launch, from P1 (`/usr/local/bin/coordinator-ensure:155`). The other 21 are tabs whose ids were first created between 2026-11-30 and 2026-12-13, which Orca re-spawned at 22:41, 00:32, 01:53 and 16:39. Only 8 of the 22 show any Claude session-file activity (6 resumed an old session, 2 hold new sessions); 14 show none. Each P1 launch adds one permanent tab to the saved set, and Orca replays that whole set later. Neither the script (`:65` counts only `connected == true`) nor the owner's rule can name "the previous session" while about 20 saved tabs, each with its own session, exist.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | log_artifact | `/home/coder/.config/orca/logs/daemon.log:10587-10662` | The tab-tagged terminals created after the restart reconcile with every O5 step (table below). The 16:39:14-17 burst has 17 creations in the Coordinator worktree: 8 with commandLength 70 and no admission record (`cff7dfc1 75ed4756 8b1acbc2 c1d8b25c 9ae8186c 87b8022a eec4410c 5ef6c758`), 9 with commandLength 105 (`1bc2cd98 e0bc386b 93ff0a3b 2a097cb7 55b7d960 d44dfb55 5e54a111 3610539a 9c2b3096`). 5 + 17 = 22. wave1_6-branch-B counted 13 (7 and 6); the worker states that count is wrong and that Tier 1 inherited it. |
| E2 | log_artifact | same file, Grep of the tab ids | Every one of the 20 re-spawned tab ids has an earlier `session-created`: `2f54139c` 11-30T16:40:02; `cff7dfc1 8b1acbc2 75ed4756 9ae8186c 87b8022a eec4410c` 12-04; `c1d8b25c` 12-05T20:30:02; `2a097cb7` 12-07T06:55:02; `d44dfb55` 12-09T07:15:02; `55b7d960` 12-09T21:00:03; `3610539a 5e54a111 5ef6c758` 12-09; `1bc2cd98 e0bc386b 93ff0a3b 9c2b3096` 12-10; `LqcTHgFM` 12-11; `88162dbb` 12-13T03:05:14. No tab id is new after `c4bce4dd` (`:10577-10578`). |
| E3 | log_artifact | coordinator-ensure.log lines 369-373 | The only "starting one" lines after the restart are 20:40:02 to 20:42:40Z (one per project). A search for "starting one", "creating the Coordinator" and "a session appeared" shows none later. So P1 did not make `ebb78f4f` or any tab after 20:40:02Z, and P2 (`:102`, skipped because `:81` finds the Coordinator row) never fired. |
| E4 | log_artifact | `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/ebb78f4f-83f6-477e-9e5a-6127b30d06f1.jsonl`, lines 1-14 | All 14 lines read: label `Coordinator-1214-003318-12b9`, hook output, 2 `cost-state` lines with `totalCostUSD 0`, no user message. Its terminal is `2f54139c`, re-spawned at 00:32:41.343 (commandLength 70, no admission, `daemon.log:10596`), 39 s before the first entry, the same lag as P1 (20:40:02.6 to 20:40:43). It ended at daemon `:10712` (21:21:06.517, `operator_close`). |
| E5 | source_citation | `/usr/local/bin/coordinator-ensure:65`, `:123-126`, `:151-155` | The count filters `connected == true`; more than one only logs WARN; the launch carries a prompt and has no resume path. |
| E6 | source_citation | `src/superclaude/skills/ccsession-tag/ccsession:734-772` | A tab record is removed only when its conversation file is gone. Records for the Coordinator folder survive the 21 closures of 12-14 21:19-21:21. Records are history, not a list of tabs Orca will restore. |
| E7 | behaviour-definition | behaviour-definition: row 3 (recalled, not load-bearing), row 4 and row 5 (see below) | Orca restore re-spawns persisted tabs under the same tab id (observed in daemon.log by the worker); `commandLength` 70 vs 105 meaning is recalled, not load-bearing. |

Attribution of the O5 counts (which of the 22 belong to P1, to restore, to P3, to something else):

| O5 step | New connected tab | Tab first created | Session file (O10) | Producer |
|---|---|---|---|---|
| 20:45 -> 1 | `c4bce4dd`, 20:40:02 | new | `2471fb62` new | P1, confirmed (log 369, daemon 10577) |
| 22:45 -> 2 | `serve-43ef958f`, 22:41:17, 105, admission `charge user, user-resume` | tab not identified | `5aea13b8` resumed (its own tab `5ef6c758` was made 12-09T22:56:04, 2 s before the session) | restore of an old session |
| 00:35 -> 3 | `2f54139c`, 00:32:41, 70, no admission | 11-30T16:40:02 | `ebb78f4f` new, empty | something else: an old tab started a new, never-prompted session |
| 01:55 -> 5 | `88162dbb` 01:53:01 and `LqcTHgFM` 01:53:05, 105, `user-resume` | 12-13T03:05:14 and 12-11T18:08:23 | `7e40406f`, `4012d9d6` resumed | restore of old sessions |
| 16:40 -> 22 | 17 tabs | all older (E2) | 3 resumed (`91622ea9`, `e6c99219`, `8b7ede81`, matching tabs `55b7d960`, `d44dfb55`, `2a097cb7` by creation time within 44 s); 14 with no entry | restore of old tabs |
| 21:20 -> 18 | closures of `55b7d960`, `serve-43ef958f`, `LqcTHgFM`, `88162dbb` by 21:19:29 | | | 22 - 4 = 18 matches O5; `serve-d1171983` (16:39:16, no command) was not counted |

Answers to the questions put to this card:
- P1: 1 of the 22 directly. Indirectly more: six tab creations since 11-30 look like P1 launches (second :02 or :03, commandLength 70, minute on a 5-minute mark), three of them confirmed by the log (12-09 07:15, 12-09 21:00, 12-13 20:40). Three of those older P1 tabs (`d44dfb55`, `55b7d960`, `2a097cb7`) are among the 17 restored at 16:39. That is how P1 feeds the pile.
- Orca restore: 20 of the 22 (the `serve-43ef958f` terminal is the 22nd; it matches a restore by intent and by O5 arithmetic, but its tab is unidentified).
- P3 (`src/superclaude/cli/asks/net.py:44`): none shown. No tab id in the worktree was created at an automation time, and `daemon.log` has no `session-created` between 20:25:58 (`:10576`) and 20:40:02 (`:10577`), although `lastRunAt` is 20:26:28Z. Not excluded by source; the automation run record is still unread.
- `ebb78f4f`: an old tab (`2f54139c`) that Orca re-spawned with the plain 70-character start command, which produced a new empty session that stayed connected 20.8 hours. It is not P1 (no log line, no prompt in the transcript) and not P3. This also shows a restore does not always resume: "restore" and "new launch" are not exclusive.
- Restore timing: no `client-hello-accepted` appears in `daemon.log:10565-10714` after the two at 20:25:28 (`:10572-10575`). The clients attached at boot and nothing was restored for 15 minutes; the later restores came with no new client attach. Admission records read `charge user, declaredIntent user-resume` (22:41, 01:53, start of the burst). The worker reads that as person-triggered, but it is `recalled, not load-bearing` (probe row `M1-TRIGGER`). If true, no wait length can fit, which matches "2 to 20 hours late".

## Proposed Fix

One change: record a standing coordinator per project and let the script launch only once, deciding in a read-only `superclaude` verb that the Coder script calls instead of `:117-157`.

- State: one small file per project (for example `~/.aidev/coordinator-ensure/standing-<repo>`) with the standing session id, who started it, and when. It is not derived from ccsession tab records (history, E6) or from the connected count (blind to saved tabs).
- Verb answers: `keep` (the standing session is connected, or exactly one coordinator is connected and no record exists, which it then records); `wait` (a record exists, nothing is connected: never launch, log each run, ask a person after a bound); `ambiguous <ids with last-activity time and label>` (no record, more than one connected: no launch; a person names one once); `create` (no record, no coordinator tab, no launch marker). Only `create` may run P1 or P2, and the script writes the marker then, so the limit is 1.
- Which old session is "the previous one": the recorded id wins; with no record, the sole connected one; otherwise a person's one-time choice from the listed candidates. On the owner's workspace the first record is `2471fb62`, as the owner's acceptance names it. A tool cannot choose among about 20 saved tabs by name (`COORD-<Repo>` is set by every P1 session and today's title is `COORD-Ironclaude-2`) or by tab records.
- Not covered: closing extra tabs stays a person's step (`src/superclaude/core/WORKER-CONTRACT.md:463` closure clause), so a stock of old tabs still replays until closed; resuming by id when Orca never restores the standing tab is not attempted. `net.py:44` (`--fresh-session`) and Run ownership are separate cards.

Files to change:
- new module under `src/superclaude/cli/` (name proposed, for example `coordinator_standing.py`) and its command registration in `src/superclaude/cli/main.py`
- `templates/VSCode-AIDev02/image/bin/coordinator-ensure` in the Coder repo (outside this repo)
- new tests under `tests/cli/`

Tests (new, proposed): a fake-Orca test of each answer, and one that pins 2026-12-13: nothing connected, a record present, 30 old tab records present gives `wait`, never `create`.

## Confidence

Self-reported confidence: 0.6 (attribution about 0.85; fix about 0.5, because the resume path and the restore trigger are unverified).

Per-dimension self-assessment:
- Evidence grounding: 1.0 — daemon.log, both logs and the session file were read in the worker's run; the counts reconcile at the O5 steps (20:45, 22:45, 00:35, 01:55, 16:40 and 21:20).
- Runtime check: 0.5 — parent-captured and worker-read logs only; no executed reproducer; `M1-TRIGGER`, `T-LIST-DISCONNECTED` and `P1-exact` are pending.
- Symptom coverage: 0.5 — covers the counts, the missing resume and `ebb78f4f`; the Run ownership part has no mechanism here; 14 terminals have no session-file entry.
- Reproducibility fit: 0.5 — the owner's other workspace is unreachable; this host shows the same pattern.
- Fix directness: 0.5 — the record and launch limit are clear; the way to resume a session by id is not verified.
- Domain coherence: 1.0 — log, source and producer menu agree.

## Risks

- A headless workspace where Orca never restores would have no coordinator at all (`wait`), where today a launch happens after 10 minutes. That trade-off against R38 (one standing coordinator) is the owner's call.
- A stale record (tab closed on purpose, repo renamed) blocks launches; a person needs a clear-record command and the bound for asking.
- The verb must keep the script's exit 1 for `orchestrator-sandbox` meaningful (O11).

## If I'm wrong, it's probably because...

Restores are triggered by a person opening tabs, and the real defect is the missing cleanup of saved tabs (consolidation), so the launch rule matters far less than a step that durably removes stale tabs when a standing one is chosen.

## Falsification standard

If any tab id among the 22 connected terminals at 16:40 (other than `c4bce4dd`) has no `session-created` before 2026-12-13T20:25:28Z in `daemon.log`, or a restart on a workspace with exactly one saved Coordinator tab shows a duplicate with no P1 line in the log, the "old tabs, not new launches" account is wrong.

## Evidence classification

- **Claim class**: mixed, source and log reading give the counts; the restore trigger is runtime and unobserved.
- **Evidence class**: log_evidence plus source_static.
- **Runtime check performed?**: no executed reproducer; reads of logs and one session file only (the worker cannot run commands or Orca calls).
- **If REFUTE verdict, coverage statement**: not applicable. Not inspected: Orca restore code, `main.trace.ndjson`, the automation run record, `2471fb62`'s first entries, the 14 terminals with no session file.

## Alternatives considered

- The Tier 1 verb (`keep`/`extras`/`resume`/`create` from the Orca list plus tab records): rejected as the fix, because tab records are history (E6) and the connected-only list cannot see saved tabs; its `resume` target is undefined with about 20 candidates.
- `COORD_GRACE_SECS` longer: rejected; restores arrived 2 to 20 hours late and are not timer-driven.

## Grounding gaps

- Diagnosability verdict: insufficient (S5); the script logs counts, not tab ids. Probe rows (inert, the parent runs them with the owner's go): `T-LIST-DISCONNECTED` (capture the Orca terminal list for the Coordinator worktree without the `connected` filter in the first 10 minutes after a restart; tells whether saved tabs are visible to the script), `M1-TRIGGER` (read `main.trace.ndjson` and the UI log near 22:41:17, 00:32:41, 01:53:01 and 16:39:14 for what preceded each restore), `CMD-LEN`.
- `serve-43ef958f` is not tied to a tab; 17 versus 22 reconciles only with it counted.
- Why 14 of the 22 left no session file is unknown (they may never have started Claude; Orca's identity may come from saved tab data). Recalled, not load-bearing.
- Skipped: the other 9 session files and the automation run record; the main risk is that `serve-43ef958f` and the 14 silent terminals change the split.
