51b14ebbd8f314c6bc6b7d18a85030e132fc98ab
Review one task for spec compliance.

Task brief: 
## Task 6: Add the workspace section and Coder handoff to the runbook

Depends on: Task 5

Edit `docs/developer-guide/sweep-engine-runbook.md` (the cron blocks `cron-stage-one` and `cron-stage-two` are at lines 76-90) and `tests/engine/test_runbook.py`. Add a section "Workspace cron line" after the stage-two block with one new fenced block `cron-workspace` holding the cron line `engine tick --module sweep --workspace <absolute path of the workspace folder>` in the shape of the stage-one line (M13: `--module sweep` stays; lifting it is the owner's `go wake`, which this plan does not give), and the handoff text for the separate Coder pull request:
- The template writes the `--module sweep --workspace ${HOME}/workspaces` line (M13: the stage-one limit is kept), guarded by `[ -d ${HOME}/workspaces ]`, only when `superclaude engine tick --help` lists `--workspace`; otherwise it writes today's `--root ${HOME}/.aidev/engine-root` line unchanged and keeps the `mkdir -p` of the engine-root folder for that line. It drops that `mkdir` only when it writes the new line. Its own test uses a stub `superclaude` with and without `--workspace` in its help (source test A9).
- Rollout order: this repository ships and is installed first; the template follows. Rollback: revert the template change; the old `--root` line still works and the old engine-root state and reports stay where they are.
- The exclude file `~/.aidev/engine-exclude` (one absolute path per line) and the three non-project folders found today: `/home/coder/workspaces/orchestrator-sandbox`, `/home/coder/workspaces/rehearsal-release-testing-20261216` and `/home/coder/workspaces/run-evidence`.
- Open items for the owner: the `.dev/sweeps/` write into foreign repositories and parallel scans, both not built, and the unmeasured scan time with 25 or more worktrees.

Acceptance criteria (ids Ti.ACk in source order):
T6.AC1: Start state: none, launch path unchanged: docs/developer-guide/sweep-engine-runbook.md:89
T6.AC2: `tests/engine/test_runbook.py` gains a test that the `cron-workspace` block uses only options `engine tick` has (it is read with the existing `fenced_block` and `unknown_options` helpers) and that the section text names the `--help` capability check, the old-line fallback with its `mkdir`, the rollout order and the rollback; the existing runbook tests still pass.
T6.AC3: The runbook section contains no instruction to edit any file outside this repository and states that the Coder change is a separate pull request.
Global constraints: 
## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.
Start sha: 51b14ebbd8f314c6bc6b7d18a85030e132fc98ab
Diff against the start snapshot: 
diff --git a/docs/developer-guide/sweep-engine-runbook.md b/docs/developer-guide/sweep-engine-runbook.md
index b93b83177..3f92d9b97 100644
--- a/docs/developer-guide/sweep-engine-runbook.md
+++ b/docs/developer-guide/sweep-engine-runbook.md
@@ -7,10 +7,11 @@ This runbook holds the live steps of the Sweep Engine stage 2 work, each written
 1. [Results table](#results-table)
 2. [X-006 live send check](#x-006-live-send-check)
 3. [Cron cutover (FU-4)](#cron-cutover-fu-4)
-4. [Rollback](#rollback)
-5. [Persistence of the cron line](#persistence-of-the-cron-line)
-6. [Retire the in-chat prompt (LC8) and LC9](#retire-the-in-chat-prompt-lc8-and-lc9)
-7. [State recovery](#state-recovery)
+4. [Workspace cron line](#workspace-cron-line)
+5. [Rollback](#rollback)
+6. [Persistence of the cron line](#persistence-of-the-cron-line)
+7. [Retire the in-chat prompt (LC8) and LC9](#retire-the-in-chat-prompt-lc8-and-lc9)
+8. [State recovery](#state-recovery)
 
 ## Results table
 
@@ -94,6 +95,25 @@ Stage one was installed on 2026-12-14 and stage two on 2026-12-15 (results table
 
 Stage two starts only when X-006 is met (results table), the check above shows exactly one coordinator Run, and `engine status` shows the `sweep` module healthy. Replace the stage one line with the stage two line, then record live checks LC3 (six quiet ticks give six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]` wake) in the results table. The first tick after the change may send one capped `bootstrap` wake that lists the outstanding decisions, because the first seed of the watcher sends those once.
 
+## Workspace cron line
+
+Issue 1561. The cron line above scans one folder, `--root`. The Coder template points it at `${HOME}/.aidev/engine-root`, an empty folder that is not a git checkout, so the sweep sees no project at all while it reports `success`. `engine tick --workspace <folder>` fixes that: one tick scans every ready checkout directly under the folder, one after the other, the least recently scanned first, each with its own state folder, tick lock and `.dev/sweeps` reports. A checkout is ready when its `.git` is a real folder and its `HEAD` resolves, so a clone that is still being written waits for the next tick. A folder that holds no ready checkout prints `no_project` and writes nothing. A tick that starts a project uses the 210 seconds that remain of the 240-second tick (30 seconds go to overhead); a project that would get less than 20 seconds of that time is `deferred` to the next tick. The tick also reads the repositories Orca lists (`orca repo list --json`) when Orca answers, and it works without Orca.
+
+**Workspace line.** It has the shape of the stage-one line, with `--workspace` in place of `--root`. `--module sweep` stays: lifting it is the owner's `go wake` for stage two, which this change does not give.
+
+```cron-workspace
+* * * * * ORCA_CLI_COMMAND=<absolute path of the Orca CLI> <absolute path of superclaude> engine tick --module sweep --workspace <absolute path of the workspace folder> >> <absolute path of a log file> 2>&1
+```
+
+**Exclude file.** The engine skips every folder named in `~/.aidev/engine-exclude`, one absolute path per line; a file that exists but cannot be read stops the tick with `exclude_unreadable` (exit 1), so nothing is scanned by mistake. The file belongs to the host, not to this repository, and this runbook neither creates nor edits it. The three folders under `/home/coder/workspaces` found today that are not projects, and so belong in that file, are `/home/coder/workspaces/orchestrator-sandbox`, `/home/coder/workspaces/rehearsal-release-testing-20261216` and `/home/coder/workspaces/run-evidence`.
+
+**Coder handoff (a separate pull request in the Coder repository).** This repository makes no change there. The template change that carries the line is its own pull request, with this content:
+
+- The template writes the `--module sweep --workspace ${HOME}/workspaces` line, guarded by `[ -d ${HOME}/workspaces ]`, only when `superclaude engine tick --help` lists `--workspace`. When the help does not list it, the template writes today's `--root ${HOME}/.aidev/engine-root` line unchanged and keeps the `mkdir -p` of the engine-root folder for that line. It drops that `mkdir -p` only when it writes the new line. Its own test uses a stub `superclaude` whose help lists `--workspace` and one whose help does not.
+- Rollout order: this repository ships and is installed first, and the template follows. Rollback: revert the template change; the old `--root` line still works, and the old engine-root state and reports stay where they are.
+
+**Open items for the owner.** Neither is built: a scan writes `.dev/sweeps/` into every checkout it scans, foreign repositories included, and projects are scanned one after the other, not in parallel. The scan time with 25 or more worktrees is not measured.
+
 ## Rollback
 
 Remove the engine line (stage one or two) and restore the copy: `crontab <absolute path of the engine state folder>/cutover/crontab.before`. Delete nothing else: the engine state folder stays in place, because it holds the stamps that `engine status` reads and the watcher's `watch.json`. After a rollback the coordinator's own five-minute pass of the worker contract (WC-16) is the live rule again.
diff --git a/tests/engine/test_runbook.py b/tests/engine/test_runbook.py
index fd9578d18..2418f9b3d 100644
--- a/tests/engine/test_runbook.py
+++ b/tests/engine/test_runbook.py
@@ -75,6 +75,49 @@ def test_the_module_named_in_stage_one_is_a_registered_tick_module():
     assert name in ticking
 
 
+def workspace_section(text: str) -> str:
+    """The text of the ``## Workspace cron line`` section, up to the next ``## `` heading."""
+    found = re.search(r"^## Workspace cron line\n(.*?)(?=^## )", text, re.S | re.M)
+    assert found, "no 'Workspace cron line' section"
+    return found.group(1)
+
+
+def test_the_workspace_line_uses_only_options_engine_tick_has_and_keeps_the_sweep_limit():
+    text = RUNBOOK.read_text(encoding="utf-8")
+    line = fenced_block(text, "cron-workspace")
+    assert unknown_options(line, command_options(tick_command)) == set()
+    assert "--workspace" in tick_options(line) and "--root" not in tick_options(line)
+    assert (
+        "--module sweep" in line
+    )  # the stage-one limit stays until the owner's go wake
+
+
+def test_the_workspace_section_names_the_capability_check_the_fallback_and_the_rollout():
+    section = workspace_section(RUNBOOK.read_text(encoding="utf-8"))
+    assert "superclaude engine tick --help" in section  # the check the template makes
+    assert (
+        "--root ${HOME}/.aidev/engine-root" in section
+    )  # the old line stays the fallback
+    assert "`mkdir -p`" in section and "drops that `mkdir -p` only when" in section
+    assert (
+        "Rollout order" in section and "Rollback: revert the template change" in section
+    )
+    assert "separate pull request" in section
+    for folder in (
+        "orchestrator-sandbox",
+        "rehearsal-release-testing-20261216",
+        "run-evidence",
+    ):
+        assert folder in section
+    assert "~/.aidev/engine-exclude" in section
+
+
+def test_the_workspace_section_asks_for_no_edit_outside_this_repository():
+    section = workspace_section(RUNBOOK.read_text(encoding="utf-8"))
+    assert "this runbook neither creates nor edits it" in section
+    assert "makes no change there" in section
+
+
 RUN_ID = "run_0123456789ab"
 
 

Codegraph context
index_state: fresh
access: mcp
checked_at: 2026-12-20T20:21:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1561
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1561
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed behaviour not in the diff (Grep floor): the runbook is read by tests/engine/test_runbook.py only (Grep of tests, Makefile and the pre-commit file); its fenced blocks cron-stage-one and cron-stage-two are unchanged and their tests pass. The section describes the behaviour of src/superclaude/cli/engine/cli.py (--workspace, --module), src/superclaude/cli/engine/workspace.py (210 s, 20 s, deferred) and src/superclaude/cli/engine/discover.py (ready checkout, exclude file, orca repo list), all delivered by Tasks 2 to 5.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
