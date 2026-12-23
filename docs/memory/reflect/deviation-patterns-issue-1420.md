# Reflect deviation patterns: issue-1420

## pre-TASK-WF-designSpec-20261222-080533-20261222081259 (UC-1, plan for the faster Python 3.10 CI job, 2026-12-22)
- Recurring pattern: a plan edits a workflow that has a matrix job or a job with no setup, but names the new step only for the plain job. Check each job the plan touches for its matrix legs (one job id, several legs share the run-identity variables and artifact names) and for its setup steps (the summary job had no Python at all).
- Recurring pattern: a design that holds two instructions that conflict (here "every test-running job records" against "the serial step stays unchanged") reaches the plan as an unresolved producer: a lane is declared that nothing records. Resolve the conflict in the plan, never leave it to the implementer.
- Recurring pattern: a check that reads only files cannot evaluate a marker expression; read the record schema against what the check must decide before accepting "the first run is green". An acceptance sentence that applies one passing control ("a matching ledger row exits 0") to every dry run includes cases the control can never fix.
- Recurring pattern: a new manual-only workflow interacts with the staging parity item that wants a run of every workflow on the proof head; the identity tests use a fake that answers a run for every workflow, so they cannot see it.
- Process note: the panel engine refused again (ExclusionExhausted: no tier5a model after exclusion, executor class excluded) and the legacy rotation ran with two reviewers; the debate converged at 0.958 and the invariant probe added two blocking findings (the xdist controller overwriting the record; marker accounting) that neither reviewer found.
- Process note: with more than six blocking findings at a first review the workflow route is to regenerate the plan from its source plus a fix list.
- Full review: .dev/reflect/pre-TASK-WF-designSpec-20261222-080533-20261222081259/REPORT.md

## pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939 (UC-1, regenerated plan for the faster Python 3.10 CI job, 2026-12-22)
- Recurring pattern: a regeneration that fixes the listed findings still leaves the same class of gap one level down. The serial lane got recording and upload but no job-phase check; the runbook baseline asked for flags the unchanged workflow cannot receive. When a fix adds a producer, check that every consumer step (check, workflow input, assertion) got its matching edit.
- Recurring pattern: a rule that picks "the one writer" under xdist must say which process owns each kind of data (collected list, outcomes, timing). The worker sees only its own reports and the controller sees all; every rule that assumes one of the two silently drops or doubles data.
- Recurring pattern: shell plumbing in a trial workflow (`xargs` on a 4,400-id manifest, empty input, header lines, `--collect-only -qq` trailer lines) changes the meaning of one pytest run into several or into the whole suite; run the real command on the real manifest before accepting it (the probe measured 3 processes, 131,072-byte buffer).
- Recurring pattern: local gates run on Python 3.11 while the CI job runs 3.10; ruff `target-version` does not catch 3.11-only names, so a plan needs one acceptance run on the CI interpreter.
- Process note: panel engine refused again (ExclusionExhausted), legacy rotation (haiku analyzer, opus qa); debate converged at 0.920, two open points settled by a lead ruling (C-007 medium, C-009 blocking); the invariant probe added one blocking finding and seven medium findings that neither card raised. One citation dropped (INF-045), status partial.
- Process note: at a later review (not the first) five blocking findings route to a surgical repair, not a regeneration.
- Full review: .dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/REPORT.md

