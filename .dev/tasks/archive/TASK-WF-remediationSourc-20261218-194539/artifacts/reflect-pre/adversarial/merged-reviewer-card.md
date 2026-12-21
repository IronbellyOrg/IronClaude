<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer 2, qa) -->
<!-- Merge date: 2026-12-18 -->

# Merged reviewer card: plan review for issue 1452 (reflect pre-execution, Tier 2)

- Verdict: FAIL, because 2 Blocking findings (M1 and M2).
- Counts: Blocking 2, Medium 12, Note 10 (24 findings, M1 to M24).
- Plan under review: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md ("plan"); spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md ("spec").
- Merge basis: variant 2 (reviewer 2, qa lens, opus class) is the base, selected in base-selection.md (score 0.8750 against 0.7333 for variant 1). Variant 1 (reviewer 1, analyzer lens, haiku class), the Round 2.5 invariant probe and the Tier 1 card (reflection-card-t1.md) were merged in by the 18 changes of refactor-plan.md; the debate (rounds 1 and 2) agreed on all 15 diff points.
- Grading rule: Blocking only when correcting the text would change a named decision, outcome or acceptance check the plan rests on, or a required step is absent in substance, or following the plan would lose data or act outside scope. A real defect that nothing named rests on is Medium. Wording, form, or a wrong label or line number on a true statement is a Note.
- Field meanings: `basis` is Decision or Missing for Blocking findings and null otherwise. `verified_by_orchestrator` is true only where the sources record that the orchestrator re-read the code (true), read it only in part (partly), or record no such re-read (false); a false value does not mean the claim was found wrong. `unverified_lead` is true for the probe items the limitations statement lists.
- limitations: No reviewer, probe or evaluator ran any command or test; every finding is a read-only trace of the plan, the spec and the code. The probe items INV-001 to INV-004, INV-007 and INV-010 to INV-015 are unverified leads read from code and not re-traced by the orchestrator (INV-003 is only partly confirmed). They are findings M8, M9, M10, M11, M14, M19, M20, M21 and M22 (all marked `unverified_lead: true`), the "what counts toward the cap" part of M4 (INV-007) and the "can break in Phase 1" part of M5 (INV-015).
- Citations not re-read by the merge executor: `~/.claude/skills/sc-implement-protocol/SKILL.md:111` and `:135` (used in M4). The installed copy is outside the read scope of the merge; the repo source copy has the same text at `src/superclaude/skills/sc-implement-protocol/SKILL.md:114` and `:138`, so the line numbers may be off by 3 in the installed copy. `~/.claude/skills/sc-implement-protocol/refs/qa.md:52` and `refs/managed-workspace.md:55` (used in M4) were confirmed only in the repo source copy at the same line numbers. Treat these as unverified.
- Provenance comments sit inside the YAML block as `# <!-- ... -->` lines, because a bare HTML comment is not valid YAML.

