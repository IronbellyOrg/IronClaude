486ab0b3fb9d16b7542ce3c3d8f5d825d454ec90
Review one task for spec compliance.

Task brief: ## Task 1: Write the X-006 section and the results table of the runbook

Create docs/developer-guide/sweep-engine-runbook.md. It starts with a results table with one row per owner gate (X-006, cron install, wake enabled, LC3, LC4, LC8), each row showing "not run". Then a section "X-006 live send check" holding: the owner's go line; the rule that the scratch Run is created by the owner-approved `orca orchestration run-create` with an objective that does not start with `COORD-` (so no coordinator ever binds it); a one-shot cron line that runs a wrapper writing the exit code, stdout and the list of environment variable names (never values) to a result file under the engine state folder, with a step to copy the crontab before and after and to remove the line after its first run; the exact send argv as a fenced block (`orca orchestration send --to run:<scratch> --type status --subject ... --body "[SWEEP-CHANGE] x006" --payload '{"source":"coord-watch","version":1}' --json`, without `--from`); a second send with a wrong `--from` to learn whether Orca accepts it silently; the pass rule (exit 0, JSON `ok` true, a message id, and a later `orca orchestration check` on the scratch Run shows the message with its first body line and the payload `source`); and the fail action, which names what it blocks (G3 and the wake send of Task 9). This task writes text only and runs nothing.

Acceptance criteria:
- T1.AC1: docs/developer-guide/sweep-engine-runbook.md exists with the results table (every row "not run"), and a section titled "X-006 live send check" holding the go line, the scratch Run rule (objective not starting with `COORD-`), the one-shot cron line, the exact argv block, the wrong-`--from` variant, the pass rule and the fail action.
- T1.AC2: No sentence says X-006 has been run; a search of the file for "passed" finds none.
- T1.AC3: The argv block uses only options listed by `orca orchestration send --help` (`--to`, `--type`, `--subject`, `--body`, `--payload`, `--json`, and `--from` only in the wrong-handle variant).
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
Start sha: 486ab0b3fb9d16b7542ce3c3d8f5d825d454ec90
Diff against the start snapshot: diff --git a/docs/developer-guide/sweep-engine-runbook.md b/docs/developer-guide/sweep-engine-runbook.md
new file mode 100644
index 000000000..236867a21
--- /dev/null
+++ b/docs/developer-guide/sweep-engine-runbook.md
@@ -0,0 +1,56 @@
+# Sweep Engine runbook (issue 1347)
+
+This runbook holds the live steps of the Sweep Engine stage 2 work, each written as text for a person to run after the owner's go. Nothing in this file has been run, and no agent runs any entry in it on its own: every entry needs the owner's typed go in chat. The code those entries start is described in [sweep-engine.md](sweep-engine.md).
+
+## Contents
+
+1. [Results table](#results-table)
+2. [X-006 live send check](#x-006-live-send-check)
+
+More sections (the cron cutover, the rollback and the persistence notes) are added below the X-006 section.
+
+## Results table
+
+One row per owner gate. After the owner's go and a real run, the agent that ran the entry writes the result into this table in its pull request. The owner never writes a file.
+
+| Gate | Entry | Result |
+|---|---|---|
+| X-006 | [X-006 live send check](#x-006-live-send-check) | not run |
+| Cron install (FU-4) | Cron cutover | not run |
+| Wake enabled (G3) | Cron cutover, stage two | not run |
+| LC3 | six quiet ticks give six equal fingerprints | not run |
+| LC4 | a coordinator handles one `[SWEEP-CHANGE]` wake | not run |
+| LC8 | the coordinator's in-chat recurring prompt is retired | not run |
+
+## X-006 live send check
+
+**What it answers.** Can a process that cron starts, outside any Orca session, send one `status` message to an Orca Run with `orca orchestration send`? The wake of the change watcher depends on the answer: without it the watcher module cannot send, and gate G3 (enable the wake) stays closed.
+
+**Owner's go line.** The owner types `go X-006` in chat. Without that line nothing below is run. The go covers: creating one scratch Run, installing one temporary cron line and removing it after its first run, and sending two messages to the scratch Run.
+
+**Scratch Run rule.** The check never sends to a coordinator's real Run. The owner approves one new scratch Run, created with `orca orchestration run-create --objective "X006 scratch send check" --json`. Its objective must not start with `COORD-`, so no coordinator ever binds it (the Run rule of the worker contract binds only Runs whose objective starts with `COORD-<RepoName>`). Note the Run id the command prints; it is `<scratch-run-id>` below.
+
+**Steps.**
+
+1. Copy the crontab before the change: `crontab -l > <absolute path of the engine state folder>/x006/crontab.before`.
+2. Write the wrapper `<absolute path of the engine state folder>/x006/x006-send.sh`. It takes the scratch Run id as its one argument, runs the exact send argv below with the absolute path of the Orca command, and writes three things to `<absolute path of the engine state folder>/x006/result.txt`: the exit code, the stdout of the send, and the names (never the values) of the environment variables the process had. It writes nothing else and prints no secret.
+3. Install one temporary cron line that runs the wrapper once, a few minutes ahead, for example `<minute> <hour> <day of month> <month> * <absolute path of x006-send.sh> <scratch-run-id>`. Cron has no `PATH`, so every path in the wrapper and in the line is absolute.
+4. After the line has fired once, remove it: restore the crontab with `crontab <absolute path of the engine state folder>/x006/crontab.before`, then copy the crontab again to `crontab.after` and compare the two files.
+5. Read the scratch Run's inbox without marking anything read: `orca orchestration check --run <scratch-run-id> --peek --json`.
+6. Send once more with a handle that does not exist, to learn whether Orca accepts an unknown sender silently or refuses it (variant below). Run this send from a terminal, not from cron.
+
+**Exact send argv.** This is the message the watcher will send, minus the real Run id and event text. It carries no `--from`.
+
+```x006-send
+orca orchestration send --to run:<scratch-run-id> --type status --subject "X006 send check" --body "[SWEEP-CHANGE] x006" --payload '{"source":"coord-watch","version":1}' --json
+```
+
+**Wrong-handle variant.** The same argv with one added option, used only in step 6.
+
+```x006-wrong-from
+orca orchestration send --to run:<scratch-run-id> --type status --subject "X006 send check" --body "[SWEEP-CHANGE] x006" --payload '{"source":"coord-watch","version":1}' --from x006-no-such-handle --json
+```
+
+**Pass rule.** All of these hold: the wrapper's exit code in `result.txt` is 0; the send printed JSON with `ok` true and a message id; and the `check --peek` of step 5 shows the message with the first body line `[SWEEP-CHANGE] x006` and a payload whose `source` is `coord-watch`. Record in the results table whether the wrong-handle send of step 6 was refused or accepted.
+
+**Fail action.** If the exit code is not 0, the JSON has no `ok` true, or the message is missing from the inbox, X-006 is not met. Record the exit code and the stdout line in the results table. A failure of X-006 keeps gate G3 closed (the wake is not enabled) and stops the wake send of the change watcher (Task 9 of the plan) from being switched on; the owner decides the next step, for example whether `--from` is needed in the send template. If the send only works with `--from`, the send template of the watcher changes in a new, reviewed change, not in this file.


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
