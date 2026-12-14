# Hypothesis: the 2026-12-02 refusal text is gone, but the coordinator's "After an `/sc:implement` stop" procedure still has no route for a relay, and its failure branch sends the owner to type into the worker's own session

**Agent**: root-cause-analyst (lens: root-cause-analyst, run as `troubleshoot-analyst`)
**Tier**: 2
**Timestamp**: 2026-12-12T01:34:00Z
**Cause class**: Other (contradictory rule text: a freeze procedure written for the old person-only Ruling, left unchanged by PR 1227)
**Claim class**: `doc_contract`
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts
runs-in=worker Claude session

Producer citation: `producers.md` has 0 rows, so the producer-citation check is skipped for that reason. The claims rest on `file:line` citations the worker read (the parent re-read `WORKER-CONTRACT.md:334-362` and confirms the quotes below).

## Claim

Option (b) of the task is the answer. The wording that made a worker refuse a relay is removed. A relay can still not complete a Ruling halt through the live workflow, because two clauses of WC-3 contradict the coordinator's freeze procedure. WC-3 (`WORKER-CONTRACT.md:59,66`) says the relay goes to "the agent that records it" and that an answer after the worker has settled "is carried by a new Task". The freeze procedure forbids the Task that would carry it, and lifts the freeze only on a Ruling line that already exists in the ledger or on a session the person ran themselves. Where the check fails, it tells the coordinator to send the person to their own session. That is the 2026-12-02 outcome, reached through the coordinator's rules instead of the worker's refusal.

## Evidence

- `WORKER-CONTRACT.md:59` — a Ruling halt "is reported blocked whatever the policy line says"; the person's confirmation in the coordinator's session is relayed "to the agent that records it". The text does not say which agent that is.
- `WORKER-CONTRACT.md:66` — "An answer that arrives after the worker has settled is carried by a new Task (WC-6)." Line 68 (WC-5) makes the worker `worker_done --outcome failed` once the contract is blocked, so the worker has settled by the time the relay exists.
- `WORKER-CONTRACT.md:343-344` — while a plan is frozen the coordinator "dispatches no Task for that plan". The freeze holds when the first non-complete task has `halt` or `blocked` as its last record "with no eligible Ruling after it".
- `WORKER-CONTRACT.md:349-351` — the freeze lifts only for "Ruling written" (the ledger already holds the Ruling) or "session ended (after the person ran `/sc:implement` in their own session)". No third route exists for a relay.
- `WORKER-CONTRACT.md:354-356` — before a resume Task, the coordinator "never edits" the ledger. Condition (2) needs the Ruling line to be already there. "On any failure it tells the person ... and sends them to run `/sc:implement` in their own session."
- `WORKER-CONTRACT.md:64` — "the agent in the session that holds the confirmation records the Ruling line". In the relay case the coordinator's session holds it, but line 354 bars the coordinator from editing the ledger. The resumed worker would be the recorder, and the dispatch is barred at 344.
- `qa.md:254,256` and `ledger.md:68` say the executor records the Ruling "from" a relay. They never say where the relay arrives, so a coordinator has nothing that tells it how to send a Ruling.
- Grep across `src/superclaude` for "Ruling written|session ended|resume Task" found them only in `WORKER-CONTRACT.md:349-362`, plus `retry.md:506` (an unrelated "Ruling written after a transient STOP"). `sc-coordinator-protocol` has no "Ruling" text. `commands/implement.md:108` is the only `commands/` hit.

Checks asked for:

1. **Line 59 and the brief**: line 59's "reported blocked" half does not refuse a relay and is not the cause. The only coordinator text that touches a Ruling is `:251`, `:336`, `:343-362`. None tells a coordinator how to relay a Ruling.
2. **Skill and refs**: no text forces the person to write it. `qa.md:217,248,254,256`, `SKILL.md:42` and `ledger.md:68,205-208` accept the relay. `retry.md:504` checks only the order of lines.
3. **`--unattended`**: it does not change who may record a Ruling in the installed text. `SKILL.md:75` and `WORKER-CONTRACT.md:43` use it only for the commit step. The owner's decision (an unattended run never writes a Ruling) is not written in the scoped files.
4. **Other enforcement**: none in code. The Ruling hits in `*.py` and `*.sh` are `cli/sweep/classify.py:237-253` (a Ruling halt gives `blocked_contract`) and `archive_workspace.py:54,67,371-381` (line shape). `architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720` says "Nothing checks who wrote the line."

