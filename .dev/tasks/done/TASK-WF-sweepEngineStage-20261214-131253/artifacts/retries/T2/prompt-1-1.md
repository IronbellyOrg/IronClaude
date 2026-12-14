9ede1d11f36c1a103c99738a197e89af51bb3dda
Review one task for spec compliance.

Task brief: ## Task 2: Add the cron cutover, rollback and persistence sections to the runbook

Depends on: Task 1

In docs/developer-guide/sweep-engine-runbook.md add the section "Cron cutover (FU-4)". It holds: the preconditions (the installed `superclaude` answers `superclaude engine --help`; `superclaude sweep ledger` has run, because an identity-less tick takes the Run ledger); how to find each absolute path (`command -v superclaude`, the Orca shim path used by the existing managed lines); stage one, the line from docs/developer-guide/sweep-engine.md with `--module sweep` added; the crontab copy before and after; the verification (`crontab -l` shows the line, `superclaude engine tick` prints one JSON object, `superclaude engine status` reports the sweep healthy after two ticks and a last complete scan under 600 seconds); stage two, the same line without `--module` (this is G3); the rollback (remove the line, restore the copy, delete nothing else); the persistence section stating that the host crontab is managed and rewritten on every boot, recording the owner's route B (a hand install for testing, repeated after each boot, then after validation the Coder template change tracked as IronbellyOrg/Coder#634) and what that means (G2); and the retire step for the in-chat prompt (G5, LC8) and LC9 (the line survives a workspace restart). It also holds a "state recovery" entry that keeps a quarantine copy of an invalid `watch.json` (made by renaming it to `watch.json.invalid-<UTC time>` in the same folder, the old bytes kept; F2), needs the owner's go, and is not run by this plan (B2). After the quarantine copy it says a new epoch follows and one capped full-state `bootstrap` event is sent, never a silent re-seed (P6). Create tests/engine/test_runbook.py with a test that the options the runbook gives to `engine tick` (`--root`, `--module`) exist on the command in src/superclaude/cli/engine/cli.py. This task writes text and one test; it installs nothing.

Acceptance criteria:
- T2.AC1: The runbook holds the sections above, and the stage-one line contains `--module sweep` and the stage-two line does not.
- T2.AC2: `uv run pytest tests/engine/test_runbook.py -q` passes, and fails when `--module` is removed from the command (shown by a monkeypatched copy in the test).
- T2.AC3: The runbook's "state recovery" entry says that after the quarantine copy a new epoch and one capped full-state `bootstrap` event follow, never a silent re-seed (P6).
- T2.AC4: The persistence section records route B for testing, then Coder#634 after validation, and says this plan installs nothing (G2).
Global constraints: Design answers (decided here so each task can stand alone; the owner can overrule any of them at plan review):

