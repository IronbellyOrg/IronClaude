d69189284a2462c1aa04d5da70aa16f6e38c148d
Review one task for spec compliance.

Task brief: 
## Task 5: Set the owner values and switch the claim text to phase 2

Depends on: Task 4

Edit the fenced `estimate_constants` block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: `phase` 2, `floor` 3, `primary_idle_s` 900, `clock_end` `"merge"`, `band_simple_medium_h` the number of Task 4, `range_quantiles` `["p25", "p75"]`, `allowance_form` `"total_share"`, `allowance` 0 (`check_allowance` in `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` accepts a `total_share` number of 0 or more; with 0 the basis line says `allowance total_share 0` and raises no error). Fix the prose of the same file that says an owner value is `null` or that a phase is blocked: the `Definition: time basis`, `Definition: time basis: elapsed time` and `Definition: time basis: standard allowance` paragraphs, the `Phases` section (phase 2 is live from this commit, with the owner's decisions of 3 Dec 2026 as the approval; the before-and-after table is in the pull request description; the phase 3 text stays as it is and is edited by Task 8), the table of summary lines (the Phase 2 column is now the live one), and the `Set by` column of the constants table (the value is the owner's, set 3 Dec 2026). Leave the Shadow records section as it is: its sentence "ignored by git until Clay decides whether shadow records are tracked" is not stale and `tests/skills/test_issue_estimate_constants.py:343-350` requires it. New text in this file must not contain the words "tier", "tiers" or "routing" (`tests/skills/test_issue_estimate_constants.py:367-370` fails on them). Then edit, in `src/superclaude/skills/sc-issue-protocol/`: `refs/claim.md` (the heading and text of "Step 4b: estimate job (shadow)" and the sentence that `Complexity:`, `Effort estimate:` and `spec-route:` stay as the worker wrote them, which is now false for `Complexity:` and `Effort estimate:`; the rubric table under "Effort and complexity rubric" stays as the fallback and says so; the Wave 5 step 3 "Launch level rule" text stays, because it reads the two lines the lookup now writes), `templates/issue-summary.md` (the heading of the marked estimate block loses "not used for routing"), and the `SKILL.md` rows that say "phase 1, shadow" (find them with `grep -n -i "shadow\|phase 1" SKILL.md refs/*.md templates/*.md`). Keep every `Definition:` paragraph's own wording otherwise, because `tests/skills/test_issue_estimate_constants.py` fails when another ref repeats a defining sentence. Do not touch `data/estimate-table.json` here.

