555d3db8f41f2f56e4e6680b7b0e802d6ee0ebd1
Review one task for spec compliance.

Task brief: ## Task 26: Record that the hook routes are unproven

Depends on: Task 25

Write `./artifacts/hook-routes-unproven.md`. It lists every route the hook relies on (`Stop` fields `last_assistant_message` and `stop_hook_active`; `SubagentStop`; `PreToolUse` input for `Write`, `Edit`, `Bash` and `AskUserQuestion`; passing an argument in a hook command string; what a refusal leaves in the transcript; whether any non-blocking channel back to the model exists at `Stop`) as unproven against the installed Claude Code, states that the probe could not run in this session because the launch guard blocks starting another session and touching hooks or settings, gives the probe procedure of design section 4 decision 9 (a disposable local session with a capture-only hook through a throwaway settings file that writes each event's input to a file, plus the Claude Code version) for the owner or a later session, and states that `enforce` must not be switched on before the probe. Do not run the probe and do not edit hooks or settings.

Acceptance criteria:
- The file lists every route above as unproven and names the reason the probe did not run, so no report counts an `unavailable` or absent hook route as a pass.
- No file under `~/.claude/` and no settings file was written by this task.

AC ids (source order):
T26.AC1: The file lists every route above as unproven and names the reason the probe did not run, so no report counts an `unavailable` or absent hook route as a pass.
T26.AC2: No file under `~/.claude/` and no settings file was written by this task.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 555d3db8f41f2f56e4e6680b7b0e802d6ee0ebd1
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/hook-routes-unproven.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/hook-routes-unproven.md
new file mode 100644
index 000000000..43e73e61c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/hook-routes-unproven.md
@@ -0,0 +1,36 @@
+# Hook routes: every route is unproven (Task 26)
+
+The ask format check, `src/superclaude/hooks/scripts/ask-format-check.sh`, ships in mode `warn`. None of the routes it relies on has been observed against the installed Claude Code, so each is listed here as **unproven**. An `unavailable` result, an absent hook event or a route that never fired is never counted as a pass in any report.
+
+## The routes and what the script assumes
+
+| # | Route | What the script assumes | Status |
+|---|---|---|---|
+| 1 | `Stop` input fields | The payload holds `last_assistant_message` (the text checked and the text the unmarked-ask heuristic reads) and `stop_hook_active` (a boolean that `enforce` uses to block at most once). | unproven |
+| 2 | `SubagentStop` | The event fires for a helper, with `last_assistant_message` and `agent_type` in the payload; the script only logs it. | unproven |
+| 3 | `PreToolUse` input for `Write` | `tool_input.file_path` and `tool_input.content` are present, with the whole file in `content`. | unproven |
+| 4 | `PreToolUse` input for `Edit` | `tool_input.file_path`, `old_string` and `new_string` are present. | unproven |
+| 5 | `PreToolUse` input for `Bash` | `tool_input.command` holds the full command text. | unproven |
+| 6 | `PreToolUse` input for `AskUserQuestion` | `tool_input` holds the `questions` list with its options. | unproven |
+| 7 | An argument in a hook command string | Claude Code runs `~/.claude/hooks/ask-format-check.sh pre-tool` (and `stop`, `subagent-stop`) with the argument passed to the script; without it the script falls back to `hook_event_name` in the payload. | unproven |
+| 8 | What a refusal leaves in the transcript | A `permissionDecision` of `deny` (or a `Stop` block) leaves a record that the sweep can match by the `ask-format:` prefix. | unproven |
+| 9 | A non-blocking channel back to the model at `Stop` | None is assumed: at `Stop` the script only logs in `log` and `warn`, because no such channel is proven. | unproven (the assumption is "none exists") |
+
+The output shapes of the script (`hookSpecificOutput` with `additionalContext` and `permissionDecision` on `PreToolUse`, and `decision` with `reason` at `Stop`) come from the research of the design, not from a run.
+
+## Why the probe did not run
+
+The probe needs a second Claude session and a hook registered through a throwaway settings file. This session was started by `/sc:issue --claim` at level `full --submit`, and its launch guard blocks starting another session and touching hooks or settings. This task wrote no file under `~/.claude/` and no settings file, and ran no probe.
+
+## Probe procedure (design section 4, decision 9), for the owner or a later session
+
+1. Start a disposable local Claude Code session outside this guarded session, in a scratch folder.
+2. Register a capture-only hook through a throwaway settings file (not the real one). The hook reads stdin and writes it unchanged to `.dev/issues/1298/probe/<event>-<tool>.json`, with no other effect, for these events: `Stop`, `SubagentStop`, and `PreToolUse` on `Write`, `Edit`, `Bash` and `AskUserQuestion`. Register one entry that passes an argument in its command string, to settle route 7.
+3. Record `claude --version`.
+4. In that session trigger each event once: a message that ends the turn, a helper that finishes, a `Write`, an `Edit`, a `Bash` command, and an `AskUserQuestion` call.
+5. Make one `Stop` hook refuse (exit with a block) and read the transcript to see what a refusal leaves (route 8), and look for any non-blocking way to reach the model at `Stop` (route 9).
+6. Compare each captured file with the fields in the table above and update each status here to `confirmed` or `differs` with the file name as the evidence.
+
+## Rule until the probe has run
+
+`enforce` must not be switched on before the probe. The script's default is `warn`; `enforce` is selected only by the owner, through `SUPERCLAUDE_ASK_CHECK=enforce` or the mode file `~/.claude/state/ask-check/mode`, and this work never writes that file. The pull request body states that every hook route is unproven and uses `Refs`, not `Fixes`, for issue 1298 until the probe has run and the owner has settled decisions D1 and D2.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task writes one file, `.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/hook-routes-unproven.md`, and changes no code, so no symbol and no dependent is affected. Its route list follows the task text: `Stop` fields `last_assistant_message` and `stop_hook_active` (row 1), `SubagentStop` (row 2), `PreToolUse` input for `Write`, `Edit`, `Bash` and `AskUserQuestion` (rows 3 to 6), an argument in a hook command string (row 7), what a refusal leaves in the transcript (row 8) and whether a non-blocking channel exists at `Stop` (row 9). The reasons and the probe procedure are copied in substance from `.dev/issues/1298/design-spec.md` line 304 (decision 9) and the hook header of `src/superclaude/hooks/scripts/ask-format-check.sh`. The task wrote no file under `~/.claude/` and no settings file, and ran no probe.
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
