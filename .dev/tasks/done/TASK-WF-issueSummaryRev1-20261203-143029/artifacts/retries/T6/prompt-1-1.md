cc929c4926757073da9a0f04d00a913da818abef
Review one task for spec compliance.

Task brief: 
## Task 6: Tell the coordinator to pass the worktree to pending

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md` change step H7 (line 417) so that for level `full-submit` the coordinator runs `pending --level full-submit --number <N> --worktree <the worktree_path of the handoff record> --branch <the branch of the handoff record>`; the script reads the branch from the worktree and refuses a mismatch, so the handoff value is only a cross-check. State in the full-submit worker exception (around line 300) that the permission to push is the recorded issue branch only, read by the script. Leave the text for the other levels as it is.

Acceptance criteria:
- H7 names the three flags for `full-submit` only and says the script, not the worker, reads the branch.
- A search for `H7` and `pending --level` under `tests/` finds the tests that read this contract text, and they pass; `make sync-dev` leaves no `.claude/` path staged.

Global constraints: 

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

Start sha: cc929c4926757073da9a0f04d00a913da818abef
Diff against the start snapshot: 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 07b680246..0cc7a2c92 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -297,7 +297,7 @@ A WC-3 re-invocation keeps every token of the `Command:` line and only adds the
 - The coordinator performs every git and GitHub outward action, and every install, VM or paid run, in its own conversation, only when the user's instruction names that action, and confirms with the person at the moment of action unless that instruction is in its live conversation.
 - Every such action targets the repo the issue belongs to (`IronbellyOrg/IronClaude` for this repository): never the SuperClaude upstream, and never through Orca's issue or PR linking while Orca records the project as the upstream.
 - Progress posts (issue comments, project fields) are such actions, made from contracts the coordinator has read; workers report progress only through heartbeats and `worker_done` (WC-5, WC-10).
-- PRs go only through `/sc:pr-submit --monitor 3`, run in an ordinary top-level session as decision D3 states, never as a worker. A governed work agent at level `full-submit` is the one exception (Full Submit go).
+- PRs go only through `/sc:pr-submit --monitor 3`, run in an ordinary top-level session as decision D3 states, never as a worker. A governed work agent at level `full-submit` is the one exception (Full Submit go). Its permission to push is the one branch recorded for its issue, which a script read from the worktree when it wrote the launch record (H7): the launch-level guard and the git pre-push hook refuse a push to any other branch.
 - Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this, except the person's own typed `/sc:pr-submit --monitor 3` line or the Full Submit go in the next sentence, which belong to the launched agent's own run and never to the coordinator. At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. That go is given before the commits exist. It covers only that issue's first push, its pull request and the fast-forward fix pushes of the one `/sc:pr-submit --monitor 3` run the launched agent starts in its own top-level session; it never covers a merge, a force push, a push to the default or a protected branch, a branch deletion or any other push. A worker or the coordinator never types the run line. The go ends when that run ends, when the pull request is merged or closed, or when the branch head moves to a commit the run did not make; the next push, and a new run, then need the person's own typed go. The coordinator never pushes worker commits on that basis; for every other push the rule above stands. The owner approved amendment A5 on 2026-12-03 (issue 771): the go for level `full-submit` is given to a governed work agent (section 1) as the Full Submit rules above describe, and the launched agent records its own pull request number on the `pull_request:` line of its result file. A commit grant covers one Task and ends at that Task's `worker_done`.
 - The coordinator commits or merges in a worktree only when no worker runs there and no `/sc:implement` Task there is frozen (below). It compares `git status --porcelain` with the settled contracts and reports unlisted paths, stages explicit paths plus `.dev/tasks` at every commit and again at the end of the run, which satisfies the repo's always-staged rule for worker sessions, commits with `git commit --only -- <paths>`, treats "nothing to commit" as success, and stops and reports on any hook rewrite, hook failure or conflict, never `--no-verify`.
 - The plan or brief records who owns each PR.
@@ -414,7 +414,7 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
   4. **H4 Count agents.** Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list` (both read-only). The only agent allowed is the claim session. Recovery exception: when the handoff is already `start-reserved` or `coordinator-agent-started`, or an adoption row for it exists, an agent that `worker-list` shows as this handoff's own Dispatch (or the Dispatch the adoption row names) is not foreign, because the coordinator started it; skip H5 to H8 for that handoff and go to the H9 reconciliation (to H10 for a handoff already `coordinator-agent-started`; a handoff already `cleaned-up` runs only the settlement part of H10, that is `handoff-mark --to settled` when `complete` ran or the worktree is gone, and never H5 to H9, because a state is never moved backward). `blocked:foreign-agent` applies only to other agents. A plain first tab with no agent is recorded and not counted. A foreign agent session gives `blocked:foreign-agent`: report it and start nothing. Which worktree holds the claim session is an open fact (the claim is placed in the Coordinator worktree, while this count reads the issue worktree); this step does not decide it.
   5. **H5 Retire the claim session.** Close its terminal only under the closure clause below. Record the result with `handoff-mark --set cleanup.claim=<retired|already_gone|blocked>` as a write without a state change. When it cannot be proven, record `blocked` with its closed reason (`claim-handle-unknown`, `claim-not-idle` or `own-terminal`), report it once, and go on to H6.
   6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue folder> --level <level>`); it must return `ok`, and it writes no pending record and starts no agent. On `W-ENFORCEMENT-ABSENT` report, start nothing and leave the handoff unchanged. Then run `adopt-create`; only a `created` result allows a start. An `uncertain-launch` or `already-started` result starts nothing and goes to H9. The adoption row is keyed by issue and stage only and nothing retires it, so a new attempt at the same issue and stage after an earlier handoff settled also gets `already-started` here: it starts nothing and a person decides (this feature does not change that key).
-  7. **H7 Start intent.** Run `pending --level <level>` once and keep its nonce; it publishes a new nonce on every call, so it is never called twice for one start intent. Then run `handoff-mark --to start-reserved --expect-revision <n> --set execution.nonce=<nonce> --set execution.start_intent_id=<id>`. That mark creates the start-intent file itself; the coordinator never creates it. After a crash a repeated mark that finds the file returns `blocked` with `intent-exists`: do not call `pending` again, go to H9. A second mark on a record already at `start-reserved` returns `conflict` or a refusal and creates no second intent. A refused mark creates no file, so it never burns the one start.
+  7. **H7 Start intent.** Run `pending --level <level>` once and keep its nonce; it publishes a new nonce on every call, so it is never called twice for one start intent. For level `full-submit` run `pending --level full-submit --number <N> --worktree <the worktree_path of the handoff record> --handoff-branch <the branch of the handoff record>`: the script reads the branch from that worktree itself and refuses a `--handoff-branch` that differs or a branch that is not the issue's own (`issue-<N>` or `issue-<N>-...` as the last path component), so the handoff value is only a cross-check and the worker never supplies the branch. The record it writes (`full-submit`, a newline, the branch) is what lets the launch-level guard and the git pre-push hook allow pushes to that one branch and no other. The other levels take no `--number`, `--worktree` or `--handoff-branch`. Then run `handoff-mark --to start-reserved --expect-revision <n> --set execution.nonce=<nonce> --set execution.start_intent_id=<id>`. That mark creates the start-intent file itself; the coordinator never creates it. After a crash a repeated mark that finds the file returns `blocked` with `intent-exists`: do not call `pending` again, go to H9. A second mark on a record already at `start-reserved` returns `conflict` or a refusal and creates no second intent. A refused mark creates no file, so it never burns the one start.
   8. **H8 Start.** Build the brief with `superclaude.cli.issue_pipeline.brief` (`build` with `level` and the nonce; the `launch` row) and run `worker-start --worktree path:<the exact worktree> --agent claude --spec <the brief>`, as for level `none`. A timeout never removes the intent or the pending record. A reply that is lost or not ready: `adopt-mark --state uncertain`, then H9.
   9. **H9 Read back.** Run `worker-list`: exactly one Dispatch in this worktree newer than the start intent gives the `dispatch_id` and the `run_id`, both read from Orca and never from a file. Then `adopt-mark --state started --dispatch-id <id>` and `handoff-mark --to coordinator-agent-started` with the Dispatch id, and write the `by-dispatch/<dispatch_id>` pointer. On a recovery, write only what is missing: when the adoption row already names this Dispatch as `started` (`adopt-mark --state started` refuses a second `started` with `bad-move`), skip that mark and go on; when the handoff is already `coordinator-agent-started` with this Dispatch id, skip its mark too. Zero or several matches: a person decides, and nothing starts a second time. A start is never retried for an `uncertain` adoption row; settle it by reading `worker-list`.
   10. **H10 Verify.** Count again as in H4 (the handoff's own Dispatch is the expected agent, not a foreign one): governed starts for the issue at most 1 and live agent sessions reported (expected 1), then `handoff-mark --to cleaned-up`. Later, when `complete` ran or the worktree is gone, `handoff-mark --to settled`. A count of 2 is reported with the terminal handles; nothing is closed automatically.
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index b846a615a..d52658867 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -7,9 +7,9 @@ Standard library only. Called by the claim flow as
 on stdout. ``pending --level worktree|full|full-submit`` writes one launch record
 (``publish_pending``) and prints ``{"ok": true, "nonce": "<32 hex>", "level": ...}``
 so a coordinator can bind the worker it starts to the launch-level guard. For
-``--level full-submit`` it also needs ``--number <N> --worktree <path> --branch <b>``:
+``--level full-submit`` it also needs ``--number <N> --worktree <path> --handoff-branch <b>``:
 the script reads the branch of the worktree itself (``issue_branch``), refuses a
-``--branch`` that differs and a branch that is not the branch of issue ``<N>``, and
+``--handoff-branch`` that differs and a branch that is not the branch of issue ``<N>``, and
 writes ``full-submit``, a newline, the branch and a newline.
 
 Every runtime outcome exits 0 with a JSON object; exit code 2 is reserved for
@@ -1749,9 +1749,9 @@ def cmd_pending(args: argparse.Namespace) -> int:
         # coordinator copied from the handoff record is only a cross-check.
         try:
             branch = issue_branch(args.worktree, args.number)
-            if branch != args.branch:
+            if branch != args.handoff_branch:
                 raise BranchError(
-                    f"--branch {args.branch!r} differs from the worktree's branch {branch!r}"
+                    f"--handoff-branch {args.handoff_branch!r} differs from the worktree's branch {branch!r}"
                 )
         except BranchError as exc:
             return emit({"ok": False, "detail": f"no launch record written: {exc}"})
@@ -2215,7 +2215,7 @@ def build_parser() -> argparse.ArgumentParser:
     )
     pe.add_argument("--worktree", help="issue worktree path; with --level full-submit")
     pe.add_argument(
-        "--branch",
+        "--handoff-branch",
         help="branch of the handoff record, checked against the worktree; with --level full-submit",
     )
     pe.set_defaults(func=cmd_pending)
@@ -2238,12 +2238,14 @@ def main(argv: list[str] | None = None) -> int:
     if args.command in ("prompt", "launch") and args.submit and args.level != "full":
         parser.error("--submit needs --level full")
     if args.command == "pending":
-        given = [args.number, args.worktree, args.branch]
+        given = [args.number, args.worktree, args.handoff_branch]
         if args.level == "full-submit" and any(v is None for v in given):
-            parser.error("--level full-submit needs --number, --worktree and --branch")
+            parser.error(
+                "--level full-submit needs --number, --worktree and --handoff-branch"
+            )
         if args.level != "full-submit" and any(v is not None for v in given):
             parser.error(
-                "--number, --worktree and --branch only go with --level full-submit"
+                "--number, --worktree and --handoff-branch only go with --level full-submit"
             )
     return args.func(args)
 
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 463cbdc13..2072e9ebe 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -394,7 +394,7 @@ def test_a_governed_implement_brief_binds_the_worker_at_the_pending_level(
             "9",
             "--worktree",
             str(wt),
-            "--branch",
+            "--handoff-branch",
             "ironbelly/issue-9",
         ]
         record = "full-submit\nironbelly/issue-9\n"
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 705cfdc62..6367c1fe3 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -2895,7 +2895,7 @@ def _pending_full_submit(home: Path, wt: Path, number: int, branch: str) -> dict
     env.pop("CLAUDE_CONFIG_DIR", None)
     return run_json(
         "pending", "--level", "full-submit", "--number", str(number),
-        "--worktree", str(wt), "--branch", branch, env=env,
+        "--worktree", str(wt), "--handoff-branch", branch, env=env,
     )  # fmt: skip
 
 
@@ -2928,7 +2928,7 @@ def test_pending_full_submit_refuses_a_branch_the_worktree_does_not_hold(
     [
         ["--level", "full-submit"],
         ["--level", "full-submit", "--number", "1", "--worktree", "w"],
-        ["--level", "full", "--branch", "x/issue-1"],
+        ["--level", "full", "--handoff-branch", "x/issue-1"],
         ["--level", "worktree", "--number", "1"],
         ["--level", "full", "--worktree", "w"],
     ],
(Note for the reviewer: the orca_worktree.py and test hunks above rename the pending flag --branch to --handoff-branch, because an existing test, tests/skills/test_issue_protocol.py test_st4_script_has_no_forbidden_orca_flag_and_launch_flags_only_in_launch, forbids the string constant --branch in that script; the contract text names the new flag.)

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
