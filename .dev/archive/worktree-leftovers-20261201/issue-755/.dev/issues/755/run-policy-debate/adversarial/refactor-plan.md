# Refactoring Plan

Base: Variant 1 (`variant-1-sonnet-architect.md`). Other input: Variant 2, Round 2 files, `invariant-probe.md`. Approval: auto-approved (non-interactive run).

## Planned changes

| # | Change | Source | Target in base | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|
| 1 | Narrow the headline claim to "one Run removes the unbound-inbox class of failure"; state plainly that it does not prevent a stopped wait, an unbound coordinator, an unacked batch or a fence | R2A1 W5, INV-001 to INV-006 | Position, Strongest argument 1 | Both advocates agreed the strong claim is false; the probe found six falsifiers that survive with one Run | Low |
| 2 | Add a stray-Run detector to the sweep with a defined baseline: the allowed set is the bound Run plus Runs already in the ledger when the rule ships; legacy Runs are named as invisible to it | V2 U-004, INV-012, INV-013, INV-014 | Risks section, new item | Both advocates adopted it in Round 2; the probe shows an undefined baseline fires on day one | Medium |
| 3 | Add written preconditions for any owner-approved second Run: a disposable test shows one coordinator can hold two live waits and `run-use` loses no queued messages; closeout passes `--run` or checks a Run id; the observer is called once per open Run; a stated cap number (proposal: 2, the owner may change it) | V2 U-005, K3, INV-020 | "When to abandon" and Position | Closes the drafting gap V2 raised (S-002) | Low |
| 4 | Make rollover safe: no rollover while the old Run has open workers, because their `worker_done` and `question` messages would go to an inbox nobody waits on (that recreates the 2026-11-23 failure); a rollover is an owner decision in chat | INV-008, R2A1 W2 | Position, Risks | The probe's HIGH finding; both advocates left the old-inbox step unspecified | High if skipped |
| 5 | Add an unread-question age check (a question unanswered after N minutes, read from the inbox) because the detector watches Run ids, not message age | INV-001, INV-014 | Risks section, new item | The failure was about message age, not Run count | Medium (needs code or a contract duty; outside the contract text) |
| 6 | Add a contract line saying whether the rest of a batch may be acked while one question waits for the person | INV-022 | Risks, shared batches | The probe's HIGH finding; both advocates marked the blast-radius point a tie and left it open | Medium (needs owner or Orca clarification) |
| 7 | Widen the stuck-batch wording to three causes: a slow handler, a failed notes write (`WORKER-CONTRACT.md:107`), an unknown-type sender (`:108`, which says "never silently acked", not "held"); send each to the existing rule | R2A1 W1, R2A2 K8 | Risks, shared batches | Conceded by both | Low |
| 8 | Make the `run-use` restart test a precondition of the single-Run default too, not only of a second Run | INV-007 | Risks, restart | The restart risk exists on every restart | Medium |
| 9 | Make unique open Task titles normative (one open Task title per issue number) and note that closeout uses the title only when no dispatch id is known | R2A1 W4, INV-015 | Risks, blurred history | `settle.sh:1149-1165` escalates on duplicates | Low |
| 10 | State the enforcement limit: the rule and its phrase-pinned test cannot stop a coordinator or a person from running `run-create`; the launch guard blocks launched agents only; detection reports after the fact | INV-030, AR finding 1 | Risks, new item | The probe's HIGH finding | Medium |
| 11 | Add `run-list` before any `run-create` to the rule and name the branches (`run-current` null with one Run in `run-list`: bind it; several: stop and report; none: `run-create` only on the person's instruction) | INV-011, issue 755 done-when 3 | Position | Matches the issue and the Augment review of the plan | Low |

## Changes NOT being made

- V2's "many Runs allowed by default under four conditions": the safe default is one Run (C-001, C-002, X-001 won by V1; V2's own abandon rule makes the cap one without an untested binding).
- V2's mitigation "close and ledger-mark a Run done so the sweep skips it": nothing read shows a done mark that the sweep honors (`sweep/commands.py:279` reads all ledger entries with no status filter).
- V2's "no worker in a Run without a live wait" as a standalone rule: with one Run the wait already exists; it returns inside change 3 for a second Run.

## Review status

Auto-approved. Unresolved diff points carried forward: S-002 (V1 55 percent vs V2 52 percent), C-005 and X-002 (V1 slight edge or tie).
