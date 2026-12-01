---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261201-052014
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Add a Run rule to the coordinator contract (issue 755)

Source: ./source.md
Goal: The coordinator contract states, as the owner decided, that a coordinator uses one Orca Run per project and when it creates, reuses or switches a Run; a test keeps that rule from being dropped; the one-Run-versus-many comparison and the open items are written down.

## Constraints

- Owner decision (relayed by the coordinator, 2026-12-01): "Yes, one Orca Run per project." This replaces the earlier gate; the contract rule is written as planned.
- Change no other contract rule text; the new subsection is the only edit to `src/superclaude/core/WORKER-CONTRACT.md`.
- Edit only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and files under `.dev/issues/755/`; never stage or hand-edit anything under `.claude/`.
- No Orca call is made and no Run is created or switched by this plan; the `run-use` test and the owner decision on the three existing Runs stay pending.
- The contract text states only duties a coordinator can follow today. The stray-Run detector, the unread-question age check, a Run-aware `/sc:closeout` and a multi-Run observer are code changes outside this plan; they are recorded in Task 4 as not built and never described in the contract as existing.
- The debate behind the decision is in `.dev/issues/755/run-policy-debate/merged-recommendation.md`; Task 1 and Task 4 take their facts from it and keep its UNVERIFIED labels.

## Phase 1: Write the comparison and record the decision

## Task 1: Write the one-Run versus many-Runs comparison and the decision record

Create `.dev/issues/755/run-policy-comparison.md` from `.dev/issues/755/run-policy-debate/merged-recommendation.md`. It holds a short table comparing one Run per project against many Runs on: where a worker's question is read, what `consumer_fenced` does, what the sweep and the Run ledger can see, cost of switching with `run-use`, and risk of a second Run created by mistake. It also covers, for one Run: one inbox and one wait for every worker, the one-wait-per-inbox rule holding, a simple sweep, one `run-use` on restart; and the risks, each with a mitigation: one inbox mixing unrelated work, a fenced or stuck consumer blocking everything, shared message batches letting a slow handler delay all, per-task history and objective blurring, and a large Run being harder to close or archive. For many Runs it covers the gains (isolation, a clear per-task record) and the losses (the one-bound-Run limit leaving inboxes unread). The mitigations include a per-Task naming convention, per-task report directories, consumer recovery after a fence, a rollover rule, and, for the shared-batch delay, the existing rule that the coordinator handles every message of a batch before it acks plus a per-message handling limit after which a slow handler is escalated to the person. It ends with a decision line: the owner answered yes to one Run per project on 2026-12-01 in chat (relayed by the coordinator). Anything not verified (for example whether `run-use` loses queued messages) is labelled UNVERIFIED.

Acceptance criteria:
- `.dev/issues/755/run-policy-comparison.md` exists, holds the comparison table, and labels each unverified cell UNVERIFIED.
- Every risk listed for one Run has its own mitigation line, the shared-batch risk has a mitigation that names batch handling and the per-message limit, and the file covers Task naming, per-task reports, consumer recovery and the rollover rule.
- The file ends with the decision line (one Run per project, answered yes on 2026-12-01) and asks the owner no further question.

## Phase 2: State the Run rule in the contract

## Task 2: Add a `### Run rule` subsection to WORKER-CONTRACT.md

