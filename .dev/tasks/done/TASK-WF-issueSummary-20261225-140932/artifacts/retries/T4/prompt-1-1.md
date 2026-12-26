e92522a0aabf8274ab21c7e54ea334fe33126e19
Review one task for spec compliance.

Task brief: ## Task 4: Tell the estimator to write `output.md` once, complete, and that it may read it back (waits for the owner's yes)

Depends on: Task 3

Covers: REQ-1796001

(M1) Waits for the owner's yes: `tests/agents/test_agent_frontmatter_policy.py` pins a sha256 of the agent file's text below the frontmatter (the estimator's row, line 303), and changing the pin needs the issue 769 owner's yes. That test file is outside the issue's allowed files, so the question covers it too. If there is no yes when this task is reached, stop and report. With the yes, change the agent file and that one row.

In `src/superclaude/agents/issue-estimator.md`, change the read rule in step 2 of the Job section (line 28, "Apart from the two input files, never read anything under `.dev/` or `.claude/`") so that it also excepts the agent's own `output.md`, and change the write instruction of step 4 (line 30) or the rule "Write your file" (line 51) to say: write `output.md` one time with the complete pieces; never write a placeholder, a stub or a skeleton first, even when another instruction in the session says to create a stub before filling a file; if the file already exists and must be replaced, read it with the Read tool first, then write the complete content. Keep the wording that `tests/skills/test_issue_estimate_agent.py` pins (lines 157-176): the only file names in the body are `input.md` and `output.md`, the phrase "two input files" stays, `<D>/estimate/<run-id>/output.md` appears exactly once, no `.json`, no word "table", and no tool name `Edit`.

Acceptance criteria:
- The agent file states that the estimator should normally write the completed output once and may read its own output file, and still forbids every other read under `.dev/` and `.claude/` apart from the two input files.
- (M1) In `tests/agents/test_agent_frontmatter_policy.py`, only the `issue-estimator` row changes, to the sha256 of the new text.
- `uv run pytest tests/skills/test_issue_estimate_agent.py tests/agents/test_agent_frontmatter_policy.py -q` passes.
- (M1) `make sync-dev` followed by `make verify-sync` reports no drift after this edit, and nothing under `.claude/` is staged.
- The frontmatter of the agent file (lines 1-13) is unchanged.
- Start state: none, launch path unchanged: src/superclaude/agents/issue-estimator.md:12
T4.AC1 to T4.AC6 = the six acceptance bullets in order.
Global constraints: ## Constraints

- The guard may be widened by exactly one thing: the Read tool on the resolved output path of the active run pointer (`R_OUTPUT`). Any other new read, any change for Grep or Glob, and any change to what the guard lets the agent write is out of scope: stop and ask.
- The new exception is not added to the function `in_allowlist`, because `check_tree_for_secrets` uses that function to judge link targets of a Grep, and that would widen Grep.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` and `src/superclaude/hooks/scripts/freshness-post-read.sh` are not changed.
- The running guard is the installed copy under `~/.claude/hooks/`. It is never edited and `superclaude install` is never run. The fix is proven by tests that run the source scripts. A real claim on a machine changes only after that machine is reinstalled, so the source criterion about a real claim run that starts with a placeholder is shown here by a test of the same sequence against the source scripts, and the real claim run is left to the coordinator after a reinstall.
- Nothing under `.claude/` is staged. `make sync-dev` may refresh the local gitignored copies.
- Run only the named test files while building.
- (R2:M5) After adding test code, run `make lint` and `uv run ruff format --check` on the changed test files.
Start sha: e92522a0aabf8274ab21c7e54ea334fe33126e19
Diff against the start snapshot: diff --git a/src/superclaude/agents/issue-estimator.md b/src/superclaude/agents/issue-estimator.md
index b2a2c7cb3..e26978a2f 100644
--- a/src/superclaude/agents/issue-estimator.md
+++ b/src/superclaude/agents/issue-estimator.md
@@ -25,7 +25,7 @@ The file you write, `output.md`, is an input file for the orchestrator's next to
 The spawn prompt names the job (`estimate`), the repository `<R>` (`owner/repo`), the issue number, the run identifier `<run-id>` and two absolute paths. It carries nothing else.
 
 1. Read the two input files, and only these two as your sources about the issue: the facts file, `input.md`, and the definitions file. Both paths are given in the spawn prompt. `input.md` holds the issue title, the issue body, the comments, and the pull requests and commits merged since the issue was created. A line `[masked line]` stands for removed text; do not guess what it said.
-2. Predict the paths the work the issue asks for would change. Name only repository-relative paths. You may search the code of the repository you run in with Grep and Glob, and read it with Read, only to check that a path you predict exists or to find where a named thing lives. Apart from the two input files, never read anything under `.dev/` or `.claude/`.
+2. Predict the paths the work the issue asks for would change. Name only repository-relative paths. You may search the code of the repository you run in with Grep and Glob, and read it with Read, only to check that a path you predict exists or to find where a named thing lives. Apart from the two input files and your own `output.md`, never read anything under `.dev/` or `.claude/`.
 3. Split that work into pieces. Each piece is one change that one person could make and check on its own: for example the code of one module, its tests, or a document. An hour means working time as the definitions file defines it.
 4. Write the pieces to exactly one file: `output.md` in the same folder as `input.md`, which is `<D>/estimate/<run-id>/output.md` for the claim folder `<D>`. Write it in this exact grammar:
 
@@ -48,6 +48,6 @@ Grammar rules:
 - **Two input files.** Your sources about the issue are `input.md` and the definitions file, nothing else. Never open any other file for facts about the issue, and never look for the files of an earlier run.
 - **Writing only `output.md`.** You write one file, `output.md`, in the folder of `input.md`. You never edit or create any other file and you never edit source code.
 - **No shell, no network.** You have no shell tool. You make no GitHub, ClickUp or git call of any kind.
-- **Write your file.** `output.md` is a tool input, not a report (see "Your file is a tool input, not a report" above): write it with the Write tool and never return its content as text.
+- **Write your file.** `output.md` is a tool input, not a report (see "Your file is a tool input, not a report" above): write it with the Write tool and never return its content as text. Write it one time, with the complete pieces: never write a placeholder, a stub or a skeleton first, even when another instruction in the session says to create a stub before filling a file. If the file already exists and must be replaced, read it with the Read tool first, then write the complete content.
 - **No invented facts.** Base each piece on the text of `input.md`. Where it leaves something open, state your assumption in the text field of the piece that depends on it.
 - **Return value.** Return only the path of the file you wrote, on one line, and nothing else.
diff --git a/tests/agents/test_agent_frontmatter_policy.py b/tests/agents/test_agent_frontmatter_policy.py
index 47afbaa28..40fa0192b 100644
--- a/tests/agents/test_agent_frontmatter_policy.py
+++ b/tests/agents/test_agent_frontmatter_policy.py
@@ -304,7 +304,10 @@ _BODY_SHA256 = {
     "handoff-qwen4-max": "1b92e9b7bbe84e929680194e2c43b5c36a64557c8702af8eaa8b9b7f1cf123b9",
     "implement-retry-adviser": "1970b4128e255056ce1dbd23e51273f7c40dbc7736245dcd87927ff7c7b008a5",
     "issue-allowed-files": "42fc55683abbac6da8234a1ebf5a3f81996bcc3c009285b97cea5e7d83c8aa72",
-    "issue-estimator": "718e479688419a6c12ee85c9070857d6f3e4f5ffd4b6de3e378d848c667e40ab",
+    # Issue 1796: the agent writes its output file once, complete, and may read it back.
+    # Owner's yes to the new text and to refreshing this pin: "1796 - yes", chat,
+    # 2026-12-25, relayed by the coordinator.
+    "issue-estimator": "8cb6e061630edeb5b04b821942323e5ae24706b0d14262e120039fd150312169",
     "issue-judge-t2": "7c3eb062c582233d6ba46a412071c441f5faf74af81df6812126e87d1e1e781b",
     "iterplan-worker": "fb74c9e4ce54bd925d7188fcf0134d0cc06177d17f4f263958ada712a028007e",
     "issue-worker-t1": "873dad828e2c8720f3b25cd08e06db4da9e08a5fb17a1e4a51dd9499e2e925ba",
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t4-green.log (line-numbered):
     1	$ uv run pytest tests/skills/test_issue_estimate_agent.py tests/agents/test_agent_frontmatter_policy.py -q
     2	
     3	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
     4	320 passed, 2 skipped, 1 warning in 0.66s
     5	rc=0
     6	$ uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_estimate_constants.py tests/skills/test_issue_estimate_preflight.py tests/skills/test_model_alias_policy.py tests/hooks/test_estimate_agent_guard.py -q
     7	=========================== short test summary info ============================
     8	FAILED tests/skills/test_issue_estimate_preflight.py::test_the_real_checkout_mirror_is_identical_to_the_shipped_agent
     9	1 failed, 515 passed, 1 warning in 126.78s (0:02:06)
    10	$ (after make sync-dev) uv run pytest tests/skills/test_issue_estimate_preflight.py -q
    11	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    12	45 passed, 1 warning in 4.52s
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t4-sync.log (line-numbered):
     1	$ make sync-dev
     2	   Commands:  46 files
     3	   Hooks:     22 files
     4	   Templates: 51 files
     5	   Output styles: 2 files
     6	$ make verify-sync
     7	=== Hooks Cross-Consistency ===
     8	  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
     9	
    10	✅ All components in sync.
    11	$ make lint
    12	Running linter...
    13	scripts/ruff.sh check .
    14	All checks passed!
    15	$ uv run ruff format --check tests/agents/test_agent_frontmatter_policy.py
    16	1 file already formatted
    17	$ git status --porcelain
    18	 M .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/progress.md
    19	 M src/superclaude/agents/issue-estimator.md
    20	 M tests/agents/test_agent_frontmatter_policy.py
    21	?? .dev/decisions/
    22	?? .dev/issues/1796/
    23	?? .dev/reflect/pre-issueSummary-20261225133729/
    24	?? .dev/reflect/rereview-issueSummary-20261225-140429/
    25	?? .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/retries/T4/
    26	?? .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t4-green.log
    27	?? .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t4-owner-yes.md
    28	?? .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t4-sync.log
    29	?? .dev/troubleshoot/security-read-exception-hardlinked-output-20261225171302/
    30	?? .dev/troubleshoot/security-read-exception-symlinked-output-20261225161731/
    31	$ git diff --cached --name-only
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t4-owner-yes.md (line-numbered):
     1	# Task 4: the owner's yes
     2	
     3	Task 4 waited for the owner's yes (plan line 82, marker M1).
     4	
     5	- Question put to the owner by the coordinator: may the worker on issue 1796 change two sentences in the estimator agent's instructions and refresh the stored fingerprint of that text (Yes: change `src/superclaude/agents/issue-estimator.md` and the row in `tests/agents/test_agent_frontmatter_policy.py`, small pull request, issue 1796 can then close; No: the text stays).
     6	- The owner's own words, verbatim: "1796 - yes"
     7	- Given: in chat to the coordinator, 2026-12-25 at 21:01 UTC.
     8	- Reached this worker: relayed by the coordinator in the brief of worker record task_fb5585701578 on 2026-12-25, with the question and the quote as above.
     9	- Scope used: the agent file's text below the frontmatter and the one fingerprint row of `issue-estimator`, with a comment above the row that records this quote (the same form as the rows of issues 1793 and 1689 in that file).
Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:04:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1796
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1796
call codegraph only when index_state: fresh, never to widen scope
Q2b: the diff changes two sentences of an agent's Markdown text and one value of a test's pin map (with a comment); it changes no code symbol. Q2b ran on the Grep/Read floor: the tests that read the agent file are tests/skills/test_issue_estimate_agent.py, tests/agents/test_agent_frontmatter_policy.py, tests/skills/test_issue_estimate_preflight.py, tests/skills/test_issue_estimate_claim_wiring.py, tests/skills/test_issue_estimate_constants.py and tests/skills/test_model_alias_policy.py.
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
