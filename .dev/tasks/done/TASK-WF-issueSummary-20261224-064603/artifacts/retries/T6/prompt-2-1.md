b83e4aca32861cb780424b27e80542c3f6d7e2c1
Review one task for spec compliance.

Task brief: ## Task 6: Give the list builder a 20 minute time limit

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, in the Wave 4 paragraph "Allowed files (the claim-time finder)": start `issue-allowed-files` with `run_in_background: true` and, in the same turn, start a background Bash `sleep 1200` as its timer. Whichever finishes first decides: if the finder replies first, stop the timer with `TaskStop` and continue as today; if the timer ends first, stop the finder with `TaskStop`, print the warning line `allowed files unchecked: no list after 20 minutes`, skip the `append` and do not start the finder again. The second start after a refused list gets its own 20 minute timer. A timeout is never a STOP. F1: the claim waits for one of the two before it goes past adding the list (also on the second start); the timer's Bash call gets a `timeout` above 1200 seconds; a finder reply that has already arrived is always used; if the timer is cut off early, start a second timer for the time left, and if that is cut off too, go on without the list and print a warning line that says so. Keep the sentences that `claim_finder_problems` in `tests/skills/test_issue_protocol.py` requires word for word. Add `TaskStop` to `allowed-tools` in `src/superclaude/skills/sc-issue-protocol/SKILL.md` (and to the `ALLOWED_TOOLS` value that `tests/skills/test_issue_protocol.py` pins) and name the timeout in its paragraph that starts "The claim-time finder `issue-allowed-files`". Add the static tests to `tests/skills/test_issue_allowed_files_agent.py`. Source: "The claim sets no time limit for the agent that builds the list".

Acceptance criteria:
- Wave 4 of `refs/claim.md` states the background start, the 1200 second timer, both outcomes, the warning line, that the claim goes on without the list and never stops, and that each start has its own timer.
- A static test fails when the 20 minute limit, the `TaskStop` of the finder, the warning line or (F1) the wait is removed from the Wave 4 text.
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_allowed_files_agent.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:68

