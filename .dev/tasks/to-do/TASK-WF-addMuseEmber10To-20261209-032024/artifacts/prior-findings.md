<!-- Provenance: This document was produced by /sc:adversarial (Mode A, compare) -->
<!-- Base: Variant 3 (opus:refactorer, reviewer-3 card) -->
<!-- Merge date: 2026-12-09 -->
<!-- Merge executed by the debate orchestrator (degraded: no merge-executor agent; see merge-log.md) -->

# Merged findings: UC-1 pre-execution review of TASK-WF-addMuseEmber10To-20261209-010525

Plan: .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-010525/TASK-WF-addMuseEmber10To-20261209-010525.md ("plan :N" below). Spec: source.md beside it. Paths are repo-relative unless absolute.

Counts: Blocking 1, Medium 10, Note 16; dropped as false 3.

Grade rule used: Blocking = the plan cannot be executed, or an acceptance criterion cannot pass as written under any sensible reading. Split debate points were settled by calibration-weighted vote (reviewer-1 0.71, reviewer-2 0.62, reviewer-3 0.77). Advocate V1 did not answer; card 1's own grades stood for its own findings.

## Blocking

<!-- Source: Base (original, modified) - regraded per debate C-006; V2 corroboration merged -->
### F-01 (Blocking): Task 28's rebase branch cannot reach a passing, published gate
- Grade reason: split debate (V3 Blocking 0.77 vs V2 Medium 0.62) settled by weight; the orchestrator's Read confirms that on this branch the Task 25 acceptance (:350, using the :198 new-id rule) cannot pass whenever integration added any test, and the plan gives no re-baseline step.
- Claim: if git log HEAD..origin/integration prints anything, Task 28 reruns only "Task 25 (focused set, compare, lint, sync-dev, verify-sync)": no full suite and no collect rerun, so the compare either reuses the stale after-final.xml or, if rerun, still diffs against the 8ba750f63 baseline and collect-before.txt, where every test added on integration breaks the new-id rule. The version cascade then edits ccsession-models.json, CHANGELOG.md, MODEL-TIERS.md, model-aliases.md, e2e-proof.md and pr-body.md after the gate that :347 calls the last tree change, rewrites the proof without a new observation, refreshes pr-body.md counts only when the version changed, and has no step for the CHANGELOG [Unreleased] conflict both branches create.
- Evidence: plan :384, :347, :350, :198; CHANGELOG.md:5-7; source.md:20.
- Fix: in Task 28, stop with a BLOCKED worktree comment (no push, no PR) when origin/integration has moved, and re-plan; or specify a full re-baseline: rebuild baseline.xml and collect-before.txt on the new origin/integration, rerun all of Task 25 (full suite, collect, compare, lint, sync-dev, verify-sync), rerun the Task 12 status and health capture if the version changes, regenerate pr-body.md, resolve CHANGELOG by keeping both entries, and fold version edits into commits 1 and 2 (see F-08).
- Raised by: reviewer-2 (R2-QA-05), reviewer-3 (R3-REBASE-PATH).

## Medium

<!-- Source: Base (original, modified) - regraded Blocking to Medium per debate C-020 -->
### F-02 (Medium): The collect-only command prints a node tree, not path::name ids
- Grade reason: both advocates Medium (V3 conceded from Blocking); no AC literally requires :: ids and a sensible executor who inspects the file can change the flag, but the Task 1 identity AC passes silently on a tree file.
- Claim: pyproject addopts adds -v, so uv run pytest --collect-only -q nets verbosity 0 and prints the indented node tree; the collect lists of Tasks 1, 7, 13 and 25 and compare_junit's rename rule (keyed on the tests/skills/test_model_alias_policy.py path) then cannot work, and every Ember rename shows as a regression.
- Evidence: pyproject.toml:113; /tmp/ember-tier4-runs/baseline.txt:15 (dot progress lines show net verbosity 0 under -q); plan :40, :42 (rename rule), :122, :195, :347.
- Fix: use --collect-only -qq (net -1 prints node ids) or -o addopts="" -q, and add an acceptance that every id line (all lines except the trailing "N tests collected" summary and blank lines) contains "::".
- Raised by: reviewer-3 (R3-COLLECT-TREE).

