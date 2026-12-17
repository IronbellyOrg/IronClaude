# Hypothesis: coordinator-ensure decides "create a session" by elapsed time (a 600 s marker) instead of by durable evidence of a previous COORD session, so after a restart it launches a fresh session even though the old session's records are on disk

**Agent**: devops-architect (run as troubleshoot-analyst)
**Tier**: 2
**Timestamp**: 2026-12-15T15:10:26Z
**Cause class**: Config / env drift, specifically a boot-ordering and cron-ordering defect: a time gate stands in for a state check. The state check also lacks a one-creation limit and a launcher-to-tool boundary.
**Claim class**: `mixed` (decision logic is `static_defect`; Orca's restore timing and `agent launch` argument handling are `runtime_behavior`)
**Evidence class**: `source_static` plus `log_evidence` (parent-captured O4, O5, O10)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts. Script header `/usr/local/bin/coordinator-ensure:16-20` and `docs/user-guide/ccsession.md:108` assume Orca reopens the old tab within the wait, and O4 and O10 show it did not. The fix aligns with `src/superclaude/core/WORKER-CONTRACT.md:442` ("Each project (repository) has one coordinator") and `:103` (rebind with `run-current` / `run-use`).
runs-in=/usr/local/bin/coordinator-ensure:155 @ cron of the IronClaude workspace

## Claim

The script has no durable identity for the standing coordinator. Its only restart-time inputs are Orca's list of connected terminals (`:65`, `:121`) and a 600 s marker file (`:130-142`). After a restart that list is empty, so the script starts a clock and, 15 minutes later, creates a session (P1 at `:155`). O4 shows this: "waiting" at 20:25:29Z, launch at 20:40:02Z.

Meanwhile the evidence that a COORD session exists is on disk and is never read. That evidence is the ccsession tab records (session id, folder, terminal handle), the saved conversations under `~/.claude/projects/`, and Orca's saved tabs. The fix is to make creation depend on that evidence and on a one-creation limit, not on elapsed time. Resume is handled by waiting or by a launch that can carry the resume, never by a launch with a prompt.

## Evidence

- Restart-time ordering as written. The boot run and the five-minute cron run (O2; header `:24` "once at boot") use `COORD_WAIT_SECS` only to wait for `repo list` (`:51-56`). After that the only guards are `terms` (`:59`), the connected count (`:65`) and the grace marker (`:131-142`). Nothing at `:117-157` asks "has a coordinator ever run here". P1 (`:155`) is reached from `:141` only after `now - since >= 600`. P2 (`:102`) is reached only when no Coordinator worktree row exists, and its exits are `:77` and `:84`. P2 was not taken here (no "creating" line, O4).
- Disk evidence exists and is keyed to what the script lacks. `ccsession:734-742` keeps one file per Orca pane under `${XDG_STATE_HOME:-$HOME/.local/state}/ccsession/orca-tabs/`. `ccsession:791` writes three lines: session id, launch folder (`pwd -P`), terminal handle. `ccsession:780` and `:804-806` make a session belong to one tab. `ccsession:744-773` prunes records whose conversation is gone. `ccsession:411-413` `session_saved` is a glob on `$PROJECTS_DIR/*/<id>.jsonl`. O10 shows the Coordinator project folder holds 301 session files, so a "folder has any session" test can block creation but cannot pick the standing one.
- The reopen path cannot be reached from a launch. `ccsession-orca:164-190` reopens only when `ORCA_PANE_KEY` is set and no positional argument is present. `ccsession:733-735` says a new tab has a new pane key, and `ccsession:828` needs a different handle on the same pane key. So `orca agent launch`, with or without `--prompt`, creates a new pane and a new session, never a reopen. The tasklist row P1-ref (prediction "saved session id") is therefore doubtful from source alone. behaviour-definition: rows 1 and 2. Row 2 is `recalled, not load-bearing`.
- The count rose after the launch (O5: 1, 2, 3, 5, 22). O10 matches the steps to old sessions resumed at 22:41, 01:53 and 16:39:20, attributed to Orca's late restore (M1). behaviour-definition: row 3, `recalled, not load-bearing`; probe rows M1 and TL-all (below).
- P3 (`src/superclaude/cli/asks/net.py:44`, `--fresh-session`) is not excluded. The job is disabled here (O11), so it explains none of the observed steps, but it is a producer on any workspace where it is enabled.

## Proposed Fix

Add one `superclaude` verb, `superclaude coordinator-ensure decide`, and make the Coder script call it. The verb is pure: it takes the terminal-list JSON, the worktree-list JSON, a state dir and the tab-records dir, and it prints one JSON verdict per project. The verdict is one of:

- `keep <session>`: one connected terminal, mapped to a saved session through a tab record whose handle equals the terminal handle. With `--record`, the verb writes a pin file for that session.
- `wait <session>`: a pin exists or a tab record names this worktree's folder, and no terminal is connected. The script waits, creates nothing and logs once per run.
- `extras <handles>`: more than one connected terminal. The script logs and closes nothing.
- `create`: no connected terminal, no pin, no tab record for the folder, no saved conversation in the folder's `~/.claude/projects/` entry, and no "creation spent" marker. The script writes the marker when it creates (P1 or P2), so automatic creation can happen at most once per worktree.
- `unknown`: any unreadable input. The script does nothing and logs.

On the owner's workspace the first run after deployment sees exactly one connected terminal, 2471fb62 (O6), and `--record` pins it. That meets the acceptance session without a hand step, and every later restart gets `wait 2471fb62` until it reconnects. A connected terminal with no matching record, such as a restored tab whose hook has not yet rewritten its handle, is `unknown`, never `keep` and never pinned. With several candidate records and no pin, the verb reports `ambiguous <ids>` and creates nothing.

Boundary:
- Verb (this repo): all decision logic, the pin and marker format, the fixture tests.
- Paired thin Coder change in `templates/VSCode-AIDev02/image/bin/coordinator-ensure` (not editable from here): replace `:117-157` (grace marker, recheck, launch) with a call to the verb and a `case` on its answer. `create` keeps the existing P1 and P2 launches; `keep`, `wait` and `extras` only log; a missing verb or a non-zero exit fails closed (no create). Cron's PATH is `/usr/local/bin:/usr/bin:/bin` (`:29`) and `docs/developer-guide/sweep-engine.md:115` says cron has no login PATH, so the script must call the verb by an absolute path. Where superclaude is installed on the workspace is unverified (row SC-PATH).
- Not in this fix: resume by launching `--resume <id>`. `orca agent launch --help` lists no resume option (O11); whether it forwards extra agent arguments is unread (row AL-ARGS). Until that is verified, `wait` is the only resume path. Closing extras and attaching worktrees to the Run are also out (see Risks).

Files to change:
- `src/superclaude/cli/` (new verb module and registration in `src/superclaude/cli/main.py`)
- `tests/cli/` (new fixture tests)
- `templates/VSCode-AIDev02/image/bin/coordinator-ensure` in the Coder repo (paired change, outside this repo)

Tests: fixture tests of each verdict, including the shape of 2026-12-13 (zero connected, a record and a pin present gives `wait`, never `create`) and "create once, then `wait`". Command: `uv run pytest tests/<new>/ -v`.

## Confidence

Self-reported confidence: 0.55. This is a `mixed` claim whose runtime parts rest on source and inference, so it self-caps at 0.65 (`runtime_behavior` with `source_static` evidence).

Per-dimension self-assessment:
- Evidence grounding: 0.5 — the script, the ccsession record format and the logs are Read; Orca's restore (M1) and the `agent launch` argument handling are inferred.
- Runtime check: 0.5 — no executed reproducer, and no Orca call was possible; the probe rows below are inert.
- Symptom coverage: 0.5 — covers non-resume, the fresh launch and the one-creation limit; a resume that launches, consolidating extras and Run ownership are not delivered.
- Reproducibility fit: 0.5 — the failing workspace is unreachable; only the IronClaude host's log was read.
- Fix directness: 0.5 — the decision change is direct; resume-by-launch and the Coder wiring are open.
- Domain coherence: 1.0 — script, ccsession record format, logs and contract agree.

## Risks

- A fail-closed script plus a missing or old `superclaude` leaves a new workspace with no coordinator until the verb is installed. That is deliberate, because the old behaviour is the bug, but a person must be told.
- A wrong pin resumes the wrong session. Pinning only from a record-matched single connected terminal, and `ambiguous` otherwise, limits this; 301 session files exist in that folder.
- With `wait` as the only resume path, a restart whose Orca restore never comes leaves no coordinator. The script must log loudly each run and rate-limit the message, and must not create.
- `extras` closes nothing, because `src/superclaude/core/WORKER-CONTRACT.md:330` says the coordinator never uses the terminal close command. The owner said "Everything must be consolidated"; whether the cron script (not the coordinator) may close extras is an owner decision to take, not something this card assumes.
- Run ownership (the owner's "ALL worktrees under the run") has no known Orca primitive (O11). The only restart step the contract gives is `run-current` then `run-use` (`WORKER-CONTRACT.md:103`), which a resumed 2471fb62 would do on its own. The 40-worktree and Run-id facts (leads F5, F6) were not re-checked.
- The early `return 0` at `:113` (branch renamed by Orca, O11 `orchestrator-sandbox`) skips the whole session section for that project. The verb must also run for that case, or be named as an exception.

## If I'm wrong, it's probably because...

Orca's late restore is the single cause and the script's fresh launch is incidental, so the right fix is to wait on Orca's own restore state (for example, whether `terminal list` shows saved tabs with `connected` false), not to add disk-evidence logic.

## Falsification standard

Read-only row TAB-REC, run now: if the `orca-tabs` record whose first line is 2471fb62 does not have line 2 equal to the Coordinator worktree path and line 3 equal to the handle of `Coordinator-1213-204041-06d1`, then disk evidence cannot identify the standing session and this fix is wrong. Row TL-all is a second comparator: `terminal list --json` rows for the Coordinator worktree with `connected` false would show Orca's saved tabs are visible to the script and ignored by `:65` (consistent with the Tier 1 and "wait on Orca state" arms, not with a disk-only gate).

# Discriminator: where the "a previous COORD exists" fact is readable before any terminal connects
Hypothesis A: it is readable from ccsession tab records plus session files, with no Orca call.
Hypothesis B: it is readable only from Orca's own saved-tab list (`terminal list` rows with `connected` false).
Observable that differs: boolean `rec-ok` = a tab record exists with line 1 = 2471fb62, line 2 = the Coordinator worktree path, and line 3 = the live handle (emitted as the file contents under `orca-tabs/`).
Exact probe: read the `orca-tabs/` files and print their three lines for files whose line 1 is 2471fb62; complete capture reduces to true or false, an empty or error capture is unobserved.
Primitive under dispute, fetched verbatim: `ccsession:791` `want="$session"$'\n'"$folder"$'\n'"$ORCA_TERMINAL_HANDLE"` and `ccsession:824` `{ IFS= read -r session; IFS= read -r folder; IFS= read -r handle; }`.
Reference-context value: n/a
Pre-registered outcome table:
| Probe result | A | B |
|---|---|---|
| true | consistent | inconclusive (B can coexist) |
| false | refuted | consistent |
Falsifier sentence: "If rec-ok=false on the next run, A is false."

## Evidence classification

- **Claim class**: mixed. Source reading covers the decision logic and record format; Orca restore timing and launch argument handling are runtime and unobserved.
- **Evidence class**: source_static plus log_evidence (parent-captured).
- **Runtime check performed?**: no. No command can be run by this worker, and the launch guard blocks Orca calls.
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM).

## Pending probe rows (inert text for the parent; none executed)

- TAB-REC (read-only, no Orca CLI): print the three lines of every file under `${XDG_STATE_HOME:-$HOME/.local/state}/ccsession/orca-tabs/` whose line 2 is the Coordinator worktree path; expected: one record for 2471fb62, plus a count of the others.
- TL-all (read-only, Orca CLI, needs the parent's boundary): `orca terminal list --json`, keep rows of the Coordinator worktree with `connected` not true; expected: whether saved but unconnected tabs appear.
- AL-ARGS (read-only): `orca agent launch --help`, look for an option that forwards extra agent arguments.
- SC-PATH (read-only): `command -v superclaude` under the cron environment (`env -i PATH=/usr/local/bin:/usr/bin:/bin`).
- M1 (read-only, pending from the tasklist): daemon-log creation times of Coordinator terminals against Orca client attach times.

## Alternatives considered

- Lengthen `COORD_GRACE_SECS`: rejected, since restores arrived 2 to 20 hours late (O10).
- Tier 1's `resume <id>` verdict that launches: kept as `wait` only, because the launch path for `--resume` is unverified and a new pane never reopens (ccsession:733-735, :828).
- Change `net.py:44` to `--reuse-session`: a real producer fix for P3, but a different card; tests pin that argv (`tests/asks/test_sentinel_pins.py`, `tests/paid/test_harness.py` per sweep-engine.md:134 and :164).

## Grounding gaps

- Diagnosability verdict: insufficient (see diagnosability-tasklist.md in this folder); no terminal identity or launch result is logged, so every row above is pending.
- Not Read: Orca's restore code and `agent launch` code, the Orca automation run records, and the Coder repo's test harness and wiring. The ironflow-gd workspace is unreachable.
- Line cites in `doc-context.md` for `WORKER-CONTRACT.md` (`:431`, `:326`) are from the installed copy; in this repo's `src/superclaude/core/WORKER-CONTRACT.md` the same rules read at `:442` and `:330`.
