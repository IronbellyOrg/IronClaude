---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designReport-20261130-195848
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Implement coordinator-owned handoff for governed claim work (issue 949)

Source: ./source.md
Goal: After a watcher claim at level `worktree` or `full`, the claim agent ends after writing a durable handoff file, and the project's primary coordinator starts the only work agent in the issue worktree with `worker-start`, so exactly one governed start exists per issue and every governed claim has a Task and a Dispatch id. Level `full-submit` is built but refused until the owner approves contract amendment A5.

## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, and whether a claim can read the watcher's `dispatch.json`. Task 14 records them as open in the claim documentation.

## Phase 1: Handoff record module

## Task 1: Create the handoff record model and its read side

Create `src/superclaude/cli/issue_pipeline/handoff.py` (new) and `tests/issue_pipeline/test_handoff.py` (new), from Sections 3.2.1 to 3.2.4 of the source. The module defines the closed constants `SCHEMA = "sc-handoff/v1"`, `LEVELS = ("worktree", "full", "full-submit")`, `STATES = ("handed-off", "start-reserved", "coordinator-agent-started", "cleaned-up", "settled")`, the closed lists for `outcome` (`ready`, `blocked`, `failed`), `cleanup.claim` (`pending`, `retired`, `already_gone`, `blocked`), the cleanup reason codes (`claim-handle-unknown`, `claim-not-idle`, `own-terminal`) and `error_code`; an exception `HandoffError` with a closed `reason` that never holds record text (mirror `ApprovalError` in `src/superclaude/cli/issue_pipeline/approval_record.py`); `handoff_id(repo, issue, stage, match_key, claim_started_at)`, the first 32 hex characters of SHA-256 over `repo|issue|stage|match_key|claim_started_at` (the approval event is not part of the id: source deviation D-1); `validate_record(doc)` for the setup part (`schema`, ids, `repo` as `owner/repo`, positive integer `issue` that is not a bool, absolute `worktree_path`, `worktree_key`, `branch`, `claim`, `inputs` mapping exactly `launch-prompt.md`, `next-steps.md` and `issue-summary.md` to `{path, sha256}` with 64 lowercase hex, `worktree` with `first_tab` in `closed|left|unknown`, `outcome`, `created_at`) and for the progress part (`state`, integer `revision`, `approval_event_id`, `cleanup`, `execution`, `coordinator_id`, `updated_at`, nullable `error_code`); and `read_all(issue_dir)`, which returns every validated record in `<issue_dir>/handoff/*.json` as a list (a worktree can have several attempts), skipping `lock`, `*.start-intent` and the `by-dispatch/` folder, and refusing a record whose mode is wider than 0600, whose parent holds a symlink, or whose JSON is malformed (refused, never treated as absent).

Acceptance criteria:
- `handoff_id` is deterministic, is 32 lowercase hex characters, and changes when any one of its five inputs changes.
- A record with an unknown `schema`, a non-integer or boolean `issue`, an unknown `level` or a non-hex `sha256` is refused with a closed reason, and the reason text never contains record content.
- `read_all` returns two records for a folder holding two attempts, ignores the `lock` file, a `.start-intent` file and the `by-dispatch/` folder, and raises `HandoffError` for a mode 0644 record, a symlinked `handoff/` folder and malformed JSON.
- `tests/issue_pipeline/test_approval_record.py` and `tests/issue_pipeline/test_approval_crash.py` still pass, because `approval_record.py` is imported and not modified.

## Task 2: Add the handoff create path with exclusive publication

Depends on: Task 1