<!-- Source: Variant 1 (sonnet:analyzer), R1-F1 - merged per Change #3 -->
### F-03 (Medium): No rule maps JUnit ids to collect-only ids
- Grade reason: agreed Medium by card 1, V2 and V3; a wrong mapping gives wrong regression and rename lists, and the identity-only acceptance cannot catch it.
- Claim: Task 1's compare script joins JUnit results (dotted classname + name) with collect-only path::name ids, but the plan does not say how; class-based classnames do not map by turning dots into slashes. The acceptance only runs the identity case.
- Evidence: plan :42, :46. (The citation tests/skills/test_model_alias_policy.py:488-496 was dropped by the evidence validator: those are function-level parametrized tests and do not show the class-based mapping problem.)
- Fix: state the mapping (file path from the classname module part plus class and function) and add a non-identity acceptance case, for example a synthetic pair with one renamed and one class-based id.
- Raised by: reviewer-1 (R1-F1), reviewer-3 (R3-F1-ID-MAPPING).

<!-- Source: Base (original), R3-FLAKE-RERUN; V2 merged per Change #3 -->
### F-04 (Medium): A passing rerun never clears the saved compare report
- Grade reason: both advocates Medium (V2 conceded from Blocking); the rerun rule exists, only its application to the file the AC reads is missing.
- Claim: Tasks 13 and 25 write the compare output before the isolated reruns, and the acceptance reads that same file, so one flaky test leaves a non-empty regression list.
- Evidence: plan :195, :198, :347, :350.
- Fix: append each rerun result to the compare file and have the acceptance read a final after-rerun regression list.
- Raised by: reviewer-2 (R2-QA-03), reviewer-3 (R3-FLAKE-RERUN).

<!-- Source: Variant 1, R1-F3 - merged per Change #3 -->
### F-05 (Medium): The table checker has no rule for 2b rows that have no head-page row
- Grade reason: all positions Medium (V2 conceded from Blocking); a small local rule closes it.
- Claim: Task 19 puts Claude Haiku 5.5, GPT-6.1 Terra, Muse Ember 1.0, GPT-6.2 Sol and GPT-6.2 Astra into 2b with "Not known yet" cells when they have no v5 score, but Task 22 checks every 2b row against the same model's row in the head page, and none of these five has a head scoreboard row.
- Evidence: plan :273, :312; src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:130-158 (29 rows, none of the five).
- Fix: for 2b rows with no head-page row, check only that score and price cells read "Not known yet", that Status matches Task 19's wording, and that no v5 value appears.
- Raised by: reviewer-1 (R1-F3), reviewer-2 (R2-QA-02), reviewer-3 (R3-F2-HAIKU-S3).

<!-- Source: Variant 1, R1-F2 - merged per Change #3 -->
### F-06 (Medium): Haiku 5.5 has two spellings of "unknown" across sections 2 and 3
- Grade reason: split (V3 Medium plus card 1 Medium, weight 1.48, vs V2 Drop, 0.62); Task 20 can be read to normalize it, but "keep every current row" pulls the other way and the checker demands equality.
- Claim: the Haiku 5.5 row in section 3 has "n/a" cells, Task 19 writes "Not known yet" in 2b, and Tasks 20 and 22 require section 3 numbers to equal section 2.
- Evidence: src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:184; plan :273, :286, :289, :312.
- Fix: say in Task 20 that section 3 rows of 2b models take the 2b cells ("Not known yet") in place of "n/a", or let the checker treat the two as equal for non-numeric cells.
- Raised by: reviewer-1 (R1-F2), reviewer-2 (R2-QA-02, part), reviewer-3 (R3-F2-HAIKU-S3, part).

<!-- Source: Base (original), R3-TASK9-DATE; V2 merged per Change #3 -->
### F-07 (Medium): Task 9's replacement text breaks its own date rule
- Grade reason: both advocates Medium (V2 conceded from Blocking); the intended exception is clear but literally unstated.
- Claim: the replacement clause keeps "on 2026-11-30", but the acceptance allows no date other than the Task 2 version in the added text.
- Evidence: plan :146, :150; src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:50, :52 (2026-11-30 already in the paragraph).
- Fix: exempt the carried-over 2026-11-30 in the acceptance.
- Raised by: reviewer-2 (R2-QA-01), reviewer-3 (R3-TASK9-DATE).

<!-- Source: Base (original, modified) - split out of R3-REBASE-PATH per Change #1 -->
### F-08 (Medium): The rebase recovery adds a third commit against REQ-14
- Grade reason: both advocates Medium; it happens only when the version must change, and folding the edits into the two commits is a local fix.
- Claim: Task 28 says "add a new commit for those edits", while REQ-14 requires exactly two commits (Part B, Part A).
- Evidence: plan :384; source.md:20.
- Fix: rebuild commits 1 and 2 with the version edits (or stop BLOCKED, as in F-01); never add a third commit.
- Raised by: reviewer-2 (R2-QA-06), reviewer-3 (R3-REBASE-PATH, part).

