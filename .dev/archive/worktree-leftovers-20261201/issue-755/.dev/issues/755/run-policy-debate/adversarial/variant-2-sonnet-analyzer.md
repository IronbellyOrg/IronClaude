# Position paper: allow many Runs per project, under explicit rules (analyzer persona)

## Position

The coordinator may use more than one Orca Run per project, but only under a written rule. The default stays one Run. A second Run is allowed only for a separate objective or task batch that meets all of these:

1. It has a named owner and a stated end condition.
2. The coordinator has a wait, a sweep slot and a ledger row for it before the first worker starts.
3. No more than a small fixed number of Runs are open at once (the number is for the owner to set; it is not in the source material).
4. The Run is recorded in the Run ledger before use.

The case for this position is isolation, per-task history, blast radius and unbounded growth. It is not that many Runs are free. The analysis report shows they are not.

## Strongest arguments

1. **A stuck consumer's blast radius is the whole Run inbox.** A returned Delivery is "the whole FIFO batch, replayed until `--ack`, and shared by every wait on one Run inbox" (`src/superclaude/core/WORKER-CONTRACT.md:106`). The coordinator must handle every message and write one notes line per message before the ack, and an unacked batch is not acked if the notes write fails (`WORKER-CONTRACT.md:107`). So one slow or failing handler, or one unknown-type sender, blocks every worker sharing that inbox. Separate Runs cap that blast radius at one objective. (The mechanism is cited; that a stuck batch blocks other workers' messages is inference from the replay rule.)
2. **A Run that grows without limit has no exit.** The report finds no rollover rule and no close or archive path; Orca cannot delete a Run (analyze-report.md, Finding 6, citing `docs/user-guide/run-ledger.md`, which I did not open). One forever-Run accumulates every batch, every quarantined message and every settled Task. Ending a Run per objective is the only bounded lifetime available. This is inference from Finding 6.
3. **One Run hides per-task history.** The report says one Run mixes unrelated work and the repo has no per-task grouping other than Task names (Finding 5). One Run per objective gives each objective its own worker list and Task list, which makes a post-mortem a single read. This is partly inference.
4. **Mixed lineage and restart caps are easier to reason about in a small Run.** Caps count per lineage (`WORKER-CONTRACT.md:151`); the sweep reads the whole `worker-list` on every pass (`WORKER-CONTRACT.md:113`). Inference: the larger the Run, the larger the list each sweep and the more S-state rows the coordinator tracks.
5. **The existing code already lists many Runs.** The ledger lists every non-legacy Run and pages up to 50 workers per Run (`src/superclaude/cli/sweep/ledger.py:178`, `:310-359`); the sweep falls back to reading every ledgered Run when none is bound (`src/superclaude/cli/sweep/commands.py:266-281`). So many Runs are observable by sweep today.

## Risks of this position, and mitigations

- **The one-bound-Run limit leaves other inboxes unread.** This is the failure that started issue 755: a worker question sat unread about 10 hours. Many Runs make it structurally likely. Mitigation: the rule requires one wait per open Run inbox (`WORKER-CONTRACT.md:219` already says "one wait per Run inbox"), cap the open Runs at the number of waits the coordinator can run, and forbid starting a worker in a Run with no live wait. Whether a second terminal can hold a second binding is UNVERIFIED; if it cannot, the cap is one and this position collapses (see abandonment).
- **Sweep and ledger cost grows with Run count.** The report says one `worker-list` and two `task-list` calls per Run, the show budget is split across Runs, and the ledger's Orca call count grows (probes.py:55-73, :1337-1373; ledger.py:339-359). Mitigation: the open-Run cap, plus closing and ledger-marking a Run as done when its objective ends so the sweep skips it. Measured cost is UNVERIFIED.
- **`/sc:closeout` reads only the bound Run.** It calls `run-current`, then `worker-list` and `task-list` with no `--run`, so a Task in another Run ends `none_found` or `escalated` (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1126-1178`). Mitigation: a hard precondition. No second Run may be created until closeout passes `--run` or checks the ledger. The code change is outside this issue.
- **The observer reads one named Run.** `observe/commands.py:75`, `:491`; `observe/adapter.py:43-44`. Questions in other Runs are invisible. Mitigation: the rule requires the coordinator to name every open Run to the observer, or the observer must be run once per Run. A cross-Run read is an observer change, not done yet.
- **Run sprawl (the 59 earlier Runs).** The report cites the issue's 59 earlier Runs and the hook that records but never blocks (`run-ledger-record.sh:4-43`). The launch guard blocks `run-create` and `run-use` for launched agents only (`launch-level-guard.sh:499-501`). Mitigation: the rule says only the coordinator creates a Run; each creation is logged in run notes with objective, owner and end condition; the sweep reports any ledgered Run not in the coordinator's open list as stray. A mechanical block for the coordinator does not exist (Finding 1).

## When this position should be abandoned

- A disposable test shows a session cannot read two Run inboxes with two waits (for example `run-use` switches the binding for every wait), so the cap is effectively one.
- Closeout is not made Run-aware before the first second Run, or a merged PR's Task is missed once.
- A second Run causes any unread question longer than one wait cycle.
- The sweep with the open-Run cap exceeds its time or call budget (the owner sets the budget).
- The count of Runs not in the coordinator's open list exceeds zero twice in a month, showing the rule is not enforced.
- The owner decides observation simplicity outweighs isolation.

## Unverified claims

- UNVERIFIED: whether two consumers on one mailbox both get a batch (`WORKER-CONTRACT.md:219`).
- UNVERIFIED: whether `run-use` loses queued messages on restart (analyze-report.md, Finding 4).
- UNVERIFIED: whether one coordinator can hold waits on two Runs at the same time.
- UNVERIFIED: whether a Run can be closed or archived in Orca beyond marking it in the ledger.
- UNVERIFIED: the cost numbers of multiplied reads; the report counts calls but measured none.
- UNVERIFIED: the line numbers from `settle.sh`, `ledger.py`, `probes.py`, `observe/` and `launch-level-guard.sh`; I took them from the analysis report and did not open those files.
- Inference, not fact: that one stuck handler delays other workers in the same Run.