In `src/superclaude/cli/issue_pipeline/handoff.py` add `create(issue_dir, fields)` from the first row of the state machine (source 3.2.4), write rules 1 and 3 (3.2.5) and rule L. It makes `<issue_dir>/handoff/` through `approval_record.init_dir`, holds `approval_record._Guard` on that folder, and then: returns `{"status": "blocked", "reason": "handoff-open"}` when any existing record of the same issue is not in state `settled` (rule L, invariant INV-004); returns `already` when the same `handoff_id` file exists; otherwise writes the record bytes to a private temp file in the same folder (`O_EXCL | O_NOFOLLOW`, mode 0600), fsyncs it, hard-links it to the final name `<handoff_id>.json` with `os.link(..., follow_symlinks=False)`, treats `FileExistsError` as `already`, unlinks the temp file and fsyncs the directory, copying the sequence of `publish_no_replace` (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1166-1201`). A new record has `state: handed-off`, `revision: 1`, `cleanup.claim: pending`, null `execution` keys and a stored `handoff_sha256` over the canonical JSON of the setup part. An `outcome` of `failed` or `blocked` with a closed `reason` is a valid record (a Wave 7 failure is reported, not silent). The result is the dict `{status: written|already|blocked|failed, state, revision, reason, handoff_id}`. Add the matching tests to `tests/issue_pipeline/test_handoff.py`.

Acceptance criteria:
- A created record is mode 0600 inside a mode 0700 folder, and its `state` is `handed-off` with `revision` 1.
- A second create with the same identifying fields returns `already` and leaves the first file's bytes unchanged.
- A create for the same issue while a record is not `settled` returns `blocked` with reason `handoff-open` and writes no file (acceptance criterion AC-3 of the source).
- After the first record is set to `settled` (written through the Task 3 mark path in the test), a create with a new `claim_started_at` writes a second file and the first file's bytes are unchanged (AC-11, attempts never overwrite).
- A record with `outcome: failed` and reason code is written and listed by `read_all` (AC-7 input).
- A process killed between the temp write and the link leaves no final file and no partial file visible to `read_all`.

## Task 3: Add the handoff mark path with revision check and state transitions

Depends on: Task 2

In `src/superclaude/cli/issue_pipeline/handoff.py` add `mark(issue_dir, handoff_id, expect_revision, to_state, sets)` from source 3.2.2 to 3.2.5. Under `approval_record._Guard` it reads the record, returns `{"status": "conflict"}` and writes nothing when `expect_revision` differs from the record's `revision`, allows only the forward transitions `handed-off` to `start-reserved`, `start-reserved` to `coordinator-agent-started`, `coordinator-agent-started` to `cleaned-up` and `cleaned-up` to `settled`, and allows a same-state write that sets `error_code` (a refusal never moves the state backward, FR-5.7). The closed `sets` keys are `approval_event_id`, `cleanup.claim`, `cleanup.reason`, `cleanup.by`, `cleanup.at`, `execution.nonce` (32 lowercase hex, the form checked by `_NONCE` in `src/superclaude/cli/issue_pipeline/brief.py:49`), `execution.start_intent_id`, `execution.dispatch_id` and `execution.run_id` (the `_ID` pattern of `approval_record.py:41`), `execution.terminal`, `coordinator_id` and `error_code`; any other key is refused, so a setup key can never be rewritten. Before a rewrite it recomputes the setup-part hash and compares it with `handoff_sha256` (partition check, RK-6). `start-reserved` requires `cleanup.claim` to be `retired`, `already_gone` or `blocked` (a closure attempt is recorded before any start) and `coordinator-agent-started` requires `execution.dispatch_id`. The rewrite goes to a temp file in the same folder (mode 0600), flush, fsync, `os.replace`, then `approval_record._fsync_dir` (not `atomic_write_text`, which sets mode 0644 at `orca_worktree.py:197`). Add the tests to `tests/issue_pipeline/test_handoff.py`.

Acceptance criteria:
- A stale `expect_revision` returns `conflict` and the file bytes are unchanged; a fresh one increments `revision` by exactly 1.
- A backward move, a skipped state, a setup key in `sets`, an unknown key and a malformed nonce are each refused with a closed reason.
- `start-reserved` without a recorded `cleanup.claim` result is refused, and `coordinator-agent-started` without `execution.dispatch_id` is refused.
- The three claim-closure outcomes of invariant INV-008 are each accepted and stored: handle unknown (`blocked`, `claim-handle-unknown`), not idle (`blocked`, `claim-not-idle`) and closed (`retired`).
- The rewritten file is mode 0600 and a tampered setup field makes the next mark fail the partition check.

## Task 4: Add the start-intent file and the by-dispatch pointer

Depends on: Task 3

In `src/superclaude/cli/issue_pipeline/handoff.py` add `create_start_intent(issue_dir, handoff_id)`, an exclusive create of `<issue_dir>/handoff/<handoff_id>.start-intent` by the same hard-link sequence as Task 2 (returns false when it exists), and make `mark(..., to_state="start-reserved")` create the intent before it updates the progress part: an existing intent returns `{"status": "blocked", "reason": "intent-exists"}` and changes nothing (invariant INV-003; `cmd_launch` unlinks its pending record on a timeout at `orca_worktree.py:1832`, and nothing in `handoff.py` may unlink an intent, on any path). Add `write_dispatch_pointer(issue_dir, dispatch_id, handoff_id)`, an exclusive create of the regular file `<issue_dir>/handoff/by-dispatch/<dispatch_id>` (folder 0700, file 0600, refused when any path part is a symlink, `dispatch_id` matching the `_ID` pattern of `approval_record.py:41`), idempotent for an identical content; `mark(..., to_state="coordinator-agent-started")` writes it. Add the tests to `tests/issue_pipeline/test_handoff.py`.

Acceptance criteria:
- The first `mark` to `start-reserved` creates the intent file and succeeds; a second `mark` to `start-reserved` for the same handoff returns `blocked` with reason `intent-exists` and the intent file is still present (AC-10).
- When `mark` raises after the intent was created, the intent file is still on disk; a repeated `mark` is still blocked.
- The pointer file holds only the handoff id, is never a symlink, and a second write with the same content returns `already`.
- `mark` to `coordinator-agent-started` leaves one pointer per dispatch id and never overwrites a pointer that names a different handoff (refused with a closed reason).

## Phase 2: Command-line verbs and crash tests

## Task 5: Add the handoff-create, handoff-show and handoff-mark verbs

Depends on: Task 4

In `src/superclaude/cli/issue_pipeline/cli.py` import `handoff` in the `from . import (...)` block (lines 20-29) and add three commands to `issue_pipeline_group` (defined at line 59) after `adopt_mark_command` (line 125-133), in the style of `adopt_create_command` (line 114) and `_run_record` (line 37): each takes the positional claim issue folder `<D>` and a required `--issue` that must equal the folder's basename, prints one `json.dumps(result, sort_keys=True)` line, prints `refused:<reason>` with exit 1 for a `HandoffError`, and prints `lock-held, retry` with exit 75 for a held lock. `handoff-create` takes `--repo --stage --level [--submit] --path --branch --match-key --claim-started-at --outcome --reason` plus the optional `--claim-terminal` and `--claim-session` and the three input file paths; it reads the file hashes itself. `handoff-show` prints `{"handoffs": [...]}`. `handoff-mark` takes `--handoff-id --expect-revision --to` and a repeatable `--set key=value` limited to the closed keys of Task 3. The group is registered in `src/superclaude/cli/main.py:581`, which does not change. Add `tests/issue_pipeline/test_handoff_cli.py` (new) using the runner style of `tests/issue_pipeline/test_approval_line.py`.

Acceptance criteria:
- The three verbs appear in `superclaude issue-pipeline --help` and `tests/cli/test_issue_pipeline_registered.py` still passes.
- `handoff-create` then `handoff-show` prints one record in state `handed-off`; a second `handoff-create` for the same issue prints `status: blocked` with `reason: handoff-open` and exits 0.
- A folder basename that differs from `--issue`, an unknown `--set` key and an unknown `--level` each print `refused:<reason>` and exit 1.
- A held lock prints `lock-held, retry` and exits 75.
- The existing `adopt-create`, `adopt-mark` and `record-*` verbs and their tests (`tests/issue_pipeline/test_approval_record.py`, `tests/hooks/test_launch_level_guard_worker.py:253`) are unchanged and pass.

## Task 6: Add crash-injection and concurrent-writer tests for the handoff module

Depends on: Task 5

Add `tests/issue_pipeline/test_handoff_crash.py` and `tests/issue_pipeline/test_handoff_concurrency.py` (both new), modelled on `tests/issue_pipeline/test_approval_crash.py` (`_killed_after` line 19, `test_a_killed_record_create_is_on_disk_as_recorded` line 34, `test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start` line 45) and `tests/issue_pipeline/test_approval_concurrency.py` (`_adopt_worker` line 38, `test_concurrent_record_create_makes_one_row_and_one_winner` line 60). Cover: a process killed after the start-intent create and before the progress write; a process killed after the progress temp write and before `os.replace`; two processes calling `handoff-create` at once; two coordinators calling `handoff-mark --to start-reserved` at once (invariant INV-011); a reader looping on `read_all` during a concurrent create.

Acceptance criteria:
- After a kill between the intent create and the progress write the intent file exists, the record is still `handed-off`, and a second `start-reserved` mark is blocked (AC-4).
- After a kill between the progress temp write and the replace the old record is intact and valid.
- Two concurrent creates produce exactly one `written` and one `already` or `blocked`, and the folder holds one record file.
- Two concurrent marks to `start-reserved` produce exactly one success; the other result is `conflict` or `blocked`.
- The reader never sees a partial or invalid record during 200 concurrent create and mark cycles.

## Phase 3: Worker brief for governed levels

## Task 7: Add the level slot and governed validation to the brief builder

In `src/superclaude/cli/issue_pipeline/brief.py` change `build(issue, stage, route=None, nonce=None)` (line 52) to `build(issue, stage, route=None, nonce=None, level="none")`. Add `LEVELS = ("none", "worktree", "full", "full-submit")` (the words `pending --level` takes, `orca_worktree.py:1936-1943`) and `GOVERNED_STAGES = (*STAGES, "implement")` (`STAGES` at line 19 stays unchanged). An unknown level raises `BriefRefused("bad-level")`. Level `none` takes the existing path unchanged (stage in `STAGES`, the route rules, optional nonce) so its output is byte-identical. A governed level requires stage in `GOVERNED_STAGES` (else `bad-stage`), a `route` of `None` (else `bad-route`, because the spec route is already inside `launch-prompt.md`), and a nonce that matches `_NONCE` (line 49; a missing nonce raises `BriefRefused("no-nonce")`, a malformed one `bad-nonce`); it assembles `[*sections["head"], *sections["marker"], *sections["launch"]]` and substitutes `{N}`, `{STAGE}` and `{NONCE}` as lines 79-80 do. Update the module docstring (lines 1-10, which says the brief is used only at level none) to describe the governed `launch` row. Do not add a `{LEVEL}` placeholder.

Acceptance criteria:
- `brief.build(452, "plan")` and every row of `ROWS` in `tests/issue_pipeline/test_brief.py` produce the same text as before the change (AC-8).
- `build(9, "implement", None, nonce, "full")` returns a brief with exactly one marker line holding the nonce; without the nonce it raises `BriefRefused` with reason `no-nonce`.
- `build(9, "implement")` at the default level raises `bad-stage`; `build(9, "plan", "design", nonce, "worktree")` raises `bad-route`; level `"auto"` raises `bad-level`.
- The 16 tests of `tests/issue_pipeline/test_brief.py` and `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not` (`tests/hooks/test_launch_level_guard_worker.py:338`) keep calling `build` with two to four arguments without change; only `test_the_brief_has_no_level_slot` (test_brief.py:228) is rewritten, in Task 9.

## Task 8: Add the launch row to the worker brief template

Depends on: Task 7

In `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` add a section `[launch]` after `[debug]` (line 29-30) holding two lines: `Launch prompt: read .dev/issues/{N}/launch-prompt.md in this worktree and follow it. It replaces the Command: lines of this brief.` and `Report: when its result step is done, send worker_done with --report-path .dev/issues/{N}/result.md.` Leave `[head]` (lines 8-17) and `[marker]` (lines 18-19) untouched: `test_fixed_lines_equal_the_contract_template_word_for_word` (`tests/issue_pipeline/test_brief.py:252`) pins the head lines to section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Rewrite the header comment (lines 1-7: "a coordinator's worker at level none", "No row runs /sc:implement, a commit or a push") to say that the `launch` row runs the chain of the rendered launch prompt, which can include `/sc:implement` and, at level `full-submit`, a commit and a push.

Acceptance criteria:
- A governed brief contains the head lines, the marker line exactly once, the two launch lines, and no line that starts with `Command:`.
- Level `none` briefs are unchanged: `test_golden_brief_per_allowed_status` (test_brief.py:64) and `test_fixed_lines_equal_the_contract_template_word_for_word` still pass.
- The launch lines name only the issue number placeholder `{N}` and add no issue text (the closed-input rule in the `brief.py` docstring holds).

## Task 9: Update and extend the brief and guard-binding tests

Depends on: Task 7, Task 8

Edit `tests/issue_pipeline/test_brief.py`: rewrite `test_the_brief_has_no_level_slot` (lines 228-239) so it asserts the parameter list `["issue", "stage", "route", "nonce", "level"]`, that the default of `level` is `"none"`, that `"{LEVEL}" not in TEMPLATE.read_text()` and that `"--pipeline" not in brief.build(452, "plan")`. Leave `test_no_row_runs_implement_commit_push_or_submit_and_every_command_is_unattended` (lines 209-223) iterating level `none`. Add tests for the governed rows: for each level in `worktree`, `full`, `full-submit` and each stage in `GOVERNED_STAGES`, a 32-hex nonce gives one marker line, no `Command:` line, the path `.dev/issues/452/launch-prompt.md`, and none of `/sc:implement`, `/task`, `git commit`, `git push`, `/sc:pr-submit` (they live in the prompt, not the brief); and the refusals `no-nonce`, `bad-route`, `bad-level`, `bad-stage`. Extend `tests/hooks/test_launch_level_guard_worker.py` after line 366 with a test, built from the helpers of `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not` (lines 338-366), that `pending --level full` and `pending --level full-submit` plus `brief.build(9, "implement", None, nonce, level)` bind the worker session at that level.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_brief.py tests/hooks/test_launch_level_guard_worker.py -v` passes.
- The rewritten signature test fails when `level` is removed from `build`, and the governed-row test fails when a `Command:` line is added to the `[launch]` section.
- The binding test asserts the bound level word equals the level passed to `pending`.

## Phase 4: Skill script changes

## Task 10: Add the enforce subcommand and share the enforcement helper with launch

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` extract the enforcement block of `cmd_launch` (lines 1779-1807: `enforcement_preflight(wt)` defined at line 998, `install_l2(wt)` and `l2_status(wt)`, the `W-L2-ABSENT` note and the `IR7_REFUSE` refusal) into one helper that both callers use, and add `cmd_enforce(args)`: `enforce --number <N> --source <D> --level worktree|full|full-submit` resolves the worktree the way `cmd_launch` does (`guarded_record_path(source, main_common)`, lines 1748-1751), runs the helper, prints one JSON object with `status` (`ok` or `failed`), `warning`, `detail` and `layers`, and writes no pending record, no launch entry and no `launch-result.json`, and starts no agent. Register it in `build_parser` (line 1906) beside `pending` (lines 1936-1943) and keep the `main` argument guard (line 1950) consistent. `enforcement_preflight` and `stale_prompt` have `cmd_launch` as their only caller; `cmd_launch` output (`launch_result` JSON, warning codes, the order preflight, then `install_l2`, then `publish_pending`) must not change. Extend `tests/skills/test_issue_orca_worktree.py` (its `SCRIPT` at line 23) in the style of `test_la2_launch_record_is_private_and_published_before_the_launch` (line 1449) and `test_ir7_l2_absent_warns_and_the_launch_proceeds` (line 1974).

Acceptance criteria:
- `enforce` prints `status: ok` when the guard and settings are in place and `status: failed` with `W-ENFORCEMENT-ABSENT` and a detail naming each failed condition when they are not.
- A successful `enforce` leaves the source folder byte-identical (no `worktree.json` change, no `launch-result.json`, no new file under the `pending` folder).
- The existing launch tests of `tests/skills/test_issue_orca_worktree.py` (including lines 1449, 1550, 1567, 1871-1905 and 1974) pass unchanged.
- `W-L2-ABSENT` appears in `enforce` output exactly when `l2_status` is not `owned`, and `enforce` never refuses for it while `IR7_REFUSE` is false.

## Task 11: Skip the handoff folder when the issue folder is copied into the worktree

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` change `copy_issue_dir` (line 450; its only caller is `finish`, line 538): the skip test at line 477, `rel.as_posix() in (RECORD_NAME, LAUNCH_RESULT_NAME)`, additionally skips any file whose first path part is `handoff`, so the worktree copy never holds a second copy of the record. Add tests to `tests/skills/test_issue_orca_worktree.py` next to `test_fo16_worktree_json_is_never_copied_and_keeps_its_launch_entry` (line 799) and `test_fo16_launch_result_file_is_never_copied_into_the_worktree` (line 818).

Acceptance criteria:
- A source folder holding `handoff/abc.json`, `handoff/lock` and `handoff/by-dispatch/x` copies none of them into `<worktree>/.dev/issues/<N>/`, while `issue-summary.md` and `next-steps.md` are still copied.
- A file named `handoff.md` at the top level of the source folder is still copied (only the `handoff` folder is skipped).
- The fo16 tests and the pr425 copy tests (lines 2321-2356) pass unchanged.

## Phase 5: Claim and command documentation

## Task 12: Rewrite Wave 8 of the claim to write the handoff

Depends on: Task 5, Task 10

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md`. Replace the Wave 8 section (starting at line 122, "Wave 8: launch") for `--pipeline worktree`, `full` and `full --submit` with a handoff step: run `superclaude issue-pipeline handoff-create <D> --issue <N> ...` with the facts of the Wave 7 JSON (`path`, branch, `match_key`, the `worktree` status, `W-FIRST-TAB-LEFT`) and the three input files, then end the turn; when Wave 7 failed, write the handoff with `outcome: failed` and its closed reason, never start an agent, and keep the claim `status` as `success` as today. State that the claim runs no `launch`, no `orca agent launch` and no `pending`. Say that `--claim-terminal` and `--claim-session` are passed only when the claim obtained its own handle from a source Orca names for that very terminal, never from a filter over a terminal list (the claim and the coordinator share one worktree, so a filter could select the coordinator's own terminal), and are otherwise omitted so the closure is recorded as `blocked` with reason `claim-handle-unknown`. Say that a re-run of a claim that died after Wave 7 reuses the worktree through the existing reuse lookup and writes the handoff when none is open. Keep the rule that `--pipeline none` ends after the comments (line 99), the re-armed Implement rule (line 139: write `continue.md` into the worktree copy when a handoff for the issue is open, create no new handoff), the `launch` subcommand documented as a retired manual path, and an updated "Coordinator handoff" paragraph (line 101) that says the coordinator now acts on `worktree` and `full` too. Add one line to the ship-gate paragraph (line 143): the `worker-start` path of a governed level is not yet observed. Update the final output block and the warning tables to show the handoff result (`written`, `already`, `blocked`) instead of the launch result. Installed text must name the CLI and the installed script, not `src/superclaude/` paths.

Acceptance criteria:
- `claim.md` contains no instruction to run `orca_worktree.py launch` or `orca agent launch` for levels `worktree` and `full`, and contains `handoff-create`.
- The text for `--pipeline none` is unchanged in meaning (no Wave 7, no Wave 8, no worktree).
- The ship-gate paragraph names the unobserved `worker-start` path next to the OB-H1 items.
- `grep -rn 'src/superclaude' src/superclaude/skills/sc-issue-protocol/refs/claim.md` finds no new hit.

## Task 13: Update the claim skill overview for Wave 8

Depends on: Task 12

Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md`: the script table row at line 35 (`scripts/orca_worktree.py` described as claim Wave 0, Wave 5, Wave 7 and Wave 8 (`launch`)), the Wave 6 line at line 90 ("continue with Wave 7 and Wave 8"), and the two long lines that mention Wave 8 and the launch (lines 92 and 136). Say that Wave 8 writes the handoff through the `superclaude issue-pipeline` verbs, that `orca_worktree.py` runs Wave 0, Wave 5 and Wave 7 and the coordinator's `pending` and `enforce` steps, and that the launch of the work agent belongs to the coordinator. Keep the file's structure and every other line.

Acceptance criteria:
- SKILL.md and `refs/claim.md` agree on who starts the work agent for `worktree` and `full` (the coordinator), checked by the text test of Task 18.
- No line of SKILL.md still says the claim launches an agent for `worktree` or `full`.
- The `--pipeline none` description is unchanged.

## Task 14: Update the issue command, the user guide, the architecture reference and the design records

Depends on: Task 12

Edit `src/superclaude/commands/issue.md` where it says the claim launches an agent (lines 4, 43, 45, 84, 87, 101 and 121 mention a launched agent; the `--pipeline` option row is at line 43) so that `worktree` and `full` create the worktree and a coordinator-started agent works in it, and `none` still creates no worktree. Edit `docs/designs/sc-issue-claim-pipeline-flag.md` (rule B17 describes the launch through `orca agent launch --surface terminal`) with a dated amendment line that records the handoff, and in that document list the three facts that stay unverified (guard acceptance of a coordinator-started agent at stage `implement` and level `full-submit`, the source of a session's own terminal handle, whether a claim can read `dispatch.json`). Update the two living documents that describe the old launch so they say the coordinator starts the agent for `worktree` and `full`: `docs/user-guide/commands.md` (lines 102, 327, 336 and 357) and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 263, 1083, 1111, 1134, 1441, 1477, 1806, 1808, 1948 and 2225). Add one dated amendment line, and change no existing decision line, to each design record that describes the launched agent: `docs/designs/sc-issue-command.md` (lines 499 and 501), `docs/designs/sc-issue-launch-level-hook.md` (line 23), `docs/designs/issue-watcher-status-pipelines.md` (lines 26, 28, 84, 88 and 134), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (lines 53 and 61) and `docs/designs/issue-watcher-setup.md` (line 628).

Acceptance criteria:
- `src/superclaude/commands/issue.md`, `docs/user-guide/commands.md` and the architecture reference no longer say the claim launches the agent for `worktree` and `full`; each of their listed lines now names the coordinator-started agent or is unchanged because it describes level `none`.
- Each design record named above carries one dated amendment line that points at the handoff design, and no existing decision line is deleted or reworded.
- `docs/designs/sc-issue-claim-pipeline-flag.md` carries the amendment and the three open facts.
- `grep -rn 'src/superclaude' src/superclaude/commands/issue.md` finds no new hit.

## Phase 6: Coordinator contract and guard

## Task 15: Write the Handoff duty, the closure clause and the Run rule into the worker contract

Depends on: Task 5, Task 10

Edit `src/superclaude/core/WORKER-CONTRACT.md`, section "Issue pipeline duties" (starting at line 309). Replace, in the "Status to command" bullet (line 314), the sentence that says the coordinator starts no worker for levels `worktree`, `full` and `full submit` with the Handoff duty of source Section 3.4: the ten steps H1 to H10 in order with their refusals (discover, validate, eligibility with `claim-status` and the watcher store read, count agents from `orca terminal list` and `worker-list`, retire the claim session, `enforce` plus `adopt-create`, `pending` once plus the start intent, `brief.build` plus `worker-start`, read back the Dispatch and Run from Orca, verify and mark). Add the closure clause (amendment A2): the coordinator may close another session's terminal only when its handle is recorded in the handoff, differs from the coordinator's own handle, the handoff is `handed-off` and the terminal shows an idle empty prompt on two reads 5 minutes apart, and nowhere else. Add the Run rule (amendment A3): one Run for work the coordinator starts, `run-use` to the last open handoff's `run_id` after a restart, no `run-create` because of a claim wake, read-only `worker-list --run` and `task-list --run` for other Runs, the Run id always from Orca, and issues 755 and 786 named as owners. Add the closeout rule (source Section 3.7): the Dispatch id the coordinator records in `handoff.execution` and in the adoption row is the id it passes to `/sc:closeout --dispatch`; a handoff no coordinator ever acted on has no Task, and closeout then ends the task item as `not_reached`, which is stated and is not a fault. Add the identity rule (amendment A1): the JSON handoff record is the identity, `handoff.md` and `new-session-prompt.md` are bodies only, and the order of authority on disagreement is Orca, then the adoption row, then `handoff.execution`, then a legacy `launch` entry. Do not touch the brief template lines in section 5 (the head lines are pinned by `tests/issue_pipeline/test_brief.py:252`). Level `full-submit` is written as refused until amendment A5 is approved by the owner.

Acceptance criteria:
- The contract no longer says the coordinator starts no worker for `worktree` and `full`, and names `handoff-show`, `handoff-mark`, `adopt-create`, `pending`, `enforce` and `worker-start` in the Handoff duty.
- The Handoff duty says a start is never retried for an `uncertain` adoption row and `pending` is never called twice for one start intent.
- The closure clause names the four conditions and says the coordinator never closes a terminal whose handle is unrecorded.
- `tests/issue_pipeline/test_brief.py::test_fixed_lines_equal_the_contract_template_word_for_word` and `test_brief_points_at_the_plan_approval_rule_of_the_contract` still pass.

## Task 16: Define the governed work agent in the worker contract

Depends on: Task 7, Task 15

Edit `src/superclaude/core/WORKER-CONTRACT.md` to add amendment A4: a definition of the "governed work agent" (an agent the coordinator started with `worker-start`, a launch-level nonce from `pending` and a `launch` brief row). It runs the chain of its rendered launch prompt, has no `Command:` lines so the brief guard (section 1, "Brief guard") has nothing to check, ends with `worker_done` carrying `--report-path .dev/issues/<N>/result.md`, asks only through the preamble's `ask`, and keeps every outward action off (WC-9, line 41). State openly that the commands inside the launch prompt are not forced to carry `--unattended`. Add one sentence at the Full Submit rule (line 263) that the go for level `full-submit` is not given to a governed work agent until the owner approves amendment A5, and leave the sentence "PRs go only through /sc:pr-submit ... never as a worker" (line 262) and WC-9 unchanged.

Acceptance criteria:
- The contract defines "governed work agent" once and every other mention refers to that definition.
- Lines 41 and 262 of the contract are unchanged in meaning, and the new sentence at line 263 says `full-submit` is refused until approval.
- No test that reads the contract (`tests/issue_pipeline/test_brief.py` lines 252-296) fails.

## Task 17: Refuse the handoff verbs for a bound governed session

Depends on: Task 5

Edit `src/superclaude/hooks/scripts/launch-level-guard.sh`: in the TAMPER `case` at line 459 (comment block lines 445-458), add the patterns `*issue-pipeline*handoff-mark*` and `*issue-pipeline*handoff-create*` beside `*issue-pipeline*adopt-*` and `*issue-pipeline*record-*`, and extend the comment to say `handoff-show` stays allowed (read-only). Add tests to `tests/hooks/test_launch_level_guard_worker.py` in the style of `test_a_bound_worker_may_still_run_plan_hash_and_check_approval` (line 333) and the existing refusal tests for `complete` and `advance`.

Acceptance criteria:
- A bound worker running `superclaude issue-pipeline handoff-mark ...` or `handoff-create ...` is refused; `handoff-show` is allowed; `plan-hash` and `check-approval` stay allowed.
- An unbound session (the claim agent, which the watcher launches without a nonce) can run `handoff-create`.
- The existing refusal tests for `adopt-*`, `record-*`, `complete` and `advance` pass unchanged.

## Task 18: Add a text-agreement test for claim, skill and contract

Depends on: Task 12, Task 13, Task 15

Add `tests/skills/test_issue_handoff_agreement.py` (new), reading `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md` and `src/superclaude/core/WORKER-CONTRACT.md` the way `tests/issue_pipeline/test_brief.py` reads the contract (the module constant `CONTRACT`). Assert that the three files name the coordinator as the starter of the work agent for `worktree` and `full`; that `claim.md` Wave 8 names `handoff-create` and no `orca agent launch`; that the contract names `worker-start` in the Handoff duty and keeps the order H1 to H10 (the words discover, validate, eligibility, count, retire, enforce, intent, start, read back, verify in that order); that the contract says `pending` is called once per start intent and that the Run id comes from Orca; and that no installed file adds a `src/superclaude` path.

Acceptance criteria:
- The test fails when any one of the three files is reverted to the old "the claim launches the agent" wording.
- The test fails when the Handoff duty steps are reordered.
- The test passes on the files as edited by Tasks 12, 13 and 15.

## Phase 7: Gated submit level

## Task 19: Build level full-submit behind the refusal switch

Depends on: Task 4, Task 7

In `src/superclaude/cli/issue_pipeline/handoff.py` add the module constant `SUBMIT_AUTHORIZED = False` (the one-boolean pattern of `IR7_REFUSE` in `orca_worktree.py:865` and `GOVERNED_LEVELS_ALLOWED` of the watcher), and make `mark(..., to_state="start-reserved")` refuse a record whose `level` is `full-submit` with `{"status": "blocked", "reason": "submit-not-authorized"}` while it is false, before the intent file is created. Confirm that `handoff-create` still accepts `full-submit` and that `brief.build(..., level="full-submit")` (Task 7) works, so enabling the level later is one boolean plus the owner's approval of amendment A5 in `WORKER-CONTRACT.md`, which this task does not write. Add tests to `tests/issue_pipeline/test_handoff.py` and `tests/issue_pipeline/test_handoff_cli.py`.

Acceptance criteria:
- A `full-submit` record is created and listed, and `handoff-mark --to start-reserved` for it returns `blocked` with `submit-not-authorized`, creates no intent file and leaves the revision unchanged.
- With the constant patched to true in the test only, the same mark succeeds and creates the intent file.
- Levels `worktree` and `full` are unaffected by the switch.
- The replacement for AC-9 holds: no code path starts a `full-submit` agent while the constant is false.
