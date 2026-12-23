# Remediation source: asks answer accepts the owner's plain chat answers when the relay evidence names one question (issue 1628)

## Summary

`superclaude asks answer` (src/superclaude/cli/asks/decision_commands.py:680-683) refuses an owner reply that carries no `q-` code as `ambiguous` unless the named ask is the only outstanding entry in the whole ledger, so with many open entries almost every plain reply is refused and answered questions stay open. The owner decided (issue 1628, 2026-12-22, quoted in .dev/issues/1628/issue-summary.md): the answers given should suffice; where a reply is refused for genuine ambiguity the coordinator relays the refusal, validates that it was truly ambiguous, and suggests an improved answer to send and record; a suggestion is never recorded as the owner's answer. Diagnosis: .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/REPORT.md (Tier 2, confidence 0.80). The chosen design is the adversarial-debate winner, repaired by a three-round self-review: .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md. READ THAT FILE IN FULL: it holds the exact rules (Gate 0, reader and window, relay grammar, competitors, rules R1-R9, label parser, refusal payload, contract bullet, watch.md line, docs text, test plan A1-A8, R1-R14 and the additional tests) and is the specification of this plan. Report notes carried from the final self-review are in REPORT.md under "Implementer notes".

This is a documented-rule change at the owner's direction: requirements section 7.5 and docs/reference/decision-ledger.md:108 change with the code.

## Files to change

