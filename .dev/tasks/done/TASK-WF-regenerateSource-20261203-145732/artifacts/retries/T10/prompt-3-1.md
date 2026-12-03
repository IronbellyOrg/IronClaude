1984d4a5fd7c8fd8a13b922759b416f16685966d
Review one task for spec compliance.

Task brief: Task 10 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-145732/TASK-WF-regenerateSource-20261203-145732.md: the section "## Task 10: Document --as in the command file and the user guide", its body and its "Acceptance criteria:" bullets, numbered T10.AC1, T10.AC2 and so on in source order. Read that section of the plan file yourself.
Global constraints: the plan's "## Constraints" section in /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-145732/TASK-WF-regenerateSource-20261203-145732.md (read it).
Start sha: 1984d4a5fd7c8fd8a13b922759b416f16685966d
Diff against the start snapshot: the file /tmp/claude-1000/impl881/T10-diff.txt (the output of `git diff 1984d4a5fd7c8fd8a13b922759b416f16685966d -- src/superclaude/commands/worktrees.md docs/user-guide/commands.md tests/commands/test_worktrees_command.py`). Codegraph context: index_state: stale, checked_at: 2026-12-03T13:42:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-881, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-881. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of the changed symbols are in the touched files or their tests unless the diff file lists otherwise.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index b46d672f7..39895a503 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -647,14 +647,14 @@ Full option list: `~/.claude/commands/sc/release-split.md`.
 | Argument | What it does |
 |----------|--------------|
 | `list` | Prints the table of every worktree of every repo of ours, with its decision and reason. Removes nothing |
-| `archive <worktree>` | Runs only the save step for one worktree and prints `VERIFIED` when the saved copy matches GitHub. Plain `archive` writes to the evidence repo without `--apply`; `archive --as` does not (see `--as`); neither removes anything. Saving tracked edits or later commits as a patch and a bundle is not built; such a worktree is kept |
+| `archive <worktree>` | Runs only the save step for one worktree and prints `VERIFIED` when the saved copy matches GitHub. Plain `archive` writes to the evidence repo without `--apply`; `archive --as` does not (see `--as`); neither removes anything. Without `--as`, saving tracked edits or later commits as a patch and a bundle is not built; such a worktree is kept |
 | `retire <worktree>` | Removes one worktree whose work is safe. Run it from outside that worktree. It takes a path or a unique folder name |
 | `prune` | Applies the same decision to every worktree. Without `--apply` it prints the table and writes `prune-<UTC stamp>.md` and `.json` under `--out`; with `--apply` it removes the removable ones |
 | `--apply` | Actually removes (`retire` and `prune`). Without it nothing is removed, closed or cleared |
-| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. States why a worktree with no merged pull request is finished: `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>` (the last two must agree with pull request N on this worktree's branch). The reason is typed by a person; the coordinator and workers never pass it. `archive --as` is a dry run until `--apply`; it then also saves tracked edits as patches and commits on no remote branch as a bundle. Still refused or kept: a secret in those files or commits, an open issue, for `retire` an idle time under the floor, a process inside. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
+| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
 | `--out <dir>` | The folder for the table files and the per-repo lock files. Never inside a worktree. Default `~/.local/state/worktree-cleanup` |
 
-**The eight rules.** A worktree is removed only when all of these hold, and the first one that fails is the reason shown: (1) it is a linked worktree of one of our repos, not the main checkout, not the folder you run in, not locked and not detached; (2) its own pull request is merged, judged from the pull request and not from commit ancestry; (3) nothing was added after that pull request; (4) every issue it relates to is closed; (5) nothing unsaved is in it, which means no changed tracked file, no untracked file outside `.dev/` and no ignored file that is not build output; (6) nothing but its own Orca terminals is using it; (7) it has been idle for the idle floor (7 days) and is not new; (8) it is not pinned in Orca and has no keep file. Anything the command cannot read counts as a reason to keep the worktree. Under `--as <label>` the label replaces rule 2 (`closed-pr<N>` and `landed-pr<N>` must still agree with pull request N); rule 3 becomes a check that the local commits could be counted, because the save bundles every commit that is on no remote branch; and rule 5 accepts changed tracked files, because the save keeps them as patches, while an untracked file outside `.dev/`, an ignored file of unknown kind, a possible secret or a failed save still keeps the worktree. For `retire`, rules 4, 6, 7 and 8 apply as written.
+**The eight rules.** A worktree is removed only when all of these hold, and the first one that fails is the reason shown: (1) it is a linked worktree of one of our repos, not the main checkout, not the folder you run in, not locked and not detached; (2) its own pull request is merged, judged from the pull request and not from commit ancestry; (3) nothing was added after that pull request; (4) every issue it relates to is closed; (5) nothing unsaved is in it, which means no changed tracked file, no untracked file outside `.dev/` and no ignored file that is not build output; (6) nothing but its own Orca terminals is using it; (7) it has been idle for the idle floor (7 days) and is not new; (8) it is not pinned in Orca and has no keep file. Anything the command cannot read counts as a reason to keep the worktree. Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files. For `retire --as` the other rules apply as written.
 
 **What a removal does, in order:**
 
diff --git a/src/superclaude/commands/worktrees.md b/src/superclaude/commands/worktrees.md
index 0e4717f19..063f7db3b 100644
--- a/src/superclaude/commands/worktrees.md
+++ b/src/superclaude/commands/worktrees.md
@@ -12,7 +12,7 @@ allowed-tools: Bash
 
 # /sc:worktrees: Clean Up Finished Git Worktrees
 
-`/sc:worktrees <verb>` runs the cleanup script of this checkout, `scripts/worktree_cleanup.py`, and prints its table. A worktree is removed only when all eight rules hold: it is a linked worktree of one of our repos, its own pull request is merged, nothing was added after that pull request, every issue it relates to is closed, nothing unsaved is in it, nothing but its own Orca terminals is using it, it has been idle for the idle floor, and it is not pinned. Untracked and ignored `.dev/` files are first saved to the evidence repo and checked against GitHub. If anything cannot be read or finished, the worktree is kept and the reason is shown. A worktree with no merged pull request can be saved and removed with a stated reason (`--as <label>` on `archive` or `retire`). The label then replaces the merged pull request of rule 2 (`closed-pr<N>` and `landed-pr<N>` must still agree with pull request N). Rule 3 becomes a check that the local commits could be counted, because the save bundles every commit that is on no remote branch. Rule 5 accepts changed tracked files, because the save keeps them as patches, but still keeps the worktree for an untracked file outside `.dev/`, an ignored file of unknown kind, a possible secret or a failed save. For `retire`, the rules on open issues, processes inside, a nested checkout, the idle floor and pinning apply as written.
+`/sc:worktrees <verb>` runs the cleanup script of this checkout, `scripts/worktree_cleanup.py`, and prints its table. A worktree is removed only when all eight rules hold: it is a linked worktree of one of our repos, its own pull request is merged, nothing was added after that pull request, every issue it relates to is closed, nothing unsaved is in it, nothing but its own Orca terminals is using it, it has been idle for the idle floor, and it is not pinned. Untracked and ignored `.dev/` files are first saved to the evidence repo and checked against GitHub. If anything cannot be read or finished, the worktree is kept and the reason is shown. A worktree with no merged pull request can be saved and removed with a stated reason (`--as <label>` on `archive` or `retire`). Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files. For `retire --as` the other rules apply as written.
 
 `list`, `retire` and `prune` are dry runs unless you type `--apply`. Plain `archive` writes to the evidence repository without `--apply` and removes nothing; `archive --as` does not (it is a dry run without `--apply`); and `prune` without `--apply` writes only its local report files. `/sc:worktrees` is for a person, or for the coordinator after the person's yes in chat for that exact worktree (the Issue pipeline duties in `~/.claude/WORKER-CONTRACT.md` give the steps). It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it.
 
@@ -34,11 +34,11 @@ Explicit only: a person types `/sc:worktrees <verb>`, or the coordinator runs it
 | Argument | Meaning |
 |---|---|
 | `list` | Print the table of every worktree of every repo of ours with its decision and reason; removes nothing |
-| `archive <worktree>` | Run only the save step for one worktree and print `VERIFIED` when the copy matches GitHub; plain `archive` writes to the evidence repo without `--apply`, `archive --as` does not, and neither removes anything |
+| `archive <worktree>` | Run only the save step for one worktree and print `VERIFIED` when the copy matches GitHub; plain `archive` writes to the evidence repo without `--apply`, `archive --as` does not (see `--as`), and neither removes anything |
 | `retire <worktree>` | Remove one worktree whose work is safe; run it from outside that worktree; takes a path or a unique folder name |
 | `prune` | Apply the same decision to every worktree; with `--apply` it removes the removable ones, without it it writes the table to `<out>/prune-<UTC stamp>.md` and `.json` |
 | `--apply` | Actually remove (`retire` and `prune`). Pass it only when the person typed it, or, when the coordinator runs `retire`, only after the person's yes in chat for that exact worktree. Without it nothing is removed, closed or cleared |
-| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. States why a worktree with no merged pull request is finished: `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>` (the last two must agree with pull request N on this worktree's branch). The reason is typed by a person. `archive --as` is a dry run until `--apply`; it then also saves tracked edits as patches and commits on no remote branch as a bundle. Still refused or kept: a secret in those files or commits, an open issue, for `retire` an idle time under the floor, a process inside. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
+| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
 | `--out <dir>` | The folder for the table files and the per-repo lock files; never inside a worktree (default `~/.local/state/worktree-cleanup`) |
 
 ## STOP rules (checked before anything runs)
diff --git a/tests/commands/test_worktrees_command.py b/tests/commands/test_worktrees_command.py
index b889f011d..3d1d0477d 100644
--- a/tests/commands/test_worktrees_command.py
+++ b/tests/commands/test_worktrees_command.py
@@ -9,6 +9,8 @@ from pathlib import Path
 ROOT = Path(__file__).resolve().parents[2]
 COMMAND = ROOT / "src/superclaude/commands/worktrees.md"
 
+GUIDE = ROOT / "docs/user-guide/commands.md"
+SCRIPT = ROOT / "scripts/worktree_cleanup.py"
 OPTION_ROWS = ["list", "archive", "retire", "prune", "--apply", "--as", "--out"]
 REASON_LABELS = ["oneoff", "abandoned", "cancelled", "detached", "closed-pr<N>", "landed-pr<N>"]
 THREE_WAY = (
@@ -20,6 +22,17 @@ PERSON_ONLY = (
     "Let the coordinator or a worker pass `--as`; the coordinator route stays exactly "
     "`archive <worktree>` then `retire <worktree> --apply`"
 )
+# Derived from _rule1 to _rule8 of scripts/worktree_cleanup.py; used word for word in both files.
+RULES_UNDER_AS = (
+    "Under `--as <label>` four rules change. "
+    "Rule 1 no longer keeps a detached worktree when the label is `detached`. "
+    "Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch "
+    "closed without merging, `landed-pr<N>` needs it merged, and the other four labels "
+    "need no pull request. "
+    "Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. "
+    "Rule 5 no longer keeps changed tracked files. "
+    "For `retire --as` the other rules apply as written."
+)
 FORBIDDEN_OPTIONS = ["--force", "--yes", "--unattended"]
 STOP_SENTENCE = (
     "`/sc:worktrees` runs only inside an IronClaude checkout "
@@ -133,15 +146,31 @@ def test_apply_is_passed_only_when_typed():
 
 
 def test_the_three_way_description_is_in_both_surfaces():
-    guide = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
+    guide = GUIDE.read_text(encoding="utf-8")
     section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
     for body in (_text(), section):
         assert THREE_WAY in body
         assert "is the one verb that writes without it" not in body
 
 
+def test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces():
+    guide = GUIDE.read_text(encoding="utf-8")
+    section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
+    assert RULES_UNDER_AS in _text()
+    assert RULES_UNDER_AS in section
+
+
+def test_the_shared_block_matches_the_script():
+    """The labels and the detached skip that the block describes are in the script."""
+    code = SCRIPT.read_text(encoding="utf-8")
+    assert 'REASON_FIXED = ("oneoff", "abandoned", "cancelled", "detached")' in code
+    assert "(closed|landed)-pr[0-9]+" in code
+    assert '(wt.detached or not wt.branch) and i.reason != "detached"' in code
+    assert "if i.local_commits is None:" in code
+    assert "if s.changed_tracked and not i.reason:" in code
+
+
 def test_as_is_on_archive_and_retire_only_with_the_six_labels():
-    text = _text()
     usage = _section("Usage")
     assert "archive <worktree> [--as <label> [--apply]]" in usage
     assert "retire <worktree> [--as <label>] [--apply]" in usage
@@ -153,19 +182,17 @@ def test_as_is_on_archive_and_retire_only_with_the_six_labels():
     for label in REASON_LABELS:
         assert f"`{label}`" in row, label
     assert "`archive` and `retire` only, never `prune` or `list`" in row
-    assert "The reason is typed by a person" in row
     assert "`archive --as` is a dry run until `--apply`" in row
     assert (
         "A worktree holding a nested checkout is saved by `archive --as` "
         "but still kept by `retire --as`"
     ) in row
     assert "reason a person states (--as)" in _frontmatter()["description"]
-    assert "saved and removed with a stated reason" in text
+    assert "saved and removed with a stated reason" in _text()
 
 
 def test_as_is_person_only_and_the_coordinator_route_is_unchanged():
-    boundaries = _section("Boundaries")
-    will_not = boundaries.split("**Will Not:**", 1)[1]
+    will_not = _section("Boundaries").split("**Will Not:**", 1)[1]
     assert PERSON_ONLY in will_not
     assert "The reason is typed by a person" in _section("Options")
 

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:657 anchor=scripts/worktree_cleanup.py:2014 chk=n,y,n,n family=overstated-rules fix=in the eight-rules paragraph say that under --as detached the not detached part of rule 1 no longer keeps the worktree (a branchless worktree is otherwise still kept); one clause is enough first=A2 origin=fix-induced: the guide lists rule 1 as not detached and states the --as changes to rules 2, 3 and 5 only, so a reader concludes a detached worktree is always kept; _rule1 skips the detached HEAD keep when the reason is detached, so the paragraph is false for that label.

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
