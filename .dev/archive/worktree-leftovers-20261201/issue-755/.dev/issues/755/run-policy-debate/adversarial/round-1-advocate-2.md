# Round 1: Advocate for Variant 2 (many Runs under explicit rules; analyzer persona)

All file paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/run-policy-debate/` unless they start with `src/`. Line numbers for `src/` files come from the report and the two position papers; I did not open those source files, so they are UNVERIFIED.

## Position summary

The default stays one Run per project, but the rule should say when a second Run is allowed, because "never" has no exit when one Run grows without limit and when one stuck batch blocks every worker. Variant 2 is only as strong as one untested fact (two waits on two Runs from one session); I say so below, and I concede several diff points.

## Steelman of Variant 1

The strongest version of Variant 1 runs as follows. The failure that started issue 755 was a worker question left unread for about 10 hours because a session reads only the inbox of the Run it is bound to (`adversarial/variant-1-sonnet-architect.md:11`; `analyze-report.md:11`, row 1). The contract is written for one inbox: a delivery is "shared by every wait on one Run inbox" and "the coordinator runs one wait per Run inbox" (`src/superclaude/core/WORKER-CONTRACT.md:106`, `:219`, as cited in both papers). Every reader in the repo is single-Run: sweep, observer and closeout (`analyze-report.md:13`, `:15`, `:17`). Variant 1 therefore does not detect the unread-inbox failure; it removes the conditions for it. It needs one contract edit and one phrase-pinned test, and no new code (`variant-1-sonnet-architect.md:7`, `:15`). It also answers the isolation worries without splitting Runs: Task ids and Dispatch ids already separate work inside one Run (`WORKER-CONTRACT.md:109`), and a slow handler is a coordinator defect to fix. Finally, it keeps an exit: a second Run needs an owner decision, and a defined rollover trigger covers growth (`variant-1-sonnet-architect.md:5`, `:24`). Variant 1 is also candid about its own unknowns (`consumer_fenced`, the `run-use` restart), which makes it the lower-risk choice while those tests are pending.

What it gets right: the cost-benefit under uncertainty. It asks for no unverified Orca behavior. Variant 2's central mitigation does ask for one.

## Strengths claimed (Variant 2)

1. **Bounded blast radius for a stuck consumer.** A returned Delivery is the whole FIFO batch, replayed until `--ack`, and the coordinator must write one notes line per message before the ack (`WORKER-CONTRACT.md:106-107`, via `adversarial/variant-2-sonnet-analyzer.md:16`). One failing handler or unknown-type sender holds up everything behind it in that inbox. Separate Runs cap this at one objective. The report itself lists "a slow handler delays all" as a risk of one Run (`analyze-report.md:32`). That a stuck batch blocks other workers' messages is inference from the replay rule, not a tested fact.
2. **A bounded lifetime for a Run.** The report finds no rollover rule and no close or archive path, and Orca cannot delete a Run (`analyze-report.md:28`). One forever-Run accumulates every batch, quarantined message and settled Task. Ending a Run per objective is a natural exit. Variant 1 admits the same gap and answers with a trigger (`variant-1-sonnet-architect.md:24`) but no mechanism for what happens after the trigger fires.
3. **Per-objective history.** The report says one Run "mixes unrelated work and hides per-task history" and that the repo has no per-task grouping other than Task names (`analyze-report.md:27`). Variant 1's fix, descriptive Task names (`variant-1-sonnet-architect.md:23`), is a naming convention, not a structure. This is partly inference.
4. **Explicit conditions beat an unwritten exception.** Variant 1 also allows a second Run on owner decision, but never says what the owner should check. Variant 2 states the checks up front: owner and end condition, a wait, a sweep slot and a ledger row before the first worker starts, and an open-Run cap (`variant-2-sonnet-analyzer.md:5-10`). The rule is written for the day the exception is used, not left for improvisation.
5. **Stray-Run detection.** The report says the hook records Runs but never blocks and that the launch guard covers launched agents only (`analyze-report.md:16`, `:18`, `:23`). Variant 2 adds a sweep check that reports any ledgered Run not on the coordinator's open list (`variant-2-sonnet-analyzer.md:28`). Variant 1 relies on a contract rule plus a test and has no way to notice a violation after the fact. This addresses the 59 earlier Runs the issue reports (`analyze-report.md:14`).
6. **Preconditions are written down.** Variant 2 names the code gaps (closeout is Run-blind, the observer reads one named Run) and makes fixing them a hard precondition before any second Run (`variant-2-sonnet-analyzer.md:26-27`). The risk is stated, not hidden.
7. **Explicit abandon conditions.** The first one is that two waits on two Runs cannot coexist, in which case the cap is one and the position collapses into Variant 1 (`variant-2-sonnet-analyzer.md:24`, `:32`). So the downside of adopting Variant 2's wording is limited.

## Weaknesses identified in Variant 1

1. **"Fix the handler" does not cover every cause of a stuck batch.** Variant 1 says a slow handler is a coordinator defect (`variant-1-sonnet-architect.md:22`), but the same batch is blocked if the notes write fails, which stops the ack (`WORKER-CONTRACT.md:107`), or if a sender of an unknown type appears. Those are not all "slow handler" cases. Variant 1 also lists `consumer_fenced` as UNVERIFIED (`:21`, `:38`) and its mitigation is "report to the person at once", which is a human round trip on the very failure that cost 10 hours.
2. **No exit for a growing Run.** The rollover trigger (`variant-1-sonnet-architect.md:24`) names when to roll over, but the rolled-over Run is, by Variant 1's own premise, a second Run, which it forbids without an owner decision. A rollover and a "no second Run" rule are in tension; the paper does not say how to reconcile them.
3. **The single-Run rule rests on a rule that has never been obeyed.** A-006 in `adversarial/diff-analysis.md:56`: the 2026-11-23 failure happened with no rule, so obedience is untested. The launch guard covers launched agents only (`analyze-report.md:23`). Variant 1 has a rule and a phrase-pinned test but no way to detect a stray Run once the rule is broken. Variant 2 at least adds detection.
4. **Per-task history is a naming convention.** Task names with an issue number (`variant-1-sonnet-architect.md:23`) work only if every dispatcher follows them, and the report says the repo has no per-task grouping (`analyze-report.md:27`).
5. **"One Run removes the class of failure" is stronger than the evidence.** The failure is a consequence of binding, and a single Run can still have an unread inbox if the coordinator's wait stops. The mitigation for that in the paper (three-empty-waits rule, sweep at least every 5 minutes, `:21`) is the same kind of mitigation Variant 2 relies on. So "removes the class" overstates; it narrows it.
6. **Restart still depends on an untested `run-use`.** Variant 1 makes the whole restart story depend on `run-use` losing no queued messages (`variant-1-sonnet-architect.md:25`, `:37`), which is UNVERIFIED. Variant 2 has the same dependency, so this is not a differentiator, only a reminder that Variant 1 is not risk-free.

## Concessions

1. **X-001 is the crux and I cannot win it today.** If a terminal binds to one Run at a time (A-001), Variant 2's mitigation (one wait per open Run) fails and the cap is one. Whether a session can hold two waits is UNVERIFIED in my own paper (`variant-2-sonnet-analyzer.md:24`, `:43`). Until a disposable test passes, Variant 1 is the safer default.
2. **Variant 2 needs code that does not exist.** Closeout and the observer are single-Run (`analyze-report.md:17`, `:15`; Finding 2). Variant 1 works with zero code changes. That is a real cost advantage.
3. **Observation cost grows with Run count** (`analyze-report.md:25`, Finding 3), and I have no measurement. My open-Run cap is a mitigation, not evidence.
4. **My isolation arguments (strengths 1 to 3) are inference.** My own paper marks them so (`variant-2-sonnet-analyzer.md:16-17`, `:48`). I took all `src/` line numbers from the report without opening the files (`:46`).
5. **The ledger-marking idea is unsupported.** I said a Run can be "ledger-marked done so the sweep skips it" (`variant-2-sonnet-analyzer.md:25`), but nothing in the files shows the sweep supports a done flag. That is UNVERIFIED and my paper's own UNVERIFIED list says Run close beyond ledger marking is unknown (`:44`).
6. **The two positions are closer than the framing suggests.** Variant 1 also permits a second Run by owner decision (`variant-1-sonnet-architect.md:5`). The real difference is whether the conditions are written in advance.

## Shared assumptions

| ID | Response | Reasoning |
|---|---|---|
| A-001 | QUALIFY | The one-Run-per-terminal limit comes from the issue's `consumer_fenced` evidence and is untested here. It is load-bearing for both variants, so a disposable two-wait test should settle it before either rule is final; if it holds, Variant 2 collapses to a cap of one. |
| A-002 | ACCEPT | The project (repository) is the unit the ledger, the sweep and the pipeline duties already use (`analyze-report.md:14`, `:19`). Variant 2's per-objective Runs are a subdivision inside a project, not a different unit. |
| A-003 | QUALIFY | One coordinator per project is stated for pipeline duties (`analyze-report.md:19`), but one wait loop is not stated anywhere. Variant 2 depends on a coordinator running several waits, so this assumption is exactly what must be tested. |
| A-004 | QUALIFY | Both papers rely on the report's reading of `docs/user-guide/run-ledger.md`, which neither opened. Accept for planning, but verify before the rule claims "no close path". |
| A-005 | QUALIFY | Line numbers were not independently checked (mine included, `variant-2-sonnet-analyzer.md:46`). A one-time spot check of the cited lines should happen before they go into the contract or its tests. |
| A-006 | QUALIFY | Obedience is untested because the failure occurred with no rule. This favors a mechanical check (Variant 2's stray-Run report, C-007) over a rule alone, and it applies equally to Variant 1's single-Run rule. |

## Per-point verdicts

| Point | Superior variant | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | Tie | 50% | Same five sections in both papers (`diff-analysis.md:13`). |
| S-002 | V2 | 55% | Both allow a second Run; V2 writes the conditions in advance (`variant-2-sonnet-analyzer.md:5-10`), V1 leaves them to the owner (`variant-1-sonnet-architect.md:5`). A hard rule is simpler to keep, which limits my confidence. |
| C-001 | V1 | 60% | With X-001 unverified, "exactly one" needs no untested Orca behavior and no new code (`analyze-report.md:34`). |
| C-002 | V1 | 65% | The unread-inbox failure follows from per-terminal binding (`analyze-report.md:11`); V2's mitigation exists only if two bindings can coexist. |
| C-003 | V2 | 55% | The report itself lists "a slow handler delays all" as a risk of one Run (`analyze-report.md:32`); V1's "fix the handler" does not cover a failed notes write (`WORKER-CONTRACT.md:107`). Impact is inference. |
| C-004 | V1 | 80% | Closeout is Run-blind and fixing it is outside this issue (`analyze-report.md:24`); V1 needs no change. |
| C-005 | V1 | 55% | V2's per-objective end relies on a ledger done-mark that is UNVERIFIED (`variant-2-sonnet-analyzer.md:25`, `:44`); V1's rollover trigger has the tension I noted in weakness 2 but claims less. |
| C-006 | V1 | 80% | Sweep and ledger calls grow with Run count and V2's cost is unmeasured (`analyze-report.md:25`; `variant-2-sonnet-analyzer.md:25`, `:45`). |
| C-007 | V2 | 60% | V2 adds detection of stray Runs on top of the same rule (`variant-2-sonnet-analyzer.md:28`); the guard covers launched agents only (`analyze-report.md:23`). |
| X-001 | V1 | 65% | Without a passing two-wait test, one Run per terminal binding makes V2's mitigation unavailable (A-001, `variant-2-sonnet-analyzer.md:24`). |
| X-002 | V2 | 55% | The report says there is no per-task grouping other than Task names (`analyze-report.md:27`), so ids in one Run are a convention, not a structure; V1's point that ids separate work is still valid (`WORKER-CONTRACT.md:109`). |
| X-003 | V2 | 55% | Replay of the whole batch (`WORKER-CONTRACT.md:106-107`) means failures outside the handler's speed still block; V1's reply covers only slow handlers. Stated as inference in both papers. |

UNVERIFIED across this document: everything about Orca behavior beyond what the five files state (two waits per session, `run-use` restart, `consumer_fenced`, Run close or archive, a sweep done-flag), and every `src/` line number.
