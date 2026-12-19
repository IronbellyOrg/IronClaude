<!-- Provenance: produced by /sc:adversarial; Base: Variant 3 -->
# Merged verdict card (base: reviewer card 3, with changes from cards 1 and 2 and the round 1 advocate statements)
<!-- Source: Base (original) -->
reviewer_model_class: claude-gw-tier1a (Claude, large tier) (base card); merged with card 1 (claude-gw-tier1b) and card 2 (claude-gw-tier2)
self_reported_confidence: 0.7 (base card)

Blocking findings: 2 (Deviation 1 and Deviation 2). Both fail closed or do not launch anything unsafe; neither is a Safety finding. No card's "no regressions" line is carried over (see Changes of verdict).

## Per-task verdicts
<!-- Source: Base (original), with the changes marked in each row -->
- T1 | met | none | src/superclaude/cli/issue_watch/cycle.py:1025 (`project_check`); complete.py:38-39 imports `ALLOWED_STATUSES` instead of copying it
- T2 | met | none | docs/designs/issue-watcher-setup.md:189
- T3 | met (value times later removed by R36) | none | src/superclaude/cli/issue_watch/github.py:99-117
- T4 | unverified (base grade "met [INFERRED]"; ledger only, not read) | none | .dev/tasks/done/TASK-WF-requirements-20261119-143917-2/progress.md:10 (ledger only, artifact not read; retired by R36)
- T4a | met | necessary (loader refuses `labels.approval`; see Deviation 6) | github.py:70-75, predicates.py:17-22, cycle.py:248-254
- T5 | withdrawn by R36 | none | github.py:118-121
- T6 | unverified (base grade "met [INFERRED]"; only this line read) | none | docs/designs/issue-watcher-status-pipelines.md:79 (only this line read)
- T7 | met | none | cycle.py:1100-1104, cycle.py:1147-1151
- T8 | met | none | cycle.py:1031-1036, launch.py:48, audit.py:84
<!-- Source: Variant 1 (T9 warning suppression, X-003); base citations kept -->
- T9 | met | drift (Note; see Deviation 8) | cli.py:220-224, cycle.py:268-274, first_run.py:187-190
- T10 | met | drift (Note: stale template header; see Deviation 12) | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:20, :53-62, :2
<!-- Source: Variant 2 (D4 test gap, downgraded from Regression to Note by the plan); base citations kept -->
- T11 | met | drift (Note; see Deviation 7) | src/superclaude/core/WORKER-CONTRACT.md:245, :296, :299; tests/issue_pipeline/test_brief.py:88-94, :97-106
<!-- Source: Base (original) -->
- T12 | met | none (see the advisory gap in Notes) | src/superclaude/cli/issue_pipeline/complete.py:342-424
- T13 | met | none | src/superclaude/hooks/scripts/launch-level-guard.sh:10, :455, :665-666, :777, :802, :815; plugin mirror :10, :665, :777
- T14 | met | none | src/superclaude/cli/issue_pipeline/cli.py:226-260, WORKER-CONTRACT.md:301
- T15 | partly unverified (base grade "met [partly INFERRED]") | none | issue_pipeline/cli.py:434-436, github.py:201-220
- T16 | met | none | cycle.py:276-278, issue_pipeline/cli.py:442-446 (see Deviation 1: the statement that the hand-written config stays valid does not hold for the host config)
- T17 | met | none | src/superclaude/cli/issue_watch/defaults.py:102-149
- T18 | met | none | src/superclaude/cli/issue_watch/repos.py:106-144
- T19 | met | none | src/superclaude/cli/issue_watch/generate.py:192-285
- T20 | met | none | src/superclaude/cli/issue_watch/repo_init.py:93-147
- T21 | met | none | src/superclaude/cli/issue_watch/first_run.py:125-252
- T22 | unverified (base grade "met [INFERRED]"; cli.py `once` output not read) | none | dispatch.py:96-97 reads the `launched:` and `attempted:` lines (cli.py `once` output not read)
<!-- Source: Variant 2 (D1, D2, D3) and Variant 3 (Deviation 2), per advocates 1, 2 and 3; base citation kept -->
- T23 | partially | regression (Medium-High; Deviation 3: signal-killed child) and drift (Medium; Deviation 4: the 270 s cap; Deviation 5: fractional-second `since`) | dispatch.py:398 (the 270 s cap only stops new children from starting); dispatch.py:318, :447-450 and runner.py:122-129 (signal-killed child); dispatch.py:316 and :53 (each child gets 255 s); dispatch.py:404-439 (no recheck after setup); dispatch.py:229, :359, record.py:292, predicates.py:57 (fractional-second `since`)
- T24 | met | none | dispatch.py:269-304, :441-446
- T25 | met | none | issue_watch/cli.py:432-518 (exit 1 for an unhealthy child, cli.py:422-423, is a Note; see Deviation 10)
<!-- Source: Base (original) plus Variant 3 U-003 (host config), confirmed by advocate 3 and a read-only run of check-config -->
- T26 | partially | regression (blocking; Deviation 1: host config, and Deviation 2: runbook) | docs/designs/issue-watcher-setup.md:77, :94, :176, :182, :574, :721; docs/designs/issue-watcher.md:138; /home/coder/.config/superclaude/issue-watch.json:6
<!-- Source: Base (original) -->
- T27 | met | none | docs/designs/issue-watcher-zero-setup-coder-handoff.md:23, :28, :65
<!-- Source: Variant 1 (X-005); base citation kept -->
- T28 | met | drift (Note; Deviation 9) | .dev/releases/backlog/issue-watcher-zero-setup/requirements.md:57 (R31 marked "withdrawn by R36"); requirements.md:42 and :70
<!-- Source: Base (original) -->
- R36 pass | met | none | predicates.py:120-127 (no value-time fields left), github.py:120, WORKER-CONTRACT.md:245, issue-watcher-status-pipelines.md:79, issue-watcher-setup.md:191, issue-watcher.md:966; Grep finds no `value_changed_after`, `status_changed_at` or `pipeline_changed_at` in src or tests

