f2f72b7cabb2a02a3c6cba6f91514acc46c6a77e
Review one task for spec compliance.

Task brief: 
## Task 16: Document --skip, the per-package limit and the new rules in the command text and the user guide

Depends on: Task 6, Task 8, Task 13, Task 14

Edit src/superclaude/commands/worktrees.md and docs/user-guide/commands.md (lines 929 to 971 area, syntax at 936, options at 941 to 949, rules paragraph at 951). Add the --skip option row and a separate bullet under Will Not that says --skip is for a person only, like --as, and that the coordinator and workers never pass it (do not reword the --as sentence pinned at tests/commands/test_worktrees_command.py lines 29 to 32); insert [--skip <path>] after [--apply]] in the archive usage line so the pinned "archive <worktree> [--as <label> [--apply]]" substring still holds; update the shared rules block that says "Rule 5 no longer keeps changed tracked files." (worktrees.md line 15, commands.md line 951) to also say that untracked files outside .dev are saved under --as, and describe: the per-package limit of about 200 files and what is dropped (summaries first) and deleted at retire, the not-saved gate logs under .dev/issues, the narrower rule 4 (only the closing reference, the branch name and the folder name count), the dead-session lock, the generated-folder table, the Orca helper rule and the REPO/FOLDER selector. No em dashes or en dashes, no src/superclaude path inside worktrees.md, and the file stays at most 110 lines. Run make sync-dev then make verify-sync; never stage anything under .claude/.

Acceptance criteria:
- Start state: none, launch path unchanged: src/superclaude/commands/worktrees.md:15
- tests/commands/test_worktrees_command.py passes with updated OPTION_ROWS (line 15, checked near 117), the argument-hint pin (lines 96 to 99), RULES_UNDER_AS (lines 34 to 43) and a new pin for the --skip Will Not bullet; the 110-line cap (lines 293 to 294), the em dash rule and the forbidden src/superclaude text still pass.
- make verify-sync passes after make sync-dev, and git status shows no staged path under .claude/.
- docs/user-guide/commands.md describes the same option, limit and rules as worktrees.md, and docs/designs/issue-closeout-coordinator-route.md is not edited (the coordinator route stays archive then retire --apply with no new flag).
- Against a baseline taken before Task 1 (make lint, make test and uv run mypy on scripts/worktree_cleanup.py, tests/hooks/test_launch_job_identity.py and the new test files): make lint and make test show no failure the baseline did not, and mypy shows no new error on those files.

AC ids (in source order):
T16.AC1: Start state: none, launch path unchanged: src/superclaude/commands/worktrees.md:15
T16.AC2: tests/commands/test_worktrees_command.py passes with updated OPTION_ROWS (line 15, checked near 117), the argument-hint pin (lines 96 to 99), RULES_UNDER_AS (lines 34 to 43) and a new pin for the --skip Will Not bullet; the 110-line cap (lines 293 to 294), the em dash rule and the forbidden src/superclaude text still pass.
T16.AC3: make verify-sync passes after make sync-dev, and git status shows no staged path under .claude/.
T16.AC4: docs/user-guide/commands.md describes the same option, limit and rules as worktrees.md, and docs/designs/issue-closeout-coordinator-route.md is not edited (the coordinator route stays archive then retire --apply with no new flag).
T16.AC5: Against a baseline taken before Task 1 (make lint, make test and uv run mypy on scripts/worktree_cleanup.py, tests/hooks/test_launch_job_identity.py and the new test files): make lint and make test show no failure the baseline did not, and mypy shows no new error on those files.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: f2f72b7cabb2a02a3c6cba6f91514acc46c6a77e
Diff against the start snapshot: 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 7f61fbf37..44f588ddb 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -934,7 +934,7 @@ An unknown flag, a flag with no value (`--fast` is the one flag that takes none)
 **Syntax:**
 
 ```
-/sc:worktrees <list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--out <dir>]
+/sc:worktrees <list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--skip <path>] [--out <dir>]
 ```
 
 **Options:**
@@ -947,16 +947,19 @@ An unknown flag, a flag with no value (`--fast` is the one flag that takes none)
 | `prune` | Applies the same decision to every worktree. Without `--apply` it prints the table and writes `prune-<UTC stamp>.md` and `.json` under `--out`; with `--apply` it removes the removable ones |
 | `--apply` | Actually removes (`retire` and `prune`). Without it nothing is removed, closed or cleared |
 | `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. `archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
