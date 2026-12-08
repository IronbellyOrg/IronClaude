37e4d005ed5c6716b9bd1eb5cff3ef08b68b9ce2
Review one task for spec compliance.

Task brief: 
## Task 7: State the raise in the claim step text, the skill text and the two design records

Depends on: Task 6

Edit these places and nothing else in them:
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, Step 4b (line 68): replace "`spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value." with "when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers it, and a line the estimate cannot set keeps the worker's rubric value." Leave the worker's own route rule (line 65), failure rule f (line 86) and the later reader lines unchanged.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 4 entry (line 107): replace the first parenthetical "(`spec-route:` stays as the worker wrote it)" with "(and raise the `spec-route:` line to `brainstorm` when the new `Complexity:` is `complex`)"; the later failure clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" stays.
- `docs/designs/issue-watcher-status-pipelines.md`, line 77: replace the last sentence "No code judges it and no issue text reaches the brief." with "The only code that changes it is the claim's lookup script, which raises it to `brainstorm` when the estimate makes the issue complex and never writes `design`; no issue text reaches the brief."
- `.dev/estimation/evidence/estimator-status.md`, line 7: replace "and `spec-route:` stays as the accuracy worker wrote it (`refs/estimate.md`, Phases)" with "and the `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` (`refs/estimate.md`, Phases)".

Tests:
- In `tests/skills/test_issue_estimate_claim_wiring.py` update the Step 4b text test (T-13; comment at line 111, needle at lines 111 to 121): the comment says apply raises the route, the needle becomes the new clause, from "and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm`", and add `assert "`spec-route:` stays as the worker wrote it" not in wave4`. Keep the rule f assertion at line 123.
- Add `test_the_ownership_texts_name_the_raise` (T-14) to the same file: the `- spec-route:` row of `SK/refs/estimate.md` contains "the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex`"; that file contains neither "no step derives it" nor "stays as the accuracy worker wrote it"; `SK/SKILL.md` no longer contains "(`spec-route:` stays as the worker wrote it)".
- In `tests/issue_pipeline/test_brief.py` rename `test_the_spec_judgment_is_recorded_in_issue_summary_not_decided_by_code` (line 103) to `test_the_spec_judgment_is_recorded_in_issue_summary_and_only_raised_by_the_estimate` (T-15); change its docstring to say the worker writes the route and the lookup script may only raise it to `brainstorm`; its five assertions stay.