<!-- Source: Base (original, modified) - regraded Blocking to Medium per debate C-022 -->
### F-09 (Medium): The PR body can be corrupted by shell expansion, and nothing checks it
- Grade reason: split (V3 Medium 0.77 vs V2 Drop 0.62); a safe transfer exists, so not Blocking, but the skill's own template puts the body in a double-quoted shell argument and the acceptance checks only one section header, so corruption would pass silently.
- Claim: Task 28 passes the body text as --body to /sc:pr-submit, whose Wave 0 runs gh pr create ... --body "..."; the body quotes dollar amounts (for example $7.62 vs $5.98) and may hold backticks, which expand inside double quotes.
- Evidence: plan :384, :360, :324, :388; /home/coder/.claude/skills/sc-pr-submit-protocol/SKILL.md:298.
- Fix: tell the executor to pass the body without shell expansion (a single-quoted heredoc or a file read into a variable) and add an acceptance that gh pr view N --repo IronbellyOrg/IronClaude --json body equals ./artifacts/pr-body.md.
- Raised by: reviewer-3 (R3-PR-BODY-QUOTING).

<!-- Source: Base (original), R3-STOP-VS-CHECKER -->
### F-10 (Medium): A model kept on v4.3.2 by the stop rule fails the checker
- Grade reason: both advocates Medium; it fires only when part-a-stop.md names a model.
- Claim: a model moved to 2b through part-a-stop.md has value evidence rows, so Task 22's rule "a 2b model with a score has no not-found evidence rows" reports it.
- Evidence: plan :222, :273, :312.
- Fix: let the checker accept a 2b model named in ./artifacts/part-a-stop.md.
- Raised by: reviewer-3 (R3-STOP-VS-CHECKER).