## pre-TASK-WF-issue1420Stage2R-20261222-183103-20261222184158 (UC-1, stage 2 plan: split the Python 3.10 job into planner, shards and gate, 2026-12-22)
- Recurring pattern: a hand-over that compares "before" and "after" runs must say what the change itself adds, deletes or renames; a compare tool that accepts only ledger rows turns every such id into a failure the plan forbids resolving. Name the expected-difference mechanism in the task that builds the compare.
- Recurring pattern: a rewrite of an existing helper (`shard_assignment` behind `partition`) must keep every existing command-line mode (explicit `--shards`, the cap message, exit 2 on 0, the per-bin totals in `--json`); check the existing tests of each mode against the new signature before accepting it.
- Recurring pattern: a test fixture rebuilt from the real table inherits every new field (`shards`), so existing assertions on a three-file list fail; the plan must set the new field in the fixture.
- Recurring pattern: adding a step to a workflow job meets the fail-closed rules of the identity tests (here: every step that runs `check` ends with the baseline conditional); count the real steps, not the lanes.
- Recurring pattern: a hand-over that says "dispatch the trials" hides the code each trial must first carry (the trial workflow runs the commit it is dispatched on).
- Process note: panel engine refused again (ExclusionExhausted), legacy rotation (haiku analyzer, opus qa); debate converged 12 of 12, the invariant probe's two HIGH items (explicit shard count; shard lane without files) were settled by regrading F5 to blocking and adding N1. Two citations dropped by the validator (both in N5), status partial.
- Process note: at a first review, 6 blocking findings route to a regeneration (rule R8: B >= 4).
- Full review: .dev/reflect/pre-TASK-WF-issue1420Stage2R-20261222-183103-20261222184158/REPORT.md

## pre-TASK-WF-issue1420Stage2R-20261222-192102-20261222192417 (UC-1, regenerated stage 2 plan, first review after the regenerate route, 2026-12-22)
- Recurring pattern: a fix that changes a function's return type (here `check_compare` to a pair) leaves its existing test helper and assertions unmigrated; the first review had the same class (fixture shard count). When a fix changes a signature or return, grep the tests that call it and name the helper edit.
- Recurring pattern: an acceptance sentence written as a global rule ("no file appears in two manifests", "the serial hook file") collides with existing data and with a second meaning of the same label; check each acceptance sentence against the real manifests and the real exclusion list.
- Recurring pattern: a hand-over that says "write the candidate, verify, dispatch" for ten strategies does not check each strategy against the machinery: a rename or prune breaks manifest verification (S-04), and a lane-selection change is invisible to a trial that runs a path list (S-05, S-06). The edge-case probe found both; neither reviewer card did.
- Process note: panel engine refused again (ExclusionExhausted), legacy rotation (haiku analyzer, opus qa); debate converged 19 of 19; the probe's two HIGH items were adjudicated into the merge as blocking, so 4 blocking, 4 medium, 6 note. One citation dropped (plan line 20), status partial.
- Process note: at a review after a regeneration (the package contract carries remediation_route), 4 blocking findings route to a surgical repair, never a second regeneration.
- Full review: .dev/reflect/pre-TASK-WF-issue1420Stage2R-20261222-192102-20261222192417/REPORT.md

## pre-TASK-WF-issue1420Stage3-20261223-034103-20261223034541 (UC-1, stage 3 plan: faster shards, ten trial patches, hosted-run commands, 2026-12-23)
- Recurring pattern: a hand-over was written from scratch while the previous stage's reviewed hand-over already held the working commands (compare with --expected, trials dispatch with -f strategy, arm and manifest). Start from the last reviewed hand-over.
- Recurring pattern: a before side built as old workflow on new tests fails its own tests; check every test that reads a file before swapping that file.
- Recurring pattern: an acceptance line about a clean tree or a diff against HEAD assumes commits that /sc:implement never makes.
- Recurring pattern: a pass rule that compares a margin with the raw before-side spread can never pass when the goal is smaller than that spread; check the arithmetic on the saved numbers.
- Recurring pattern: changing a real-data fixture (the ledger) breaks tests that assert on that data; grep the tests for the old value.
- Full review: .dev/reflect/pre-TASK-WF-issue1420Stage3-20261223-034103-20261223034541/REPORT.md

## pre-TASK-WF-issue1420Stage3R-20261223-040531-20261223040759 (UC-1, rewritten stage 3 plan, 2026-12-23)
- Recurring pattern: changing a count in a config file (shards) breaks tests that read the real config; grep the tests for the loader before naming the change complete.
- Recurring pattern: a list of expected file-level differences hides removed tests inside those files; compare the collected ids of both sides and explain each removed one.
- Recurring pattern: a time prediction that divides total work by the group count misses a single large file that sits alone; use the heaviest group.
- Full review: .dev/reflect/pre-TASK-WF-issue1420Stage3R-20261223-040531-20261223040759/REPORT.md