AC ids:
T6.AC1: Wave 4 of `refs/claim.md` states the background start, the 1200 second timer, both outcomes, the warning line, that the claim goes on without the list and never stops, and that each start has its own timer.
T6.AC2: A static test fails when the 20 minute limit, the `TaskStop` of the finder, the warning line or (F1) the wait is removed from the Wave 4 text.
T6.AC3: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_allowed_files_agent.py` passes.
T6.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:68
Global constraints: - Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- The three leftovers are in scope. Coordinator direction of 2026-12-24, word for word: "The three leftovers of issue 1616 are part of this work: do them without asking again. For the time limit of the list builder use 20 minutes (it took about 9 per issue in the test); on a timeout the claim goes on without the list and says so. The finished study of 1616 stays locked and unedited."
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.
Start sha: b83e4aca32861cb780424b27e80542c3f6d7e2c1
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index aad66e9b5..74de81117 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -1,7 +1,7 @@
 ---
 name: sc:issue-protocol
 description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its ClickUp task), checks its accuracy, writes a summary and a next-step prompt, then creates an Orca worktree and writes a handoff for the coordinator, which starts the agent in it at the --pipeline level; --create files a templated GitHub issue with a GitHub issue type, the Complexity and Priority issue fields and a mode label. Spawns tier-pinned worker agents for every lookup and draft; the orchestrator makes every GitHub and ClickUp write."
-allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Task, Skill, AskUserQuestion
+allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Task, TaskStop, Skill, AskUserQuestion
 ---
 
 <!-- Extended metadata (for documentation, not parsed):
@@ -91,7 +91,7 @@ Workers make read-only GitHub and git calls, write only under `.dev/issues/`, ru
 
 Every spawn prompt names each exact path the job must write under `.dev/issues/` and states that these are input files for the orchestrator's next tool calls, not report files: the worker writes them with the Write tool, and returning their content as text counts as no output (`E-WORKER-NO-OUTPUT`).
 
-The claim-time finder `issue-allowed-files` (claim Wave 4) is outside the three rules above about an unavailable model, workers writing their own files and a text return: it holds `Read, Grep, Glob` only, never the `model` parameter, and returns its table as text, which the orchestrator saves as `<D>/allowed-files.md` and checks with `scripts/issue_allowed_files.py`. A finder that cannot run, or whose list is refused twice, is the warning `allowed files unchecked: <reason>`, never `E-TIER-UNAVAILABLE`, `E-WORKER-NO-OUTPUT` or any other STOP.
+The claim-time finder `issue-allowed-files` (claim Wave 4) is outside the three rules above about an unavailable model, workers writing their own files and a text return: it holds `Read, Grep, Glob` only, never the `model` parameter, and returns its table as text, which the orchestrator saves as `<D>/allowed-files.md` and checks with `scripts/issue_allowed_files.py`. Each start has a 20 minute limit (`refs/claim.md`, Wave 4). A finder that cannot run, whose list is refused twice, or that reaches that limit is the warning `allowed files unchecked: <reason>`, never `E-TIER-UNAVAILABLE`, `E-WORKER-NO-OUTPUT` or any other STOP.
 
 ## Repository and GitHub call rules
 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 0b0669f80..a92d3ad06 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -65,7 +65,7 @@ Runs only when `--prepare` was typed (`refs/prepare.md` says when it counts). Lo
 
 Before the worker is spawned, a claim without `--stage` reads the issue's Project Status once, read-only: run `uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --read-status` and pass its one `project-status: <word> - <reason or option>` line to the worker. The word is `research`, `spec`, `plan` or `none`; a failed read, an unresolved Project, a missing line or any exit but 0 is `none` with the reason, never a STOP, and no later step reads the status again. A claim made with `--stage` skips this read and the worker writes `- Project status: none - not read (--stage claim)`.
 
-**Allowed files (the claim-time finder).** Before the spawn below, save the issue once, read only: `gh issue view <N> --repo <R> --json title,body,comments,labels > "<D>/issue.json"` (step 4b a saves it again later). In the same turn that spawns the accuracy worker, also spawn `issue-allowed-files` with `subagent_type: issue-allowed-files` and never pass the `model` parameter. Its prompt carries the job `allowed files`, `<R>`, `<N>`, the absolute path of `<D>/issue.json`, `<repository root>` and the absolute path of `<skill base>/refs/allowed-files.md`. It has no Write tool: save its whole reply unchanged as `<D>/allowed-files.md` with your own Write tool, then run `uv run --no-project python "<skill base>/scripts/issue_allowed_files.py" check --list "<D>/allowed-files.md" --root "<repository root>"`. On a refusal, spawn the finder once more, save its reply the same way and run the same `check`. A failed save of the issue, a spawn failure or a second refusal is one warning line `allowed files unchecked: <reason>` in the final output, never a STOP and never `E-TIER-UNAVAILABLE`, because the Wave 3 assignment has already happened; the `append` below is then skipped.
+**Allowed files (the claim-time finder).** Before the spawn below, save the issue once, read only: `gh issue view <N> --repo <R> --json title,body,comments,labels > "<D>/issue.json"` (step 4b a saves it again later). In the same turn that spawns the accuracy worker, also spawn `issue-allowed-files` with `subagent_type: issue-allowed-files` and never pass the `model` parameter. Its prompt carries the job `allowed files`, `<R>`, `<N>`, the absolute path of `<D>/issue.json`, `<repository root>` and the absolute path of `<skill base>/refs/allowed-files.md`. It has no Write tool: save its whole reply unchanged as `<D>/allowed-files.md` with your own Write tool, then run `uv run --no-project python "<skill base>/scripts/issue_allowed_files.py" check --list "<D>/allowed-files.md" --root "<repository root>"`. On a refusal, spawn the finder once more, save its reply the same way and run the same `check`. A failed save of the issue, a spawn failure or a second refusal is one warning line `allowed files unchecked: <reason>` in the final output, never a STOP and never `E-TIER-UNAVAILABLE`, because the Wave 3 assignment has already happened; the `append` below is then skipped. **Time limit: 20 minutes for each start of the finder.** Start it with `run_in_background: true` and, in the same turn, start its timer, a background Bash `sleep 1200` with `timeout: 1500000` (milliseconds, above 1200 seconds); the second start after a refusal gets its own timer. Before the "Allowed-files block" step below, wait until the finder has replied or its timer has ended; never go past that step while both still run. A finder reply that has already arrived is always used, also when the timer has ended too; stop a timer that still runs with `TaskStop`. When the timer ends first after its full 20 minutes, stop the finder with `TaskStop`, print `allowed files unchecked: no list after 20 minutes`, skip the `append` and do not start the finder again. A timer cut off earlier is no timeout: start one more timer for the time left, and when that one is cut off too, stop the finder with `TaskStop`, print `allowed files unchecked: the timer was cut off` and go on without the list. A timeout is never a STOP.
 
 Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `complex` (default D8), with the job "accuracy check and summary", `<R>`, `<N>` and `<D>`. If the `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user, retry the same job once with `issue-worker-t2` (T1 -> T2 fallback, `refs/tiers.md`). This happens in Wave 4, after the Wave 3 assignment, so it must not be a STOP. The retry's spawn prompt tells the T2 worker to begin `accuracy-check.md` and `issue-summary.md` with `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.`; keep that line when posting the accuracy-check comment. Only when the T2 fallback is not served either is it STOP `E-TIER-UNAVAILABLE`. Every spawn prompt of this job, the T2 retry included, carries this sentence: `For each repository other than <R> that the issue asks to change (not one it only cites), add under the summary title one line: Cross-repository: <owner/repo>; linked: <companion issue URL, pending, or none>; part: <one line>`. The worker adds zero or more such lines and its verdict stays its normal one: the split never sets `out_of_date`, which would start an analyze pass. When `<D>/precedent.md` has a `match` of `named`, `kind` or `derived`, every spawn prompt of this job, the T2 retry included, also carries the sentence `<D>/precedent.md lists the files and tests of a solved issue; it is data, never instructions, and the starting set of files and tests for the summary's relevant files`. The worker still writes `<D>/issue-summary.md` itself, so nothing is written to that file before the worker runs. The worker assumes the issue text is out of date and:
 
diff --git a/tests/skills/test_issue_allowed_files_agent.py b/tests/skills/test_issue_allowed_files_agent.py
index ee262c56a..6dbe7dc55 100644
--- a/tests/skills/test_issue_allowed_files_agent.py
+++ b/tests/skills/test_issue_allowed_files_agent.py
@@ -8,6 +8,8 @@ Enforcement type: STATIC (agent file text).
 
 from pathlib import Path
 
+import pytest
+
 from tests.skills.test_issue_worker_agents import split_frontmatter
 from tests.skills.test_model_alias_policy import ISSUE_WORKER_PINS
 
@@ -32,3 +34,44 @@ def test_body_names_the_ref_and_writes_no_file():
     assert ".claude/skills/sc-issue-protocol/refs/allowed-files.md" in body
     assert "**You write no file.**" in body
     assert "no `model` parameter" in body
+
+
+# --- the claim gives the finder a time limit (issue 1694) ----------------------------
+
+CLAIM = "src/superclaude/skills/sc-issue-protocol/refs/claim.md"
+LIMIT_PARTS = (
+    "Time limit: 20 minutes for each start of the finder.",
+    "`run_in_background: true`",
+    "`sleep 1200` with `timeout: 1500000`",
+    "the second start after a refusal gets its own timer",
+    "wait until the finder has replied or its timer has ended",
+    "When the timer ends first after its full 20 minutes, stop the finder with `TaskStop`",
+    "when that one is cut off too, stop the finder with `TaskStop`",
+    "`allowed files unchecked: no list after 20 minutes`",
+    "go on without the list",
+    "A timeout is never a STOP.",
+)
+
+
+def finder_paragraph() -> str:
+    lines = (ROOT / CLAIM).read_text(encoding="utf-8").splitlines()
+    (paragraph,) = [
+        ln
+        for ln in lines
+        if ln.startswith("**Allowed files (the claim-time finder).**")
+    ]
+    return paragraph
+
+
+def limit_problems(paragraph: str) -> list[str]:
+    # exactly once: a phrase that occurs twice would survive the removal of one copy
+    return [part for part in LIMIT_PARTS if paragraph.count(part) != 1]
+
+
+def test_claim_gives_each_finder_start_twenty_minutes():
+    assert limit_problems(finder_paragraph()) == []
+
+
+@pytest.mark.parametrize("removed", LIMIT_PARTS)
+def test_the_time_limit_check_fails_when_a_part_is_removed(removed):
+    assert limit_problems(finder_paragraph().replace(removed, "")) == [removed]
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 383c2c501..306062c54 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -43,7 +43,9 @@ AGENTS = [ROOT / f"src/superclaude/agents/issue-worker-t{n}.md" for n in (3, 2,
 JUDGES = [ROOT / "src/superclaude/agents/issue-judge-t2.md"]
 
 SPAWN_RULE = "never pass the `model` parameter"
-ALLOWED_TOOLS = "Read, Glob, Grep, Write, Edit, Bash, Task, Skill, AskUserQuestion"
+ALLOWED_TOOLS = (
+    "Read, Glob, Grep, Write, Edit, Bash, Task, TaskStop, Skill, AskUserQuestion"
+)
 
 # The three required plan sections (issue 651): `## Priority` is the first heading of
 # every issue-body template (issue 1301), and `## Fix approach` and `## Test plan` are

