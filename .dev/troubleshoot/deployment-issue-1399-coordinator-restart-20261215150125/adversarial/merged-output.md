<!-- Provenance: Merged by merge-executor from the adversarial pipeline for issue 1399. Base: Variant 3 (root-cause-analyst fix proposal, variant-3-original.md). Incorporated from: Variant 1 (devops-architect) and Variant 2 (system-architect), per refactor-plan.md (CH-01 to CH-10). Changes not made: NM-01 to NM-07. Date: 2026-12-15. -->

# Merged fix proposal (base: fix proposal 3 from root-cause-analyst, calibrated 0.50; incorporates parts of proposals 1 and 2)

## Problem statement

<!-- Source: Base (original) -->
The 22 connected Claude terminals of 2026-12-14T16:40 are 21 old Orca tabs restored in bulk plus one launch by coordinator-ensure (tab `c4bce4dd`, P1, `coordinator-ensure:155`); every tab id except that one was created between 2026-11-30 and 2026-12-13 (daemon.log:10587-10662, tier2-root-cause-analyst-hypothesis.md E1, E2). Each P1 launch adds one permanent tab to Orca's saved set, which Orca replays later; the script counts only `connected == true` (`:65`) and cannot see saved tabs. Neither the script nor the owner's rule can name "the previous session" while about 20 saved tabs, each with its own session, exist. The ccsession tab records are history (pruned only when the conversation is gone, `ccsession:734-772`), so they cannot identify the standing session.

## Proposed change