- `src/superclaude/cli/asks/decision_match.py`: pure rule `relay_target`, the fit test (option label of 4+ characters that is not an affirmation word; whole-token number of 3+ digits `(?<![0-9A-Za-z_])[0-9]{3,}(?![0-9A-Za-z_])`), the label parser for the flattened stored question (text between `Options:` and `Recommend:`/`Evidence:`, split on ` - ` before a capital or digit, label before the first `: `), and `<task-notification>` added to `MACHINE_PREFIXES` (this tuple only, not the sweep tuple).
- `src/superclaude/cli/asks/decision_commands.py`: a separate forward-pass reader `_relays_before` called after `_owner_record` (which stays untouched); replace the whole-ledger gate at lines 680-683 by R1-R9; `_Stop` gets an optional `extra` dict merged by `answer_command` into the refusal output only (`detail`, `candidates`, `window_start_uuid`, `owner_record`, `dropped`); update the docstring token list. `_closing_event` stays the only closing-event builder and `evidence` stays unchanged.
- `tests/asks/test_decision_matching.py`, `tests/asks/test_decision_authority.py`: failing-first tests (the matrix and additional tests of the merged proposal, one test per refusal reason, mutant-named guard rows); the existing refusal tests (test_decision_matching.py:1112, 1270; test_decision_authority.py:1685) keep their assertions plus a `candidates` check; the sole-open success tests (test_decision_matching.py:1102-1109, 1257-1258) keep passing through R1.
- `src/superclaude/core/WORKER-CONTRACT.md`: the "Plain owner replies" bullet after the S14 "What counts as answered" bullet (about line 158).
- `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`: one pointer line (scaffold; 25-line cap; installed path `~/.claude/WORKER-CONTRACT.md`).
- `tests/skills/test_worker_contract.py`: a `RULE_PHRASES` entry pinning the bullet ("need not type a code", "never recorded as the owner's answer", "only the owner's next reply is recorded", "exactly as typed").
- `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (section 7.5, line 484) and `docs/reference/decision-ledger.md` (line 108 and the `candidates` keys): rewritten to the new rule.

Files that MUST NOT change: `_closing_event` and the stored `evidence`; the sweep prefix tuple `src/superclaude/cli/sweep/asks.py:39-46`; any `.claude/` copy (edit `src/superclaude`, run `make sync-dev`, never stage `.claude/`).

## Acceptance criteria

Each criterion of issue 1628 (quoted in .dev/issues/1628/criteria.md) maps to a checkable outcome:

- REQ-1628001: with a relay of one outstanding question in the window and the owner's plain reply fitting it, `asks answer` closes exactly that question while other entries stay open; the owner types no code. Check: the accept rows A1 and A2 of the test plan, `uv run pytest tests/asks/test_decision_matching.py tests/asks/test_decision_authority.py -q`.
- REQ-1628002: a reply that fits two relayed questions, or fits none, or is itself a question, is refused with reason `ambiguous`, a specific `detail` and a `candidates` list; the contract bullet states the coordinator's refusal procedure (tell the owner, re-read the original relay and record, explain remaining interpretations, suggest one clearer reply; a suggestion is not an answer until the owner sends it and it is recorded). Check: the guard rows and the contract pin test.
- REQ-1628003: both real replies are covered by fixtures built from the real layout and the two real stored questions (q-8f5f00 flattened `Options:` line; q-be8830 number 1301); with 5+ unrelated open asks exactly the named question leaves the outstanding view and the owner's exact words and the owner's record uuid appear in resolved history. Check: the fixtures and a resolved-history assertion in the targeted command above.
- REQ-1628004: two relayed questions that both fit remain open despite an explicit command-line target; a reply ending in `?` closes nothing. Check: guard rows in the targeted command.
- REQ-1628005: the refusal flow is covered by the contract text and an isolated refused-then-clarified exchange fixture (refusal with candidates, a coordinator suggestion that never appears in the ledger, the owner's clearer reply recorded with its own record uuid). Check: the A8 row and the contract pin test (`uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_protocol.py -q`).
- REQ-1628006: a machine record (including text containing `[ASK-RELAY]` and `<task-notification>`), the wrong transcript, a conflicting or duplicate code, a stale `payload_hash` and stale saved-question evidence (relay text not matching the ledger question) never become accepted answers; repeating an accepted recording adds no duplicate closing line. Check: the guard rows and the retry rows.
- REQ-1628007: the worker contract states the full flow, including preserving the owner's words and never turning a suggestion into approval. Check: `RULE_PHRASES` pin.
- REQ-1628008: after the fix lands the coordinator records the two original refused replies (q-8f5f00, record c95bbd15-661c-4c5b-87bc-c167135db75c; q-be8830, record 1058960e-2b57-458d-a4ae-31e1c47d5679) from their real transcript records and verifies both in resolved history without closing unrelated entries. This is an operations step by the coordinator after merge: the plan lists it as a hand-off note and a deferred item, not as a code task.

Regression gate for the implementation (from the Makefile and CLAUDE.md): `make test` (or `uv run pytest`), `make lint`, `make sync-dev` then `make verify-sync`.

## References

- .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/REPORT.md (diagnosis, evidence, implementer notes)
- .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md (the specification)
- .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/adversarial/base-selection.md, debate-transcript.md (why this variant)
- .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/self-review.md (three reviews and their findings)
- .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/tier1-observation.md (the live-transcript evidence and the measured windows)
- .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/impact/impact.md (impact of the changed symbols: `refuse_machine_record` also feeds the tick path `_settle` in decision_ingest.py:586)
- .dev/issues/1628/issue-summary.md, .dev/issues/1628/criteria.md (the owner's request and the acceptance criteria)

## Pipeline Hardening

The closure verdict at diagnosis time is `advisory` (see hardening-closure.md); the plan must carry these as acceptance tasks:

- HC1: replay both real exchanges (record uuids above) through the real `superclaude asks answer` entrypoint against a COPY of the live ledger and transcript (never the live files) and show that exactly q-8f5f00 and q-be8830 close; negative witness: the same replay on the reverted gate refuses.
- HC2: a producer / transformer / consumer list for the relay window (relay.py `format_body`, the host transcript writer; `_relays_before` and the label parser; `_answer`, plus the sibling consumers of `MACHINE_PREFIXES` and `_is_human_reply`: the sweep detector and decision_ingest `_settle`).
- HC3: run the classifier over a full real transcript slice (both windows) and assert per-consumer outcomes: `<task-notification>` and orchestration notices are not boundaries and not accepted as owner records; the summary record is a boundary.
- HC5: independent reviewer: `/sc:reflect --mode post` and the pull request review monitor; the coordinator's REQ-1628008 recording is the live off-path check.

## Constraints and out of scope

Constraints: single closing-event builder; chat is the only written channel; own-transcript and human-record checks; a `?` reply is `context_request`; stale `payload_hash` never closes; retry is a no-op; decision_match.py stays pure; no free text closes through the tick path; edits under `src/superclaude/` only, then `make sync-dev`; never stage `.claude/`.

Out of scope (name them as follow-ups, do not implement): the `--corrects` fit gate; `<task-notification>` accepted by the sweep's `_is_human_reply` for marker asks; an append-time lock against double closure; any change to the sweep callers; the "unambiguous issue reference" route of REQ-1628001 beyond the number test inside the relay window.