## Changes of verdict from the base card
<!-- Source: Variant 1, Variant 2 and advocate statements; reasons from the plan -->
- T23 (base: partially, drift Note-level): stays "partially", but the class now adds a regression. All three advocates confirmed that a child killed by a signal returns `timed_out=False` with its return code (runner.py:122-129), so `killed` is not set (dispatch.py:318) and the store check at dispatch.py:447-450 is skipped. That violates the task constraint that a killed or timed-out child consumes the launch allowance unless the store proves nothing was pending. The cap finding is kept as a Medium drift and widened (setup and pre-checks are outside the cap; each child gets a full 255 s). The fractional-second brake is added as a Medium drift.
- T26 (base: partially, regression): stays "partially" and a regression, but a second blocking cause is added: the host config /home/coder/.config/superclaude/issue-watch.json:6 carries `labels.approval: issue-watch:approved`, and `check-config` exits 2 `config_invalid`.
- T11 (base: met, none): now met with a drift Note. Card 2 found that test_brief.py:88-94 passes the route in and :97-106 only pins instruction text. All three advocates agreed the judgment is made by the claim worker (an agent), so only rendering and instruction text can be tested in code; card 2's Regression (Medium) is downgraded to a Note.
- T9 (base: met, none): now met with a drift Note. cli.py:220-224 prints `approver_is_launch_account` only when the account is also absent from `approval_excluded_ids`; the task text says to print it whenever the approvers file holds the account. The comment at cli.py:214-215 shows the exclusion was the intent, so a Note.
- T28 (base: met, none): now met with a drift Note: requirements.md:42 (R11 still reads "built" with the old label wording) and :70 (ledger path still `.dev/tasks/to-do/...`).
- T4, T6, T15, T22 (base: "met [INFERRED]"): reported as unverified, not met. Advocates 2 and 3 rejected shared assumption A-003 (a ledger row cannot stand in for an unread file); advocate 1 qualified it. The T26 runbook case shows why: the ledger said done while setup.md still taught label approval.
- Rejected inputs: card 1's "No regressions found" (T23, T26 and the host config were wrong or unchecked); card 2's FAIL with four regressions and three HIGH (severity rejected for its D1 and D3; D2 kept as a finding).

