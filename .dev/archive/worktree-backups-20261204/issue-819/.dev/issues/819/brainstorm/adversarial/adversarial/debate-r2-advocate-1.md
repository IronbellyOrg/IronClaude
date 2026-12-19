# Debate round 2: advocate for Variant 1 (opus:architect)

Everything below I read this session. Nothing about Orca was run; Orca facts come from reading its installed JavaScript and stay UNVERIFIED until FU-1.

## Rebuttals

1. **"V1 adds the most surface" (advocate 2).** Partly conceded. The strongest form of the point: every constant rests on numbers nobody has measured. But a schema step is needed for any new field, because the store demands an exact key set (`record.py:189`). Advocate 2 also conceded that V2's detail guard needs a stored field (`record.py:644-652` stores no detail). `RETRY_MAX_AGE` = 24 hours now has backing in the source: the replay window is 2 x 24 hours + 5 minutes (`agent-session-host-authority.js:33-35`). I concede `RETRY_SETTLE` is a cost-saver, not a safety rule. Marker absence proves nothing, so the settle wait can be cut down to "not in the same cycle" if the owner wants fewer constants.
2. **Hook only inside `_examine` (advocates 2 and 3).** Conceded. Candidates come only from discovered issues (`cycle.py:854-858`). See Q-B.
3. **"Byte-for-byte" FR-10 is undefined (advocate 3).** Conceded as wording. With the gate False, `retry_at` is never set, so the only differences are the new key and the schema number. The spec should list exactly those.
4. **`abandoned` only when nothing started (advocate 3).** Conceded, and the source makes it sharper. Orca's comment says "A replay method's ordinary refusal proves no effects" (`agent-launch-recovery.js:13`). That proves *this replay* started nothing, not the original launch. A conflict refusal still classes as `failed` (`agent-launch-replay-refusal.js:25-33`). Keep the state `abandoned`, which is still marker-read and never relaunched (`cycle.py:1117-1128`). Rename the reason to `retry_refused`, and the text must say the original outcome is still unknown.
5. **No per-cycle cap, hostile replies, marker-read failure, legacy entries, missing FR-015/C20 in the docs list.** All conceded in Round 1. For legacy entries I now propose the smallest rule: the migration sets `retry_at` to the migration time on every existing `unknown` entry. That makes them inspection-only by data, with no extra field.

## Positions on Q-A..Q-D

### Q-A (storage)

`retry_at` alone. It records both that the retry is spent and when, it is checked by `validate`, and it survives a later move to `launched` or `abandoned`. That gives `status` and the audit trail the "this was replayed" fact that V2's `last_reason="launched"` erases. No host identity is needed. The store, the cron job and the Orca calls all run on one host, and "same directory" is already stored and validated as `launch_cwd` (`record.py:120, 203`). A request hash adds little: the kept prompt must still pass `PROMPT_PATTERN` (`launch.py:151`), and the argv is rebuilt from `launch_cwd` plus that prompt plus the id (`launch.py:169-182`). A cheap check without a new field is that the kept prompt names issue N. Add a host field only before multi-host use (V1 U8).

### Q-B (reach)

Yes, through a bounded pass over stored `unknown` entries with `retry_at` null, at most one replay per cycle, after which the cycle halts as `cycle.py:874-875` already does. Before replaying an issue the cycle no longer discovers, all of these must pass:

- the gate is on and the store is not disabled;
- the issue is still open;
- the trigger label is still present;
- a fresh approval check passes;
- origin is ok;
- `launch_cwd` equals the configured worktree.

A failed read defers the retry without spending it. A check that is definitely false means no replay: `status` shows `retry_not_possible`, reason `no_longer_eligible`, with the manual inspect-then-reset text. Note that most issues that drop out of discovery will fail these checks, so the gain is modest. "No retry, show the status line" is a safe smaller option.

### Q-C (watcher-made id)

Feasible according to the CLI source:

- `readCliAgentLaunch` accepts any well-formed `--retry-launch` id (`agent-launch-request.js:52-57`).
- `callAgentLaunch` uses that id in place of the one it would generate (`:93-94`).
- It sends the same `agent.launchReplay` method that every first launch uses on a host with replay support (`:102`).

The watcher would make the id in Orca's format: a 13-digit millisecond time and 32 hex digits (`agent-session-host-authority.js:36`). The id must be no older than 24 hours and no more than 5 minutes in the future (`:32-33`). It would be stored in the existing `operation_id` field (`record.py:202`) during the `pending` save (`cycle.py:1330-1343`). Then even the watcher's own 120-second kill (`cycle.py:40`) leaves a known id.

The cost: `replayed: true` (`:102`) turns a first-send "reservation taken" and an "unsupported" refusal into `unknown` instead of `failed` or `unsupported` (`agent-launch-replay-refusal.js:20-32`). That means more unknowns, which is the safe direction. On a host without replay support the CLI refuses locally before calling anything (`agent-launch-request.js:80-83`), so the watcher records `unknown` although nothing started.

UNVERIFIED:

- that the host admits an id the client made as a new operation (I did not read the host code);
- that this is a supported contract rather than an implementation detail;
- that the host refuses mismatched parameters.

The idea changes the first-launch path, which all three variants deliberately leave alone. In my view it belongs in a separate follow-up with its own FU-1 run (first send with a watcher-made id, a forced kill, then a replay), offered to the owner as an option. The decision is theirs.

### Q-D (end states)

Right. A successful replay goes to `launched` with a lease measured from the replay time (`record.py:629`). If no marker appears, the sweep makes it `abandoned` `claim_not_observed` (`record.py:675-682`), the same as a first launch. While the issue is discovered, a late marker still records `claimed` (`cycle.py:1117-1127`). A person sees: "replayed at `retry_at`; Orca reported a session; no claim marker within 60 minutes; inspect in Orca; `reset N --forfeit-guarantee` only after confirming no session runs." Without `retry_at` on the entry, the person could not tell this from a first launch.

## Remaining disagreement

**Agreed with advocates 2 and 3:**

- the `AUTO_RETRY_ALLOWED` gate;
- an explicit field rather than reusing `last_reason`;
- the T-14/T-15 table;
- a recovery pass;
- one replay per cycle;
- the hostile-reply rules;
- a failed marker read defers without spending;
- V3's test matrices;
- marker absence is not proof (A-002);
- a missing id fails safe (A-003);
- V1's reading of X-001.

**Unresolved:**

- (a) whether V3's saved host and request identity earns a place on a single-host store (I say no);
- (b) the exact checks for an undiscovered entry, and whether the pass is worth building at all;
- (c) whether to keep `RETRY_SETTLE`;
- (d) the state for a refused replay: `abandoned` `retry_refused` (V1, V2) or spent `unknown` (V3). The two now differ only in what is shown;
- (e) whether Q-C belongs in W11 or a follow-up;
- (f) the owner's Q2 answer, which waits on FU-1.
