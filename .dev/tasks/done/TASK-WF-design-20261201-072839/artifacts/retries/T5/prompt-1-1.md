1ab62e6739b6fc027e5363a2e7e753797acb1711
Review one task for spec compliance.

Task brief: ## Task 5: Add the skill sentence to the Wave 8 paragraph

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/SKILL.md`, in the Wave 8 paragraph (line 92, beginning "9. **Wave 8, launch.**"), insert the sentence of spec section 5.3 (the fenced text) directly after the sentence "The agent, not this skill, runs the steps." Change nothing else on that line.

Acceptance criteria (ids as written here):
T5.AC1: T17 passes.
T5.AC2: `uv run pytest tests/skills/test_issue_protocol.py -q` passes, including every test that reads `SKILL.md`.
Global constraints: - Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`, apart from the files a task writes to its own `./artifacts/` folder. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
Start sha: 1ab62e6739b6fc027e5363a2e7e753797acb1711
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 528096fc4..f0a2b1bac 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -89,7 +89,7 @@ Load `refs/claim.md` now. `<N>` is the issue number, `<D>` = `.dev/issues/<N>/`.
 6. **Wave 5, next steps.** Load `refs/chains.md`. Without `--stage`, invoke `Skill sc-recommend` with the goal format of `refs/chains.md` and save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`; with `--stage`, do not invoke it and write `<D>/recommend.md` as the one `Skipped: --stage <stage> ...` line (`refs/claim.md` Wave 5). Write `<D>/next-steps.md` from `templates/next-steps.md`, starting with the `/model` tier line and carrying the `Plan boundary: after step <K>` line (and, with `--stage`, the `Stage:` and `Level:` lines and the stage command as step 1, `refs/claim.md` Wave 5). This wave also sets the level `<L>`: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` picks from the issue. Unless `--pipeline none`, render `<D>/launch-prompt.md` with `orca_worktree.py prompt` (passing `--stage <stage>` when given; the script keeps the existing prompt only while a launch entry's worktree still exists).
 7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 and Wave 8, except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
 8. **Wave 7, worktree.** Not for `--pipeline none`. `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <D>` creates or reuses the worktree and copies `<D>` into it. The step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step. Every failure is a warning: the claim `status` stays `success`.
-9. **Wave 8, launch.** Only when `--pipeline` is not `none` and Wave 7 `status` is `created` or `reused`: `orca_worktree.py launch --number <N> --source <D> --level <L> [--submit]` first checks that the launch-level guard would be effective (the IR-4 preflight; read only) and refuses the launch with `W-ENFORCEMENT-ABSENT` when the guard is missing or not effective (no agent starts and no launch record is written); otherwise it starts one agent in the worktree at the chosen level, behind the ccsession shim, and records the level for the enforcement hook, installs the L2 pre-push hook in the clone's shared hooks directory (`install_l2`) and adds the warning `W-L2-ABSENT` when that hook is not in effect (the launch still goes ahead: the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`, so this stays a warning). The agent, not this skill, runs the steps. Ship gate: open. OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True` (one boolean for all levels), so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure; a prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it, because the guard never reads who sent the turn, and a commit or a push is never unlocked; the three seen in run FS are in `sc-issue-launch-level-hook.md`, section 19.8, with the evidence). Every failure, a refusal included, is a warning. Then print the final output of `refs/claim.md` (worktree line, tracking note, launch result with its release instruction and L1/L2 layer status lines, every warning with its remedy line), the return contract, and STOP. `<L>` is the same level as in Wave 5.
+9. **Wave 8, launch.** Only when `--pipeline` is not `none` and Wave 7 `status` is `created` or `reused`: `orca_worktree.py launch --number <N> --source <D> --level <L> [--submit]` first checks that the launch-level guard would be effective (the IR-4 preflight; read only) and refuses the launch with `W-ENFORCEMENT-ABSENT` when the guard is missing or not effective (no agent starts and no launch record is written); otherwise it starts one agent in the worktree at the chosen level, behind the ccsession shim, and records the level for the enforcement hook, installs the L2 pre-push hook in the clone's shared hooks directory (`install_l2`) and adds the warning `W-L2-ABSENT` when that hook is not in effect (the launch still goes ahead: the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`, so this stays a warning). The agent, not this skill, runs the steps. No script checks whether a pull request body says `Fixes` or `Refs`; the agent that writes the body chooses, by step 3 of the `submit` block in `templates/launch-prompt.md`. Ship gate: open. OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True` (one boolean for all levels), so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure; a prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it, because the guard never reads who sent the turn, and a commit or a push is never unlocked; the three seen in run FS are in `sc-issue-launch-level-hook.md`, section 19.8, with the evidence). Every failure, a refusal included, is a warning. Then print the final output of `refs/claim.md` (worktree line, tracking note, launch result with its release instruction and L1/L2 layer status lines, every warning with its remedy line), the return contract, and STOP. `<L>` is the same level as in Wave 5.
 
 ## Create mode
 

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed text is prose in the Wave 8 paragraph of src/superclaude/skills/sc-issue-protocol/SKILL.md; it defines no symbol. Readers of SKILL.md outside the touched set: tests/skills/test_issue_protocol.py (tests that read the skill file) and tests/skills/test_launch_prompt_handoff.py (T17). Nothing else cites this line.
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t5-checks.log under .dev/tasks/to-do/TASK-WF-design-20261201-072839/ holds the T17 run and the pytest summary of five test files.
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
