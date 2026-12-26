58e2054a7168a7a0e579c3f12c9767f1d8c9efa6
Review one task for spec compliance.

Task brief: 
## Task 9: Point the worker contract and the coordinator's worker-start reference to the rule, then refresh the development copies

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8

Covers: REQ-1418006, REQ-1418007, REQ-1418008

Edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`, `tests/skills/test_worker_contract.py` and `tests/skills/test_coordinator_protocol.py`.

- `WORKER-CONTRACT.md`, section "### Feature worktree and child worktrees" (lines 311-316): add one bullet. A child worktree keeps the name Orca generates for it; that generated name is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", so it is never warned about and never renamed. The coordinator creates the child; a worker still creates no worktree and no branch (WC-13). The pinned placement sentence at line 129 stays word for word.
- `refs/start-worker.md`: add one line, keeping the file a placeholder ("Scaffolding" line unchanged), within the 25-line cap and free of the forbidden words and write verbs that `tests/skills/test_coordinator_protocol.py` checks: `Names: the issue worktree is named as ~/.claude/HOW-WE-WORK.md, section "Worktrees and branches", says; a child worktree keeps its generated name, an exception that section lists under "Also allowed as named".`
- `tests/skills/test_worker_contract.py`: one assertion that the child worktree section holds the pointer and the words `Also allowed as named`, and that the file still says a worker never creates a worktree.
- `tests/skills/test_coordinator_protocol.py`: one assertion that `refs/start-worker.md` holds the pointer and still starts its body with the scaffolding line.

Then run `make sync-dev` followed by `make verify-sync`, and run the agreement test file once more, saving the output to `./artifacts/t9-postchange.log`.

Acceptance criteria:
- The two files point to the rule and state how a child name is handled (kept as generated, an exception the guide section lists as allowed); no sentence grants a worker the right to create a worktree or a branch, and `refs/start-worker.md` still says it is a placeholder owned by a later child of issue 716.
- `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_worker_contract.py -q` passes, including the two new assertions.
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py tests/core/test_claude_md_worktree_rule.py tests/core/test_project_claude_md_absolute_rules.py tests/commands/test_routing_plugin_parity.py -q` passes completely; `./artifacts/t9-postchange.log` holds the run of the agreement test file, and together with `./artifacts/t1-prechange.log` it shows the agreement test failing before the change and passing after it.
- `make verify-sync` exits 0 after `make sync-dev`; nothing under `.claude/` is staged.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:311

AC ids: the bullets under "Acceptance criteria:" are T9.AC1, T9.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

