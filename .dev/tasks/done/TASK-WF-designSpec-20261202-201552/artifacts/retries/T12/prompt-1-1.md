80e886a63d53343802021d50e6a07225651010a6
Review one task for spec compliance.

Task brief: ## Task 12: Add the goal line, the next-steps line, the claim-comment line and the SKILL.md rows

Depends on: Task 1

Add lines to four files (requirements FR-12, FR-15, FR-16, FR-17, FR-22, SK-02; `./source.md` section 6):

- `src/superclaude/skills/sc-issue-protocol/refs/chains.md`: one added line inside the goal block of the section `## Goal sent to /sc:recommend` (the code block at lines 47-54): `The issue body's Fix approach is an agent's proposal, not an approved plan.` The rows and the stage chains do not change.
- `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md`: one added line, shown only without `--stage`: `Route floor: <held | applied, /sc:recommend started at <command> | not applicable>`, written as an angle-bracket note in the style of the existing `<Only with --stage: ...>` line without touching that line.
- `src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md`: one added line before the closing marker, shown only with `--pipeline none` and without `--stage`: the route floor result, `next-steps.md sha256 <16 hex>` (the hash of the final file, from step 4a of Task 11), and the sentence that only the model-run check ran.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md`: an `E-ROUTE-FLOOR` row in the Error handling table (after the row for `E-ASSIGN-FAILED`, line 192; the scenario is the second failed check at Wave 5 step 2a, a failed check at step 4a, or a check that could not run, the behaviour is STOP before Wave 6 with nothing posted and the assignment kept), and `refused` added to the `handoff_status` list at line 148 with one sentence in the paragraph at line 153 saying it is the `refused:<code>` of `handoff-create`.

Acceptance criteria:
- `git diff -U0 -- src/superclaude/skills/sc-issue-protocol/refs/chains.md src/superclaude/skills/sc-issue-protocol/templates/next-steps.md | grep -cE '^-[^-]'` prints `0`.
- The stage pin test of Task 1 passes and `tests/skills/test_issue_protocol.py` passes (including the posted-markers tests that read the last line of `claim-comment.md`).
- `make sync-dev` completes without error after the edits.

AC ids (source order):
T12.AC1: `git diff -U0 -- src/superclaude/skills/sc-issue-protocol/refs/chains.md src/superclaude/skills/sc-issue-protocol/templates/next-steps.md | grep -cE '^-[^-]'` prints `0`.
T12.AC2: The stage pin test of Task 1 passes and `tests/skills/test_issue_protocol.py` passes (including the posted-markers tests that read the last line of `claim-comment.md`).
T12.AC3: `make sync-dev` completes without error after the edits.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 80e886a63d53343802021d50e6a07225651010a6
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index f4fd2e8dc..6d6a973c3 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -145,12 +145,12 @@ worktree_path: <absolute path or null>
 worktree_branch: <branch or null>
 worktree_match_key: marker | record | basename | branch | null
 worktree_warning: <W- code or null>
-handoff_status: written | already | blocked | not_requested
+handoff_status: written | already | blocked | refused | not_requested
 handoff_state: <state of the handoff record or null>
 handoff_warning: <W- code or null>
 ```
 
-For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `handoff_status` is `not_requested` for `--pipeline none` (and `handoff_state` and `handoff_warning` are `null`). `worktree_match_key` is `null` for a newly created worktree. When `worktree_status` is `failed` the handoff is still written with `outcome: failed`: `handoff_status` is then `written` and the coordinator starts no agent for it. `handoff_status` is the `status` of `handoff-create` (`written`, `already` for an identical handoff left unchanged, `blocked` when an earlier handoff of the issue is still open) and `handoff_state` is its `state`. `handoff_warning` is the first warning stored in the handoff, such as `W-FIRST-TAB-LEFT`, else `null`. The claim `status` stays `success` through any worktree or handoff warning. `<D>/launch-result.json` is the legacy file of the retired manual `launch` path of `orca_worktree.py`: it holds the full JSON of a `launched` or `failed` manual launch, and the claim neither runs that path nor writes the file. For `handoff_status: already` or `blocked` with `--stage implement` the claim writes no new handoff and writes `continue: implement` to `<worktree>/.dev/issues/<N>/continue.md` (the worktree copy, never the claim checkout; `refs/claim.md` Wave 8).
+For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `handoff_status` is `not_requested` for `--pipeline none` (and `handoff_state` and `handoff_warning` are `null`). `worktree_match_key` is `null` for a newly created worktree. When `worktree_status` is `failed` the handoff is still written with `outcome: failed`: `handoff_status` is then `written` and the coordinator starts no agent for it. `handoff_status` is the `status` of `handoff-create` (`written`, `already` for an identical handoff left unchanged, `blocked` when an earlier handoff of the issue is still open, `refused` when it printed `refused:<code>`, the route floor refusal, with no handoff written and `handoff_state` `null`) and `handoff_state` is its `state`. `handoff_warning` is the first warning stored in the handoff, such as `W-FIRST-TAB-LEFT`, else `null`. The claim `status` stays `success` through any worktree or handoff warning. `<D>/launch-result.json` is the legacy file of the retired manual `launch` path of `orca_worktree.py`: it holds the full JSON of a `launched` or `failed` manual launch, and the claim neither runs that path nor writes the file. For `handoff_status: already` or `blocked` with `--stage implement` the claim writes no new handoff and writes `continue: implement` to `<worktree>/.dev/issues/<N>/continue.md` (the worktree copy, never the claim checkout; `refs/claim.md` Wave 8).
 
 `pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` (Wave 5) picked. A `handoff_status` of `already` or `blocked` keeps the level of the stored handoff: read it with `superclaude issue-pipeline handoff-show <D> --issue <N>`, because the stored level wins over the level picked in Wave 5.
 
