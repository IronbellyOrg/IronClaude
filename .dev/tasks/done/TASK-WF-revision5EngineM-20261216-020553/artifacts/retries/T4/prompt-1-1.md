bd0af20e9a5e80563d7a18a31650d23f8162567b
Review one task for spec compliance.

Task brief: ## Task 4: Update the lifecycle fake, the job reader and the paid-run harness

Depends on: Task 2

Files: `tests/lifecycle/fake_orca.py`, `tests/lifecycle/jobs.py`, `tests/lifecycle/test_jobs.py`, `tests/paid/harness.py`, `tests/paid/test_harness.py` (the docstring at the create-argv test), `tests/paid/test_terminal_asks_real.py` (the docstring that names `install-net`).

The fake Orca's send template ends `--body <text> --from ask-relay --json`. `jobs.job_from_net_source` returns the two manual relay commands (`superclaude asks relay --check` and `--send`) when `net.py` holds no `PRECHECK` constant, and still reads the constants of an older tree. `harness.py` defines `LEGACY_NET_CREATE` (the last shipped create argv with placeholders for name, workspace, precheck and prompt) and `Suite.install_real_net` builds its argv from it instead of from `net.create_args`; the docstrings that name `install-net` or `net.create_args` say the automation is retired and the case C5 keeps its own copy. This task comes before the asks and engine test tasks because `tests/asks/test_sentinel_pins.py` and `tests/engine/test_callsite_inventory.py` import from `tests/paid/harness.py`.

Acceptance criteria:
- `uv run pytest tests/lifecycle tests/paid -q` passes (paid tests run without spend: they use fakes).
- `tests/lifecycle/test_jobs.py` has a test that the current tree returns the two manual commands and a test that an older tree's `PRECHECK` and `PROMPT` constants are still read.
- `tests/paid/harness.py` defines `LEGACY_NET_CREATE` and does not import `net.create_args`; the starred argv of `install_real_net` is still the only spread `orca.call` of that file.

AC ids (source order): T4.AC1, T4.AC2, T4.AC3
Global constraints: ## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
Start sha: bd0af20e9a5e80563d7a18a31650d23f8162567b
Diff against the start snapshot: 



--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -341,7 +341,8 @@
 def test_the_create_argv_the_harness_sends_matches_the_enumerated_one(
     tmp_path, monkeypatch
 ):
-    """``harness_orca_argvs`` lists the starred create call from ``net.create_args``; the argv
+    """``harness_orca_argvs`` lists the starred create call built from the harness's own
+    ``LEGACY_NET_CREATE`` (the product retired the automation, issue 1399); the argv
     ``install_real_net`` really sends must equal it once the four test-only words are masked."""
     from tests.asks.test_sentinel_pins import create_argv_shape
 

--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -570,10 +570,11 @@
 def test_c5_real_automation_with_coordinator_busy(suite):
     """C5: real automation (this suite's scratch worktree only), coordinator busy mid-turn.
 
-    Owner go in chat, 2026-12-03: "rerun all including c5". The automation is the
-    `install-net` job with a unique throwaway name; the harness relays nothing while it runs, and
-    the job is removed at the end whatever the outcome. The asking worker has no Dispatch (the
-    Dispatch path is case C4).
+    Owner go in chat, 2026-12-03: "rerun all including c5". The automation is the retired ask-net
+    job (the harness's own `LEGACY_NET_CREATE`; the product no longer creates it, issue 1399) with a
+    unique throwaway name; it checks that the two relay commands work when an Orca automation runs
+    them. The harness relays nothing while it runs, and the job is removed at the end whatever the
+    outcome. The asking worker has no Dispatch (the Dispatch path is case C4).
     """
     with case(suite, "C5") as notes:
         flag = suite.work / "c5-busy-release"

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