```yaml merged-findings
merged-findings:
  # <!-- Source: Variant 1 (analyzer), Finding F1, Blocking Decision, merged per Change #1; label corrected per Change #17 -->
  - id: M1
    grade: Blocking
    basis: Decision
    claim: >-
      Task 1's test and acceptance say a person's reply between two equal marker copies gives two asks (plan lines 31 and 35), but the sweep helpers cannot return two: `_marker_asks` drops a marker that has a later person's reply (src/superclaude/cli/sweep/asks.py:108) and the test helper `_all_asks` returns open asks only (tests/sweep/test_asks.py:1397-1398). Two asks exist only in the decision-ledger reader, which cuts the transcript at each reply (src/superclaude/cli/asks/decision_ingest.py:749-766), and the existing test at tests/sweep/test_asks.py:612-627 already shows the one-ask behavior. This is an inherited specification contradiction (spec lines 11 and 35 carry the same statement), not Drift.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:31"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:35"
      - "src/superclaude/cli/sweep/asks.py:108"
      - "tests/sweep/test_asks.py:1397-1398"
      - "src/superclaude/cli/asks/decision_ingest.py:749-766"
      - "tests/sweep/test_asks.py:612-627"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:11"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:35"
    consequence: >-
      Task 1's test (plan line 31) and acceptance check (plan line 35) change: assert one open ask (the later copy's id) at sweep level, and assert two asks only in tests that call the decision-ledger reader (`_all_asks` in decision_ingest.py). Without this, the implementer must leave the required test failing or change existing reply handling outside the planned merge.
    source: "variant-1 F1"
    verified_by_orchestrator: true
    unverified_lead: false

  # <!-- Source: Variant 1 (analyzer), Finding F2, merged with Variant 2 (reviewer 2), Finding F3 (proposal part), per Change #2; label corrected to Missing per Change #17 -->
  - id: M2
    grade: Blocking
    basis: Missing
    claim: >-
      The spec requires the pull request description to propose a rule for questions settled elsewhere (spec line 7), and the owner ruling says "propose a rule in the PR description" (.dev/issues/1452/worker-debug/rulings.md:12). No plan task or constraint carries it: plan lines 19 to 23 repeat the ban on building such a rule and the seven outside files, and nothing else. The Tier 1 card graded this Medium; the owner ruling makes it a required deliverable.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:7"
      - ".dev/issues/1452/worker-debug/rulings.md:12"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:19"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:21"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:22"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:23"
    consequence: >-
      The plan's Constraints (lines 19 to 23) gain a constraint, or the plan gains a final step, that lists the pull request description duties: the proposed rule for questions settled elsewhere, the seven outside files, and the split notice (M3). Completing Tasks 1 to 5 as written leaves this deliverable missing.
    source: "variant-1 F2; variant-2 F3 (proposal part)"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F3 (split-notice part), with probe INV-008, merged per Change #3 (replace) -->
  - id: M3
    grade: Medium
    basis: null
    claim: >-
      The spec says to say in the pull request description when phase 3 is split off (spec line 41), but the plan's Constraints state the split without that duty (plan line 22). The spec's "phase 3" is the plan's Phase 4 (spec lines 13 and 41; plan lines 22, 65 and 80), so the description must use one numbering. The earlier claim that the seven outside files are missing is withdrawn, because plan line 21 already covers them.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:41"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:13"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:21"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:22"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:65"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:80"
    consequence: >-
      The Constraints bullet at plan line 22 gains the duty to say in the pull request description that Phase 4 was split off, and names the numbering (spec phase 3 is plan Phase 4). It is one item of the duties list added for M2.
    source: "variant-2 F3 (split-notice part); probe INV-008"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F1, regraded from Blocking to Medium, with probe INV-007, merged per Change #4 -->
  - id: M4
    grade: Medium
    basis: null
    claim: >-
      No step measures the diff against the 400 line cap or decides the split. The executor reads the Constraints before each task (~/.claude/skills/sc-implement-protocol/SKILL.md:111, :135), but the per-task review checks one task's diff (refs/qa.md:52) and the final review checks every task's acceptance (refs/managed-workspace.md:55), so nothing adds up a total while Task 5 lands last on the same branch. The spec says "under 400" (spec line 41) and the plan says "if it passes 400" (plan line 22), and neither says what counts (staged `.dev/tasks` files).
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:41"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:9"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:22"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:84"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:91-93"
      - "~/.claude/skills/sc-implement-protocol/SKILL.md:111 (unverified: installed copy not re-read; same text at src/superclaude/skills/sc-implement-protocol/SKILL.md:114)"
      - "~/.claude/skills/sc-implement-protocol/SKILL.md:135 (unverified: installed copy not re-read; same text at src/superclaude/skills/sc-implement-protocol/SKILL.md:138)"
      - "~/.claude/skills/sc-implement-protocol/refs/qa.md:52 (confirmed in the repo copy src/superclaude/skills/sc-implement-protocol/refs/qa.md:52; installed copy not re-read)"
      - "~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:55 (confirmed in the repo copy src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:55; installed copy not re-read)"
    consequence: >-
      Add an acceptance step after Task 4 (before Task 5 is built) that counts the changed lines, drops the optional `check` skip first, and decides whether Task 5 goes to a second pull request. The same step uses one wording for the cap ("under 400" or "passes 400") and states what counts toward it, including whether staged `.dev/tasks` files count. The "what counts" part rests on probe INV-007, an unverified lead.
    source: "variant-2 F1 (regraded Blocking to Medium); probe INV-007"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F2, regraded to Medium, with probe INV-015, merged per Change #5 -->
  - id: M5
    grade: Medium
    basis: null
    claim: >-
      `make test`, `make lint`, `make verify-sync` and the file-list check sit only in Task 5's acceptance (plan line 93), the task the plan expects to split off, while Task 1 runs three test files only (plan line 37) although `detect_asks` feeds `_all_asks` (src/superclaude/cli/asks/decision_ingest.py:766). So tests/asks/test_decision_matching.py, tests/asks/test_decision_rollup.py and tests/asks/test_decision_view.py can break in Phase 1 without a run. The dispatch's regression gate does run the repository's test and lint commands before commit (.dev/issues/1452/launch-prompt.md:24) and `make verify-sync` compares skills, agents and commands only (Makefile:180-238), so the claim that nothing runs the full suite is withdrawn.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:40"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:22"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:37"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:93"
      - "src/superclaude/cli/asks/decision_ingest.py:766"
      - ".dev/issues/1452/launch-prompt.md:24"
      - "Makefile:180-238"
    consequence: >-
      Task 1's run command (plan line 37) adds tests/asks/test_decision_matching.py, tests/asks/test_decision_rollup.py and tests/asks/test_decision_view.py. The file-list check (and the full checks of plan line 93) move to Task 4 or to a final step that runs whether or not Task 5 is split off. The "can break in Phase 1" part rests on probe INV-015, an unverified lead.
    source: "variant-2 F2 (regraded Blocking to Medium); probe INV-015"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F4, kept as Medium, copied with provenance per Change #6 -->
  - id: M6
    grade: Medium
    basis: null
    claim: >-
      Task 4's test "a payload of five equal marker copies relays exactly one message" is the only check of the relay half of spec line 34, and it does not say how the payload is built. `send` relays every pending row (src/superclaude/cli/asks/relay.py:489-513) and `observe` stores one row per ask id (src/superclaude/cli/asks/store.py:174-180), so a hand-made payload with five ids relays five messages and one with a single ask proves nothing about the merge. Only a payload built from a five-copy transcript through `detect_asks` tests the full path.
    evidence:
      - "src/superclaude/cli/asks/relay.py:489-513"
      - "src/superclaude/cli/asks/store.py:174-180"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:73"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:34"
    consequence: >-
      Task 4's test text (plan line 73) names the source of the payload: a sweep run, or `detect_asks` over five copies, then `relay.send`.
    source: "variant-2 F4"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F5, kept as Medium, copied with provenance per Change #7 -->
  - id: M7
    grade: Medium
    basis: null
    claim: >-
      Task 5's acceptance says "the old pending view is still settled by a later reply" (plan line 92), but none of Task 5's three listed tests covers it. The tests cover three ticks giving one event, a reply between copies giving two events, and a different question still being recorded (plan line 88).
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:88"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:92"
    consequence: >-
      Task 5 (plan line 88) gains a fourth test: a tick, a skipped copy, then a person's reply in a later tick writes an answered event for the first ask.
    source: "variant-2 F5"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Invariant probe INV-001 (Round 2.5), added per Change #8 -->
  - id: M8
    grade: Medium
    basis: null
    claim: >-
      The merged ask keeps the earliest copy's id only while that copy stays in the transcript tail window, which is read from the end with a 4 MiB cap (src/superclaude/cli/sweep/probes.py:121-124). When the earliest copy leaves the window, the next scan shows a new `rec:` id (src/superclaude/cli/sweep/asks.py:128), a new store row (src/superclaude/cli/asks/store.py:178-202) and a new relay message; the plan has no test and no documented shortcut for this (unverified lead: the orchestrator did not re-trace it).
    evidence:
      - "src/superclaude/cli/sweep/probes.py:121-124"
      - "src/superclaude/cli/sweep/asks.py:128"
      - "src/superclaude/cli/asks/store.py:178-202"
      - "src/superclaude/cli/asks/decision_ingest.py:348-356"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:29"
    consequence: >-
      Task 1 (plan lines 29 to 37) gains a test for an earliest copy that has left the tail window, or a `shortcut:` comment naming the limit and when to upgrade.
    source: "probe INV-001"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Invariant probe INV-002 (Round 2.5), added per Change #9 -->
  - id: M9
    grade: Medium
    basis: null
    claim: >-
      Task 5 (the forward-reader guard) is not enough for "one decision-ledger row", because two writers exist: `record_scan` writes the earliest copy found in the sweep tail (src/superclaude/cli/asks/decision_ingest.py:331-356), while `ForwardReader` writes the earliest copy it reads from byte 0 on a fresh cursor (src/superclaude/cli/asks/decision_ingest.py:1055-1063). They use different ids, so one question can still get two rows; the plan Goal (plan line 15) is wider than the spec acceptance (spec line 38) and can still fail. Unverified lead: the orchestrator did not re-trace it.
    evidence:
      - "src/superclaude/cli/asks/decision_ingest.py:331-356"
      - "src/superclaude/cli/asks/decision_ingest.py:1055-1063"
      - "src/superclaude/cli/asks/relay.py:171-188"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:15"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:38"
    consequence: >-
      The plan Goal (line 15) is narrowed to the spec's acceptance wording (three ticks of the forward reader give one row), or Task 5 states the two-writer limit as a documented shortcut with a test.
    source: "probe INV-002"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Invariant probe INV-003 (Round 2.5), added per Change #10 -->
  - id: M10
    grade: Medium
    basis: null
    claim: >-
      `_norm_block` collapses indentation (src/superclaude/cli/sweep/asks.py:270-273) while `_KEY_LINE` is anchored at column 0 (src/superclaude/cli/sweep/ask_format.py:47). A failing copy and an indentation-only repaired copy therefore have the same merge key, the earliest (failing) copy survives, and the repair link is lost; the planned "copies that differ only in whitespace merge" test would lock that in. Partly confirmed by the orchestrator (both lines re-read); the parser path was not read through, so the repair loss stays an unverified lead that needs a test.
    evidence:
      - "src/superclaude/cli/sweep/asks.py:270-273"
      - "src/superclaude/cli/sweep/ask_format.py:47"
      - "src/superclaude/cli/sweep/ask_format.py:210-211"
      - "src/superclaude/cli/sweep/asks.py:624-629"
      - "src/superclaude/cli/sweep/asks.py:642-662"
      - "tests/sweep/test_asks.py:1599-1606"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:31"
    consequence: >-
      Task 1's merge key (plan line 29) and its whitespace-only test (plan line 31) change: Task 1 gains a test that an indentation-only repaired copy keeps its `repairs` link, and the whitespace-only merge test must not lock in the loss.
    source: "probe INV-003"
    verified_by_orchestrator: partly
    unverified_lead: true

  # <!-- Source: Invariant probe INV-004 (Round 2.5), added per Change #11 -->
  - id: M11
    grade: Medium
    basis: null
    claim: >-
      The plan defines a strict parse for `expired_rows` but only "drops an ask whose `expired` is true" for `own_project_asks` (plan line 71). With truthiness, or a missing `row_id`, the ask is dropped but not excluded, and its stored row closes as `reply_observed`, which the spec forbids. `_excluded` can also miss a row stored as `transcript:S` when the sweep now reports `orca:D` (src/superclaude/cli/asks/store.py:120-133, src/superclaude/cli/sweep/classify.py:1046-1067 against :1075-1101); this is an unverified lead, the orchestrator did not re-trace it.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:71"
      - "src/superclaude/cli/asks/relay.py:126-136"
      - "src/superclaude/cli/asks/relay.py:171-188"
      - "src/superclaude/cli/asks/store.py:120-133"
      - "src/superclaude/cli/asks/store.py:229-241"
      - "src/superclaude/cli/sweep/classify.py:1046-1067"
      - "src/superclaude/cli/sweep/classify.py:1075-1101"
    consequence: >-
      Task 4 (plan line 71): `own_project_asks` and `expired_rows` use one shared strict `is True` check, and `expired_rows` also adds `transcript:<sid>` parsed from each expired ask id. Task 4's tests gain a case for a row stored as `transcript:S` while the sweep reports `orca:D`.
    source: "probe INV-004"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Invariant probe INV-005 (Round 2.5), confirmed by the orchestrator, added per Change #12 -->
  - id: M12
    grade: Medium
    basis: null
    claim: >-
      `uv run pytest tests/asks -q -k stale` (plan line 78, spec line 36) matches three existing tests (tests/asks/test_decision_matching.py:296, tests/asks/test_decision_matching.py:1191, tests/asks/test_decision_rollup.py:902), so it passes with no new test written. The run command does not prove the new tests exist.
    evidence:
      - "tests/asks/test_decision_matching.py:296"
      - "tests/asks/test_decision_matching.py:1191"
      - "tests/asks/test_decision_rollup.py:902"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:78"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:36"
    consequence: >-
      Task 4's run command and acceptance (plan lines 73 and 78) name the new tests by id instead of relying on `-k stale`.
    source: "probe INV-005"
    verified_by_orchestrator: true
    unverified_lead: false

  # <!-- Source: Invariant probe INV-006 (Round 2.5), added per Change #13 -->
  - id: M13
    grade: Medium
    basis: null
    claim: >-
      The plan lists no test that an empty block never merges and none that two equal selection, dispatch or file asks stay separate, although both are stated rules (plan line 20, spec line 11). Task 1's test list (plan line 31) and its `_first_copies` description (plan line 29) leave the two merge guards untested.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:20"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:29"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:31"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:11"
    consequence: >-
      Task 1's test list (plan line 31) gains two tests: an empty block never merges, and equal selection, dispatch and file asks stay separate.
    source: "probe INV-006"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Invariant probe INV-014 (Round 2.5), added per Change #14 -->
  - id: M14
    grade: Medium
    basis: null
    claim: >-
      Nothing feeds a real sweep over a transcript older than 72 hours into `relay.send`: Task 2 tests `to_json` and Task 4 tests the relay with hand-built payloads. The contract fixture (tests/sweep/test_relay_contract.py:46-97) builds a record 10 minutes old, so it only proves `expired` is false. Unverified lead: the orchestrator did not re-trace it.
    evidence:
      - "tests/sweep/test_relay_contract.py:46-97"
      - "tests/sweep/test_relay_contract.py:254-273"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:47"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:73"
    consequence: >-
      Task 4 (plan line 73) gains one test that runs a real sweep over a transcript whose last activity is older than 72 hours and passes the payload into `relay.send`, so producer and consumer of `expired` are tested together.
    source: "probe INV-014"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F6, carried over as Note per Change #15 -->
  - id: M15
    grade: Note
    basis: null
    claim: >-
      Task 4's acceptance says the expired ask "writes no decision-ledger `asked` event through `record_scan`" (plan line 76), but no listed test calls `record_scan` (plan line 73). The guarantee holds only because `record_scan` reads `relay.own_project_asks` (src/superclaude/cli/asks/decision_ingest.py:331-335), and the listed test checks `own_project_asks` directly.
    evidence:
      - "src/superclaude/cli/asks/decision_ingest.py:331-335"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:73"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:76"
    consequence: >-
      Task 4 either gains a direct `record_scan` test, or its acceptance (plan line 76) is reworded to name `own_project_asks`.
    source: "variant-2 F6"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F8, carried over as Note per Change #15 -->
  - id: M16
    grade: Note
    basis: null
    claim: >-
      Task 2's acceptance points to "the 38 test callers listed in the grounding note" (plan line 52), but the grounding note names only three of them ("among them"). Its run command covers only tests/sweep.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/artifacts/codegraph-grounding.md:31"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:52"
    consequence: >-
      Task 2's acceptance (plan line 52) is reworded to "the test callers of `to_json`"; the test command does not change.
    source: "variant-2 F8"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F7 qualified, carried over as Note per Change #15; base claim replaced per Change #16 with Variant 1 Finding F1 -->
  - id: M17
    grade: Note
    basis: null
    claim: >-
      The coverage table built from the spec misses several spans that carry requirements: spec line 7 (the rule proposal, M2), line 11 (where the helper goes and that an empty key never merges), line 12 (`own_project_asks` drops expired asks, the new `expired_rows`, `_scan` combining both excluded sets), line 13 (the shortcut comment) and line 30 (the coordinator acknowledges the outside files). Lines 12, 13 and 30 are carried by plan lines 71, 86 and 21, but spec line 11 is carried by plan line 29 only in a form that cannot pass at sweep level (M1), so the earlier claim that the plan carries everything except line 7 is replaced. INF-009 and INF-011 are marked unmatched but are carried in substance by plan lines 20, 21 and 29, and INF-001 maps only to Task 1 although its relay half sits in Task 4.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:7"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:11-13"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:30"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:20-21"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:29"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:71"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:86"
    consequence: >-
      Only the coverage figure and the matrix rows change; no task changes beyond the corrections of M1 (Task 1) and M2 (Constraints).
    source: "variant-2 F7 (qualified); variant-1 F1 (replaces base claim)"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Variant 2 (reviewer 2, base), Finding F9, carried over as Note per Change #15 -->
  - id: M18
    grade: Note
    basis: null
    claim: >-
      This is a question about the spec's wording, outside the plan-against-spec check. The owner's ruling says "the question may still be re-asked until answered or settled elsewhere" (.dev/issues/1452/worker-debug/rulings.md:10), while the spec and the plan aim for exactly one relay message per merged question (spec line 34, plan line 15). The two are compatible if "re-asked" means the session asks again, not the relay, and the plan follows the spec.
    evidence:
      - ".dev/issues/1452/worker-debug/rulings.md:10"
      - ".dev/issues/1452/worker-debug/rulings.md:6"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:34"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:15"
    consequence: >-
      None for the plan. At most one sentence in the pull request description (one more item for the duties list of M2).
    source: "variant-2 F9"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Invariant probe INV-010 (Round 2.5), added as Note per Change #15 -->
  - id: M19
    grade: Note
    basis: null
    claim: >-
      `last_activity` means the time of the last complete record, not "idle": machine records such as wake prompts count (src/superclaude/cli/sweep/classify.py:943-946, .dev/issues/1452/worker-debug/troubleshoot/REPORT.md:42), so a session woken every day never expires. Phase 1, not the expiry, stops the repeats in that case. Unverified lead: the orchestrator did not re-trace it.
    evidence:
      - "src/superclaude/cli/sweep/classify.py:943-946"
      - ".dev/issues/1452/worker-debug/troubleshoot/REPORT.md:42"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:12"
    consequence: >-
      The pull request description states the limit (one more item for the duties list of M2). No task changes.
    source: "probe INV-010"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Invariant probe INV-011 (Round 2.5), added as Note per Change #15 -->
  - id: M20
    grade: Note
    basis: null
    claim: >-
      After deploy, rows already in the store (the duplicates A2 to An) are not in the merged scan. A complete scan closes them as `reply_observed`, a misleading "answered" label, and an incomplete scan leaves them pending so `pending_relays` still lists the undelivered ones (src/superclaude/cli/asks/store.py:220-241, :246-256). The plan tests only a fresh store (unverified lead: the orchestrator did not re-trace it).
    evidence:
      - "src/superclaude/cli/asks/store.py:220-241"
      - "src/superclaude/cli/asks/store.py:246-256"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:73"
    consequence: >-
      Task 4 (plan line 73) gains a test over a store that already holds duplicate rows, or the pull request description states the one-time effect after deploy.
    source: "probe INV-011"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Invariant probe INV-012 (Round 2.5), added as Note per Change #15 -->
  - id: M21
    grade: Note
    basis: null
    claim: >-
      The Task 5 guard and `_settle` do not use the same definition of a person's reply: the guard uses `_is_human_reply` (src/superclaude/cli/sweep/asks.py:83-92), while `_settle` moves its boundary only for a reply that is neither a machine record nor a question (src/superclaude/cli/asks/decision_ingest.py:633-661). A question-mark reply or a machine-record reply inside the batch before the copy makes the guard record a second row while the old view stays pending. Unverified lead: the orchestrator did not re-trace it.
    evidence:
      - "src/superclaude/cli/asks/decision_ingest.py:633-661"
      - "src/superclaude/cli/sweep/asks.py:83-92"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:86"
    consequence: >-
      Task 5's documented shortcut comment (plan line 86) also names this case (a question-mark reply or a machine-record reply earlier in the same batch).
    source: "probe INV-012"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Invariant probe INV-013 (Round 2.5), added as Note per Change #15 -->
  - id: M22
    grade: Note
    basis: null
    claim: >-
      Task 1 and Task 5 do not name the same question key: Task 1 says `_norm_block(_strip_marker(...))` (plan line 29) and Task 5 says "the normalised question text" (plan line 86). The `payload_hash` fallback is dead code, because a built view always carries the raw `question` (src/superclaude/cli/asks/decision_ingest.py:818-826), and it would be stricter than the whitespace-collapsing key. Unverified lead: the orchestrator did not re-trace it.
    evidence:
      - "src/superclaude/cli/asks/decision_ingest.py:818-826"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:29"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:86"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md:13"
    consequence: >-
      Task 5 (plan line 86) names the Task 1 key helper as its question key and drops the `payload_hash` fallback. Spec line 13 carries the same fallback wording, so the spec sentence changes with it.
    source: "probe INV-013"
    verified_by_orchestrator: false
    unverified_lead: true

  # <!-- Source: Tier 1 card (reflection-card-t1.md), Finding F3, carried over as Note per Change #15 -->
  - id: M23
    grade: Note
    basis: null
    claim: >-
      Constraints bullet 5 (plan line 23) repeats facts from bullet 1 (plan line 19: the 72 hour rule never settles or closes an ask) and bullet 3 (plan line 21: the seven outside files). It adds no rule of its own.
    evidence:
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:19"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:21"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:23"
    consequence: >-
      Constraints bullet 5 (plan line 23) is deleted or merged into bullets 1 and 3. Wording only; no task changes.
    source: "T1 card F3"
    verified_by_orchestrator: false
    unverified_lead: false

  # <!-- Source: Tier 1 card (reflection-card-t1.md), Finding F4, carried over as Note per Change #15 -->
  - id: M24
    grade: Note
    basis: null
    claim: >-
      The optional skip in `check` changes no exit code. On a complete scan `_scan` already closes expired recorded rows through `store.observe` before `check` lists pending rows (src/superclaude/cli/asks/relay.py:414-437, src/superclaude/cli/asks/store.py:220-241), and on an incomplete scan `check` returns 0 whether or not rows are pending (src/superclaude/cli/asks/relay.py:437-442).
    evidence:
      - "src/superclaude/cli/asks/relay.py:414-437"
      - "src/superclaude/cli/asks/relay.py:437-442"
      - "src/superclaude/cli/asks/store.py:220-241"
      - ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md:71"
    consequence: >-
      Task 4 (plan line 71) may drop the optional `check` skip; the plan already names it as the first cut if the diff is too large.
    source: "T1 card F4"
    verified_by_orchestrator: false
    unverified_lead: false
```
