persona: qa
model_class: opus
model: claude-gw-tier1a
reviewer_model_self_report: Claude, served as claude-gw-tier1a through the gateway (reviewer 2, persona qa)
findings:
  - id: R2-1
    grade: Blocking(Missing)
    claim: Task 1 measures only a limit for each evidence kind. It never measures the summary caps, the E2 margin, the E3 size limit or the E5 range budget, and it does not record the numbers in the plan, although slice S0 of the requirements asks for all of these. Tasks 2 and 5 still read those values from "the result of Task 1", and the plan's own constraint forbids guessing them.
    citations:
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 308, line_end: 308, quote: "Set each summary cap, each kind limit, the generic decision-file limit, E2's margin, E3 and the E5 range budget, and record the numbers in the plan."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 31, line_end: 31, quote: "It derives a limit for each kind above that kind's maximum non-raw example"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 24, line_end: 24, quote: "Limits for each evidence kind come from the measurement of the first task, never from a guess"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 92, line_end: 92, quote: "Caps come from the table of Task 2."}
    affected_action: The executor of Tasks 2 and 5 has no measured value for E2, E3, E5 or the summary caps. It must either invent them, which breaks the constraint on line 24, or stop.
    fix: In Task 1, require the script to derive and print the summary cap for each kind, the E2 margin, the E3 limit for any .dev/ file and the E5 range budget, add an acceptance line checking that all of them appear in ./artifacts/limits.md, and state that Task 2 copies those numbers into the module table.
  - id: R2-2
    grade: Blocking(Decision)
    claim: The plan wires the stage-plan guard (Task 9) and the repairable refusal (Task 10) before the protocol wording of Tasks 11 to 13. The spec and the requirements put the guard wiring (S5) after the /sc:implement and /sc:workflow wording (S4), and give the reason for that order.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md, line_start: 137, line_end: 137, quote: "S4 `/sc:implement` and `/sc:workflow` protocol text with pins and mirrors, G0; S5 G2/G2b, G1, G4, then G3"}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 313, line_end: 313, quote: "It comes after S4 so that in-flight runs get the helper before they get the refusal."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 146, line_end: 146, quote: "Depends on: Task 3"}
    affected_action: Running the tasks in number order lands the commit-planner refusal while every producer, this run's executor included, still writes raw evidence under the old wording.
    fix: Move Tasks 9 and 10 after Task 13 (renumber them, or make Task 9 depend on Task 13), so that Phase 6 comes after Phase 7.
  - id: R2-3
    grade: Blocking(Decision)
    claim: Task 15 edits a plugins/superclaude/ copy of the pr-submit skill, and its acceptance line requires both copies to be byte-identical. No such copy exists. plugins/superclaude/skills holds only confidence-check, sc-closeout, sc-git, sc-implement, sc-recommend, sc-spec-panel-stoprule and sc-workflow.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 233, line_end: 233, quote: "Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (the Wave 0 pre-PR checks near line 328) and its `plugins/superclaude/` copy"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 239, line_end: 239, quote: "A wording test shows the pr-submit pre-PR text names the range check and the stop code, and both skill copies are byte-identical."}
      - {path: .dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/artifacts/verify_refs.out, line_start: 64, line_end: 64, quote: "NOT-TRACKED-IN-PLUGINS skills/sc-pr-submit-protocol/SKILL.md"}
    affected_action: The executor either creates a new, untracked plugin mirror that is outside scope, or cannot meet the acceptance line.
    fix: In Task 15, change "and its `plugins/superclaude/` copy" to "and its `plugins/superclaude/` copy where one is tracked (none is today)", and drop "both skill copies are byte-identical" from the acceptance line.
  - id: R2-4
    grade: Blocking(Missing)
    claim: The spec names a sentence for the bulky-evidence refusal reason in the git skill's refs/commit.md and SKILL.md. No task edits either file. Task 9 touches only that skill's scripts/ folder.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md, line_start: 113, line_end: 113, quote: "| `skills/sc-git-protocol/refs/commit.md` and `SKILL.md` | one sentence naming the `bulky-evidence` reason |"}
      - {path: .dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/artifacts/verify_refs.out, line_start: 54, line_end: 55, quote: "tracked skills/sc-git-protocol/refs/commit.md"}
    affected_action: The git skill's own text never names the new refusal reason, so an agent that reads a stage-plan refusal there gets no explanation.
    fix: Add to Task 9 (or Task 10) an edit of src/superclaude/skills/sc-git-protocol/refs/commit.md and SKILL.md, plus their tracked plugin copies, with the one sentence, and a wording test.
  - id: R2-5
    grade: Blocking(Missing)
    claim: The backup-ownership handoff is absent. The spec's sequence and requirement FR-027 (part of slice S2) say the worker reports its backup status, the coordinator records and surfaces a pending or failed archive, and a reader whose raw bytes are gone returns `unavailable`. No task changes any worker or coordinator text or any reader. Task 7 turns all of this into one sentence in the archive log.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md, line_start: 122, line_end: 122, quote: "4. Worktree end: `/sc:worktrees archive` saves the spool as one unit (A1); the coordinator tracks a pending or failed archive."}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 273, line_end: 273, quote: "The worker reports local-only backup status and owner in its final handoff; the coordinator records it, surfaces a failed or pending archive to the person and clears it only after archive verification"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 129, line_end: 129, quote: "a pending or failed backup blocks retire and never a valid summary commit, stated in the archive log text."}
    affected_action: A spool whose archive is pending or has failed is never tracked or surfaced to the person, so REQ-1591002 ("archived and backed up") rests on log wording only.
    fix: Add a task, or extend Task 7, that edits the worker final-handoff text and the coordinator text so they report, record and clear backup status, adds the `unavailable` reader rule, and adds wording tests for each.
  - id: R2-6
    grade: Blocking(Missing)
    claim: The requirements ask for a test confirming that `saved-paths.txt` lists each spool member, and the spec leaves that as an open fact. No task checks it, so nothing shows that a summary's `raw:` pointer can be resolved from the archive.
    citations:
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 314, line_end: 314, quote: "plus a test confirming that `saved-paths.txt` lists spool members."}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 86, line_end: 86, quote: "A reader finds the file by its path in `saved-paths.txt` of the PR's archive folder and confirms it by SHA-256."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md, line_start: 141, line_end: 141, quote: "whether `saved-paths.txt` lists each member of `ignored.tar.gz`"}
    affected_action: The claim that committed summaries "point to the full evidence" (REQ-1591002) ships with no check.
    fix: Add an acceptance line to Task 7 showing that `saved-paths.txt` of an archive with an ignored spool lists every spool member path, and that the task stops and reports if it does not.
  - id: R2-7
    grade: Blocking(Decision)
    claim: Every slice is supposed to be its own commit that passes make test, make lint and make verify-sync. The plan requires only sync-dev and verify-sync for each task, and runs make test and make lint only in Tasks 8 and 17.
    citations:
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 306, line_end: 306, quote: "Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 19, line_end: 19, quote: "Run `make sync-dev` and `make verify-sync` before a task is complete."}
    affected_action: An intermediate slice can be committed with failing tests or lint, which the rollout rule forbids.
    fix: In the plan Constraints (line 19), add "and `make test` and `make lint` pass" to the rule that applies to every task.
  - id: R2-8
    grade: Blocking(Decision)
    claim: Task 3 states a rule, "no tab-free CR", that has no source and cannot be tested. The real rule (a CR before LF is dropped, any other lone CR is written as the two characters \r) appears in no task, so Task 5's "CR handling" acceptance line can pass with the wrong behaviour.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 62, line_end: 62, quote: "the file ends with exactly one line feed; the summary holds no tab-free CR."}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 107, line_end: 107, quote: 'except that a CR before LF is dropped and any other lone CR is written as the two characters `\r`'}
    affected_action: The parser and the summarizers each make up their own CR behaviour, so citations to kept lines can stop matching the raw lines.
    fix: In Task 3, replace "the summary holds no tab-free CR" with the rule from requirements line 107, and add a Task 5 acceptance case for a CRLF line and for a lone CR.
  - id: R2-9
    grade: Medium
    claim: Task 15's acceptance line "passes on the current branch history" may be impossible to meet. The range check reads every blob introduced by every commit on the branch, history rewrite is forbidden, and Tasks 1 to 10 run under the old wording, which writes raw .log evidence under <pkg>/artifacts/. Rule E1 and rule E3 can therefore refuse commits that are already on the branch.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 240, line_end: 240, quote: "The CI job passes on the current branch history, shown by running the same command locally"}
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 254, line_end: 254, quote: "`--range <a>...<b>` checks every introduced commit's added or modified blobs"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 23, line_end: 23, quote: "No git history rewrite, no new storage service, no network call from the new code."}
    affected_action: The executor reaches Task 15 with a refused range and has no allowed repair. consumer-unknown for which limits Task 1 sets.
    fix: In Task 15, state what happens when the range refuses a file committed earlier on this branch (record it and stop for the owner), or have every earlier task route its evidence through capture once Task 6 has landed.
  - id: R2-10
    grade: Medium
    claim: Acceptance criterion AC-09 also covers the retry path (a 20,000-line attempt diff, with the brief citing only summary paths). The plan's fixture covers only the Q6 pytest log.
    citations:
      - {path: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md, line_start: 298, line_end: 298, quote: "and whose retry step 2 produces a 20,000-line attempt diff: the ledger `complete` line and the brief cite only summary paths"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 194, line_end: 194, quote: "A new managed-run fixture test: Q6 writes a 5,000-line pytest log and the ledger complete line cites only the summary path"}
    affected_action: The way Task 13 writes the retry diff and the brief citations through capture has no behaviour test.
    fix: Add a Task 13 acceptance line that extends the Task 12 fixture with a retry step 2 producing a 20,000-line attempt diff, and asserts that the brief cites only attempt-<k>.md.
  - id: R2-11
    grade: Medium
    claim: Task 9 leaves out two rules the spec gives for the stage-plan check. A path that is absent or is a directory is skipped, and the detail is capped at LIST_CAP refusal lines.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md, line_start: 49, line_end: 50, quote: "A path in `commit_paths` that is absent or a directory is skipped by this check (other rules own it)."}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 148, line_end: 148, quote: 'A hit returns `_empty_plan("refused", "bulky-evidence", detail, head, skipped_list)` with one refusal line per hit.'}
    affected_action: The executor may fail with an error on a deleted path in commit_paths, or produce an unbounded detail field.
    fix: Append both spec sentences to Task 9 and add one test for a deleted path and one for more than LIST_CAP hits.
  - id: R2-12
    grade: Medium
    claim: The stage-plan check imports the policy module that sits next to it, while `superclaude evidence check` loads the installed copy first. The pre-commit, pull-request and stage-plan guards can therefore apply different rules. No acceptance line tests the lookup order or the E-EVIDENCE-POLICY-MISSING stop.
    citations:
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 105, line_end: 105, quote: "then in the checkout source folder `src/superclaude/skills/sc-git-protocol/scripts/` as the labelled last fallback, and stops with `E-EVIDENCE-POLICY-MISSING` when none exists"}
      - {path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md, line_start: 148, line_end: 148, quote: "import the policy beside `vcs_rules`"}
    affected_action: An outdated installed copy decides the pre-commit hook, and tests that do not isolate HOME load whatever copy that machine has installed.
    fix: Add Task 6 acceptance lines with HOME pointing at an empty temporary folder, showing the lookup order and that E-EVIDENCE-POLICY-MISSING exits nonzero and writes nothing.
