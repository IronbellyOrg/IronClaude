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

## Review feedback to apply in the regenerated plan

The first plan for this source was reviewed (reflect, Tier 2: two independent reviewers, adversarial merge, citation validation; report .dev/reflect/pre-remediationSourc-20261222192539/REPORT.md, merged card .dev/reflect/pre-remediationSourc-20261222192539/adversarial/merged-card.yaml) and failed with four blocking findings. The regenerated plan must repair every blocking finding below, and must not repeat the defects of the other findings listed after them. In the finding text, PLAN means the first plan, SPEC means .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md.

Blocking findings to fix:

- F1 (Missing, HC1): the plan has no replay of both real exchanges through the real `superclaude asks answer` entrypoint on a COPY of the live ledger and transcript with a negative witness on the reverted gate. The dry run of the first plan called the reader and the rule on the live files and skipped the command's own checks. The command requires the record `cwd` to equal the Coordinator checkout root (decision_commands.py:471-477) and writes to `checkout.source_path` (decision_commands.py:611); the ledger read covers every registered worktree source (decision_store.py:581-598 lists the worktrees; `_read_world` at decision_commands.py:159-199 reads each source). The fix: a Task 3 acceptance bullet that names the harness (an in-process run with a fake git runner over copies of all sources and mirrors, as in tests/asks/test_decision_matching.py:974-983, or a scratch repository with a `Coordinator` branch), starts the log with the outstanding count and both asks' status and requires at least 2 outstanding entries so the sole-open rule cannot decide the result, replays both owner records, shows both closings (exit 0 `applied`, exactly two new closing lines in the copy), shows the same replay on the reverted gate refusing with exit 2 `ambiguous`, and shows the same sha256 of the live ledger and transcript before and after; evidence in `./artifacts/t3-replay.log`.
- F2 (Missing, regression gate and HC5): the first plan never ran `make lint` or the whole test suite and never named the independent review. Tests outside tests/asks guard named constraints: tests/sweep/test_asks.py:2489-2497 (the sweep prefix tuple and `_is_human_reply`) and tests/engine/test_import_boundaries.py:38 (what the asks package may import). The fix: the final task's acceptance criteria run `make lint`, `uv run pytest -q` (the whole suite) and `git diff --quiet` of `src/superclaude/cli/sweep/asks.py` against the base commit; a Constraints line says that after the last task the independent post review (`/sc:reflect --mode post`) and the pull request review monitor run and are not tasks.
- F20 (Safety, Gate 0 wiring): the first plan placed the summary-record and sidechain-record refusals inside the reader, which is called only when the sole-open path does not apply, so the bound-code, correction and sole-open paths could record a summary record as the owner's answer (decision_commands.py:605-608 is the shared owner check and has neither refusal; decision_commands.py:655-685 are the branches; SPEC:15-18; sweep/asks.py:83-92). The fix: the answer-path task adds the summary-record and sidechain-record refusals to the shared check right after `_owner_record` returns (before every answer branch), leaves `_owner_record` (lines 422-478) untouched, does not route the summary through `dm.refuse_machine_record` (SPEC:18), and pins the exit code and reason token of the new refusal; the reader skips sidechain records as relay source, as the R7 shown record and as a boundary, and keeps summary records as boundaries; the owner-record refusal acceptance bullet moves from the reader task to the answer-path task; verification runs through the real command on the sole-open, bound-code and correction paths, and a sidechain assistant record that quotes the question does not satisfy R7 (SPEC:50).
- F21 (Safety; the debate agreed medium, the invariant probe did not, so it is carried as blocking): the first plan's reader task applied the "ledger question must appear as a contiguous run" check to relays in general, while SPEC:36 exempts assistant-text relays. A paraphrased assistant-text relay of a competing question was then dropped and the named ask was accepted where R5 requires `several_fit` (SPEC:49), a closure the owner never approved (SPEC:9). The fix: the reader task restricts the contiguous stored-question comparison to tool_result relays (the question portion after the blank line that follows the Kind line and before the next line that is exactly `---`), points at the specification's rules as Task 1 does, and adds two acceptance checks: a marked assistant relay with a paraphrased question stays a candidate but does not satisfy the verbatim-display condition for a bare affirmation; a reply that fits the named ask and a competitor relayed only as a paraphrased assistant-text relay is refused `several_fit`.

Medium findings: fix them too in the regenerated plan, and do not repeat these defects:

- F3: the candidate fields of the refusal omit the relay record uuid that SPEC:65 lists. The fix: Task 1 and the answer-path task list `ask_id`, `code`, `question` (at most 80 characters), `fits` and `relay_uuid`, and a refusal test asserts the exact key set of one candidate and that `relay_uuid` equals the fixture's relay record uuid; the docs task lists the key.
- F4: the first plan described only the flattened-question label parser. SPEC:48 takes labels from `options[].label` when present, else from the parser (labels are read from `options` by `_labels` at decision_ingest.py:409-413; options are viewed as `{label, description}` at decision_ingest.py:814-825). The fix: a Task 1 acceptance bullet: an ask with `options: [{"label": "Ship the launcher"}]` and no `Options:` block fits a reply containing "ship the launcher", and when `options` is non-empty the parser is not used (a mutant that ignores `options` fails it); and a row in which a competitor's label is only in its `options` list and the reply fits both asks is refused `several_fit`.
- F7: REQ-1628001 and REQ-1628008 had no id token in the plan, and the deferral bullet dropped "without closing unrelated entries" and "without fabricating a replacement owner message" (.dev/issues/1628/criteria.md:10). The fix: name REQ-1628001 in the answer-path task's acceptance criteria, and give the deferred hand-off one Constraints bullet that names REQ-1628008, both record uuids, the resolved-history check through `superclaude asks outstanding --json --all`, and both omitted clauses.
- F8: the first plan cited test rows "A1 to A8 and R1 to R14", which SPEC:133-149 does not number (it lists seven accept bullets and six guard bullets). The fix: say "the accept and guard behaviours listed under the Test plan of the specification" and list the behaviours.
- F9: both window bounds refuse with `window_overflow` (SPEC:25) but the first plan tested only the line bound. The fix: with `RELAY_WINDOW_BYTES` set to a small value in the test, a window one byte over refuses `window_overflow` and the same window one byte under yields the relay (a mutant that drops the byte check fails it).
- F13: "the module still imports no file, clock or Orca code" named no check, and tests/engine/test_import_boundaries.py:32-34 allows those imports for the asks package as a whole. The fix: an AST test (or a stated read of the diff) that the import set of decision_match.py after the change equals its base set (hashlib, re, dataclasses, typing, sweep.asks); adding `import os` makes it fail.
- F22: the reader's compact-JSON byte filter does not parse owner records that the existing `AnswerWorld.transcript` writer produces, because it writes `json.dumps(r, ensure_ascii=False)` with spaces after colons (test_decision_matching.py:1005-1015, 1028-1035). The fix: the reader-test instructions require compact serialization (`separators=(",", ":")`) for the new transcript fixtures, and a test that an owner record with no relay marker and a later assistant paraphrase are both parsed.

Notes (cheap to fix, never at the cost of the above):

- F6: the HC3 classifier log also lists, for each `<task-notification>` record in the slice, the `_settle` result (machine record, no closing) and the sweep detector result (unchanged from base).
- F11: failing-first evidence is recorded in `./artifacts/failing-first.log` (the new CLI-level tests run on the base code, each failing on an assertion and not on an import).
- F14: say "keep every existing assertion and add a `candidates` check", and cite test_decision_matching.py:1265-1267 and 1270-1280 for the two refusal tests.
- F16: `format_body` is at src/superclaude/cli/asks/relay.py:424 (the relay id line is at 435); the `AnswerWorld` class and its `world` fixture are at tests/asks/test_decision_matching.py:958-1063.
- F17: Task 6 checks only the rule text changed with `git diff -U0` for the two files, each hunk inside the 7.5 rule, the exit-2 table row or the refusal-key rows.
- F19: name the live Coordinator transcript and ledger sources in the replay and classifier tasks: the transcript is under the Coordinator checkout's `.claude/projects` folder (`...-worktrees-IronClaude-Coordinator/9d81e243-524f-42ae-b05c-865bfd363a0c.jsonl`, 88 MB, see tier1-observation.md:26) and the ledger is the Coordinator checkout's `.dev/decisions/Coordinator.jsonl`; both are read only through copies.
- F23: pin a notice-delivered relay (SPEC:137) as not counted, so `no_relay_evidence` (SPEC:35); and replace "`--withdraw` follows the same rules" with concrete cases: fitting words lead to `withdrawn` applied, non-fitting words lead to `no_fit`, a bare "no" follows R7 (SPEC:125).

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-203531 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-203531/)
- Review report: .dev/reflect/pre-remediationSourc-20261222203841/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261222-214024 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-214024/)
- Review report: .dev/reflect/pre-remediationSourc-20261222203841/rereview-3-of-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-remediationSourc-20261222-214956 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-214956/)
- Review report: .dev/reflect/pre-remediationSourc-20261222203841/medium-findings-review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
