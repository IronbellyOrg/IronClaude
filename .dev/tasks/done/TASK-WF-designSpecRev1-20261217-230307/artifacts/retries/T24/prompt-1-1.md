48dfe46a9f78b6c9e13e948c056d605d900992ec
Review one task for spec compliance.

Task brief: ## Task 24: Document the new state files

Depends on: Task 15, Task 19

Edit `docs/developer-guide/sweep-engine.md`: in the state-file table (around lines 72 to 78, tick lock row at line 76) add the decisions sources, mirrors and `decisions.lock`, the forward-reader cursor file under the engine folder, and the last-shown state file with `decisions-view.lock`, each with its single writer and lock, and say that the ledger runs inside the existing asks module and adds no engine module. Add a short section pointing to `docs/reference/decision-ledger.md` for the format. Run `make lint`, then `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The table lists every new file with its single writer and its lock, and the section name `docs/reference/decision-ledger.md` resolves to the file of Task 4.
- `make lint` passes on the edited documents.
- The document states that the Coordinator folder holds byte mirrors, that `Coordinator.jsonl` is a registered source, and that nothing in the ledger code stages, commits or pushes.

AC ids (source order): T24.AC1; T24.AC2; T24.AC3
T24.AC1 = The table lists every new file with its single writer and its lock, and the section name `docs/reference/decision-ledger.md` resolves to the file of Task 4.
T24.AC2 = `make lint` passes on the edited documents.
T24.AC3 = The document states that the Coordinator folder holds byte mirrors, that `Coordinator.jsonl` is a registered source, and that nothing in the ledger code stages, commits or pushes.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 48dfe46a9f78b6c9e13e948c056d605d900992ec
Diff against the start snapshot: diff --git a/docs/developer-guide/sweep-engine.md b/docs/developer-guide/sweep-engine.md
index 7c86331b9..18260db98 100644
--- a/docs/developer-guide/sweep-engine.md
+++ b/docs/developer-guide/sweep-engine.md
@@ -21,6 +21,7 @@ Stage 3 (issue 1399) moves the ask relay onto the tick as the `asks` module: it
 7. [Schedule sources](#schedule-sources)
 8. [Follow-ups FU-1 to FU-9](#follow-ups-fu-1-to-fu-9)
 9. [Open items for the owner](#open-items-for-the-owner)
+10. [The decision ledger](#the-decision-ledger)
 
 ## The four answers
 
@@ -78,9 +79,18 @@ Stage 3 (issue 1399) moves the ask relay onto the tick as the `asks` module: it
 | `$XDG_STATE_HOME/superclaude/asks.json` and `asks.lock` | `asks/store.py` | `locked`, default wait 10 s | unchanged; keeps `SUPERCLAUDE_ASK_LEDGER` |
 | the Run ledger (`run-ledger.json` and `run-ledger.lock`) | `sweep/ledger.py` | `locked`, default wait 10 s | unchanged; keeps `SUPERCLAUDE_RUN_LEDGER`; `last_scan_at` is written only by the relay (`asks relay --send` and the `asks` tick module) |
 | `<root>/.dev/sweeps/latest.json`, `latest.json.bak`, timestamped reports | the sweep's publish code, moved and not changed | exclusive lock on the `latest.json` descriptor, 2 s writer wait; the observer reads under a shared lock | the engine's rename writer is never used for `latest.json`, because an open viewer must keep its inode |
+| `<worktree root>/.dev/decisions/<worktree-name>.jsonl` (a decision ledger source; `<worktree-name>` is the worktree's folder name) | the `asks` tick module, through `decision_store.append` (`record_scan` and `ForwardReader` in `asks/decision_ingest.py`); `superclaude asks repair` replaces a damaged one by hand | `decisions.lock` beside the file, `locked`, wait 10 s, then `lock_timeout` | append-only: an existing byte is never rewritten; file 0600, folder 0700; a line over 262144 bytes (`MAX_EVENT_BYTES`) or a file that would pass 67108864 bytes (`MAX_SOURCE_BYTES`) is refused as `oversized`; a symlink or a network disk is refused |
+| `<Coordinator root>/.dev/decisions/Coordinator.jsonl` (a decision ledger source) | the `asks` tick module for an ask of the Coordinator checkout or of no registered worktree; `superclaude asks answer` and `asks decided`; `asks retire-copy --annotate` (the `source_retired` lines) | `decisions.lock` in the Coordinator folder, the same rules | a registered source, read like any other; it has no mirror |
+| `<Coordinator root>/.dev/decisions/<worktree-name>.jsonl`, or `<worktree-name>.<8 hex>.jsonl` (a mirror) | `decision_store.copy_mirror`, called by the `asks` tick module (its last step) and by `asks retire-copy` | the Coordinator folder's `decisions.lock`, held while the temporary file `.<mirror name>.tmp` replaces the mirror; the source's own `decisions.lock` is taken first for the read and released before | a byte copy of the source up to its last LF; replaced only when the old mirror is a byte prefix of the new bytes, otherwise it stays and the module reports `mirror_diverged`, unless the source holds a `repaired` event the mirror lacks, in which case the old mirror is renamed `<worktree-name>.diverged-<UTC time>.jsonl` and a new one is written; the `<8 hex>` form (the first 8 hex digits of the SHA-256 of the source's first line) is used when the plain name is another worktree's mirror or is `Coordinator.jsonl`; a copy starts only with 5 s of the tick's time left (`MIRROR_RESERVE_S`), else `mirror_pending`; at 75 percent of 268435456 bytes (`MAX_FOLDER_BYTES`) the module sets `mirror_folder_warning` and copies on |
+| `decisions.lock`, beside each source and in the Coordinator folder | made empty by `locked` (`engine/state.py`); nothing is written into it | itself: exclusive `flock`, `locked`, wait 10 s | file 0600, folder 0700 (made under the private umask); one per folder, so it is separate from `tick.lock`, `asks.lock` and the `latest.json` lock |
+| `<evidence dir>/<source file name>.evidence-<UTC time>` (the original bytes of a source before a repair; `<evidence dir>` is the argument of `asks repair`) | `superclaude asks repair` | the repaired source's `decisions.lock`, held for the whole repair | made with `O_EXCL`, mode 0600; never overwritten; a repair removes only a partial copy it made itself |
+| `$XDG_STATE_HOME/superclaude/engine/<root-key>/asks/decision-cursor.json` (the forward transcript reader's cursor) | the `asks` tick module, after the relay send (`ForwardReader._save` in `asks/decision_ingest.py`, `write_atomic` under the private umask, after the events of that transcript are durable) | none of its own: only `engine tick` writes it, while it holds `tick.lock` | `{"version": 1, "transcripts": {...}}` with `inode`, `offset`, `anchor` and `pending` per transcript path; a missing or damaged file means every transcript is read again from byte 0, which adds no line; it sits beside the asks module's `state.json` |
+| `$XDG_STATE_HOME/superclaude/decisions-view/<root-key>.json` (the last list `outstanding --if-changed` showed; here `<root-key>` is the same digest taken over the Coordinator checkout root) | `superclaude asks outstanding --if-changed`, through `LastShown.store` in `asks/decision_view.py`; no other command writes it, and the same command renames an unusable file to `<root-key>.json.invalid-<UTC time>` | `decisions-view.lock` beside it, `locked`, wait 10 s, held across the read, the print and the write | `{"v": 1, "root", "fingerprint", "shown_at"}`, written by `write_atomic` under the private umask (file 0600); it is under `superclaude/`, not under `engine/`, and no tick writes it |
 
 `<root-key>` is the SHA-256 hex digest of the resolved checkout root, so two worktrees never share stamps or the lock. The `state.json` record has `schema_version` (integer 1), `module_id`, `root_key`, `attempt_id`, `started_at`, `finished_at`, `cycle_started_at`, `last_success_at`, `last_complete_scan_at`, `status` (`running`, `success`, `degraded`, `failed`, `interrupted`), `failure_count`, `reason_code` (a bounded token, never raw output) and `last_attempt_was_retry`. An unreadable, non-object or unknown-version file counts as absent.
 
+**The decision ledger files (issue 989) add files, not a module.** The ledger runs inside the existing `asks` module: `record_scan` runs before the relay send, and the forward transcript reader and the mirror copy run after it, on the time the module has left. It adds no engine module, timer or wake, and `MODULES` in `engine/registry.py` still lists only `sweep`, `asks` and `coord_watch`. The Coordinator folder (`<Coordinator root>/.dev/decisions/`) holds byte mirrors of the worktree sources, and `Coordinator.jsonl` in it is a registered source: `asks answer`, `asks decided` and the `source_retired` lines of `asks retire-copy --annotate` write to it, and it is read like any other source. Nothing in the ledger code stages, commits or pushes. Its only git calls are the two read shapes `git -C <root> worktree list --porcelain` and `git -C <root> remote get-url origin` (`decision_store.default_git_runner`, checked against `ASK_WORKTREE_GIT` and `ASK_ROOT_GIT` in `asks/policy.py`); `scripts/worktree_cleanup.py` runs `superclaude asks retire-copy` before it removes a worktree, and that command writes only mirrors and `source_retired` lines.
+
 **Due rule** (`schedule.is_due`): a module is due when its state is absent or unusable, when `cycle_started_at` is in the future, when `now - cycle_started_at >= cadence_s - 30`, or when the last attempt ended `failed`, `degraded` or `interrupted` and was not itself a retry. A failing module therefore gets at most two attempts per 300 s cycle.
 
 ## Read-only policies, one per caller
@@ -180,3 +190,7 @@ Decisions the design leaves to the owner. Item 3 is still open; items 1, 2, 4, 5
 6. **D2, a `latest.json` that was not written: answered.** The owner answered keep on 2026-12-13 (relayed by the coordinator in chat): it still counts as `degraded` (`REASON_LATEST` in `sweep/module.py`, set in `SweepModule.output`). No code changed.
 
 Design details still to confirm: the exit codes of `engine tick`, the names `TickBusy`, `is_due`, `ModuleState`, `read_module_state` and `write_module_state`, and the JSON shape of the `engine tick` result. The retry rule per cycle (at most two attempts) and the rule that a `latest.json` that was not written counts as `degraded` are implemented as written, and the owner kept both on 2026-12-13 (items 5 and 6 above).
+
+## The decision ledger
+
+The outstanding-decision ledger (issue 989) keeps the owner's unresolved questions and the owner's own answers in append-only files under `.dev/decisions/`. The record format, the flag reasons, the event ids, the exit tokens of the ledger commands and worked examples are in `docs/reference/decision-ledger.md`; this guide lists only the files the ledger adds to the engine's state. The ledger commands (`outstanding`, `answer`, `decided`, `repair` and `retire-copy`) are on the existing `superclaude asks` group.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- Only docs/developer-guide/sweep-engine.md changed (Contents item 10, seven new rows of "The engine state files" table, one paragraph before "Due rule", and a final section "The decision ledger" that points to docs/reference/decision-ledger.md). No Python file changed; no test reads sweep-engine.md (tests/engine/test_runbook.py reads only sweep-engine-runbook.md).
- THE LESSON OF TASK 20 APPLIES: a documentation claim that does not match the live code is a blocking finding (a false statement in delivered text). Check EVERY factual claim the diff adds against the live code, not against the plan: each path as built by the code (decision_store.py source and Coordinator paths, decisions.lock, copy_mirror, repair evidence naming, MAX_SOURCE_BYTES / MAX_FOLDER_BYTES; decision_ingest.py cursor_path / CURSOR_FOLDER / CURSOR_NAME and the module's `ctx.state_dir / CURSOR_NAME` at module.py ~307; decision_view.py LastShown path, lock name and its only writer; decision_commands.py for which command writes which file), each writer and lock named in the seven rows, the lock wait of 10 s, the statement that the cursor has no lock of its own and is written only while `engine tick` holds tick.lock, the list of writers of Coordinator.jsonl (answer, decided, retire-copy --annotate, and the asks tick module), the statement that MAX_FOLDER_BYTES only warns, the statement that the registry MODULES is unchanged, and the statement that nothing in the ledger code stages, commits or pushes (only read-only git shapes).
- Implementer reports where the code differs from the plan text: the code has two git read shapes (`-C <root> worktree list --porcelain` and `-C <root> remote get-url origin`), the Coordinator lookup makes three calls of those two shapes; the asks tick module also appends to Coordinator.jsonl (for asks of the Coordinator checkout or of no registered worktree, decision_ingest.py ~167-179); nothing in src calls cursor_path() (the module builds the path itself); MAX_FOLDER_BYTES only warns. Judge that the document states what the code does.
- Acceptance contract is the plan text of Task 24: the table lists every new file with its single writer and its lock; the section name docs/reference/decision-ledger.md resolves to the file of Task 4; make lint passes on the edited documents; the document states that the Coordinator folder holds byte mirrors, that Coordinator.jsonl is a registered source, and that nothing in the ledger code stages, commits or pushes.
- Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t24-test.log (tests/asks/test_spec_examples.py plus tests/docs 201 passed, 1 skipped; make lint, sync-dev and verify-sync rc=0; tests/asks plus tests/engine 1405 passed). Do not run make targets.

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