- DA-1 Hand-off between modules. `ModuleSpec` (src/superclaude/cli/engine/contract.py) gains `needs: tuple[str, ...] = ()`. `ModuleContext` gains `upstream: Mapping[str, ModuleOutput]`, empty by default. The worker (`main` and `run_attempt` in src/superclaude/cli/engine/worker.py) runs the due modules in registry order and gives a module the `ModuleOutput` of each module it needs, only when that module ended `success` or `degraded`. A module with `needs` is due exactly in a tick where every need was due and ran; its own cadence is not used. `--module NAME` runs NAME and its needs. A payload stays in worker memory and is never written to `state.json`.
- DA-2 Sweep payload. `SweepModule.output` (src/superclaude/cli/sweep/module.py) adds the parsed sweep JSON of this tick's scan to its `ModuleOutput.payload` under the key `sweep`, whether or not a report pair was published (N1), next to the existing `report_path` and `stderr_lines`. On a quiet tick `payload["sweep"]["report_path"]` is the path of the newest pair that exists, the same path `latest.json` is rewritten with (P7).
- DA-3 Quiet tick rule (FU-2). It applies only on the engine tick path (`SweepModule.output`); `superclaude sweep run` and `superclaude asks relay` keep publishing a report pair on every run. A tick is quiet when the fingerprint of the fields in `QUIET_FINGERPRINT_FIELDS` (the `WATCH_CONSUMED_FIELDS` list minus `observed_at` (Task 4 and the Task 5 stability test may shorten it; N5), which changes on every tick) equals the fingerprint stored with the last published pair and that pair is under 30 minutes old. On a quiet tick no `.md` or `.json` pair is written, `latest.json` is still rewritten in place with the `report_path` of the newest pair that exists, and `_trim_history` never removes the newest pair.
- DA-4 The watcher module. Name `coord_watch`, package src/superclaude/cli/coord_watch/, `SPEC.trigger` `engine-tick`, `cadence_s` 300, `timeout_s` 60 (F1), `needs=("sweep",)`, an allowlist of exactly one Orca template (the send) and no git template, registered third in `MODULES` of src/superclaude/cli/engine/registry.py. The tick budget stays inside the engine rule: 100 + 60 + 30 = 190 seconds, below 240 (F1).
- DA-5 Target Run. The watcher sends to the one Run in the sweep payload `scope.runs`. No Run or several Runs: no send, outcome `degraded` with the reason token `run_mismatch`. There is no `set-run` and no `bind` verb.
- DA-6 State and health. The watcher keeps its own data in `watch.json` inside `ctx.state_dir`, written with `write_atomic` from src/superclaude/cli/engine/state.py while the tick lock is held. Its health is the engine's own record: reason tokens `send_refused`, `send_uncertain`, `run_mismatch`, `input_unusable`, `state_invalid`, `watch_degraded`, shown by `superclaude engine status`. There is no `coord-watch` command.
- DA-7 The send. One template: `orchestration send --to run:<id> --type status --subject <text> --body <text> --payload <json> --json`, checked by a `Policy` named `WATCH_SEND` before any process starts. `--from` is added only if X-006 shows Orca needs it. The event id is the first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq and changes; the first body line is `[SWEEP-CHANGE] <event id>`; the payload carries `source` set to `coord-watch`, `version` set to 1, and the fields of design-spec.md section 8.4: `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible` (P4).
- DA-8 Contract Edits (merged-requirements.md section 8). Edits 1, 2, 3, 4, 6 and 9 are made as written, with `superclaude engine status` in place of `superclaude coord-watch status`. Edit 8 is made with the job named as the `coord_watch` module of `superclaude engine tick` and the host sentence "It runs from one owner-approved crontab line." Edit 7 (`set-run`) is not made, because DA-5 removes the verb; one sentence says the watcher takes the Run from the sweep report. Edit 5 is not made (see G7). Edits 2 and 8 name the ask safety net as publisher of the sweep report; both phrases are reworded to say the sweep module of the engine publishes the report that the `coord_watch` module reads in process (P5).
- DA-9 First observation. When `watch.json` is missing, the first usable observation keeps every row in the baseline silently and sends one capped `bootstrap` change holding the outstanding decisions only (rows with `waiting_kind` not null and rule not `terminal_ask`), or nothing when there are none (N3); an invalid file is not a first observation (B2). A missing `watch.json` takes that first-seed rule only when no `watch.json.invalid-*` file sits next to it (N3); when one does, the module starts a new epoch and sends one capped full-state `bootstrap` change (design-spec.md section 7.1 kind `bootstrap`) and nothing else is replayed (F2). When the bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` in the same folder (the bytes are kept), so a later loss of `watch.json` takes the first-seed rule and does not bootstrap again; until then the sibling stays (N1). The first-seed and recovery bootstraps are built and sent only from a complete observation (the `complete` result of Task 7, positive proof of design-spec.md section 6.3); on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). "Capped" means at most 20 lines plus "and N more" (design-spec.md section 8.4) (N4).

Owner gates. None of these is a task; this plan and `/sc:implement` never perform them. Each needs the owner's typed go in chat, and a result is recorded in the runbook table of Task 1, never in a file the owner has to write.

- G1 X-006 live send check: one real `status` message sent by a process that cron starts, outside any Orca session, to a scratch Run. It needs an owner-approved scratch Run and a temporary cron line.
- G2 Host readiness and cron install (FU-4). Preconditions observed on 2026-12-14: the installed `superclaude` on the host has no `engine` command, and the host crontab is managed and rewritten on every boot, so a hand-installed line is lost at the next boot. The owner chose route B at this gate (2026-12-14): "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So for testing the line and a `superclaude` that has `engine` are put on the host by hand, repeated after each boot; after validation the Coder template change carries them, tracked as IronbellyOrg/Coder#634 (G2). The first line is installed with `--module sweep`, so only the sweep runs.
- G3 Enable the wake: remove `--module sweep` from the installed line, only after G1 passed and `superclaude engine status` is healthy; then record live checks LC3 (six quiet ticks, six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]`).
- G4 Cutover order. The contract text says no session schedules the sweep pass, so the pull request merge, the refresh of the installed `superclaude`, G2 and G3 are one owner-run sequence; the pull request is not merged outside it.
- G5 Retire the coordinator's in-chat recurring prompt (live check LC8): done by the coordinator in its own session, outside this repository.
- G6 Push, pull request and issue writes: only the coordinator, through `/sc:pr-submit --monitor 3`, after the owner agrees.
- G7 Edit 5 (the 3 and 45 minute waits) stays held until live check LC7 passes and the owner confirms open decision OD-2.

