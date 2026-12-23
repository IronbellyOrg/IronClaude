```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 97
citations_revalidated: 97
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
verdict: FAIL
finding_counts: {blocking: 14, label_high: 0, medium: 4, note: 3}
```

> **Zero-drop flag.** The evidence validator dropped 0 of 97 citations. A zero-drop pass on a report this size is an audit flag, not a clean signal (`zero-drop-flag: true`): the validator was a sonnet-class agent, the citation list was built by the orchestrator, and 36 of the 97 are one-line spec quotes.
> **Citation budget.** 97 citations exceed the 20 of the default full-re-read bound; all 97 were re-Read by choice (`full_reread`), in two validator shares of 49 and 48.

# Reflect report (UC-1, pre-execution): plan TASK-WF-designSpec-20261222-194941 against its design spec

## In plain words

Background: This is an automated review of a 17-task plan to keep bulky test and CI evidence out of git commits (issue 1591), checked against the design spec it was built from, before anyone runs the plan. Two reviewers on different model classes read the plan, a debate settled their disagreements, and a separate fault-finder probed the proposed repairs.
What each answer does: No answer needed from a person. The verdict is FAIL: 14 Blocking findings, 4 Medium and 3 Notes. `/sc:workflow` reads this report next and repairs the plan (more than six Blocking findings at a first review routes to a regeneration of the plan with this report as feedback); nothing in the plan was changed by this review.
Risks: The review rests on reading, nothing was run. Three findings (M-13, M-14, M-20) depend on facts not yet checked and are marked `[INFERRED]`. Four findings came from one fault-finder plus a re-check (M-18 to M-21). Reviewer 1 reported itself as a different model than the one it was pinned to; its findings were checked line by line instead of being taken on its word.

## Run summary

- Mode and inputs: `--mode pre`; spec `.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md`; tasklist `.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md`. Input tree hash c68d3669...6174d (2 files); no drift at Wave 5.
- Tier decision (`artifacts/tier_decision.yaml`): Tier 1 card calibrated at C = 0.76; the parse-density guard fired (36 inferred rows against 4 parsed ids), which forbids a Tier 1 stop; rule 4 fired (S_domains = 5); Tier 2.
- Tier 2 engine: requested `panel` (the default), effective `legacy`: `superclaude review panel resolve --template @wonsol --hard-exclude-class sonnet` returned ExclusionExhausted for the anchor slot (rule D4). Reviewers after removing the executor class (sonnet): reviewer 1 analyzer on haiku (claude-gw-tier2), reviewer 2 qa on opus (claude-gw-tier1a). Model-class diversity full (3 aliases), vendor diversity single, calibrator class sonnet (disjoint from the reviewers; it equals the executor class).
- Identity: reviewer 1 self-reported "OpenAI ChatGPT" against its pin (`identity_mismatch_suspected`); reviewer 2 matched its pin.
- Calibration (blind): Tier 1 card 0.76; reviewer cards 0.77 and 0.85.
- Adversarial merge (`sc-adversarial-protocol`, Mode A, depth standard): convergence 0.909 (20 of 22 points), base Variant A by tiebreaker level 1, status partial because 4 HIGH invariants of the probe stayed UNADDRESSED in the probe table; each was accepted into the findings below. Merged register: `adversarial/merged-output.md`.
- Coverage: parsed ids 4 of 4 matched (`coverage_pct` 1.0); union 37 of 40 (`coverage_pct_union` 0.925); `S_dev_density` 0.075. The three unmatched rows (INF-005, INF-018, INF-034) were read one by one: INF-005 and INF-018 are covered in substance by Tasks 9 and 10 (lexical misses); INF-034 is finding M-01. Three matched rows are loose matches the debate showed to be real gaps: INF-029 (M-03), INF-035 (M-07), INF-019 (M-09).
- Verification run: not applicable in UC-1 (no diff); `verification_ran: false`.

## Findings

14 Blocking, 4 Medium, 3 Note. Each finding is a deviation of the plan from its spec or requirements, or a defect that stops the plan from reaching its stated outcome. Ids M-01 to M-21 are the ids of the merged register; the full claim, all citations, fix text and any dissent are there.