Acceptance criteria:
- T5.AC1: `uv run python -I src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py --help` still runs, and `owner_values` of `estimate_lookup.py` called on the new block returns `ready` true and an empty `missing` list.
- T5.AC2: `grep -n -i "null until\|until Clay freezes\|until Clay chooses\|phase 2, the switch, is blocked" src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints nothing, and `grep -n "until Clay decides whether shadow records are tracked" src/superclaude/skills/sc-issue-protocol/refs/estimate.md` still prints its line.
- T5.AC3: `grep -n -i -w "tier\|tiers\|routing" src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints nothing.
- T5.AC4: `refs/claim.md` no longer calls Step 4b shadow and no longer says that `Effort estimate:` stays as the worker wrote it; `grep -n "Launch level rule" src/superclaude/skills/sc-issue-protocol/refs/claim.md` still finds the Wave 5 step.
- T5.AC5: `make sync-dev` and `make verify-sync` both succeed.
Global constraints: 
## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task. After the pull request is open and its reviews are handled, the coordinator (not a task) writes `.dev/issues/721/result.md` as `owner-wrapup-1.md` asks under "Report back": the new coverage counts, the final values, what the table says for the classes that now have a figure, anything the code refused, and the pull request link. Task 3, Task 4 and Task 9 leave the figures for that report in their evidence files.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Untracked `.dev/issues/` and `.dev/reflect/` files may stay untracked.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).
- Snapshot names: `4af79006e845` is the first snapshot (it holds `survey.json`, `survey-local.json`, `raw/` and `transcript-intervals.jsonl`, and is the input of the rebuild); `4ee616f7a807` is the old rebuilt dataset (the one the old counts 7, 16 and 32 of its 55 public records come from, and the one several tests name). The rebuild writes a third snapshot, called the new snapshot below, and its id is read from the command output.
Start sha: d69189284a2462c1aa04d5da70aa16f6e38c148d
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 19008bbb7..1a782ae63 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -30,7 +30,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `refs/chains.md` | claim Wave 5: the six default next-step chains and the `/sc:recommend` goal format |
 | `refs/labels.md` | create Wave 5: the mode labels, the issue type and Complexity field rules, the output lines and the maintainer's one-time label creation lines |
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
-| `refs/estimate.md` | claim Wave 4, the estimate job (phase 1, shadow): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
+| `refs/estimate.md` | claim Wave 4, the estimate job (phase 2, the switch): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
@@ -101,7 +101,7 @@ Load `refs/claim.md` now. `<N>` is the issue number, `<D>` = `.dev/issues/<N>/`.
 2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13); it writes `<D>/scout.md` from `templates/scout-report.md`.
 3. **Wave 2, edge cases** from `scout.md`: a pull request is STOP `E-NOT-AN-ISSUE`; closed or assigned to someone else stops with the stated message and no write (B9); re-claim continues; earlier marked comment IDs are kept for Wave 6. A read-only blocker check follows (the GitHub "blocked by" list of the issue, read before the Wave 3 assignment): an open blocker is STOP `E-BLOCKED` naming each one, with no write; none or only closed blockers continues; an unreadable list continues and the final output says the check could not run.
 4. **Wave 3, assign.** `gh issue edit <N> --repo <R> --add-assignee @me` (failure STOP `E-ASSIGN-FAILED`, before ClickUp and any comment), then `scripts/clickup_claim.py` with stdout to `<D>/clickup.json`; every ClickUp outcome except an argument error is non-fatal.
