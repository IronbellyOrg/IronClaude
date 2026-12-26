<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (reviewer 3, refactorer) -->
<!-- Merge date: 2026-12-25 -->

# Merged reviewer verdict: audit of TASK-WF-remediationSourc-20261225-150430

```yaml
# Relative paths start at /home/coder/workspaces/worktrees/IronClaude/issue-1853.
# "artifacts/" means .dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/artifacts/, except artifacts/diff.patch,
# which (like verify-logs/) is in the reflect run folder .dev/reflect/post-TASK-WF-remediationSourc-20261225-150430-20261225205456/.
# "plan" means .dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/TASK-WF-remediationSourc-20261225-150430.md.

# Source: Variant 2, top-level verdict line (layout only) -> verdict, Change #1, Disposition: modified, Decision basis: debate C-002 (80%) and S-001 (60%); Variant 2's advocate withdrew FAIL in Round 1 and Round 2
verdict: PASS (with notes)
# Source: Variant 2, debate-transcript.md point C-002 -> blocking_findings, Change #1, Disposition: modified, Decision basis: C-002 (80%), no blocking finding stands
blocking_findings: 0

per_task_verdicts:
  # T1 to T3 provenance note: Variant 2 adherence_summary (its own audit of T1 to T3): task_units_audited 3, fully_adherent 2,
  # authorized_expansion 0, necessary_deviation 0, drift 1, regression 0.
  # Source: Variant 2, per_task_verdicts.T1 + deviations[0] + findings.F1 -> per_task_verdicts.T1, Change #2, Disposition: merged-from-multiple, Decision basis: X-001, C-001, U-001 (status success 3 of 3; grade Medium 3 of 3; class Drift 2 of 3)
  T1:
    status: success
    deviation_class: drift
    audited_by: variant-2
    class_agreement: "2 of 3"
    readings:
      drift: >-
        Variant 2 advocate (55%) and Variant 3 advocate (60%). Plan line 44, "A swapped row is asserted refused
        wherever its `orca` row is refused.", is the coverage rule, and the original rows are refused at four levels.
        Plan line 46, "each for a bound worker", says where rows must fail before the fix and pass after; it does not
        say to test them only there. Nothing forced the narrowing, and a code comment is not authorization.
      none: >-
        Variant 1 advocate. Plan line 46 asks for these rows "each for a bound worker", which is one level (it reaches
        these rows through line 50). Nothing forced it, nobody authorised an extra, and
        tests/hooks/test_launch_level_guard.py:5081 states it openly, though without a reason.
    explanation: >-
      The required command examples, quoted-message distinction, allowed cases, and failing-before-fix evidence are
      present. However, the replacement-name test runs only at the unapproved worktree level, rather than everywhere
      its original-name rows are refused.
    evidence:
      - tests/hooks/test_launch_level_guard.py:5120
      - tests/hooks/test_launch_level_guard.py:3372
      - tests/hooks/test_launch_level_guard.py:3391
      - >-
        tests/hooks/test_launch_level_guard.py:5081 (comment "One launch level only.")
      - tests/hooks/test_launch_level_guard_worker.py:787
      - >-
        plan line 44: "A swapped row is asserted refused wherever its `orca` row is refused."
      - >-
        plan line 46: "each for a bound worker"
      - >-
        artifacts/retries/T1/notes.md:2 (the implementation-stage review logged the same point as a note)
      - >-
        invariant probe INV-011: the three missing launch-level runs of the second-name escape test cannot differ today
      - >-
        invariant probe INV-007: the second-name row list skips one line-continuation row and has no row-count check
      - >-
        Variant 3 conceded that its own T1 evidence line, tests/hooks/test_launch_level_guard.py:5118, missed the
        one-level run
  # Source: Variant 2, per_task_verdicts.T2 -> per_task_verdicts.T2, Change #3, Disposition: preserved-exact, Decision basis: S-002 / X-003 (70%)
  T2:
    status: success
    deviation_class: none
    audited_by: variant-2
    explanation: >-
      Every eligible blocked dictionary row is generated in bare-name and path forms. The four variable or substitution
      command-word rows are excluded. Refusal assertions require exit 2, empty standard output, and the unchanged
      refusal message. The allowed examples and the existing mixed-name refusal are tested. The supplied diff changes
      neither existing rows nor the refusal message.
    evidence:
      - tests/hooks/test_require_orca_worktree_agent.py:221
      - tests/hooks/test_require_orca_worktree_agent.py:250
      - tests/hooks/test_require_orca_worktree_agent.py:270
  # Source: Variant 2, per_task_verdicts.T3 -> per_task_verdicts.T3, Change #3, Disposition: preserved-exact, Decision basis: S-002 / X-003 (70%)
  T3:
    status: success
    deviation_class: none
    audited_by: variant-2
    explanation: >-
      The named version expectations and fixture now use 7. The stale-version cases include version 6 and require the
      stale explanation and reinstall hint. The supplied diff preserves existing test names and pre-push version
      expectations.
    evidence:
      - tests/skills/test_issue_orca_worktree.py:2340
      - artifacts/t3-fail-first.log:52
  # Source: Variant 1, per_task_verdicts.T4 + checked.acceptance.T4 -> per_task_verdicts.T4, Change #4, Disposition: merged-from-multiple, Decision basis: S-002
  T4:
    status: success
    deviation_class: none
    audited_by: variant-1
    explanation: >-
      Five changed lines; plugin and source changes share the same before and after file hashes (3cd8bd113..cd9c0be3e);
      5081 passed (t4-tests.log:78). The command-checking branch has one sed and four tr calls; the second sed at line
      892 is in the untouched file-edit branch.
    evidence:
      - src/superclaude/hooks/scripts/launch-level-guard.sh:10,584,600,628,645
      - artifacts/t4-tests.log:78
  # Source: Variant 1, per_task_verdicts.T5 + checked.acceptance.T5 -> per_task_verdicts.T5, Change #4, Disposition: merged-from-multiple, Decision basis: C-003, X-002 (70%); Variant 3 conceded its "none" (artifacts/pr-notes.md:52 records the departure)
  T5:
    status: success
    deviation_class: necessary
    audited_by: variant-1
    explanation: >-
      One changed line; copies share hashes 5e559fa13..fe93c34f9; comparison script read (base is the merge base, both
      name forms, supervised and unsupervised sessions, a new timeout counts as newly allowed); compared=2040,
      refused-today-now-allowed=0; refusal text unchanged.
    evidence:
      - src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145
      - artifacts/t5-compare.log:383
      - artifacts/t5-tests-coordinator.log:2,102-103 (5066 passed, exit 0)
  # Source: Variant 1, per_task_verdicts.T6 + checked.acceptance.T6 -> per_task_verdicts.T6, Change #4, Disposition: merged-from-multiple, Decision basis: S-002
  T6:
    status: success
    deviation_class: none
    audited_by: variant-1
    explanation: >-
      One changed line; no other reader of the version in src, plugins or scripts; the old-version-6 case passes; the
      search of plugins/ is recorded at t6-four-files.log:2.
    evidence:
      - src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022,1170
      - artifacts/t6-four-files.log:83,105
  # Source: Variant 3, per_task_verdicts.T7 -> per_task_verdicts.T7, Change #5, Disposition: modified (audited_by added; finding ids in the note renumbered by Change #6), Decision basis: C-004 (87%)
  T7:
    status: success
    deviation_class: none
    audited_by: variant-3
    evidence:
      - >-
        SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:84, 230, 1494, 1496, 1696, 1698, 2021, 2033, 2044;
        branch-protection.md:133; release-pipeline.md:56; freshness-hooks.md:61-64;
        artifacts/pr-notes.md:16, 22, 40, 42, 46
    note: >-
      All ordered edits and notes are present. Findings M-1, M-2, M-3, M-4 and M-6 are accuracy defects in or beside
      them; none breaks an acceptance criterion.

deviations:
  # Source: Variant 3, deviations DEV-1 -> deviations DEV-1, Change #9, Disposition: merged-from-multiple (agreed_by added; Variant 1 deviations[0] agrees), Decision basis: C-006 (81%)
  - id: DEV-1
    hunk: ".dev/troubleshoot/diagnosability-rounds.json:14-16"
    mapped_task: unmapped
    deviation_class: necessary
    agreed_by: [variant-1, variant-3]
    signals_matched:
      - Changes no script, test or document that the plan covers.
      - Written by the debugging step that came before the plan, as its own round counter.
    evidence_reread: >-
      diagnosability-rounds.json:14-16 holds one entry for ironbelly/issue-1853 with value 1;
      diagnosability-tasklist.md:47 names that file as the authoritative counter.
    comment: >-
      I agree with the card. The hunk is not in artifacts/diff.patch, so I checked it in the file itself.
      artifacts/t7-version-hits.md:35 stays true because it speaks only of Tasks 1 to 7.
  # Source: Variant 2, deviations[0] -> deviations DEV-2, Change #2, Disposition: modified (class_agreement added), Decision basis: X-001 (class Drift 2 of 3)
  - id: DEV-2
    hunk: /home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py:5120
    mapped_task: T1
    deviation_class: drift
    class_agreement: "2 of 3"
    signals_matched:
      - Required test coverage was narrowed without demonstrated authorization.
      - Replacement-name rows discard the original rows' launch-level coverage.
    evidence_reread:
      - /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/TASK-WF-remediationSourc-20261225-150430.md:44
      - /home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py:3372
      - /home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py:3391
      - /home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py:5120
  # Source: Variant 1, deviations[1] -> deviations DEV-3, Change #4, Disposition: preserved-exact (keys renamed to the base's), Decision basis: C-003, X-002 (70%)
  - id: DEV-3
    hunk: artifacts/t5-tests.log (process, no source change)
    mapped_task: T5
    deviation_class: necessary
    signals_matched:
      - ran the folder tests/cli instead of the named test file
      - the launch guard refuses a command that holds that file name
    evidence_reread: >-
      artifacts/retries/T5/notes.md:2; the coordinator then ran the exact planned command:
      artifacts/t5-tests-coordinator.log:2,102-103 (5066 passed, exit 0)
  # Source: Variant 1, deviations[2] -> deviations DEV-4, Change #4, Disposition: preserved-exact (keys renamed to the base's), Decision basis: C-003, X-002 (70%)
  - id: DEV-4
    hunk: make sync-dev run during T5 (process; writes only the ignored .claude/ copies)
    mapped_task: T5
    deviation_class: necessary
    signals_matched:
      - ran earlier than task 7 orders
    evidence_reread: >-
      artifacts/t5-tests-folder-form-discarded.log:287,290,360,393 (the only failure was the unsynced hook copies)

findings:
  # Source: Variant 3, findings F1 -> findings M-1, Change #6, Disposition: preserved-exact, Decision basis: U-002 Medium (82%)
  - id: M-1
    grade: Medium
    source: variant-3 F1
    location: ".dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/artifacts/pr-notes.md:32-34"
    what_is_wrong: >-
      The notes name nine failing tests but omit a tenth failure in full run 1:
      test_speed_large_commands[backslash-lines-64KB], the time-limit test of the launch guard
      this change edits (3.792 s against a 3.5 s limit). artifacts/t7-test.log:32-36 records it
      and says it is NOT shown to fail on the base commit. It passed in full run 2 and in two
      later saved runs (t7-test.log:37-43).
    what_changes_if_corrected: >-
      The pull request text would tell its reader about the one failure that touches the edited
      script. Without it the reader believes every observed failure was unrelated.
    calibrated_confidence: 0.85
  # Source: Variant 3, findings F2 -> findings M-2, Change #6, Disposition: preserved-exact, Decision basis: U-003 Medium (87%)
  - id: M-2
    grade: Medium
    source: variant-3 F2
    location: ".dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/artifacts/pr-notes.md:30"
    what_is_wrong: >-
      Calls through `bash -c`, `eval` or `xargs` are listed as "Other spellings" still to be
      handled, with no guard named. That holds for the worktree guard (header lines 40-42) but
      not for the launch guard, which deletes quotes (launch-level-guard.sh:546) and checks every
      word (590-600). The comparison log shows `bash -c "orca-ide worktree create --name x"`
      going from allowed to refused there (t5-compare.log:137-138). The wording comes from the
      plan's Constraints.
    what_changes_if_corrected: >-
      The follow-up would be limited to the worktree guard, so nobody opens work for a
      launch-guard gap that does not exist.
    calibrated_confidence: 0.72
  # Source: Variant 3, findings F3 -> findings M-3, Change #6, Disposition: preserved-exact, Decision basis: U-004 Medium (89%)
  - id: M-3
    grade: Medium
    source: variant-3 F3
    location: "docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:363, 1010, 1512, 1979, 2030, 2045 (also 297, 348, 709)"
    what_is_wrong: >-
      The document now contradicts itself. Line 84 says the defect is "fixed in part" and 1696
      says "fixed for `orca-ide`". Line 363 still says "Not fixed.", 1010 says "not a fixed one",
      1512 (same section as the edited 1494 and 1496) says "The guard is not fixed", 1979 says
      `orca-ide` is not blocked, and 2045, directly under the edited 2044, says the worktree guard
      recognises only `orca worktree create`. The plan did not order these edits, and
      pr-notes.md:32 records the problem, but its "at least near lines" list omits 363, 1010,
      1979, 2030 and 2045.
    what_changes_if_corrected: >-
      A reader entering at any of these lines would no longer conclude that `orca-ide` still
      bypasses the guards. Adding the missing lines to the follow-up would make that later fix
      complete.
    calibrated_confidence: 0.83
  # Source: Variant 3, findings F4 -> findings M-4, Change #6, Disposition: preserved-exact, Decision basis: U-005 Medium, not a deviation (83%)
  - id: M-4
    grade: Medium
    source: variant-3 F4
    location: "docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230"
    what_is_wrong: >-
      Version 7 was written into the column headed "At tag `v6.4.0`" (line 225), in a subsection
      that says it re-counts the rows at that tag (223). The guard was at version 6 in 6.4.0, as
      docs/user-guide/freshness-hooks.md:61-62 says. The plan ordered this edit, so it is not
      drift. The bracketed text softens the error but does not say that the tag held 6.
    what_changes_if_corrected: >-
      The cell would read 6 at the tag and 7 since issue 1853, and the two documents would agree
      about release 6.4.0.
    calibrated_confidence: 0.77
  # Source: Variant 2, findings F1 -> findings M-5, Change #2, Disposition: modified (grade "Blocking (Missing)" regraded Medium), Decision basis: U-001 (82%), all three advocates Medium
  - id: M-5
    grade: Medium
    source: variant-2 F1
    location: /home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py:5120
    what_is_wrong: >-
      The plan requires each replacement-name row to be asserted refused
      wherever its original-name row is refused. The original escape rows
      run across all four launch states, but the new test hardcodes only
      the unapproved worktree state. Coverage is absent for an approved
      worktree session, a full session, and a full-submit session.
    what_changes_if_corrected: >-
      The replacement-name test would check the same launch states as its
      original-name rows. The current passing four-file run cannot establish
      those missing checks. This finding does not claim that the guard
      currently returns a wrong result in those states.
    calibrated_confidence: 0.65
  # Source: Variant 3, findings F5 -> findings M-6, Change #6, Disposition: modified (grade Medium regraded Note), Decision basis: U-006 Note (65%), all three in Round 2; the case only refuses more and artifacts/pr-notes.md:12 records it
  - id: M-6
    grade: Note
    source: variant-3 F5
    location: "docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2021"
    what_is_wrong: >-
      The new text says `orca-ide` commands "are judged like their `orca` forms". One deliberate
      exception exists: a send or ask under `orca-ide` whose quoted message holds the words of an
      `orca` send is refused, while the `orca` form is allowed
      (tests/hooks/test_launch_level_guard_worker.py:787-808). None of the four documents
      mentions it.
    what_changes_if_corrected: >-
      A reader would learn that `orca-ide` is stricter in that case and would not treat the
      refusal as a bug to remove, which the owner's limit forbids.
    calibrated_confidence: 0.65
  # Source: Variant 3, findings F6 -> findings M-7, Change #6, Disposition: preserved-exact, Decision basis: U-007 (73%)
  - id: M-7
    grade: Note
    source: variant-3 F6
    location: ".dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/artifacts/pr-notes.md:12, 34"
    what_is_wrong: >-
      Both evidence paths point to `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/`.
      The package has moved to `.dev/tasks/done/`, and no file exists under the old path.
    what_changes_if_corrected: >-
      The two evidence links in the pull request would open.
    calibrated_confidence: 0.88
  # Source: Variant 3, findings F7 -> findings M-8, Change #6, Disposition: preserved-exact, Decision basis: U-007 (73%)
  - id: M-8
    grade: Note
    source: variant-3 F7
    location: "docs/developer-guide/branch-protection.md:133; docs/developer-guide/release-pipeline.md:56; docs/user-guide/freshness-hooks.md:62-63"
    what_is_wrong: >-
      The text says launch guard version 7 "makes both guards see" `orca-ide`. The number belongs
      to the launch guard only; the worktree guard has no version line, so reading 7 on line 10
      does not prove the installed worktree guard is new. The plan ordered this wording, and
      pr-notes.md:29 lists the missing version line as a follow-up.
    what_changes_if_corrected: >-
      The rollout check R0 would not be read as proof about the second script.
    calibrated_confidence: 0.65
  # Source: Variant 3, findings F8 -> findings M-9, Change #6, Disposition: preserved-exact, Decision basis: U-007 (73%)
  - id: M-9
    grade: Note
    source: variant-3 F8
    location: "tests/hooks/test_launch_level_guard.py:164-178; tests/hooks/test_require_orca_worktree_agent.py:210-218"
    what_is_wrong: >-
      The same pattern and the same name-swapping rule are written twice, and the path
      `/opt/Orca/resources/bin/orca-ide` is a separate literal in each file. A third copy sits in
      the evidence script artifacts/t5-compare.py:39-40 and 107-108. Only the first copy has its
      own test (test_launch_level_guard.py:5084). The worker test file already imports the shared
      helper (test_launch_level_guard_worker.py:20, 30), so the worktree test file could too.
    what_changes_if_corrected: >-
      Adding a third name such as `orca-dev` would need one helper edit, not two. No behaviour changes.
    calibrated_confidence: 0.75
  # Source: Variant 1, findings F1 -> findings M-10, Change #6, Disposition: preserved-exact, Decision basis: U-008 Notes (73%)
  - id: M-10
    grade: Note
    source: variant-1 F1
    location: "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:29-31"
    what_is_wrong: >-
      The header comment still says a command is blocked only when its command word is orca; line 145 now also matches orca-ide.
    what_changes_if_corrected: >-
      Comment text only. The plan limited the edit to line 145, and artifacts/pr-notes.md:29 records this as a follow-up.
    calibrated_confidence: 0.85
  # Source: Variant 1, findings F2 -> findings M-11, Change #6, Disposition: modified (pair-test sentence qualified), Decision basis: U-008 Notes (73%), X-004; Variant 1 partly conceded in Round 2
  - id: M-11
    grade: Note
    source: variant-1 F2
    location: "src/superclaude/hooks/scripts/launch-level-guard.sh:584,628"
    what_is_wrong: >-
      Nothing in the script says why the program name the send check demands stays 'orca' once set. Merging the two names into one pattern would allow the case the owner forbade.
    what_changes_if_corrected: >-
      Add one comment line. The test at tests/hooks/test_launch_level_guard_worker.py:787 already catches that edit.
      Qualified in the debate: that test is not the only safeguard, because the rows at
      test_launch_level_guard_worker.py:750 and 775 also catch a merge of the two names.
    calibrated_confidence: 0.70
  # Source: Variant 1, findings F3 -> findings M-12, Change #6, Disposition: preserved-exact, Decision basis: U-008 Notes (73%)
  - id: M-12
    grade: Note
    source: variant-1 F3
    location: "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145,234"
    what_is_wrong: >-
      `orca-ide status() orca-ide worktree create --name x` is still allowed although the orca form is refused. It was allowed before, so the owner's limit holds.
    what_changes_if_corrected: >-
      Nothing in this work: the plan's Constraints name this gap on purpose, and bash rejects that shape as a syntax error.
    calibrated_confidence: 0.77
  # Source: Variant 1, findings F4 -> findings M-13, Change #6, Disposition: preserved-exact, Decision basis: U-008 Notes (73%)
  - id: M-13
    grade: Note
    source: variant-1 F4
    location: "artifacts/t5-tests.log:138"
    what_is_wrong: >-
      The log that task 5 names holds the folder run with no command line; the planned command's output is in t5-tests-coordinator.log.
    what_changes_if_corrected: >-
      Only the evidence citation; no result changes.
    calibrated_confidence: 0.75

withdrawn:
  # Source: Variant 3, findings F9 -> withdrawn, Change #6, Disposition: modified (moved out of findings), Decision basis: X-004 (82%); Variant 3 withdrew F9
  - source: variant-3 F9
    grade_before_withdrawal: Note
    location: "tests/hooks/test_launch_level_guard_worker.py:787-808"
    what_is_wrong: >-
      This test repeats two rows already asserted with the same helpers: the refused form at line
      750 and the allowed form at 775. The plan asks for a test that states the pair, so keeping
      it is defensible.
    what_changes_if_corrected: >-
      Two duplicate script runs would go; coverage stays the same.
    reason: >-
      Withdrawn: plan line 73 requires the test.
    calibrated_confidence: 0.72

hard_limit:
  # Source: Variant 1, checked.launch_guard_hard_limit + invariant-probe.md INV-010 -> hard_limit.conclusion, Change #7, Disposition: merged-from-multiple, Decision basis: C-005 (88%); A-002 QUALIFY (3 of 3)
  conclusion: holds for the decision logic at all four launch levels
  # Source: Variant 1, checked.launch_guard_hard_limit -> hard_limit.launch_guard_hard_limit, Change #7, Disposition: preserved-exact
  launch_guard_hard_limit: >-
    Before, an orca-ide word matched no branch. Now it enters the orca branch (line 600), which only adds refusal classes
    or sets the "send seen" flag; no class is ever removed. A command that set the flag before holds an orca send or ask,
    so line 628 sets the name to orca and line 645 builds the same pattern as before. A send or ask seen only under
    orca-ide was not checked before, so the check can only add a refusal. The group number read at line 650 is unchanged.
  # Source: Variant 1, checked.launch_guard_time_limit -> hard_limit.launch_guard_time_limit, Change #7, Disposition: preserved-exact
  launch_guard_time_limit: >-
    A hook that runs too long would let the command through. An orca-ide word runs the same code as an orca word, and
    fewer fit under 65,536 bytes (about 7,200, against 12,000 tested at test_launch_level_guard_worker.py:95 with a
    3 second limit).
  # Source: Variant 1, checked.worktree_guard_hard_limit -> hard_limit.worktree_guard_hard_limit, Change #7, Disposition: preserved-exact
  worktree_guard_hard_limit: >-
    Line 145 starts collecting for orca-ide only when no collection is pending, and every later orca or $ command word
    resets exactly as before, so every earlier refusal is still reached. The extra collections can only refuse.
  qualifications:
    # Source: debate-transcript.md A-002 and invariant-probe.md INV-010 -> hard_limit.qualifications, Change #7, Disposition: merged-from-multiple, Decision basis: A-002 QUALIFY (3 of 3)
    - >-
      The compare run covered one launch level for a bound worker plus a session with no record; the other levels rest
      on code reading.
    # Source: invariant-probe.md INV-006 -> hard_limit.qualifications, Change #7, Disposition: preserved-exact
    - >-
      1360 of the 2040 compare runs can test the limit.
    # Source: invariant-probe.md INV-003 and INV-004 -> hard_limit.qualifications, Change #7, Disposition: merged-from-multiple
    - >-
      The time condition is open.
  figures:
    # Source: Variant 1, checked.launch_guard_time_limit -> hard_limit.figures.size_cutoff, Change #7, Disposition: preserved-exact
    size_cutoff: "65,536 bytes"
    # Source: Variant 1, checked.launch_guard_time_limit; invariant-probe.md INV-003 -> hard_limit.figures.words_that_fit, Change #7, Disposition: merged-from-multiple
    words_that_fit: "about 7,200 (Variant 1); about 7,279 (fault-finder)"
    # Source: Variant 1, checked.launch_guard_time_limit -> hard_limit.figures.tested, Change #7, Disposition: preserved-exact
    tested: "12,000 at tests/hooks/test_launch_level_guard_worker.py:95 with a 3 second limit"
    # Source: Variant 1, inferred_claims; invariant-probe.md INV-003 -> hard_limit.figures.orca_ide_repeats_timed, Change #7, Disposition: merged-from-multiple
    orca_ide_repeats_timed: "3,000"
    # Source: invariant-probe.md INV-003 -> hard_limit.figures.live_limits, Change #7, Disposition: preserved-exact
    live_limits: "5 s and 3 s"
    # Source: invariant-probe.md INV-004 -> hard_limit.figures.compare_limit, Change #7, Disposition: preserved-exact
    compare_limit: "10 s"

# Short names used below: LG = src/superclaude/hooks/scripts/launch-level-guard.sh, WG = src/superclaude/hooks/scripts/require-orca-worktree-agent.sh,
# TG = tests/hooks/test_launch_level_guard.py, TW = tests/hooks/test_launch_level_guard_worker.py, CMP = artifacts/t5-compare.py
invariant_warnings:
  # Source: invariant-probe.md INV-003 -> invariant_warnings, Change #8, Disposition: preserved-exact, Decision basis: Round 2.5 gate, warning only
  - id: INV-003
    category: guard_conditions
    status: UNADDRESSED
    severity: MEDIUM
    assumption: >-
      The guard always finishes inside its time limit and returns its decision; the consensus point on the hard limit
      never states this precondition
    evidence: >-
      Limits 5 s and 3 s (`src/superclaude/hooks/hooks.json:151`, `:111`); a hook killed at timeout lets the call go
      ahead (`docs/designs/sc-issue-launch-level-hook.md:219`); about 7,279 `orca-ide` words fit under the 65,536-byte
      cutoff (LG:537) and only 3,000 were timed (TW:100, 109)
  # Source: invariant-probe.md INV-004 -> invariant_warnings, Change #8, Disposition: preserved-exact, Decision basis: Round 2.5 gate, warning only
  - id: INV-004
    category: guard_conditions
    status: UNADDRESSED
    severity: MEDIUM
    assumption: >-
      Exit code 2 in the compare run means the live hook would also have refused
    evidence: >-
      CMP:125 and CMP:140 allow 10 s; the live limits are 5 s and 3 s; the log records no durations
  # Source: invariant-probe.md INV-009 -> invariant_warnings, Change #8, Disposition: preserved-exact, Decision basis: Round 2.5 gate, warning only
  - id: INV-009
    category: interaction_effects
    status: UNADDRESSED
    severity: MEDIUM
    assumption: >-
      The missed speed test is only a gap in the pull request notes, unrelated to the hard limit
    evidence: >-
      The two meet at the time limit (INV-003); the miss was 3.792 s against 3.5 s, under 5 s, passed in three later
      runs, and its input holds no Orca word (TG:1319), so this change is an unlikely cause (`t7-test.log:33-43`)
  # Source: invariant-probe.md INV-006 -> invariant_warnings, Change #8, Disposition: preserved-exact, Decision basis: Round 2.5 gate, warning only
  - id: INV-006
    category: count_divergence
    status: UNADDRESSED
    severity: LOW
    assumption: >-
      2040 runs over 680 commands is the size of the evidence for the hard limit
    evidence: >-
      The 680 runs with no session record exit 0 before the scan (LG:181-186, 509), so 1360 runs can test the limit;
      some of the 680 strings are row labels (CMP:49-59)
  # Source: invariant-probe.md INV-007 -> invariant_warnings, Change #8, Disposition: preserved-exact, Decision basis: Round 2.5 gate, warning only
  - id: INV-007
    category: collection_boundaries
    status: UNADDRESSED
    severity: LOW
    assumption: >-
      The de-duplicated row list keeps every refused `orca` row and cannot shrink silently
    evidence: >-
      TG:5113 filter skips the line-continuation row (TG:1857, 4618; still refused through LG:543-544, 965);
      TG:5118 has no row-count check

# Source: Variant 2, verification_review -> verification_review, Change #3, Disposition: modified (paths made relative; fail-first and passing counts also listed as fields)
verification_review:
  explanation: >-
    Read all three failing-before-fix logs. Their summaries report 217,
    52, and 11 failures respectively. The listed failures are consistent
    with previously unseen program names and old version expectations.
    The quoted-message test explicitly allows the orca form and refuses
    the orca-ide form. No prohibited unpinned worktree example was added
    to the reviewed tests. The supplied verification records report
    5271 passing tests, successful lint, and successful copy synchronization.
  # Source: Variant 2, verification_review.explanation -> verification_review.fail_first_failures, Change #3, Disposition: preserved-exact
  fail_first_failures: {T1: 217, T2: 52, T3: 11}
  # Source: Variant 2, verification_review.explanation -> verification_review.passing_tests, Change #3, Disposition: preserved-exact
  passing_tests: 5271
  evidence:
    - artifacts/t1-fail-first.log:946
    - artifacts/t2-fail-first.log:271
    - artifacts/t3-fail-first.log:57
    - tests/hooks/test_launch_level_guard_worker.py:787
    - verify-logs/invocations.yaml:8
    - verify-logs/invocations.yaml:16
    - verify-logs/invocations.yaml:24

checks_with_no_defect:
  # Source: Variant 3, checks_with_no_defect[0] -> checks_with_no_defect, Change #6, Disposition: modified (F5 renumbered to M-6)
  - >-
    New program names: apart from M-6, the four documents claim only `orca-ide` as newly seen, and the edited reference
    rows say `orca-dev` and `orca.cmd` stay unseen. This matches the exact-name tests at launch-level-guard.sh:600 and
    require-orca-worktree-agent.sh:145.
  # Source: Variant 3, checks_with_no_defect[1] -> checks_with_no_defect, base content, Disposition: preserved-exact
  - >-
    Hardening verdict: none of the edited document text claims it changed; pr-notes.md:22 states blocked, the reason and
    that no waiver exists.
  # Source: Variant 3, checks_with_no_defect[2] -> checks_with_no_defect, base content, Disposition: preserved-exact
  - >-
    Pull request notes: the owner's sentence (line 40) matches source.md:131, the coordinator's reading is labelled as
    such, and the reinstall command is exact.
  # Source: Variant 3, checks_with_no_defect[3] -> checks_with_no_defect, base content, Disposition: preserved-exact
  - >-
    Pre-push hook: every edited sentence still gives it version 6.
  # Source: Variant 3, checks_with_no_defect[4] -> checks_with_no_defect, base content, Disposition: preserved-exact, Decision basis: qualified by INV-006 (1360 runs can test the limit)
  - >-
    Comparison figures in pr-notes.md:12 (680 commands, 2040 runs, 378 changed, 0 newly allowed) match t5-compare.log:1
    and 383.
  # Source: Variant 3, checks_with_no_defect[5] -> checks_with_no_defect, base content, Disposition: preserved-exact
  - >-
    Hunk mapping: every hunk in diff.patch maps to a task; the only unmapped change is DEV-1.
  # Source: Variant 3, checks_with_no_defect[6] -> checks_with_no_defect, base content, Disposition: preserved-exact, Decision basis: C-005 (88%), time condition open (INV-003, INV-004)
  - >-
    Hard limit, by reading: LL_PN becomes `orca` whenever a send or ask word under `orca` is seen, which restores the old
    pattern. When only `orca-ide` words are seen, the old script skipped the check, so the new check can only add a
    refusal. In the worktree guard the new clause cannot reset a pending `orca` collection.

not_audited_by:
  # Source: Variant 1, result line and "outside my slice" entries -> not_audited_by.variant-1, Change #5, Disposition: modified, Decision basis: S-002 / X-003; Variant 1 conceded those grades carry no weight
  variant-1: [T1, T2, T3, T7]
  # Source: Variant 2, per_task_verdicts.T4 to T7 explanations -> not_audited_by.variant-2, Change #5, Disposition: modified ("partial" replaced by not audited), Decision basis: X-003 (70%)
  variant-2: [T4, T5, T6, T7]
  # Source: Variant 3, debate Round 2 concession -> not_audited_by.variant-3, Change #5, Disposition: modified, Decision basis: S-002; Variant 3 conceded its T1 to T6 verdicts were spot checks
  variant-3: [T1, T2, T3, T4, T5, T6]

grounding_gaps:
  # Source: Variant 3, grounding_gaps[0] -> grounding_gaps, base content, Disposition: preserved-exact, Decision basis: A-001 QUALIFY
  - >-
    I ran nothing. Test, lint and comparison results are taken from the saved logs.
  # Source: Variant 3, grounding_gaps[1] -> grounding_gaps, base content, Disposition: preserved-exact
  - >-
    The two raw `make test` logs are kept outside git; I read only the record in artifacts/t7-test.log.
  # Source: Variant 3, grounding_gaps[2] -> grounding_gaps, base content, Disposition: preserved-exact
  - >-
    I did not compare the plugin copies byte for byte; the diff shows the same hunks and the same blob ids (cd9c0be3e and
    fe93c34f9) for source and plugin.
  # Source: Variant 3, grounding_gaps[3] -> grounding_gaps, base content, Disposition: preserved-exact
  - >-
    Watch point 4: I read the sed call at launch-level-guard.sh:546 and the tr calls at 548, 551 and 552. I did not read
    line 892.
  # Source: Variant 1, grounding_gaps[0] -> grounding_gaps, Change #9, Disposition: preserved-exact, Decision basis: C-006 (81%); A-001, A-003 QUALIFY
  - >-
    I ran nothing: the byte-identical copies rest on the file hashes in the diff, and test and comparison results rest on
    the saved logs.
  # Source: Variant 1, grounding_gaps[1] -> grounding_gaps, Change #9, Disposition: preserved-exact
  - >-
    The installed guard copies under the home folder were not exercised; the reachability sweep reports them as not
    provable for shell scripts.
  # Source: Variant 2, grounding_gaps[0] -> grounding_gaps, Change #9, Disposition: preserved-exact
  - >-
    Commands were not rerun, as required by the brief. Historical execution and task ordering were assessed from the
    supplied logs and saved task diffs, not independently reconstructed.
  # Source: Variant 2, grounding_gaps[1] -> grounding_gaps, Change #9, Disposition: preserved-exact (about Variant 2's own slice; see not_audited_by)
  - >-
    Implementation and documentation tasks T4 through T7 were not independently audited because the assigned coverage is
    T1 through T3 and verification.

inferred_claims:
  # Source: Variant 3, inferred_claims[0] -> inferred_claims, base content, Disposition: preserved-exact
  - >-
    [INFERRED] The one speed-test miss was machine load, not a slowdown from this change. The added work per command is
    very small and later runs passed, but t7-test.log gives no per-case base timing that proves it.
  # Source: Variant 3, inferred_claims[1] -> inferred_claims, base content, Disposition: preserved-exact
  - >-
    [INFERRED] `eval` and `xargs` forms under `orca-ide` are now refused by the launch guard, by reading its word scan.
    Only the `bash -c` form appears in the comparison log.
  # Source: Variant 1, inferred_claims[0] -> inferred_claims, Change #9, Disposition: preserved-exact
  - >-
    [INFERRED] t4-tests.log covers the four test files task 4 names; I saw its pass total, not a command line.
  # Source: Variant 1, inferred_claims[1] -> inferred_claims, Change #9, Disposition: preserved-exact, Decision basis: U-009; open as INV-003
  - >-
    [INFERRED] The time-limit argument comes from reading the code; I saw no run with about 7,200 orca-ide words (3,000
    were tested).

# Source: debate-transcript.md, Convergence Assessment -> debate, Change #10, Disposition: preserved-exact
debate:
  convergence_score: 0.96
  points_resolved: "23 of 24"
  status: CONVERGED
  unresolved:
    - point: X-001
      detail: >-
        On the deviation class only: Drift (2 advocates, at 55% and 60%) against none (1 advocate). The grade (Medium)
        and the task status (success) are agreed.

calibration:
  # Source: Variant 1, calibration block -> calibration.variant-1, Change #10, Disposition: preserved-exact
  variant-1: {calibrated_confidence: 0.80, self_confidence: 0.9}
  # Source: Variant 2, calibration block -> calibration.variant-2, Change #10, Disposition: preserved-exact
  variant-2: {calibrated_confidence: 0.76, self_confidence: 0.91}
  # Source: Variant 3, calibration block -> calibration.variant-3, Change #10, Disposition: preserved-exact
  variant-3: {calibrated_confidence: 0.83, self_confidence: 0.87}
```