t1_findings_verdicts:
  - {id: F1, verdict: agree, your_grade: Blocking(Decision), evidence: "Glob plugins/superclaude/skills/*/SKILL.md lists no sc-pr-submit-protocol; plan line 233 asks for the copy and line 239 requires byte identity; verify_refs.out:64."}
  - {id: F2, verdict: agree, your_grade: Blocking(Missing), evidence: "source.md:113 names refs/commit.md and SKILL.md; Grep of the plan for refs/commit.md or sc-git-protocol/SKILL finds nothing; verify_refs.out:54-55 shows both have tracked plugin copies."}
  - {id: F3, verdict: agree, your_grade: Blocking(Decision), evidence: "source.md:137 order S4 then S5; merged-requirements.md:313 gives the reason; plan line 146 Task 9 depends only on Task 3 and is numbered before Tasks 11 to 13."}
  - {id: F4, verdict: agree, your_grade: Note, evidence: "Grep -qq: tests/ci_support/test_selection_check.py:661 reads record.json (lines 672-673), not stdout; docs/developer-guide/test-suite-and-ci.md:89 is an argument example only."}
  - {id: F5, verdict: agree, your_grade: Blocking(Missing), evidence: "merged-requirements.md:314 and :86 ask for the saved-paths test; source.md:141 leaves it open; Grep of the plan for saved-paths finds nothing."}
  - {id: F6, verdict: regrade, your_grade: Blocking(Decision), evidence: "Plan line 62 'no tab-free CR'; the actual rule is at merged-requirements.md:107 and appears in no task, so Task 5's CR acceptance line can pass with wrong behaviour."}
  - {id: F7, verdict: regrade, your_grade: Medium, evidence: "source.md:65 shows [--limits <file>]; the plan has no --limits (Grep). It is a real interface gap, but no named task or check rests on it."}
  - {id: F8, verdict: agree, your_grade: Note, evidence: "vcs_rules.py:199 already allows -s and --batch-check for cat-file; the 'only if not already allowed' clause at plan line 148 does nothing."}
  - {id: F9, verdict: regrade, your_grade: Blocking(Decision), evidence: "merged-requirements.md:306 requires every slice to be its own commit passing test, lint and verify-sync; plan line 19 requires only sync-dev and verify-sync, so a red intermediate commit is allowed."}
  - {id: F10, verdict: agree, your_grade: Note, evidence: "Checked against verify_refs.out: vcs_plan.py 1312 commit_paths, 1317 LIST_CAP, 1856 _tree_with, 2349 _retry_decision; worktree_cleanup 77-79, 2966, 4321; commit-step 145 and 152; retry.md 26, 58, 69; implement SKILL.md 140 to 157; .gitignore 85-92; .pre-commit-config 140. Read main.py:627 (estimate_group) and vcs.py:449 (_cmd_stage_plan). All match."}
  - {id: F11, verdict: agree, your_grade: Medium, evidence: "Plan line 240 AC; merged-requirements.md:254 says the range covers every introduced commit; plan line 23 forbids history rewrite. Whether a refusal happens depends on Task 1 limits (inferred)."}
  - {id: F12, verdict: agree, your_grade: Medium, evidence: "Plan line 105 and source.md:68 load the installed copy first; plan line 148 has stage-plan import the copy next to it; plan lines 110-112 do not test the lookup or POLICY-MISSING."}