Depends on: Task 1

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Insert a new `### Run rule` subsection in section 4, directly before the `### What the coordinator owes each worker` heading, in the contract's own plain style, using bullets and no checkbox or numbered list. It states, one bullet each:
- One Run per project is the policy; the coordinator reuses that Run for every worker, dispatch and Task.
- Before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list`. If a Run is bound, it reuses it. If none is bound and `run-list` shows exactly one Run, it binds that Run with `run-use`. If none is bound and `run-list` shows several, it stops and reports to the person. If `run-list` shows none, it runs `run-create` only when the person's instruction in its live conversation names that step, and it records the reason and the new Run id in its run notes.
- After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run to get past an error such as `consumer_fenced`.
- A second Run is made only on the owner's decision given in chat, never on the coordinator's own judgement, and not before the owner has recorded that a disposable test showed `run-use` loses no queued messages, that `/sc:closeout` and the observer handle more than one Run, and that one coordinator can hold a live wait on each Run.
- A rollover to a new Run never happens while the old Run has open workers, because their `worker_done` and `question` messages would go to an inbox no one waits on; it is the owner's decision in chat, and two Runs are never open for new dispatches at once.
- A fenced or stuck consumer is reported to the person at once and fixed by a `run-use` rebind, not by a new Run.
- Each open Task title carries its issue number and is unique per issue, because `/sc:closeout` matches a Task by title when it has no dispatch id.
- A worker or launched agent never runs `run-create` or `run-use` (this extends WC-13).
- This rule is a duty of the coordinator and no hook blocks a coordinator or a person from running `run-create`, so a breach is found only after the fact.

Use no em dash. Source section: "The rule text" of `./source.md`, as amended by the owner's decision and by `.dev/issues/755/run-policy-debate/merged-recommendation.md` (the stray-Run detector, the age check and the cap number are not written into the contract).

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains one `### Run rule` heading placed after WC-6 and before `### What the coordinator owes each worker`.
- The subsection names `run-current`, `run-list`, `run-create` and `run-use` and the phrase "one Run per project", and puts the `run-current` and `run-list` checks before any `run-create`.
- `git diff` of the file shows only added lines for this subsection; no other contract line changes.

## Phase 3: Pin the rule with a test

## Task 3: Add a `run-rule` entry to RULE_PHRASES

Depends on: Task 2

Edit `tests/skills/test_worker_contract.py`. Add a `"run-rule"` key to the `RULE_PHRASES` dict (starts at line 25) as `(None, [<phrases>])`, with phrases copied word for word from the new subsection and each kept on one line there: one that carries "one Run per project", one that carries `run-current` and `run-list` with "before any", one that carries `run-create` with the person's instruction, one that carries `run-use` with "never makes a new Run", one that carries the owner's decision for a second Run, one that carries the rollover rule with "open workers", and one that carries "never runs `run-create` or `run-use`". No new test function is needed: `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` are parametrized over every key.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the new key.
- `uv run pytest tests/skills/test_worker_contract.py -q -k run-rule` selects at least one passing positive case and one passing removal case.
- `make verify-sync` exits 0 after the edits (the source and its `.claude/` dev copies agree).
- Deleting one of the rule phrases from a temporary copy of the contract makes the removal case for `run-rule` fail as expected (covered by the existing parametrized test).

## Phase 4: Record the pending items

## Task 4: Write the pending items file

Create `.dev/issues/755/run-policy-open-items.md` listing what this plan does not do, each with what resolves it and what each answer would do:
- The owner's decision on the three existing Runs `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85` (keep, merge or leave).
- The disposable `run-use` test (what throwaway project and workers it needs, the exact read-only observations to record, and that it needs the owner's grant).
- The six high-severity items from the debate, each in plain words: a stopped coordinator wait still leaves questions unread (INV-001); a coordinator bound to no Run after a restart (INV-003); `run-use` after restart losing queued messages (INV-007); a rollover leaving the old Run's workers writing to an unwatched inbox (INV-008); a question waiting for the person possibly holding the rest of its batch, with the contract silent (INV-022); nothing stopping a coordinator or person from running `run-create` (INV-030).
- Code not built and outside this plan: the stray-Run detector with its baseline (the bound Run plus Runs already in the ledger when the rule ships), the unread-question age check, `/sc:closeout` passing `--run`, and an observer that reads more than one Run.

It names no Orca command that creates or switches a Run in a live session.

Acceptance criteria:
- `.dev/issues/755/run-policy-open-items.md` exists, names all three Run ids, the owner grant the `run-use` test needs, and all six INV items.
- The file lists the four unbuilt code items as not built.
- The file contains no instruction to run `run-create` or `run-use` outside a disposable project.
