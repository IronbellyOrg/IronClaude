8998b2deefbf231bf7ce5e1b2cab93f356de93f7
Review one task for spec compliance.

Task brief: ## Task 9: Add the --round and --prior-pr flags to the prompt subcommand

Depends on: Task 8

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, in `build_parser` add to the `prompt` subparser (lines 2007-2016) `--round` (type `issue_number`, default 1) and a repeatable `--prior-pr` (type `issue_number`, action `append`, no value meaning an empty tuple). In `cmd_prompt` (lines 892-914) pass `round_no` and `prior_prs` from the arguments to `render_prompt`; its keep logic (lines 893-905) and its `ValueError` handling (lines 912-913) stay as they are. The `launch` subparser and `main` are not changed. Citations in this task are lines before Task 8; find the text, not the number.

Acceptance criteria (ids as written here):
T9.AC1: The flag part of T10 passes: a bad flag value exits 2, a validation refusal prints `{"status": "failed", ...}` and writes no file (the exit-2 part already passes before this task; the refusal part and T14 are what show that the flags exist).
T9.AC2: T14 passes: a new `--out` is written, the same `--out` called again returns `kept`.
T9.AC3: `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py -q` passes in full.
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
Start sha: 8998b2deefbf231bf7ce5e1b2cab93f356de93f7
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index aa23560dd..3b9e60ea5 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -943,7 +943,14 @@ def cmd_prompt(args: argparse.Namespace) -> int:
     try:
         template = Path(args.template).read_text(encoding="utf-8")
         text = render_prompt(
-            template, args.level, args.submit, args.number, args.repo, args.stage
+            template,
+            args.level,
+            args.submit,
+            args.number,
+            args.repo,
+            args.stage,
+            args.round,
+            tuple(args.prior_pr or ()),
         )
         atomic_write_text(Path(args.out), text)
     except (OSError, ValueError) as exc:
@@ -2046,6 +2053,8 @@ def build_parser() -> argparse.ArgumentParser:
     pr.add_argument("--level", required=True, choices=["worktree", "full"])
     pr.add_argument("--submit", action="store_true")
     pr.add_argument("--stage", choices=list(STAGES))
+    pr.add_argument("--round", type=issue_number, default=1)
+    pr.add_argument("--prior-pr", type=issue_number, action="append")
     pr.add_argument("--number", required=True, type=issue_number)
     pr.add_argument("--repo", required=True, type=repo_name)
     pr.add_argument("--source", help="issue folder; keeps the prompt of a live launch")

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: dependents of the changed symbols outside the touched set (Grep and Read): build_parser is called by main in the same file and by tests through module.main and the script's command line; cmd_prompt is registered with set_defaults(func=cmd_prompt) on the prompt subparser and is the only production caller of render_prompt, which Task 8 already extended with defaulted round arguments. The launch subparser, the pending subparser and main are not changed; `launch` gets no --round flag by design (the round loop belongs to a later issue). tests/skills/test_issue_orca_worktree.py (T14, test_pr1 to test_pr4, test_pr425_*) and tests/skills/test_launch_prompt_handoff.py (T10) drive the prompt command.
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t9-checks.log under .dev/tasks/to-do/TASK-WF-design-20261201-072839/ holds the ruff result, the run of T10 and T14 (2 passed), the run of the plan's command on the three files (489 passed) and the summaries of test_worker_contract.py and test_brief.py.
Where the plan says the keep logic of cmd_prompt and its ValueError handling stay as they are: compare the diff with those statements (the keep logic is the block that returns the kept status; the handler catches OSError and ValueError and prints the failed status).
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
