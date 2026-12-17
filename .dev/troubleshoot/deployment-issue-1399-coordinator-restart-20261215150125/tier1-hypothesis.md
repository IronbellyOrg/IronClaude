# Hypothesis: coordinator-ensure's only resume plan is "wait 600 s and hope Orca reopens the old tab"; when the wait ends its launch (with a prompt) always makes a new session, and nothing limits or identifies sessions, so late Orca restores pile up beside it

**Agent**: root-cause-analyst (run as troubleshoot-analyst)
**Tier**: 1
**Timestamp**: 2026-12-15T15:07:20Z
**Cause class**: Race / concurrency (a fixed 600 s grace racing an unobserved Orca tab restore), plus a missing capability (no resume path, no ownership step)
**Claim class**: `mixed` (static_defect for the decision logic, runtime_behavior for the Orca restore timing)
**Evidence class**: `log_evidence` (script log, session-file timestamps) plus `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts (script header :16-20 and `docs/user-guide/ccsession.md:108` assume Orca reopens the old tab within the wait; the log shows it did not on 2026-12-13 and the old tabs came back 2 to 20 hours later)
runs-in=/usr/local/bin/coordinator-ensure:155 @ cron of the IronClaude workspace

## Claim

After a restart, coordinator-ensure has no way to resume a session. Its only options are to wait (`:140-142`, 600 s) or to start a new session with `orca agent launch ... --prompt` (P1, `:155`). A launch with a prompt never reopens a saved session. Orca restored the old tabs on its own schedule, which was later than the wait: the log shows the 2026-12-13T20:25Z restart without a restore, a fresh launch at 20:40:02Z, and old sessions returning at 22:41, 01:53 and 16:39. The script counts every connected Claude terminal in the worktree (`:65`) and only logs a warning when there is more than one (`:125`), so "one session, re-used" is never enforced.

## Evidence

- P1 produced session 2471fb62. The log has "starting one" at 2026-12-13T20:40:02Z (tier1-observation O4). The session file has its first entry at 20:40:43Z (O10, "new"). The terminal label `Coordinator-1213-204041-06d1` matches (O6). P1 also produced e6c99219 and 91622ea9 on 2026-12-09, created 43 to 44 s after the launches at 07:15:02Z and 21:00:03Z (O10).
- P1 did not produce the later sessions: there is no "starting one" after 20:40:02Z (wave1_6-branch-A). The count then rose 1, 2, 3, 5, 22 (O5), and O10 matches those steps to old session files resumed at 22:41 (5aea13b8), 01:53 (7e40406f, 4012d9d6) and 16:39:20 (8b7ede81, 91622ea9, e6c99219). I attribute those to Orca's own restore (M1). That attribution is inferred, not observed (O9 says when a tab comes back is UNVERIFIED).
- `src/superclaude/skills/ccsession-tag/ccsession-orca:164-190`: a reopen only happens for a relaunch with only Orca's own options; any positional argument sets `plain=0`. `ccsession:828` requires a different terminal handle on the same pane key. behaviour-definition: row 1 (fetched from source). `orca agent launch --help` has no resume option (O11). behaviour-definition: row 2 (that `agent launch --prompt` opens a new tab: recalled, not load-bearing; supported by the observed new session 2471fb62).
- `/usr/local/bin/coordinator-ensure:65` counts connected Claude terminals by worktree only; `:123-126` has a WARN branch that starts nothing and closes nothing; `:73-74` does a case-sensitive title test while the live title is `COORD-Ironclaude-2` (O11).
- behaviour-definition: row 3 (Orca restores saved tabs late: recalled, not load-bearing; the M1 probe row is pending).

## Producers and the three parts

- (1) Resume vs fresh, duplicates. P1 (coordinator-ensure:155) gave the fresh session (observed). P2 (coordinator-ensure:102) did not fire: no "creating" line in either log. M1 (Orca restore) gave the later duplicates (inferred). The sessions behind the count of 22 are only partly identified: six old sessions are matched, ebb78f4f (new, 14 lines, 2026-12-14T00:33:20Z) has no producer, and the other connected terminals have no session-file entries (O10), so they are undetermined.
- (2) Ask-net automation (P3, `src/superclaude/cli/asks/net.py:44`). `--fresh-session` is the opposite of the owner's rule and `--reuse-session` exists (O11). Whether P3 produced any observed session is undetermined: the job is `enabled:false` here, `lastRunAt` 20:26:28Z is before P1's launch, and the run record has not been read (row P3-exact pending). Even with `--reuse-session` the automation session sits in the Coordinator worktree as a second connected terminal counted by `:65`, so `--reuse-session` alone cannot give a worktree total of 1.
- (3) Ownership of ALL worktrees under one Run. The mechanism is missing. `WORKER-CONTRACT.md:99-108` says one Run per project and `run-current` then `run-use` after a restart, and says nothing about putting worktrees under it; `:442` gives ownership of watcher-claimed issues only; `relay.py:254` says the relay "Never creates or binds a Run"; `orca orchestration --help` lists no verb that attaches a worktree to a Run (O11). Run membership of the 40 worktrees is not observed.

## Proposed Fix

Move the "which coordinator session is this" decision out of the Coder shell script into one read-only `superclaude` verb in this repo, for example `superclaude coordinator-ensure decide`.

- Input: the Orca terminal-list and worktree-list JSON, plus the ccsession tab records (a record's first line is the session id and its third line the terminal handle, `ccsession:824`).
- Output, one answer per project: `keep` (exactly one connected COORD session), `extras <handles>` (more than one; list them, close nothing), `resume <session-id>` (none connected, a saved standing session exists), or `create` (none ever existed).
- Rule: the verb records the standing session id the first time it sees exactly one connected coordinator, and then re-uses that id.
- Paired Coder change (`templates/VSCode-AIDev02/image/bin/coordinator-ensure`, outside this repo): replace `:117-157` (the 600 s marker, the `agent launch`, the WARN-only branch) with a call to the verb. `keep` leaves the project alone, `extras` logs the handles, `create` keeps the P1/P2 launch, and `resume` must not launch with a prompt.
- Open gap: the way to start `ccsession-orca --resume <id>` in a new Orca terminal is not verified. Until a probe confirms it, the script logs `resume <id>` and waits.

The verb does not close tabs: that is destructive, needs the owner's approval, and `WORKER-CONTRACT.md:326` restricts the coordinator's use of terminal close. The one-line `--reuse-session` change in `net.py:44` and the Run-ownership mechanism are separate cards; this card does not claim to fix them.

Files to change:
- `src/superclaude/cli/` (new read-only verb, module for the decision) plus its registration
- `/usr/local/bin/coordinator-ensure` source in the Coder repo (paired change, outside this repo)

Tests: a fake-Orca test of each answer, and one test that pins the 2026-12-13 shape (zero connected terminals, a saved tab record present gives `resume`, never `create`).

## Confidence

Self-reported confidence: 0.55. This is a mixed claim, and the Orca restore timing rests on counts and daemon-log inference, so the card self-caps below 0.65 for runtime behaviour.

Per-dimension self-assessment:
- Evidence grounding: 0.5 — P1 and the script logic are firmly cited; the Orca restore (M1) is inferred.
- Runtime check: 0.5 — no executed reproducer; log lines and session-file times are parent-captured; P1-exact is pending.
- Symptom coverage: 0.5 — covers the non-resume and the duplicate growth; 13 or more of the 22 terminals are unidentified and part (3) has no mechanism.
- Reproducibility fit: 0.5 — the failing workspace (ironflow-gd) is unreachable; only this host's log was read.
- Fix directness: 0.5 — the decision change is clear; the resume-by-id path is unverified.
- Domain coherence: 1.0 — the log, the producer menu and the source agree.

## Risks

- Waiting on `resume` could leave a host with no coordinator if Orca never restores and no resume path exists. Mitigation: after a longer bound, log loudly and ask a person; do not launch silently.
- A wrong "standing session" record could resume the wrong session; 301 session files exist in the Coordinator folder.
- The verb depends on the ccsession tab-record format, and the title test is case-sensitive (`COORD-Ironclaude-2`).
- The script already exits 1 each run for `orchestrator-sandbox` (O11); keep that exit code meaningful.

## If I'm wrong, it's probably because...

Orca's late restore is the single root cause (for example because it restores only when a desktop client attaches), and the script's fresh launch is a harmless side effect, so the right fix would be to make the script wait on Orca's restore state, not to add resume logic.

## Falsification standard

Probe P1-exact on a disposable workspace: `orca agent launch ... --prompt` in a worktree that has a saved Claude tab; if the new terminal's session id equals the saved one, "a prompt launch cannot resume" is false. Also: if the daemon log shows the old tab restored inside 600 s after a restart and the script still launched a second session, the grace-race account is wrong.

## Evidence classification

- **Claim class**: mixed — source reading covers the decision logic; Orca restore timing is runtime and unobserved.
- **Evidence class**: log_evidence plus source_static.
- **Runtime check performed?**: no — the launch guard blocks Orca commands, so rows P1-exact, P1-ref and P3-exact are pending (need the owner's go, mutating).
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM). Not inspected: the Orca automation run records, ironflow-gd, Orca's restore code.

## Alternatives considered

- P3 (the ask-net automation) as the main source of duplicates: undetermined; the job is disabled here and matters only where it is enabled and the precheck passes.
- Lengthening `COORD_GRACE_SECS`: rejected; restores arrived 2 to 20 hours late, and a longer wait still launches a fresh session eventually.

## Grounding gaps

- Diagnosability verdict: insufficient (S5). No terminal identity or launch result is logged, so "old tab vs new launch" is inferred. See diagnosability-context.md.
- wave1_6-branch-B notes that seven of the 13 terminals created at 2026-12-14T16:39:14 have commandLength 70 with no spawn-admission, the same signature as the P1 launch at daemon line 10577; P1 did not log a launch then, so the signature is not a producer id.
- Not read: the Orca run records of the automation, Orca's restore code, and the owner's other workspace (ironflow-gd).
- The "40 worktrees, 6 with a connected Claude terminal" count and Run `run_194a4f5c4a71` from the earlier analysis (leads F5 and F6) were not re-checked.