Acceptance criteria:
- T7.AC1: `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/issue_pipeline/test_brief.py -v` passes.
- T7.AC2: `grep -rnE 'stays as the (accuracy )?worker wrote it|No code judges it|no step (of the claim )?derives it' src/superclaude/skills/sc-issue-protocol docs/designs/issue-watcher-status-pipelines.md .dev/estimation/evidence/estimator-status.md` prints nothing after Tasks 6 and 7 (run it with plain `|` bars, never with `\|`).
- T7.AC3: `SK/templates/issue-summary.md`, `SK/templates/launch-prompt.md` and `brief.py` are unchanged (`git diff --stat` does not list them).

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 37e4d005ed5c6716b9bd1eb5cff3ef08b68b9ce2
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index a0a7b8592..13fe157b1 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -65,7 +65,7 @@ Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `c
 - always writes `<D>/issue-summary.md` from `templates/issue-summary.md`: what the issue asks for, the relevant files and systems (the cheatsheet), type, complexity, the effort estimate in hours using the rubric below (B3), the one `spec-route: design|brainstorm — <reason>` line (`design` only when the complexity is Simple or Medium and the issue states an acceptance criterion; anything else, and every Complex issue, is `brainstorm`, which hands off to `/sc:design`), and links to anything under `<D>/analysis/` (default D22);
 - returns both paths.
 
-**Step 4b: estimate job.** It runs only after both returned files exist (after the missing-file retry below when that was needed), never stops the claim, and adds the marked estimate block to `<D>/issue-summary.md`. In phase 3, adoption (`refs/estimate.md`, Phases), `apply` also rewrites the `Effort estimate:` line to the class p50 that `estimate_lookup.py apply` looks up when the class is not thin (the exact class, else the coarser key, reaches the floor), else to the breakdown `Total:` (the phase 3 column of the table of summary lines in `refs/estimate.md`), and the `Complexity:` line from the estimate; `spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value. Its run folder is `<D>/estimate/<run-id>/`, where `<run-id>` is a UTC timestamp `YYYYMMDDTHHMMSSZ`, a `-` and 6 hex characters, new for every claim run. Nothing deletes another run's files, a re-claim makes a new run folder, `apply` replaces only the marked block, and only `<D>/estimate/<run-id>/output.md` of the run id this step made is read or published.
+**Step 4b: estimate job.** It runs only after both returned files exist (after the missing-file retry below when that was needed), never stops the claim, and adds the marked estimate block to `<D>/issue-summary.md`. In phase 3, adoption (`refs/estimate.md`, Phases), `apply` also rewrites the `Effort estimate:` line to the class p50 that `estimate_lookup.py apply` looks up when the class is not thin (the exact class, else the coarser key, reaches the floor), else to the breakdown `Total:` (the phase 3 column of the table of summary lines in `refs/estimate.md`), and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers it, and a line the estimate cannot set keeps the worker's rubric value. Its run folder is `<D>/estimate/<run-id>/`, where `<run-id>` is a UTC timestamp `YYYYMMDDTHHMMSSZ`, a `-` and 6 hex characters, new for every claim run. Nothing deletes another run's files, a re-claim makes a new run folder, `apply` replaces only the marked block, and only `<D>/estimate/<run-id>/output.md` of the run id this step made is read or published.
 
 Preflight (before a): the estimator reads and writes files while it reads an issue text written by other people, so it runs only where its guard hook is sure to run. A frontmatter hook does not run for a plugin agent, and runs for a project agent only after the workspace trust step; a user-level agent (`~/.claude/agents/`) runs its hook without that step, and Claude Code prefers a project copy over a user-level one. Run `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" preflight --root <repository root> --jq "<output of command -v jq, empty when jq is not installed>"`; it prints `{"run": bool, "copy": "user"|"project"|"", "cause": ...}` and writes nothing. The rule it applies:
    - run with `copy` `user` when `~/.claude/agents/issue-estimator.md` is a file and the checkout has no project copy (`<repository root>/.claude/agents/issue-estimator.md`);
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 085bcba27..db79e0ade 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -104,7 +104,7 @@ Load `refs/claim.md` now. `<N>` is the issue number, `<D>` = `.dev/issues/<N>/`.
 3. **Wave 2, edge cases** from `scout.md`: a pull request is STOP `E-NOT-AN-ISSUE`; closed or assigned to someone else stops with the stated message and no write (B9); re-claim continues; earlier marked comment IDs are kept for Wave 6. A read-only blocker check follows (the GitHub "blocked by" list of the issue, read before the Wave 3 assignment): an open blocker is STOP `E-BLOCKED` naming each one, with no write; none or only closed blockers continues; an unreadable list continues and the final output says the check could not run.
 4. **Wave 3, assign.** `gh issue edit <N> --repo <R> --add-assignee @me` (failure STOP `E-ASSIGN-FAILED`, before ClickUp and any comment), then `scripts/clickup_claim.py` with stdout to `<D>/clickup.json`; every ClickUp outcome except an argument error is non-fatal.
 4b. **Wave 3b, prepare.** Only with `--prepare`: load `refs/prepare.md` and run `scripts/issue_prepare.py` with `--membership-reads 1`; its lines go to the final output and its JSON to `<D>/prepare.json`. Exit 1 or 2 is one warning line `prepare unchecked: <reason>`, never a STOP: the Wave 3 assignment already happened.
