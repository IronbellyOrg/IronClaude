# Issue 755: open items after the one-Run-per-project decision

The owner decided one Orca Run per project (2026-12-01, in chat, relayed by the coordinator). The Run rule is in `src/superclaude/core/WORKER-CONTRACT.md` and pinned by the `run-rule` test. This file lists what that work does not do. Facts come from `.dev/issues/755/run-policy-debate/merged-recommendation.md`; Orca behavior no file in this repo shows is UNVERIFIED.

## 1. The three existing split Runs (owner decision pending)

Runs: `run_c6c0e8864967` (issue 597), `run_3c5063203944` (issue cleanup), `run_71871571be85` (issue 751 claim agent). Orca cannot delete a Run (`docs/user-guide/run-ledger.md`).

| Owner answer | What it would do |
|---|---|
| Keep one as the project's Run, leave the others unused | The coordinator is bound to the kept Run once the owner grants it; the other two stay in the ledger and the stray-Run check, once built, treats them as the baseline |
| Keep one and drain the others first | Each other Run's open workers finish and their messages are read before the switch; nothing is lost, but it takes time |
| Leave all three as they are | Nothing changes; the rule applies to new Tasks only, and the three Runs stay an unread-inbox risk |

## 2. The disposable `run-use` test (needs the owner's grant)

Question: does rebinding a terminal with `run-use` lose queued messages? UNVERIFIED.

- Needs: a throwaway project (not this repository's live coordinator session), a throwaway Run in it, and two disposable workers that send known messages.
- Read-only observations to record: the Run id bound before and after the rebind, the messages queued before the rebind, the messages visible after it, and whether any batch was replayed.
- It needs the owner's grant before anyone runs it. Nothing in this file is an instruction to create or switch a Run outside that disposable project.

## 3. Six high-severity items from the debate

| Item | In plain words | What resolves it |
|---|---|---|
| INV-001 | If the coordinator's wait stops, one Run still leaves questions unread | The unread-question age check (not built) |
| INV-003 | After a restart the coordinator may be bound to no Run while workers keep writing; whether the coordinator obeys "run `run-current` first" is untested | The phrase-pinned test plus a disposable restart test |
| INV-007 | After a restart `run-use` might lose queued messages | The disposable test in item 2 |
| INV-008 | A rollover would leave the old Run's workers writing to an unwatched inbox | The contract's no-rollover-with-open-workers rule plus the owner's decision |
| INV-022 | One question waiting for the person might hold the rest of its batch; the contract is silent | An owner or Orca answer, then a contract line |
| INV-030 | The rule cannot stop whoever runs `run-create`, and detection comes late | The owner accepting the limit, or new blocking code (not planned) |

## 4. Code not built and outside this plan

- Stray-Run detector in the sweep, with its baseline defined as the bound Run plus the Runs already in the ledger when the rule ships. Not built.
- Unread-question age check (a question unanswered after N minutes, read from the inbox; N is unset). Not built.
- `/sc:closeout` passing `--run` or checking a Run id (today it searches only the bound Run). Not built.
- An observer that reads more than one Run (today `--questions` needs one `--run <runId>`). Not built.
