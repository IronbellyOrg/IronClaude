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
Goal: The owner gets a written one-Run-versus-many comparison, the coordinator contract then states when a coordinator creates, reuses or switches an Orca Run, a test keeps that rule from being dropped, and the owner's open questions are written down.

## Constraints

- Change no other contract rule text; the new subsection is the only edit to `src/superclaude/core/WORKER-CONTRACT.md`.
- Edit only `src/superclaude/`, `tests/` and `.dev/issues/755/`; never stage or hand-edit anything under `.claude/`.
- No Orca call is made and no Run is created or switched by this plan; the `run-use` test and the owner decision on the three existing Runs stay pending.
- The one-Run-per-project line is the recommended default and is marked in the comparison file as awaiting the owner's go. Task 1 writes the comparison and the decision question first; the contract text in Task 2 is written only after the owner gives that go in chat (Task 2 gate), and until then the implementer stops after Task 1 and reports.

## Phase 1: Write the comparison for the owner

## Task 1: Write the one-Run versus many-Runs comparison

Create `.dev/issues/755/run-policy-comparison.md` with a short table comparing one Run per project against many Runs on: where a worker's question is read, what `consumer_fenced` does, what the sweep and the Run ledger can see, cost of switching with `run-use`, and risk of a second Run created by mistake. It also covers, for one Run: one inbox and one wait for every worker, the one-wait-per-inbox rule holding, a simple sweep, one `run-use` on restart; and the risks, each with a mitigation: one inbox mixing unrelated work, a fenced or stuck consumer blocking everything, shared message batches letting a slow handler delay all, per-task history and objective blurring, and a large Run being harder to close or archive. For many Runs it covers the gains (isolation, a clear per-task record) and the losses (the one-bound-Run limit leaving inboxes unread). The mitigations include a per-Task naming convention, per-task report directories, consumer recovery after a fence, a rollover rule for when a second Run is allowed, and, for the shared-batch delay, the existing rule that the coordinator handles every message of a batch before it acks and a per-message handling limit after which a slow handler is escalated to the person instead of holding the batch. State the recommendation (one Run per project) and mark it as awaiting the owner's go. Facts come from `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/ledger.py`, `src/superclaude/cli/observe/commands.py` and `.dev/issues/755/analysis/analyze-sweep.md`; anything not verified (for example whether `run-use` loses queued messages) is labelled UNVERIFIED.

Acceptance criteria:
- `.dev/issues/755/run-policy-comparison.md` exists, holds the comparison table and the recommendation line, and labels each unverified cell UNVERIFIED.
- Every risk listed for one Run has its own mitigation line, the shared-batch risk has a mitigation that names batch handling and the per-message limit, and the file covers Task naming, per-task reports, consumer recovery and the rollover rule.
- The file asks the owner exactly one decision question (one Run per project, or many) with one line per answer saying what it does.

## Phase 2: State the Run rule in the contract

## Task 2: Add a `### Run rule` subsection to WORKER-CONTRACT.md

Depends on: Task 1

Gate: do this task only after the owner has answered the decision question of Task 1 in chat with one Run per project; without that go, stop and report instead of editing the contract.

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Insert a new `### Run rule` subsection in section 4, directly before the `### What the coordinator owes each worker` heading, in the contract's own plain style. It states, one bullet each: one Run per project is the default; before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list` and reuses the bound or an existing Run; the coordinator runs `run-create` only when the person's instruction in its live conversation names that step, and records the reason and the new Run id in its run notes; `run-use` is run only on the person's instruction, after the old Run's inbox has been read and acked to empty, and `/sc:sweep` then covers both Runs; a worker or launched agent never runs `run-create` or `run-use` (this extends WC-13). Use no checkbox and no numbered list. Source section: "The rule text".

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains one `### Run rule` heading placed between WC-6 and `### What the coordinator owes each worker`.
- The subsection names `run-current`, `run-list`, `run-create` and `run-use` and the phrase "one Run per project", and puts the `run-current` and `run-list` checks before any `run-create`.
- `git diff` of the file shows only added lines for this subsection; no other contract line changes.

## Phase 3: Pin the rule with a test

## Task 3: Add a `run-rule` entry to RULE_PHRASES

Depends on: Task 2

Edit `tests/skills/test_worker_contract.py`. Add a `"run-rule"` key to the `RULE_PHRASES` dict (starts at line 25) as `(None, [<phrases>])`, with phrases copied word for word from the new subsection: one that carries "one Run per project", one that carries `run-current` and `run-list` with "before any", one that carries `run-create` with the person's instruction, one that carries `run-use` with "acked to empty", and one that carries "never runs `run-create` or `run-use`". No new test function is needed: `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` are parametrized over every key.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the new key.
- `uv run pytest tests/skills/test_worker_contract.py -q -k run-rule` selects at least one passing positive case and one passing removal case.
- `make verify-sync` exits 0 after the edits (the source and its `.claude/` dev copies agree).
- Deleting one of the five rule phrases from a temporary copy of the contract makes the removal case for `run-rule` fail as expected (covered by the existing parametrized test).

## Phase 4: Record the pending owner items

## Task 4: Write the pending items file

Create `.dev/issues/755/run-policy-open-items.md` listing the two items this plan does not do: the owner's decision on the three existing Runs `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85` (keep, merge or leave, with what each answer would do), and the disposable `run-use` test (what throwaway project and workers it needs, the exact read-only observations to record, and that it needs the owner's grant). It names no Orca command that creates or switches a Run in a live session.

Acceptance criteria:
- `.dev/issues/755/run-policy-open-items.md` exists and names all three Run ids and the owner grant the `run-use` test needs.
- The file contains no instruction to run `run-create` or `run-use` outside a disposable project.
