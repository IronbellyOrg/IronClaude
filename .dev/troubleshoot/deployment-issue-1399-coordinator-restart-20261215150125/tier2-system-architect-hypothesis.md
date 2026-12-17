# Hypothesis: nothing in the system owns "the standing coordinator" (session identity and project Run), so three independent actors each decide alone. The script launches a new session after 600 s (P1), the ask-net job opens its own session (P3), and Orca restores old tabs late (M1). Ownership of all worktrees under one Run has no Orca verb behind it.

**Agent**: troubleshoot-analyst (lens: system-architect)
**Tier**: 2
**Timestamp**: 2026-12-15T15:10:56Z
**Cause class**: Other (a missing owner of identity and ownership across a repo boundary), with Race / concurrency as the trigger
**Claim class**: `mixed` (doc_contract and static_defect for the boundary and the Run rule; runtime_behavior for Orca's restore timing)
**Evidence class**: `source_static` plus `log_evidence` (parent-captured O4, O5, O10)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts. `coordinator-ensure:16-20` and `docs/user-guide/ccsession.md:108` assume Orca reopens the old tab within the wait. `WORKER-CONTRACT.md:442` limits ownership to watcher-claimed issues, while the owner asks for all worktrees.
runs-in=/usr/local/bin/coordinator-ensure:155 @ cron of the IronClaude workspace (P1; P3 @ the Orca automation scheduler; M1 @ Orca runtime)

<!-- persisted by the parent; the worker's own Timestamp line (2026-12-15T15:20:00Z) was later than the card's mtime + 5 min and was replaced with the parent's date -u value (rule A3/C5, timestamp_invalid) -->

## Claim

The restart problem is not one wrong number. No component stores which session is the standing coordinator of a project, and none stores which Run it owns. The script (P1, `coordinator-ensure:155`) counts connected terminals by worktree only (`:65`), so it cannot tell "the one coordinator" from any other Claude tab. The only Orca-side link between a worktree and a Run that this repo reads is a worker's `resource.worktreeId` (`sweep/ledger.py:75-83`), and that link comes from `worker-start`. The smallest fix keeps the decision and the identity record in a read-mostly `superclaude` verb that the Coder script calls. It treats "own all worktrees" as a measured, reported state plus an owner-approved adoption step, because today's Orca CLI has no attach verb.

## Evidence

- E1 `coordinator-ensure:65, :123-126, :140-142, :155`. Counting is by worktree only, more than one session only logs WARN, the grace is 600 s, and the launch always carries `--prompt`. P1 is `surviving=yes` and observed (log "starting one" 2026-12-13T20:40:02Z, session 2471fb62 first entry 20:40:43Z, O4 and O10). P2 (`:102`) did not fire (no "creating" line). P3 (`net.py:44`) is undetermined (job disabled, run record not read).
- E2 `ccsession:734, :813-839`. Tab records are one file per Orca pane (`~/.local/state/ccsession/orca-tabs/<pane key>`: session id, folder, handle). A session is reopened only when Orca relaunches that same pane. A launch from outside makes a new pane and so a fresh session. behaviour-definition: row 1 (fetched from source). Result: the script cannot resume from outside Orca. It can only refrain from launching, or Orca needs a verb it lacks (probe `orca-terminal-resume-verb`).
- E3 Run ownership, from source. `WORKER-CONTRACT.md:101-103` give one Run per project and `run-current` then `run-use` after a restart. `:442` gives ownership of watcher-claimed issues only, and `:464` rebinds to the last open handoff's Run. `relay.py:254` says the lookup "Never creates or binds a Run". No `superclaude coordinator` group exists in `src/superclaude/cli` (grep for `wake-check` found none), so the coordinator skill's verbs are unbuilt. `WORKER-CONTRACT.md:99` says a terminal reads only the inbox of the Run it is bound to, so `run-use` binds a terminal, not a worktree.
- E4 What "under a Run" can mean today. `WORKER-CONTRACT.md:447` shows `worker-start --worktree path:<exact path>` taking an existing worktree, and `:453` (H4) allows only one agent there (a foreign agent gives `blocked:foreign-agent`). So the only attach is a new agent started in that worktree, which is a takeover when an agent already runs there. This matches the precedent Run `run_194a4f5c4a71` ("take over the agents ... via handoff", from analysis F5, not re-checked). `accuracy-check.md` row 14 and O11 found no other verb in `orca orchestration --help`.
- E5 `net.py:87-88`. `install_net` returns `exists` and never edits a live job. Switching `--fresh-session` to `--reuse-session` at `:44` therefore changes only a job created afterwards. The live job keeps `reuseSession:false` (O11). Even with reuse, that session is a second connected terminal under `:65`.
- behaviour-definition: row 2 and row 3 (Orca `agent launch --prompt` opens a new tab; Orca restores saved tabs late): both `recalled, not load-bearing`.

## Proposed Fix

Add one new module, `superclaude coordinator-ensure decide --project <repo> --state-dir <dir>`. The name is provisional and must not clash with the planned `coordinator` group. It reads Orca JSON (terminal, worktree and `worker-list --run`) and the ccsession tab files. It prints one JSON object per project:

- `session`: `keep | extras:[handles] | wait-restore:<id> | create`.
- `standing_id`: first set when exactly one connected coordinator is seen. `create` is allowed only while no standing id exists, which gives the hard limit of 1 and then re-use.
- `owned`: `under_run:[..]` and `not_under_run:[..]`, measured by `worker-list` and the worktree list.

The one write is the standing-id file in `--state-dir`, which is the automation's own state, not Orca. The command never launches, closes or binds anything. It fails closed: a read error or an unparseable answer means no launch.

Paired Coder change (outside this repo): replace `coordinator-ensure:117-157` with a call to the verb. `keep` does nothing, `extras` logs handles, `wait-restore` logs loudly after a bound and never launches, and `create` keeps the P1 launch. P2 (`:102`) stays, because it only runs when the worktree is absent. Close Coder 516, 531 and 552 together with the Coder PR. This repo's single branch carries the verb, its tests and a documented JSON contract, and the Coder test-82 fake-orca test pins the same shape.

Ownership, as the verb and one rule can honestly deliver it:

- (L0) A read-only consolidation report, possible today.
- (L1) After restart the resumed coordinator runs `run-current` then `run-use` (existing duty, `:103`) and records the worktrees it adopts in its run note.
- (L2) A takeover of a worktree that already has an agent is the handoff precedent. It starts a new agent and retires the old one, so it needs the owner's go per worktree and the closure clause at `WORKER-CONTRACT.md:463`.
- (L3) Attaching an existing agent or terminal to a Run without a new agent is not possible with today's Orca CLI. This is an owner decision: accept L0 to L2 as "owning", or ask for an Orca feature.

Ask-net (P3), kept out of this fix: finish Sweep Engine cutover step 2 (FU-7, `sweep-engine.md:125,149`), which removes the Claude session. Until then do not re-enable the job. If it is re-enabled sooner, delete and recreate it with `--reuse-session`, and make `decide` skip the automation's session by id.

Files to change:
- `src/superclaude/cli/` (new verb module and registration)
- `tests/coordinator_ensure/` (new)
- `src/superclaude/core/WORKER-CONTRACT.md` (restart and ownership rule)
- `templates/VSCode-AIDev02/image/bin/coordinator-ensure` in the Coder repo (paired change, outside this repo)

Tests: `tests/coordinator_ensure/` covering one case per `session` answer, the 2026-12-13 shape (zero connected, standing id present gives `wait-restore`, never `create`), and the `under_run` measurement on a fake `worker-list`. Add a contract test that an unparseable Orca answer yields no launch.

## Confidence

Self-reported confidence: 0.5. Self-capped below 0.65 because the claim is runtime_behavior on source and log evidence only.

Per-dimension self-assessment:
- Evidence grounding: 0.5 — the script, the Run rule, the ledger link and the tab-file format are read from source; the Orca restore (M1) is inferred.
- Runtime check: 0.5 — no executed reproducer; O4, O5 and O10 are parent-captured logs.
- Symptom coverage: 0.5 — covers no-resume, pile-up and the ownership gap; about 13 of the 22 terminals are unidentified and `wait-restore` does not itself resume.
- Reproducibility fit: 0.5 — only this host is observable; ironflow-gd is not reachable.
- Fix directness: 0.5 — the decision and identity part is direct; the resume and L3 parts depend on unverified Orca verbs.
- Domain coherence: 1.0 — the log, producers, source and contract agree.

## Risks

- `wait-restore` can leave a host with no coordinator if Orca never restores the pane. Mitigation: an alert after a bound, never a silent launch. A true resume needs an Orca verb (probes `orca-terminal-resume-verb` and `orca-agent-launch-extra-args`).
- A wrong standing id would pin the wrong session. The coordinator folder holds 301 session files. Key on the pane's tab file and the saved session, never on the title (`COORD-Ironclaude-2`, case-sensitive tests at `:73-74`).
- Run discovery by `COORD-<RepoName>` (`relay.py:231-241`) misses Runs titled "Standing Ironbrain/Ironeye" (analysis F6, recalled). The verb must take the Run from `run-current`, falling back to `discover_project_run`, and report an unknown Run instead of guessing.
- Version skew: the Coder image may run before `superclaude` is installed. A missing verb must mean no launch, which differs from today's behaviour.
- The script already exits 1 each run for `orchestrator-sandbox` (O11). Keep that code meaningful.

## If I'm wrong, it's probably because...

Orca's late restore is the single root cause, so a verb that only waits adds nothing over letting the 600 s grace be long, and the real fix lives in Orca (restore at boot, or a resume verb).

## Falsification standard

On a disposable workspace, restart and capture two things: the daemon-log times of the tab restore and of any launch, and the `decide` output at each 5-minute tick. If Orca restores the standing pane within 600 s on every restart and P1 still launched, the "no owner of identity" claim is wrong and the race account is the cause. If `orca orchestration --help` or `worker-start --help` shows a verb that attaches an existing worktree or agent to a Run, the L3 "not possible" statement is false.

## Evidence classification

- **Claim class**: mixed. Source reading settles the boundary and the Run rule. Orca timing and the verbs are runtime.
- **Evidence class**: source_static plus log_evidence. Orca behaviour is `recalled, not load-bearing` (rows 2 and 3 of behaviour-definitions.md). Probe names: `orca-restore-timing (M1)`, `orca-worker-start-existing-worktree-with-agent`, `orca-terminal-resume-verb`, `orca-agent-launch-extra-args`.
- **Runtime check performed?**: no. This session cannot run commands or Orca, and the launch guard blocks the Orca CLI.
- **If REFUTE verdict**: not applicable (AFFIRM).

## Alternatives considered

- Lengthen `COORD_GRACE_SECS`: rejected. Restores came 2 to 20 hours late, so any bound still launches eventually.
- Close extras automatically: rejected here. It is destructive and needs the owner's go (closure clause `WORKER-CONTRACT.md:463`).
- Change `net.py:44` only: rejected as the fix. The live job is not edited (E5), and the session still counts at `:65`.

## Grounding gaps

- Diagnosability verdict: insufficient (S5). No terminal identity or launch result is logged, so see diagnosability-context.md.
- The brief's line cites do not match this repo's copy of the contract. The "terminal close" restriction at `:326` is, in this repo, standing order O5, and the closure clause is at `:463`. "Each project has one coordinator" is at `:442`, not `:431`. The doc-context cites came from the installed `~/.claude` copy.
- Not read: Orca's restore and launch code, the automation run record, ironflow-gd, the Coder test-82 file, and the `run_194a4f5c4a71` Run itself.
- Claude's tab-file directory (`~/.local/state/ccsession/orca-tabs`) was read as source only. Its contents on this host were not listed.