-5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings. Then step 4b (`refs/claim.md`, phase 3): `scripts/estimate_filter.py` writes the facts file and the pointer, the `issue-estimator` agent (never pass the `model` parameter) writes `<D>/estimate/<run-id>/output.md`, and `scripts/estimate_lookup.py` `validate-breakdown`, `classify` and `apply` add the marked estimate block to `<D>/issue-summary.md`, rewrite its `Complexity:` and `Effort estimate:` lines from the estimate (`spec-route:` stays as the worker wrote it) and write `result.json`; a failure is recorded as `estimate job: <cause>` and never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`. Then the orchestrator runs `scripts/issue_criteria.py extract` and `append` to put the issue's acceptance criteria into `<D>/issue-summary.md` (a failure is one warning, never a STOP).
+5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings. Then step 4b (`refs/claim.md`, phase 3): `scripts/estimate_filter.py` writes the facts file and the pointer, the `issue-estimator` agent (never pass the `model` parameter) writes `<D>/estimate/<run-id>/output.md`, and `scripts/estimate_lookup.py` `validate-breakdown`, `classify` and `apply` add the marked estimate block to `<D>/issue-summary.md`, rewrite its `Complexity:` and `Effort estimate:` lines from the estimate (and raise the `spec-route:` line to `brainstorm` when the new `Complexity:` is `complex`) and write `result.json`; a failure is recorded as `estimate job: <cause>` and never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`. Then the orchestrator runs `scripts/issue_criteria.py extract` and `append` to put the issue's acceptance criteria into `<D>/issue-summary.md` (a failure is one warning, never a STOP).
 6. **Wave 5, next steps.** Load `refs/chains.md`. Without `--stage`, invoke `Skill sc-recommend` with the goal format of `refs/chains.md` and save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`; with `--stage`, do not invoke it and write `<D>/recommend.md` as the one `Skipped: --stage <stage> ...` line (`refs/claim.md` Wave 5). Write `<D>/next-steps.md` from `templates/next-steps.md`, starting with the `/model` tier line and carrying the `Plan boundary: after step <K>` line (and, with `--stage`, the `Stage:` and `Level:` lines and the stage command as step 1, `refs/claim.md` Wave 5). This wave also sets the level `<L>`: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` picks from the issue. Unless `--pipeline none`, render `<D>/launch-prompt.md` with `orca_worktree.py prompt` (passing `--stage <stage>` when given; the script keeps the existing prompt only while a launch entry's worktree still exists).
 7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 (worktree) and Wave 8 (handoff), except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
 8. **Wave 7, worktree.** Not for `--pipeline none`. `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <D>` creates or reuses the worktree and copies `<D>` into it. The step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step. Every failure is a warning: the claim `status` stays `success`.
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index 8ca1c4055..789db9f2d 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -74,7 +74,7 @@ A `--pipeline none` claim writes no worktree record. The watcher stores the stag
 
 ## 6. "Well defined" for Spec (decision 5)
 
-The claim worker that writes `issue-summary.md` judges it, from the Complexity issue field and the summary text: `Simple` or `Medium` with a stated acceptance criterion is well defined (`/sc:design`); anything else, or `Complex`, is not (`/sc:brainstorm`, with a handoff to `/sc:design` for high complexity or scope). It records the verdict and the reason in one line of `issue-summary.md` (`spec-route: design|brainstorm — <reason>`). No code judges it and no issue text reaches the brief.
+The claim worker that writes `issue-summary.md` judges it, from the Complexity issue field and the summary text: `Simple` or `Medium` with a stated acceptance criterion is well defined (`/sc:design`); anything else, or `Complex`, is not (`/sc:brainstorm`, with a handoff to `/sc:design` for high complexity or scope). It records the verdict and the reason in one line of `issue-summary.md` (`spec-route: design|brainstorm — <reason>`). The only code that changes it is the claim's lookup script, which raises it to `brainstorm` when the estimate makes the issue complex and never writes `design`; no issue text reaches the brief.
 
 ## 7. The worker brief (levels `none` only)
 
diff --git a/.dev/estimation/evidence/estimator-status.md b/.dev/estimation/evidence/estimator-status.md
index 1f00c83c5..887865d0a 100644
--- a/.dev/estimation/evidence/estimator-status.md
+++ b/.dev/estimation/evidence/estimator-status.md
@@ -4,7 +4,7 @@ Written on 1 December 2026 for phase 1 and updated on 3 December 2026 for the sw
 
 ## 1. What phase 3 delivers and where each piece lives
 
-Phase 3, adoption, is live: a claim computes, records and reports an estimate, and the lookup script writes the headline line `Effort estimate:` as the class p50 (the median of active hours at the primary idle threshold) of the exact class when it reaches the floor, else of the coarser key (all issue types with the same structural word) when that reaches the floor, else as the breakdown `Total:`; when it falls back to the `Total:` after a class was looked up, the basis starts with `no adopted reference class: worker breakdown total`. The `Complexity:` line comes from the structural word and the simple versus medium band on the `Total:`, as in phase 2. A line the estimate cannot set keeps the value the accuracy worker wrote by the rubric of `refs/claim.md`, and `spec-route:` stays as the accuracy worker wrote it (`refs/estimate.md`, Phases).
+Phase 3, adoption, is live: a claim computes, records and reports an estimate, and the lookup script writes the headline line `Effort estimate:` as the class p50 (the median of active hours at the primary idle threshold) of the exact class when it reaches the floor, else of the coarser key (all issue types with the same structural word) when that reaches the floor, else as the breakdown `Total:`; when it falls back to the `Total:` after a class was looked up, the basis starts with `no adopted reference class: worker breakdown total`. The `Complexity:` line comes from the structural word and the simple versus medium band on the `Total:`, as in phase 2. A line the estimate cannot set keeps the value the accuracy worker wrote by the rubric of `refs/claim.md`, and the `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` (`refs/estimate.md`, Phases).
 
 - The command group `superclaude estimate`: `src/superclaude/cli/estimate/cli.py`, registered in `src/superclaude/cli/main.py`. Its seven subcommands are `survey`, `acquire`, `build-dataset`, `rebuild`, `table`, `build-table` and `collect`.
 - The promoted evidence modules behind the first six commands: `src/superclaude/cli/estimate/` (`visibility.py`, `adapters.py`, `survey.py`, `acquire.py`, `records.py`, `active_time.py`, `build_dataset.py`, `classify_paths.py`, `table.py`, `transcripts.py`, `rebuild.py`). The old tool files under `.dev/estimation/tools/` are thin stubs that point at them.
diff --git a/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
index e4c66aeea..594056cef 100644
--- a/tests/skills/test_issue_estimate_claim_wiring.py
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -108,7 +108,7 @@ def test_wave4_names_the_estimate_job_and_what_it_runs():
         'uv run --no-project python "<skill base>/scripts/estimate_lookup.py" '
         "validate-breakdown"
     ) in wave4
