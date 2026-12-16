33304a9b37a1fb237f5ddf9603ab48846920a547
Review one task for spec compliance.

Task brief: ## Task 17: Write the interface document for the Coder script and the owner check

Depends on: Task 7, Task 8, Task 10, Task 15, Task 16

Create `docs/developer-guide/coordinator-standing-interface.md`, the text the coordinator posts on Coder issue 531 (issues 516 and 531 and 552 are sub-issues of issue 1399 and close together). Write it from the shipped verb, not from memory: the call line (arguments of `decide`, with the script calling the verb by its absolute install path because cron has no login PATH), the JSON output with reason codes, the other commands, the exit-code table with the script's reaction (a verb failure logs `FAIL`, sets `fail=1` and launches nothing; a missing verb, empty or invalid JSON or an unknown schema is also a verb failure), the answer-to-action table (on `create` the script re-fetches the terminal list into fresh files, calls `decide` again on them and only if it again answers `create` calls `begin-create` and only if that exits 0 launches, with the second `decide` coming before `begin-create`; a failed launch keeps the marker spent), where the call goes in the script (the branch check at the early return stays upstream with its exit 1; the `other` coordinator check stays upstream of the verb; the call for the missing-worktree launch path comes after the `other` check and before the missing-row block, `begin-create` immediately before `orca worktree create`; the session launch path keeps its comment, `created` shortcut and `other` check and calls the verb in place of the grace and launch block; the script's `case` has a default branch that launches nothing), and the eleven conformance fixtures the Coder test runs with a stub verb. Also state: the deploy order (install the verb on a workspace before the changed script runs, because a missing verb fails closed with no launch and exit 1; install `/sc:handoff` before the coordinator uses the restart rule); that resume is met only by Orca's own restore and that resume by id is a named follow-up (whether Coder 531 closes on the `wait` behaviour or stays open is for the coordinator to settle when it posts); the first-seen risk (an old coordinator tab restored late could be recorded as the standing session on a workspace with no record, with `record` as the correction); the follow-up that the script's title test is case-sensitive and does not match the live title `COORD-Ironclaude-2`, while the verb's identity check is case-insensitive; the owner check (the owner closes every extra Claude tab of the Coordinator worktree except the standing one, records the standing session with `record`, restarts; done when `decide` answers `keep` with that session, exactly one coordinator terminal is connected and `extras` is empty, no marker was written, the coordinator rebinds with `run-current` and `run-use` and the `owned` report lists every worktree of the project with those not under the Run named, each needed worktree has a new agent in the Run started with a handoff document, and for a needed worktree whose old agent is still running the coordinator first writes the handoff document from that agent's session log, then closes the old agent itself under the restart close clause, then starts the new agent, and the inactive worktrees have no new agent and are named in the run note); the reading of the owner's acceptance: every worktree is either under the Run or reported as left alone, and none is silently skipped; a needed worktree whose restart stops (log not found, document not written, several old agents live, an unsettled handoff recording the handle or with a missing or unknown claim handle, the close not confirmed, or a start that failed or whose reply was lost, which is reported once and never started again for an uncertain start) is reported to the person with the reason and has no new agent until that is settled; and the plan's choices that the owner's words leave open (no idle check before the close, with the log re-read and the document regenerated once if it grew; one old agent per worktree; a claim session left to H5; a late-restored old tab reported and never closed), which the coordinator confirms with the owner when it posts.

Covers: REQ-1399003, REQ-1399005

Acceptance criteria:
- `docs/developer-guide/coordinator-standing-interface.md` exists and quotes every argument, answer value, reason code and exit code that the code of Task 7 and Task 8 defines (a reviewer can compare the document with the output of `uv run superclaude coordinator-standing decide --help`).
- The document names Coder 516, 531 and 552 as the sub-issues, says that the edit of `coordinator-ensure` belongs to the Coder coordinator and is not part of this branch, and lists the eleven conformance fixtures with the second-`decide` fixture and the stub answering an unlisted value.
- The document states the owner's 24-hour alert bound, the spent marker after a failed launch, the restart rule with its handoff step, the order handoff document then close then start for a still-running old agent and the stop cases that report instead, and the case-sensitive title-test follow-up, and carries no instruction to stage `.claude/` files.
- The document contains no secret, token or credential and no absolute path other than the install path of the verb in the call line.