<!-- Source: Base (original, modified): "read-only" replaced by "read-mostly" and the terms record / marker / tab records fixed (Change #CH-10) -->
Terms used below: the **record** is the standing-coordinator file; the **marker** is the launch marker; **tab records** are the ccsession files.

Record a standing coordinator per project in one small file per project (for example `~/.aidev/coordinator-ensure/standing-<repo>`: standing session id, who started it, when) and let the script launch only once, deciding in a read-mostly `superclaude` verb that the Coder script calls instead of `:117-157`. The verb's only writes are the record, the marker and, when a person runs it, the clear command (see `wait`). The record is not derived from ccsession tab records or from the connected count.

<!-- Source: Base (original, modified): answer list extended; each answer carries the change that modified it (Changes #CH-01, #CH-02, #CH-05, #CH-06, #CH-07) -->
Verb answers:

- `keep`: the standing session is connected, or exactly one coordinator is connected and no record exists (it then records it, only after the identity check under `ambiguous`). <!-- Source: Base (original, modified): extras report added (Change #CH-05) --> When the standing session is connected and more than one Claude terminal is connected in the Coordinator worktree, the answer stays `keep` for the session and also carries `extras:[handles]` for the script to log (the script's current WARN at `coordinator-ensure:125`). Nothing is closed.
- `wait`: a record exists and nothing is connected: never launch, log each run. <!-- Source: Variant 2 (A-001 bound and alert) and Base risks (stale record), Change #CH-06 --> After a bound (default 24 hours, a configured value, to be confirmed by the owner) the script raises one rate-limited alert to a person and still launches nothing. Until the owner sets the bound the alert is off and only the logging stays. A verb subcommand clears the record (person-run only) for a deliberately closed or stale standing session; the same command clears a spent marker (see `create`). When no record exists but saved evidence blocks `create`, the answer is also `wait` or `ambiguous` (see `create`).
- `ambiguous <ids with last-activity time and label>`: no record and more than one connected: no launch; a person names one once. <!-- Source: Shared assumption A-002, Change #CH-07 (a) --> It is also the answer when a first-seen lone connected terminal fails the identity check: before recording a first-seen connected terminal as the standing coordinator, the verb checks that its session is the coordinator (session name `COORD-<Repo>` or the launch prompt) and not an automation, claim or sweep session.
- `unknown`: any unreadable Orca answer or file. <!-- Source: Variant 1 and Variant 2, Change #CH-02 --> The script launches nothing.
- `create`: no record, no coordinator tab, no marker, <!-- Source: Variant 1, Change #CH-01 --> no saved conversation in the Coordinator folder's project entry and no ccsession tab record for the Coordinator worktree folder. These saved-evidence sources are used only to BLOCK `create` (the answer is then `wait` or `ambiguous`); they never identify the standing session (the base rule above is kept). On this host the variant 1 advocate reports 301 saved session files in the Coordinator folder's project entry and 206 tab records naming the Coordinator folder (advocate-reported, not re-read by the parent); without this block the first restart after deployment on an existing workspace would find an empty record and nothing connected and create again. <!-- Source: Variant 1 and shared assumption A-003, Change #CH-07 (b) --> Only `create` may run P1 or P2. The marker is written BEFORE the launch, under the existing lock that the cron run and the boot run share (`/usr/local/bin/aidev-startup:188-198`), so the limit is 1. A failed launch keeps the marker spent: the script logs loudly and never retries by itself, and a person clears the marker with the clear command.

<!-- Source: Base (original, modified): paired Coder change made fail closed with an absolute path (Change #CH-02; path from Variant 1) -->
**Paired Coder change** (in `templates/VSCode-AIDev02/image/bin/coordinator-ensure`, outside this repo): replace `:117-157` with a call to the verb. The script calls the verb by absolute path (cron has no login PATH) and launches nothing when the verb is missing or exits non-zero; it logs that case.

<!-- Source: Base (original, modified): scope statement extended with the ask-net plan and a pointer to the ownership section (Changes #CH-08, #CH-09) -->
On the owner's workspace the first record is 2471fb62, as the owner's acceptance names it. **Not covered:**

- Closing extra tabs stays a person's step (closure clause `src/superclaude/core/WORKER-CONTRACT.md:463`), so a stock of old tabs still replays until closed.
- Resume by id when Orca never restores is not attempted.
- Ask-net (P3, the `net.py:44` flag) stays out of this fix. Plan: finish Sweep Engine cutover step 2 (FU-7, `docs/developer-guide/sweep-engine.md:125,149`); if the job is re-enabled earlier, recreate it with `--reuse-session`. P3 is not claimed as a cause (no `session-created` at an automation time, job `enabled: false`).
- Run ownership of all worktrees is a separate card (section "Ownership of ALL worktrees (separate card)").

Files: new module under `src/superclaude/cli/` (for example `coordinator_standing.py`; the module and verb names are provisional) and its registration, new tests in `tests/cli/` (existing folder), and the Coder script (paired change, outside this repo).

## Evidence

<!-- Source: Base (original) -->
- daemon.log:10587-10662 (17 creations in the 16:39 burst, 5 earlier, total 22), coordinator-ensure.log:369-373, `ebb78f4f` transcript lines 1-14, `coordinator-ensure:65, :123-126, :151-155`, `ccsession:734-772`, tier1-observation O5, O10.

<!-- Source: Variant 1 Evidence (added for Changes #CH-01, #CH-02) -->
- From variant 1: `/usr/local/bin/coordinator-ensure:117-157, :130-142, :155` (the 600 s marker and the P1 launch); `src/superclaude/skills/ccsession-tag/ccsession:734-742, :791, :824, :828`; `ccsession-orca:164-190` (a launch with a prompt never reopens a saved session); tier1-observation O4; behaviour-definitions rows 1 to 3.

<!-- Source: Variant 2 Evidence (added for Changes #CH-08, #CH-09) -->
- From variant 2: `src/superclaude/cli/asks/net.py:44, :87-88` (`--fresh-session`); `relay.py:231-241, :254`; `ccsession:813-839`; `src/superclaude/cli/sweep/ledger.py:75-83`; `WORKER-CONTRACT.md:99-103, 442, 447, 453, 463, 464`; tier1-observation O11.

<!-- Source: Debate transcript, parent verification (supports Change #CH-07 (b)) -->
- Lock sharing, parent-verified in the debate: `/usr/local/bin/aidev-startup:188` defines `aidev_coord_lock="${HOME}/.aidev/coordinator-ensure.lock"`, `:191` runs the cron line under `/usr/bin/flock -n ${aidev_coord_lock}`, and `:198` starts the boot run under the same lock, so the two runs cannot overlap. A failed launch is the script's `bad` branch at `coordinator-ensure:156`.
- Advocate-reported, not re-read by the parent: 301 saved `*.jsonl` files in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/` and 206 tab records under `~/.local/state/ccsession/orca-tabs` whose line 2 is `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (variant 1 advocate).

## Risks

<!-- Source: Base (original) -->
- A headless workspace where Orca never restores would have no coordinator at all (`wait`), where today a launch happens after 10 minutes; that trade-off against R38 (one standing coordinator) is the owner's call.
- A stale record (tab closed on purpose, repo renamed) blocks launches; a person needs a clear-record command and a bound for asking.
- The verb must keep the script's exit 1 for `orchestrator-sandbox` meaningful.
- The fix does not remove the saved-tab stock; the card's own falsifier says the real defect may be missing cleanup of saved tabs.

<!-- Source: Base risks (modified): stale-record risk now answered by Changes #CH-01 and #CH-06; new risks from Changes #CH-01, #CH-02, #CH-06, #CH-07, #CH-08 -->
- Stale record or stale saved evidence (Change #CH-01): a stale record, saved conversation or tab record blocks `create` indefinitely. Mitigation: the clear command and the alert after the bound (Change #CH-06). The bound is the owner's decision; until it is set the alert is off and only the logging stays.
- No verb installed (Change #CH-02): a host where the verb is missing or old gets no coordinator until it is installed (fail closed); the script logs that case.
- Failed launch (Change #CH-07 (b)): the marker stays spent, so a failed launch leaves no coordinator until a person clears the marker. The choice trades a missed creation for no double creation and is flagged as an owner decision.
- Scope creep (Change #CH-08): ownership work runs into Orca limits. It is a separate and optional card.

## Test plan

<!-- Source: Base (original) -->
A fake-Orca test of each answer, and one that pins 2026-12-13: nothing connected, a record present, 30 old tab records present gives `wait`, never `create`.

<!-- Source: Variant 1 Test plan and Variant 2 Test plan, Change #CH-04 -->
Tests go in `tests/cli/` (existing folder): `uv run pytest tests/cli/ -v`. Added to the list above: a contract test that an unparseable Orca answer yields no launch (variant 2), and the sequence "create once, then `wait`" (variant 1).

<!-- Source: Variant 1 Test plan, Change #CH-03 -->
Owner check (done when): restart this workspace and see session 2471fb62 recorded as the standing session and resumed (reconnected) with exactly one coordinator terminal.

## Ownership of ALL worktrees (separate card)

<!-- Source: Variant 2 "Problem statement" and "Proposed change" (ownership levels, Run discovery), Change #CH-08; kept out of the session verb per NM-03 -->
The owner's wanted behaviour includes that the coordinator owns ALL worktrees under its Run (REQ-1399002). Dropping it silently would hide an unmet requirement, so it is recorded here as a separate card and not delivered by the session verb above.

Why it is separate: `orca orchestration --help` lists no verb that attaches a worktree or its agent to a Run, and `worker-start --worktree path:<existing>` allows only one agent per worktree (`WORKER-CONTRACT.md:447, :453`).

Levels:

- L0: a read-only consolidation report.
- L1: the resumed coordinator runs `run-current` then `run-use` and records the worktrees it adopts in its run note (existing duty, `WORKER-CONTRACT.md:103`).
- L2: a takeover of a worktree that already has an agent, with a new agent, using the handoff precedent. It needs the owner's go per worktree and the closure clause at `WORKER-CONTRACT.md:463`.
- L3: attaching an existing agent or terminal to a Run without a new agent. This is not possible with today's Orca CLI; it is an owner decision.

Run discovery: take the Run from `run-current`, fall back to `discover_project_run`, and report unknown instead of guessing. Discovery by `COORD-<RepoName>` misses Runs titled "Standing Ironbrain/Ironeye" (a naming gap).

The measured `owned` report (`under_run:[..]` and `not_under_run:[..]`, from `worker-list` and the worktree list) is a separate subcommand. It never gates the session answer: a failed ownership read must not block `keep`, `wait`, `ambiguous`, `unknown` or `create`.

## Out of scope and open decisions

<!-- Source: refactor-plan.md "Open decisions carried to the report" and "Review Status"; no change applies new text beyond these items -->
Owner decisions (not decided by this proposal):

- The alert bound of the `wait` answer (Change #CH-06; default 24 hours proposed, to be confirmed). Until it is set, the alert is off.
- The failed-launch marker rule (Change #CH-07 (b)): a failed launch keeps the marker spent and a person clears it.
- L3 of the ownership card (attach an existing agent or terminal to a Run without a new agent; not possible with today's Orca CLI).
- The trade-off already named in Risks: no launch on a headless workspace where Orca never restores, against R38 (one standing coordinator).

Unverified inputs:

- `orca agent launch` argument forwarding (resume by id).
- Whether saved but unconnected tabs are visible to the script (TL-all).
- The restore trigger (M1-TRIGGER): what makes Orca reopen old tabs and when.
- The diagnosability-tasklist.md rows stay pending.
- The counts of 301 saved session files and 206 tab records are advocate-reported (variant 1 advocate), not re-read by the parent.

Left open by the plan (decide at implementation):

- When `create` is blocked only by saved evidence and no record exists, the plan says the answer is `wait` or `ambiguous` and does not say which.
- The plan lists the marker among the verb's writes and the base has the script write it; who writes the marker on the `create` path is not fixed (the order, before the launch, is fixed).
- Verb and module names are provisional (variant 2 notes a clash with the planned `coordinator` group).

## Documented constraints to honor

<!-- Source: Base (original), verbatim -->
- `~/.claude/WORKER-CONTRACT.md:431`: "Each project (repository) has one coordinator".
- `/usr/local/bin/coordinator-ensure:125`: extras are logged, "close the extras by hand"; no automatic close.
- `~/.claude/WORKER-CONTRACT.md:326`: the coordinator never uses the terminal close command (except the post-merge finish order). (The repo copy reads the same rule at `src/superclaude/core/WORKER-CONTRACT.md:330`, the closure clause at `:463`.)
- `~/.claude/WORKER-CONTRACT.md:103`: after restart or resume the coordinator rebinds with `run-current` / `run-use`.
- Owner memory `orca-restart-only-when-all-work-done.md:11`: "We restart once all work is done. Stop asking me about that."

Re-frame signals:
- The design assumes Orca reopens old coordinator tabs within 600 s of boot; when it reopens them later (or a person reopens them), the cron launch and the reopened tabs are both live, and the script only logs it.
- Coder 531 (resume instead of fresh start) and Coder 552 (duplicate sessions, follow-up of 516) are the open issues that own this behaviour.
- Each live coordinator session carries its own session-only wake cron, so duplicates repeat the same wake messages.