-5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings. Then step 4b (`refs/claim.md`, shadow): `scripts/estimate_filter.py` writes the facts file and the pointer, the `issue-estimator` agent (never pass the `model` parameter) writes `<D>/estimate/<run-id>/output.md`, and `scripts/estimate_lookup.py` `validate-breakdown`, `classify` and `apply` add the marked estimate block to `<D>/issue-summary.md` and write `result.json`; a failure is recorded as `estimate job: <cause>` and never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`. Then the orchestrator runs `scripts/issue_criteria.py extract` and `append` to put the issue's acceptance criteria into `<D>/issue-summary.md` (a failure is one warning, never a STOP).
+5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings. Then step 4b (`refs/claim.md`, phase 2): `scripts/estimate_filter.py` writes the facts file and the pointer, the `issue-estimator` agent (never pass the `model` parameter) writes `<D>/estimate/<run-id>/output.md`, and `scripts/estimate_lookup.py` `validate-breakdown`, `classify` and `apply` add the marked estimate block to `<D>/issue-summary.md`, rewrite its `Complexity:` and `Effort estimate:` lines from the estimate (`spec-route:` stays as the worker wrote it) and write `result.json`; a failure is recorded as `estimate job: <cause>` and never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`. Then the orchestrator runs `scripts/issue_criteria.py extract` and `append` to put the issue's acceptance criteria into `<D>/issue-summary.md` (a failure is one warning, never a STOP).
 6. **Wave 5, next steps.** Load `refs/chains.md`. Without `--stage`, invoke `Skill sc-recommend` with the goal format of `refs/chains.md` and save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`; with `--stage`, do not invoke it and write `<D>/recommend.md` as the one `Skipped: --stage <stage> ...` line (`refs/claim.md` Wave 5). Write `<D>/next-steps.md` from `templates/next-steps.md`, starting with the `/model` tier line and carrying the `Plan boundary: after step <K>` line (and, with `--stage`, the `Stage:` and `Level:` lines and the stage command as step 1, `refs/claim.md` Wave 5). This wave also sets the level `<L>`: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` picks from the issue. Unless `--pipeline none`, render `<D>/launch-prompt.md` with `orca_worktree.py prompt` (passing `--stage <stage>` when given; the script keeps the existing prompt only while a launch entry's worktree still exists).
 7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 (worktree) and Wave 8 (handoff), except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
 8. **Wave 7, worktree.** Not for `--pipeline none`. `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <D>` creates or reuses the worktree and copies `<D>` into it. The step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step. Every failure is a warning: the claim `status` stays `success`.
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 3836aaa6b..909b46a25 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -61,7 +61,7 @@ Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `c
 - always writes `<D>/issue-summary.md` from `templates/issue-summary.md`: what the issue asks for, the relevant files and systems (the cheatsheet), type, complexity, the effort estimate in hours using the rubric below (B3), the one `spec-route: design|brainstorm — <reason>` line (`design` only when the complexity is Simple or Medium and the issue states an acceptance criterion; anything else, and every Complex issue, is `brainstorm`, which hands off to `/sc:design`), and links to anything under `<D>/analysis/` (default D22);
 - returns both paths.
 
-**Step 4b: estimate job (shadow).** It runs only after both returned files exist (after the missing-file retry below when that was needed), never stops the claim, and in phase 1 only adds the marked estimate block to `<D>/issue-summary.md`: `Complexity:`, `Effort estimate:` and `spec-route:` stay as the worker wrote them (`refs/estimate.md`). Its run folder is `<D>/estimate/<run-id>/`, where `<run-id>` is a UTC timestamp `YYYYMMDDTHHMMSSZ`, a `-` and 6 hex characters, new for every claim run. Nothing deletes another run's files, a re-claim makes a new run folder, `apply` replaces only the marked block, and only `<D>/estimate/<run-id>/output.md` of the run id this step made is read or published.
+**Step 4b: estimate job.** It runs only after both returned files exist (after the missing-file retry below when that was needed), never stops the claim, and adds the marked estimate block to `<D>/issue-summary.md`. In phase 2, the switch (`refs/estimate.md`, Phases), `apply` also rewrites the `Effort estimate:` line to the breakdown `Total:` and the `Complexity:` line from the estimate; `spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value. Its run folder is `<D>/estimate/<run-id>/`, where `<run-id>` is a UTC timestamp `YYYYMMDDTHHMMSSZ`, a `-` and 6 hex characters, new for every claim run. Nothing deletes another run's files, a re-claim makes a new run folder, `apply` replaces only the marked block, and only `<D>/estimate/<run-id>/output.md` of the run id this step made is read or published.
 
 Preflight (before a): the estimator reads and writes files while it reads an issue text written by other people, so it runs only where its guard hook is sure to run. A frontmatter hook does not run for a plugin agent, and runs for a project agent only after the workspace trust step; a user-level agent (`~/.claude/agents/`) runs its hook without that step, and Claude Code prefers a project copy over a user-level one. Run `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" preflight --root <repository root> --jq "<output of command -v jq, empty when jq is not installed>"`; it prints `{"run": bool, "copy": "user"|"project"|"", "cause": ...}` and writes nothing. The rule it applies:
    - run with `copy` `user` when `~/.claude/agents/issue-estimator.md` is a file and the checkout has no project copy (`<repository root>/.claude/agents/issue-estimator.md`);
@@ -93,7 +93,7 @@ Acceptance criteria handoff (orchestrator). After the worker returns, and after
 | medium | over 4 and up to 16 hours |
 | complex | over 16 hours, or more than one subsystem, or a security or data-migration change |
 
-Effort is always recorded in hours.
+Effort is always recorded in hours. The accuracy worker writes its `Complexity:` and `Effort estimate:` lines by this rubric. In phase 2 step 4b replaces them from the estimate, and the rubric stays as the fallback: a line the estimate cannot set (a failed estimate job, or no structural word for `Complexity:`) keeps the rubric value.
 
 ## Wave 5: next steps (orchestrator)
 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
index c91806fca..2916757a3 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
@@ -1,6 +1,6 @@
 # Estimate definitions and constants
 
-Loaded by the estimate job of claim Wave 4 and read by the scripts that apply the reference table. It is the one place that defines "subsystem", complexity and the time basis; the estimate job and the lookup scripts follow these definitions, and no other ref, worker or agent file restates them. The accuracy worker's own `Complexity:` line keeps following the rubric of `refs/claim.md` until the switch (see Phases).
+Loaded by the estimate job of claim Wave 4 and read by the scripts that apply the reference table. It is the one place that defines "subsystem", complexity and the time basis; the estimate job and the lookup scripts follow these definitions, and no other ref, worker or agent file restates them. The accuracy worker's own `Complexity:` line follows the rubric of `refs/claim.md`, and since the switch the lookup script replaces it when it can (see Phases).
 
 Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter. (This file spawns nothing; the rule is repeated here so every ref carries it.)
 
@@ -18,26 +18,26 @@ Definition: complexity. The complexity word of a change is structural: it is `co
 
 Definition: complexity: recorded word. The recorded Complexity word is a separate field, the `Complexity:` line of the issue summary and the Complexity issue field, and it is written by the accuracy worker or the person who files the issue. No class key of the lookup reads it, and the table keeps the classes keyed by it only as evidence beside the structural classes.
 
-Definition: time basis. The hours of the reference table and of the estimate mean working time, which is active time at the primary idle threshold T, and never elapsed time and never the sum of agent hours. T is the owner value `primary_idle_s` of the constants block; it is `null` until Clay freezes it, and until then the table reports every idle threshold side by side.
+Definition: time basis. The hours of the reference table and of the estimate mean working time, which is active time at the primary idle threshold T, and never elapsed time and never the sum of agent hours. T is the owner value `primary_idle_s` of the constants block, which Clay set on 3 Dec 2026, and the table still reports every idle threshold side by side.
 
 Definition: time basis: working time. Working time is active time under the gap rule min(gap, T): each gap between two consecutive events of an issue adds at most T seconds, so a gap longer than T adds exactly T. Overlapping sessions of one issue count their union, and the sum of their times is reported apart as agent hours. The clock starts at the earliest of the claim comment, the first commit of the linked pull request, the first attributed session event and the watcher and worker events where a source exists, and the order of that list only breaks ties.
 
-Definition: time basis: elapsed time. Elapsed time runs from the clock start to a clock end, and it is shown beside working time as an upper bound, never in its place. The clock end is the merge of the last linked pull request or the close time of the issue, and the choice between the two is the owner value `clock_end`, `null` until Clay chooses. An issue with no linked merged pull request forms its own population.
+Definition: time basis: elapsed time. Elapsed time runs from the clock start to a clock end, and it is shown beside working time as an upper bound, never in its place. The clock end is the merge of the last linked pull request or the close time of the issue, and the choice between the two is the owner value `clock_end`, which Clay set on 3 Dec 2026. An issue with no linked merged pull request forms its own population.
 
 Definition: time basis: overhead. Overhead is time that is not working time, and it is kept in three components that are never added together and never folded into working time: human wait, which is time spent waiting for a human reply (a long gap that follows an assistant event and ends at a user event), interruption, which is a gap longer than the interruption bound, and downtime, which is the time between two different sessions. The interruption bound is an owner value held in the evidence policy of the repository, and it is not chosen here. Other idle time is none of the three and is not added, and overhead exists only for records with complete transcript coverage.
 
-Definition: time basis: standard allowance. The standard allowance is what a projection adds to the working time of a class to allow for human wait, interruption and downtime, and it is added only at projection time, one amount for each component and never merged into one hidden figure. Its form is the owner value `allowance_form` of the constants block, one of `share_per_component` (a share of working time for each component), `fixed_hours_per_day_per_component` (fixed hours per day for each component) or `total_share` (one share of working time for the three together), and its value is the owner value `allowance` in that form: an object with the keys `human_wait`, `interruption` and `downtime` for the first two forms, and one number for `total_share`. While either value is `null` no allowance is added, and the basis says `allowance not set`.
+Definition: time basis: standard allowance. The standard allowance is what a projection adds to the working time of a class to allow for human wait, interruption and downtime, and it is added only at projection time, one amount for each component and never merged into one hidden figure. Its form is the owner value `allowance_form` of the constants block, one of `share_per_component` (a share of working time for each component), `fixed_hours_per_day_per_component` (fixed hours per day for each component) or `total_share` (one share of working time for the three together), and its value is the owner value `allowance` in that form: an object with the keys `human_wait`, `interruption` and `downtime` for the first two forms, and one number for `total_share`. While either value is `null` no allowance is added, and the basis says `allowance not set`. Clay set the form `total_share` with the value 0 on 3 Dec 2026, because the gap rule already counts each wait for a human up to T, so a projection adds nothing and the basis says `allowance total_share 0`.
 
 ## Summary lines
 
-The accuracy worker writes `issue-summary.md` from its template. The estimate job adds only the lines and the section that the table below gives to the lookup script. The lookup script is the only writer of these new lines, so one place enforces who owns each line, and the orchestrator derives the `spec-route:` line after the switch because it depends on complexity.
+The accuracy worker writes `issue-summary.md` from its template. The estimate job adds only the lines and the section that the table below gives to the lookup script. The lookup script is the only writer of these new lines, so one place enforces who owns each line. The `spec-route:` line depends on complexity, but no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it.
 
-| Line | Phase 1 (shadow) | Phase 2 (switch) | Phase 3 (adopted) |
+| Line | Phase 1 (shadow, before the switch) | Phase 2 (switch, live) | Phase 3 (adopted) |
 |---|---|---|---|
 | `- Type:` | accuracy worker | accuracy worker | accuracy worker |
 | `- Complexity:` | accuracy worker (today's rubric) | lookup script | lookup script |
 | `- Effort estimate: N hours` | accuracy worker (today's number) | lookup script, equal to `Total:` | lookup script: the class p50, else a coarser key, else `Total:` |
-| `- spec-route:` | accuracy worker | orchestrator, derived from the two lines above | same |
+| `- spec-route:` | accuracy worker | accuracy worker (no step derives it from the two lines above yet) | same |
 | `- Estimate basis:` | lookup script, not read by any rule | lookup script, not read by any rule | lookup script |
 | `## Effort breakdown` section (its heading says "worker estimate, not measured", and in phase 1 also that no rule uses it) | lookup script, written from the estimate agent's output | same, without the words about no rule using it | same |
 
@@ -51,7 +51,7 @@ The headline line is always `- Effort estimate: <number> hours`. The output of t
 - `no adopted reference class: worker breakdown total`
 - `no subsystem registry for <repo>`
 - `no table: <cause>`, where `<cause>` is `missing`, `invalid`, `unsupported schema`, `registry changed since table <date>`, `definitions changed since table <date>` or `repository not covered`
-- `estimate job: <failure cause>` (phase 1 only)
+- `estimate job: <failure cause>`
 - `no predicted paths`
 
 A class with fewer records than the floor is thin and shows no median and no quantile: the basis shows n alone at n of 1 or 2, n with the observed minimum and maximum at n of 3 or more, and `no records for class <key>` at n of 0; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.
@@ -60,7 +60,7 @@ The breakdown lines keep a fixed grammar so a test can parse them: `- <id> | <ki
 
 ## Phases
 
-Phase 1 is live. A claim computes, records and reports an estimate in shadow mode, and the headline line `- Effort estimate: N hours` is still the number of the accuracy worker, which also still writes the `Complexity:` and `spec-route:` lines by the rubric of `refs/claim.md`. Phase 2, the switch, is blocked: it needs issue 772 to have merged and Clay's approval of a before-and-after table of launch levels and chains. Phase 3, adoption, is blocked: it needs prospective shadow records, which do not exist yet, and the acceptance values that Clay owns. Both are on record in the status document `estimator-status.md` in the evidence folder of the repository, which also lists what is built, what unblocks each phase and the owner values that are still `null`. The `phase` key of the constants block changes only in the switch commit, to 2, and in an adoption commit, to 3.
+Phase 2, the switch, is live from the switch commit. Issue 772 merged on 3 Dec 2026, Clay's decisions of 3 Dec 2026 set the owner values and stand as his approval of the switch, and the before-and-after table of launch levels and chains is in the description of the pull request that carries the switch. A claim still computes, records and reports an estimate, and the lookup script now writes the headline line `- Effort estimate: N hours` as the breakdown `Total:` and the `Complexity:` line as `complex` for a complex change, else `simple` when the `Total:` is at most `band_simple_medium_h` and `medium` above it. A line the estimate cannot set keeps the value the accuracy worker wrote by the rubric of `refs/claim.md`: both lines when the estimate job fails, and the `Complexity:` line when there is no structural word. The `spec-route:` line stays as the accuracy worker wrote it. Phase 3, adoption, is blocked: it needs prospective shadow records, which do not exist yet, and the acceptance values that Clay owns. Both are on record in the status document `estimator-status.md` in the evidence folder of the repository, which also lists what is built, what unblocks each phase and the owner values. The `phase` key of the constants block changes only in the switch commit, to 2, and in an adoption commit, to 3.
 
 ## Shadow records
 
@@ -68,21 +68,21 @@ A shadow record is plain JSON, one per run, and it is never edited. Each claim r
 
 ## Constants
 
-The fenced block below is the only machine-read part of this file. It is valid JSON, and every `null` in it is an owner value that Clay sets: no build and no claim chooses one, and Clay changes one by editing the block, with no code change.
+The fenced block below is the only machine-read part of this file. It is valid JSON, and every owner value in it is set by Clay: no build and no claim chooses one, and Clay changes one by editing the block, with no code change.
 
 ```json
 {
   "estimate_constants": {
-    "phase": 1,
-    "floor": null,
+    "phase": 2,
+    "floor": 3,
     "registry_path": ".dev/estimation/subsystems.json",
     "table_path": "data/estimate-table.json",
-    "primary_idle_s": null,
-    "clock_end": null,
-    "band_simple_medium_h": null,
-    "range_quantiles": null,
-    "allowance_form": null,
-    "allowance": null
+    "primary_idle_s": 900,
+    "clock_end": "merge",
+    "band_simple_medium_h": 4,
+    "range_quantiles": ["p25", "p75"],
+    "allowance_form": "total_share",
+    "allowance": 0
   }
 }
 ```
@@ -90,12 +90,12 @@ The fenced block below is the only machine-read part of this file. It is valid J
 | Key | Meaning | Set by |
 |---|---|---|
 | `phase` | `1`, `2` or `3`, as described under Phases | a reviewed commit |
-| `floor` | the fewest records a class needs to be shown with a median; `null` means every class is thin | Clay |
+| `floor` | the fewest records a class needs to be shown with a median; `null` means every class is thin | Clay, set 3 Dec 2026 |
 | `registry_path` | the path of the subsystem registry, relative to the root of the repository a claim runs in | fixed |
 | `table_path` | the path of the reference table, relative to the folder of this skill | fixed |
-| `primary_idle_s` | the idle threshold T in seconds, as defined under time basis | Clay |
-| `clock_end` | `merge` or `close`, as defined under time basis | Clay |
-| `band_simple_medium_h` | the simple versus medium band on the breakdown `Total:`, in hours; while it is `null` the simple and medium bands stay as `refs/claim.md` has them | Clay |
-| `range_quantiles` | the quantiles that make the range of a class; `null` means no range and no `Estimate check:` line | Clay |
-| `allowance_form` | the form of the standard allowance, as defined under time basis | Clay |
-| `allowance` | the value of the standard allowance in that form | Clay |
+| `primary_idle_s` | the idle threshold T in seconds, as defined under time basis | Clay, set 3 Dec 2026 |
+| `clock_end` | `merge` or `close`, as defined under time basis | Clay, set 3 Dec 2026 |
+| `band_simple_medium_h` | the simple versus medium band on the breakdown `Total:`, in hours; while it is `null` the simple and medium bands stay as `refs/claim.md` has them | Clay, set 3 Dec 2026 |
+| `range_quantiles` | the quantiles that make the range of a class; `null` means no range and no `Estimate check:` line | Clay, set 3 Dec 2026 |
+| `allowance_form` | the form of the standard allowance, as defined under time basis | Clay, set 3 Dec 2026 |
+| `allowance` | the value of the standard allowance in that form | Clay, set 3 Dec 2026 |
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
index a7193e0fd..bba4272e4 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
@@ -10,7 +10,7 @@ Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.
 - spec-route: <design | brainstorm> — <one-line reason> (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)
 
 <!-- estimate:begin -->
-## Effort breakdown (worker estimate, not measured, not used for routing)
+## Effort breakdown (worker estimate, not measured)
 
 <One line per piece and the Total line, written by the lookup script after the worker returns; leave this block as it is.>
 


Codegraph context
index_state: fresh
checked_at: 2026-12-03T20:32:18Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
call codegraph only when index_state: fresh, never to widen scope
Q2b: not run for this task (no source symbol changed).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