AC ids (source order): T17.AC1, T17.AC2, T17.AC3, T17.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 33304a9b37a1fb237f5ddf9603ab48846920a547
Diff against the start snapshot: diff --git a/docs/developer-guide/coordinator-standing-interface.md b/docs/developer-guide/coordinator-standing-interface.md
new file mode 100644
index 000000000..bea428944
--- /dev/null
+++ b/docs/developer-guide/coordinator-standing-interface.md
@@ -0,0 +1,174 @@
+# Coordinator standing session: interface for the Coder script (interface version 1)
+
+Issue 1399 (IronClaude) asks that a workspace restart resume the one standing coordinator session, never create a second one, and restart only the agents the coordinator needs. Coder issues 516, 531 and 552 are its sub-issues and close together with it. This page is the text the coordinator posts on Coder issue 531. It is written from the shipped verb `superclaude coordinator-standing` (`src/superclaude/cli/coord_standing/`), and the names `coordinator-standing` and the output schema `coordinator-standing/1` are provisional but frozen for interface version 1.
+
+The edit of the Coder script `coordinator-ensure` belongs to the Coder coordinator. It is not part of the IronClaude branch, and no IronClaude task edits the Coder repository.
+
+## What the verb does
+
+It answers one question for one project: which Claude session is the standing coordinator, and may the script create one? It reads files and writes only its own small state files. It never launches a session, never resumes a session by id, never closes a tab, and `decide` never reads `worker-list`.
+
+The state folder is `${HOME}/.aidev/coordinator-ensure` (option `--state-dir`). For each repo it holds:
+
+| File | Meaning |
+|---|---|
+| `standing-<repo>.record.json` | the standing record: session id, who recorded it, when |
+| `standing-<repo>.marker` | the creation marker, made with an exclusive create so exactly one caller wins; only a person removes it |
+| `standing-<repo>.state.json` | `waiting_since` and `last_alert`, read and written only by the alert step |
+
+## Call line
+
+The script calls the verb by its absolute install path, because cron has no login `PATH`. The path below is the usual one of a user install; the Coder script holds the real value:
+
+```bash
+/home/coder/.local/bin/superclaude coordinator-standing decide \
+  --repo "$REPO" --worktree-path "$COORD_PATH" --worktree-id "$COORD_WID" \
+  --terminals-json "$TERMINALS_JSON" --worktrees-json "$WORKTREES_JSON"
+```
+
+`$TERMINALS_JSON` and `$WORKTREES_JSON` are the reply files of `orca terminal list --json` and `orca worktree list --json`, fetched fresh into new files by the script. When the Coordinator worktree does not exist, the script passes `--worktree-missing` and no terminal list (`--worktree-path` may then be left out).
+
+### `decide` arguments
+
+| Argument | Meaning |
+|---|---|
+| `--repo` (required) | repo name, for example `IronClaude`; a name that is not a plain name is refused (exit 2) |
+| `--worktree-path` | path of the Coordinator worktree; required unless `--worktree-missing` is given |
+| `--worktree-id` | Orca id of the Coordinator worktree (the `worktreeId` of its terminal rows) |
+| `--worktree-missing` | the Coordinator worktree does not exist; no terminal list is read; cannot be combined with `--worktree-id` |
+| `--terminals-json` | reply file of `orca terminal list --json`; required unless `--worktree-missing` |
+| `--worktrees-json` | reply file of `orca worktree list --json`; finds the worktree id when `--worktree-id` is absent |
+| `--state-dir` | folder of the record, marker and state files (default `${HOME}/.aidev/coordinator-ensure`) |
+| `--tab-records-dir` | ccsession tab records (default `${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs`) |
+| `--projects-dir` | saved conversations (default `~/.claude/projects`) |
+
+Without `--worktree-missing` the call needs `--worktree-path`, `--terminals-json` and one of `--worktree-id` or `--worktrees-json`; otherwise it is a usage error (exit 2).
+
+### Output
+
+One JSON object on one line:
+
+```json
+{"schema": "coordinator-standing/1", "repo": "IronClaude", "answer": "keep", "session": "<id>", "extras": ["<handle>"], "candidates": [], "reason": "standing-connected", "alert": false}
+```
+
+- `answer` is one of `keep`, `wait`, `ambiguous`, `unknown`, `create`.
+- `session` is the standing session id for `keep`, else null. `extras` lists the handles of every other connected Claude terminal of the Coordinator worktree; the script closes none of them.
+- `candidates` (for `ambiguous`) lists `{"session_id", "last_activity", "label"}`, newest first.
+- `alert` is true when the answer has been `wait` or `ambiguous` for longer than the bound (below).
+
+### Reason codes (the closed set)
+
+| Reason | Answer | Meaning |
+|---|---|---|
+| `standing-connected` | `keep` | a connected terminal runs the recorded session |
+| `first-seen-recorded` | `keep` | no record yet; exactly one matched, identity-passing terminal is connected, and the record was written |
+| `record-no-terminal` | `wait` | a record exists and no coordinator terminal is connected yet |
+| `unmatched-terminals` | `wait` | a record exists and the connected terminals match no tab record |
+| `session-id-changed` | `wait` | a matched terminal runs another session id (for example after `/clear`) and none runs the recorded one |
+| `worktree-missing` | `wait` | a record exists and the Coordinator worktree is missing; a person decides |
+| `marker-spent` | `wait` | the creation marker is spent and no session has appeared (a failed launch lands here) |
+| `saved-evidence-blocks-create` | `ambiguous` | no record, nothing connected, no marker, but saved conversations or tab records exist for the Coordinator folder |
+| `identity-check-failed` | `ambiguous` | one matched terminal, no record, and its title is not `COORD-<Repo>` or `COORD-<Repo>-<digits>` (compared case-insensitively) |
+| `several-connected-terminals` | `ambiguous` | no record and two or more matched connected terminals |
+| `no-match-for-connected-terminal` | `unknown` | no record and a connected terminal has no tab record |
+| `unreadable-input` | `unknown` | an input could not be read or parsed (terminal list, tab records, record, a terminal row without a handle) |
+| `no-prior-session` | `create` | no record, nothing connected, no marker and no saved evidence |
+
+`several-connected-terminals` is the one code that the plan's list of twelve left out: two matched terminals and no record needed a code of their own.
+
+### Evaluation order
+
+Unreadable input gives `unknown` first and writes nothing. Then, with a coordinator terminal connected: a matched terminal that runs the record's session is `keep`; with a record and no such terminal the answer is `wait`; with no record, an unmatched connected terminal gives `unknown`, several matched ones `ambiguous`, one matched terminal that fails the identity check `ambiguous`, and one that passes `keep` (the first-seen record is written). Saved evidence never overrides a connected terminal. With no coordinator terminal connected: worktree missing with a record, a record, the spent marker, saved evidence, then `create`; the marker comes before saved evidence. The only file `decide` writes besides the alert state is the first-seen record.
+
+## Other commands
+
+| Command | Arguments | Effect |
+|---|---|---|
+| `begin-create` | `--repo` (required), `--state-dir` | writes the creation marker; exit 0 when this call wrote it, exit 4 when it already exists. Prints `{"schema", "repo", "marker": "written" or "already-spent"}`. Takes no lock |
+| `record` | `--repo` and `--session` (required), `--force`, `--worktree-path`, `--state-dir`, `--projects-dir` | a person names the standing session. Refuses (exit 2, naming `--force`) a session id that has no saved conversation for the Coordinator folder unless `--force` is given. Takes the script's lock |
+| `clear` | `--repo` (required), `--record`, `--marker`, `--state-dir` | removes only the record (`--record`), only the spent marker (`--marker`), or both when both are named; with neither it is a usage error and removes nothing. Takes the script's lock |
+| `owned` | `--repo` (required) | read-only report: the Run, `under_run` (worktrees of the project with a worker in the Run) and `not_under_run` (the rest). It attaches nothing, restarts nothing and never gates `decide`. Run unknown (none or several) is reported as `unknown`, never guessed |
+
+`record` and `clear` take the lock `${HOME}/.aidev/coordinator-ensure.lock`, the lock the cron and boot runs hold, with a short wait. `decide` and `begin-create` are called by the script while it already holds that lock, so they never take it.
+
+## Exit codes and the script's reaction
+
+| Code | Meaning | Script |
+|---|---|---|
+| 0 | an answer was printed (also `unknown`) | act on the answer, below |
+| 2 | usage error or refused argument | verb failure |
+| 3 | internal error, or the state folder is not writable (no answer is printed) | verb failure |
+| 4 | `begin-create` found the marker already spent | launch nothing |
+| 5 | `record` or `clear` found the lock busy ("busy, retry"); never seen by the script | none |
+
+A verb failure logs `FAIL`, sets `fail=1` and launches nothing. A missing verb, empty output, invalid JSON or an unknown schema string is also a verb failure.
+
+## Answer to action
+
+| Answer | Script action |
+|---|---|
+| `keep` | nothing to launch; log the session and the `extras` (it closes none of them) |
+| `wait` | launch nothing; log the reason; when `alert` is true log a visible alert line |
+| `ambiguous` | launch nothing; log the candidates; when `alert` is true log a visible alert line; a person records the standing session |
+| `unknown` | launch nothing; log the reason |
+| `create` | re-fetch the terminal and worktree lists into fresh files and call `decide` again on them; only if it answers `create` again, call `begin-create`; only if that exits 0, launch one session |
+
+The second `decide` comes before `begin-create`. A failed launch keeps the marker spent: the next `decide` answers `wait` with `marker-spent`, the script launches nothing again, and a person clears the marker with `clear --marker` after looking at the failure. The script never clears it.
+
+The 24-hour alert bound: `alert` turns true once the answer has been `wait` or `ambiguous` for longer than `COORD_WAIT_ALERT_SECS` (default 86400 seconds, 24 hours; an invalid value falls back to 86400), then at most once per 24 hours. It only raises a flag in the answer: nothing is launched or changed because of it. A `keep` or `create` answer clears the waiting time; an `unknown` neither sets nor clears it.
+
+## Where the call goes in the script
+
+- The branch check at the early return stays upstream, with its exit 1.
+- The `other` coordinator check (a coordinator that is not this one) stays upstream of the verb.
+- Missing-worktree launch path: the call comes after the `other` check and before the missing-row block, with `--worktree-missing`; `begin-create` comes immediately before `orca worktree create`.
+- Session launch path: it keeps its comment, its `created` shortcut and its `other` check, and calls the verb in place of the grace and launch block.
+- The script's `case` on the answer has a default branch that launches nothing.
+
+## Conformance fixtures (the Coder test runs them with a stub verb)
+
+1. `keep`: nothing launched, the log names the session and `extras`.
+2. `wait`: nothing launched; with `alert` true an alert line is logged.
+3. `ambiguous`: nothing launched, candidates logged.
+4. `unknown`: nothing launched.
+5. `create`, the second `decide` answers `create` again, `begin-create` exits 0: exactly one launch.
+6. `create`, then the second `decide` answers something else (for example `keep`): no `begin-create` and no launch.
+7. `create`, second `decide` `create`, `begin-create` exits 4: no launch.
+8. the verb is missing: `FAIL`, `fail=1`, no launch.
+9. the verb exits 3 (or 2): `FAIL`, no launch.
+10. the verb prints empty output, invalid JSON or an unknown schema string: `FAIL`, no launch.
+11. the stub answers an unlisted value (for example `launch`): the `case` default branch launches nothing.
+
+## Deploy order, resume and risks
+
+- Install the verb on a workspace before the changed script runs there: a missing verb fails closed with no launch and exit 1. Install `/sc:handoff` before the coordinator uses the restart rule.
+- Resume is met only by Orca's own restore of the tab. Resume by session id is a named follow-up, not part of this branch. Whether Coder 531 closes on the `wait` behaviour or stays open for that follow-up is for the coordinator to settle when it posts.
+- First-seen risk: on a workspace with no record, an old coordinator tab that Orca restores late could be recorded as the standing session. `record` is the correction.
+- Follow-up: the script's title test is case-sensitive and does not match the live title `COORD-Ironclaude-2`, while the verb's identity check is case-insensitive.
+- Nothing here stages, commits or pushes `.claude/` files: that folder is gitignored output of `make sync-dev`.
+
+## The restart rule of the coordinator
+
+After a restart the coordinator is the standing session that `decide` reports as `keep`; it never starts another coordinator, another Run or an automatic second session, and a session that finds itself among the `extras` reports to the person and does nothing else. After `run-current` and `run-use` it runs `owned`, records the result in its run note and reports the worktrees not under the Run.
+
+For each worktree under `not_under_run` it restarts an agent only when it must interface with it (an open claimed issue, an unmerged pull request, or work it supervises or relays for); an inactive worktree gets no agent and is named in the run note. It never attaches an existing agent or terminal to a Run. Every restart starts a new agent inside its Run with `worker-start`, and the brief names a handoff document written by the temporary `/sc:handoff` command from the prior agent's session log (one log; with several, the most relevant).
+
+For a worktree with a still-running old agent the order is fixed: the coordinator writes the handoff document from that agent's session log first, then closes the old agent itself under the restart close clause of its contract, then starts the new agent. It stops, closes nothing further, starts nothing for that worktree and reports to the person with the reason when: the log cannot be found, the document is not written, several old agents are live, an unsettled handoff records the handle or has a missing or unknown claim handle, or the close is not confirmed by a second read of the terminal list. A start that failed or whose reply was lost is reported once with the kept handoff document named, and is never started again for an uncertain start.
+
+## The ask-net job
+
+`install-net` now creates the `ironclaude-ask-net` job with `--reuse-session`, so later runs go to the job's own live session instead of a new session each run. Orca does not allow extra agent arguments together with `--reuse-session`, so the job no longer carries `--model sonnet` and uses the agent's default model. A job that still starts a fresh session per run is reported as `needs-migration`; `install-net --migrate`, after the owner's go in chat, replaces it (the new job is created and checked first, then the old one is removed by its id; a disabled job stays disabled).
+
+## Owner check and choices left open
+
+The owner closes every extra Claude tab of the Coordinator worktree except the standing one, records the standing session with `record`, and restarts. Done when:
+
+- `decide` answers `keep` with that session, exactly one coordinator terminal is connected and `extras` is empty, and no marker was written;
+- the coordinator rebinds with `run-current` and `run-use`, and the `owned` report lists every worktree of the project, with those not under the Run named;
+- each needed worktree has a new agent in the Run, started with a handoff document; for a needed worktree whose old agent is still running, the coordinator first wrote the handoff document from that agent's session log, then closed the old agent itself, then started the new one;
+- the inactive worktrees have no new agent and are named in the run note.
+
+Reading of the owner's acceptance: every worktree is either under the Run or reported as left alone, and none is silently skipped. A needed worktree whose restart stops (reasons above) is reported to the person with the reason and has no new agent until that is settled.
+
+Choices the owner's words leave open, which the coordinator confirms with the owner when it posts: no idle check before the close (the log is re-read and the document regenerated once if it grew); exactly one old agent per worktree (several: report and close nothing); a claim session is left to the handoff rule that retires it; a late-restored old tab is reported and never closed.

