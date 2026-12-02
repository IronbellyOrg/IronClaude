# Merge log: issue 772 stage flow

## Metadata

- Base: Variant 1 (opus:architect), `variant-1-opus-architect.md`
- Plan: `refactor-plan.md` (C1 to C12; four "Changes NOT Being Made")
- Executor: merge-executor (model claude-gw-tier1a), run by the /sc:adversarial pipeline
- Output: `merged-output.md` (4507 words without HTML comments; 4896 by `wc -w` including provenance comments and code tokens)
- Status: COMPLETE, 12 of 12 changes applied, 0 failed, 0 skipped; two issues escalated for the design step (see Validation, Contradictions)
- Timestamp: 2026-12-02
- Inputs read: base, plan, `base-selection.md`, `debate-transcript.md`, `round2-variant-1.md`, `round2-variant-2.md`, `round2-variant-3.md`, `invariant-probe.md`, `variant-2-sonnet-analyzer.md`, `variant-3-haiku-backend.md`, `../../enrichment/codebase-context.md`
- Source re-checked by this merge (read-only): the relaunch phrase occurs in exactly `worker-brief.txt:27`, `WORKER-CONTRACT.md:331`, design `:66`, `:80`, `test_brief.py:30`, `test_worker_contract.py:3992` (outside `.dev/`); `launch-prompt.md:26-49`; `cli.py:40-57` (`--stage` default `plan` at `:55`); `test_issue_protocol.py:1026` literal; `claim.md:105`; `worker-brief.txt:22`; `templates/next-steps.md:5-6`; design spelling `full submit` at `:5,11,17`. No git writes, no GitHub, no tests.

## Changes applied

