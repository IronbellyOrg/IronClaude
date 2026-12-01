11e09c32789eccf1dee88f57797e86a4f668ee64
Review one task for spec compliance.

Task brief: ## Task 4: Add one coverage-limit bullet to the worker contract and pin it

Depends on: Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md`: add one bullet directly after the bullet that begins "Worktree, then worker." (line 316 at HEAD aa48fb18e), reading in substance: "Worker settings. For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt." Use the installed-skill wording of the neighbouring bullet; name no `src/superclaude/...` path in this text, do not put the script file name in backticks (a backticked script name makes the contract test ask for the child-setup phrases on that line), and do not write the substring `--worktree new-child` on the line.

Edit `tests/skills/test_worker_contract.py`: add one `RULE_PHRASES` entry (key without the `api-error-` prefix, for example `"worker-settings-coverage"`, value `(None, [fragments of the bullet])`) so the presence and removal tests that are parametrized over `RULE_PHRASES` cover it, and one test, in the style of the existing tests that call `_bullet(start)` (defined at line 3787; for example the test at line 4001), that the new bullet appears once, after the "Worktree, then worker" bullet, contains "empty prompt" and does not contain the word "normally".

Acceptance criteria:
- `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` shows exactly one added line and no removed line, so the input veto (line 141), the S3 and S11 gates (lines 124 and 132), the idle-prompt continuation lines (lines 321-324) and every line pinned by the tests at lines 241, 370, 531 and 3916 and 4007 keep their text.
- `uv run pytest tests/skills/test_worker_contract.py -v` passes in full, including the test that every line holding `--worktree new-child` also holds `--setup skip` (lines 920-932).
- `make sync-dev` and `make verify-sync` still exit 0 if the first needs a re-run after this edit.
Global constraints: 
- Plan only until a person approves it: `/sc:implement` runs only after the coordinator relays the owner's approval of this plan's hash; nothing here is committed, pushed or posted, and no pull request is opened by the plan.
- Edit only the files a task names. Never edit `~/.claude/settings.json`, the installed `~/.claude/WORKER-CONTRACT.md` (the contract source is `src/superclaude/core/WORKER-CONTRACT.md`; `superclaude install` carries it to `~/.claude`) or `src/superclaude/skills/ccsession-tag/ccsession-orca`. Task 2 proves this with a checksum taken before and after the change.
- The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; the planner confirmed that rule with `git check-ignore` when the plan was written, and the executor does not re-run it (Task 6 pins it inside pytest). It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
- Decision for the approver (consumer unknown): the "stays untracked" guarantee rests on this repository's `.gitignore` rule above, and the worktree step is written for the origin repository of a claim, which is this repository. In another repository without that rule the file would be untracked but not ignored; this plan does not add an ignore check to the writer, because every existing happy-path test builds a fixture repository without that rule and would then print a warning. Task 6 pins the rule in this repository instead.
- Keep the contract rule "send nothing when unsure" for person sessions and for any worker that still shows text in its input box: no line of `src/superclaude/core/WORKER-CONTRACT.md` is removed or reworded by this plan, and the lines holding the input veto and the idle, empty prompt gates stay byte-identical.
- Overlap with issue 949 (open, plan approved; per the source it also edits `orca_worktree.py` in its Tasks 10 to 12, the `enforce` subcommand and Wave 8): the order is that this change goes after 949's pull request or lands in separate code that touches none of 949's lines. Here the new code is one new function placed next to `write_record`, one added call inside `finish()`, one new entry in `WARNING_ORDER`, and appended tests and docs; `cmd_launch`, `enforcement_preflight`, `read_settings` and `install_l2` are not touched. When the first version of this plan was written, `git log origin/integration..ironbelly/issue-949` was empty and 949's plan was not readable from this worktree, so the line ranges 949 will edit are UNVERIFIED; Task 1's start condition therefore asks for evidence from 949's branch before any edit. Whoever lands second rebases on `origin/integration` and re-runs the test files named in Tasks 5 and 6.
- Workers already running when this change ships (issues 468, 942, 949 and 950) keep Claude Code's prompt suggestions until they are restarted: the file is read when a session starts, and the writer does not touch a running session. A worker started in a worktree that the worktree step did not prepare is not covered either.
- Facts from the official documentation (read by the coordinator on 2026-11-30, quoted in `./source.md`): `promptSuggestionEnabled` is a settings key allowed in user, project, local and managed files; `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false` takes precedence over it, with off values `0`, `false`, `no`, `off` in any casing. NOT verified: whether one switch removes both the startup example and the next-prompt suggestion, the setting's default and complete allowed values, and whether a value in the settings `env` block is read before the suggestion feature starts. The plan writes the boolean `false` for the setting and the string `"false"` for the environment entry (settings `env` values are strings; this type choice is UNVERIFIED), and no document written by this plan states the result as established: the contract bullet says the file is intended to switch suggestions off, until the live check in Task 7 has been run.
- Decisions recorded by the planner, for the approver to accept or change: a failed or refused settings write is a warning (`W-WORKER-SETTINGS-FAILED`) and never changes the worktree `status`, matching the rule that every worktree-step failure is a warning (`src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 7); the contract gets one bullet that states the coverage limit and does not require a coordinator to prepare other worktrees, because no step exists that prepares a worktree without an issue number and claim folder; an existing invalid or unsafe settings file is never rewritten.
- Not in scope: the technical reference and design documents that restate the worktree warning codes (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 547, 1411 and 1621, and `docs/designs/sc-issue-claim-pipeline-flag.md` line 287) are not pinned by tests and are a follow-up; a new subcommand that prepares worktrees made by other paths is not built; the definition of "empty prompt" proposed by the earlier troubleshoot report for issue 942 is a separate change.
- The live check in Task 7 needs a disposable Claude Code session and `orca terminal read`, which the launch-level guard forbids an executor session from running; Task 7 therefore writes the procedure and a person or an authorized coordinator runs it. Whether `orca agent launch` accepts a launch without `--prompt` is UNVERIFIED; Task 7 names the fallback.
Start sha: 11e09c32789eccf1dee88f57797e86a4f668ee64
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 9c0831403..b8aeb6743 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -314,6 +314,7 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
 - **Status to command (level `none` only).** The coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it. Ready, Backlog, In progress, In review and Done start nothing. Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent, which runs the stage command from its launch prompt; the coordinator starts no worker for them and no brief has a level slot. The end Status of every stage is In review. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check.
 - **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
 - **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree without launching an agent of its own (it must copy the claim's issue folder in first), then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it, so the worker is that worktree's agent and the worktree is never left without one or used by anyone else.
+- **Worker settings.** For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt.
 - **Plan approval.** The worker asks once with the plan path, file list and plan hash. Post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status --repo <the issue's repo>` at each gate or wake. The automatic approval record is the claim-time approval kept in `dispatch.json` plus the adoption row; it is never the plan-hash row, and `stage-status` refuses a claim-time approval dated before the plan reply (`label-before-plan`). Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash and `stage-status` reports the approval as accepted. On approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row `instructed` and then, from the worker's ack, `acked` (`record-mark`).
 - **Route B adds no exception to "never answer a person prompt".** The worker's plan boundary is crossed by the reply to its own `ask`, which is not a person prompt, so the coordinator types nothing into a worker's terminal for this flow.
 - **Completion.** After the coordinator has read a level-`none` worker's `worker_done` contract, or a launched agent's result file `.dev/issues/<N>/result.md` (noticed through the `/sc:sweep` report it already reads, WC-16), it runs `superclaude issue-pipeline complete --repo <the issue's repo> --issue <N> --project-id <the Project id from the repo's watcher config> --run <the approval event id of this run, from the issue's dispatch.json entry> --outcome <succeeded|failed|blocked|partial> [--stage <research|spec|plan|implement|debug>] [--summary <the result file>]`, only under that issue's grant row. `--stage` is the last stage of the chain the agent ran; one approval then carries one result comment per stage, and a repeat of the same stage posts nothing new. The verb prints one closed word (a `refused:` or `failed:` word exits 1) and echoes no issue text. It posts one result comment per run; only `succeeded` moves the Status, to In review, and a failed, blocked or partial outcome never moves the Status. A worker and a launched agent never run this verb. The launch-level guard refuses it by a text pattern that is best effort; the grant-row rule is the control.
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 22612b1ef..57c4c82db 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -380,6 +380,14 @@ RULE_PHRASES = {
             "This holds in every repository, IronClaude included",
         ],
     ),
