# Merged Reviewer Card: design plan TASK-WF-designSpec-20261212-022207 (issue 1078)

Provenance: produced by /sc:adversarial (Mode A, standard depth). Base: Variant B (reviewer 2, opus:qa), with Variant A (reviewer 1, haiku:analyzer) finding F3, the debate remedies, the judge ruling on C-004 and the invariant probe items folded in. Merge date: 2026-12-12T03:05:00Z.

```yaml
# Provenance: produced by /sc:adversarial (Mode A, standard depth)
# Base: Variant B (reviewer 2, opus:qa)
# Merge date: 2026-12-12T03:05:00Z
card:
  merged: true
  verdict: FAIL
  findings:
    # Source: Base (original, modified) - consequence replaced per Change 2 (remedy merged from Variant A F1, Variant B F1, debate C-001, INV-001)
    - id: M1
      grade: blocking
      category: unpassable-check
      claim: "Task 1 changes the end of clause (c) from 'and the time' to 'and the date'. The pin test only learns the new wording in Task 7, yet Tasks 3 and 4 both require test_confirmation_channels.py to pass. Until Task 7 runs, CHANNELS[2] still ends with 'the person's quoted words and the time', so missing_from_contract reports it. That makes test_contract_defines_the_three_channels_the_nothing_else_list_and_the_timing fail, and the '== [TIMING]' assertion in test_the_checker_fails_when_a_required_piece_is_removed fails too. The plan's own task order makes the last criterion of Tasks 3 and 4 impossible to pass (Blocking, Decision: broken plan check)."
      citations:
        - {path: tests/skills/test_confirmation_channels.py, line_start: 28, line_end: 31, quote: "\"the person's quoted words and the time\","}
        - {path: tests/skills/test_confirmation_channels.py, line_start: 95, line_end: 96, quote: "assert missing_from_contract(_contract()) == []"}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 111, line_end: 111, quote: "tests/skills/test_implement_commit_rules.py tests/skills/test_confirmation_channels.py -q` passes."}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 133, line_end: 133, quote: "`uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_confirmation_channels.py -q` passes."}
      consequence: "Move the CHANNELS[2] edit (plan line 170, which changes only its final words from 'the time' to 'the date') from Task 7 into Task 1. Task 1 then has four edits in two files (the 'File:' line and the 'Three edits' count at plan line 32 change), its criterion at plan line 53 adds tests/skills/test_confirmation_channels.py, and Task 7's bullet at plan line 170 is dropped; Task 7's 'Depends on: 1-4' can stay. The clause (c) change that breaks the pin first is at plan line 34 ('the relaying coordinator's name, the person's quoted words and the date.'). Verified (INV-001): with the edit moved, every test in test_confirmation_channels.py passes after Task 1 (missing_from_contract, the '== [TIMING]' check at :162 because contract line 63 is untouched, the relay-line negator scan) and test_worker_contract.py has no pin on 'the time'."
      consumer: "The test criteria of Task 3 and Task 4. The /sc:implement compliance check stops on a failed criterion."
    # Source: Base (original, modified) - consequence replaced per Change 3 (remedy merged from Variant A F2, Variant B F2, debate C-002, INV-004)
    - id: M2
      grade: blocking
      category: contradiction
      claim: "Task 2's fourth edit lets the executor put the settlement paragraph at the end of item 4 (Placement). The same task's criterion requires that git diff shows no change to items 1 and 4. If the executor takes that allowed option, the check fails (Blocking, Decision: a plan choice breaks its own stated check)."
      citations:
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 77, line_end: 77, quote: "place it at the end of item 4 (Placement) instead; the words stay."}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 83, line_end: 83, quote: "`git diff` shows no change to items 1 and 4 of the section."}
      consequence: "Delete the fallback sentence at plan line 77; the paragraph stays after condition (7). Reword the criterion at plan line 83 to 'the numbered items 1 and 4 (*Freeze.* and *Placement.*) keep their existing text', because the plain wording 'items 1 and 4' collides with the contract's own condition labels (1) to (4) (contract lines 355 and 358 are condition bullets in item 3, not item 4). Note that source.md:65 still repeats the fallback ('If the placement after condition (7) reads badly in the final text, move it to the end of item 4'), so the executor must follow the plan, not the source, on this point."
      consumer: "Task 2 acceptance criterion 4."
    # Source: Variant A F3, merged per Change 1 (grade lowered from blocking to medium per debate C-003 and X-001; remedy text from the plan and the A and B rebuttals)
    - id: M3
      grade: medium
      category: contradiction
      claim: "After Task 2 the architecture reference (docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 892 and 899) still says the freeze lifts only with 'the ledger in the matching state' and that every failed check sends the person to their own session, while Task 2 changes both behaviours (the freeze lifts on the run notes alone for 'Ruling relayed', and a failed check no longer always sends the person to their own session) and Task 6 says every other line of the file is unchanged (plan line 158). Graded medium, not blocking: the issue criterion (source.md:164) names WC-3, ledger.md, qa.md and the mirrors, not the architecture reference, and nothing else the plan decides rests on lines 892 and 899."
      citations:
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 63, line_end: 63, quote: "Except for \"Ruling relayed\" below, the ledger must show the matching state **as well**:"}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 158, line_end: 158, quote: "Line 720 and every other line of the file are unchanged."}
        - {path: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, line_start: 892, line_end: 892, quote: "Only the person's explicit hand-back recorded in the coordinator's run notes and the ledger in the matching state."}
        - {path: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, line_start: 899, line_end: 899, quote: "On any failed check the coordinator tells the person which condition failed and sends them to run `/sc:implement` in their own session"}
      consequence: "Extend Task 6 to five in-line edits (lines 719, 725, 888, 892, 899; all stay inside one table cell, so the line count holds). For example, line 892: 'and the ledger in the matching state.' becomes 'and, except for \"Ruling relayed\", the ledger in the matching state.'; line 899: 'and sends them to run' becomes 'and, only when check (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), sends them to run'. Then change Task 6's heading (plan line 146, 'three lines'), 'Three edits' (plan line 148), 'The three lines carry the new wording' (plan line 157) and the criterion at plan line 158 to five lines (every line other than 719, 725, 888, 892 and 899 is unchanged)."
      consumer: "Task 6 reference update; coordinators following Table E to lift a freeze or handle failed checks."
    # Source: Base (original, modified) - consequence modified per Change 7 (baseline clause from INV-014); grade stays medium per the judge ruling on debate C-004
    - id: M4
      grade: medium
      category: missing-requirement
      claim: "Section 6 of the spec, item 1, asks for 'the wider tests/skills/ run' after the two named files. No task runs it: Task 7's last criterion runs only three files. Other tests under tests/skills that pin text in the contract or in the ledger and qa references (test_worker_contract is one; test_implement_* is another group) would only be caught partly."
      citations:
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md, line_start: 153, line_end: 153, quote: "`uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py -q`, then the wider `tests/skills/` run."}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 182, line_end: 182, quote: "`uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py tests/skills/test_implement_severity_static.py -q` passes"}
      consequence: "Add `uv run pytest tests/skills -q` to Task 7's last criterion, with the clause 'no failure that was not already red before Task 1'. The baseline clause is needed because nothing establishes that tests/skills is green at HEAD or after the rebase onto origin/integration (INV-014: a strict xfail at tests/skills/test_implement_commit_rules.py:284-293 and many skip, xfail or network markers). Graded medium, not blocking: the judge ruled that the workflow template makes final whole-plan verification executor-owned ('no separate verify tasks'), and no test outside the three named files pins the edited sentences (both advocates grepped tests/)."
      consumer: "Task 7 final verification (INF-024)."
    # Source: Base (original, modified) - claim corrected per Change 4 (Variant A advocate weakness 3; Variant B rebuttal final position 6)
    - id: M5
      grade: medium
      category: missing-requirement
      claim: "Section 7 of the spec and decision (d) say the PR must list the exact new sentences, state that WC-17, --commit-tasks and the never-counts list are unchanged, state that governed issue-pipeline agents are out of the relay route and that no live run was observed, and use 'Refs', not 'Fixes', for #1078. Plan lines 19 and 24 already carry the unchanged-text and governed-agent/no-live-run statements as edit constraints, but nothing carries the 'Refs #1078' (not 'Fixes') rule or the list of exact new sentences (source.md:23, :160); INF-028 is unmapped. A plain PR step could therefore close #1078 with 'Fixes'."
      citations:
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md, line_start: 23, line_end: 23, quote: "the issue stays `Refs`, not `Fixes`, unless the owner decides otherwise."}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md, line_start: 160, line_end: 160, quote: "The exact new sentences are E2 (Relay limit), the E3 unattended sentence and the \"Ruling relayed\" sub-bullet of E5."}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 24, line_end: 24, quote: "Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed."}
      consequence: "Add a closing note in Task 7 or a line in the plan Constraints (the PR itself is opened by /sc:pr-submit outside /sc:implement) that carries the missing parts, for example: 'The PR body says Refs #1078, not Fixes, and lists the exact new sentences (E2, the E3 unattended sentence, the E5 sub-bullet).'"
      consumer: "The later /sc:pr-submit step. Issues #733, #776 and #794 quote the sentences."
    # Source: Base (original, modified) - claim and consequence strengthened per Change 5 (debate C-006, INV-005, INV-007, INV-008)
    - id: M6
      grade: medium
      category: other
      claim: "Task 7 drops a pin the spec asks for: 'a Ruling halt is never asked' is missing from RELAY_LIMIT. The piece it keeps, 'never counts', already appears in the existing '**What never counts:**' bullet (and at WORKER-CONTRACT.md:318, :393, :410, :422), so it does not pin the Relay limit's own never-counts clause and can never fail. Three things could be removed with every test still green: the stale-owner, other-route and unresolved-ownership exclusions, and E6's new failure sentence (which carries the 'no longer asks the owner to type in its own session' rule). Task 7 criterion 2 says the test fails if the Relay limit is dropped, which is only partly true. Two related weak pins: Task 1's own criterion at plan line 50 ('a grep for `never counts` finds it') is vacuous for the same reason (INV-005), and the RELAY_RECORD pin also matches the E5 sub-bullet (plan line 67, once), so a whole-contract check passes even if the Recording bullet edit is deleted (INV-008)."
      citations:
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md, line_start: 115, line_end: 115, quote: "\"a peer coordinator (WC-18)\", \"a Ruling halt is never asked\", \"never counts\")"}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 171, line_end: 171, quote: "`a peer coordinator (WC-18)`, `never counts`, `A WC-17 plan approval keeps its reply route.`"}
        - {path: src/superclaude/core/WORKER-CONTRACT.md, line_start: 62, line_end: 62, quote: "**What never counts:** another agent's message"}
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md, line_start: 50, line_end: 50, quote: "a grep for `never counts` finds it"}
      consequence: "Pin these three phrases in Task 7 (the spec list is at source.md:115): 'from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts' (in place of the bare 'never counts'), 'a relay alone is never a reason to ask for a second confirmation', and 'a Ruling halt is never asked'. All are absent from the live contract today (INV-007), and the long phrase is an exact substring of the E2 text. Use the same long phrase in Task 1's criterion (plan line 50). Pin the RELAY_RECORD text on the single '**Recording:**' line, as _never_counts_line does (tests/skills/test_confirmation_channels.py:65-70). Removal cases must target one line, because text.replace(piece, \"\") removes every occurrence."
      consumer: "Task 7 criterion 2, Task 1's criterion at plan line 50, and the issue's 'test pins the new rule' clause."
    # Source: invariant-probe.md INV-003, per Change 6 (new finding; challenges a spec decision, REQ-14, not a plan transcription error)
    - id: M7
      grade: medium
      category: other
      claim: "E6 (plan line 71) rewrites the item-3 failure sentence for every failure, not only for the relay path. Item 3 is the check after 'Ruling written' (WORKER-CONTRACT.md:354). Under the new text the person goes to their own session only for conditions (1), (5), (6), (7) or a relay failing clause (c); under E5, conditions (2) to (4) are checked by the recorder, not by item 3. So a person-typed or chat-recorded Ruling line that fails condition (2), (3) or (4) on the 'Ruling written' path now gets 'tell the person, keep the freeze' with no route out. The wording suggested for architecture line 899 in M3 copies the same sentence, and the plan makes it a criterion (plan line 82). The consensus never asked whether E6 should apply only to the relay path."
      citations:
        - {path: src/superclaude/core/WORKER-CONTRACT.md, line_start: 354, line_end: 354, quote: "On any failure it tells the person which condition failed and sends them to run `/sc:implement` in their own session."}
        - {path: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, line_start: 899, line_end: 899, quote: "On any failed check the coordinator tells the person which condition failed and sends them to run `/sc:implement` in their own session"}
      consequence: "Suggested direction (not a decision): scope E6's narrowing to the 'Ruling relayed' path, or add conditions (2) to (4) to the own-session list for 'Ruling written'. This is a design question that the owner or the spec author decides; the line 899 wording in M3 changes with it."
      consumer: "Task 2's E6 edit (plan line 71), the Task 6 line 899 edit and its criterion (plan line 82), and coordinators handling a failed check after 'Ruling written'."
    # Source: Base (original, unchanged) - base F6 renumbered M8 per Change 11 (debate C-007, note)
    - id: M8
      grade: note
      category: missing-requirement
      claim: "REQ-1 and REQ-14 are references to the upstream merged-requirements document, not requirements of this spec; I agree with brief finding F1. INF-011 and INF-025 (the cp/cmp of the mirrors and make sync-dev/verify-sync) are delivered by Tasks 3, 4, 5 and 7 even though the matrix shows them as unmapped."
      citations:
        - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md, line_start: 14, line_end: 14, quote: "This design turns `merged-requirements.md` (the requirements, REQ-1 to REQ-14) into exact edits."}
      consequence: "None for the plan. The parsed-only coverage figure of 0.33 is misleading."
      consumer: "consumer-unknown (coverage metric only)."
    # Source: invariant-probe.md INV-009 and INV-010, per Change 9 (new finding, note)
    - id: M9
      grade: note
      category: other
      claim: "Task 7's new pin tests can pass when the thing they guard is damaged. After Task 2 the string 'Ruling relayed' occurs twice (the E4 introduction at plan line 63 and the E5 sub-bullet) and 'relay record refused:' occurs twice (E5 and E7, plan line 75). A removal case built on text.replace(piece, \"\") removes both copies and passes, but deleting either copy alone leaves the pin satisfied; the E7 paragraph has no pin of its own; and plan line 180's claim that the test fails if 'Ruling relayed' is dropped holds only through the other pieces (dropping the whole E5 sub-bullet is still caught by 'first step of the resume Task' and 'never supplies it'). The new relay-example test (plan line 173) does not require a non-empty assert: the existing test uses `assert chat and dash` (tests/skills/test_confirmation_channels.py:257), so all([]) would pass if the example line vanished. 'T2 inside the quoted words' must be checked on the quoted span, because 'T2' appears three times outside the quote (ledger.md lines 196, 202 and 208 are the three 'T2: Ruling:' lines; only line 208 contains 'relay')."
      citations:
        - {path: tests/skills/test_confirmation_channels.py, line_start: 257, line_end: 257, quote: "assert chat and dash"}
        - {path: .dev/reflect/pre-designspec-20261212022547/adversarial/adversarial/invariant-probe.md, line_start: 17, line_end: 17, quote: "`text.replace(piece, \"\")` removes both copies"}
      consequence: "Note only; no step of the plan breaks. Make the relay-example test assert that the example line is non-empty and check the quoted span, not the whole line. For the repeated phrases, a removal case needs to delete one copy at a time so that each copy is pinned by its own case."
      consumer: "Task 7 pin tests (the FREEZE_RELAY removal cases and the relay-example test)."
    # Source: invariant-probe.md INV-011 and INV-013, per Change 10 (new finding, note)
    - id: M10
      grade: note
      category: other
      claim: "Two latent constraints the plan never states. First, tests/skills/test_implement_severity_static.py:296 (_SITE) and :439-453 require every line in the protocol files that matches halt, E-HALT-QA or the word Ruling to match exactly one _ALLOW prefix. Task 3's new text for ledger line 68 has none of those words and passes; Task 4's new sentence rides on qa line 256, covered by the prefix 'The executor MUST au' (:365); the :339 prefix for the relay example survives. Adding 'Ruling' to ledger line 68 would fail the test. Second, src/superclaude/commands/implement.md has no '## Unattended mode' section at HEAD, so brief-guard cases 1 and 2 (tests/skills/test_worker_contract.py:58-71) allow E5's resume Task without --unattended; if a rebase onto origin/integration (A-002) brings such a section in, E5's 'no --unattended' becomes a brief-guard refusal. A related prior gap: WC-5 (contract :68) says the first body sentence states worker_status and the verdict, while E5's body starts with 'relay record refused:', and architecture reference :901 admits /sc:implement has no worker-contract producer yet."
      citations:
        - {path: .dev/reflect/pre-designspec-20261212022547/adversarial/adversarial/invariant-probe.md, line_start: 19, line_end: 19, quote: "adding \"Ruling\" there would fail the test"}
        - {path: .dev/reflect/pre-designspec-20261212022547/adversarial/adversarial/invariant-probe.md, line_start: 21, line_end: 21, quote: "has no `## Unattended mode` section at HEAD"}
      consequence: "Note only; the plan passes as written. State the constraints in the plan (keep the words halt, E-HALT-QA and Ruling out of new ledger line 68; recheck the E5 'no --unattended' wording if the rebase brings in an Unattended mode section) so that a later edit does not trip them."
      consumer: "Task 3 (ledger edit), Task 4 (qa edit) and the E5 resume Task; tests/skills/test_implement_severity_static.py and tests/skills/test_worker_contract.py."
  finding_counts: {blocking: 2, label_high: 0, medium: 5, note: 3}
  checked: "Every requirement span of the spec (E1-E7, L1-L2, Q1, H1, A1-A3, pin items 1-7, verification items 1-4, section 7, the criteria block) against the plan's tasks. Each 'before' fragment exists verbatim in WORKER-CONTRACT.md:59-65 and :349-362, ledger.md:68/205/208, qa.md:254/256, HOW-WE-WORK.md:114 and the architecture reference at :719/720/725/888, and the two plugin mirrors match their sources by line count. Task 7's RELAY_LIMIT, FREEZE_RELAY and RELAY_RECORD pins and the T2 example match the exact text of Tasks 1-3; the example fits RULING_REGEX; no new line trips the 'coordinator's relay' negator scan; the severity-static prefix 'user confirmed through a relay' survives. The issue criterion is met in substance once the blocking findings (M1, M2) are fixed and the medium findings are handled; architecture reference lines 892 and 899 were checked only after the debate. Not checked: no tests were run by either reviewer; the wider tests/skills run and the Makefile drift checks were not read in full."
  convergence_score: 0.917
  merge_basis: "Base is Variant B (reviewer 2, opus:qa). Variant A F3 (architecture reference) is merged as M3. The remedies of F1 and F2 (debate C-001, C-002) are merged into M1 and M2. M4 to M6 are the base findings F3 to F5, adjusted by the debate (judge ruling on C-004: Medium; F4 claim corrected; F5 strengthened). M7 and M9 and M10 come from the invariant probe (INV-003; INV-009 and INV-010; INV-011 and INV-013). The INV-014 baseline clause is in M4, and INV-005 and INV-008 are in M6. M8 is the base F6, unchanged. The base card's own blind-calibration block and the two reviewers' self-reported confidence fields are not carried over."
  calibration_source:
    - {reviewer_id: 1, persona: analyzer, model: haiku, C: 0.73, per_finding: {F1: 0.90, F2: 0.65, F3: 0.60}, notes: "Calibrator (sonnet class): F2 is blocking only if the executor takes the optional fallback (medium would also be defensible); F3 reads more like documentation drift than a plan that cannot execute; all three blocking citations resolved."}
    - {reviewer_id: 2, persona: qa, model: opus, C: 0.88, per_finding: {F1: 0.95, F2: 0.70, F3: 0.80, F4: 0.78, F5: 0.82, F6: 0.80}, notes: "Calibrator (sonnet class): F2 arguable as blocking (optional fallback); risk surface is the weakest dimension; F3 to F5 citations resolved; WORKER-CONTRACT.md:62 and source.md:14 citations not read by the calibrator."}
    - {merged_card: "The merged card has not itself been re-calibrated. The two calibrations above graded the two original cards, whose finding ids are F1 to F6; they do not apply one-to-one to M1 to M10."}

```
