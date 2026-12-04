79f660b8b3b4b3175191ed7a0a2ad270c2fedaa5
Review one task for spec compliance.

Task brief: ## Task 5: Reword step 4a and pin the wording

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, step 4a (Wave 5): replace `keep its `next_steps_sha256` and its result line for Wave 6` by `keep its `next_steps_sha256` and the `floor` and `reason` values it prints for Wave 6`, because `route-floor check --json` prints one JSON object and no result line (source section 4, item 5). In `tests/skills/test_issue_protocol.py`, in `test_route_floor_step_4a_sits_between_wave_5_steps_4_and_5`, add assertions that `result line` is not in the step 4a line and that the line names `floor` and `reason`. The Wave 6 sentence about the claim comment (`the route floor result`) stays as it is.

AC ids (T5):
T5.AC1: Step 4a no longer contains the words `result line` and names `floor` and `reason`.
T5.AC2: `uv run pytest tests/skills/test_issue_protocol.py -k step_4a` passes and fails when the old wording is restored.
Global constraints: - Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.
Start sha: 79f660b8b3b4b3175191ed7a0a2ad270c2fedaa5
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index e3d445e7c..d13a98c6b 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -106,7 +106,7 @@ Load `refs/chains.md`.
    What the check guarantees: for a feature whose `issue-summary.md` says medium or complex, or cannot be read, claimed without `--stage`, `handoff-create`, `launch` and `enforce` refuse unless the steps of `next-steps.md` put `/sc:brainstorm` and then `/sc:design` before the first `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` step. A malformed or shell step is refused for any claim without `--stage`, bug and simple claims included. How far an agent runs after that stays as it is today: the `--pipeline` level sets it. Not covered: `--pipeline none` (only this model-run check), a typed `--stage`, a launch prompt edited by hand to hold a `Stage:` line (the check treats that line as proof that `--stage` was typed), an agent started outside `launch` and `enforce`, a misjudged type or complexity, and an agent that does not follow `next-steps.md` in order.
 3. Launch level rule: Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`. What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.
 4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1` (so it does for the implement stage at level `worktree`). Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
-4a. Without `--stage`, run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md` again on the final `<D>/next-steps.md` (step 4 has set the `Plan boundary` line and the `Route floor:` line is in place) and keep its `next_steps_sha256` and its result line for Wave 6. A non-zero exit of this run is STOP `E-ROUTE-FLOOR` before Wave 6.
+4a. Without `--stage`, run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md` again on the final `<D>/next-steps.md` (step 4 has set the `Plan boundary` line and the `Route floor:` line is in place) and keep its `next_steps_sha256` and the `floor` and `reason` values it prints for Wave 6. A non-zero exit of this run is STOP `E-ROUTE-FLOOR` before Wave 6.
 4b. Check the step list of every `--stage` claim (a claim without `--stage` is not checked: its `Stage:` word comes from the file itself). Run `superclaude issue-pipeline steps-check --next-steps <D>/next-steps.md --stage <stage> --level <L>`, with `<L>` one of `none`, `worktree`, `full` or `full-submit` (`full-submit` when `--submit` was given). It prints `ok sha256=<hex>` or `refused:<reason>` and exits 1. On `refused:<reason>`, write `<D>/next-steps.md` again from `templates/next-steps.md` and check again, once; never rewrite a file that an open handoff of this issue already holds. A second refusal is a warning, never a STOP: print `W-NEXT-STEPS-INVALID <reason>`, where `<reason>` is the code printed after `refused:` (it already starts with `next-steps-`; add no second prefix). At `--pipeline none` the claim then ends as it does today, with no Wave 7 and no Wave 8: a bad step list is reported and does not block the start. At `worktree` and `full` skip Wave 7 and write the Wave 8 handoff with `--outcome blocked --reason <reason> --worktree-status none`, and without `--path`, `--branch`, `--match-key`, `--launch-prompt`, `--next-steps` and `--issue-summary` (the form of the failed-worktree handoff in Wave 8). The coordinator's own check of every adopted record is in `~/.claude/WORKER-CONTRACT.md` (H2).
 
 | Code | Remedy line |
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 3d7ddf7c7..f60a2469d 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2612,6 +2612,9 @@ def test_route_floor_step_4a_sits_between_wave_5_steps_4_and_5():
     assert four < four_a < five
     assert "route-floor check --json" in lines[four_a]
     assert "next_steps_sha256" in lines[four_a]
+    # `route-floor check --json` prints one JSON object, so there is no result line to keep
+    assert "result line" not in lines[four_a]
+    assert "`floor` and `reason`" in lines[four_a]
     assert "STOP `E-ROUTE-FLOOR` before Wave 6" in lines[four_a]
 
 

Codegraph context:
index_state=fresh checked_at=2026-12-04T06:20:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1108 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1108
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. Step 4a wording appears only in refs/claim.md (Grep over src, tests, plugins, docs); the Wave 6 sentence "the route floor result" is unchanged.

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