<!-- Source: Base (original), R3-PGREP-SELF -->
### F-11 (Medium): pgrep -f can match the calling shell, so the before and after lists differ
- Grade reason: split (V3 Medium, verified by a live probe, 0.77 vs V2 Note 0.62).
- Claim: the Bash wrapper that runs pgrep -f local-gateway-alias-proxy.py has the pattern in its own command line, so its pid appears in the list and changes per call; the acceptance "only the own pid may appear and disappear" then fails.
- Evidence: plan :182, :187; V3 advocate live probe (pgrep -fa matched the tool's wrapper shell, rc=0).
- Fix: use pgrep -f '[l]ocal-gateway-alias-proxy.py', or drop the caller's own shell pids before comparing.
- Raised by: reviewer-3 (R3-PGREP-SELF).

## Note

<!-- Source: Base (original), R3-M7-FINAL-MSG; V2 merged per Change #3 -->
### F-12 (Note): No step reports a Part A stop in the final message (M7)
- Grade reason: both advocates Note (V2 conceded from Blocking); the stop already reaches the table and the PR body.
- Claim: source revision M7 asks for the final message to report a Part A stop; no task does.
- Evidence: source.md:55; plan :222, :273, :360.
- Fix: add one line to Task 28's completion report naming every model in ./artifacts/part-a-stop.md.
- Raised by: reviewer-2 (R2-QA-07), reviewer-3 (R3-M7-FINAL-MSG).

<!-- Source: Variant 2 (haiku:qa), R2-QA-04 - merged per Change #5 -->
### F-13 (Note): Task 26 names the wrong files as the source of test counts
- Grade reason: both advocates Note (V2 conceded from Blocking); the counts exist in final-gate.md, which Task 26 depends on.
- Claim: Task 26 takes before and after counts from part-b-compare.txt and final-compare.txt, which hold only lists.
- Evidence: plan :42, :347, :358, :360.
- Fix: name ./artifacts/baseline-summary.txt and ./artifacts/final-gate.md as the count sources.
- Raised by: reviewer-2 (R2-QA-04).

<!-- Source: Base (original), R3-M10-SKIP-FLIPS -->
### F-14 (Note): The compare script does not report skipped-to-failed flips
- Grade reason: split (V3 Note 0.77 vs V2 Medium 0.62).
- Claim: the constraints promise that the compare report lists ids that change result because of the .claude/ copies, but the script's four lists cover only passed-to-not-passed and failed-to-passed.
- Evidence: plan :28, :42.
- Fix: add a fifth list, "changed result, other" (for example skipped to failed).
- Raised by: reviewer-3 (R3-M10-SKIP-FLIPS).

<!-- Source: Variant 1, R1-F9 - merged per Change #4 -->
### F-15 (Note, inferred): The final collect list may carry ids caused by the .claude/ copies
- Grade reason: all positions Note; unchecked by both advocates. Collection is limited to tests/ (pyproject testpaths), so only tests that parametrize over .claude/ files could add ids, and only in Task 25 (Task 13 collects before make sync-dev).
- Claim: collect-after-final.txt is taken after make sync-dev; any id it gains from the .claude/ copies would trip the new-id rule.
- Evidence: plan :28, :195, :347; pyproject.toml:108.
- Fix: list such ids under the environment difference, not as new tests.
- Raised by: reviewer-1 (R1-F9).

<!-- Source: Variant 1, R1-F5; Base R3-F4 - merged per Change #3 -->
### F-16 (Note): Task 7 names comments that stay true
- Grade reason: all positions Note.
- Claim: the docstring at :462 stays true for the remaining parameters (:459-:461 hold only a closing bracket, a decorator and the def, no comment); only the :455 comment and the :561 assertion change.
- Evidence: tests/skills/test_model_alias_policy.py:455, :462; plan :118. (Line corrected by the evidence validator.)
- Fix: name only :455 (and the :561 assertion) as comments to update.
- Raised by: reviewer-1 (R1-F5), reviewer-3 (R3-F4).

<!-- Source: Variant 1, R1-F8; Base R3-F7 - merged per Change #3 -->
### F-17 (Note): Task 11's note placement is ambiguous
- Grade reason: all positions Note.
- Claim: Task 11 says "after the table that holds them", but the dated observations are one bullet (:81) and rows in two different tables (:93, :121). (Reworded by the evidence validator.)
- Evidence: docs/reference/model-aliases.md:81; plan :170.
- Fix: name one insertion point (for example after the bullet at :81, or after the table at :93 or :121 if that is meant).
- Raised by: reviewer-1 (R1-F8), reviewer-3 (R3-F7).

<!-- Source: Variant 1, R1-F12; Base R3-F6 (citation corrected) - merged per Change #3 and #9 -->
### F-18 (Note): Tasks 2, 4 and 7 do not depend on Task 1
- Grade reason: all positions Note; the numbered order covers it.
- Claim: Task 1 needs the tracked files unedited for collect-before.txt, but Tasks 2, 4 and 7 edit them without a "Depends on: Task 1" edge.
- Evidence: plan :40, :51 (Task 2, no Depends line), :79 (Task 4), :116 (Task 7).
- Fix: add Depends on: Task 1 to Tasks 2, 4 and 7.
- Raised by: reviewer-1 (R1-F12), reviewer-3 (R3-F6).

<!-- Source: Variant 1, R1-F6 - merged per Change #4 -->
### F-19 (Note): The TIER_BLOCK comment turns false and Task 4 allows only five edits
- Grade reason: card 1 Note, V2 and V3 Note.
- Claim: the comment above TIER_BLOCK says "Tier 4 three"; after Task 4 Tier 4 has four slots, but Task 4's acceptance allows exactly five edits.
- Evidence: tests/unit/test_ccsession_tiers.py:38-39; plan :81, :86.
- Fix: allow a sixth edit for that comment.
- Raised by: reviewer-1 (R1-F6).

<!-- Source: Variant 1, R1-F7 - merged per Change #4 -->
### F-20 (Note): Task 8 does not say how to write the regenerated golden JSON
- Grade reason: card 1 Note, V3 Note.
- Claim: the golden file uses a one-space indent with escaped JSON strings; a different dump rewrites every line and breaks the "only allowed fields" diff acceptance.
- Evidence: tests/review/fixtures/panel-golden-packaged-tiers.json:1-5; plan :131, :135.
- Fix: dump with the same format (indent=1, same key order) or edit the values in place.
- Raised by: reviewer-1 (R1-F7).

<!-- Source: Variant 1, R1-F10 - merged per Change #4 -->
### F-21 (Note): Task 12 never checks that CCSESSION_GATEWAY_URL ends in /cli
- Grade reason: card 1 Note, V3 Note.
- Claim: the proxy's upstream must end in /cli; the proof's precondition checks only that the URL is set and is not 4078.
- Evidence: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:50-53; plan :182.
- Fix: add a suffix precondition with a BLOCKED stop.
- Raised by: reviewer-1 (R1-F10).

<!-- Source: Variant 1, R1-F11 - merged per Change #4 -->
### F-22 (Note): Task 1's final pytest line omits "9 warnings"
- Grade reason: card 1 Note, V3 Note.
- Claim: the baseline final line reads 19 failed, 34693 passed, 96 skipped, 2 xfailed, 9 warnings, 11 errors; Task 1 drops "9 warnings".
- Evidence: /tmp/ember-tier4-runs/baseline.txt:1818; plan :40.
- Fix: copy the whole line.
- Raised by: reviewer-1 (R1-F11).

<!-- Source: Base (original, modified) - regraded Medium to Note per debate C-025 -->
### F-23 (Note): git add .dev/tasks would stage multi-megabyte collect lists
- Grade reason: split (V3 Note 0.77 vs V2 Medium 0.62); the 1000 KB cap exists only in a pre-commit hook that is not installed in this clone (orchestrator check of the git hooks directory; the three-megabyte size is an estimate from the 34,820 collected items, not a cited line).
- Claim: three collect lists of about 3 MB each go under ./artifacts/ and are staged.
- Evidence: .pre-commit-config.yaml:30-31; plan :40, :195, :347, :372.
- Fix: keep the collect lists under /tmp and record their size and sha256 in the artifacts.
- Raised by: reviewer-3 (R3-LARGE-ARTIFACTS).

<!-- Source: Base (original), R3-F5 -->
### F-24 (Note): Task 14 does not name the auth header
- Grade reason: both advocates Note.
- Claim: Task 14 sends the key through curl -H @- but does not say which header.
- Evidence: plan :210.
- Fix: say x-api-key through curl -H @- (as in Task 12).
- Raised by: reviewer-3 (R3-F5).

<!-- Source: Base (original), R3-F8 -->
### F-25 (Note): The full suite outlasts a 600-second tool call
- Grade reason: both advocates Note.
- Claim: the baseline full run took 2195.52 s; Tasks 13 and 25 run it in the foreground.
- Evidence: /tmp/ember-tier4-runs/baseline.txt:1818; plan :195, :347.
- Fix: run the full suite in the background and wait for its exit.
- Raised by: reviewer-3 (R3-F8).

<!-- Source: Base (original), R3-TERRA-S3 -->
### F-26 (Note): Task 19 calls GPT-6.1 Terra a section 3 only model
- Grade reason: both advocates Note; the count of 34 still holds.
- Claim: no section 3 block lists Terra; it appears only in section 1.
- Evidence: src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:101, :165-176; plan :276.
- Fix: say "section 1 only" for Terra.
- Raised by: reviewer-3 (R3-TERRA-S3).

<!-- Source: shared assumption A-001 (blind calibrator), confirmed by V2 and V3 advocates - merged per Change #6 -->
### F-27 (Note): /sc:pr-submit --monitor 3 can add commits beyond the two REQ-14 names
- Grade reason: both advocates REJECT the shared assumption; weighted grade Note (V3 0.77) over Medium (V2 0.62), since --monitor 3 is itself required by REQ-14.
- Claim: at level 3 the monitor makes one fix commit per remediation cycle and can sync a conflict before the CI wait, so the branch can end with more than two commits.
- Evidence: /home/coder/.claude/skills/sc-pr-submit-protocol/SKILL.md:308, :313; source.md:20; plan :384.
- Fix: state in Task 28 that the two-commit shape is checked when the PR is opened and that monitor fix commits are expected.
- Raised by: no card (blind calibrator, calibrations.yaml:12); confirmed in debate by reviewer-2 and reviewer-3 advocates.

## Dropped as false

<!-- Source: debate C-014, C-021, C-026; orchestrator re-reads -->
- R1-F4 (C-014, was Medium): ".venv/bin/python may not exist." False: .venv/bin/python exists (symlink to the uv CPython 3.10 interpreter); both answering advocates and the orchestrator's ls confirm it.
- R3-RUFF-MISSING (C-021, was Blocking): "make lint cannot pass because ruff is not installed." False: .venv/bin/ruff is absent, but /usr/local/bin/ruff exists and uv run falls back to PATH (Makefile:50 runs uv run ruff check .). The reviewer-3 advocate conceded. Unchecked: whether that ruff version (0.17.3 per the V3 advocate, pin 0.15.20 at pyproject.toml:54) flags anything new.
- R3-PLAN-GATE (C-026, was Note): "/sc:pr-submit Wave 0 refuses without review_verdict PASS." False as cited: neither the installed sc-pr-submit-protocol SKILL.md nor src/superclaude/commands/pr-submit.md contains review_verdict; SKILL.md:299 is the head binding. The reviewer-3 advocate conceded.
- Also unsupported (a checked_ok claim, not a finding): reviewer-3's "make verify-sync passes after sync-dev (baseline.txt:1689-1693)". Those lines sit inside a failing verify-sync test run (exit 2, drift detected), so a pass after sync-dev is inferred, not observed.