-    # phase 3: apply rewrites two lines, spec-route stays with the worker
+    # phase 3: apply rewrites two lines and raises spec-route to brainstorm for complex
     assert (
         "In phase 3, adoption (`refs/estimate.md`, Phases), `apply` also rewrites the"
         " `Effort estimate:` line to the class p50 that `estimate_lookup.py apply`"
@@ -117,8 +117,10 @@ def test_wave4_names_the_estimate_job_and_what_it_runs():
     assert (
         "else to the breakdown `Total:` (the phase 3 column of the table of summary"
         " lines in `refs/estimate.md`), and the `Complexity:` line from the estimate;"
-        " `spec-route:` stays"
+        " when `apply` sets `Complexity:` to `complex` it also raises the"
+        " `spec-route:` line to `brainstorm`"
     ) in wave4
+    assert "`spec-route:` stays as the worker wrote it" not in wave4
     # a failed job leaves all three lines with the worker
     assert "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone" in wave4
 
@@ -179,6 +181,21 @@ def test_claim_mode_item_5_of_skill_md_names_step_4b():
         assert needle in item, needle
 
 
+def test_the_ownership_texts_name_the_raise():
+    estimate = (SKILL / "refs/estimate.md").read_text(encoding="utf-8")
+    rows = [ln for ln in estimate.splitlines() if ln.startswith("| `- spec-route:`")]
+    assert len(rows) == 1
+    assert (
+        "the lookup script raises it to `brainstorm` when it sets `Complexity:` to"
+        " `complex`"
+    ) in rows[0]
+    for stale in ("no step derives it", "stays as the accuracy worker wrote it"):
+        assert stale not in estimate, stale
+    assert "(`spec-route:` stays as the worker wrote it)" not in SKILL_MD.read_text(
+        encoding="utf-8"
+    )
+
+
 def test_wave5_step_3_keeps_its_pinned_sentence_starts():
     """Only the pinned sentences are asserted, so a later label does not break it."""
     wave5 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 5)
diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index a1325b017..ab38815f5 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -100,8 +100,10 @@ def test_the_spec_row_follows_the_route_of_the_judgment() -> None:
     assert "worker-spec/merged-requirements.md" in commands[1]
 
 
-def test_the_spec_judgment_is_recorded_in_issue_summary_not_decided_by_code() -> None:
-    """The claim worker writes `spec-route: design|brainstorm — <reason>`; the brief only reads it."""
+def test_the_spec_judgment_is_recorded_in_issue_summary_and_only_raised_by_the_estimate() -> (
+    None
+):
+    """The claim worker writes `spec-route: design|brainstorm — <reason>`; the lookup script may only raise it to `brainstorm`; the brief only reads it."""
     summary = SUMMARY_TEMPLATE.read_text()
     assert "- spec-route: <design | brainstorm> — <one-line reason>" in summary
     claim = CLAIM_REF.read_text()


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep the replaced phrases over src, tests, docs, .dev/estimation): the task changes prose in refs/claim.md (Step 4b), SKILL.md (claim-mode item 5), docs/designs/issue-watcher-status-pipelines.md line 77 and .dev/estimation/evidence/estimator-status.md line 7, plus one renamed test and two edited/added tests. No symbol changed. The readers of the replaced Step 4b sentence are the claim-wiring test (updated, T-13) and test_issue_estimate_claim_wiring's rule f assertion (unchanged, still green). The brief template files and brief.py are unchanged (git diff --stat lists none). The renamed test in tests/issue_pipeline/test_brief.py has no other reference to its old name. The repo grep for the three stale phrases over the skill folder, the design doc and the status file prints nothing. Both touched test files ran green (201 tests).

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
