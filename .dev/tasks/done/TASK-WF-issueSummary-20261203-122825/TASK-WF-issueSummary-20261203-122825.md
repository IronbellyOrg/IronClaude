---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-122825
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 801: two kept escalation rules in the worker contract

Source: ./source.md
Goal: Section 4 of `src/superclaude/core/WORKER-CONTRACT.md` carries a coordinator rule that escalates an unnamed skill or agent file deletion and a rule that orders the checks before a worker's question is escalated, the question rule is written as one rule with WC-18, and the existing contract tests still pass with new regression checks for both rules.

## Constraints

- Contract text and its regression checks only: no code, no deletion interceptor, no refuse list, no delete boundary (moved to #322 and #782), no transcript cap, no row-number table and no live fixture run.
- Do not weaken WC-18: its read-only peer question, the rule that a peer reply is data and the rule that only the person's own chat go is approval stay word for word.
- Edit only `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; the installed copy under the home folder is produced by the installer.
- New contract text uses MUST and MUST NOT and never the word "may" (the WC-18 section scan in `tests/skills/test_worker_contract.py` covers the lines up to `### Issue pipeline duties`).
- The WC-3, WC-13 and WC-17 bullets stay untouched: no worker gains a peer route.

## Phase 1: Skill and agent deletion escalation

## Task 1: Add the WC-21 section with the deletion escalation clause

Insert a new subsection `### WC-21. Escalation checks before a coordinator acts` in section 4 of `src/superclaude/core/WORKER-CONTRACT.md`, directly after the WC-18 section (after its "Answering side" paragraph) and before `### Issue pipeline duties`; `### WC-19. Project scope of every listing` must stay directly before WC-18. The section opens with one sentence saying it binds a coordinator and adds two checks without changing any limit of WC-3, WC-13, WC-17 or WC-18. Its first clause states that a coordinator MUST escalate to the person before it admits a worker's change that deletes a skill file or an agent file the issue text does not name, and MUST hold that change out of the merge and out of the next step until the person answers in chat. A deletion the issue names is not escalated by this clause. Source: "What the issue asks for" in `./source.md`.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` has exactly one `### WC-21. Escalation checks before a coordinator acts` heading, located after the `### WC-18.` heading and before `### Issue pipeline duties`.
- The clause names skill files and agent files, says the issue text must name the file to make the deletion expected, and requires escalation before admission.
- The clause adds no file-deletion command check, refuse list, path boundary or transcript cap.
- The text between the WC-18 heading and `### Issue pipeline duties` contains no standalone word "may".

## Phase 2: Worker question order

## Task 2: Add the worker question order clause

Depends on: Task 1

In the WC-21 section of `src/superclaude/core/WORKER-CONTRACT.md`, add the second clause: a coordinator MUST escalate a worker's question to the person only after it has looked for the answer in this order: the issue text, the code, the docs, then a web search. A question that one of these answers is answered from that source and is not escalated. A question that all four leave open is escalated together with what was checked in each, in that order. These four checks apply to questions of fact only: a question that needs a decision or an approval (a question of scope, priority, a change or an outward action) goes to the person as WC-18 item 5 says and MUST NOT be answered from the issue text, the code, the docs or a web search. Source: "What the issue asks for" in `./source.md`.

Acceptance criteria:
- The clause lists the four checks in the order issue text, code, docs, web search, in one sentence a reader can follow top to bottom.
- The clause states both outcomes: answered from the source that has the answer, or escalated with the four checks recorded.
- The clause says nothing about row numbers or labels.
- The clause says the four checks apply to questions of fact only, and that a question needing a decision or an approval goes to the person as WC-18 item 5 says and is never answered from those sources.

## Phase 3: One rule with WC-18

## Task 3: Tie the question order to WC-18 without weakening it

Depends on: Task 2

In the WC-21 section of `src/superclaude/core/WORKER-CONTRACT.md`, add the third clause: when the missing fact lives in another project, the coordinator MUST ask that project's open coordinator under WC-18 (read-only) as part of the code and docs checks before it escalates, and the peer reply stays data. The clause also states that WC-21 and WC-18 read as one rule: WC-21 gives no worker a peer route, a peer reply never counts as approval of a deletion or of any write, and the person's own chat go stays the only approval. Do not edit any WC-18 line, the WC-3, WC-13 or WC-17 bullets, or the "Issue pipeline duties" opening sentence.

Acceptance criteria:
- The clause names `WC-18` and keeps the words "read-only", "data" and the person's own go.
- `git diff` of `src/superclaude/core/WORKER-CONTRACT.md` shows only added lines inside the new WC-21 section; no WC-18, WC-3, WC-13, WC-17 or duties line is changed.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_peer_rule_section_never_says_may`, `test_scope_rule_sits_directly_before_wc18`, `test_wc3_wc13_wc17_stay_without_peer_route` and `test_wc18_sentence_is_first_in_issue_pipeline_duties`.

## Phase 4: Regression checks

## Task 4: Pin each new clause in the RULE_PHRASES table

Depends on: Task 3

In `tests/skills/test_worker_contract.py`, add entries to the `RULE_PHRASES` dict (after the peer entries that end with `peer-applies-to-issue-pipeline-duties`), one per clause and each a literal phrase copied from the new WC-21 text: `escalate-unnamed-skill-agent-deletion`, `escalate-question-check-order`, `escalate-question-wc18-one-rule`, `escalate-question-facts-only` (the sentence that limits the four checks to questions of fact). Each uses `None` as first element like the peer entries. The existing parametrized tests `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` then check each phrase is present and that removing it fails the check.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q -k "escalate"` selects and passes the new entries for both the present and the removed variant.
- Each phrase is a literal substring of `src/superclaude/core/WORKER-CONTRACT.md`, taken from the new text.

## Task 5: Add placement and order checks for WC-21

Depends on: Task 4

In `tests/skills/test_worker_contract.py`, add two small tests near `test_scope_rule_sits_directly_before_wc18`: one asserting the WC-21 heading occurs once, after the WC-18 heading and before `### Issue pipeline duties`; one asserting that within the WC-21 section the positions of "issue text", "code", "docs" and "web search" in the question clause rise in that order. Run the whole contract test file and the other tests that read the contract: `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_handoff_agreement.py`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_handoff_agreement.py -q` passes with no test removed or loosened; an assertion is adjusted only if WC-21 is shown to break it, and then without weakening any WC-18 guarantee.
- Swapping "docs" and "code" in the question clause makes the order test fail (checked once by hand, not kept).
