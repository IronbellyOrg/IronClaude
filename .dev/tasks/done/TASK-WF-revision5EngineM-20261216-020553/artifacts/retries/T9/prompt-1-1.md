9444a65e1203049b8f26037a6dbae2b465937e5d
Review one task for spec compliance.

Task brief: ## Task 9: Rewrite the ask-net section of the interface document and its test

Depends on: Task 8

Files: `docs/developer-guide/coordinator-standing-interface.md` (the section "The ask-net job" and the sentence on the open model choice), `tests/cli/test_coordinator_standing_interface_doc.py` (its needles about `session_model` and `--reuse-session`).

The section says what the Coder script and a person need to know: the relay is the `asks` engine module on the tick, there is no ask-net session to find in the Coordinator worktree any more, a leftover tab titled `ironclaude-ask-net automation` is still listed in `extras` by `decide` and is closed by hand or by the restart rules, and `superclaude asks retire-net` removes a job that still exists (after the engine build that holds this branch is installed, as the order-of-removal rule of the Constraints says). The text about the model of a reused session is removed. The test needles are replaced by needles for the new wording; the fixtures in `tests/cli/test_coordinator_standing_decide_*.py` that use a terminal titled `ironclaude-ask-net automation` as an extra stay unchanged. The `--worktree-missing` row of the same document, which correctly says it "cannot be combined with `--worktree-id`", is not touched.

Acceptance criteria:
- `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py tests/cli/test_coordinator_standing_decide_connected.py tests/cli/test_coordinator_standing_decide_match.py -q` passes.
- The document names `retire-net` and the tick, and no longer contains `session_model`, `--reuse-session` or the string "cannot be combined with --reuse-session"; the row for `--worktree-missing` with its "cannot be combined with `--worktree-id`" is still there.

AC ids (source order): T9.AC1, T9.AC2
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
Start sha: 9444a65e1203049b8f26037a6dbae2b465937e5d
Diff against the start snapshot: --- a/docs/developer-guide/coordinator-standing-interface.md
+++ b/docs/developer-guide/coordinator-standing-interface.md
@@ -158,9 +158,11 @@
 
 An old tab that Orca reopens after the new agent already started is handled the same way (the owner's order, "Close it too"): at a later wake the coordinator's re-count finds a second live agent in a restarted worktree; when the run note ties it to the old agent's session id (the tab record of its terminal names that session), the coordinator saves its session log into a new handoff document first, at a new path beside the first one, then closes the tab with the same checks and the same confirmation by a second terminal-list read, and keeps the one new agent. It starts no agent and sends nothing into the new agent's terminal. A second agent that the run note does not tie to the old session is reported and nothing is closed.
 
-## The ask-net job
+## The ask relay
 
-`install-net` now creates the `ironclaude-ask-net` job with `--reuse-session`, so later runs go to the job's own live session instead of a new session each run. The owner wants that session off sonnet, on a tier-3 or tier-4 model (or haiku). Orca's own CLI spec says extra agent arguments, the only per-automation model option, "cannot be combined with --reuse-session", and `automations create` has no model flag and no environment option, so the job carries no model: its session runs on the agent's default model, not on a tier-3, tier-4 or haiku model. This is never silent: every created, described or migrated `install-net` result carries a `session_model` line that says so. A job that still starts a fresh session per run is reported as `needs-migration`; `install-net --migrate`, after the owner's go in chat, replaces it (the new job is created and checked first, then the old one is removed by its id; a disabled job stays disabled).
+The ask relay is the `asks` module of the Sweep Engine tick (`superclaude engine tick`). It starts no Claude session and uses no model, so the question of which model a relay session runs on does not arise. It is due every 5 minutes with the sweep (it needs the sweep module of the same tick), reads that tick's scan, and sends each unrelayed ask once with `--from ask-relay`. The old Orca automation `ironclaude-ask-net` is no longer created by any command.
+
+`superclaude asks net-status` prints one JSON object with `engine_module` (`asks`), `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed`, and `problem` only when the list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 10 minutes old or less. A missing old job is the normal state, not a lapse. When an old job is listed, `superclaude asks retire-net` removes it (safe to run again; `--dry-run` only lists it), but only after the engine build that holds the `asks` module is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay. The tick itself is started by the host cron line, which no `superclaude` command installs.
 
 ## Owner check and choices left open
 
@@ -173,4 +175,4 @@
 
 Reading of the owner's acceptance: every worktree is either under the Run or reported as left alone, and none is silently skipped. A needed worktree whose restart stops (reasons above) is reported to the person with the reason and has no new agent until that is settled.
 
-Choices the owner's words leave open, which the coordinator confirms with the owner when it posts: no idle check before the close (the log is re-read and the document regenerated once if it grew); exactly one old agent per worktree (several: report and close nothing); a claim session is left to the handoff rule that retires it. The owner has settled the late-restored old tab ("Close it too"): it is closed after its session log is saved into a handoff document, as described above. The model of the ask-net session is not settled by the owner's answer, because Orca offers no way to set one for a reused session: the owner chooses between leaving it on the agent's default model, a host-wide default (Orca's default Arguments for Claude, or the ccsession default tier), a fresh session per run with `--model`, or a model-free job.
+Choices the owner's words leave open, which the coordinator confirms with the owner when it posts: no idle check before the close (the log is re-read and the document regenerated once if it grew); exactly one old agent per worktree (several: report and close nothing); a claim session is left to the handoff rule that retires it. The owner has settled the late-restored old tab ("Close it too"): it is closed after its session log is saved into a handoff document, as described above. The question of the ask relay's model is closed: the relay is a model-free engine tick module (see "The ask relay").

--- a/tests/cli/test_coordinator_standing_interface_doc.py
+++ b/tests/cli/test_coordinator_standing_interface_doc.py
@@ -121,13 +121,33 @@
         "keeps the one new agent",
         "It starts no agent and sends nothing into the new agent's terminal",
         "A second agent that the run note does not tie to the old session is reported and nothing is closed",
-        "`session_model`",
-        "cannot be combined with --reuse-session",
-        "not on a tier-3, tier-4 or haiku model",
+        "The question of the ask relay's model is closed",
     ):
         assert needle in doc, needle
 
 
+def test_the_ask_relay_section_names_the_tick_module_and_the_removal_command(doc):
+    for needle in (
+        "## The ask relay",
+        "the `asks` module of the Sweep Engine tick",
+        "`--from ask-relay`",
+        "`superclaude asks retire-net`",
+        "A missing old job is the normal state, not a lapse.",
+        "shows `asks` with trigger `engine-tick` and a recent complete scan",
+    ):
+        assert needle in doc, needle
+    for gone in (
+        "session_model",
+        "--reuse-session",
+        "cannot be combined with --reuse-session",
+        "install-net",
+        "needs-migration",
+    ):
+        assert gone not in doc, gone
+    # the unrelated worktree-missing row is untouched
+    assert "cannot be combined with `--worktree-id`" in doc
+
+
 def test_the_document_has_no_other_absolute_path_no_secret_and_no_staging_instruction(
     doc,
 ):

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