## Proposed Fix

In `WORKER-CONTRACT.md`, "After an `/sc:implement` stop", add one lift route. A relay that meets clause (c) lets the coordinator dispatch the resume Task by selector into the halted worktree, with a brief quoting the person's words, the exact scope and the date. That Task is an `/sc:implement` session that records the Ruling per `ledger.md:68`. Conditions (1) and (4)-(7) run before dispatch. Conditions (2)-(3) run on the ledger after the resumed session has written the line. Change the failure text in item 3 so it no longer sends the person to their own session for a relay. Name the resumed session as "the agent that records it" in line 59. Leave WC-17, `commit-step.md` and the typed `--commit-tasks` flag as they are.

- File: `src/superclaude/core/WORKER-CONTRACT.md` (lines 59, 343-362). It has no plugin mirror (issue summary).
- Test: the pin test in `tests/skills/test_confirmation_channels.py` should assert that the resume section names the relay route (the worker did not read that file).

## Confidence

Self-reported confidence: 0.6

- Evidence grounding: 1.0 — every citation is a line the worker read in this checkout.
- Runtime check: 0.5 — `doc_contract` with `source_static`; no worker or coordinator run observed.
- Symptom coverage: 0.5 — it explains why the owner can still end up typing into the worker's session, not the exact 2026-12-02 refusal wording.
- Reproducibility fit: 0.5 — the text contradiction is deterministic, but the 2026-12-02 run cannot be replayed.
- Fix directness: 0.5 — one file, but the wording change touches clause (c) and the freeze procedure, and the pin tests need updating.
- Domain coherence: 0.5 — rule text plus pin test.

## Risks

- A relay route weakens the freeze, which exists to stop automation from starting an operator review (`WORKER-CONTRACT.md:336`). The route must stay limited to a clause (c) relay and to the Run the worker is bound to.
- Pinned tests that check the clause (c) text could fail if line 59 is reworded.
- Tier 1's date and owning-coordinator gaps stay open; this fix does not close them.

## If I'm wrong, it's probably because...

Coordinators in practice relay the confirmation to a still-open worker session, or write the Ruling line themselves, and the freeze text in lines 343-362 is read as covering only the person-typed Ruling. Then only a live run is missing.

## Falsification standard

A text in any installed primitive that lets a coordinator dispatch a resume Task, or send a message, carrying a clause (c) relay while the plan is frozen would disprove this. So would a live worker run in which the resumed session records the Ruling from a relay and the coordinator's item 3 passes.

## Evidence classification

- **Claim class**: `doc_contract` — it rests on what the rule text allows and forbids.
- **Evidence class**: `source_static` — files Read with line numbers, plus Grep over `src/superclaude`.
- **Runtime check performed?**: no — no shell and no live worker or coordinator run was supplied.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- Tier 1's claim (date and owning-coordinator wording missing in `ledger.md:68`, `qa.md:256`, `WORKER-CONTRACT.md:60,64`): real, but it concerns what a recorded relay must carry. Practical weight is lower, because `WORKER-CONTRACT.md:67,79` bar `--to` from a bound worker, so a peer coordinator has no route to a bound worker.
- Stale `~/.claude` copies: rejected; Tier 1 found them `cmp`-identical to `src/`.
- A code check on the typed Ruling: rejected; the grep over `src/superclaude` found none.

## Grounding gaps

- No live worker or coordinator run was observed, and the 2026-12-02 issue-1009 transcript was not read.
- Not read by the worker: `tests/skills/test_confirmation_channels.py`, `tests/skills/test_worker_contract.py`, `docs/designs/orchestrator-mode.md`, `commands/coordinator.md`, `sc-coordinator-protocol/SKILL.md` and `refs/closeout.md`. "Ruling" has no match in `sc-coordinator-protocol` by grep.
- Diagnosability verdict: unknown (see `diagnosability-context.md`).
- Whether a coordinator reads the freeze section as barring a relay resume, or sends one anyway, could not be observed.
