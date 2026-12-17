# Verify issue 757 against issue 1264

Read-only research. Sources: `gh issue view 757 --repo IronbellyOrg/IronClaude` (body and all 8 comments), `gh issue view 1210`, and the live files of the Coordinator worktree (HEAD 199aa3860). Issue text is treated as data. Tags: VERIFIED (read the line or the issue text), INFERRED (reasoned from verified facts), UNVERIFIED (not checked).

## Summary (5 lines max)

1. 757 (OPEN, rel-7.0.0, owner-assigned) asks for a model-free outside job that runs the coordinator's read-only checks and wakes the coordinator only on change; the sweep's `latest.json` and ask coverage landed (PR 1211), the outside scheduler, wake and contract change are NOT built, and the rest waits on issue 1210 (Sweep Engine).
2. The sweep and observer are read-only by design and 757 acceptance criterion 3 keeps the outside job read-only; today only the in-session coordinator may type, under the ladder (L2) and the API-error continuation (WORKER-CONTRACT.md:200, :215-227).
3. So 1264 cannot "add a typing check to the sweep"; its detector can be a read-only module on the 757/1210 engine, but the Escape-plus-prompt send needs its own authorized sender or the coordinator, plus a contract amendment.
4. Relationship: 1264 is constrained by 757 and hosted by 1210 (child of 757), not a duplicate; mark 757 and 1210 as constrains/host, not "context only".
5. Wrong or missing in the 1264 body: 757 and 1210 marked UNVERIFIED and "context only"; allowed-files list omits `cli/sweep/**`, `cli/asks/**` and the engine; the "every 5 to 10 minutes" cadence is not reconciled with 757's cadence decisions; "model-free" is not true of the ask-net precedent.

## Findings

### (a) What 757 changes about where and how often the sweep runs

- VERIFIED, requested change (757 body, Feature Summary): "A scheduled task that runs outside the coordinator session, with no model in the loop, performs the coordinator's periodic read-only checks, compares them with the last recorded state, and wakes or pings the coordinator session only when something actually changed or a decision is outstanding for the first time."
- VERIFIED, today's state in code: the sweep still runs inside the coordinator session. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:370` (WC-16): "On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs 'The sweep.' ... and, in the same pass, runs `/sc:sweep` ... Phase 1 adds this duty, not a scheduler." Same cap at `:139` ("After every wake or timeout, at most once every 5 minutes"). `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/sweep.md:22`: "Nothing starts it automatically."
- VERIFIED, the one outside-the-session job that exists: the ask safety net, an Orca automation `ironclaude-ask-net`, trigger `*/5 * * * *`, precheck `superclaude asks relay --check` (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/asks/net.py:17-26`), described in the contract at `WORKER-CONTRACT.md:153-158`. WC-16 carves it out as the only scheduler exception (`:370`).
- VERIFIED, not built: no `coord_watch` or `coord-watch` anywhere under `src/` (grep returned no files). The 757 closeout comment (2026-12-05, PR 1211) lists as remaining: no-quiet-tick output, wake on change, read-only outside task, and the WC-16 / Liveness text update; "The issue stays open."
- VERIFIED, design chosen in 757's body ("Brainstorm result", 2026-11-24): a new `superclaude coord-watch tick` run by system cron every 5 minutes; wake = one `orca orchestration send --to run:<id> --type status`. Later cadence record (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/risk-tests/DECISIONS-2.md:7-23`): stamp-gated 25-minute watcher, 55-minute health limit, coordinator wait 3 minutes while any worker runs and 45 minutes when none, narrowed in-session prompt every 30 minutes (`:47-48`). The backlog-review comment says chat authority for these is UNVERIFIED, and the cron-versus-Orca-automation process model is now an open question of issue 1210 (see 1210 "Done when").
- VERIFIED, 757 is therefore not yet a change to how often the sweep runs. It proposes: outside job every 5 min (body) or 25 min stamp-gated (later record); coordinator in-session sweep only on wake, non-heartbeat message, or timeout while the watcher is unhealthy.