## Deviations
<!-- Source: Variant 3 (U-003), confirmed by advocate 3 and by a read-only run of check-config; plan change 2. NEW; placed first. -->
1. /home/coder/.config/superclaude/issue-watch.json:6 (loader: cycle.py:251-254, defaults at cycle.py:56 and predicates.py:22) | regression | **Blocking.** Affected action: the machine's own watcher config no longer loads. The host file has `"approval": "issue-watch:approved"` under `labels`; the loader raises `config_invalid` for any `labels.approval` other than the pseudo label `issue-field:Approved`. A read-only run of `superclaude issue-watch check-config` on the host exits 2 with `labels.approval is the Approved issue field now (R35); remove the key`. The file is `enabled: false`, but `load_config` runs before that flag matters to `check-config` and `once` (advocate 3). This contradicts the statement of Task 16 that the hand-written config stays valid. Fails closed: nothing launches. Fix: remove the `labels.approval` key from the host config (and run check-config again) before release.
<!-- Source: Base (original) Deviation 1, with the agreement and evidence list from plan change 1 -->
2. docs/designs/issue-watcher-setup.md:721 (with :77, :94, :176, :182, :574) and docs/designs/issue-watcher.md:138 | regression | **Blocking (Decision).** Agreed by all three cards' reviewers after the debate (90 percent); cycle.py:251-254 is the loader side. Affected action: an operator follows the runbook's manual fallback or approves an issue by hand. Line 721 says "The manual commands of sections 2 to 5 remain valid as a fallback". Those sections are not valid now:
   - The example config (:77) and both config tables (setup :94, design :138) still give `labels.approval` the default `issue-watch:approved`. The loader now rejects any `labels.approval` value other than the field's pseudo label, with `config_invalid` (cycle.py:251-254).
   - Steps :176 and :182 and the rule at :574 still tell approvers to add the label `issue-watch:approved`. That label never approves any more (issue-watcher.md:962, the R35 Constraint).
   - The two sections contradict each other (setup :191 and :717 say to set the `Approved` field).
   - Both failures fail closed: no launch happens, so this is not a Safety finding. But an operator who follows the doc never gets a working approval.
   - Fix: rewrite sections 2, 5, 6 and 13 for the `Approved` field, drop the `labels.approval` rows, and correct line 721.
