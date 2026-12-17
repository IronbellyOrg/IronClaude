persona: refactorer
model_class: opus
model: opus
reviewer: 3
verdict: FAIL
findings:
  - id: R3-1
    grade: Blocking
    severity_label: HIGH
    claim: >
      Blocking (Decision), the broken plan check. Task 7's required mutation "asks while pinned"
      replaces `asks nothing until it is fixed` with `asks anyway` and expects `_pm_problems`
      to return something. That phrase is in none of the `_PM_PHRASES` lists Task 6 defines,
      and the `cleanup` list does not have it either. The mutated block still holds every
      listed phrase, including `not pinned in Orca` and `it never unpins and never works
      around the check`, and the ordering check is unaffected. So `_pm_problems` returns an
      empty list, and that parametrized case of `test_post_merge_mutations_fail` fails.
      Affected actions: Task 7's acceptance check ("passes in full") and spec item 4a ("A
      mutation that asks the delete question while the worktree is pinned ... must fail").
      An implementer who follows the plan's exact phrase list cannot satisfy both.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:111
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:129
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:39
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:90
    consequence_if_uncorrected: >
      Task 7 fails its own acceptance check. Or the implementer quietly changes the phrase
      list that the plan says must be "copied from Task 1", and the spec's 4a guarantee
      depends on a change nobody reviewed.
    recommendation: >
      Add `tells the person and asks nothing until it is fixed` to the `cleanup` phrases in
      Task 6, so that the deletion test also covers it.
  - id: R3-2
    grade: Medium
    severity_label: MEDIUM
    claim: >
      The plan leaves a second statement of the old rule in the same guide. The routing row
      for `/sc:worktrees` (line 304 of the guide and of its mirror) ends "For a person, never
      a worker." Task 4 changes only the Lessons bullet at line 365. After the plan, the
      guide therefore says both "for a person" and "the coordinator may, after the person's
      yes". The plan's Goal says the guide and the user guide "say the same". The plan also
      reaches past the spec to fix the user guide (Task 5) but misses this nearer copy. No
      test pins that sentence (a grep of tests/ found nothing), so changing it is safe.
    evidence:
      - src/superclaude/core/HOW-WE-WORK.md:304
      - src/superclaude/core/HOW-WE-WORK.md:365
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:15
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:82
    consequence_if_uncorrected: >
      The routing guide contradicts itself about who may run `/sc:worktrees`. The routing row
      is the line that /sc:recommend and readers see first.
    recommendation: >
      In Task 4, also replace "For a person, never a worker." in the `/sc:worktrees` row, in
      both files, with a short form such as "For a person, or the coordinator after the
      person's yes; never a worker." Then rerun tests/core and tests/recommend [INFERRED: the
      routing-table tests have no word cap on this row; not verified].
  - id: R3-3
    grade: Medium
    severity_label: MEDIUM
    claim: >
      Task 3 says "Make these five edits and nothing else". That leaves two places in the
      command file that still assume a person typed the arguments: "What it runs" ("passing
      the person's arguments unchanged and adding nothing") and the first Will line ("with
      the arguments the person typed"). When the coordinator runs `retire <worktree>
      --apply`, the person did not type those arguments.
    evidence:
      - src/superclaude/commands/worktrees.md:49
      - src/superclaude/commands/worktrees.md:74
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:65
      - tests/commands/test_worktrees_command.py:107
    consequence_if_uncorrected: >
      The command file runs in the coordinator's session and tells it to pass "the person's
      arguments". That is ambiguous at exactly the step that removes a worktree.
    recommendation: >
      Add a sixth edit: change "the person's arguments" to "the arguments typed (by the
      person, or by the coordinator after the person's yes)". Keep the pinned "adding
      nothing". The file then has 92 lines, under the 110-line cap.
  - id: R3-4
    grade: Medium
    severity_label: MEDIUM
    claim: >
      Task 4 only partly meets the spec's guide requirement. The spec says to edit line 365
      "to say the coordinator may ask the person to run or confirm these steps". The same
      bullet also says the owner "runs `/sc:closeout`", and the new contract lets the
      coordinator run it after the person's yes. The plan's added words attach only to the
      `/sc:worktrees` clause. The 7 added words also bring the section to 499 of its 500-word
      cap (my own count of the section is 491 now, the plan says 492; both fit), so the
      closeout route cannot be added later without rewording. This confirms T1 finding F-5
      and extends it.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:79
      - src/superclaude/core/HOW-WE-WORK.md:365
      - tests/core/test_how_we_work_worktree_policy.py:211
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:82
    consequence_if_uncorrected: >
      The guide gives the closeout step only to the owner, while the contract gives the
      coordinator a confirmed route. Any later edit of the section hits the word cap.
    recommendation: >
      Rephrase so that one short clause covers both steps (for example, move the
      parenthesis so it follows both `/sc:closeout` and the worktrees clause), or ask the
      owner whether the worktrees-only reading is enough. Keep the total at or below 500.
  - id: R3-5
    grade: Note
    severity_label: LOW
    claim: >
      T1 finding F-2 is refuted as a defect. The spec does not name the user guide, but line
      674 states exactly the rule this change reverses ("a person only"), and
      `test_no_text_says_every_verb_is_a_dry_run` already reads that file. Editing it is a
      necessary change to a direct consumer, not drift, and the planned text adds no rule
      beyond D4. The anchor `**Who may run it:** a person only.` is unique in the file; line
      405 starts "a person or the orchestrator".
    evidence:
      - docs/user-guide/commands.md:674
      - tests/commands/test_worktrees_command.py:128
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:90
    consequence_if_uncorrected: None. Removing Task 5 would leave the user guide saying the opposite of the command.
    recommendation: Keep Task 5. Tag it in the plan as a consumer-driven addition so the owner sees why a file the spec does not name is touched.
  - id: R3-6
    grade: Note
    severity_label: LOW
    claim: >
      The ordering check in `_pm_problems` does not say what happens when a phrase is
      missing. The "archive before the question" mutation removes `After the yes it runs`,
      which is not in any phrase list, so the case is caught only by the ordering check. An
      implementation that uses `str.find` reports it (-1 breaks the order). One that uses
      `str.index` raises ValueError instead of returning a problem, and the test errors.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:105
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:129
    consequence_if_uncorrected: The test may error instead of failing, depending on how the implementer reads the plan.
    recommendation: State that a missing ordering phrase counts as an ordering problem, or add `After the yes it runs` to the `cleanup` phrases.
  - id: R3-7
    grade: Note
    severity_label: LOW
    claim: >
      T1 finding F-4 is confirmed. The header says the duty "never pushes ... on its own",
      while the Cleanup sub-bullet runs `archive`, which publishes to the evidence
      repository after the yes. The words "on its own" and the clause that every writing
      step waits for the person's yes keep this correct, but it is easy to misread.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:39
    consequence_if_uncorrected: A reader may think the archive push breaks the header.
    recommendation: Optionally write "never pushes to a source repo" in the header.
  - id: R3-8
    grade: Note
    severity_label: LOW
    claim: >
      The Run note bullet defines the run note as "the last Status it wrote and the time of
      that write". The new duty also stores in it the pull request number, the merge-asked
      mark and a "remaining sent" mark, and the plan does not update that definition.
    evidence:
      - src/superclaude/core/WORKER-CONTRACT.md:354
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:35
    consequence_if_uncorrected: The contract has two partial descriptions of what the run note holds.
    recommendation: None is required by the spec. Optionally add one clause to the Run note bullet pointing to the Post-merge fields. Its pinned substrings would stay.
  - id: R3-9
    grade: Note
    severity_label: LOW
    claim: >
      The spec asks for the new tests "beside" `test_the_push_rule_names_full_submit...`;
      the plan appends them at the end of the file. Placement only.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:83
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:102
    consequence_if_uncorrected: None that changes behaviour.
    recommendation: None needed.
checks_run:
  - Edit anchors, all exact and unique. The worktrees command at lines 17 ("is for a person only."), 21 (Triggers sentence), 40 (the `--apply` row "Pass it only when the person typed it."), 75 (the Will line) and 81 (the Will Not line the new line goes after). Guide line 365 ("`--apply`, and checks that comment first"). The contract's Completion bullet (353), Run note (354) and Never (359) lines. The user-guide line 674.
  - Worktrees command tests after Task 3. The file goes from 91 to 92 lines (cap 110). The new text has no `--force`, `--yes` or `--unattended` ("person's yes" does not match `--yes`), no src/superclaude path and no dashes. Every pinned phrase survives, the Options first cells are unchanged, and Task 8's five phrases are substrings of Task 3's text.
  - Write-verb audit. WRITE_VERB_RE plus AUDIT_ROOTS cover only skills, commands and agents, so the contract and the guide are not scanned. The worktrees command has no current or new write-verb line, so no classification key changes.
  - Existing tests that read the duties text. The new text has none of the step markers in _WO_STEPS, does not add to the count of "stage-status --repo <the issue's repo>" (pinned to 1), adds no line starting "- **" (the sub-bullets are indented), leaves the Wake order bullet byte for byte (pinned to the design note), and keeps the Never bullet's pinned phrases.
  - Guide policy test. The new key phrase is unique, the deletion test stays valid, the three existing key phrases are not doubled, and my count of the section is 491 or 492 words, so 498 or 499 after the change. The mirror needs the identical edit.
  - Other copies and consumers. The plugins folder has no copy of worktrees.md, and the only other copy of WORKER-CONTRACT.md in the repo is under .venv. The `.claude/` copy is refreshed by make sync-dev in Task 3. "person only" occurs in src, docs and plugins only in worktrees.md:17 and commands.md:674; the guide's row 304 says "For a person, never a worker" instead (R3-2). The CHANGELOG pin is unaffected.
  - Every Task 6 phrase checked against the Task 1 text (all present). Every Task 7 mutation checked against the phrase lists (one is not caught, R3-1).
  - INF-014 (record the owner ruling) is met in substance. Task 1 records scope, quoted words and the date (tasklist line 37).
  - Depends-on lines checked. Task 2 depends on Task 1, Task 6 on Tasks 1 and 2, Task 7 on Task 6, Task 8 on Task 3, Task 9 on Task 4. Tasks 3, 4 and 5 are independent of each other. No ordering error found.
confidence_self: 0.85
reviewer_model_self_report: claude-gw-tier1a (a Claude model behind the gateway tier alias; exact model id not exposed to me)
calibration:
  calibrator_model_class: opus
  calibrator_diversity: degraded   # all three Anthropic classes were reviewers, so the disjoint set was empty
  calibrated_confidence: 0.85
  dimensions: {citation_grounding: 0.88, coverage_completeness: 0.90, classification_clarity: 0.85, risk_surface: 0.82, actionability: 0.78}
  calibration_mode: blind
