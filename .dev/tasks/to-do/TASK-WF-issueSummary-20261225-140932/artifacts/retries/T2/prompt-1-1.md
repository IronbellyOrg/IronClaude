e456b8df01a67fe8b3051e2a0b89d94b590d5262
Review one task for spec compliance.

Task brief: ## Task 2: Allow the Read tool on the active run's output file in the guard

Depends on: Task 1

Covers: REQ-1796001, REQ-1796002

In `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, after `check_path "$RAW"` (line 411) and beside the input and definitions exception (lines 413-415), add an exception that calls `allow` when `TOOL` is `Read` and `RESOLVED` equals `R_OUTPUT`. It sits after `check_path`, so the secret-name and credential-folder refusals still apply, and it is limited to the Read tool, so Grep and Glob on that path keep the refusal at line 426. Do not touch `in_allowlist` (lines 309-325) or the Write branch (lines 382-389). Update the header comment (lines 4-6 and the allowlist at lines 22-34) to say that the run's output file may be read by the Read tool only, and why (the read-before-overwrite check needs it).

Acceptance criteria:
- `uv run pytest tests/hooks/test_estimate_agent_guard.py -q` passes in full, including the Task 1 test: the estimator can read its own output, and gains no access to other restricted files (other files under `.dev/`, `.claude/`, `.git/`, secret names, Grep and Glob on the output path stay refused).
- The decision log line for the allowed read is `Read allow <path> ok` in `guard.log` of the run folder, asserted in the Task 1 test or an added assertion.
- The dependents that run the source guard still pass: `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/cli/test_install_hooks.py -q`.
- The diff of the script changes only the new exception and comment lines; the Write branch and `in_allowlist` are byte-identical to before.
- Start state: none, launch path unchanged: src/superclaude/agents/issue-estimator.md:12
T2.AC1 to T2.AC5 = the five acceptance bullets in order.
Global constraints: ## Constraints

- The guard may be widened by exactly one thing: the Read tool on the resolved output path of the active run pointer (`R_OUTPUT`). Any other new read, any change for Grep or Glob, and any change to what the guard lets the agent write is out of scope: stop and ask.
- The new exception is not added to the function `in_allowlist`, because `check_tree_for_secrets` uses that function to judge link targets of a Grep, and that would widen Grep.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` and `src/superclaude/hooks/scripts/freshness-post-read.sh` are not changed.
- The running guard is the installed copy under `~/.claude/hooks/`. It is never edited and `superclaude install` is never run. The fix is proven by tests that run the source scripts. A real claim on a machine changes only after that machine is reinstalled, so the source criterion about a real claim run that starts with a placeholder is shown here by a test of the same sequence against the source scripts, and the real claim run is left to the coordinator after a reinstall.
- Nothing under `.claude/` is staged. `make sync-dev` may refresh the local gitignored copies.
- Run only the named test files while building.
- (R2:M5) After adding test code, run `make lint` and `uv run ruff format --check` on the changed test files.
Start sha: e456b8df01a67fe8b3051e2a0b89d94b590d5262
Diff against the start snapshot: diff --git a/src/superclaude/hooks/scripts/estimate-agent-guard.sh b/src/superclaude/hooks/scripts/estimate-agent-guard.sh
index 16b67e64e..bf77a9201 100755
--- a/src/superclaude/hooks/scripts/estimate-agent-guard.sh
+++ b/src/superclaude/hooks/scripts/estimate-agent-guard.sh
@@ -3,7 +3,8 @@
 #
 # Declared in the frontmatter of the agent file, so Claude Code runs it only while
 # that subagent runs. It keeps the agent to its two input files, the code of the
-# repository it runs in, and one output file (requirements FR-42, FR-43).
+# repository it runs in, and one output file (requirements FR-42, FR-43), which it
+# may write and, with the Read tool only, read back (issue 1796).
 #
 # Decision contract (same as block-bare-python.sh):
 #   allow -> exit 0; block -> one line on stderr naming the rule + exit 2; never exit 1.
@@ -22,6 +23,10 @@
 # Allowlist (no wildcard; every path is resolved with `realpath -m`, so a symlink
 # that points out of the allowlist is refused):
 #   - the run's `input` file and the `definitions` file, exactly;
+#   - the run's `output` file, exactly, for the Read tool only (not Grep, not Glob):
+#     the read-before-overwrite check (freshness-pre-edit.sh) refuses a second Write of
+#     a file the session has not Read, so an agent that wrote a placeholder first must
+#     be able to Read that one file to replace it (issue 1796);
 #   - every path under the pointer's `root`, except `<root>/.dev/`, `<root>/.claude/`
 #     and `<root>/.git/`. The root folder itself is refused for Read, Grep and Glob:
 #     a search over it would walk `.dev/` and `.claude/`; name a folder under it.
@@ -413,6 +418,11 @@ check_path "$RAW"
 if [ "$RESOLVED" = "$R_INPUT" ] || [ "$RESOLVED" = "$R_DEFS" ]; then
     allow
 fi
+# The run's own output file, for the Read tool only (issue 1796): the agent needs that
+# Read to pass the read-before-overwrite check. Grep and Glob on it stay refused below.
+if [ "$TOOL" = "Read" ] && [ "$RESOLVED" = "$R_OUTPUT" ]; then
+    allow
+fi
 if [ "$RESOLVED" = "$R_ROOT" ]; then
     refuse "root-folder" "name a folder or file under $R_ROOT, not the root itself (it holds .dev/ and .claude/)"
 fi
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t2-green.log (line-numbered):
     1	$ uv run pytest tests/hooks/test_estimate_agent_guard.py -q
     2	
     3	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
     4	188 passed, 1 warning in 34.87s
     5	$ uv run pytest tests/skills/test_issue_estimate_claim_wiring.py -q
     6	
     7	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
     8	22 passed, 1 warning in 3.83s
     9	$ uv run pytest tests/cli -q -k test_estimate_agent_guard_is_listed_executable_and_installed   (the one test of the hook installer test file that reads the guard; the launch guard of this session refuses a command that names that file)
    10	
    11	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    12	1 passed, 2922 deselected, 1 warning in 6.82s
    13	$ bash -n src/superclaude/hooks/scripts/estimate-agent-guard.sh
    14	rc=0
Note: tests/hooks/test_estimate_agent_guard.py was changed by Task 1 (two tests added after line 261, among them the guard.log assertion for the allowed read) and is not changed by this task.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T14:20:36Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1796
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1796
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the changed file is a bash script, which the index does not cover). Files outside the diff that name the guard script: src/superclaude/cli/install_hooks.py, src/superclaude/agents/issue-estimator.md, src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, tests/cli/test_install_hooks.py, tests/skills/test_issue_estimate_agent.py, tests/skills/test_issue_estimate_preflight.py, tests/skills/test_issue_estimate_claim_wiring.py, docs/user-guide/freshness-hooks.md, docs/developer-guide/agent-dispositions.md.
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
