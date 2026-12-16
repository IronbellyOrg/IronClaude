9a3516a0608a1ca76be519302d44b6bf2b9ba7d6
Review one task for spec compliance.

Task brief: ## Task 7: Update the engine tests for the tick module, the policies and the inventory

Depends on: Task 1, Task 3, Task 4

Files: `tests/engine/test_allowlist_asks.py`, `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_callsite_inventory.py`, `tests/engine/test_cli.py`, `tests/engine/test_import_boundaries.py`, `tests/engine/test_registry_modules.py`, `tests/engine/test_zero_invocation.py`.

Each file is changed to the new shapes: the send argv in `test_allowlist_asks.py`, `test_allowlist_isolation.py` and `test_zero_invocation.py` carries `--from ask-relay`; the control tests accept only the list and the removal and refuse an old create shape; `test_allowlist_asks.py` also pins the spec allowlists (`ASK_READ_ORCA` plus `ASK_SEND`; `ASK_READ_GIT` plus `ASK_ROOT_GIT`), that `ASK_ROOT_GIT` equals `WATCH_READ_GIT`, that the sender literal of `orca_send` equals `ASK_FROM`, and that a send with no `--from` or another sender name is refused; `test_callsite_inventory.py` lists `("asks/net.py", "retire_net", "runner", 1)` as the one control call site and `retire_net_command` as the runner reference, and its net-call test runs `retire_net` and `net_status` through the control policy; `test_cli.py` has `asks` as an engine-tick module with a state and health in `status` (JSON and text) and only `nope` as an unknown module for `tick --module`; `test_import_boundaries.py` lists `superclaude.cli.coord_watch.target` as an allowed import of the ask package with the reason; `test_registry_modules.py` pins the new spec (trigger `engine-tick`, cadence 300, timeout 45, needs `sweep`) and the tick budget of 235 s for the three modules.

Acceptance criteria:
- `uv run pytest tests/engine -q` passes.
- Removing `--from ask-relay` from `relay.orca_send`, adding an `automations create` call anywhere in `src/superclaude/cli/asks/`, or removing `needs` from the asks spec each makes at least one of these tests fail.
- The dependents that import these helpers (`tests/engine/callsites.py`, `tests/asks/test_sentinel_pins.py`) still collect.

AC ids (source order): T7.AC1, T7.AC2, T7.AC3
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
Start sha: 9a3516a0608a1ca76be519302d44b6bf2b9ba7d6
Diff against the start snapshot: 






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
