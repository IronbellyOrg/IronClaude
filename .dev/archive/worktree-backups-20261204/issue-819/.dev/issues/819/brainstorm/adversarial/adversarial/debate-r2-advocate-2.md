# Debate round 2: advocate for Variant 2 (sonnet:refactorer)

I read the three Round 1 files, advocate 1's Round 2, the diff analysis, and these lines this session: `cycle.py:850-877`, `1115-1130`, `1630-1652`; `record.py:186-190`, `238-243`, `625-683`; `launch.py:385-404`; `/opt/Orca/resources/app.asar.unpacked/out/cli/agent-launch-request.js:50-58` and `90-103`. I ran no Orca command. Orca facts come from reading its JavaScript only and stay unverified until FU-1.

## Rebuttals

1. **"Reusing `last_reason` carries a safety fact in a diagnostic string" (advocates 1 and 3).** Conceded. `validate` checks it as a string or null only (`record.py:240-243`), and `status` and an audit cannot tell a replayed launch from a first one once V2 sets `last_reason="launched"`. I now back an explicit field. V2's no-schema-bump claim does not survive: `record.py:189` rejects any key set other than the exact one, so any new durable fact needs a migration.
2. **"The detail guard (`timeout` or `op_unknown`) cannot be built" (advocates 1 and 3).** Conceded. `mark_unknown` stores the id and `last_reason` only (`record.py:644-652`), so `detail` is gone by the next cycle. A stored id already means `_unknown_id` found one. Drop the guard. Advocate 1's other point also stands: `op_unknown` is Orca's refusal for an id it does not know (`launch.py:394`, text at 392), a poor reason to replay.
3. **"No master switch" (advocate 1).** Conceded. A code constant like `GOVERNED_LEVELS_ALLOWED` is a real brake; a process gate is not.
4. **"V2 says marker absence is the cheapest proof" (advocate 3).** Conceded on wording. `_hit` (`cycle.py:1126`) reads only comments. The marker read exists to skip a pointless replay. Safety rests on Orca's replay contract.
5. **"No id-match check on success, no hostile-reply rules" (advocates 1 and 3).** Conceded. Take V1's id-equals-stored-id rule and V3's zero-exit-error and returned-command rules.
6. **Where V2 still holds.** V3's saved host and request identity changes the first-launch write, which is the one path all three variants otherwise leave alone. I also hold that the `abandoned` end state is right. Advocate 1 reached the same view and says the refusal proves only that the replay started nothing, not the original launch. I take advocate 1's rename to `retry_refused` and its wording.

I now prefer V1's record, gate and transition table, and V3's recovery pass, hostile-reply rules and test matrices. I keep V2's file plan, its `test_t14_table` negative test, and its explicit refusal split.

## Positions on Q-A..Q-D

### Q-A (storage)

`retry_at`, a nullable datetime, and nothing else. It is the smallest explicit record that `validate` can check, and it survives the later move to `launched` or `abandoned`.

I do not need saved host identity. The store, the cron job and the Orca calls run on one host. `launch_cwd` is already stored. The request is rebuilt from the stored cwd, the kept prompt and the stored id (`launch.py:169-182`, as `status_report` does at `cycle.py:1636-1647`), so it cannot drift unless the kept prompt file changes. A check that the prompt matches `PROMPT_PATTERN` and names issue N costs no field. Whether the host rejects a replay with changed parameters is unverified, and FU-1 should ask it.

Dropping V3's identity also removes V3's legacy-entry problem, because there is then no evidence an old entry lacks. So I disagree with advocate 1's proposal to set `retry_at` to the migration time on old `unknown` entries. It makes a field that means "replayed at" say something false, and `status` would print a replay that never happened. Leave it null on old entries. The 24-hour age limit and the closed gate bound the exposure.

I also disagree on `RETRY_SETTLE`. Advocate 1 has already said marker absence proves nothing, so the 10-minute wait buys little beyond what "next cycle" already gives. Drop it and keep `RETRY_MAX_AGE`.

### Q-B (reach)

No replay in W11 for an entry whose issue is no longer discovered. This differs from advocates 1 and 3.

Candidates come only from discovered issues (`cycle.py:853-857`). Advocate 1's check list (open, trigger label present, approval passes, origin ok, cwd matches) is correct. But an issue that is open, labelled and approved is normally discovered, so the pass is close to dead code. What it would add is a session on an issue a person has just closed, unlabelled or de-approved. The risk is more than the gain.

The entry stays `unknown`. `status_report` already iterates every stored entry (`cycle.py:1630-1652`). It should show `retry_not_possible`, reason `no_longer_discovered`, with the inspect-then-reset text, and it should stop printing a retry command for an entry whose retry is spent. Today it prints one for every `unknown` entry that has an id and a cwd, with no spent check. If the owner wants the pass, advocate 1's list is the minimum. A failed read defers without spending.

### Q-C (watcher-made id)

Feasible on the evidence I read. `readCliAgentLaunch` accepts a well-formed `--retry-launch` id (`agent-launch-request.js:52-57`). `callAgentLaunch` uses it instead of generating one (`:93-94`) and sends `agent.launchReplay` (`:102`). So the watcher could make the id, store it in the `pending` save, and pass it on the first launch. Then a lost reply and the 120-second kill both leave a known id, and the retry no longer depends on A-003 or on today's id-path mismatch.

Unverified:
- that the host treats an id the client made as a new operation;
- that this is a supported contract rather than an implementation detail;
- whether `replayed: true` (`:102`) changes how the first send's refusals are classified;
- host support, since without it the CLI refuses locally and the watcher would record `unknown` for nothing started.

This changes the first-launch path, so I would not put it in W11. I would make it a separate follow-up with its own FU-1 run: first send with a watcher-made id, a forced kill, then a replay. W11 should store and replay only an id, so the follow-up slots in without redesign. The owner decides.

### Q-D (end states)

Right. A successful replay with the stored id goes to `launched` with a new 60-minute lease (`record.py:629`, `LEASE`). While the issue is discovered, a late marker still gives `claimed` (`cycle.py:1117-1127`). If none appears, `sweep` makes it `abandoned` `claim_not_observed` (`record.py:675-682`).

A person should see: replayed at `retry_at`; Orca reported a session; no claim marker within 60 minutes; inspect in Orca; `reset N --forfeit-guarantee` only after confirming no session runs. The text must say `claim_not_observed` after a replay is ambiguous. It covers both a replay session that never posted and a replay that started nothing. Without `retry_at` the entry looks like a failed first launch.

## Remaining disagreement

- Whether the recovery pass for undiscovered entries is built at all (I say no; advocates 1 and 3 say yes with checks).
- The legacy rule: null `retry_at` (mine) against advocate 1's migration-time stamp and V3's inspection-only entries.
- Whether `RETRY_SETTLE` stays.
- Whether Q-C is W11 or a follow-up. I say a follow-up, and the owner decides.
- Whether the host rejects a replay with changed parameters. If it does not, a request check may be needed after all.
- The age limit: advocate 1 cites a replay window of 2 x 24 hours + 5 minutes from `agent-session-host-authority.js:33-35`, which I did not re-read. A 24-hour cutoff is unproven until FU-1.
- Whether a failed replay is `abandoned` `retry_refused` (V1, V2) or a spent `unknown` (V3). The two now differ mainly in what is shown.
- The owner's Q2 answer, which waits on FU-1.