+| `--skip <path>` | `archive` and `retire` only, for a person only, like `--as`; the coordinator and workers never pass it. Leaves this worktree-relative file or folder out of the save; it is listed in the saved copy's manifest and deleted at retire. Repeat it for more paths. A path that matches no file to save, or that lies inside a folder that is saved or left out whole, refuses the save |
 | `--out <dir>` | The folder for the table files and the per-repo lock files. Never inside a worktree. Default `~/.local/state/worktree-cleanup` |
 
-**The eight rules.** A worktree is removed only when all of these hold, and the first one that fails is the reason shown: (1) it is a linked worktree of one of our repos, not the main checkout, not the folder you run in, not locked and not detached; (2) its own pull request is merged, judged from the pull request and not from commit ancestry; (3) nothing was added after that pull request; (4) every issue it relates to is closed; (5) nothing unsaved is in it, which means no changed tracked file, no untracked file outside `.dev/` and no ignored file that is not build output; (6) nothing but its own Orca terminals is using it; (7) it has been idle for the idle floor (7 days) and is not new; (8) it is not pinned in Orca and has no keep file. Anything the command cannot read counts as a reason to keep the worktree. Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files. For `retire --as` the other rules apply as written. `archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save.
+**The eight rules.** A worktree is removed only when all of these hold, and the first one that fails is the reason shown: (1) it is a linked worktree of one of our repos, not the main checkout, not the folder you run in, not locked and not detached; (2) its own pull request is merged, judged from the pull request and not from commit ancestry; (3) nothing was added after that pull request; (4) every issue it relates to is closed; (5) nothing unsaved is in it, which means no changed tracked file, no untracked file outside `.dev/` and no ignored file that is not build output; (6) nothing but its own Orca terminals is using it; (7) it has been idle for the idle floor (7 days) and is not new; (8) it is not pinned in Orca and has no keep file. Anything the command cannot read counts as a reason to keep the worktree. Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files or untracked files outside `.dev/`; untracked files outside `.dev/` are saved under `--as`, with the token and URL-password checks. For `retire --as` the other rules apply as written. `archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save.
+
+Rule 4 counts only an issue named by the pull request's closing reference, the branch name or the folder name; an issue only mentioned elsewhere (the pull request title or body, the Orca card comment, the Orca linked issue) is shown but never keeps the worktree. Rule 5 treats these ignored files as generated, judged by content: the issue claim's `.claude/settings.local.json` when it holds exactly what the claim writes, a file in `.claude/output-styles/` that is byte for byte its sync-dev source, a `.claude/scheduled_tasks.lock` whose process is gone (a dead session's lock), and the folders a fixed table lists as build or test output for that repo (for IronOrca `.tmp/vitest-zod-cache`, `.anti-slop-plugin`, `.cache/typecheck` and `out`); any other ignored file still keeps the worktree. Rule 6 no longer keeps a worktree for an unreadable process that is one of Orca's own helpers (its command under `/opt/Orca/` with a `--type=` argument) when its command line does not name the worktree. A save writes at most 200 files per package: files outside `.dev/` and `.superclaude/` always count first, and when they alone pass the limit the save is refused and a person passes `--skip`; of the rest, small summaries (`.md`, `.txt`, `.json`, `.yaml` and `.patch` under 1 MiB) are kept first, then shallower and smaller files, and what does not fit is not saved, is listed in the saved copy's manifest and is deleted at retire. Gate logs (`gate-*.log` and `gate-*.txt` under `.dev/issues/<number>/`) are never saved and are deleted at retire. A `<worktree>` is a path, a unique folder name or `REPO/FOLDER` (the repo folder's name and the worktree folder's name).
 
 **What a removal does, in order:**
 
 1. Saves the untracked and ignored `.dev/` files to the evidence repo, checks the saved copy against GitHub and prints `VERIFIED`.
 2. Closes the worktree's Orca terminals, only after every rule passed and the save was verified.
 3. Checks the worktree again; a change or a process still inside keeps it.
-4. Clears exactly the saved files, and nothing else.
+4. Clears exactly the saved files and the files left out of the save (paths named with `--skip`, files over the limit and the not-saved gate logs), and nothing else.
 5. Removes the worktree without force, removes its local branch with the safe form of the branch delete (a branch that git says is not fully merged, as after a squash merge, is reported as kept), and reads the result back.
 
 A failure at any step keeps the worktree and shows the cause.
@@ -969,7 +972,7 @@ A failure at any step keeps the worktree and shows the cause.
 
 **Stops outside a checkout:** the command runs only inside an IronClaude checkout that has `scripts/worktree_cleanup.py`; anywhere else it prints that and runs nothing.
 
-**Who may run it:** a person, or the coordinator after the person's yes in chat for that exact worktree (`archive` first, then `retire --apply`, never `prune`, and the coordinator or a worker never passes `--as`). It closes terminals and removes work, so a dispatched worker never runs it: it is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`.
+**Who may run it:** a person, or the coordinator after the person's yes in chat for that exact worktree (`archive` first, then `retire --apply`, never `prune`, and the coordinator or a worker never passes `--as` or `--skip`). It closes terminals and removes work, so a dispatched worker never runs it: it is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`.
 
 **Examples:**
 
diff --git a/src/superclaude/commands/worktrees.md b/src/superclaude/commands/worktrees.md
index 063f7db3b..3a5061aae 100644
--- a/src/superclaude/commands/worktrees.md
+++ b/src/superclaude/commands/worktrees.md
@@ -6,13 +6,15 @@ category: workflow
 complexity: standard
 mcp-servers: []
 personas: [analyzer]
-argument-hint: "<list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--out <dir>]"
+argument-hint: "<list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--skip <path>] [--out <dir>]"
 allowed-tools: Bash
 ---
 
 # /sc:worktrees: Clean Up Finished Git Worktrees
 
-`/sc:worktrees <verb>` runs the cleanup script of this checkout, `scripts/worktree_cleanup.py`, and prints its table. A worktree is removed only when all eight rules hold: it is a linked worktree of one of our repos, its own pull request is merged, nothing was added after that pull request, every issue it relates to is closed, nothing unsaved is in it, nothing but its own Orca terminals is using it, it has been idle for the idle floor, and it is not pinned. Untracked and ignored `.dev/` files are first saved to the evidence repo and checked against GitHub. If anything cannot be read or finished, the worktree is kept and the reason is shown. A worktree with no merged pull request can be saved and removed with a stated reason (`--as <label>` on `archive` or `retire`). Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files. For `retire --as` the other rules apply as written.
+`/sc:worktrees <verb>` runs the cleanup script of this checkout, `scripts/worktree_cleanup.py`, and prints its table. A worktree is removed only when all eight rules hold: it is a linked worktree of one of our repos, its own pull request is merged, nothing was added after that pull request, every issue it relates to is closed, nothing unsaved is in it, nothing but its own Orca terminals is using it, it has been idle for the idle floor, and it is not pinned. Untracked and ignored `.dev/` files are first saved to the evidence repo and checked against GitHub. If anything cannot be read or finished, the worktree is kept and the reason is shown. A worktree with no merged pull request can be saved and removed with a stated reason (`--as <label>` on `archive` or `retire`). Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files or untracked files outside `.dev/`; untracked files outside `.dev/` are saved under `--as`, with the token and URL-password checks. For `retire --as` the other rules apply as written.
+
+Rule 4 counts only an issue named by the pull request's closing reference, the branch name or the folder name; an issue only mentioned elsewhere (the pull request title or body, the Orca card comment, the Orca linked issue) is shown but never keeps the worktree. Rule 5 treats these ignored files as generated, judged by content: the issue claim's `.claude/settings.local.json` when it holds exactly what the claim writes, a file in `.claude/output-styles/` that is byte for byte its sync-dev source, a `.claude/scheduled_tasks.lock` whose process is gone (a dead session's lock), and the folders a fixed table lists as build or test output for that repo (for IronOrca `.tmp/vitest-zod-cache`, `.anti-slop-plugin`, `.cache/typecheck` and `out`); any other ignored file still keeps the worktree. Rule 6 no longer keeps a worktree for an unreadable process that is one of Orca's own helpers (its command under `/opt/Orca/` with a `--type=` argument) when its command line does not name the worktree. A save writes at most 200 files per package: files outside `.dev/` and `.superclaude/` always count first, and when they alone pass the limit the save is refused and a person passes `--skip`; of the rest, small summaries (`.md`, `.txt`, `.json`, `.yaml` and `.patch` under 1 MiB) are kept first, then shallower and smaller files, and what does not fit is not saved, is listed in the saved copy's manifest and is deleted at retire. Gate logs (`gate-*.log` and `gate-*.txt` under `.dev/issues/<number>/`) are never saved and are deleted at retire. A `<worktree>` is a path, a unique folder name or `REPO/FOLDER` (the repo folder's name and the worktree folder's name).
 
 `list`, `retire` and `prune` are dry runs unless you type `--apply`. Plain `archive` writes to the evidence repository without `--apply` and removes nothing; `archive --as` does not (it is a dry run without `--apply`); and `prune` without `--apply` writes only its local report files. `/sc:worktrees` is for a person, or for the coordinator after the person's yes in chat for that exact worktree (the Issue pipeline duties in `~/.claude/WORKER-CONTRACT.md` give the steps). It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it.
 
@@ -24,8 +26,8 @@ Explicit only: a person types `/sc:worktrees <verb>`, or the coordinator runs it
 
 ```text
 /sc:worktrees list
-/sc:worktrees archive <worktree> [--as <label> [--apply]] [--out <dir>]
-/sc:worktrees retire <worktree> [--as <label>] [--apply] [--out <dir>]
+/sc:worktrees archive <worktree> [--as <label> [--apply]] [--skip <path>] [--out <dir>]
+/sc:worktrees retire <worktree> [--as <label>] [--apply] [--skip <path>] [--out <dir>]
 /sc:worktrees prune [--apply] [--out <dir>]
 ```
 
@@ -39,6 +41,7 @@ Explicit only: a person types `/sc:worktrees <verb>`, or the coordinator runs it
 | `prune` | Apply the same decision to every worktree; with `--apply` it removes the removable ones, without it it writes the table to `<out>/prune-<UTC stamp>.md` and `.json` |
 | `--apply` | Actually remove (`retire` and `prune`). Pass it only when the person typed it, or, when the coordinator runs `retire`, only after the person's yes in chat for that exact worktree. Without it nothing is removed, closed or cleared |
 | `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
+| `--skip <path>` | `archive` and `retire` only, for a person only, like `--as`. Leaves this worktree-relative file or folder out of the save; it is listed in the saved copy's manifest and deleted at retire. Repeat it for more paths. A path that matches no file to save, or that lies inside a folder that is saved or left out whole, refuses the save |
 | `--out <dir>` | The folder for the table files and the per-repo lock files; never inside a worktree (default `~/.local/state/worktree-cleanup`) |
 
 ## STOP rules (checked before anything runs)
@@ -82,6 +85,7 @@ One table with a row per worktree (repo, folder, branch, in Orca, pull request,
 - Remove, move or clear anything without `--apply`
 - Let the coordinator run `archive` or `retire --apply` before the person's yes in chat for that exact worktree, or run `prune` for it
 - Let the coordinator or a worker pass `--as`; the coordinator route stays exactly `archive <worktree>` then `retire <worktree> --apply`
+- Let the coordinator or a worker pass `--skip`; like `--as`, it is for a person only
 - Run as a dispatched worker
 - Run outside an IronClaude checkout that has `scripts/worktree_cleanup.py`
 
diff --git a/tests/commands/test_worktrees_command.py b/tests/commands/test_worktrees_command.py
index 3b63ac9c1..bc808d514 100644
--- a/tests/commands/test_worktrees_command.py
+++ b/tests/commands/test_worktrees_command.py
@@ -12,7 +12,7 @@ COMMAND = ROOT / "src/superclaude/commands/worktrees.md"
 
 GUIDE = ROOT / "docs/user-guide/commands.md"
 SCRIPT = ROOT / "scripts/worktree_cleanup.py"
-OPTION_ROWS = ["list", "archive", "retire", "prune", "--apply", "--as", "--out"]
+OPTION_ROWS = ["list", "archive", "retire", "prune", "--apply", "--as", "--skip", "--out"]
 REASON_LABELS = [
     "oneoff",
     "abandoned",
@@ -30,6 +30,9 @@ PERSON_ONLY = (
     "Let the coordinator or a worker pass `--as`; the coordinator route stays exactly "
     "`archive <worktree>` then `retire <worktree> --apply`"
 )
+SKIP_PERSON_ONLY = (
+    "Let the coordinator or a worker pass `--skip`; like `--as`, it is for a person only"
+)
 # Derived from _rule1 to _rule8 of scripts/worktree_cleanup.py; used word for word in both files.
 RULES_UNDER_AS = (
     "Under `--as <label>` four rules change. "
@@ -38,7 +41,9 @@ RULES_UNDER_AS = (
     "closed without merging, `landed-pr<N>` needs it merged, and the other four labels "
     "need no pull request. "
     "Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. "
-    "Rule 5 no longer keeps changed tracked files. "
+    "Rule 5 no longer keeps changed tracked files or untracked files outside `.dev/`; "
+    "untracked files outside `.dev/` are saved under `--as`, with the token and "
+    "URL-password checks. "
     "For `retire --as` the other rules apply as written."
 )
 FORBIDDEN_OPTIONS = ["--force", "--yes", "--unattended"]
@@ -95,7 +100,7 @@ def test_frontmatter_fields():
     assert "personas" in fields
     assert (
         fields["argument-hint"]
-        == '"<list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--out <dir>]"'
+        == '"<list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--skip <path>] [--out <dir>]"'
     )
 
 
@@ -195,6 +200,7 @@ def test_the_shared_block_matches_the_script():
     assert '(wt.detached or not wt.branch) and i.reason != "detached"' in code
     assert "if i.local_commits is None:" in code
     assert "if s.changed_tracked and not i.reason:" in code
+    assert "if s.untracked_outside_dev and not i.reason:" in code
 
 
 def test_as_is_on_archive_and_retire_only_with_the_six_labels():
@@ -224,6 +230,17 @@ def test_as_is_person_only_and_the_coordinator_route_is_unchanged():
     assert "The reason is typed by a person" in _section("Options")
 
 
+def test_skip_is_person_only_like_as():
+    will_not = _section("Boundaries").split("**Will Not:**", 1)[1]
+    assert SKIP_PERSON_ONLY in will_not
+    assert "archive <worktree> [--as <label> [--apply]] [--skip <path>]" in _section(
+        "Usage"
+    )
+    guide = GUIDE.read_text(encoding="utf-8")
+    section = guide.split("### `/sc:worktrees`", 1)[1].split("\n### ", 1)[0]
+    assert "the coordinator or a worker never passes `--as` or `--skip`" in section
+
+
 def test_no_text_says_every_verb_is_a_dry_run():
     """archive saves to the evidence repo without --apply, so "every verb is a dry run" is false."""
     files = [

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index a42c5634d..44f588ddb 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -959,7 +959,7 @@ Rule 4 counts only an issue named by the pull request's closing reference, the b
 1. Saves the untracked and ignored `.dev/` files to the evidence repo, checks the saved copy against GitHub and prints `VERIFIED`.
 2. Closes the worktree's Orca terminals, only after every rule passed and the save was verified.
 3. Checks the worktree again; a change or a process still inside keeps it.
-4. Clears exactly the saved files, and nothing else.
+4. Clears exactly the saved files and the files left out of the save (paths named with `--skip`, files over the limit and the not-saved gate logs), and nothing else.
 5. Removes the worktree without force, removes its local branch with the safe form of the branch delete (a branch that git says is not fully merged, as after a squash merge, is reported as kept), and reads the result back.
 
 A failure at any step keeps the worktree and shows the cause.

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T16.AC4 at=docs/user-guide/commands.md:962 anchor="docs/user-guide/commands.md:962" chk=n,y,n,n family=stale-removal-step fix=reword step 4 of What a removal does so it clears the saved files and the dropped files (skipped, over the limit, gate logs) and nothing else covers="docs/user-guide/commands.md describes the same option, limit and rules as worktrees.md" first=start origin=inherited: step 4 still says Clears exactly the saved files, and nothing else, but the new text at lines 950 and 955 says skipped, over-limit and gate-log files are deleted at retire; the cap for inherited text is lifted because AC4 requires the guide to describe the same limit and rules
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