| Change | Status | Before | After | Provenance tag |
|---|---|---|---|---|
| C1 | applied | Base section 1: nine-row fact table, Full in "six" places, `issue.md:49` stale with no test or doc list | Eleven-row table: relaunch sentence in four places (INV-021), Full places extended (INV-017), Full Submit cells row (INV-018), stale `--pipeline none` in four files with `test_issue_command.py:251` (INV-016); new 1.1 Root causes from Variant 2; UNVERIFIED list kept and extended | `Base (original, modified)` on section 1; `Variant 2 (sonnet:analyzer), Section 2, merged per Change #C1` on 1.1 |
| C2 | applied | R-A2 put `STAGE_CHAINS` in `orca_worktree.py`; R-A3 a new coupling test there | R-A2 points to the package module (R-C1), nothing in `orca_worktree.py`; R-A3 adds the verbatim section 14.4 sentence; R-A4 names the three existing `test_cycle.py` pins and drops the six-destination expansion | `Base (original, modified) ... per Change #C2` |
| C3 | applied | R-B1 only | R-B1 kept; R-B2 marks zero, one and many tasklist tests optional (`claim.md:109-111` unchanged) | `Base (original, modified) ... per Change #C3` |
| C4 | applied | Base section 4: check inside `orca_worktree.py prompt`, underscore reasons, R-C1 to R-C7 | Whole section replaced by the merged design: R-C1 to R-C12 map one-to-one to plan items 1 to 12 (module, spelling rule, sequences, hyphen reasons plus `next-steps-unreadable`, terminal-chain rule, `claim.md` rule coupling, verb, Wave 5 step with repair once and blocked handoff, `--check-steps` backstop with same-byte rule, level-none adoption, gaps, tests) | `Variant 1 (opus:architect), round2-variant-1.md Section 3, with Variant 2 ... M1, M2, M3 and Variant 3 ... Sections 2, 3, 4, merged per Change #C4` |
| C5 | applied | None (debate had dropped the governed adoption check) | New 4.1 R-C13: H2 coordinator `steps-check` on every ready record that names a stage; states the reversal; choice versus a `steps_checked` marker OPEN (O-6); marked NOT DEBATED | `invariant-probe.md INV-003 (HIGH), merged per Change #C5; NOT DEBATED` |
| C6 | applied | R-D1 "Full: the agent runs ... leaves every change unstaged ..." placed in six files including `launch-prompt.md:36` | R-D1 is the plan's canonical sentence verbatim; R-D2 five files; R-D3 not in `launch-prompt.md:36`, A5 outside the sentence; R-D4 design cells `:19`, `:22`, `:23`; R-D5 manual versus watcher (`launch.py:139-142`); R-D6 identical-sentence and "one local commit" absence test | `Variant 2 ... M5, and Variant 3 ... Section 3(e), merged per Change #C6` |
| C7 | applied | None | New 5.1 R-D7: scope "stage nothing" in the `full` block of `launch-prompt.md:36` to allow `.dev/tasks/`, keep pinned tokens, design step checks `worker-brief.txt` staging lines; marked NOT DEBATED | `invariant-probe.md INV-019 (HIGH) ... merged per Change #C7; NOT DEBATED` |
| C8 | applied | Base R-D4 fixed `issue.md:49` alone | 5.2: R-D8 (`issue.md:49` with `test_issue_command.py:251` and three docs), R-D9 (HOW-WE-WORK and byte-copy, user guide, two designs), R-D10 (`claim.md:183` and two docs, INV-023); INV-020 moved to open item O-5 | `Base R-D4 (original, modified) plus invariant-probe.md INV-016, INV-017, INV-020, INV-023, merged per Change #C8` |
| C9 | applied | R-T1 "Relaunch: after the coordinator's move to In review, only an approver's move to Implement re-arms ..." and a table row "at full the agent runs it" | R-T1 is the Variant 3 one-liner verbatim; per-Status table rows corrected to match it (last observed Status, advance marker, no start guarantee, fresh claim-status, live idle agent); R-T3 adds `test_brief.py:30` and the four-file absence test | `Base (original, modified) ... R-T1 replaced per Change #C9` |
| C10 | applied | R-W1 replaced only the plan sentence of `:33` | R-W1 generic paragraph opening verbatim (includes "for a claim with no stage block below", INV-015); R-W2 plan exception verbatim; Implement exception kept; R-W3 design `:197`; R-W4 test lines `1294-1303` and `4273-4278` | `Base (original, modified) ... per Change #C10` |
| C11 | applied | Three base risks | Base risks updated; Variant 3 store and operations risks added (adoption key, 10 and 50 caps, non-atomic completion, A5); new section 10 Open items O-1 to O-4 (INV-001, INV-002, INV-004, INV-012) | `Base (original, modified) ... per Change #C11`; section 10 tag `... per Changes #C11 and #C8; O-6 per Change #C5; O-7 per Change #C4 item 10` |
| C12 | applied | Base sections 8 and 10 | Kept; R-X3 adds no change to `cycle.py`, `record.py`, `launch.py`, `END_STATUS`, `STAGE_MOVES`, `_RESETTABLE`, expansion not required, `launch.py:126` noted only; out of scope gains the plan's not-adopted approaches | `Base (original), with additions per Change #C12`; out of scope `Base (original), plus additions per Change #C12 and the plan's "Changes NOT Being Made" table` |

Also added as the task required: section 11 Owner decisions (options a1 to d3, one recommendation each, effect of each). The base option labels A1 to D3 were relabelled a1 to d3 so they cannot be confused with plan change IDs C1 to C12; this is a label change only.

## Executor decisions inside the plan's sources (not new features)

- R-C8: at level none Wave 8 does not run (`claim.md:151`), so a second refusal prints only `W-NEXT-STEPS-INVALID`, and the Final output reports the invalid file instead of telling the person to run its commands (`claim.md:187`). Source: `round2-variant-1.md` section 3 caller 1 and `round2-variant-3.md` section 3(c), both named C4 sources. Without it, plan item 8 ("write the Wave 8 handoff") and plan item 10 ("never to be hand-run") would contradict `claim.md:151,187`.
- Section 6 table rows rewritten to agree with the C9 sentence; the base row "at full the agent runs it" was withdrawn by its own advocate (`round2-variant-1.md` section 1, row 8).

## Post-merge validation

### Structural

- Heading hierarchy: one H1, twelve H2 (sections 1 to 12), H3 only under H2 (1.1, 4.1, 5.1, 5.2, four owner questions). No level gaps. PASS.
- Section order follows the base (facts; a; b; c; d; relaunch; Worktree with Plan; common requirements; risks; out of scope), with Open items and Owner decisions inserted between risks and out of scope. PASS.
- Provenance: top comment present; 17 `Source:` tags, one per section or significant block. PASS.

### References

- Every `R-` identifier used (39) is defined exactly once in bold: R-A1 to R-A4, R-B1 to R-B2, R-C1 to R-C13, R-D1 to R-D10, R-T1 to R-T3, R-W1 to R-W4, R-X1 to R-X3. PASS.
- Open items O-1 to O-7 all defined in section 10 and referenced from R-C10, R-C11, R-C13 and section 11. PASS.
- INV items cited (001, 002, 003, 004, 007, 008, 010, 012, 015, 016, 017, 018, 019, 020, 021, 022 in tags, 023) all exist in `invariant-probe.md`. PASS.
- Debate points cited (C-001, C-003, C-005, C-011, C-012, X-002) exist in `debate-transcript.md`. Plan changes C1 to C12 appear only in provenance tags and this log. PASS.
- File:line citations were taken from inputs read by advocates or the probe; the ones listed under Metadata were re-read by this merge. None were invented.

### Contradictions

- Full sentence versus `launch-prompt.md`: R-D3 states the sentence must NOT go into `launch-prompt.md:36`; R-D7 edits only the "stage nothing" wording there, with no publication token. The old phrase "leaves every change unstaged" occurs nowhere in the merged spec. PASS.
- Full sentence versus check design: R-D1 "ignores the `Plan boundary` line" (the agent) and R-C4/R-C5 (the check validates the line's form) do not conflict: the check validates the file, the full agent does not stop at the line. PASS.
- Relaunch sentence versus check design: R-T1 "level none is skipped before re-arm" agrees with R-C10 (level-none adoption, no re-arm) and section 6. PASS.
- Spelling `full` versus `full-submit`: stated once, in R-C2; other sections use the module spelling `full-submit` or quote prose forms. PASS.
- Every UNVERIFIED mark of the base and the inputs is kept (section 1 list, R-C11 (v), risks), and the stated assumption that no real stage-claim `next-steps.md` was read is at the top and in R-C11 and section 9. PASS.
- ESCALATED 1 (wording tension, not resolved): the verbatim C2 design sentence "only the agent's chain starts the next stage" can be read against R-T1, where the coordinator sends a stage's command into a live session after a person's move. The executor reads the C2 sentence as about automatic progression, but the design step should confirm the wording.
- ESCALATED 2 (gap in C5): R-C13 checks "every ready record that names a stage", but every handoff record carries a stage because `--stage` defaults to `plan` (`cli.py:55`, the INV-005 defect). Recorded as a question in O-6; the plan text of R-C13 was kept unchanged.

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 12 | 12 | 0 | 0 |

Changes NOT being made (X-002/C-003 alternatives, C-005, C-001, C-011) are recorded in section 12 of the merged spec as approaches not adopted.
