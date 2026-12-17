<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant B (opus:qa; variant-2-original) -->
<!-- Merge date: 2026-12-14T03:39:55Z -->

# Merged review card

```yaml
reviewer_id: merged
persona: merged (analyzer + qa + invariant probe)
verdict: FAIL
scope_checked: >-
  Union of the two reviewer cards, the debate and the invariant probe. Variant A (analyzer
  lens) read the reviewer brief, the complete 14-task plan and the complete spec snapshot
  including its checkout addendum, and checked the existing implement command and skill,
  the ledger grammar and resume rules, the archive parser and archive instructions, the
  halt instructions, the retry examples, the review-report verifier, the worker contract,
  the command-registration tests and negative cases, the existing implement tests, the
  routing guide, the user guide, the plugin build script and the development sync rules;
  it traced the helper inputs, task dependencies, nested-command registration,
  intermediate acceptance checks and the approval-resume route. Variant B (qa lens) read
  all 316 lines of source.md and all 235 lines of the plan, checked each of the 54
  coverage-matrix rows against the spec span it quotes, walked the spans that Pass 2
  skipped (5, 13-16; 79; 119; 190-196; 217-226; 236-244; 250-275), and re-read the cited
  repository files: sc-implement-protocol/SKILL.md STOP table 31-54, Wave 0 steps 1-9 at
  60-85 and Parallel at 115; refs/qa.md 240-260; refs/ledger.md 1-40 and 155-165;
  refs/managed-workspace.md 30-96; archive_workspace.py regexes 42-70 and _parse_ledger
  at 181; remediate.py HELPER_PATH at 40 and the importlib load at 177-178; stoprule.py
  sha256_text 49, read_text 132, sentinel 1538 and cmd_check 1600; WORKER-CONTRACT.md
  38-49, 341-365 and 484-535; launch.py:86; commands/implement.md headings and
  argument-hint; HOW-WE-WORK.md:368; docs/user-guide/orchestrator-mode.md:12 and :26; and
  the parts of tests/skills/test_worker_contract.py that Task 6 and Task 11 touch. The
  debate ran Round 1 (advocate statements), Round 2 (rebuttals), a forced round on S-003
  and S-004, the scoring matrix and the convergence check (20 of 20 diff points resolved;
  status BLOCKED_BY_INVARIANTS). The Round 2.5 invariant probe (one independent
  fault-finder, six categories, 25 findings: 22 UNADDRESSED, 3 ADDRESSED) was folded in,
  and the orchestrator re-Read the repository text behind its four HIGH items (INV-001,
  INV-008, INV-021, INV-022). Before copying citations, the merge also confirmed that the
  repository files cited by path exist and read test_implement_commit_rules.py:56-66 and
  :245-253 and tests/commands/test_workflow_command.py:204-220 (the probe gave that file
  by bare name). NOT run: no pytest and no git command was run by any reviewer, the
  advocates, the probe or this merge, and no live worker or live check was run; every
  test outcome below is read from the assertions on disk, and the claim that a -k filter
  selects the named test modules rests on standard pytest module-name and test-name
  matching.
findings:
  # Source: Variant B R2-F1 merged with Variant A R1-2 -- Change 1
  - id: M-1
    grade: Blocking
    source_ids:
      - R2-F1
      - R1-2
      - C-001
    claim: >-
      Task 6 adds the UNATTENDED_EXPECT entry for implement with nested ["impact"] but never
      tells the implementer to update EXPECTED_NESTING or the literal pin in
      test_expected_nesting_is_the_spec_nesting. test_nested_lists_match_the_p2_nesting
      compares every non-empty nested list in UNATTENDED_EXPECT with EXPECTED_NESTING, so
      Task 6's own acceptance check (uv run pytest tests/skills/test_worker_contract.py -q
      passes) fails as written.
    consequence: >-
      Blocking, Missing: a required edit is absent from Task 6, and its acceptance check
      cannot pass without it. Task 6 must also add "implement": ["impact"] to
      EXPECTED_NESTING and to the literal dict in test_expected_nesting_is_the_spec_nesting.
      The parametrized nested-call test then covers implement:impact automatically, and the
      generated checks that nested calls receive the unattended flag now include implement
      (Variant A R1-2, test_worker_contract.py:2570). Affected action: Task 6's edit list and
      its test_worker_contract.py acceptance check. Both cards and both advocates agree.
    citations:
      - "tests/skills/test_worker_contract.py:2480"
      - "tests/skills/test_worker_contract.py:2492"
      - "tests/skills/test_worker_contract.py:2493"
      - "tests/skills/test_worker_contract.py:2494"
      - "tests/skills/test_worker_contract.py:2551"
      - "tests/skills/test_worker_contract.py:2552"
      - "tests/skills/test_worker_contract.py:2570"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:114"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:118"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:115"
    tag: grounded
  # Source: Variant A R1-1 (grade) merged with Variant B R2-F3 (fix text), strengthened by INV-008, INV-002, INV-009 -- Change 2
  - id: M-2
    grade: Blocking
    source_ids:
      - R1-1
      - R2-F3
      - INV-008
      - INV-002
      - INV-009
      - C-002
      - X-001
    claim: >-
      The plan's write takes --ledger <f> and derives plan identity and tasks_total from
      the ledger ("never from arguments", plan line 66), but the ledger lists only tasks that
      have records, and write has no plan path or task-count input. A pre-ledger refusal and
      write --plan-only (which must output plan_sha256 and tasks_total with no ledger) cannot
      produce them, and every early exit gets a wrong tasks_total and halted_task: a halt at
      T3 of 14 counts 3, and a header-only ledger after the up-front E-NO-AC stop counts 0.
    consequence: >-
      Blocking, Missing: the data path that gives the contract its plan identity and task
      total is not specified, and the write interface every exit path uses has to change.
      Task 3 and Task 5 must add a plan input that feeds every write call (for example
      --plan <f> plus --tasks-total <n> counted by the protocol's own enumeration, which
      SKILL.md:73 and :87-97 define as checkboxes, numbered items, R-/T- ids or one task for
      an informal file; archive_workspace's _TASK_HEADING matches only "## Task N" or "T.."
      headings and would count 0 for the one-task informal file), and must say whether a
      missing ledger is allowed. They must also say which hash plan_sha256 reports: the
      file-byte hash the ledger pin uses (managed-workspace.md:44) or the re-encoded-text
      hash behind the stoprule spec= value; the two differ for a CRLF plan, and legacy ledgers
      have no PLAN: line. tasks_complete counts tasks whose latest verdict is complete, not
      complete lines. The Task 5 tests assert values, not just keys. Grade raised from
      Medium (R2-F3) to Blocking: both advocates agree after Round 2.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:66"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:81"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:97"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:100"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:128"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:166"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:129"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:130"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:129-133"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:82-86"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:239"
      - "src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:44"
      - "src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:47"
      - "src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:68"
      - "src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:68-70"
      - "src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:79-84"
      - "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:49-50"
      - "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:132-136"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:73"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:87-97"
    tag: grounded
  # Source: Variant B R2-F2 (kept Blocking; Variant A conceded) with INV-006 and the path-and-age part of R2-F4 -- Change 3
  - id: M-3
    grade: Blocking
    source_ids:
      - R2-F2
      - INV-006
      - R2-F4
      - C-003
      - A-003
    claim: >-
      Task 4's acceptance check requires the helper's blocked_question for E-HALT-QA and
      E-NO-RULING to hold the proposed acceptance, the reason and the cost if wrong, but
      those are explanations the executor writes (qa.md:247, :254), not ledger content: the
      blocked and halt lines hold only verdict, ac, evidence, files and the halt reason. The
      plan's write signature has no input for this text (it names --exclude-json as the one
      addition), and Task 7 item (6) passes only the stop code, halt reason, command line and
      the follow-up and unresolved files.
    consequence: >-
      Blocking, Missing: a required input and a required test are absent. Without them an
      implementer either fabricates boilerplate cost-if-wrong text, which can flow into a
      Ruling line a person approves (WORKER-CONTRACT.md:351 copies the reason and
      cost-if-wrong from the confirmed explanation; qa.md:256), or cannot pass the check.
      Task 3 and Task 4 add one executor-supplied question input (for example
      --question-file) and say which parts come from the ledger; Task 7 item (6) passes it.
      The text is data: the helper never parses it for status (A-003, source.md:148) and
      writes it with a safe scalar form and a size rule, because the helper is stdlib only
      and the YAML check is a test-side parse, so a newline or key-like text in the question
      could break the file or add keys (INV-006). The same input carries the index.lock path
      and age (see M-9; WORKER-CONTRACT.md:46). Task 4 adds a test that the three ineligible
      halt reasons no-snapshot, head-moved and no-evidence give a fix-or-resume question
      with no ruling offered (UI-11). Variant A conceded the finding in Round 1 and kept it
      Blocking in Round 2.
    citations:
      - "src/superclaude/skills/sc-implement-protocol/refs/qa.md:247"
      - "src/superclaude/skills/sc-implement-protocol/refs/qa.md:254"
      - "src/superclaude/skills/sc-implement-protocol/refs/qa.md:256"
      - "src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:49"
      - "src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:61"
      - "src/superclaude/core/WORKER-CONTRACT.md:46"
      - "src/superclaude/core/WORKER-CONTRACT.md:351"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:32"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:66"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:70"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:88"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:128"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:83"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:89"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:143"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:148"
    tag: grounded
  # Source: Variant A R1-3 widened by Variant B round 2 response 2, INV-023, INV-010, INV-014, INV-018 -- Change 4
  - id: M-4
    grade: Blocking
    source_ids:
      - R1-3
      - INV-023
      - INV-010
      - INV-014
      - INV-018
      - C-004
      - X-002
    claim: >-
      Per-task acceptance checks that run existing tests fail before the plugin mirror is
      refreshed. test_implement_commit_option.py:136-138 requires the plugin command and
      SKILL.md to be byte-identical to the source copies, Tasks 6 and 7 edit the source files,
      and the copy happens only in the last task, so the -k implement checks of Tasks 7 and 8
      fail; Tasks 9 and 10 fail too (test_implement_saved_prompt_rule.py:91-93 compares
      qa.md, ledger.md and managed-workspace.md with the plugin refs, test_confirmation_channels.py:314-318
      is selected by Task 9's -k filter, and test_workflow_archive.py:1262-1265 by Task 10's).
      The plan also contradicts itself: Constraints say the plugin copies are refreshed only
      in Task 13 (plan line 20), but the copy step is Task 14 (plan line 229).
    consequence: >-
      Blocking, Missing, classified as an execution-order defect and not an owner decision
      (Variant A's Decision label was dropped by both advocates): the mirror-copy step is
      missing from every editing task, and as ordered the skill-editing task cannot pass its
      acceptance check, so execution cannot advance to the task that repairs the mismatch.
      Each editing task copies its own changed files, and the new ref and the new script, to
      plugins/superclaude/ in the same task; the Task 13 versus Task 14 wording is fixed;
      the last task keeps only the parity pin, make sync-dev and the full run. The mirror
      copy list and its diff -r check must name the new ref and script (Task 13's file list
      at plan line 214 and Task 14's copy list at plan line 229 omit them, INV-014), and
      Task 14's diff -r has no exclude, so a __pycache__ under the scripts folder would
      print a line (INV-018; verify-sync excludes it, Makefile:188). The -k selection of
      these test modules rests on standard pytest matching; nothing was run.
    citations:
      - "tests/skills/test_implement_commit_option.py:136"
      - "tests/skills/test_implement_commit_option.py:137"
      - "tests/skills/test_implement_commit_option.py:138"
      - "tests/skills/test_implement_saved_prompt_rule.py:91-93"
      - "tests/skills/test_confirmation_channels.py:314-318"
      - "tests/skills/test_workflow_archive.py:1262-1265"
      - "tests/skills/test_review_severity_rule.py:382-396"
      - "tests/skills/test_implement_severity_static.py:16-19"
      - "Makefile:188"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:20"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:110"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:126"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:136"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:162"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:175"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:214"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:225-229"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:227"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:229"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:232"
    tag: INFERRED
  # Source: Variant A R1-4 with the Round 2 settlement and INV-015, INV-016, INV-017 -- Change 5
  - id: M-5
    grade: Blocking
    source_ids:
      - R1-4
      - INV-015
      - INV-016
      - INV-017
      - C-005
      - X-003
      - A-002
    claim: >-
      Task 11 keeps the resume worker's implement Command: line without --unattended after
      Task 6 makes implement an unattended-capable command (plan lines 185 and 191), but the
      unchanged brief guard (WORKER-CONTRACT.md:16-19) refuses a converted command without
      the flag once both copies carry the new section, and it runs before the worker can
      record the relayed Ruling. The acceptance-and-resume route is therefore unusable as the
      plan writes it.
    consequence: >-
      Blocking, Decision: the plan's own design choice (a flag-free resume line, plan lines
      185 and 191) must be reversed, but this is a plan fix and needs no new owner decision
      on the repair itself (both advocates agree after Round 2; the guard is not weakened).
      How the repaired route runs: the guard passes once the line carries --unattended; the
      worker session records the Ruling (WORKER-CONTRACT.md:351 and :64); the unattended
      command starts and row R (ledger.md:158, before row H) appends the post-ruling
      complete, matching source.md:89; the result is partial ("a task completed under an
      earlier Ruling", plan line 81), which the coordinator reads before admitting (line 335)
      and checks after the Task settles (line 364); "Ruling relayed" already lifts the
      freeze without a ledger match (line 349). Task 11 makes five edits. (1) Line 351: the
      resume Command: line carries --unattended, a new --report-dir and the same
      --plan-review report (without --plan-review the gate gives no-report, plan lines
      49-51; the gate's evidence re-read is the separate problem in M-8); replace the stated
      reason; invert Task 11's acceptance line at plan line 191. (2) A fresh report
      directory per Task: check-dir refuses a directory that holds a contract (plan line
      36), and line 348 says E-RESUME-NEEDED re-runs "as the same command in the same
      worktree", which must say "with a new report directory" as UI-13 does (source.md:93).
      (3) The "Ruling written" resume Tasks (item 3, line 355) need the same flagged command
      line. (4) The --commit-tasks clause at the end of line 351 becomes unreachable because
      --commit-tasks is refused under --unattended (line 43, SKILL.md:75); rewrite it and keep
      the pinned words "never supplies it". (5) Keep the existing pins, and run the file:
      test_confirmation_channels.py:84-97 requires "Ruling relayed" twice, "relay record
      refused:" twice, "first step of the resume Task" and "never supplies it" inside the
      freeze section, and the sentence "An --unattended run never writes a Ruling line
      itself." on line 64; any line in the contract, qa.md or ledger.md that names
      "coordinator's reply" or "coordinator's relay" needs a negator on that same line
      (test_confirmation_channels.py:391-399; plan line 157 puts "coordinator's reply" in the
      new qa.md paragraph). Why no new owner decision: O5 (source.md:217) authorizes
      --unattended on implement briefs, source.md:303 calls for a reconciling edit of line
      351, and the recording step of decision D2 stays in the worker session. The
      coordinator should state the --commit-tasks consequence in the pull request text.
    citations:
      - "src/superclaude/core/WORKER-CONTRACT.md:16"
      - "src/superclaude/core/WORKER-CONTRACT.md:17"
      - "src/superclaude/core/WORKER-CONTRACT.md:19"
      - "src/superclaude/core/WORKER-CONTRACT.md:16-22"
      - "src/superclaude/core/WORKER-CONTRACT.md:43"
      - "src/superclaude/core/WORKER-CONTRACT.md:64"
      - "src/superclaude/core/WORKER-CONTRACT.md:335"
      - "src/superclaude/core/WORKER-CONTRACT.md:348"
      - "src/superclaude/core/WORKER-CONTRACT.md:349-351"
      - "src/superclaude/core/WORKER-CONTRACT.md:351"
      - "src/superclaude/core/WORKER-CONTRACT.md:355"
      - "src/superclaude/core/WORKER-CONTRACT.md:355-365"
      - "src/superclaude/core/WORKER-CONTRACT.md:364"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:75"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:158"
      - "tests/skills/test_confirmation_channels.py:84-97"
      - "tests/skills/test_confirmation_channels.py:161-163"
      - "tests/skills/test_confirmation_channels.py:391-399"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:36"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:49-51"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:81"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:110"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:157"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:185"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:191"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:89"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:93"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:217"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:303"
    tag: grounded
  # Source: Invariant probe INV-021 (orchestrator re-Read tests/skills/test_implement_commit_rules.py:119-120 and src/superclaude/commands/implement.md:7) -- Change 6
  - id: M-6
    grade: Blocking
    source_ids:
      - INV-021
    claim: >-
      Task 6 edits the argument-hint in commands/implement.md, and the plan (lines 110 and
      120) says only that the hint gains the new text. tests/skills/test_implement_commit_rules.py
      asserts that the hint ends with "[--commit-tasks]" (lines 119-120), and implement.md:7
      ends that way today, so appending the new text after [--commit-tasks] fails that test.
    consequence: >-
      Blocking, Missing: the plan omits a placement rule that its own acceptance checks
      depend on. The failure lands in Task 6's acceptance check and in Task 7's -k implement
      check (the failing test sits in module test_implement_commit_rules; the -k selection
      rests on standard pytest matching, nothing was run). Task 6 inserts the new hint text
      before [--commit-tasks], or updates the test with a stated reason.
    citations:
      - "tests/skills/test_implement_commit_rules.py:119-120"
      - "src/superclaude/commands/implement.md:7"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:110"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:120"
    tag: grounded
  # Source: Invariant probe INV-022 (orchestrator re-Read tests/skills/test_implement_severity_static.py:21-27 and :439-453) -- Change 7
  - id: M-7
    grade: Blocking
    source_ids:
      - INV-022
    claim: >-
      test_ac11_every_halt_stop_ruling_site_is_classified scans SKILL.md, ledger.md,
      managed-workspace.md, qa.md and retry.md and requires every line that matches halt,
      E-HALT-QA, E-ARCHIVE-BLOCKED or Ruling to match exactly one _ALLOW entry. The plan adds
      such lines (plan line 128 items 9 and 10, and lines 144, 157 and 170), they match zero
      entries, and no plan task edits _ALLOW, so the test fails for every added line.
    consequence: >-
      Blocking, Missing: a required classification step is absent from the tasks that add
      the lines. Each task that adds such a line adds the matching _ALLOW entry in the same
      task, or the text moves to the new on-demand ref (the scan covers five named files
      only, and moving detail to a new ref escapes the scan only for text that actually
      moves). The failure is in the -k implement checks of Tasks 7 to 10; the -k selection
      rests on standard pytest matching, nothing was run.
    citations:
      - "tests/skills/test_implement_severity_static.py:21-27"
      - "tests/skills/test_implement_severity_static.py:296"
      - "tests/skills/test_implement_severity_static.py:439-453"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:128"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:144"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:157"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:170"
    tag: grounded
  # Source: Invariant probe INV-001 (orchestrator re-Read stoprule.py:1644-1660, :260-285, :1941-1945) -- Change 8
  - id: M-8
    grade: Blocking
    source_ids:
      - INV-001
      - INV-016
    needs_human_decision: true
    claim: >-
      The plan's gate runs stoprule.py check --report R --spec P with no --root (plan line 49).
      With a matching spec hash, cmd_check re-runs claim_issues (stoprule.py:1644-1660), which
      re-reads each cited evidence file from disk (stoprule.py:260-285) against --root, whose
      default is the current directory (stoprule.py:1941-1945). Once a build task edits a
      cited file, the next gate run exits 6, which the helper maps to tampered and then
      failed, and the answer also depends on the helper's working directory.
    consequence: >-
      Blocking, Decision (with a Safety side): the gate does not give the same answer on the
      first run, on a resume and on a finished-plan re-run. That contradicts UI-27 (a
      finished plan re-run gives succeeded) and the repaired resume route of M-5. Two repair
      options exist and the choice is not made here. Option 1: run check without --spec and
      rely on the helper's own spec-hash test (d). Option 2: keep --spec and pass a pinned
      --root. The choice changes the gate that replaces a person's plan approval, so
      needs_human_decision is true and it is flagged for the owner's confirmation.
    citations:
      - "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1644-1660"
      - "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:260-285"
      - "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1941-1945"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:49"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:49-51"
    tag: grounded
  # Source: Variant B R2-F4 as corrected in Round 2 (helper-only token plus path and age through the text input) -- Change 9
  - id: M-9
    grade: Medium
    source_ids:
      - R2-F4
      - C-006
    claim: >-
      Task 4 maps "an index.lock found in the worktree" to blocked with the lock path in
      blocked_question, but that outcome has no STOP code in the STOP table and the plan
      names no --stop token or argument the executor passes for it, so the "one fixture plus
      stop code per row" test has no defined input for this row. The blocked report must
      carry the lock's real path and age (WORKER-CONTRACT.md:46 waits 1, 2, 3 and 4 seconds
      and then reports blocked), and the helper runs no git command and reads only the ledger
      and the named files (plan line 66), so the caller must pass them in.
    consequence: >-
      Medium. Name a stop token that exists only in the helper (for example index-locked,
      already a reason token at SKILL.md:75) and carry the lock path and age through the
      question text input of M-3; add no new E-* code to the STOP table (the completeness
      test allows extra helper codes, plan line 85, and Task 13's pin forbids only new table
      codes, plan line 216). Put the token in Task 4 and Task 7 item (6), keep the
      wait-and-recheck rule, and test it.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:66"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:81"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:85"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:216"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:74"
      - "src/superclaude/core/WORKER-CONTRACT.md:46"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:54"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:75"
    tag: grounded
  # Source: Variant B R2-F5 -- Change 9
  - id: M-10
    grade: Medium
    source_ids:
      - R2-F5
      - C-007
    claim: >-
      The Test plan asks the tests to check the helper's ledger regexes against the
      ledger-grammar-block examples in refs/ledger.md (source.md:256), but Task 3 only checks
      that the patterns are the same objects as archive_workspace.py's (plan line 69). That
      test still passes if the shared patterns drift from the grammar examples. The Round 1
      grep reported that the only use of ledger-grammar-block in tests is
      test_implement_severity_static.py:211-213, which pins the regex text inside ledger.md;
      no test parses the grammar examples with archive_workspace.py's patterns.
    consequence: >-
      Medium. Add a Task 3 acceptance criterion that every example line in the ledger.md
      grammar blocks parses with the helper's patterns. Whether an existing test already does
      this is unverified (see unverified_items); if one does, this shrinks to a Note.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:256"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:69"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:92"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:100"
      - "tests/skills/test_implement_severity_static.py:211-213"
    tag: grounded
  # Source: Debate Round 1 and Round 2 (line budget, allocation) with INV-014 -- Change 9
  - id: M-11
    grade: Medium
    source_ids:
      - "debate Round 1 (Variant B advocate, weakness 5)"
      - "debate Round 2 (Variant A new evidence, Variant B line-budget allocation)"
      - INV-014
      - INV-012
    claim: >-
      test_implement_commit_option.py:18-19 and :129-131 cap SKILL.md at 230 lines
      (SKILL_LINE_CAP = 215 + 15) and it has 221, leaving 9. A normally formatted Task 7
      (heading, ten statements, STOP row) reaches 233 before Task 8's clauses; a compressed
      layout fits at 229 to 230 only as one dense paragraph. Overflow is not proved
      inevitable, so this is a risk and not an observed failure.
    consequence: >-
      Medium. The plan names the allocation before it runs, because plan lines 133 and 147
      fix where the text goes; the cap is not raised. A new on-demand ref
      refs/unattended.md holds the ten Task 7 statements and all of Task 8's clauses, and
      SKILL.md gets four lines (ending at 225 of 230): one load line after SKILL.md:18
      (precedent: SKILL.md:20 loads refs/managed-workspace.md), the E-PLAN-NOT-REVIEWED STOP
      row (it stays in SKILL.md because Task 4's completeness test reads that table), and two
      pointer lines inside the loop block at Q1 (SKILL.md:139-141) and Q6 (SKILL.md:153).
      Wave 0 step 1 and the "No other E-* codes" sentence are edited in place. Tasks 7, 8 and
      13 point their acceptance text at the ref, and Task 14's copy list adds the ref (see
      M-4). Tests that see the new ref (INV-014): test_implement_commit_rules.py:216, :235
      and :241 scan every file in refs/ and require the exact allowed set of /sc:git
      mentions, so the ref must not mention /sc:git or sc:git-protocol;
      test_worker_contract.py:2869-2870 (the write-verb audit over every skills file,
      2825-2887, .py included) needs the same "stage nothing" wording, so the ref carries no
      git write verbs; --commit-tasks may appear in the ref (test_implement_commit_rules.py:63-66
      allows the sc-implement-protocol folder as a prefix, and :245-253 confines the flag to
      the allowed files); test_task_workspace_lifecycle.py:261-269 forbids SKILL.md:NN
      pointers; tests/commands/test_workflow_command.py:204-220 requires equal src and plugin
      file sets, so a src-only new ref fails the tests/commands run even though Task 14's
      pin walks plugin files only. Tests with fixed file lists do not see the ref
      (test_implement_saved_prompt_rule.py:20, test_confirmation_channels.py:315) and no test
      lists the complete set of implement refs. The 24-command count holds (13 + 10 + 1,
      INV-012).
    citations:
      - "tests/skills/test_implement_commit_option.py:18-19"
      - "tests/skills/test_implement_commit_option.py:129-131"
      - "tests/skills/test_implement_commit_rules.py:63-66"
      - "tests/skills/test_implement_commit_rules.py:216"
      - "tests/skills/test_implement_commit_rules.py:235"
      - "tests/skills/test_implement_commit_rules.py:241"
      - "tests/skills/test_implement_commit_rules.py:245-253"
      - "tests/skills/test_worker_contract.py:2825-2887"
      - "tests/skills/test_worker_contract.py:2869-2870"
      - "tests/skills/test_task_workspace_lifecycle.py:261-269"
      - "tests/commands/test_workflow_command.py:204-220"
      - "tests/skills/test_implement_saved_prompt_rule.py:20"
      - "tests/skills/test_confirmation_channels.py:315"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:18"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:20"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:139-141"
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:153"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:133"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:147"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:214"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:229"
    tag: INFERRED
  # Source: Invariant probe INV-013 (not re-Read by the orchestrator) -- Change 9
  - id: M-12
    grade: Medium
    source_ids:
      - INV-013
    claim: >-
      The --plan-only check list (source.md:164; plan line 128 item 5) omits resume rows P and
      H (ledger.md:159-160), the E-PLAN-CHANGED pin, a corrupt ledger and an already-archived
      plan (managed-workspace.md:25). A halted or archived plan therefore gets
      succeeded/ready from the preflight, while a real run gives blocked or failed.
    consequence: >-
      Medium. Task 5's check list covers these four cases, so that a preflight ready means
      the real run would not stop.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:164"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:128"
      - "src/superclaude/skills/sc-implement-protocol/refs/ledger.md:159-160"
      - "src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:25"
    tag: INFERRED
  # Source: Invariant probe INV-004 and INV-005 (not re-Read by the orchestrator) -- Change 9
  - id: M-13
    grade: Medium
    source_ids:
      - INV-004
      - INV-005
    claim: >-
      Two parts of write have no stated home. First, only the helper may write into the report
      directory (source.md:148, UI-30(c)) and --plan-only must create nothing but the contract
      (plan lines 97 and 100), and .dev/implement/ is forbidden, yet no location is named for
      the executor-supplied input files (follow-ups, unresolved, plan-review, exclude, plus
      the question and plan inputs of M-2 and M-3) and no rule says who creates a missing
      report directory. Second, --ledger is mandatory (plan line 66) while _parse_ledger
      raises on a truncated, empty or unparseable ledger (archive_workspace.py:181-208), and
      UI-07 types the counts as ints; the plan names no optional --ledger and no failed
      contract with safe counts for E-LEDGER-CORRUPT (plan line 73).
    consequence: >-
      Medium. Task 3 and Task 4 name where the input files live and who creates a missing
      report directory, and say what write does with an absent, empty or truncated ledger (for
      example an optional --ledger and a failed contract with safe integer counts for
      E-LEDGER-CORRUPT). Each new input from M-2 and M-3 adds another file to place.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:148"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:66"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:73"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:97"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:100"
      - "src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:181-208"
    tag: INFERRED
  # Source: Tier 1 card findings F1, F2, F3 and F4 (t1-card.md) -- Change 9
  - id: M-14
    grade: Medium
    source_ids:
      - "T1 card F1"
      - "T1 card F2"
      - "T1 card F3"
      - "T1 card F4"
    claim: >-
      The plan makes four choices that the issue does not fix; the plan discloses them but
      nobody has confirmed them. (1) Task 2 adds the output keys status and hint and the
      reasons order no-report, unreadable, not-stoprule, over-cap, FAIL, plan-changed,
      verifier-missing, tampered, and maps a PASS report with confirmed above 0 to tampered;
      the issue lists the refusal reasons but fixes no order, no status key and no such
      mapping (source.md:121-127). (2) Task 3 adds an optional --exclude-json flag to write
      that the issue's UI-29 signature lacks (source.md:143), the plan's way to honour WC-4
      (artifacts leave out git-ignored paths, source.md:81) while the helper may run no git
      command. (3) Task 4 maps E-COMMIT-PRECONDITION and E-COMMIT-REFUSED to failed, but the
      UI-08 table (source.md:66-77) is closed over the STOP table plus the new code and lists
      neither row. (4) Task 7 runs the gate "honouring the existing E-MANAGED-REVIEW-FAIL
      check as well" without fixing which check runs first when both would refuse
      (source.md:121).
    consequence: >-
      Medium. Confirm F1 to F3 as accepted plan choices, or turn them into issue-level
      decisions before /sc:implement (file: the plan, Tasks 2, 3 and 4; verifier: the owner
      or the coordinator accepts them in writing). Item (4), the open check order in Task 7,
      is a Note in the T1 card and is carried here as an open point.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:66-77"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:81"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:121"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:121-127"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:143"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/artifacts/reflect-1/t1-card.md:21"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/artifacts/reflect-1/t1-card.md:22"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/artifacts/reflect-1/t1-card.md:23"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/artifacts/reflect-1/t1-card.md:24"
    tag: grounded
  # Source: Variant B R2-F6 -- Change 10
  - id: M-15
    grade: Note
    source_ids:
      - R2-F6
      - C-008
    claim: >-
      Three spec acceptance lines describe model-run behaviour: source.md:183 (source order,
      no batch, and the marker still batches when attended), source.md:177 (no review is
      started) and source.md:179 (E-NO-AC before any start line, as protocol behaviour). The
      plan proves them only by text pins (Tasks 8 and 9) or by helper-level fixtures; the live
      check that the spec says covers model-run behaviour is excluded (T1 card F7), and its
      scenario list does not include UI-17 anyway.
    consequence: >-
      Note. The plan states that these acceptance lines are proved only at text-pin level
      until the coordinator's live check runs. No task changes.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:177"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:179"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:183"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:248"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:275"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:26"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:147"
    tag: grounded
  # Source: Variant B R2-F7 -- Change 10
  - id: M-16
    grade: Note
    source_ids:
      - R2-F7
      - C-009
    claim: >-
      Task 1's parse lists the banned tokens --type, --framework, --safe and --with-tests, but
      not the --type= and --framework= prefix forms that Wave 0 step 1 also bans. Wave 0 still
      runs afterwards, so the real exposure is small.
    consequence: >-
      Note. Add the prefix forms to Task 1's refusal list and its parse table.
    citations:
      - "src/superclaude/skills/sc-implement-protocol/SKILL.md:60"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:34"
    tag: grounded
  # Source: Debate Round 2 (Variant B new item: asking the coordinator versus one contract per report directory) with INV-020 -- Change 10
  - id: M-17
    grade: Note
    source_ids:
      - "debate Round 2 (Variant B assessment table, new item)"
      - INV-020
    claim: >-
      The rule to ask the coordinator and the rule of one contract per report directory meet
      at WORKER-CONTRACT.md:57, which re-runs the command in the same report directory so that
      the second contract replaces the first, while the plan's check-dir and write refuse a
      directory that already holds a contract (plan lines 36 and 66).
    consequence: >-
      Note. The plan says that every implement blocked outcome is reported and never asked,
      under any blocked-gate policy. The probe found the two rules can coexist (INV-020,
      ADDRESSED), so this is a note and not a repair; Variant A had not weighed it by the end
      of Round 2.
    citations:
      - "src/superclaude/core/WORKER-CONTRACT.md:57"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:36"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:66"
    tag: grounded
  # Source: Invariant probe INV-025 (the probe could not run git) -- Change 10
  - id: M-18
    grade: Note
    source_ids:
      - INV-025
    claim: >-
      Task 13's pin that every pre-change line is still present compares against
      origin/master (plan line 216), while the project instructions say pull requests target
      integration and source.md:9 says the checkout trails master. Lines changed on a newer
      base would fail the pin. The probe could not run git, so this is unverified.
    consequence: >-
      Note. Confirm which base the Task 13 pin compares against before the task is built; the
      claim is unverified.
    citations:
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:216"
      - ".dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md:9"
    tag: INFERRED
# Variant B's list, unchanged. In these entries R2-F1 is M-1, R2-F5 is M-10 and R2-F6 is M-15.
matrix_gaps:
  - "source.md:256 Test plan, Completeness: helper ledger regexes checked against the ledger-grammar-block examples (not in the plan; see R2-F5)"
  - "source.md:253 Test plan, gate fixtures: CRLF hashing, sentinel pattern against stoprule.py, no waiver (not in the matrix; the plan covers them in Task 2)"
  - "source.md:254 Test plan, write: halt-examples lines, YAML round-trip, atomic write, overwrite refusal (not in the matrix; the plan covers them in Task 3 and Task 4)"
  - "source.md:257 Test plan: --stop none with a last halt record gives blocked (not in the matrix; covered by Task 4)"
  - "source.md:264 Test plan, attended pin: every pre-change line is still present (not in the matrix; covered by Task 13)"
  - "source.md:267 Test plan: UNATTENDED_EXPECT entry with nested [\"impact\"] (not in the matrix; Task 6 covers it but misses EXPECTED_NESTING, R2-F1)"
  - "source.md:270 Test plan, brief-table row pin (not in the matrix; covered by Task 11)"
  - "source.md:273 Test plan, fixture run in a throwaway repository (not in the matrix; covered by Task 4)"
  - "source.md:275 Test plan, live check (not in the matrix; excluded by the plan's Constraints, see R2-F6)"
  - "source.md:79 freeze sentence, every E-PLAN-NOT-REVIEWED exempt (not a matrix row; covered by Task 11)"
  - "source.md:119 house rule: at most 3 reviews, never a fourth (not a matrix row; covered by Task 11 and Task 12)"
  - "source.md:192-196 Out of Scope bullets (not in the matrix; mirrored in the plan's Constraints at line 24)"
  - "source.md:226 Defaults taken (not in the matrix; each default appears in Task 4, 8, 11 or 2)"
  - "source.md:243 Fix approach step 5: stage only src/plugins/tests/docs and .dev/tasks, never .claude/ (not in the matrix; covered by the Constraints and the Task 14 acceptance check)"
unverified_items:
  - "Variant B: whether an existing test (for example tests/skills/test_workflow_archive.py) already checks archive_workspace.py's regexes against ledger.md's grammar examples. If it does, M-10 shrinks to a Note."
  - "Variant B: whether running the new tests leaves a __pycache__ under src/.../sc-implement-protocol/scripts/ that would make Task 14's diff -r acceptance check print a line. Glob found none at review time, but Glob may skip ignored folders (see M-4, INV-018)."
  - "Variant B: whether any other test outside test_worker_contract.py iterates UNATTENDED_EXPECT or the nesting map. A grep of tests/ for implement plus 'Unattended mode' found only stoprule fixtures; the debate qualified this (A-001): other test files pin the implement command and skill files."
  - "Variant B's card did not read the existing tests/skills/test_implement_*.py files that the -k filters in Tasks 7 to 10 select; M-4, M-6 and M-7 rest on the specific test lines cited in them, not on a full reading of those files."
  - "Variant A: no shell commands, git operations, tests or live workers were run; the test failures reported follow from the planned edits and the assertions read on disk, not from an executed test run."
  - "Variant A: historical commit contents, every historical document linked by the spec, and the future live check assigned to the coordinator were not verified; runtime behaviour remains unverified until implementation and that live check."
  - "Variant B closing note: stoprule.py was not opened beyond the cited definitions and retry.md was not read beyond locating its halt-examples block. M-3 is the call most open to dispute, because it assumes the helper must not invent the cost-if-wrong text."
  - "No test was run by anyone (reviewers, advocates, probe, orchestrator, this merge). The claim that the -k filters select the named test modules (M-4, M-6, M-7) rests on standard pytest module-name and test-name matching."
  - "The probe could not run git, so the origin/master pin of Task 13 (M-18) is unverified."
  - "Probe items that the orchestrator did not re-Read (every item except INV-001, INV-008, INV-021 and INV-022) carry the probe's own reading; M-12 and M-13 rest on it alone."
  - "The probe findings carry no calibration block; only the two reviewer cards were calibrated."
unaddressed_invariants:
  # Carried into M-8
  - id: INV-001
    category: state_variables
    assumption: "The panel gate gives the same answer on every invocation (first run, resume, finished-plan re-run)."
    severity: HIGH
  # Carried into M-2
  - id: INV-008
    category: count_divergence
    assumption: "Repair 2 only needs a plan input for pre-ledger refusals and --plan-only."
    severity: HIGH
  # Carried into M-6
  - id: INV-021
    category: sufficiency_challenge
    assumption: "Task 6's argument-hint edit leaves the commit tests passing."
    severity: HIGH
  # Carried into M-7
  - id: INV-022
    category: sufficiency_challenge
    assumption: "Tasks 7-10 text additions leave -k implement green."
    severity: HIGH
# Probe items not turned into findings. INV-012 is also cited by M-11. INV-020 is not listed here because M-17 cites it.
invariant_probe_residual:
  - id: INV-003
    severity: LOW
    status: UNADDRESSED
    text: "The --plan-review path is not re-pointed when a plan is re-run after archive: the package moves to done/ (managed-workspace.md:25, :82) and Tasks 11 and 12 give the coordinator no rule to re-point the report path."
  - id: INV-007
    severity: LOW
    status: UNADDRESSED
    text: "write can refuse an existing contract or hit an unwritable directory (plan line 66); no executor rule is stated, so the outcome is a silent no-contract failure."
  - id: INV-011
    severity: LOW
    status: UNADDRESSED
    text: "The addendum says eight deferred:P4 entries, three for implement; the actual split is six implement and two post-release (test_worker_contract.py:3314-3354, :3410, :3418; source.md:302). No task breaks because entries key on line text."
  - id: INV-012
    severity: MEDIUM
    status: ADDRESSED
    text: "The count of 24 holds (13 + 10 + 1, test_worker_contract.py:2500-2508; plan line 114) and SKILL.md has 221 lines against a cap of 230; moving detail to a new ref is the agreed repair (see M-11)."
  - id: INV-019
    severity: LOW
    status: UNADDRESSED
    text: "Task 12's text for HOW-WE-WORK.md must be ASCII except Ruling lines (tests/core/test_how_we_work_routing_table.py:330-336), a new bullet not starting with - ** joins the preceding peer or scope group (:1025-1028, :1113-1116), and --commit-tasks must not appear there (test_implement_commit_rules.py:273-281)."
  - id: INV-024
    severity: LOW
    status: UNADDRESSED
    text: "The nesting check needs one physical line in implement.md holding both nested/impact- and --unattended (test_worker_contract.py:2564-2584); the consensus adds the map entry but not this layout rule."
calibrated_confidence: 0.85
calibrated_confidence_note: >-
  The mean of the two reviewer cards' calibration C values: Variant A 0.81 and Variant B
  0.89, giving 0.85. The probe findings (INV items) carry no calibration, so the value
  covers only the findings that come from the two cards; the findings that rest on the
  probe, the debate or the T1 card alone (M-6, M-7, M-8, M-11, M-12, M-13, M-14, M-17,
  M-18) are not covered by it.
```