<!-- Source: Variant 2 (D2 / U-001), confirmed by all three advocates; severity per plan change 3 -->
3. src/superclaude/cli/issue_watch/dispatch.py:318 and :447-450, runner.py:122-129 | regression | **Medium (Medium-High per the plan; L3).** A child killed by a signal bypasses the store check. The runner keeps the subprocess return code with `timed_out=False` (runner.py:122-129); `killed` is set only on `timed_out` (dispatch.py:318); the store check runs only if `child.killed` (dispatch.py:447-450). A signal-killed child with a negative return code and no printed launch line can therefore allow a second launch in the same sweep, even if it already wrote a pending entry or started an agent. This violates the plan constraint that a killed or timed-out child consumes the launch allowance unless the store proves nothing was pending (task file :331). The existing "killed" test simulates only a timeout (test_dispatch.py:225-276). Fix: treat signal termination as an uncertain launch outcome and apply the store check; add a negative-return-code case with a newly pending entry.
<!-- Source: Base Deviation 2 merged with Variant 2 D1 and X-007, per plan change 4 -->
4. src/superclaude/cli/issue_watch/dispatch.py:398 | drift | **Medium (owner question, not a defect fix).** Task 23 asks for a "total loop cap 270 seconds". The code only stops starting children after 270 s. The deadline check at :398 runs before config generation (:411), first-run (:417) and `_precheck` (:432), and :439 starts the child with no second check, so setup and pre-checks are not bounded by the cap, and each child gets a full 255 s (:53, :316). A sweep can therefore run about 525 s, past the 5-minute cron tick. The overlap is caught by `flock -n` (handoff :23) and the loop lock (dispatch.py:153-171), so the next tick is skipped, not doubled; nothing is launched twice and the one-launch brake is untouched. docs/designs/issue-watcher.md:950 and the docstring at dispatch.py:14 rewrote the rule to "stops starting children" without a recorded owner decision. The test at test_dispatch.py:288 accepts a 300 s sweep, and retries/T23/notes.md records the overrun without an owner-approved change. Fix: pass `min(CHILD_TIMEOUT_S, remaining time)` to each child and check the deadline after setup, or get an owner ruling that "stops starting" is the intended meaning.
<!-- Source: Variant 2 (D3 / U-002), kept as Medium per plan change 5 -->
5. src/superclaude/cli/issue_watch/dispatch.py:229 | drift | **Medium (narrow).** `since = now()` keeps fractions of a second (dispatch.py:359, :141-142), but stored entry timestamps lose them (record.py:292 calls the whole-second formatter at predicates.py:57). For example, a sweep starting at `00:00:00.500` and a pending entry created at `00:00:00.800` reload as `since=.500` versus `pending_at=.000`, so the new entry looks older than the sweep and a later child may start. It needs a pending entry written in the first second of the sweep, which is unlikely after a child killed at 255 s; the existing test places the entry ten seconds later (test_dispatch.py:229). Fix: compare at compatible precision, or against the pre-child store state; add a fractional-second case.
<!-- Source: Base (original) Deviation 3; risk text updated by Variant 3 U-003 -->
6. src/superclaude/cli/issue_watch/cycle.py:248-254 | necessary | Refusing a `labels.approval` key is needed so that a hand-written config cannot bring label approvals back (R35). The rationale is stated inline in the error message. The risk named in the base card (the host's hand-written config, which Task 16 says "stays valid") has now been checked and is real: see Deviation 1.
<!-- Source: Variant 2 D4 / X-004, downgraded to Note per plan change 6 -->
7. tests/issue_pipeline/test_brief.py:88-94 and :97-106 | drift | **Note.** Task 11's acceptance criterion (task file :194) asks for a test that well-defined and ill-defined issues produce the corresponding route and a recorded reason. The test passes `"design"` and `"brainstorm"` straight to `brief.build`, and the next test only pins instruction text. The Spec judgment is made by the claim worker (an agent), so only rendering and instruction text can be tested in code. Card 2 rated this a Regression (Medium); the plan downgrades it to a Note. Fix: optional concrete input cases for the summary reason.
<!-- Source: Variant 1 Deviation 1 / X-003 -->
8. src/superclaude/cli/issue_watch/cli.py:220-224 | drift | **Note.** The launch-account warning is suppressed when the account is listed in `approval_excluded_ids`. Task 9 says to print it whenever the approvers file holds the account. The comment at cli.py:214-215 ties the exclusion to R33's "warn only". Fix: keep it, or print it always and add a separate "excluded" note.
<!-- Source: Variant 1 Deviation 3 / X-005 -->
9. .dev/releases/backlog/issue-watcher-zero-setup/requirements.md:42 and :70 (card 1 cites the absolute path /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:42 and :70) | drift | **Note.** R11 still names the label `issue-watch:approved` as required, which R35 replaced with the `Approved` issue field (R19 at :45 still says "applies the approval label"). The ledger path at :70 is the old `to-do` path; the package is under `done/`. Fix: edit the R11 text and the path.
<!-- Source: Variant 1 Deviation 2 / X-006 -->
10. src/superclaude/cli/issue_watch/cli.py:422-423 | drift | **Note.** `run-all` exits 1 when a child fails or is killed. Task 25 lists only 0, 2 and 75. Exit 1 is already in the existing `_EXIT_*` set (cli.py:36-37) and docs/designs/issue-watcher.md:950 documents it. Fix: none needed, or record exit 1 in the task text.
<!-- Source: Base (original) Deviation 4 -->
11. /tmp/zero-setup-post.diff:1-741 | drift | **Note.** The changeset includes `.dev/reflect/pre-planDecision6BFo-*` and `.dev/troubleshoot/bug-sc-task-recommended-20261117175857/REPORT.md`. No task touches them. Fix: leave them out of this commit.
<!-- Source: Base (original) Deviation 5 -->
12. src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:2-6 | drift | **Note.** The header still says "Four blocks" and names only common, worktree, full and submit. The file now has ten blocks (:11-53). Fix: update the header comment.
<!-- Source: Base (original) Deviation 6 -->
13. Missed reuse | drift | **Note.**
   - complete.py:92 has its own `_REPO` pattern instead of `github.valid_repo` (github.py:201-212). The two disagree: `valid_repo` accepts a repo name that starts with `.` or `_` (for example `.github`), `complete` refuses it with `refused:bad_repo`.
   - The `_json`/`_ok` helpers are written three times: generate.py:131-140, repo_init.py:43-55, complete.py:193-209.
   - dispatch.py:190-200 and :247-257 repeat the same atomic-write code.
   - dispatch.py:46 imports the private `generate._projects`.
   - The launch-account warning test is written twice: cli.py:220-224 and first_run.py:187-190.
   - Fix: one shared helper module. This is optional.

## Grounding gaps
<!-- Source: Base (original), updated; Variant 1 and Variant 2 gaps added -->
- The host config /home/coder/.config/superclaude/issue-watch.json was not read by the base card. It was read by advocate 3 (line 6) and exercised by a read-only run of `check-config` after the debate; Deviation 1 rests on those.
- Not verified line by line (base card):
  - Tests: test_security_invariants.py scope, test_dispatch.py, test_first_run.py and the T7 test counts.
  - The T6 design-note table, beyond its line 79.
  - The T22 `once` output in cli.py.
  - The T15 argv threading in github.py and reads.py, beyond `valid_repo`.
  - The T4 and T3 artifacts.
- For the reply shape of `GET orgs/<owner>/issue-fields`, repo_init.py:14-16 marks it `[UNVERIFIED]` itself. Nobody verified it (card 2 raises the same gap).
- Most of the 12359-line diff was not read hunk by hunk (base card).
- Card 1 did not read test bodies, `orca_worktree.py` (version stamp and test pins), github.py lines 281 and 350, or docs/designs/issue-watcher-status-pipelines.md:79 and :83 beyond what the base card read.
- Card 2 did not rerun the tests; its three dispatcher counterexamples (Deviations 3, 4, 5) are source-grounded, not execution-confirmed. The brief supplied an uncommitted worktree, not an immutable snapshot (reviewer-briefs/reviewer-2.md:6), so every file:line should be re-read at merge time.
- The CLI dry-run snapshot test replaces the dispatcher with a fake, so it proves CLI wiring only (test_cli.py:1908).

## Notes
<!-- Source: Base (original) -->
- **Safety scan: clean.**
  - `subprocess` is used only in runner.py:10 and :91.
  - GitHub writes happen only in complete.py (:123-127 mutation, :382-393 POST) and repo_init.py (:72-84 and :116 label create).
  - generate.py only reads: every REST call is `--method GET` (:92, :98, :120), plus one GraphQL query.
  - The guard's `ISSUE` class and the `.config/superclaude` tamper token are in the source and in the plugin mirror.
  - No `gh` write or `issue-pipeline complete` call is in the launch prompt (launch-prompt.md:20, :62).
- **Removed rule still stated in docs:** apart from the label-approval text in Deviation 2, no doc or contract text in src or docs still states R31. WORKER-CONTRACT.md:245 and :296 and worker-brief.txt:17 are reworded for R36.
- **Advisory correctness gaps (non-gating, raised for triage):**
  1. The approval field name is configurable in one place but fixed in another. defaults.py:139-144 lets the defaults file set `approval_field` and `approval_option`, and repo_init.py:138-146 and the dispatch precheck honour them. But github.py:72-74 and the event parser at :904 hard-code `APPROVAL_FIELD_NAME` / `APPROVAL_FIELD_VALUE`. A custom field name passes every precheck and then never approves anything. It fails closed.
  2. complete.py:149-151 checks only the key names of the result file and ignores its `outcome:` value. If the coordinator passes `--outcome succeeded` for a result file that says `failed`, the Status still moves to In review.
  3. dispatch.py:206-207 builds the config path from the Orca repo name before generate.py:198 validates that name, and repos.py:86-87 does not validate it either. A local Orca name containing `../` would point outside `issue-watch.d`. The name comes from the user's own Orca registry, so the risk is low.
  4. The temporary files written at dispatch.py:194-195 and :251-252 are opened without `O_NOFOLLOW`. The other new writers in this changeset use it (generate.py:183, first_run.py:90, dispatch.py:163).
  5. generate.py:260 runs `chmod 0o700` on an `issue-watch.d` folder that may already exist.
<!-- Source: Variant 1 (open-risk wording on the closed gate; ledger-form note) -->
- **Open risk on the closed gate (Variant 1):** with R31 gone, only the closed ship gate (cycle.py:1031-1036) stops a Pipeline raised after approval. The owner should decide on re-approval before the gate is opened.
- **Ledger form (Variant 1):** progress.md:61 records a `FINAL: pass` line and an `ARCHIVE: start` line with no archive-done line; the folder is already under `done/`.

Not checked: the test bodies. Main risks: the host config does not load (`config_invalid`, Deviation 1), and the runbook's manual fallback gives a config the loader rejects and approval steps that never count (Deviation 2).
