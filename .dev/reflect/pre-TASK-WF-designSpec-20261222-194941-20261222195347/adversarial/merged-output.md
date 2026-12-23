<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A (haiku:analyzer) -->
<!-- Merge date: 2026-12-22T20:50:00Z -->

# Merged Review Register: TASK-WF-designSpec-20261222-194941

This register merges two reviewer cards on the 17-task plan for the evidence guard (issue 1591) with the invariant probe of Round 2.5. It holds 21 findings (M-01 to M-21), three repair constraints, the twelve Tier 1 dispositions and the merge notes. Grades are the grades of the consensus register after Round 2 for M-01 to M-17 and the invariant probe disposition for M-18 to M-21; no grade was changed during the merge. Source tags are YAML comments inside the block. Task numbers in `claim` and `affected_action` are the numbers in the plan as it stands today; `fix` text gives the new number in brackets where the M-01 move changes it (old 9, 10 become 12, 13; old 11, 12, 13 become 9, 10, 11).

```yaml
provenance:
  produced_by: "/sc:adversarial"
  base: "Variant A (variant-1-original, reviewer 1, analyzer, haiku class)"
  merge_date: "2026-12-22T20:50:00Z"
  reviewers:
    - id: reviewer-1
      variant: "Variant A (variant-1-original)"
      persona: analyzer
      model_class: haiku
      pinned_model: claude-gw-tier2
      self_report: "OpenAI ChatGPT; the exact deployed model identifier is unavailable."
      identity_check: identity_mismatch_suspected
      calibration_C: 0.77
    - id: reviewer-2
      variant: "Variant B (variant-2-original)"
      persona: qa
      model_class: opus
      pinned_model: claude-gw-tier1a
      self_report: "Claude, served as claude-gw-tier1a through the gateway (reviewer 2, persona qa)"
      identity_check: self_report_matches_pin
      calibration_C: 0.85
  base_selection:
    selected: "Variant A"
    scores: {variant_a: 0.940625, variant_b: 0.966667}
    margin: 0.026
    tiebreaker: "level 1 (debate performance): Variant A won 6 points, Variant B won 2"
  convergence: 0.909
  convergence_detail: "20 of 22 diff points agreed between the two advocates; open: the carriage-return rule (C-008, C-011)"
  invariant_gate:
    status: BLOCKED_BY_INVARIANTS
    probe_rows: 15
    unaddressed: 11
    high_unaddressed:
      - {id: INV-002, severity: HIGH, status: UNADDRESSED, merged_as: M-20}
      - {id: INV-004, severity: HIGH, status: UNADDRESSED, merged_as: "RC-1 (constraint on M-05)"}
      - {id: INV-014, severity: HIGH, status: UNADDRESSED, merged_as: M-18}
      - {id: INV-015, severity: HIGH, status: UNADDRESSED, merged_as: M-19}
    note: "The four HIGH rows stay recorded as UNADDRESSED in invariant-probe.md; the plan is not repaired by this skill. The disposition accepted each into the register."

findings:
  # Source: Base (original) R1-3, Variant B R2-2, Tier 1 F3
  - id: M-01
    grade: Blocking(Decision)
    claim: "Tasks 9 and 10 (stage-planner guard, repairable refusal) come before the producer-wording Tasks 11 to 13, while the requirements put the guard wiring after the producers so that in-flight runs get the helper before they get the refusal."
    sources: [R1-3, R2-2, F3]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 144, line_end: 146, quote: "## Task 9: Add the bulky-evidence check to the stage planner"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 171, line_end: 173, quote: "## Phase 7: Protocol wording for producers"}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 313, line_end: 313, quote: "It comes after S4 so that in-flight runs get the helper before they get the refusal."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md", line_start: 137, line_end: 137, quote: "S4 `/sc:implement` and `/sc:workflow` protocol text with pins and mirrors, G0; S5 G2/G2b, G1, G4, then G3"}
    affected_action: "Running the tasks in number order lands the commit-planner refusal while every producer, this run's executor included, still writes raw evidence under the old wording."
    fix: "Move the old Tasks 9 and 10 (Phase 6) after the old Task 13 (Phase 7) and renumber: old Tasks 11, 12, 13 become Tasks 9, 10, 11 and old Tasks 9, 10 become Tasks 12, 13. Keep every Depends on line, every Task N mention inside task bodies and acceptance lines, and every Covers line consistent with the new numbers. The moved guard task (new Task 12) depends on the last producer task (new Task 11). Do not carry the alternative of making the old Task 9 depend on Task 13: the plan gate allows a Depends on line to name only a lower task number. Apply this renumbering last (RC-3)."
    dissent: ""

  # Source: Base (original) R1-5, Variant B R2-3, Tier 1 F1
  - id: M-02
    grade: Blocking(Decision)
    claim: "Task 15 requires a plugins copy of the pr-submit skill and a byte-identical two-copy check, but no tracked plugins copy of that skill exists, so the acceptance line cannot be met within the existing-mirrors-only scope."
    sources: [R1-5, R2-3, F1]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 239, line_end: 239, quote: "both skill copies are byte-identical."}
      - {path: ".dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/artifacts/verify_refs.out", line_start: 64, line_end: 64, quote: "NOT-TRACKED-IN-PLUGINS skills/sc-pr-submit-protocol/SKILL.md"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 19, line_end: 19, quote: "where the repository tracks a byte-identical copy under `plugins/superclaude/`"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 233, line_end: 233, quote: "Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (the Wave 0 pre-PR checks near line 328) and its `plugins/superclaude/` copy"}
    affected_action: "The executor either fails the required mirror comparison or creates a new untracked plugin mirror that the governing constraint does not require."
    fix: "In Task 15, change 'and its `plugins/superclaude/` copy' to 'and its `plugins/superclaude/` copy where one is tracked (none is today)', and make the 'both skill copies are byte-identical' part of the acceptance line conditional on a tracked copy."
    dissent: ""

  # Source: Base (original) R1-6, Variant B R2-4, Tier 1 F2
  - id: M-03
    grade: Blocking(Missing)
    claim: "The design requires one sentence naming the `bulky-evidence` reason in the git skill's refs/commit.md and SKILL.md, but no task edits either file; Task 9 touches only that skill's scripts folder. Both files have tracked mirrors."
    sources: [R1-6, R2-4, F2]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md", line_start: 113, line_end: 113, quote: "| `skills/sc-git-protocol/refs/commit.md` and `SKILL.md` | one sentence naming the `bulky-evidence` reason |"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 148, line_end: 148, quote: "copy the changed files byte-identically to `plugins/superclaude/skills/sc-git-protocol/scripts/`."}
      - {path: ".dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/artifacts/verify_refs.out", line_start: 54, line_end: 55, quote: "tracked skills/sc-git-protocol/refs/commit.md"}
    affected_action: "The git skill's own text never names the new refusal reason, so an agent that reads a stage-plan refusal there gets no explanation."
    fix: "In the stage-planner task (old Task 9, new Task 12) add an edit of `src/superclaude/skills/sc-git-protocol/refs/commit.md` and `src/superclaude/skills/sc-git-protocol/SKILL.md`, each with the one sentence naming the `bulky-evidence` reason, copy both byte-identically to their tracked plugin mirrors, and add a wording test."
    dissent: ""

  # Source: Base (original) R1-2, Variant B R2-1; Invariant probe INV-010 (folded)
  - id: M-04
    grade: Blocking(Missing)
    claim: "Task 1 derives only per-kind decision-file limits. The summary caps, the E2 margin, the E3 limit, the E5 range budget and the generic limit are not measured or recorded, yet Tasks 2 and 5 read their values from the result of Task 1 and the plan bans guessed limits."
    sources: [R1-2, R2-1, INV-010]
    citations:
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 308, line_end: 308, quote: "Set each summary cap, each kind limit, the generic decision-file limit, E2's margin, E3 and the E5 range budget, and record the numbers in the plan."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 31, line_end: 31, quote: "the kinds `review`, `repair`, `notes`, `brief`, `readme`, `saved-prompt`, `old-plan`, `prior-findings`, `plan-diff`, `retry-diff` and `unknown`"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 47, line_end: 47, quote: "Limits are read from one table at the top of the module, filled from the result of Task 1."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 24, line_end: 24, quote: "Limits for each evidence kind come from the measurement of the first task, never from a guess"}
    affected_action: "The executor reaches policy construction and summary generation without measured values for required limits; it must invent them, which breaks the plan's own constraint, or stop."
    fix: "In Task 1, make the script derive and print every limit the later tasks read (the summary cap of each kind, the E2 margin, the E3 limit for any `.dev/` file, the E5 range budget and the generic limit, besides the per-kind decision-file limits) and add an acceptance line that all of them appear in the limits file Task 1 writes. Give each output either a derived number or an explicit insufficient-samples stop, and have E3 and E5 name their sample source (the package artifacts folders hold no samples for them). In Task 2, copy every printed number into the module limit table."
    dissent: ""

  # Source: Base (original) R1-4, Variant B R2-5; Invariant probe INV-004 (constraint RC-1)
  - id: M-05
    grade: Blocking(Missing)
    claim: "The backup-ownership handoff is absent. The worker must report local-only backup status and owner, the coordinator must record and surface a pending or failed archive, and a reader whose raw bytes are gone must return `unavailable`; Task 7 reduces all of this to one sentence in the archive log text."
    sources: [R1-4, R2-5]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 129, line_end: 129, quote: "a pending or failed backup blocks retire and never a valid summary commit, stated in the archive log text."}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 273, line_end: 273, quote: "The worker reports local-only backup status and owner in its final handoff; the coordinator records it, surfaces a failed or pending archive to the person and clears it only after archive verification"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md", line_start: 122, line_end: 122, quote: "4. Worktree end: `/sc:worktrees archive` saves the spool as one unit (A1); the coordinator tracks a pending or failed archive."}
    affected_action: "A spool whose archive is pending or has failed is never tracked or surfaced to the person, so work can finish with raw evidence local and no owner for the outstanding backup."
    fix: "In Task 7, add worker final-handoff and coordinator-follow-up text changes with acceptance checks for four backup states (local-only, pending, failed and verified): the worker reports local-only backup status and owner, the coordinator records it, surfaces a pending or failed archive to the person and clears it only after archive verification. Add the reader rule that a reader whose raw bytes are gone returns `unavailable`, never `pass`, and a wording test for each change. Constraint RC-1 applies: Task 7 then carries a `- Start state:` bullet."
    dissent: ""

  # Source: Base (original) R1-7, Variant B R2-6, Tier 1 F5
  - id: M-06
    grade: Blocking(Missing)
    claim: "No task tests that `saved-paths.txt` lists each spool member, although the requirements ask for that test and the design leaves it as an open fact. Task 7 verifies archive members only. The existing listing code (worktree_cleanup.py lines 4570 to 4577) appears to populate the listing correctly, so the test is cheap rather than optional."
    sources: [R1-7, R2-6, F5]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 126, line_end: 126, quote: "A test with 250 spool files under one owner folder shows one unit, never dropped, with the archive written and its members verified."}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 314, line_end: 314, quote: "plus a test confirming that `saved-paths.txt` lists spool members."}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 86, line_end: 86, quote: "A reader finds the file by its path in `saved-paths.txt` of the PR's archive folder and confirms it by SHA-256."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md", line_start: 141, line_end: 141, quote: "whether `saved-paths.txt` lists each member of `ignored.tar.gz`"}
    affected_action: "The executor can pass every named archive test without proving that a reader can locate each raw file through the required listing, so the claim that committed summaries point to the full evidence ships with no check."
    fix: "In Task 7, extend the 250-file archive test (or add an acceptance line) to assert that `saved-paths.txt` of an archive with an ignored spool lists every protected spool member with its original path, and that the task stops and reports if it does not."
    dissent: ""

  # Source: Base (original) R1-8, Variant B R2-7, Tier 1 F9; Invariant probe INV-011 (folded)
  - id: M-07
    grade: Blocking(Missing)
    claim: "The requirement that each slice is its own commit and passes make test, make lint and make verify-sync is not in the plan. Its Constraints require only sync-dev and verify-sync per task, and make test and make lint appear only in isolated tasks."
    sources: [R1-8, R2-7, F9, INV-011]
    citations:
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 306, line_end: 306, quote: "Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 19, line_end: 19, quote: "Run `make sync-dev` and `make verify-sync` before a task is complete."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 266, line_end: 266, quote: "Any producer changed here has its wording or code test updated and `make test`, `make lint` and `make verify-sync` pass."}
      - {path: "src/superclaude/skills/sc-implement-protocol/refs/commit-step.md", line_start: 117, line_end: 117, quote: "Nothing in this part runs without `--commit-tasks`, typed by the person"}
    affected_action: "The executor can advance through intermediate rollout slices without the full test, lint and synchronization evidence, and nothing says who makes each slice commit (the executor commits only under `--commit-tasks`, at most 3 tasks per commit)."
    fix: "In the plan Constraints, map each task to its rollout slice (as prose or a table, with no numbered lines) and require `make test`, `make lint` and `make verify-sync` to pass at the end of each slice. A slice becomes its own commit only when the run's operator allows per-slice commits (`--commit-tasks`); otherwise all slices end in one commit after the last slice. Do not impose one commit per task."
    dissent: ""

  # Source: Base (original) R1-10, Variant B R2-10
  - id: M-08
    grade: Blocking(Missing)
    claim: "The managed-run fixture covers only the 5,000-line pytest log; the 20,000-line retry-diff half of AC-09 and the brief citing only summary paths are not tested. Task 13 adds wording and survival tests but not this behavioural case."
    sources: [R1-10, R2-10]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 194, line_end: 194, quote: "A new managed-run fixture test: Q6 writes a 5,000-line pytest log and the ledger complete line cites only the summary path"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 207, line_end: 207, quote: "A test shows the retry wording names `extras-<k>.md` and `attempt-<k>.md` and keeps legacy `.log` and `.diff` names readable."}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 298, line_end: 298, quote: "whose retry step 2 produces a 20,000-line attempt diff: the ledger `complete` line and the brief cite only summary paths"}
    affected_action: "The named acceptance checks can pass without exercising retry-diff summarization, the brief's summary citation, or protection against moving that cited retry summary."
    fix: "In the retry task (old Task 13, new Task 11), require extending the managed-run fixture of the old Task 12 (new Task 10) with a retry step 2 that produces a 20,000-line attempt diff, and assert that the brief cites only `attempt-<k>.md`, that the cited summary is refused for moving, and that the package stage plan succeeds."
    dissent: ""

  # Source: Base (original) R1-11, Tier 1 F7
  - id: M-09
    grade: Blocking(Missing)
    claim: "The design synopsis gives `check` an optional `--limits <file>` argument, but Task 6 defines only `--staged` and `--range`, and no task implements, validates or tests the limits file."
    sources: [R1-11, F7]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md", line_start: 65, line_end: 65, quote: "superclaude evidence check   --staged | --range <a>...<b> [--limits <file>]"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 105, line_end: 105, quote: "`check --staged` and `check --range <a>...<b>` call the pure policy"}
    affected_action: "A caller using the limits-file argument promised by the design cannot obtain the specified check behavior; this is a missing specified interface, not a claim that an existing caller already uses it."
    fix: "In Task 6, add the optional `--limits <file>` argument to `check`, define its validation and its precedence over the defaults, and add command tests for a valid and an invalid limits file."
    dissent: ""

  # Source: Base (original) R1-1
  - id: M-10
    grade: Blocking(Decision)
    claim: "Tasks 12 and 13 need `superclaude evidence check` on files the task wrote but has not staged, while Task 6 defines only `--staged` and `--range`. The implement protocol stages nothing before its Q7 step and forbids `git add` for the Q2 snapshot, so the required check has no defined invocation."
    sources: [R1-1]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 105, line_end: 105, quote: "`check --staged` and `check --range <a>...<b>` call the pure policy and exit 0 allow, 1 refuse, 2 cannot decide."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 188, line_end: 188, quote: "the executor runs `superclaude evidence check` over every file the task wrote after Q1 and before the diff step"}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 259, line_end: 259, quote: "The executor runs the per-file rules over every file the task or its retry attempt wrote"}
    affected_action: "The executor cannot perform the required check before writing citations; substituting the staged-file check would miss new or changed bytes that have not been staged."
    fix: "In Task 6, define and implement an explicit work-tree-file input for `check`, name that invocation in the old Tasks 12 and 13 (new Tasks 10 and 11), and test an unstaged bulky file."
    dissent: ""

  # Source: Variant B R2-11
  - id: M-11
    grade: Blocking(Missing)
    claim: "Task 9 omits two design rules for the stage-plan check: a path in `commit_paths` that is absent or a directory is skipped, and the refusal detail is capped at `LIST_CAP`."
    sources: [R2-11]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md", line_start: 49, line_end: 50, quote: "A path in `commit_paths` that is absent or a directory is skipped by this check (other rules own it)."}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 148, line_end: 148, quote: "A hit returns `_empty_plan(\"refused\", \"bulky-evidence\", detail, head, skipped_list)` with one refusal line per hit."}
    affected_action: "The executor may fail with an error on a deleted path in commit_paths, or produce an unbounded detail field."
    fix: "In the stage-planner task (old Task 9, new Task 12), append both design sentences (an absent or directory path is skipped; the detail is capped at `LIST_CAP` refusal lines) and add one test for a deleted path and one for more than `LIST_CAP` hits."
    dissent: ""

  # Source: Base (original) R1-9, Variant B R2-8, Tier 1 F6
  - id: M-12
    grade: Medium
    claim: "Task 3 says 'the summary holds no tab-free CR'; the requirement's rule is that a CR before LF is dropped and any other lone CR is written as the two characters `\\r`. The phrase is a defect, but Task 5 already requires 'CR and final-line-feed handling' and the cited rule sits in the requirements (judge ruling: Medium, downgraded from both cards' Blocking(Decision))."
    sources: [R1-9, R2-8, F6]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 62, line_end: 62, quote: "the summary holds no tab-free CR."}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 107, line_end: 107, quote: "a CR before LF is dropped and any other lone CR is written as the two characters `\\r`"}
    affected_action: "The executor can implement or test the wrong conversion of carriage returns, changing summary bytes, excerpt hashes and the text that citations must reproduce."
    fix: "In Task 3, replace 'the summary holds no tab-free CR' with the rule that a CR before LF is dropped and any other lone CR is written as the two characters `\\r`, and add a Task 5 acceptance case for a CRLF line and one for a lone CR."
    dissent: "Variant B holds Blocking(Missing) for the byte rule itself: the rule is in no task, and 'CR and final-line-feed handling' in Task 5 names the topic, not the behaviour (rounds/r2-advocate-B.md, Remaining disagreements 1). Variant B agrees Medium for the Task 3 phrase."

  # Source: Variant B R2-9, Tier 1 F11; Invariant probe INV-009 (folded)
  - id: M-13
    grade: Medium
    claim: "Task 15 requires that the CI job 'passes on the current branch history' but gives no stop rule if the range check refuses a commit already on the branch, and history rewrite is forbidden. This branch has no commit ahead of origin/integration today, so that acceptance passes vacuously; the real exposure is the one new commit, whose staged set holds the untracked brainstorm folder (it contains a 149,366-byte file). Conditional: it depends on the limits Task 1 sets."
    sources: [R2-9, F11, INV-009]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 240, line_end: 240, quote: "The CI job passes on the current branch history, shown by running the same command locally"}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 254, line_end: 254, quote: "`--range <a>...<b>` checks every introduced commit's added or modified blobs"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 23, line_end: 23, quote: "No git history rewrite, no new storage service, no network call from the new code."}
    affected_action: "The executor reaches Task 15 with a refused range and has no allowed repair."
    fix: "In Task 15, state what happens when the range check refuses a blob committed earlier on this branch (record the refusal and stop for the owner), or have every earlier task route its evidence through `capture` once Task 6 has landed. Word the stop rule without numbered lines, REQ ids or a `.dev/tasks/to-do/` path (RC-2); see M-20 for the end commit."
    dissent: ""

  # Source: Variant B R2-12, Tier 1 F12; Invariant probe INV-003 (folded)
  - id: M-14
    grade: Medium
    claim: "No acceptance line tests the policy lookup order (installed copy, project synced copy, checkout source folder) or the `E-EVIDENCE-POLICY-MISSING` stop in Task 6. The stage-plan check imports the policy beside it while `check` loads the installed copy first, so the guards can apply different rules, and the base directory of 'project' and 'checkout' is never named."
    sources: [R2-12, F12, INV-003]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 105, line_end: 105, quote: "then in the checkout source folder `src/superclaude/skills/sc-git-protocol/scripts/` as the labelled last fallback, and stops with `E-EVIDENCE-POLICY-MISSING` when none exists"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 148, line_end: 148, quote: "import the policy beside `vcs_rules`"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md", line_start: 68, line_end: 68, quote: "`.claude/skills/sc-git-protocol/scripts/vcs_evidence.py`, then `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 153, line_end: 153, quote: "in a temporary repository"}
    affected_action: "An outdated installed copy can decide the pre-commit hook, and tests that do not isolate the home folder load whatever copy the machine has installed; tests run in a temporary repository can stop with the policy-missing code if the lookup is relative to the current directory."
    fix: "Add Task 6 acceptance lines with HOME pointing at an empty temporary folder that show the lookup order and that `E-EVIDENCE-POLICY-MISSING` exits nonzero and writes nothing. State the base directory of 'project' and 'checkout' (the plan names none today) and run the lookup tests in a temporary repository with the home folder pointed at a temporary folder."
    dissent: ""

  # Source: Tier 1 F4 (both cards agree, Note)
  - id: M-15
    grade: Note
    claim: "Task 8 omits two `-qq` mentions: the documentation example at docs/developer-guide/test-suite-and-ci.md line 89, and one test (tests/ci_support/test_selection_check.py lines 661 to 673) that uses double-quiet collection but reads the generated record, not printed test names."
    sources: [F4]
    citations: []
    citation_note: "No citation object exists: the Tier 1 verdicts of both cards give file and line references as evidence text, not as quoted citation objects, so none is copied."
    affected_action: "None that blocks: the test needs no change; the documentation example is a non-blocking consistency difference."
    fix: "Optional: name the documentation example at docs/developer-guide/test-suite-and-ci.md in Task 8 as a consistency edit and leave the test unchanged."
    dissent: ""

  # Source: Tier 1 F8 (both cards agree, Note)
  - id: M-16
    grade: Note
    claim: "The clause 'only if not already allowed' for `cat-file -s` in Task 9 is vacuous: vcs_rules.py line 199 already allows both `-s` and `--batch-check` for cat-file."
    sources: [F8]
    citations: []
    citation_note: "No citation object exists: the Tier 1 verdicts of both cards give the evidence as text without a quoted citation object, so none is copied."
    affected_action: "None: the conditional permits no change when the flags are already allowed; it is redundant wording."
    fix: "Optional: drop the clause 'only if not already allowed' from the stage-planner task (old Task 9, new Task 12); no code change is needed."
    dissent: ""

  # Source: Variant B coverage_audit leads
  - id: M-17
    grade: Note
    claim: "Small leads from Variant B's coverage audit: the `E-EVIDENCE-CONFLICT` code is unnamed in Task 4; Task 10 lacks the note that the `HOOK_CLASSES` tuple is not touched; the 'one line per problem' output of both verbs is unspecified; the test file names differ from the design; Task 7's disposable-name clause cannot match a spool path."
    sources: [R2-coverage-audit]
    citations: []
    citation_note: "No citation object exists: Variant B's coverage_audit entries are text lines with spec line numbers but no quoted citation objects, so none is copied."
    affected_action: "Low: form and wording gaps; Task 7's disposable-name clause has no effect because not_saved_name (worktree_cleanup.py lines 2898 to 2903) matches only `.dev/issues/<n>/gate-*` names."
    fix: "Make five one-line edits: name `E-EVIDENCE-CONFLICT` in Task 4; add a not-touched note for `HOOK_CLASSES` to the repairable-refusal task (old Task 10, new Task 13); state 'one line per problem' for both verbs; align the test file names with the design or note the difference; remove or correct Task 7's disposable-name clause."
    dissent: ""

  # Source: Invariant probe INV-014
  - id: M-18
    grade: Blocking(Missing)
    claim: "A frozen test of the top-level command roster fails as soon as Task 6 registers the new `evidence` command, and no task or repair names an update to it. `make test` goes red at Task 6 unless the roster test is updated."
    sources: [INV-014]
    citations:
      - {path: "tests/cli/test_cli_registration.py", line_start: 32, line_end: 33, quote: "adding, removing or renaming a top-level command must force a deliberate test update"}
      - {path: "tests/cli/test_cli_registration.py", line_start: 34, line_end: 69, quote: "extra (not listed in EXPECTED_TOP_LEVEL_COMMANDS)"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 105, line_end: 105, quote: "register it in `src/superclaude/cli/main.py`"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 105, line_end: 105, quote: "`main.add_command(evidence_group, name=\"evidence\")`"}
    affected_action: "The executor reaches a red `make test` right after Task 6 because EXPECTED_TOP_LEVEL_COMMANDS holds 'estimate' and 'eval' but not 'evidence'; Task 6 names only `tests/evidence/*`."
    fix: "In Task 6, name the update of `tests/cli/test_cli_registration.py` (add 'evidence' to `EXPECTED_TOP_LEVEL_COMMANDS`) in the same task that registers the command, so `make test` stays green."
    dissent: ""

  # Source: Invariant probe INV-015; INV-010 (folded)
  - id: M-19
    grade: Blocking(Decision)
    claim: "On this repository's real data Task 1 likely falls through its own stop rule: the tracked `.dev/` tree holds 51,634 files, with files up to 46,353,874 bytes and 26,634,781 bytes, and the script's raw-role filter does not exclude `.jsonl` or `.json`. The generic limit and E3 would be derived above 26 MB, or the script stops with a non-zero exit, and the plan defines no path after a stop while Tasks 2 to 17 all follow Task 1."
    sources: [INV-015, INV-010]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 31, line_end: 31, quote: "excludes raw-role files (names ending `.log`, starting `gate-`, matching `t*-lc*`"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 31, line_end: 31, quote: "stops with a non-zero exit and a message when a derived limit would refuse a verified legitimate file"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 24, line_end: 24, quote: "a derived limit that would refuse a verified legitimate file stops the rollout"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 36, line_end: 36, quote: "prints and saves the per-kind table, and the table includes the unknown kind"}
    affected_action: "The executor of Task 1 either derives limits too high to guard anything or stops with no allowed next step, and nobody is named who decides what a verified legitimate file is."
    fix: "In Task 1, state a raw-role rule for `.jsonl`, `.json` and archive files, and a named stop path (report to the owner) for the case where a limit cannot be derived; E3 and E5 name a sample source or a stop."
    dissent: ""

  # Source: Invariant probe INV-002; INV-009 (folded)
  - id: M-20
    grade: Blocking(Decision)
    claim: "The run that executes the repaired plan reads the installed protocol (byte-equal to src today), so the whole run writes raw gate and retry logs into the package artifacts folder, and the one final commit stages them. The repaired plan's own guard then refuses that commit. No finding covers the plan's own raw artifacts at the single end commit."
    sources: [INV-002, INV-009]
    citations:
      - {path: "src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md", line_start: 33, line_end: 33, quote: "Task-owned evidence and delegate output live under `<pkg>/artifacts/`"}
      - {path: "src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md", line_start: 36, line_end: 36, quote: "`.dev/tasks/` is always staged (`git add .dev/tasks`): the package, its `progress.md` ledger and `artifacts/` included"}
      - {path: ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md", line_start: 223, line_end: 223, quote: "a person's `make test > x.log`, a delegate) at about 43,000 lines"}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 226, line_end: 226, quote: "A mechanical guard catches the bulky file at the pre-commit stage"}
    affected_action: "The end commit of this run is refused by the guard this plan builds, or passes only because the hook is not installed for the worker (an open fact of the design, source.md line 141)."
    fix: "In the closing task (Task 17), state how this run's own raw evidence reaches the end commit compliant: convert each raw log with `capture --from` before the commit, or state that the pre-commit hook is not installed in this run."
    dissent: ""

  # Source: Invariant probe INV-013
  - id: M-21
    grade: Medium
    claim: "`src/superclaude/commands/worktrees.md` line 17 states the old save rule (at most 200 files per package), which Task 7 contradicts for the spool unit, and a wording test reads that file. Task 7 lists only `tests/worktree_cleanup/test_save_limit.py` for updates, so rewording the command text or the worker contract can turn `make test` red."
    sources: [INV-013]
    citations:
      - {path: "src/superclaude/commands/worktrees.md", line_start: 17, line_end: 17, quote: "A save writes at most 200 files per package"}
      - {path: "tests/commands/test_worktrees_command.py", line_start: 11, line_end: 11, quote: "COMMAND = ROOT / \"src/superclaude/commands/worktrees.md\""}
      - {path: "tests/commands/test_worktrees_command.py", line_start: 68, line_end: 68, quote: "COMMAND.read_text("}
      - {path: ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md", line_start: 121, line_end: 121, quote: "Extend `tests/worktree_cleanup/test_save_limit.py`"}
    affected_action: "A reword of the archive and worker text in Task 7 can break `tests/commands/test_worktrees_command.py` with no named test update."
    fix: "In Task 7, list `src/superclaude/commands/worktrees.md` (line 17, the 200-file save rule) and `tests/commands/test_worktrees_command.py` as files to update, and run that test against the reworded text."
    dissent: ""

repair_constraints:
  - id: RC-1
    constraint: "Any repaired Task 7 that edits worker or coordinator text carries a `- Start state:` bullet (or an allowed `none` opt-out with file:line)."
    from: INV-004
    applies_to: M-05
  - id: RC-2
    constraint: "No numbered lines, no REQ id outside `Covers:`, no absolute or `.dev/tasks/to-do/` path in new text."
    from: INV-005
    applies_to: "every repair"
  - id: RC-3
    constraint: "Apply the renumbering (R-A, M-01) last, and name repaired tasks by their new numbers."
    from: INV-007
    applies_to: "every repair"
    number_map: "old Task 9 becomes 12, old 10 becomes 13, old 11 becomes 9, old 12 becomes 10, old 13 becomes 11; Tasks 1 to 8 and 14 to 17 keep their numbers"

t1_dispositions:
  - {id: F1, grade: Blocking(Decision), merged_id: M-02}
  - {id: F2, grade: Blocking(Missing), merged_id: M-03}
  - {id: F3, grade: Blocking(Decision), merged_id: M-01}
  - {id: F4, grade: Note, merged_id: M-15}
  - {id: F5, grade: Blocking(Missing), merged_id: M-06}
  - {id: F6, grade: Medium, merged_id: M-12}
  - {id: F7, grade: Blocking(Missing), merged_id: M-09}
  - {id: F8, grade: Note, merged_id: M-16}
  - {id: F9, grade: Blocking(Missing), merged_id: M-07}
  - id: F10
    grade: Note
    merged_id: clean
    scope: "verified clean for only the claims both cards checked: every file named by a task exists and the cited lines match (verify_refs.out), and the two pinned test ids of Task 8 exist. This does not establish overall plan completeness or successful execution."
  - {id: F11, grade: Medium, merged_id: M-13}
  - {id: F12, grade: Medium, merged_id: M-14}

merge_notes:
  open_advocate_disagreements:
    - id: "C-008, C-011 (the carriage-return rule, M-12)"
      detail: "Variant A graded Medium for both the Task 3 phrase and the rule; Variant B graded Medium for the phrase and Blocking(Missing) for the byte rule. The judge settled Medium (confidence 65 percent) because Task 5 already requires 'CR and final-line-feed handling' and the cited rule sits in the requirements. Variant B's view that the byte rule is absent from every task is kept as the dissent of M-12."
    - id: "C-007 (the fix wording of M-07)"
      detail: "Agreed in grade (Blocking(Missing)), not in wording; the merge keeps Variant A's per-slice map plus Variant B's correction that the fix names who commits each slice."
  limits_stated_by_both_advocates:
    - "Source review only: findings rest on reading the plan, the design, the requirements and the referenced files."
    - "Nothing was run: no command, test or build was executed by either card."
    - "Future limits unknown: the limits Task 1 will derive are not known, so M-13 stays conditional."
  grades:
    rule: "No finding grade was changed from rounds/consensus-after-round2.md (M-01 to M-17); M-18 to M-21 carry the probe disposition grades."
    probe_sourced: "M-18 to M-21 rest on one fault-finder plus the orchestrator's re-check of the four HIGH rows (see invariant-probe.md); if a probe row proves wrong, drop that M-id."
  not_carried:
    - "Variant B's alternative for M-01 ('or make Task 9 depend on Task 13'): rejected because the plan gate allows Depends on to name only a lower task number (quality-gates.md line 42); Variant B conceded."
    - "Variant B's fix for M-07 (add the two checks to the per-task rule at plan line 19): the requirement is per slice and per commit; Variant B conceded Variant A's map is more faithful."
    - "Variant B's Medium grades for the retry-diff test (M-08) and `--limits` (M-09): both conceded to Blocking(Missing)."
    - "Variant A's identity record: kept as provenance only; no finding rests on it."
  empty_citation_findings: "M-15, M-16 and M-17 carry citations: [] because their source verdicts and audit leads hold no citation objects; each has a citation_note."
  fold_ins: "INV-003 into M-14; INV-009 into M-13 and M-20; INV-010 into M-04 and M-19; INV-011 into M-07; INV-004, INV-005 and INV-007 as RC-1, RC-2 and RC-3. INV-001, INV-006, INV-008 and INV-012 were ADDRESSED and add nothing."
```