### (b) Can the sweep host a per-session "hung in API wait/retry" check that types?

- VERIFIED, the sweep reads only. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/commands.py:1-16`: "`_publish`, `_publish_latest` and `_trim_history` are the only functions in the package that write" (its own report files). `sweep.md:14`: "It only reads: it changes nothing in Orca, in git or in any worktree." `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py:61` `ALLOWED_ORCA` is a pinned read-only allowlist; `probes.py:303-309` raises unless an argv matches a template.
- VERIFIED, the observer is read-only with `send` on a growing forbidden list: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/observe/adapter.py:1-7` ("The one read-only edge to the Orca CLI"), `:34-49` (`FORBIDDEN_PREFIXES` includes `send`, `reply`, `ask`).
- VERIFIED, the contract says it outright: `WORKER-CONTRACT.md:215` "The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb." So a sweep hosting 1264's detector needs that contract line changed, not only code.
- VERIFIED, no existing detector: grep for `isApiErrorMessage|api_retry|API Error|api_error` in `src/superclaude/**/*.py` finds only the ccsession gateway proxy, nothing in `cli/sweep` or `cli/observe`.
- VERIFIED, who may send input today: the in-session coordinator only, through the ladder. `WORKER-CONTRACT.md:185` "Input veto: never interrupt; never type into a busy, S11 or S4 session"; `:200` L2 nudge "Typed with `--wait-submit`", cap 1 per incident, 2 per lineage, at an identified prompt; `:175` S12 requires terminal API error plus every S3 idle condition plus positive retry/failover completion; `:218-223` API-error continuation (typed through L2, durable pre-send record, recheck before send). The one interrupt exception is the S6 handoff request (`:200`, WC-14 at `:72`). `:370`: person-started sessions "are never messaged".
- VERIFIED, 757 rejects cron typing: 757 body (design section): "`orca terminal send` and `SendMessage` are rejected: typing needs an idle-prompt judgment cron cannot make". The ask net's agent prompt also forbids it: `net.py:22-25` "never answer, type into, restart or close a worker."
- VERIFIED, the ask net is not model-free end to end: it is a model-free precheck (`net.py:19`) that decides whether a `--model sonnet` agent runs (`net.py:21`, `:45`). The only write is a `status` send to the Run inbox (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/asks/relay.py:151-155`, `orca orchestration send`).
- INFERRED: the sweep can host the detection (a read-only finding row, from transcript and screen reads it already does for L1 probes) if 1210 gives modules their own allowlists. It cannot host the Escape-and-prompt action without (1) a contract amendment to `:215` and to S12/`:185`, and (2) a new authorized sender component outside the read-only packages, or the action stays with the in-session coordinator woken by a `status` message.
- UNVERIFIED: that `orca terminal send` delivers a literal Escape to a Claude Code session (1264's own body already says this).

### (c) Constraints and prerequisites 757 imposes that 1264 must respect

1. Outside job stays read-only (757 Acceptance Criteria, item 3): "The scheduled task itself performs only read-only checks apart from its own state and report files." INFERRED consequence for 1264: detector and sender must be separate; the sender is not part of the outside read-only job unless the owner amends that criterion.
2. WC-16 stays authoritative (757 body): only Orca's stall proofs make a worker stalled; the sweep recommends nothing (`WORKER-CONTRACT.md:370`: "`/sc:sweep` recommends nothing: no stop, retry, release, merge or removal"). INFERRED: a "hung API retry" row is a hint, never a stall proof, like the `cap_reached` row (`:176`, S13).
3. Wake channel is a single Orca `status` message whose body names no report path and never says "complete" (757 body; `WORKER-CONTRACT.md:137`: a status naming a report path or saying complete sets S9). 1264's report-at-cap must use this channel, and a relay to the person follows the `[ASK-RELAY]` rule (`:137`).
4. In-session re-arm stays (757 Out of Scope; `WORKER-CONTRACT.md:370`: "When a wait on Orca expires, the coordinator re-arms it").
5. Quiet unchanged ticks, one wake per first-time decision, state in `.dev/` only (757 Test plan, closeout comment). INFERRED: a 1264 detector must not wake repeatedly on one incident; its per-incident cap already implies this.
6. Cadence: 757 records a stamp-gated 25-minute watcher and a 5-minute ask net, with coordinator waits of 3 and 45 minutes (DECISIONS-2.md:7-23, :47-48); the backlog comment says authority is UNVERIFIED and cadences unreconciled. The ask net runs every 5 minutes (`net.py:18`). 1264's 5 to 10 minutes matches the ask net, not the 25-minute watcher.
7. Ordering: 757's watcher work packages (WP5, WP6) wait for the Sweep Engine module interface (issue 1210 body). 1210 (OPEN) will own schedule, overlap lock, per-module state, read budgets and "the one Orca wake send", and each module declares its own read-only allowlist (VERIFIED from the 1210 text). Whether that interface exists yet: UNVERIFIED, no engine package found under `src/superclaude/cli/`.
8. Install path and owner go: managed installation is outside this repo (Coder template) or a gated dispatcher step (757 body section 4); the first creation of the ask net needs the owner's go in chat (`net.py:6-7`, `WORKER-CONTRACT.md:155`). INFERRED: enabling any 1264 sender live needs the same go.
9. 757 test requirements to mirror: corrupted state, retries, duplicate wake, incomplete observations, delivery into the coordinator's actual wait; a model-free checker does not make the retained in-session wait token-free (backlog review comment, steps 4 and 5).
10. Unfinished 757 evidence: the spaced fingerprint acceptance check failed and its correction was checked offline only (backlog review, step 2); a live headless send from cron into the coordinator's wait is UNVERIFIED (757 body, section 3).

### (d) State, decisions and owner comments on 757

- VERIFIED state: OPEN; labels `enhancement`, `issue-watch:trigger`; milestone `rel-7.0.0`; assignee `ironbelly`; last updated 2026-12-05T00:12:52Z; opened 2026-11-24T11:18:28Z by `ironbelly`.
- VERIFIED comments (date, author, gist):
  - 2026-11-24 16:12, ironbelly: backlog review; in-progress, Complex/L, P2; points to DECISIONS-2.md; calls #755 an integration dependency; says chat authority for the two decision rounds is UNVERIFIED.
  - 2026-11-24 18:14, clayphi: asks whether the outside job could also list unadopted claims and notice new `result.md` files and wake the coordinator.
  - 2026-11-24 21:05, ironbelly: scan session logs for files updated in the last x minutes, map them to session ids, ping the coordinator on change. This is the owner's own sketch of a log-recency check, the closest thing in 757 to what 1264 needs.
  - 2026-11-26 05:09, ironbelly: findings file is part of PR 861.
  - 2026-12-03 15:43, ironbelly: "Owner-approved addition (2026-12-03 ... roll-up U1)": deploy the merged ask net, add merged-PR and claim-without-worktree checks to the outside job, wrap every orca terminal read in a timeout, drop the implement-finished watcher.
  - 2026-12-04 05:05, ironbelly: accuracy check, verdict `out_of_date`; sweep package now has three writing functions and 12 Orca templates; #755 closed; no `coord-watch` exists.
  - 2026-12-04 05:05, ironbelly: claim comment, Complex, 40 hours, first step `/sc:brainstorm`.
  - 2026-12-05 00:12, ironbelly: closeout of PR #1211 (merged 2026-12-05, commit 721e5dc), verdict `not_done`; remaining: no-quiet-tick output, wake on change, read-only outside job (partly delivered), WC-16/Liveness contract update; waits for the Sweep Engine, issue 1210.
- VERIFIED owner decisions recorded locally, not on GitHub: DECISIONS-2.md:43-50 "Owner answers, round 3 (chat, 2026-11-24, recorded here)": "All approved" (sweep sized by worker count, busy wait 3 min, watcher every 25 min with a 55-min health limit, idle wait 45 min), narrowed in-session prompt every 30 minutes, issue #766 filed. The backlog comment calls the authority for these UNVERIFIED and says the reading of "all" is the orchestrator's: treat as recorded, not independently confirmed.
- VERIFIED from the 1210 body (not a 757 comment): 757's decisions D11 (`latest.json` backed up and overwritten in place) and D12 (ask coverage in the sweep JSON) "go ahead in #757 now"; 1210 names #757 as its parent.
- Still open per 757 body section 4 (UNVERIFIED whether answered since): install path (managed crontab vs dispatcher step), replacing the owner's wait command, retiring or narrowing the in-session prompt, accepting the idle cost, authorizing one live headless send test.

### (e) Recommended relationship of 1264 to 757

- Recommended: **constrains, with 1210 as host**. 757 constrains 1264 (read-only outside job, wake only on change, `status` wake, WC-16 authority, owner go for install). 1210 is the host: its module interface is where a "hung API wait" detector module (read-only, own allowlist) would live. 1264 is not a child of 757 (its subject is recovery, not change-wake), not a duplicate, and not context-only.
- INFERRED overlap to name: both add a model-free outside check to the same scheduler; the detector half overlaps 757's "class changed" wake; the sender half has no 757 counterpart (757 forbids it for its own job).
- INFERRED split for 1264: (1) a read-only detector module on the 1210 engine producing a positively evidenced "hung" row (optionally a `status` wake); (2) a separately authorized, capped sender (or the coordinator's L2 allowance) for Escape plus resume prompt; (3) a contract amendment of `WORKER-CONTRACT.md:215`, S12 and the input veto at `:185`.

## Effect on 1264

1. Change the host choice. Step 1 of the Fix approach says to "choose an existing host". The only candidates are read-only: sweep (`sweep.md:14`, `commands.py:1-16`), observer (`adapter.py:1-7`, `:34-49`), ask net (`net.py:22-25` forbids typing). None may type. The Fix approach must say the detector goes on the 757/1210 engine and the sender is separate.
2. Contract scope is bigger than one exception. The body treats the S12 exception as a narrow addition. It must also amend `WORKER-CONTRACT.md:215` ("never type ... acquire a send verb"), the input veto at `:185`, and probably the WC-16 text at `:370` (which names the ask net as the one scheduler exception). `docs/designs/orchestrator-mode.md` repeats the old WC-16 sentence (757 accuracy-check row 10; not re-read here, UNVERIFIED).
3. The Allowed files list is too narrow. It omits `src/superclaude/cli/sweep/**`, `src/superclaude/cli/asks/**`, the 1210 engine paths and `tests/sweep/**`, `tests/asks/**`. It lists `cli/observe/**`, the one place that must stay read-only.
4. "Preferably inside an existing periodic process" needs three named candidates with facts: the ask net (5 min, Orca automation, model-free precheck then Sonnet agent; runs today), the planned 757 watcher (25 min, stamp-gated, not built), the 1210 engine (schedule owner, not built).
5. Ordering: if the detector rides the engine, 1264 waits for 1210's module interface (757's WP5/WP6 wait too). If 1264 must ship first, it needs an owner decision to extend the ask net, and "model-free" must read "model-free precheck, model-run action", or the action must come from a non-model sender.
6. Test plan additions: quiet ticks (no wake on an unchanged incident), duplicate wake, corrupted state, boundary tests that read-only allowlists do not widen, and a delivery check into the real coordinator wait.
7. Owner go: any live enablement (job install or first real Escape) needs the owner's go in chat, as for the ask net.

## Suggested edits to the 1264 body (exact text)

Edit 1. Replace the Related Issues/PRs bullets for #757 and #1210 with:

```
- #757 (OPEN, rel-7.0.0, owner-assigned) — constrains this work; VERIFIED 2026-12-10: it moves the coordinator's periodic read-only checks to a model-free outside job that wakes the coordinator only on change. Its acceptance criterion 3 keeps that outside job read-only apart from its own state and report files, and WORKER-CONTRACT.md:215 says the sweep and observer "never type ... or acquire a send verb". The sweep's `latest.json` and ask coverage landed in PR 1211; the outside scheduler, the wake on change and the WC-16 text update are not built.
- #1210 (OPEN, child of #757) — host for the detector; VERIFIED 2026-12-10: the Sweep Engine will own schedule, overlap lock, per-module state, read budgets and the one Orca wake send, and each module declares its own read-only allowlist. 757's watcher work waits on its module interface. That interface does not exist yet (UNVERIFIED: no engine package found).
```

Edit 2. In "Proposed Solution", replace the sentence "Prefer extending the coordinator sweep or the periodic processes proposed in #757 or #1210 rather than creating a new process." with:

```
Prefer a read-only detector module on the Sweep Engine of #1210 (a child of #757), whose only output is a finding row and, at most, a `status` wake of the coordinator, never typed input. The Escape-and-resume action is a separate, separately authorized sender (or the coordinator's existing L2 allowance); the sweep, the observer and the ask net may not type (WORKER-CONTRACT.md:215, adapter.py:34-49, net.py:22-25). The only periodic process that runs today is the ask net (every 5 minutes, model-free precheck then a Sonnet agent); the 757 watcher and the engine are not built.
```

Edit 3. In "Proposed Solution", after "Check every session every 5–10 minutes using a script or fixed rules, not an LLM reading a screen." add:

```
This cadence matches the ask net (5 minutes) but not the 25-minute watcher recorded for #757 (DECISIONS-2.md:7-23, authority UNVERIFIED); state which one 1264 follows.
```

Edit 4. Add to "Components Affected":

```
- VERIFIED: `src/superclaude/cli/sweep/` (read-only package; only `_publish`, `_publish_latest` and `_trim_history` write, commands.py:1-16; `ALLOWED_ORCA` allowlist, probes.py:61), `src/superclaude/cli/asks/net.py` (the only recurring outside job, `*/5 * * * *`, net.py:17-26) and `src/superclaude/cli/asks/relay.py` (the Run-inbox `status` send, relay.py:151-155).
- VERIFIED: `WORKER-CONTRACT.md:215` ("never type, detect this state themselves or acquire a send verb"), `:185` (input veto), `:200` (L2 caps) and `:370` (WC-16, the ask net as the one scheduler exception) must be amended together with S12.
```

Edit 5. In "Fix approach", replace the start of the Allowed files sentence with:

```
Allowed files: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/**`, `src/superclaude/cli/sweep/**` and the #1210 engine paths (detector module only), `src/superclaude/cli/asks/**` (only if the ask net is the chosen host), `src/superclaude/cli/observe/**` (read-only changes only; no send verb), `src/superclaude/commands/sweep.md`, `tests/skills/test_worker_contract.py`, and relevant tests under `tests/observe/**`, `tests/sweep/**`, `tests/asks/**` and `tests/commands/**`;
```

Edit 6. In "Fix approach" Step 1, append:

```
Order: if the engine of #1210 has no module interface yet, stop and ask whether to wait for it or to extend the ask net; do not add a new scheduler and do not give the sweep or observer a send verb.
```

Edit 7. Add an acceptance criterion:

```
- [ ] The detector keeps the outside job read-only (757 criterion 3): it writes only its own state and report files; the Escape and resume prompt are sent by a separate authorized sender; an unchanged incident causes no wake and no output on a later tick; enabling the sender live needs the owner's go in chat.
```
