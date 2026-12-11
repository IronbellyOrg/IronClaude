---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueBodyRev1-20261211-190711
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Dormant block path for the worker Stop hook (issue 1305, follow-up to issue 950), revision 1

Source: ./source.md
Goal: `src/superclaude/hooks/scripts/worker-stop-guard.sh` can block a worker that stops while its Orca dispatch is still open, but only when the mode is `enforce`; the default stays `log`, where it prints nothing and logs a `would_block` field, so a 24-hour log trial shows what blocking would have done before the owner or a named maintainer flips the mode.

## Constraints

- Owner ruling A, 2026-12-11 (typed by the owner in the coordinator's chat at 19:10Z, relayed to this worker): the S6 handoff `stat` rule is dropped. S6 is the case of a context-exhausted worker that the coordinator told to write its handoff file and stop. The hook has no way to find that file: the worker-list row has no report folder, and WC-15 of the worker contract has a worker write a handoff file after every `Command:` line, so a recent handoff file does not mean S6. A worker the coordinator told to write its handoff and stop may therefore be blocked once or twice (the cap of 2 per dispatch still holds), then it stops. The worker contract and the coordinator steps do not change. The source's pick-up line "the S6 handoff is detected by `stat` of the dispatch's handoff file" is superseded by this ruling; this plan builds no such rule and the allow rules are exactly: `stop_hook_active`, `agent_id`, mode `off`, no terminal handle, a row that is not open, and the cap of 2.
- Owner addition, 2026-12-11 (comment on issue 1305 at 19:12Z): the block message also carries a fixed answer for low-risk steps. The hook reads Orca rows only, reads no question and judges nothing: the answer is part of the fixed reason text printed with a block. The text says "yes, carry on" only for this fixed list: writing or updating the worker's own report, notes or result files inside its worktree, as its instructions already say; and read-only checks (reading files, `git status`, `git log`, running tests). For anything else it says to use `ask` and wait; it names commits, pushes, deletes, installs, writes outside the worktree and anything sent to an outside service as examples of what needs `ask`. The guard never answers a Claude Code permission prompt and never approves a merge. It works only once `enforce` is on (after the 24-hour trial, D2) and the cap of 2 blocks per dispatch holds. A wider risk check belongs to issue 1140 and may replace the fixed list later.
- Before the first edit, bring the branch up to date with `origin/integration` by a merge or fast-forward (never a rebase over published commits, never a force push). On 2026-12-11 it was 3 commits behind and none of them touches the hook, its tests or the three documents of Task 5.
- The hook keeps one identity source: the read-only `orca orchestration worker-list` call it makes today. No transcript reading, no new Orca verb, no Orca message sent by the hook. The script text, its header comment and the block reason must contain no `orca orchestration <word>` other than `worker-list`, so the existing test that limits the script text to that verb keeps passing unchanged.
- Anything uncertain allows: an Orca error, a timeout, a missing tool, a malformed payload, a failed reservation. The hook still exits 0 on every path.
- A settled worker and a fenced worker both read as a non-open row (`completed` or `failed` in the probe notes of the source), so the existing `row_not_open` outcome allows them; no second Orca call is added. That a Stop can never reach a still-open row of a fenced worker is UNVERIFIED in the source; Task 5 states it as an assumption.
- The hook cannot see a pending `ask`, because that lives only in the transcript; the cap of 2 blocks per dispatch is the bound for that case and for the S6 case above. It also cannot know whether Orca sets a dispatch to `completed` at `worker_done` or only at the coordinator's acknowledgement (UNVERIFIED in the source; the 2026-12-08 probe saw `completed` after `worker_done`); if it is the acknowledgement, a worker that already sent `worker_done` could be blocked, up to the cap, and the reason text tells it to answer with one line and stop.
- The hook identifies a worker by its terminal handle alone. A headless `claude` child that a worker starts can inherit `ORCA_TERMINAL_HANDLE` (`src/superclaude/cli/pipeline/process.py` lines 178 to 180 remove only `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT`) and, in `enforce`, spend the worker's cap. That the Stop hook fires in such a child, and that its payload carries no `agent_id`, are inferred, not shown. Task 5 names the limit and Task 6's trial rule checks for it.
- Not in scope: setting `enforce`, creating a mode file, installing or copying anything under `~/.claude`, the StopFailure retry hook, the `cap_reached` row writer for the sweep, and any edit of `src/superclaude/core/WORKER-CONTRACT.md` (its rows S13 and WC-14 already assume a hook that spends 2 blocks).
- The pull request is opened afterwards by the implementing session with `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base `integration`; it is not a plan task and the author does not merge it.
- Edit only `src/superclaude/`, `tests/`, `docs/` and `.dev/issues/`; the `.claude/` mirror comes from `make sync-dev` and is never staged.

## Phase 1: Dormant block path in the hook

## Task 1: Log a would_block field and bump the script to version 3

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh`. Change the version line `# worker-stop-guard-version: 2` (line 10) to `3`. Rewrite the header comment (lines 2 to 9) so it no longer says the hook never blocks, and keep it to those 8 lines so the version line stays within the first 10 lines of the file, where `tests/hooks/test_worker_stop_guard.py::test_script_is_executable_with_version_line_and_passes_bash_n` looks for it: the hook prints nothing and never blocks in `off` and `log`, and only `enforce` can print one block object (Task 2 adds that). After `wsg_resolve_identity` runs, set a variable `WSG_WOULD_BLOCK` to `true` when `WSG_IDENT` is `yes` and to `null` otherwise. Add `would_block: $wb` to the `jq -nc` row builder in section 6 (pass it with `--argjson wb`). The `decision` literal stays `"allow"` in this task, and the `jq_missing` printf row is unchanged because it carries no identity.

Update `tests/hooks/test_worker_stop_guard.py`: the version assertion expects `# worker-stop-guard-version: 3` and the `FIELDS` set gains `would_block`. In `tests/hooks/test_worker_stop_guard_identity.py` add tests that an open dispatch row logs `would_block` true while a closed row, a handle with no row and an Orca error log it as null, using the existing `_one` helper and the `OPEN`, `DONE` and `NOBODY` handles.

Acceptance criteria:
- `# worker-stop-guard-version: 3` is on line 10 of the script, the header is still lines 2 to 9, and `bash -n` passes on it.
- In `log` mode with an open dispatch row, the log row has `would_block` true, `decision` `allow`, `blocks` null, and stdout is empty.
- With a closed row, no row, an Orca failure or a missing `orca`, the row has `would_block` null.
- `uv run pytest tests/hooks/test_worker_stop_guard.py tests/hooks/test_worker_stop_guard_identity.py -q` passes, including the unchanged test that the script names only the `worker-list` verb.

## Task 2: Print one block object in enforce mode, at most twice per dispatch

Depends on: Task 1

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh`. Before the log row is built, decide: when `WSG_MODE` is `enforce` and `WSG_IDENT` is `yes`, reserve a block. First make the folders: refuse to use `$WSG_STATE_DIR` or `$WSG_STATE_DIR/blocks` when either is a symlink (as `wsg_append` does), then `mkdir -p "$WSG_STATE_DIR/blocks"` (the script's `umask 077` gives mode 0700); a failure there is `reserve_failed`. Then try slot 1, then slot 2: a plain `mkdir "$WSG_STATE_DIR/blocks/<dispatch_id>.<n>"` (the dispatch id is already checked against `^ctx_[0-9a-f]{12}$`, so it is safe in a path). When `mkdir` fails, the slot counts as taken if the path exists (`[ -e ]` or `[ -L ]`: a regular file, a directory or a symlink), and the next slot is tried; `mkdir` fails the same way for a file and a directory and the script discards stderr, so existence is the only test. A successful `mkdir` of slot `<n>` is the reservation: decision `block`, `blocks` equal to `<n>`, reason `ok`. When both slots are taken the decision stays `allow`, `would_block` becomes false, `blocks` is 2 and `reason_code` is `cap_reached`. When `mkdir` fails and the path does not exist afterwards, the decision stays `allow` with `reason_code` `reserve_failed` and `would_block` false. Use only `mkdir`, `stat`, `cat`, `rm`, `jq`, `timeout`, `head` and bash builtins, because the test harness `PATH` holds only those plus a fake `orca`. Log mode and `off` never create the `blocks` folder.

After `wsg_append`, when the decision is `block`, print one line to stdout: a JSON object with exactly the keys `decision` (value `block`) and `reason`, never `continue`, built by `jq -nc` from a fixed reason string with no variable text. The reason says, in plain words and in this order: the Orca task is still open and nothing was reported; if you stopped to ask whether you may take a low-risk step your instructions already allow, the answer is yes, carry on, for exactly these steps (writing or updating your own report, notes or result files inside your worktree, as your instructions already say; and read-only checks: reading files, `git status`, `git log`, running tests); for anything else, such as commits, pushes, deletes, installs, writes outside your worktree or anything sent to an outside service, use `ask` and wait for the coordinator's answer; run the next `Command:` line, or send `worker_done` when you are finished; if `worker_done` was already sent, answer with one line and stop; and resume a timed-out ask with the ask command's `--resume` option and the message id you were given. The text never tells the worker to approve a Claude Code permission prompt or a merge. It must not contain the text `orca orchestration` at all. Keep the text as one constant so the test of this task can pin it. The row is logged before the print; the script still ends with `exit 0`.

Tests go in `tests/hooks/test_worker_stop_guard_identity.py`, which has the fake `orca`, `timeout` and `head`. Split its `_run` helper: a new `_run_raw(...)` does what `_run` does but returns the completed process (so a test can read stdout) together with the log rows and calls, and `_run` stays as a thin wrapper that calls `_run_raw`, asserts exit status 0 and empty stdout, and returns the same 3-tuple as today, so the many existing callers do not change. Replace only `test_enforce_mode_still_prints_nothing_and_allows` with tests that call `_run_raw`: enforce plus an open row prints one object whose `decision` is `block` and whose `reason` is non-empty, and logs `decision` `block`, `blocks` 1, `would_block` true; and a test that pins the reason text: it contains the fixed low-risk "yes" wording for the two listed step kinds, the `ask` instruction for everything else with the examples (commits, pushes, deletes, installs, writes outside the worktree, anything sent to an outside service), and the `worker_done` and `--resume` sentences, and it contains no text that tells the worker to approve a permission prompt or a merge. Leave `test_enforce_mode_never_blocks` and the `_run` helper in `tests/hooks/test_worker_stop_guard.py` alone: that test runs with no `orca` on its `PATH`, so identity is unknown and it passes unchanged as the no-`orca` allow case (Task 1 edits only the version assertion and `FIELDS` in that file).

Acceptance criteria:
- With `SUPERCLAUDE_WORKER_STOP_GUARD=enforce` and an open row, in a fresh home, stdout is exactly one JSON line with keys `decision` and `reason` only, exit status 0, and `~/.claude/state/worker-stop/blocks/<dispatch_id>.1` exists in the test home (the folders were made by the script).
- The test of this task that pins the reason text passes: the text carries the fixed low-risk "yes" wording for the two listed step kinds and the `ask` instruction with the listed examples for everything else, and nothing in it tells a worker to approve a permission prompt or a merge (the cap and log-mode behaviour are proven in Task 4).
- The script text, header and `reason` contain no `orca orchestration` followed by any word other than `worker-list`, and `uv run pytest tests/hooks/test_worker_stop_guard.py tests/hooks/test_worker_stop_guard_identity.py -q` passes.

## Phase 2: Tests for the block path

## Task 3: Test that every case that must not block is allowed in enforce mode

Depends on: Task 2

Add `tests/hooks/test_worker_stop_guard_block.py` with its own small helper (copy the fake `orca` script, the fixture loading and the `PATH` setup pattern of `tests/hooks/test_worker_stop_guard_identity.py`; the helper there links tools with `symlink_to` and raises when called twice in one folder, so write the link step to run once per test home). Every test except the invalid-mode-file case runs with `SUPERCLAUDE_WORKER_STOP_GUARD=enforce`, an open-dispatch handle where the case needs one, and asserts exit status 0, empty stdout and no `blocks` folder. One parametrized test per case: no `ORCA_TERMINAL_HANDLE`; payload `stop_hook_active` true; payload with a non-empty string `agent_id`; mode file `off` together with the variable `enforce` (the file wins and no Orca call happens); a handle with no row (a person or a coordinator); a `completed` row; a `failed` row (a settled or fenced worker); Orca exiting non-zero; Orca returning text that is not JSON; Orca sleeping past the deadline (the run ends inside 5 seconds); `orca` missing from `PATH`; `jq` missing from `PATH`; malformed stdin. The invalid-mode-file case runs with the variable unset: a mode file holding a bad value, an open row, expecting mode `log`, reason `mode_invalid`, empty stdout and no `blocks` folder (the variable would win over the file, so setting it would block). One more test in the same file, with an open row, enforce and a healthy fake `orca`, prints a block, so the allow tests are shown to fail when the script blocks.

Acceptance criteria:
- `tests/hooks/test_worker_stop_guard_block.py` has one test per case listed above, and the invalid-mode-file case does not set the variable.
- `uv run pytest tests/hooks/test_worker_stop_guard_block.py -q` passes.
- No test writes outside `tmp_path`.

## Task 4: Test the cap, the reservation failures and a parallel race

Depends on: Task 2

Add `tests/hooks/test_worker_stop_guard_cap.py` with its own helper that creates the tool links once per test home and runs one stop per call. Tests: stops 1 and 2 for one dispatch each print one block, create slot folders `.1` and `.2`, and the log rows show `blocks` 1 and 2; stop 3 prints nothing and logs `cap_reached` with `blocks` 2 and `would_block` false; in log mode (no mode file, no variable) three stops with an open row print nothing and create no `blocks` folder; a different dispatch id in the same home starts again at `blocks` 1; after a block, a stop whose payload has `stop_hook_active` true allows with empty stdout and does not use a slot; the `blocks` path being a regular file, and `blocks` being a symlink, each allow with `reserve_failed` and empty stdout; the slot rule of Task 2 with a regular file in slot `.1` (the first stop prints a block and logs `blocks` 2, the second stop logs `cap_reached`) and with a symlink in slot `.1` (same outcome); six Stop processes started together for one dispatch print exactly two block lines in total and leave exactly two slot directories; each printed line parses as JSON, has only the keys `decision` and `reason`, and carries no `continue` key; the state folder and each `blocks/<dispatch_id>.<n>` directory have mode 0700.

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard_cap.py -q` passes and the file holds a test for each behaviour named above.
- The parallel test runs the six processes with `subprocess.Popen` and repeats three times inside the one test, each repetition with a fresh home or a fresh dispatch id (the cap persists on disk, so a repeated id would print no block).
- No test writes outside `tmp_path`.

## Phase 3: Documentation of the new behaviour

## Task 5: Update the three documents that say the hook never blocks

Depends on: Task 2

Edit `docs/user-guide/freshness-hooks.md`: the bullet for `~/.claude/hooks/worker-stop-guard.sh` at lines 66 to 80 (it ends with the sentence that `enforce` blocks nothing), and the state tree at line 112 (add the `blocks/` folder line); line 22 only names the script and needs no change. Edit `docs/developer-guide/technical-architecture.md` (the tree comment at line 82, and line 337 if it repeats the old claim). Edit `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (the paragraph at line 217, which names script version 2). In each, say: version 3; default mode `log` prints nothing and logs `would_block`; only `enforce` blocks, once per continuation (the follow-up Stop carries `stop_hook_active` true and allows) and at most 2 times per dispatch, counted by the slot folders under `~/.claude/state/worker-stop/blocks/`; `stop_hook_active`, non-workers, settled or fenced workers and every Orca error allow; a file `off` beats the variable `enforce`; the switch to `enforce` is made by the owner or a named maintainer after a 24-hour log trial and is not part of the build. Describe the block message: it carries a fixed "yes, carry on" for the two listed low-risk step kinds (own report, notes or result files inside the worktree; read-only checks) and tells the worker to use `ask` for anything else; the hook judges nothing and reads no question; it never answers a permission prompt or approves a merge; it matters only once `enforce` is on; a wider risk check belongs to issue 1140. State the limits in plain words: the hook cannot see a pending ask; it cannot tell an S6 handoff stop from an early stop, so the cap of 2 bounds that case (owner ruling A, 2026-12-11: the `stat` rule is dropped); a headless `claude` child of a worker can inherit the terminal handle and spend the cap (partly inferred); it is assumed, not verified, that a Stop never reaches a still-open row of a fenced worker; and it is not verified whether Orca sets `completed` at `worker_done` or at the acknowledgement. Keep each document's existing style and do not touch other paragraphs. Run `grep -rn -e "never blocks" -e "log-only" -e "version 2" docs/user-guide/freshness-hooks.md docs/developer-guide/technical-architecture.md docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` and fix every remaining sentence that describes this hook as log-only, version 2 or never blocking.

Acceptance criteria:
- The three files name script version 3, the 2-blocks-per-dispatch cap, the block message wording and the five limits above, and none of them describes this hook as log-only or as never blocking in `enforce` mode.
- Line 89 of `docs/user-guide/freshness-hooks.md` ("It never blocks, always exits 0 and prints nothing") describes `run-ledger-record.sh`, not this hook, and is left as it is.
- The only test that names one of these documents, `tests/core/test_project_claude_md_absolute_rules.py`, still passes with `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q`.

## Phase 4: Trial procedure, staging and sync

## Task 6: Write the 24-hour trial procedure, stage the evidence and bring the mirror in sync

Depends on: Task 3, Task 4, Task 5

Create `.dev/issues/1305/rollout.md`. It holds, as exact copy-paste commands with a one-line meaning each: how the owner or a named maintainer reads the trial window (a `jq` filter over `~/.claude/state/worker-stop/decisions.jsonl*` that lists each `dispatch_id` with `would_block` true and counts its rows capped at 2, because log mode has no cap; flags every `dispatch_id` whose would-block rows carry more than one distinct `session_id` (a headless child that inherited the handle); and prints each would-block row's time so it can be compared with the recorded `worker_done` time of that task); the flip to `enforce` (`printf 'enforce\n' > ~/.claude/state/worker-stop/mode`), marked as outside issue 1305 and needing the owner's typed go; the kill switch (`printf 'off\n' > ~/.claude/state/worker-stop/mode`; deleting that file returns to `log` only when the variable `SUPERCLAUDE_WORKER_STOP_GUARD` is not set to `enforce`, and a file `off` always wins); and the host update, marked as needing the owner's typed go, which copies the new script to `~/.claude/hooks/worker-stop-guard.sh` with mode 755 and compares its sha256 with the repo copy (the host still runs version 2 until then). Run the filter once against a small fixture log written under `./artifacts/` of the plan package, with one dispatch having two would-block rows from two session ids, and quote its output in the note.

Then run `make sync-dev`, `make verify-sync` and `make lint`, and stage the work: `git add .dev/issues/950 .dev/issues/1305 .dev/tasks` together with the changed `src/`, `tests/` and `docs/` files. Never stage anything under `.claude/`.

Acceptance criteria:
- `.dev/issues/1305/rollout.md` exists with the four command groups above and the fixture output, and states that nothing in it was run against `~/.claude`.
- `make verify-sync` and `make lint` exit 0; `git status --short` shows `.dev/issues/950`, `.dev/issues/1305` and `.dev/tasks` staged and no path under `.claude/` staged.
- `uv run pytest tests/hooks tests/cli -q` passes with no failure.