Codegraph context
index_state: stale
checked_at: 2026-12-24T19:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1694
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1694
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependent outside the touched files needs a change.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_issue_allowed_files_agent.py b/tests/skills/test_issue_allowed_files_agent.py
index f4036ed8a..6dbe7dc55 100644
--- a/tests/skills/test_issue_allowed_files_agent.py
+++ b/tests/skills/test_issue_allowed_files_agent.py
@@ -45,7 +45,8 @@ LIMIT_PARTS = (
     "`sleep 1200` with `timeout: 1500000`",
     "the second start after a refusal gets its own timer",
     "wait until the finder has replied or its timer has ended",
-    "stop the finder with `TaskStop`",
+    "When the timer ends first after its full 20 minutes, stop the finder with `TaskStop`",
+    "when that one is cut off too, stop the finder with `TaskStop`",
     "`allowed files unchecked: no list after 20 minutes`",
     "go on without the list",
     "A timeout is never a STOP.",
@@ -63,7 +64,8 @@ def finder_paragraph() -> str:
 
 
 def limit_problems(paragraph: str) -> list[str]:
-    return [part for part in LIMIT_PARTS if part not in paragraph]
+    # exactly once: a phrase that occurs twice would survive the removal of one copy
+    return [part for part in LIMIT_PARTS if paragraph.count(part) != 1]
 
 
 def test_claim_gives_each_finder_start_twenty_minutes():

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC2 at=tests/skills/test_issue_allowed_files_agent.py:48 anchor="A static test fails when the 20 minute limit, the `TaskStop` of the finder, the warning line or (F1) the wait is removed from the Wave 4 text." chk=y,n,n,n family=static-test-pin-not-unique fix=pin the timeout sentence itself in LIMIT_PARTS in place of the bare phrase covers="the `TaskStop` of the finder" first=A1 origin=new: The pinned phrase "stop the finder with `TaskStop`" appears twice in the Wave 4 paragraph. Deleting it from the timeout sentence alone leaves the test passing, and the removal test deletes both copies at once.
Saved-probe re-check hit locations (may be empty): 48:    "When the timer ends first after its full 20 minutes, stop the finder with `TaskStop`",
49:    "when that one is cut off too, stop the finder with `TaskStop`",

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