Global constraints: 
- One plan, one pull request, as small as the issue allows. Instruction text, documentation and tests only: no new runtime validator, no script change, no change to `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `scripts/worktree_cleanup.py`, `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` or anything under `src/superclaude/skills/sc-release-pipeline-protocol/`.
- No refusal anywhere for a naming mismatch: a name that breaks the rule gets a warning only, with no automatic rename and no extra approval step. Existing refusals (protected name, existing name, unsafe characters, head binding) stay word for word.
- The guide section is at 499 of the 500 words that `tests/core/test_how_we_work_worktree_policy.py` allows. Room is made by the wording trims Task 2 lists; never raise the limit, and keep every phrase of `_KEY_PHRASES` exactly once in the section.
- Never weaken or delete an existing assertion to get a pass. If a test that pins existing wording cannot pass with the new text, stop and report it. The one written exception is in Task 7: the whole-file checksum of the launch-prompt template in `tests/skills/test_issue_protocol.py` is refreshed, because any added sentence changes it; nothing else of that test changes.
- `CLAUDE.md`: only lines 128 and 132 change. No line of the section "### Parallel Development with Git Worktrees" (it starts at line 139 and holds the **Names** bullet at line 155) changes, because `tests/core/test_project_claude_md_absolute_rules.py` pins that section with a checksum that only the owner of issue 769 may refresh. The same test caps the file at 18846 bytes; it is 18785 bytes today.
- That **Names** bullet of `CLAUDE.md` says "Two exceptions, as in the guide". To keep it true, the guide's new list of other branch kinds is headed "Also allowed as named", never "exceptions", and the word "exception" is not added to the guide section. Other files call such a name an exception to the work-branch form and say that the guide section lists it under "Also allowed as named".
- Plugin copies are updated in the same task as their source, byte for byte: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `plugins/superclaude/commands/git.md`, `plugins/superclaude/skills/sc-git-protocol/refs/branch.md`, `plugins/superclaude/core/RULES.md`.
- Never hand-edit or stage anything under `.claude/`; development copies are refreshed only with `make sync-dev`.
- Installed primitives (files under `src/superclaude/commands`, `skills`, `core`) name the guide by its installed path `~/.claude/HOW-WE-WORK.md`, never by a `src/superclaude/...` path. `CLAUDE.md` and files under `docs/` may keep the repository path.
- The pointer, wherever a task adds one, contains both the file name `HOW-WE-WORK.md` and the section name `Worktrees and branches`; the agreement test of Task 1 looks for exactly these two strings in each listed file.
- Decisions already taken by the coordinator (recorded in `.dev/issues/1418/decisions.md`): other projects use their own branch naming rule first and the guide's rule only where they state none; work with no issue is named `<login>/<words>` under the same limits; `auto/upstream/...` is listed in as few words as possible; `release-prep-<date>-<time>`, `post-release-vX.Y.Z` and `promote-<sha7>` are listed and the tools that create them are not changed; a child worktree keeps the name the tool generates, listed with no invented form; the one line of `docs/developer-guide/documentation-index.md` that states the old prefixes is corrected although the issue's file list does not name it.
- Create no GitHub issue, post nothing and rename no existing branch. Follow-ups are written into the pull request text by the session that submits, not by a task. That session also writes two statements into the pull request text: nothing in this repository creates an `auto/upstream/...` branch today; `docs/developer-guide/documentation-index.md` is a file outside the issue's list (review finding F7).
- While building, run only the test files a task names. Three checks sit outside the tasks, each with a named owner: the full test run, `make lint` and the formatting check `scripts/ruff.sh format --check src/ tests/` (the command of `.github/workflows/test.yml`) are run by the submitting session in its regression gate before the commit; the review of the whole diff is the final independent review that `/sc:implement` runs after the last task.

Start sha: 58e2054a7168a7a0e579c3f12c9767f1d8c9efa6
Diff against the start snapshot: 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 0c5b8078c..dd853fbd1 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -311,6 +311,7 @@ A WC-3 re-invocation keeps every token of the `Command:` line and only adds the
 ### Feature worktree and child worktrees
 
 - Every worktree is created by Orca at Orca's default location, never with raw `git worktree add` and never under `.dev/worktrees/`. Each feature has one feature worktree on its feature branch, where the coordinator runs.
+- A child worktree keeps the name Orca generates. That generated name is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", so it is never warned about and never renamed. The coordinator creates the child; a worker still creates no worktree (WC-13).
 - The coordinator creates a child with `--setup skip`, because Orca's `worker-start` otherwise defaults a new worktree to `--setup run`, which runs the repository's own setup hooks, or with `--setup run` only when the user's instruction, in the coordinator's own conversation, names that step; after creation it runs `make sync-dev` or any other Makefile target, script or hook that the repository defines only when that instruction names that step, and in both cases it confirms with the person at the moment of action unless that instruction is in its live conversation. This holds in every repository, IronClaude included: an `origin` check proves which repository a checkout is, not that its checked-out branch is trusted. A child is dispatched only after its setup has succeeded.
 - The coordinator keeps a placement map (which Task writes in which worktree, and whether it is the sole writer) in its run notes and in each `worker-start --comment`.
 - A Task placed in a child gets an absolute report directory inside that child, which the coordinator reads by absolute path before merge-back; concurrent `/sc:implement` runs in different worktrees use distinct plan slugs. A resume runs in its existing child, selected with `--worktree id:<worktree id>`.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md b/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md
index 4d0015e26..e8f270f91 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md
@@ -4,5 +4,6 @@ Scaffolding: this file is a placeholder. The wave body is owned by a later child
 
 Purpose: start one supervised worker for one issue and check that its launch was bound.
 Commands: `orca orchestration worker-start`, `superclaude coordinator state` (SPEC lines 144 to 149; the coordinator verb is not built yet).
+Names: the issue worktree is named as `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", says; a child worktree keeps its generated name, an exception that section lists under "Also allowed as named".
 Template: none
 Ends when: the worker is running and its pending launch file is gone; otherwise the coordinator stops and escalates.
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
index f265fa84f..bea1bb252 100644
--- a/tests/skills/test_coordinator_protocol.py
+++ b/tests/skills/test_coordinator_protocol.py
@@ -799,6 +799,20 @@ def test_a_worker_start_row_run_by_a_worker_fails_the_deny_list(copy: Path) -> N
         check_orca_commands(copy)
 
 