### Finding M-01: Guard tasks come before the producer tasks

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:144-146
- **Mapped task:** see the claim (R1-3, R2-2, F3 in the reviewer cards)
- **Grade:** Blocking(Decision)
- **Claim:** Tasks 9 and 10 (stage-planner guard, repairable refusal) come before the producer-wording Tasks 11 to 13, while the requirements put the guard wiring after the producers so that in-flight runs get the helper before they get the refusal.
- **Evidence:** "## Task 9: Add the bulky-evidence check to the stage planner" (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:144-146, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-3, R2-2, F3.
- **Default remediation:** Move the old Tasks 9 and 10 (Phase 6) after the old Task 13 (Phase 7) and renumber: old Tasks 11, 12, 13 become Tasks 9, 10, 11 and old Tasks 9, 10 become Tasks 12, 13. Keep every Depends on line, every Task N mention inside task bodies and acceptance lines, and every Covers line consistent with the new numbers. The moved guard task (new Task 12) depends on the last producer task (new Task 11). Do not carry the alternative of making the old Task 9 depend on Task 13: the plan gate allows a Depends on line to name only a lower task number. Apply this renumbering last (RC-3).

### Finding M-02: Task 15 requires a plugin copy that does not exist

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:239
- **Mapped task:** see the claim (R1-5, R2-3, F1 in the reviewer cards)
- **Grade:** Blocking(Decision)
- **Claim:** Task 15 requires a plugins copy of the pr-submit skill and a byte-identical two-copy check, but no tracked plugins copy of that skill exists, so the acceptance line cannot be met within the existing-mirrors-only scope.
- **Evidence:** "both skill copies are byte-identical." (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:239, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-5, R2-3, F1.
- **Default remediation:** In Task 15, change 'and its `plugins/superclaude/` copy' to 'and its `plugins/superclaude/` copy where one is tracked (none is today)', and make the 'both skill copies are byte-identical' part of the acceptance line conditional on a tracked copy.

### Finding M-03: The git skill's own text is edited by no task

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:113
- **Mapped task:** see the claim (R1-6, R2-4, F2 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** The design requires one sentence naming the `bulky-evidence` reason in the git skill's refs/commit.md and SKILL.md, but no task edits either file; Task 9 touches only that skill's scripts folder. Both files have tracked mirrors.
- **Evidence:** "| `skills/sc-git-protocol/refs/commit.md` and `SKILL.md` | one sentence naming the `bulky-evidence` reason |" (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:113, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-6, R2-4, F2.
- **Default remediation:** In the stage-planner task (old Task 9, new Task 12) add an edit of `src/superclaude/skills/sc-git-protocol/refs/commit.md` and `src/superclaude/skills/sc-git-protocol/SKILL.md`, each with the one sentence naming the `bulky-evidence` reason, copy both byte-identically to their tracked plugin mirrors, and add a wording test.

### Finding M-04: Task 1 measures only part of the limits the later tasks read

- **Location:** .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:308
- **Mapped task:** see the claim (R1-2, R2-1, INV-010 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** Task 1 derives only per-kind decision-file limits. The summary caps, the E2 margin, the E3 limit, the E5 range budget and the generic limit are not measured or recorded, yet Tasks 2 and 5 read their values from the result of Task 1 and the plan bans guessed limits.
- **Evidence:** "Set each summary cap, each kind limit, the generic decision-file limit, E2's margin, E3 and the E5 range budget, and record the numbers in the plan." (.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:308, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-2, R2-1, INV-010.
- **Default remediation:** In Task 1, make the script derive and print every limit the later tasks read (the summary cap of each kind, the E2 margin, the E3 limit for any `.dev/` file, the E5 range budget and the generic limit, besides the per-kind decision-file limits) and add an acceptance line that all of them appear in the limits file Task 1 writes. Give each output either a derived number or an explicit insufficient-samples stop, and have E3 and E5 name their sample source (the package artifacts folders hold no samples for them). In Task 2, copy every printed number into the module limit table.

### Finding M-05: The backup-ownership handoff is missing

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:129
- **Mapped task:** see the claim (R1-4, R2-5 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** The backup-ownership handoff is absent. The worker must report local-only backup status and owner, the coordinator must record and surface a pending or failed archive, and a reader whose raw bytes are gone must return `unavailable`; Task 7 reduces all of this to one sentence in the archive log text.
- **Evidence:** "a pending or failed backup blocks retire and never a valid summary commit, stated in the archive log text." (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:129, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-4, R2-5.
- **Default remediation:** In Task 7, add worker final-handoff and coordinator-follow-up text changes with acceptance checks for four backup states (local-only, pending, failed and verified): the worker reports local-only backup status and owner, the coordinator records it, surfaces a pending or failed archive to the person and clears it only after archive verification. Add the reader rule that a reader whose raw bytes are gone returns `unavailable`, never `pass`, and a wording test for each change. Constraint RC-1 applies: Task 7 then carries a `- Start state:` bullet.

### Finding M-06: No test that the archive lists the spool members

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:126
- **Mapped task:** see the claim (R1-7, R2-6, F5 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** No task tests that `saved-paths.txt` lists each spool member, although the requirements ask for that test and the design leaves it as an open fact. Task 7 verifies archive members only. The existing listing code (worktree_cleanup.py lines 4570 to 4577) appears to populate the listing correctly, so the test is cheap rather than optional.
- **Evidence:** "A test with 250 spool files under one owner folder shows one unit, never dropped, with the archive written and its members verified." (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:126, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-7, R2-6, F5.
- **Default remediation:** In Task 7, extend the 250-file archive test (or add an acceptance line) to assert that `saved-paths.txt` of an archive with an ignored spool lists every protected spool member with its original path, and that the task stops and reports if it does not.

### Finding M-07: Per-slice checks and commits are not in the plan

- **Location:** .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:306
- **Mapped task:** see the claim (R1-8, R2-7, F9, INV-011 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** The requirement that each slice is its own commit and passes make test, make lint and make verify-sync is not in the plan. Its Constraints require only sync-dev and verify-sync per task, and make test and make lint appear only in isolated tasks.
- **Evidence:** "Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own." (.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:306, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-8, R2-7, F9, INV-011.
- **Default remediation:** In the plan Constraints, map each task to its rollout slice (as prose or a table, with no numbered lines) and require `make test`, `make lint` and `make verify-sync` to pass at the end of each slice. A slice becomes its own commit only when the run's operator allows per-slice commits (`--commit-tasks`); otherwise all slices end in one commit after the last slice. Do not impose one commit per task.

### Finding M-08: The retry-diff half of the managed-run test is missing

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:194
- **Mapped task:** see the claim (R1-10, R2-10 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** The managed-run fixture covers only the 5,000-line pytest log; the 20,000-line retry-diff half of AC-09 and the brief citing only summary paths are not tested. Task 13 adds wording and survival tests but not this behavioural case.
- **Evidence:** "A new managed-run fixture test: Q6 writes a 5,000-line pytest log and the ledger complete line cites only the summary path" (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:194, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-10, R2-10.
- **Default remediation:** In the retry task (old Task 13, new Task 11), require extending the managed-run fixture of the old Task 12 (new Task 10) with a retry step 2 that produces a 20,000-line attempt diff, and assert that the brief cites only `attempt-<k>.md`, that the cited summary is refused for moving, and that the package stage plan succeeds.

### Finding M-09: The `--limits` option of `check` is in no task

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:65
- **Mapped task:** see the claim (R1-11, F7 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** The design synopsis gives `check` an optional `--limits <file>` argument, but Task 6 defines only `--staged` and `--range`, and no task implements, validates or tests the limits file.
- **Evidence:** "superclaude evidence check   --staged | --range <a>...<b> [--limits <file>]" (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:65, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-11, F7.
- **Default remediation:** In Task 6, add the optional `--limits <file>` argument to `check`, define its validation and its precedence over the defaults, and add command tests for a valid and an invalid limits file.

### Finding M-10: `check` has no input for files that are written but not staged

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:105
- **Mapped task:** see the claim (R1-1 in the reviewer cards)
- **Grade:** Blocking(Decision)
- **Claim:** Tasks 12 and 13 need `superclaude evidence check` on files the task wrote but has not staged, while Task 6 defines only `--staged` and `--range`. The implement protocol stages nothing before its Q7 step and forbids `git add` for the Q2 snapshot, so the required check has no defined invocation.
- **Evidence:** "`check --staged` and `check --range <a>...<b>` call the pure policy and exit 0 allow, 1 refuse, 2 cannot decide." (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:105, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-1.
- **Default remediation:** In Task 6, define and implement an explicit work-tree-file input for `check`, name that invocation in the old Tasks 12 and 13 (new Tasks 10 and 11), and test an unstaged bulky file.

### Finding M-11: Task 9 drops two design rules of the stage-plan check

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:49-50
- **Mapped task:** see the claim (R2-11 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** Task 9 omits two design rules for the stage-plan check: a path in `commit_paths` that is absent or a directory is skipped, and the refusal detail is capped at `LIST_CAP`.
- **Evidence:** "A path in `commit_paths` that is absent or a directory is skipped by this check (other rules own it)." (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:49-50, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R2-11.
- **Default remediation:** In the stage-planner task (old Task 9, new Task 12), append both design sentences (an absent or directory path is skipped; the detail is capped at `LIST_CAP` refusal lines) and add one test for a deleted path and one for more than `LIST_CAP` hits.

### Finding M-18: A frozen command-roster test fails when Task 6 registers `evidence`

- **Location:** tests/cli/test_cli_registration.py:32-33
- **Mapped task:** see the claim (INV-014 in the reviewer cards)
- **Grade:** Blocking(Missing)
- **Claim:** A frozen test of the top-level command roster fails as soon as Task 6 registers the new `evidence` command, and no task or repair names an update to it. `make test` goes red at Task 6 unless the roster test is updated.
- **Evidence:** "adding, removing or renaming a top-level command must force a deliberate test update" (tests/cli/test_cli_registration.py:32-33, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources INV-014.
- **Default remediation:** In Task 6, name the update of `tests/cli/test_cli_registration.py` (add 'evidence' to `EXPECTED_TOP_LEVEL_COMMANDS`) in the same task that registers the command, so `make test` stays green.

### Finding M-19: Task 1 on this repository's real data

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:31
- **Mapped task:** see the claim (INV-015, INV-010 in the reviewer cards)
- **Grade:** Blocking(Decision)
- **Claim:** On this repository's real data Task 1 likely falls through its own stop rule: the tracked `.dev/` tree holds 51,634 files, with files up to 46,353,874 bytes and 26,634,781 bytes, and the script's raw-role filter does not exclude `.jsonl` or `.json`. The generic limit and E3 would be derived above 26 MB, or the script stops with a non-zero exit, and the plan defines no path after a stop while Tasks 2 to 17 all follow Task 1.
- **Evidence:** "excludes raw-role files (names ending `.log`, starting `gate-`, matching `t*-lc*`" (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:31, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources INV-015, INV-010.
- **Default remediation:** In Task 1, state a raw-role rule for `.jsonl`, `.json` and archive files, and a named stop path (report to the owner) for the case where a limit cannot be derived; E3 and E5 name a sample source or a stop.

### Finding M-20: This run's own raw evidence reaches the end commit

- **Location:** src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:33
- **Mapped task:** see the claim (INV-002, INV-009 in the reviewer cards)
- **Grade:** Blocking(Decision)
- **Claim:** [INFERRED] The run that executes the repaired plan reads the installed protocol (byte-equal to src today), so the whole run writes raw gate and retry logs into the package artifacts folder, and the one final commit stages them. The repaired plan's own guard then refuses that commit. No finding covers the plan's own raw artifacts at the single end commit.
- **Evidence:** "Task-owned evidence and delegate output live under `<pkg>/artifacts/`" (src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:33, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources INV-002, INV-009.
- **Default remediation:** In the closing task (Task 17), state how this run's own raw evidence reaches the end commit compliant: convert each raw log with `capture --from` before the commit, or state that the pre-commit hook is not installed in this run.

### Finding M-12: Task 3 states the carriage-return rule wrongly

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:62
- **Mapped task:** see the claim (R1-9, R2-8, F6 in the reviewer cards)
- **Grade:** Medium
- **Claim:** Task 3 says 'the summary holds no tab-free CR'; the requirement's rule is that a CR before LF is dropped and any other lone CR is written as the two characters `\r`. The phrase is a defect, but Task 5 already requires 'CR and final-line-feed handling' and the cited rule sits in the requirements (judge ruling: Medium, downgraded from both cards' Blocking(Decision)).
- **Evidence:** "the summary holds no tab-free CR." (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:62, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R1-9, R2-8, F6. Dissent: Variant B holds Blocking(Missing) for the byte rule itself: the rule is in no task, and 'CR and final-line-feed handling' in Task 5 names the topic, not the behaviour (rounds/r2-advocate-B.md, Remaining disagreements 1). Variant B agrees Medium for the Task 3 phrase.
- **Default remediation:** In Task 3, replace 'the summary holds no tab-free CR' with the rule that a CR before LF is dropped and any other lone CR is written as the two characters `\r`, and add a Task 5 acceptance case for a CRLF line and one for a lone CR.

### Finding M-13: Task 15 has no stop rule if the branch's own history is refused

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:240
- **Mapped task:** see the claim (R2-9, F11, INV-009 in the reviewer cards)
- **Grade:** Medium
- **Claim:** [INFERRED] Task 15 requires that the CI job 'passes on the current branch history' but gives no stop rule if the range check refuses a commit already on the branch, and history rewrite is forbidden. This branch has no commit ahead of origin/integration today, so that acceptance passes vacuously; the real exposure is the one new commit, whose staged set holds the untracked brainstorm folder (it contains a 149,366-byte file). Conditional: it depends on the limits Task 1 sets.
- **Evidence:** "The CI job passes on the current branch history, shown by running the same command locally" (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:240, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R2-9, F11, INV-009.
- **Default remediation:** In Task 15, state what happens when the range check refuses a blob committed earlier on this branch (record the refusal and stop for the owner), or have every earlier task route its evidence through `capture` once Task 6 has landed. Word the stop rule without numbered lines, REQ ids or a `.dev/tasks/to-do/` path (RC-2); see M-20 for the end commit.

### Finding M-14: The policy lookup order and the missing-policy stop are untested

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:105
- **Mapped task:** see the claim (R2-12, F12, INV-003 in the reviewer cards)
- **Grade:** Medium
- **Claim:** [INFERRED] No acceptance line tests the policy lookup order (installed copy, project synced copy, checkout source folder) or the `E-EVIDENCE-POLICY-MISSING` stop in Task 6. The stage-plan check imports the policy beside it while `check` loads the installed copy first, so the guards can apply different rules, and the base directory of 'project' and 'checkout' is never named.
- **Evidence:** "then in the checkout source folder `src/superclaude/skills/sc-git-protocol/scripts/` as the labelled last fallback, and stops with `E-EVIDENCE-POLICY-MISSING` when none exists" (.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:105, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R2-12, F12, INV-003.
- **Default remediation:** Add Task 6 acceptance lines with HOME pointing at an empty temporary folder that show the lookup order and that `E-EVIDENCE-POLICY-MISSING` exits nonzero and writes nothing. State the base directory of 'project' and 'checkout' (the plan names none today) and run the lookup tests in a temporary repository with the home folder pointed at a temporary folder.

### Finding M-21: Task 7 names no test update for the worktrees command text

- **Location:** src/superclaude/commands/worktrees.md:17
- **Mapped task:** see the claim (INV-013 in the reviewer cards)
- **Grade:** Medium
- **Claim:** `src/superclaude/commands/worktrees.md` line 17 states the old save rule (at most 200 files per package), which Task 7 contradicts for the spool unit, and a wording test reads that file. Task 7 lists only `tests/worktree_cleanup/test_save_limit.py` for updates, so rewording the command text or the worker contract can turn `make test` red.
- **Evidence:** "A save writes at most 200 files per package" (src/superclaude/commands/worktrees.md:17, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources INV-013.
- **Default remediation:** In Task 7, list `src/superclaude/commands/worktrees.md` (line 17, the 200-file save rule) and `tests/commands/test_worktrees_command.py` as files to update, and run that test against the reworded text.

### Finding M-15: Two `-qq` mentions are not named in Task 8

- **Location:** (no single location: see the plan tasks named in the claim)
- **Mapped task:** see the claim (F4 in the reviewer cards)
- **Grade:** Note
- **Claim:** Task 8 omits two `-qq` mentions: the documentation example at docs/developer-guide/test-suite-and-ci.md line 89, and one test (tests/ci_support/test_selection_check.py lines 661 to 673) that uses double-quiet collection but reads the generated record, not printed test names.
- **Evidence:** (no quoted evidence; the finding rests on the Tier 1 verdicts of both cards)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources F4.
- **Default remediation:** Optional: name the documentation example at docs/developer-guide/test-suite-and-ci.md in Task 8 as a consistency edit and leave the test unchanged.

### Finding M-16: A vacuous clause in Task 9

- **Location:** (no single location: see the plan tasks named in the claim)
- **Mapped task:** see the claim (F8 in the reviewer cards)
- **Grade:** Note
- **Claim:** The clause 'only if not already allowed' for `cat-file -s` in Task 9 is vacuous: vcs_rules.py line 199 already allows both `-s` and `--batch-check` for cat-file.
- **Evidence:** (no quoted evidence; the finding rests on the Tier 1 verdicts of both cards)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources F8.
- **Default remediation:** Optional: drop the clause 'only if not already allowed' from the stage-planner task (old Task 9, new Task 12); no code change is needed.

### Finding M-17: Small gaps in wording and names

- **Location:** (no single location: see the plan tasks named in the claim)
- **Mapped task:** see the claim (R2-coverage-audit in the reviewer cards)
- **Grade:** Note
- **Claim:** Small leads from Variant B's coverage audit: the `E-EVIDENCE-CONFLICT` code is unnamed in Task 4; Task 10 lacks the note that the `HOOK_CLASSES` tuple is not touched; the 'one line per problem' output of both verbs is unspecified; the test file names differ from the design; Task 7's disposable-name clause cannot match a spool path.
- **Evidence:** (no quoted evidence; the finding rests on the Tier 1 verdicts of both cards)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources R2-coverage-audit.
- **Default remediation:** Make five one-line edits: name `E-EVIDENCE-CONFLICT` in Task 4; add a not-touched note for `HOOK_CLASSES` to the repairable-refusal task (old Task 10, new Task 13); state 'one line per problem' for both verbs; align the test file names with the design or note the difference; remove or correct Task 7's disposable-name clause.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Pure policy: rule table, kind registry, summary-header check; stdlib only, no I/O | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:15 | matched Task 2 (containment 0.615) |
| INF-002 | `superclaude evidence` CLI group: `capture` and `check` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:16 | matched Task 6 (containment 1.000) |
| INF-003 | Secret-pattern copy plus parity test | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:17 | matched Task 4 (containment 0.800) |
| INF-004 | stage-plan check over the assembled commit paths | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:18 | matched Task 9 (containment 1.000) |
| INF-005 | candidate-tree re-check | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:19 | unmatched (best Task 9 at 0.500) |
| INF-006 | pre-commit local hook `dev-evidence-guard` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:20 | matched Task 14 (containment 1.000) |
| INF-007 | offline CI job `evidence-guard` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:21 | matched Task 15 (containment 1.000) |
| INF-008 | `/sc:pr-submit` pre-PR range check | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:22 | matched Task 15 (containment 0.800) |
| INF-009 | executor check points before a citation is written | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:23 | matched Task 12 (containment 1.000) |
| INF-010 | archive: spool is one never-droppable unit per owner folder | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:24 | matched Task 7 (containment 1.000) |
| INF-011 | pytest default verbosity | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:26 | matched Task 8 (containment 1.000) |
| INF-012 | Rule order: E4 first (spool path), then E2 (prompt globs), then E1 | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:42 | matched Task 2 (containment 0.700) |
| INF-013 | never carries file content | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:42 | matched Task 2 (containment 1.000) |
| INF-014 | The check adds a new refusal reason `bulky-evidence` with this contract: | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:46 | matched Task 9 (containment 0.714) |
| INF-015 | pathless mode commits the index (line 1357 (V)), so size comes from the index blob | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:49 | matched Task 9 (containment 0.700) |
| INF-016 | The same function runs again in `plan_ledger(..., candidate=True)` over the blobs of `candidate_tree` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:51 | matched Task 9 (containment 0.700) |
| INF-017 | The check reads files only; it never writes | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:52 | matched Task 6 (containment 0.667) |
| INF-018 | `bulky-evidence-cited` is excluded and stays an owner stop. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:58 | unmatched (best Task 4 at 0.400) |
| INF-019 | superclaude evidence check   --staged \| --range <a>...<b> [--limits <file>] | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:65 | matched Task 6 (containment 0.875) |
| INF-020 | `check` returns 0 allow, 1 refuse, 2 cannot decide | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:68 | matched Task 6 (containment 0.889) |
| INF-021 | a missing file STOPs with `E-EVIDENCE-POLICY-MISSING` and never falls back to writing raw output | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:68 | matched Task 6 (containment 0.800) |
| INF-022 | `capture` runs `git check-ignore -q` on the target before the first byte and refuses `spool-not-ignored` otherwise. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:74 | matched Task 4 (containment 0.833) |
| INF-023 | Root `.gitignore` gains `.dev/evidence/` after line 92 with a comment line; lines 85-92 stay as they are. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:74 | matched Task 14 (containment 0.692) |
| INF-024 | Consistency rules in `parse_summary_header`: `complete: no` never with `result: pass` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:88 | matched Task 3 (containment 0.875) |
| INF-025 | A lock file `.dev/evidence/<owner-id>/.<identity>.lock` (create-exclusive) serialises one writer. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:92 | matched Task 4 (containment 0.800) |
| INF-026 | A spool file with no summary is recovered by the next `capture` for the same identity as an `interrupted` summary with `complete: no` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:92 | matched Task 4 (containment 0.909) |
| INF-027 | `split_for_limit` moves that unit to the fixed list | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:96 | matched Task 7 (containment 0.600) |
| INF-028 | The archive log line reports spool files and bytes per owner. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:96 | matched Task 7 (containment 0.889) |
| INF-029 | one sentence naming the `bulky-evidence` reason | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:113 | matched Task 9 (containment 0.600) |
| INF-030 | No primitive names a `src/superclaude/` path (CLAUDE.md rule); skills name `superclaude evidence ...` only. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:115 | matched Task 12 (containment 0.750) |
| INF-031 | Regression gate: `make test`, `make lint`, `make verify-sync`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:126 | matched Task 12 (containment 0.667) |
| INF-032 | no file under `src/superclaude/hooks/` changes | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:131 | matched Task 2 (containment 0.714) |
| INF-033 | the check must run before that cap so a refusal is not masked as `too-many-paths` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:133 | matched Task 9 (containment 0.778) |
| INF-034 | S4 `/sc:implement` and `/sc:workflow` protocol text with pins and mirrors, G0; S5 G2/G2b, G1, G4, then G3; S6 other producers | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:137 | unmatched (best Task 3 at 0.111) |
| INF-035 | Each slice passes `make test`, `make lint`, `make verify-sync` on its own. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:137 | matched Task 2 (containment 0.714) |
| INF-036 | `tests/vcs/test_stage_plan_bulky_evidence.py` (red first | .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:126 | matched Task 9 (containment 0.800) |

Postscript: no inferred row was dropped by the evidence validator (36 of 36 held).

## Repair constraints for the plan reviser

- **RC-1** (INV-004, applies to M-05): Any repaired Task 7 that edits worker or coordinator text carries a `- Start state:` bullet (or an allowed `none` opt-out with file:line).
- **RC-2** (INV-005, applies to every repair): No numbered lines, no REQ id outside `Covers:`, no absolute or `.dev/tasks/to-do/` path in new text.
- **RC-3** (INV-007, applies to every repair): Apply the renumbering (R-A, M-01) last, and name repaired tasks by their new numbers. Number map: old Task 9 becomes 12, old 10 becomes 13, old 11 becomes 9, old 12 becomes 10, old 13 becomes 11; Tasks 1 to 8 and 14 to 17 keep their numbers.

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 97` = 0.03

## Recommendations

### Recommendation R-001: Guard tasks come before the producer tasks

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** Move the old Tasks 9 and 10 (Phase 6) after the old Task 13 (Phase 7) and renumber: old Tasks 11, 12, 13 become Tasks 9, 10, 11 and old Tasks 9, 10 become Tasks 12, 13. Keep every Depends on line, every Task N mention inside task bodies and acceptance lines, and every Covers line consistent with the new numbers. The moved guard task (new Task 12) depends on the last producer task (new Task 11). Do not carry the alternative of making the old Task 9 depend on Task 13: the plan gate allows a Depends on line to name only a lower task number. Apply this renumbering last (RC-3).
- **Verifier:** Read the plan: the stage-planner task is numbered after the last producer-wording task, every `Depends on:` line names a lower number, and the workflow plan gate passes.
- **Linked deviation(s):** M-01
- **Priority:** P0

### Recommendation R-002: Task 15 requires a plugin copy that does not exist

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 15, change 'and its `plugins/superclaude/` copy' to 'and its `plugins/superclaude/` copy where one is tracked (none is today)', and make the 'both skill copies are byte-identical' part of the acceptance line conditional on a tracked copy.
- **Verifier:** Grep the plan for `byte-identical` in Task 15: it is conditional on a tracked copy.
- **Linked deviation(s):** M-02
- **Priority:** P0

### Recommendation R-003: The git skill's own text is edited by no task

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In the stage-planner task (old Task 9, new Task 12) add an edit of `src/superclaude/skills/sc-git-protocol/refs/commit.md` and `src/superclaude/skills/sc-git-protocol/SKILL.md`, each with the one sentence naming the `bulky-evidence` reason, copy both byte-identically to their tracked plugin mirrors, and add a wording test.
- **Verifier:** Grep the plan for `sc-git-protocol/refs/commit.md`: a task edits it, with its tracked mirror.
- **Linked deviation(s):** M-03
- **Priority:** P0

### Recommendation R-004: Task 1 measures only part of the limits the later tasks read

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 1, make the script derive and print every limit the later tasks read (the summary cap of each kind, the E2 margin, the E3 limit for any `.dev/` file, the E5 range budget and the generic limit, besides the per-kind decision-file limits) and add an acceptance line that all of them appear in the limits file Task 1 writes. Give each output either a derived number or an explicit insufficient-samples stop, and have E3 and E5 name their sample source (the package artifacts folders hold no samples for them). In Task 2, copy every printed number into the module limit table.
- **Verifier:** Run the Task 1 script: its table lists every limit Tasks 2 and 5 read, each with a number or an insufficient-samples stop.
- **Linked deviation(s):** M-04
- **Priority:** P0

### Recommendation R-005: The backup-ownership handoff is missing

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 7, add worker final-handoff and coordinator-follow-up text changes with acceptance checks for four backup states (local-only, pending, failed and verified): the worker reports local-only backup status and owner, the coordinator records it, surfaces a pending or failed archive to the person and clears it only after archive verification. Add the reader rule that a reader whose raw bytes are gone returns `unavailable`, never `pass`, and a wording test for each change. Constraint RC-1 applies: Task 7 then carries a `- Start state:` bullet.
- **Verifier:** Grep Task 7 for `unavailable` and `- Start state:`; the wording tests for the worker and coordinator text pass.
- **Linked deviation(s):** M-05
- **Priority:** P0

### Recommendation R-006: No test that the archive lists the spool members

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 7, extend the 250-file archive test (or add an acceptance line) to assert that `saved-paths.txt` of an archive with an ignored spool lists every protected spool member with its original path, and that the task stops and reports if it does not.
- **Verifier:** Grep the plan for `saved-paths`; the archive test asserts each spool member is listed.
- **Linked deviation(s):** M-06
- **Priority:** P0

### Recommendation R-007: Per-slice checks and commits are not in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In the plan Constraints, map each task to its rollout slice (as prose or a table, with no numbered lines) and require `make test`, `make lint` and `make verify-sync` to pass at the end of each slice. A slice becomes its own commit only when the run's operator allows per-slice commits (`--commit-tasks`); otherwise all slices end in one commit after the last slice. Do not impose one commit per task.
- **Verifier:** Read the Constraints: a task-to-slice map and the three checks at each slice end, with a named commit owner.
- **Linked deviation(s):** M-07
- **Priority:** P0

### Recommendation R-008: The retry-diff half of the managed-run test is missing

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In the retry task (old Task 13, new Task 11), require extending the managed-run fixture of the old Task 12 (new Task 10) with a retry step 2 that produces a 20,000-line attempt diff, and assert that the brief cites only `attempt-<k>.md`, that the cited summary is refused for moving, and that the package stage plan succeeds.
- **Verifier:** Grep the plan for `20,000-line`; the managed-run fixture covers the retry step.
- **Linked deviation(s):** M-08
- **Priority:** P0

### Recommendation R-009: The `--limits` option of `check` is in no task

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 6, add the optional `--limits <file>` argument to `check`, define its validation and its precedence over the defaults, and add command tests for a valid and an invalid limits file.
- **Verifier:** Grep Task 6 for `--limits`; command tests cover a valid and an invalid file.
- **Linked deviation(s):** M-09
- **Priority:** P0

### Recommendation R-010: `check` has no input for files that are written but not staged

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 6, define and implement an explicit work-tree-file input for `check`, name that invocation in the old Tasks 12 and 13 (new Tasks 10 and 11), and test an unstaged bulky file.
- **Verifier:** Grep Tasks 6 and the two executor tasks for a work-tree input; a test uses an unstaged bulky file.
- **Linked deviation(s):** M-10
- **Priority:** P0

### Recommendation R-011: Task 9 drops two design rules of the stage-plan check

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In the stage-planner task (old Task 9, new Task 12), append both design sentences (an absent or directory path is skipped; the detail is capped at `LIST_CAP` refusal lines) and add one test for a deleted path and one for more than `LIST_CAP` hits.
- **Verifier:** Grep the stage-planner task for `LIST_CAP` and for the skip of an absent or directory path; two tests exist.
- **Linked deviation(s):** M-11
- **Priority:** P0

### Recommendation R-012: A frozen command-roster test fails when Task 6 registers `evidence`

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 6, name the update of `tests/cli/test_cli_registration.py` (add 'evidence' to `EXPECTED_TOP_LEVEL_COMMANDS`) in the same task that registers the command, so `make test` stays green.
- **Verifier:** Grep Task 6 for `tests/cli/test_cli_registration.py`; `uv run pytest tests/cli/test_cli_registration.py` passes.
- **Linked deviation(s):** M-18
- **Priority:** P0

### Recommendation R-013: Task 1 on this repository's real data

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 1, state a raw-role rule for `.jsonl`, `.json` and archive files, and a named stop path (report to the owner) for the case where a limit cannot be derived; E3 and E5 name a sample source or a stop.
- **Verifier:** Grep Task 1 for `.jsonl` and for a named stop path.
- **Linked deviation(s):** M-19
- **Priority:** P0

### Recommendation R-014: This run's own raw evidence reaches the end commit

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In the closing task (Task 17), state how this run's own raw evidence reaches the end commit compliant: convert each raw log with `capture --from` before the commit, or state that the pre-commit hook is not installed in this run.
- **Verifier:** Read Task 17: it says how this run's raw evidence is made compliant before the end commit.
- **Linked deviation(s):** M-20
- **Priority:** P0

### Recommendation R-015: Task 3 states the carriage-return rule wrongly

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 3, replace 'the summary holds no tab-free CR' with the rule that a CR before LF is dropped and any other lone CR is written as the two characters `\r`, and add a Task 5 acceptance case for a CRLF line and one for a lone CR.
- **Verifier:** Grep Task 3 for `tab-free`: no match; the CR rule and two Task 5 cases are present.
- **Linked deviation(s):** M-12
- **Priority:** P1

### Recommendation R-016: Task 15 has no stop rule if the branch's own history is refused

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 15, state what happens when the range check refuses a blob committed earlier on this branch (record the refusal and stop for the owner), or have every earlier task route its evidence through `capture` once Task 6 has landed. Word the stop rule without numbered lines, REQ ids or a `.dev/tasks/to-do/` path (RC-2); see M-20 for the end commit.
- **Verifier:** Read Task 15: it states what happens when the range check refuses an earlier blob of the branch.
- **Linked deviation(s):** M-13
- **Priority:** P1

### Recommendation R-017: The policy lookup order and the missing-policy stop are untested

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** Add Task 6 acceptance lines with HOME pointing at an empty temporary folder that show the lookup order and that `E-EVIDENCE-POLICY-MISSING` exits nonzero and writes nothing. State the base directory of 'project' and 'checkout' (the plan names none today) and run the lookup tests in a temporary repository with the home folder pointed at a temporary folder.
- **Verifier:** Read Task 6's acceptance lines: lookup order with sentinel copies and the `E-EVIDENCE-POLICY-MISSING` stop with an empty home folder.
- **Linked deviation(s):** M-14
- **Priority:** P1

### Recommendation R-018: Task 7 names no test update for the worktrees command text

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** In Task 7, list `src/superclaude/commands/worktrees.md` (line 17, the 200-file save rule) and `tests/commands/test_worktrees_command.py` as files to update, and run that test against the reworded text.
- **Verifier:** Grep Task 7 for `tests/commands/test_worktrees_command.py`.
- **Linked deviation(s):** M-21
- **Priority:** P1

### Recommendation R-019: Two `-qq` mentions are not named in Task 8

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** Optional: name the documentation example at docs/developer-guide/test-suite-and-ci.md in Task 8 as a consistency edit and leave the test unchanged.
- **Verifier:** Re-read Task 8 and the two mentions.
- **Linked deviation(s):** M-15
- **Priority:** P2

### Recommendation R-020: A vacuous clause in Task 9

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** Optional: drop the clause 'only if not already allowed' from the stage-planner task (old Task 9, new Task 12); no code change is needed.
- **Verifier:** Re-read Task 9's last clause.
- **Linked deviation(s):** M-16
- **Priority:** P2

### Recommendation R-021: Small gaps in wording and names

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md
- **Change:** Make five one-line edits: name `E-EVIDENCE-CONFLICT` in Task 4; add a not-touched note for `HOOK_CLASSES` to the repairable-refusal task (old Task 10, new Task 13); state 'one line per problem' for both verbs; align the test file names with the design or note the difference; remove or correct Task 7's disposable-name clause.
- **Verifier:** Re-read Tasks 4, 7 and 10 for the five small edits.
- **Linked deviation(s):** M-17
- **Priority:** P2