@@ -190,6 +190,7 @@ On a STOP, also print the STOP code and its message.
 | `issue-worker-t3`, `issue-worker-t2`, `issue-judge-t3` or `issue-judge-t2` spawn fails because its picker ID is not served, or the T2 fallback run is not served | STOP `E-TIER-UNAVAILABLE` naming the agent file and picker ID; no alias fallback |
 | Worker returns no file, or an empty one | Retry that worker once; then STOP `E-WORKER-NO-OUTPUT` with the path expected |
 | `gh issue edit <N> --repo <R> --add-assignee @me` fails | STOP `E-ASSIGN-FAILED` before ClickUp and before any comment |
+| The route floor check (Wave 5 step 2a) fails a second time after the one rewrite, the check of step 4a fails, or the check cannot run (exit 2, `superclaude` missing) | STOP `E-ROUTE-FLOOR` before Wave 6 naming the reason; nothing is posted and the assignment stays |
 | ClickUp skipped, not found, ambiguous, already assigned or error | Continue; the claim comment states the outcome |
 | `/sc:recommend` asks a question or finds no route (a `--stage` claim never calls it) | Record it in `recommend.md`; `next-steps.md` uses the default row from `refs/chains.md` and says so |
 | `gh issue comment <N> --repo <R>` or the `gh api -X PATCH repos/<R>/issues/comments/<id>` edit fails | STOP `E-POST-FAILED`; files stay in `.dev/issues/<N>/`; a re-run edits rather than duplicates because of the markers |
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/chains.md b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
index 0840066fa..480edab64 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/chains.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
@@ -51,6 +51,7 @@ Summary: .dev/issues/<N>/issue-summary.md
 Suggested route (default row "<Type>, <complexity>" of the /sc:issue chains):
 <tier line>
 <the numbered chain of that row, one step per line>
+The issue body's Fix approach is an agent's proposal, not an approved plan.
 ```
 
 Save the skill's output verbatim to `.dev/issues/<N>/recommend.md` from `templates/recommend-record.md`. When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and write `next-steps.md` from the default row, saying so. When it chooses a different route, `next-steps.md` follows `/sc:recommend` and names the unused default row in one line (default D23).
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md b/src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md
index 2eb7a4947..dd6872855 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md
@@ -20,4 +20,6 @@
 
 These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.
 
+<Only with --pipeline none and without --stage: "Route floor: <held | not applicable>; next-steps.md sha256 <first 16 hex characters of next_steps_sha256 of the final file, from step 4a of `refs/claim.md` Wave 5>. Only the model-run check ran: no hook checks this file later.">
+
 <!-- sc:issue:claim -->
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md b/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md
index b31305cab..de19c3e62 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md
@@ -4,6 +4,7 @@
 
 Plan boundary: after step <K>
 <Only with --stage: the two lines "Stage: <research|spec|plan|implement|debug>" and "Level: <none|worktree|full|full --submit>"; the steps are then the stage's chain for the level (`refs/claim.md` Wave 5): at levels none and worktree only the stage's own command; at levels full and full submit research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The implement step is `/sc:implement <tasklist path>` with the path from the tasklist locator (`refs/claim.md` Wave 5)>
+<Only without --stage: the line "Route floor: <held | applied, /sc:recommend started at <command> | not applicable>", written by the route floor step 2a of `refs/claim.md` Wave 5>
 
 Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.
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