coverage_audit:
  - "Spec lines 49-50 (skip absent or directory paths; cap detail at LIST_CAP) are not in the matrix and not in Task 9 (R2-11)."
  - "Spec line 122 (the coordinator tracks a pending or failed archive) is not in the matrix and is absent from the plan (R2-5)."
  - "Spec line 92 names the stop code E-EVIDENCE-CONFLICT; Task 4 says 'conflict' and 'stop' but names no code (Note)."
  - "Spec line 58 says the HOOK_CLASSES tuple is not touched; Task 10 does not say so (Note)."
  - "Spec line 68 says both verbs print one line per problem; no task or acceptance line says so (Note)."
  - "Spec line 126 names tests/evidence/test_policy_table.py and test_guard_range.py; the plan uses tests/vcs/test_evidence_policy.py and tests/evidence/test_check.py (Note, form only)."
  - "Requirements line 308 (S0 also sets the E2 margin, E3, E5 and summary caps) is outside the spec-only matrix and missing from Task 1 (R2-1)."
  - "Requirements line 298 (the AC-09 retry half) is outside the matrix and missing (R2-10)."
  - "INF-005 and INF-018 are covered in substance at plan lines 148 and 164; INF-029, INF-035 and INF-019 are false-positive matches, confirmed by Grep of the plan."
  - "Task 7's 'disposable-name exclusion' clause has no effect: not_saved_name (worktree_cleanup.py:2898-2903) matches only .dev/issues/<n>/gate-* names, so it can never match a .dev/evidence/ path (Note)."
notes_from_reviewer: "I did not measure file sizes, because I had no shell. So it is still unchecked whether this branch's own brainstorm transcripts would trip rule E3 and make Task 15 fail (R2-9)."