+def test_start_worker_ref_points_to_the_naming_rule_and_stays_scaffolding() -> None:
+    # Issue 1418: the ref names the rule and repeats none of it.
+    lines = (SKILL_DIR / "refs" / "start-worker.md").read_text("utf-8").splitlines()
+    body = [line for line in lines[1:] if line.strip()]
+    assert body[0].startswith("Scaffolding: this file is a placeholder.")
+    text = "\n".join(lines)
+    for needle in (
+        "~/.claude/HOW-WE-WORK.md",
+        "Worktrees and branches",
+        "Also allowed as named",
+    ):
+        assert needle in text, needle
+
+
 def test_the_coordinators_own_worker_start_passes_the_deny_list() -> None:
     check_orca_deny(SKILL_DIR)
     found = {(rel, words) for rel, words, _line in _orca_commands(SKILL_DIR)}
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index b91a686b6..ca38e2d29 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -2323,6 +2323,22 @@ def test_no_file_names_the_set_run_command_and_the_wait_keeps_its_timeout():
     assert wait in _contract()
 
 
+def test_child_worktree_section_points_to_the_naming_rule():
+    # Issue 1418: a child keeps its generated name; a worker still creates no worktree.
+    text = _contract()
+    section = text.split("### Feature worktree and child worktrees", 1)[1]
+    section = section.split("\n## ", 1)[0].split("\n### ", 1)[0]
+    for needle in (
+        "~/.claude/HOW-WE-WORK.md",
+        "Worktrees and branches",
+        "Also allowed as named",
+        "a worker still creates no worktree (WC-13)",
+    ):
+        assert needle in section, needle
+    wc13 = next(line for line in text.splitlines() if "**WC-13." in line)
+    assert "never calls `worker-start`" in wc13 and "`worktree create --agent`" in wc13
+
+
 def test_the_change_watcher_is_named_in_both_files_by_its_wake_line():
     for text in (_contract(), _DESIGN_ORCH.read_text(encoding="utf-8")):
         assert "`[SWEEP-CHANGE]`" in text

Codegraph context
index_state: fresh
checked_at: 2026-12-26T02:13:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changed no symbol definition that code outside its own diff depends on (Markdown is not in the index; new test functions have no callers).