diff --git a/tests/cli/test_coordinator_standing_interface_doc.py b/tests/cli/test_coordinator_standing_interface_doc.py
new file mode 100644
index 000000000..3931363cf
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_interface_doc.py
@@ -0,0 +1,133 @@
+"""Task 17 of issue 1399: the interface document quotes what the shipped verb defines."""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+import click
+import pytest
+
+from superclaude.cli.coord_standing import commands, decide
+
+DOC = (
+    Path(__file__).resolve().parents[2]
+    / "docs/developer-guide/coordinator-standing-interface.md"
+)
+INSTALL_PATH = "/home/coder/.local/bin/superclaude"
+
+
+@pytest.fixture(scope="module")
+def doc() -> str:
+    return DOC.read_text(encoding="utf-8")
+
+
+def test_the_document_exists_and_names_the_sub_issues_and_the_script_owner(doc):
+    for number in ("516", "531", "552"):
+        assert number in doc
+    assert "belongs to the Coder coordinator" in doc
+    assert "not part of the IronClaude branch" in doc
+    assert "coordinator-standing/1" in doc
+
+
+def test_every_command_and_option_of_the_verb_is_quoted(doc):
+    group = commands.coordinator_standing_group
+    assert set(group.commands) == {"decide", "begin-create", "record", "clear", "owned"}
+    for name, command in group.commands.items():
+        assert f"`{name}`" in doc, name
+        for param in command.params:
+            if isinstance(param, click.Option):
+                for opt in param.opts:
+                    assert f"`{opt}`" in doc or f"`{opt} " in doc or f"{opt}`" in doc, (
+                        name,
+                        opt,
+                    )
+
+
+def test_every_answer_and_reason_code_is_quoted(doc):
+    for answer in decide.ANSWERS:
+        assert f"`{answer}`" in doc, answer
+    for reason in decide.REASONS:
+        assert f"`{reason}`" in doc, reason
+
+
+def test_every_exit_code_is_in_the_table(doc):
+    for code in (
+        0,
+        commands.EXIT_USAGE,
+        commands.EXIT_INTERNAL,
+        commands.EXIT_SPENT,
+        commands.EXIT_BUSY,
+    ):
+        assert re.search(rf"^\| {code} \|", doc, re.M), code
+
+
+def test_the_alert_bound_the_spent_marker_and_the_state_files_are_stated(doc):
+    for needle in (
+        "COORD_WAIT_ALERT_SECS",
+        "86400",
+        "24 hours",
+        "A failed launch keeps the marker spent",
+        "`clear --marker`",
+        "standing-<repo>.record.json",
+        "standing-<repo>.marker",
+        "standing-<repo>.state.json",
+        "${HOME}/.aidev/coordinator-ensure.lock",
+    ):
+        assert needle in doc, needle
+
+
+def test_the_create_flow_puts_the_second_decide_before_begin_create(doc):
+    assert "The second `decide` comes before `begin-create`" in doc
+    assert "only if it answers `create` again, call `begin-create`" in doc
+    assert "only if that exits 0, launch one session" in doc
+
+
+def test_the_eleven_conformance_fixtures_are_listed(doc):
+    section = doc.split("## Conformance fixtures", 1)[1].split("\n## ", 1)[0]
+    items = re.findall(r"^(\d+)\. ", section, re.M)
+    assert items == [str(i) for i in range(1, 12)]
+    assert (
+        "second `decide`" in section
+        and "then the second `decide` answers something else" in section
+    )
+    assert "unlisted value" in section and "default branch launches nothing" in section
+
+
+def test_the_restart_rule_order_and_stop_cases_are_stated(doc):
+    for needle in (
+        "writes the handoff document from that agent's session log first, then closes the old agent itself under the restart close clause",
+        "then starts the new agent",
+        "the log cannot be found",
+        "the document is not written",
+        "several old agents are live",
+        "an unsettled handoff records the handle or has a missing or unknown claim handle",
+        "the close is not confirmed by a second read of the terminal list",
+        "never started again for an uncertain start",
+        "never attaches an existing agent or terminal to a Run",
+        "`/sc:handoff`",
+    ):
+        assert needle in doc, needle
+
+
+def test_the_follow_ups_and_open_choices_are_stated(doc):
+    for needle in (
+        "the script's title test is case-sensitive",
+        "`COORD-Ironclaude-2`",
+        "Resume is met only by Orca's own restore",
+        "no idle check before the close",
+        "a late-restored old tab is reported and never closed",
+    ):
+        assert needle in doc, needle
+
+
+def test_the_document_has_no_other_absolute_path_no_secret_and_no_staging_instruction(
+    doc,
+):
+    assert INSTALL_PATH in doc
+    stripped = doc.replace(INSTALL_PATH, "")
+    assert not re.search(r"(?<![\w~$.{}-])/(home|usr|opt|tmp|etc|var|root)/", stripped)
+    assert not re.search(
+        r"(?i)(password|secret|api[_-]?key|bearer|ghp_|\bsk-[A-Za-z0-9])", doc
+    )
+    assert not re.search(r"git add[^\n]*\.claude", doc)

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
