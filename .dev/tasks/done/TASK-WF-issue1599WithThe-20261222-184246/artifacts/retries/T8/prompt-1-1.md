2ff6aff7a0fab9eac0aa2c0102b287e7901486fb
Review one task for spec compliance.

Task brief:
## Task 8: Register the gate and list it for the installer

Depends on: Task 7

Edit `src/superclaude/hooks/hooks.json`: insert one `PreToolUse` registration `{"matcher": "Bash", "hooks": [{"type": "command", "command": "~/.claude/hooks/block-detached-background.sh", "timeout": 3}]}` directly after the `require-orca-worktree-agent.sh` registration, so the `launch-level-guard.sh` registration stays second to last and `launch-job-identity.sh` stays last. Edit `src/superclaude/cli/install_hooks.py`: add `"block-detached-background.sh"` to `_FRESHNESS_SCRIPTS` after `require-orca-worktree-agent.sh`, with a comment in the style of its neighbours (PreToolUse(Bash) gate, exit 2, fails open). Do not add the script to `plugins/superclaude/hooks/` (the plugin copy is a hand-kept partial copy and the newer `ask-format-check.sh` is not in it either). Then, only when the plan approval the executor received names `tests/cli/test_install_hooks.py` as an allowed exception, add the name `"block-detached-background.sh"` to the script-name list of the installer fixture in that file (the list that ends with `"ask-format-check.sh"`): this one line is outside the allowed test folders and is needed because `_copy_scripts` in `src/superclaude/cli/install_hooks.py` reports a failed copy for a listed script that has no source file. When the approval does not name it, make no edit to that file, stop after the two edits above and end the message with a `DECISION NEEDED:` line that names `tests/cli/test_install_hooks.py`, the one line and the reason. Run `make sync-dev` so `.claude/hooks/` gets the copy (never staged).

Acceptance criteria:
- T8.AC1: `src/superclaude/hooks/hooks.json` parses as JSON, holds exactly one registration whose command is `~/.claude/hooks/block-detached-background.sh`, with matcher `Bash` and timeout 3, on `PreToolUse` only.
- T8.AC2: `_FRESHNESS_SCRIPTS.count("block-detached-background.sh") == 1`, and every script file under `src/superclaude/hooks/scripts/` is in the list (the check that `make verify-sync` runs under `=== Installer Registration ===` passes).
- T8.AC3: With the exception approved: `tests/cli/test_install_hooks.py` passes with the extra fixture name and is the only file outside the allowed list that changed; without it: that file is unchanged and the stop message above is the executor's last output of the task.
- T8.AC4: `plugins/superclaude/hooks/hooks.json` is unchanged.
- T8.AC5: Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:342

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: 2ff6aff7a0fab9eac0aa2c0102b287e7901486fb
Diff against the start snapshot:
diff --git a/src/superclaude/hooks/hooks.json b/src/superclaude/hooks/hooks.json
index e14494f79..4dd00e4f4 100644
--- a/src/superclaude/hooks/hooks.json
+++ b/src/superclaude/hooks/hooks.json
@@ -112,6 +112,16 @@
           }
         ]
       },
+      {
+        "matcher": "Bash",
+        "hooks": [
+          {
+            "type": "command",
+            "command": "~/.claude/hooks/block-detached-background.sh",
+            "timeout": 3
+          }
+        ]
+      },
       {
         "matcher": "^(Bash|AskUserQuestion|Write|Edit)$",
         "hooks": [
diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index 921660941..aa56f8495 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -78,6 +78,9 @@ _FRESHNESS_SCRIPTS = [
     # PreToolUse(Bash) gate: blocks `orca worktree create` without `--agent` with
     # exit 2 and the exact form to use; fails open (exit 0) on anything it cannot judge.
     "require-orca-worktree-agent.sh",
+    # PreToolUse(Bash) gate (issue #1599): blocks a run_in_background call that puts its job
+    # behind a lone `&`, with exit 2; fails open (exit 0) on anything it cannot judge.
+    "block-detached-background.sh",
     # PreToolUse Bash identity adapter; ordinary sessions stay unmodified.
     "launch-job-identity.sh",
     # UserPromptSubmit + PreToolUse launch-level guard (L1); ordinary sessions
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 904ba467f..023b1695d 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -101,6 +101,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "codegraph-session-start.sh",
         "block-bare-python.sh",
         "require-orca-worktree-agent.sh",
+        "block-detached-background.sh",
         "launch-job-identity.sh",
         "launch-level-guard.sh",
         "launch-level-pre-push.sh",
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): _FRESHNESS_SCRIPTS is read by _copy_scripts in src/superclaude/cli/install_hooks.py (a listed script with no source file is a reported failed copy, which is why the installer fixture in tests/cli/test_install_hooks.py gets one line); make verify-sync under "Installer Registration" was run after make sync-dev and printed "_FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js" and "All components in sync". The two pins of the Bash command set (tests/hooks/test_launch_level_guard_registration.py and tests/hooks/test_freshness_subagent_start_policy.py) are Task 10. Measured: the entry is on PreToolUse only, matcher Bash, timeout 3, exactly one; the Bash entries in file order are block-bare-python, require-orca-worktree-agent, block-detached-background, then launch-job-identity (last); the plugin tree has no diff. Approval for the one-line installer fixture edit (tests/cli/test_install_hooks.py) came in the coordinator's /sc:implement message, quoting the owner: 'it can be a little broader as that allow list might need some exceptions as work progresses'. tests/cli/test_install_hooks.py and tests/hooks/test_ask_format_check_registration.py: 63 passed, 1 failed; the failure is test_the_script_is_a_file_with_mode_755 of the ask-format-check script, whose worktree file mode is 700 while git tracks 100755 (not touched by this task; unrelated-red).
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