Implementer note for the reviewer (context, judge it yourself): after the edits the dev copies were synced with the Makefile sync target and the Makefile sync check exited 0 ("All components in sync."). The two named test files passed (the full files ran once: 1 failed, 1785 passed, the one failure being the new test's own lookup of the WC-13 line, which was then corrected and passes). The four agreement test files were run and their output saved to the package file artifacts/t9-postchange.log (last line "190 passed"); artifacts/t1-prechange.log ends "48 failed, 88 passed". No plugins copy of WORKER-CONTRACT.md or of the coordinator skill exists.

Fix pass after the first review: the words "and no branch" were removed from the new contract sentence and from the test string that pins it; the dev copies were synced again (sync check exit 0), the two named test files pass (1786 passed) and the after-change log was saved again.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 2a25ccefe..dd853fbd1 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -311,7 +311,7 @@ A WC-3 re-invocation keeps every token of the `Command:` line and only adds the
 ### Feature worktree and child worktrees
 
 - Every worktree is created by Orca at Orca's default location, never with raw `git worktree add` and never under `.dev/worktrees/`. Each feature has one feature worktree on its feature branch, where the coordinator runs.
-- A child worktree keeps the name Orca generates. That generated name is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", so it is never warned about and never renamed. The coordinator creates the child; a worker still creates no worktree and no branch (WC-13).
+- A child worktree keeps the name Orca generates. That generated name is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", so it is never warned about and never renamed. The coordinator creates the child; a worker still creates no worktree (WC-13).
 - The coordinator creates a child with `--setup skip`, because Orca's `worker-start` otherwise defaults a new worktree to `--setup run`, which runs the repository's own setup hooks, or with `--setup run` only when the user's instruction, in the coordinator's own conversation, names that step; after creation it runs `make sync-dev` or any other Makefile target, script or hook that the repository defines only when that instruction names that step, and in both cases it confirms with the person at the moment of action unless that instruction is in its live conversation. This holds in every repository, IronClaude included: an `origin` check proves which repository a checkout is, not that its checked-out branch is trusted. A child is dispatched only after its setup has succeeded.
 - The coordinator keeps a placement map (which Task writes in which worktree, and whether it is the sole writer) in its run notes and in each `worker-start --comment`.
 - A Task placed in a child gets an absolute report directory inside that child, which the coordinator reads by absolute path before merge-back; concurrent `/sc:implement` runs in different worktrees use distinct plan slugs. A resume runs in its existing child, selected with `--worktree id:<worktree id>`.
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 0f12d7b83..ca38e2d29 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -2324,7 +2324,7 @@ def test_no_file_names_the_set_run_command_and_the_wait_keeps_its_timeout():
 
 
 def test_child_worktree_section_points_to_the_naming_rule():
-    # Issue 1418: a child keeps its generated name, and a worker still creates none.
+    # Issue 1418: a child keeps its generated name; a worker still creates no worktree.
     text = _contract()
     section = text.split("### Feature worktree and child worktrees", 1)[1]
     section = section.split("\n## ", 1)[0].split("\n### ", 1)[0]
@@ -2332,7 +2332,7 @@ def test_child_worktree_section_points_to_the_naming_rule():
         "~/.claude/HOW-WE-WORK.md",
         "Worktrees and branches",
         "Also allowed as named",
-        "a worker still creates no worktree and no branch (WC-13)",
+        "a worker still creates no worktree (WC-13)",
     ):
         assert needle in section, needle
     wc13 = next(line for line in text.splitlines() if "**WC-13." in line)

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/core/WORKER-CONTRACT.md:314 anchor=src/superclaude/core/WORKER-CONTRACT.md:493 chk=n,y,n,n family=worker-no-branch-claim fix=Write "The coordinator creates the child and its branch; a worker still creates no worktree (WC-13)." and update the expected string at tests/skills/test_worker_contract.py:2336 to match; this departs from the task brief, which dictated the "no branch" wording first=A1 origin=new: The new sentence says "a worker still creates no worktree and no branch (WC-13)", and the branch half is false. Rule WC-13 (line 72) only bars a worker from starting other workers through Orca, including creating a worktree with an agent, and says nothing about branches. Line 493 has the coordinator tell the issue's agent, which is a worker (lines 330 and 480), to start the next hand-back round "on a new branch `issue-<N>-r<n>`". A worker that follows line 314 could refuse that instruction.

Saved-probe re-check hit locations (may be empty): src/superclaude/core/WORKER-CONTRACT.md:314, src/superclaude/core/WORKER-CONTRACT.md:460, tests/skills/test_worker_contract.py:2327, tests/skills/test_worker_contract.py:2335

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