+    "worker-settings-coverage": (
+        None,
+        [
+            "is intended to switch Claude Code's prompt suggestions off in the worker started there",
+            "It covers only worktrees that step prepared",
+            "text after the prompt mark is never an empty prompt",
+        ],
+    ),
     "git-github-ownership": (
         None,
         [
@@ -4011,6 +4019,15 @@ def test_continuation_out_of_in_review_reads_claim_status_and_checks_the_idle_pr
     assert "Before it sends" not in b
 
 
+def test_worker_settings_bullet_is_one_line_after_worktree_then_worker():
+    b = _bullet("- **Worker settings.**")
+    lines = _duties().splitlines()
+    assert lines.index(b) == lines.index(_bullet("- **Worktree, then worker.**")) + 1
+    assert "empty prompt" in b
+    assert "normally" not in b
+    assert "--worktree new-child" not in b
+
+
 def test_continuation_of_implement_only_through_continue_md():
     b = _bullet("- **Continuation of Implement.**")
     assert "Only through `<worktree>/.dev/issues/<N>/continue.md`" in b


Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-942
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-942
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: tests/skills/test_worker_contract.py (all 811 tests pass, incl. the new RULE_PHRASES entry's presence and removal tests and _check_repo_setup_gated); make sync-dev and make verify-sync exit 0. WORKER-CONTRACT.md has one added line and no removed line.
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
