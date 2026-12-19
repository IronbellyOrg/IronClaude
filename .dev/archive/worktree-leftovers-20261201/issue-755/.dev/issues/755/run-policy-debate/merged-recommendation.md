<!-- Merged document. Base: Variant 1. Plan: refactor-plan.md, 11 changes. -->

# Orca Run policy: one Run per project versus many (issue 755): merged recommendation

## Recommendation

<!-- Source: Base (original), merged per Change #1 and #3 -->

Use one Orca Run per project. The coordinator reuses it for every worker, dispatch and Task, and after a restart rebinds to it with `run-use` instead of making a new one. A second Run needs the owner's decision in chat and the preconditions below. One Run removes only the unbound-inbox class of failure, which is what happened on 2026-11-23. It does not stop an ended wait loop, a coordinator bound to no Run, an unacknowledged batch or a fenced consumer. The core rule is a contract rule plus a phrase-pinned test; the stray-Run detector and the unread-question age check below need new code or a new contract duty. Revisit it if the `run-use` test shows lost messages with no safe procedure, if one Run's inbox keeps delaying unrelated workers, or if Orca gains cross-Run message reads.

## Pros and cons table

<!-- Source: Base (original); Variant 2, Section Risks, merged per Change #7 and #9 -->

| Topic | One Run per project | Many Runs |
|---|---|---|
| Unread inbox risk | Removes the unbound-inbox class; a stopped wait, unbound coordinator, unacked batch or fence still leave questions unread | Needs one live wait per Run; whether one coordinator can hold two is UNVERIFIED |
| Observation cost | Flat | Grows per Run (one `worker-list`, two `task-list` calls); unmeasured |
| Closeout and observer | Work unchanged | Need code changes first: closeout passing `--run`, observer run once per Run |
| Per-task history | Task and Dispatch ids separate work; closeout needs unique open Task titles | One Run per objective gives a one-read post-mortem; partly inference |
| Stuck batch | One batch is shared by all workers; causes are a slow handler, a failed notes write, an unknown-type sender | Limits sender-side stalls only; a coordinator fault follows into every Run |
| Growth and rollover | Rollover only by owner decision; no close path known | Per-objective end; no done mark the sweep honors was found |
| Enforcement | Rule, test and stray-Run detector; nothing blocks a coordinator or person | Same, with a larger allowed set that is harder to define |

## Rules to write into the contract

<!-- Source: Base (original), plus Changes #2 to #11 as marked -->

- **Binding (#11).** Run `run-current` first and after every resume; `run-list` before any `run-create`. Null `run-current` with one Run listed: bind it. Several: stop and report. None: `run-create` only on the person's instruction.
- **Restart (#8).** Rebind with `run-use`, never a new Run. The disposable `run-use` test is a precondition of this default too.
- **Second Run (#3).** Only on the owner's chat decision, after: a disposable test shows one coordinator can hold two live waits and `run-use` loses no queued messages; closeout passes `--run` or checks a Run id; the observer is called once per open Run. Cap: 2 open Runs (a proposal; the owner may change it).
- **Stray-Run detector (#2).** The sweep reports any ledgered Run outside the allowed set: the bound Run plus Runs already in the ledger when the rule ships. Legacy Runs are invisible to it.
- **Unread-question age check (#5).** Report a question unanswered after N minutes, read from the inbox. N is unset; this needs code or a contract duty.
- **Rollover (#4).** None while the old Run has open workers, whose `worker_done` and `question` messages would reach an unwatched inbox. It is the owner's decision in chat.
- **Batches (#6, #7).** Send each cause (slow handler, failed notes write, unknown-type sender) to its existing rule; a slow handler is a coordinator defect, not a reason to split Runs. The contract must say whether the rest of a batch may be acked while one question awaits the person.
- **Fenced or stuck consumer.** Report to the person at once; fix by `run-use` rebind, not a new Run.
- **Task titles (#9).** One open title per issue number, with the number in it. Closeout uses the title only when no dispatch id is known, and escalates duplicates.
- **Enforcement limit (#10).** Rule and test cannot stop a coordinator or person running `run-create`; the launch guard blocks launched agents only; detection comes after the fact.

## Open items that need the owner or a test

<!-- Source: Base (original), Unverified claims, extended per Changes #1, #4, #5, #6, #8, #10 -->

- **INV-001.** If the coordinator's wait stops, one Run still leaves questions unread. Resolved by the age check, which needs code or a contract duty.
- **INV-003.** After a restart the coordinator may be bound to no Run while workers keep writing; obeying "run `run-current` first" is untested. Resolved by the phrase-pinned test plus a disposable restart test.
- **INV-007.** After a restart `run-use` might lose queued messages. Resolved by the disposable test on Orca.
- **INV-008.** A rollover would leave the old Run's workers writing to an unwatched inbox. Resolved by the no-rollover-with-open-workers rule and an owner decision.
- **INV-022.** One question waiting for the person might hold the rest of its batch; the contract is silent. Resolved by an owner or Orca answer, then a contract line.
- **INV-030.** The rule cannot bind whoever runs `run-create`, and detection comes late. Resolved only if the owner accepts the limit; a block would be new, unplanned code.

## Unresolved debate points

<!-- Source: Base (original), updated from diff-analysis.md and Round 2 files -->

- **S-002** (write second-Run conditions into the rule now, or later): V1 55 percent, V2 52 percent. This merge writes them in (#3); the owner may confirm.
- **C-005** (rollover versus per-objective end): slight V1 edge or tie; neither has a close path.
- **X-002** (does history need separate Runs): V1 58 percent in one rebuttal, a tie in the other.

## UNVERIFIED claims

<!-- Source: Base (original), merged with Variant 2, Section Unverified claims -->

- UNVERIFIED: `run-use` after restart loses no queued messages.
- UNVERIFIED: what `consumer_fenced` does and when.
- UNVERIFIED: whether two consumers on one mailbox both get a batch.
- UNVERIFIED: whether one coordinator can hold two waits, or one terminal two bindings.
- UNVERIFIED: how many messages or workers one Run holds before Orca slows.
- UNVERIFIED: that Orca has no Run close or archive path (`docs/user-guide/run-ledger.md` was not read).
- UNVERIFIED: measured cost of extra reads per Run.
- UNVERIFIED: line numbers from files not opened (ledger, probes, observer adapter, launch guard, ledger hook).
- UNVERIFIED: whether a Run is scoped to one project.
- Inference, not tested: one exception is easier to keep than many; one stuck handler delays others in a Run.
- The cap of 2 is a proposal, not a source fact.