Non-goals: the items listed under "Not in this plan" in ./source.md. No task edits anything under `.claude/`; the synced copies are produced by `make sync-dev`.
Start sha: 9ede1d11f36c1a103c99738a197e89af51bb3dda
Diff against the start snapshot: diff --git a/docs/developer-guide/sweep-engine-runbook.md b/docs/developer-guide/sweep-engine-runbook.md
index 236867a21..a14ade618 100644
--- a/docs/developer-guide/sweep-engine-runbook.md
+++ b/docs/developer-guide/sweep-engine-runbook.md
@@ -6,8 +6,11 @@ This runbook holds the live steps of the Sweep Engine stage 2 work, each written
 
 1. [Results table](#results-table)
 2. [X-006 live send check](#x-006-live-send-check)
-
-More sections (the cron cutover, the rollback and the persistence notes) are added below the X-006 section.
+3. [Cron cutover (FU-4)](#cron-cutover-fu-4)
+4. [Rollback](#rollback)
+5. [Persistence of the cron line](#persistence-of-the-cron-line)
+6. [Retire the in-chat prompt (LC8) and LC9](#retire-the-in-chat-prompt-lc8-and-lc9)
+7. [State recovery](#state-recovery)
 
 ## Results table
 
@@ -54,3 +57,50 @@ orca orchestration send --to run:<scratch-run-id> --type status --subject "X006
 **Pass rule.** All of these hold: the wrapper's exit code in `result.txt` is 0; the send printed JSON with `ok` true and a message id; and the `check --peek` of step 5 shows the message with the first body line `[SWEEP-CHANGE] x006` and a payload whose `source` is `coord-watch`. Record in the results table whether the wrong-handle send of step 6 was refused or accepted.
 
 **Fail action.** If the exit code is not 0, the JSON has no `ok` true, or the message is missing from the inbox, X-006 is not met. Record the exit code and the stdout line in the results table. A failure of X-006 keeps gate G3 closed (the wake is not enabled) and stops the wake send of the change watcher (Task 9 of the plan) from being switched on; the owner decides the next step, for example whether `--from` is needed in the send template. If the send only works with `--from`, the send template of the watcher changes in a new, reviewed change, not in this file.
+
+## Cron cutover (FU-4)
+
+Documented here, not installed. Stage one installs the engine's cron line so the tick runs the sweep module only (no model, no wake). Stage two removes the `--module sweep` limit so the change watcher runs too (gate G3). Each stage needs its own owner go in chat: `go cron` for stage one, `go wake` for stage two.
+
+**Preconditions.**
+
+- The installed `superclaude` answers `superclaude engine --help`. On 2026-12-14 the installed `superclaude` on the host had no `engine` command, so it must first be replaced by a build that has it (see [Persistence of the cron line](#persistence-of-the-cron-line)).
+- `superclaude sweep ledger` has run, because a tick that has no Orca identity (cron has none) takes the Run ledger. Run it once by hand before the first tick.
+- Find each absolute path first: `command -v superclaude`, the Orca command (the Orca shim path the existing managed crontab lines use), the checkout root, and a log file path. Cron has no `PATH`, so every path in the line is absolute.
+
+**Stage one line.** It is the line of [sweep-engine.md](sweep-engine.md) with `--module sweep` added:
+
+```cron-stage-one
+* * * * * ORCA_CLI_COMMAND=<absolute path of the Orca CLI> <absolute path of superclaude> engine tick --module sweep --root <absolute path of the checkout> >> <absolute path of a log file> 2>&1
+```
+
+**Steps for stage one.**
+
+1. Copy the crontab: `crontab -l > <absolute path of the engine state folder>/cutover/crontab.before`.
+2. Add the stage one line and nothing else.
+3. Copy the crontab again to `crontab.after` and compare it with `crontab.before`: only the new line differs.
+4. Verify after two minutes: `crontab -l` shows the line; one hand run of the same command prints one JSON object with a `status` of `ran`, `nothing_due` or `skipped_overlap`; after two ticks `superclaude engine status --root <absolute path of the checkout>` reports the `sweep` module healthy, which means its last complete scan is under 600 seconds old. The `coord_watch` row is expected to be unhealthy with no record while stage one runs.
+
+**Stage two line.** The same line without `--module`:
+
+```cron-stage-two
+* * * * * ORCA_CLI_COMMAND=<absolute path of the Orca CLI> <absolute path of superclaude> engine tick --root <absolute path of the checkout> >> <absolute path of a log file> 2>&1
+```
+
+Stage two starts only when X-006 is met (results table) and `engine status` shows the `sweep` module healthy. Replace the stage one line with the stage two line, then record live checks LC3 (six quiet ticks give six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]` wake) in the results table. The first tick after the change may send one capped `bootstrap` wake that lists the outstanding decisions, because the first seed of the watcher sends those once.
+
+## Rollback
+
+Remove the engine line (stage one or two) and restore the copy: `crontab <absolute path of the engine state folder>/cutover/crontab.before`. Delete nothing else: the engine state folder stays in place, because it holds the stamps that `engine status` reads and the watcher's `watch.json`. After a rollback the coordinator's own five-minute pass of the worker contract (WC-16) is the live rule again.
+
+## Persistence of the cron line
+
+The host crontab is marked "managed: rewritten on every boot", so a line added by hand is lost at the next boot. The owner chose route B at gate G2 on 2026-12-14: "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So, while testing, the cron line and a `superclaude` that has the `engine` command are put on the host by hand and put back after each boot. After the testing is validated, the Coder template change carries both, and it is tracked as IronbellyOrg/Coder#634. This plan installs nothing: it only writes this text.
+
+## Retire the in-chat prompt (LC8) and LC9
+
+LC8 is a coordinator step, done in the coordinator's own session after stage two, LC3 and LC4 are recorded: the coordinator stops its recurring in-chat prompt for the five-minute pass, confirms by a re-read of its own scheduled tasks that none is left, and notes the result in the results table. LC9 is checked at the next workspace restart: `crontab -l` shows whether the engine line is still there. Under route B it will not be, which is the reason the line is put back by hand until Coder#634 is done.
+
+## State recovery
+
+When `superclaude engine status` shows the `coord_watch` module `degraded` with the reason `state_invalid`, its `watch.json` is unreadable, not an object or of an unknown version, and the module keeps it unchanged and sends nothing. Recovery needs the owner's go (`go recover`) and is not run by the plan. It keeps a quarantine copy: rename `watch.json` to `watch.json.invalid-<UTC time>` in the same folder (the old bytes are kept). After the quarantine copy a new epoch follows and the next complete tick sends one capped full-state `bootstrap` event (at most 20 lines plus "and N more"), never a silent re-seed. When that event is accepted, the module renames the sibling to `watch.json.recovered-<UTC time>`.
diff --git a/tests/engine/test_runbook.py b/tests/engine/test_runbook.py
new file mode 100644
index 000000000..f6276725c
--- /dev/null
+++ b/tests/engine/test_runbook.py
@@ -0,0 +1,73 @@
+"""The sweep engine runbook (issue 1347, Task 2) gives only options that ``engine tick`` really has.
+
+The runbook is text for a person; this test ties the cron lines it quotes to the command in
+``engine/cli.py`` so a renamed or removed option fails here, not at the live cutover.
+"""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+from superclaude.cli.engine import registry
+from superclaude.cli.engine.cli import tick_command
+
+RUNBOOK = (
+    Path(__file__).resolve().parents[2] / "docs/developer-guide/sweep-engine-runbook.md"
+)
+
+
+def fenced_block(text: str, info: str) -> str:
+    """The body of the one fenced block whose info string is ``info``."""
+    found = re.findall(rf"^```{re.escape(info)}\n(.*?)^```$", text, re.S | re.M)
+    assert len(found) == 1, f"expected one {info!r} block, found {len(found)}"
+    return found[0].strip()
+
+
+def tick_options(line: str) -> list[str]:
+    """The ``--option`` tokens that follow ``engine tick`` in one cron line."""
+    after = line.split("engine tick", 1)[1]
+    return re.findall(r"(?<!\S)(--[a-z][a-z-]*)", after.split(">>", 1)[0])
+
+
+def command_options(command) -> set[str]:
+    return {
+        opt for param in command.params for opt in param.opts if opt.startswith("--")
+    }
+
+
+def unknown_options(line: str, available: set[str]) -> set[str]:
+    return set(tick_options(line)) - available
+
+
+def test_the_runbook_lines_use_only_options_engine_tick_has():
+    text = RUNBOOK.read_text(encoding="utf-8")
+    available = command_options(tick_command)
+    for info in ("cron-stage-one", "cron-stage-two"):
+        assert unknown_options(fenced_block(text, info), available) == set(), info
+
+
+def test_stage_one_limits_the_tick_to_the_sweep_module_and_stage_two_does_not():
+    text = RUNBOOK.read_text(encoding="utf-8")
+    one = fenced_block(text, "cron-stage-one")
+    two = fenced_block(text, "cron-stage-two")
+    assert "--module sweep" in one
+    assert "--module" not in two
+    assert "--root" in tick_options(one) and "--root" in tick_options(two)
+
+
+def test_the_module_named_in_stage_one_is_a_registered_tick_module():
+    one = fenced_block(RUNBOOK.read_text(encoding="utf-8"), "cron-stage-one")
+    name = re.search(r"--module (\S+)", one).group(1)
+    ticking = {
+        spec.name for spec in registry.modules() if spec.trigger == "engine-tick"
+    }
+    assert name in ticking
+
+
+def test_the_check_fails_when_the_module_option_is_removed_from_the_command():
+    text = RUNBOOK.read_text(encoding="utf-8")
+    without_module = command_options(tick_command) - {"--module"}
+    assert unknown_options(fenced_block(text, "cron-stage-one"), without_module) == {
+        "--module"
+    }


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependent outside the diff was listed.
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
