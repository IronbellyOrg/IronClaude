2fc1acdeee62985f6d7db8f62f3516570d71169e
Review one task for spec compliance.

Task brief: ## Task 9: Update the watcher design for the reader, the verb and the open decisions

Depends on: Task 8

Change `docs/designs/issue-watcher.md`. In section 10.3 "SLO helper" (line 773) replace the sentences that say the W12 caller "when it is built" takes its input from `read_tail`, and that DC-1 "must first add" a guard: describe `AuditLog.read_history`, the identity guard and its constant, `cycle.slo_report`, and the `issue-watch slo` verb with its exit codes (0, 2, 6) and its `evidence` word. Say in one sentence that `status` keeps `read_tail`, and why (a poller runs it every cycle). Update the file table in section 11 (lines 787 to 789: `audit.py`, `cycle.py`, `cli.py` rows, and "the six verbs" becomes seven), the `audit.py` row in the component table (line 235), the `cli.py` row (line 237) and the "6 verbs" box at line 189. Mark the three owner decisions (who posts, where the reader lives, enable date) as open in the FU-10 row (line 892), with the verb as the plan's default for the second. Keep the status banner of line 3 true: it still says `enabled` ships as `false`.

Acceptance criteria (ids added):
T9.AC1: No sentence of the design still says the SLO caller is future work or that `slo_numbers` is "not a verb".
T9.AC2: Every file and symbol named in the changed text exists in `src/superclaude/cli/issue_watch/` (names checked against the code of Tasks 1, 3, 5 and 7).
T9.AC3: The design does not state any enable date or any decision on who posts the numbers.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: 2fc1acdeee62985f6d7db8f62f3516570d71169e
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 20a898158..afac0e482 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -119,6 +119,7 @@ The Click group is `issue_watch_group`, exposed as `superclaude issue-watch`. Ev
 |---|---|---|---|---|---|
 | `once` | `--dry-run`, `--config <path>` | Non-blocking `flock`, whole cycle | `dispatch.json` (not in dry-run), `audit.jsonl`, `dry-run.json` (dry-run only) | `gh`, `git`, Orca probe, Orca launch (not in dry-run) | 0, 2, 3, 4, 5, 6, 7, 75 |
 | `status` | `--json`, `--config <path>` | None (read-only) | None; no file's mtime changes (FR-021) | None | 0 healthy, 1 unhealthy (age above 900 s, no qualifying cycle, or three bad cycles in a row), 2 config invalid, 6 store unreadable |
+| `slo` | `--json`, `--config <path>` | None (read-only) | None; no file's mtime changes, no audit file is created | None | 0 the report was computed (it is a report, not an alert), 2 config invalid, 6 store unreadable or missing |
 | `check-config` | `--config <path>` | None | None | None | 0 valid, 2 invalid or platform unsupported or network-FS `state_dir` |
 | `init-state` | `--config <path>` | Creates it | Creates `state_dir` (0700), `dispatch.json` (0600), `lock` (0600) | None | 0 created, 2 config or platform, 6 a store already exists or the directory is unwritable |
 | `reset <N> --forfeit-guarantee` | `--config <path>` | Non-blocking `flock` | Removes entry N; appends its `consumed_at` to `consumed_log`; one audit line | None | 0 done, 2 usage (entry not `abandoned`/`unknown`, or flag missing), 6 store, 75 lock held |
@@ -186,7 +187,7 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
                                    |
                                    v
  +-----------------------------  cli.py  ------------------------------+
- | Click group + 6 verbs; maps CycleResult -> sys.exit code; no logic  |
+ | Click group + 7 verbs; maps CycleResult -> sys.exit code; no logic  |
  +---------------------------------------------------------------------+
             |                        |                         |
             v                        v                         v
@@ -232,11 +233,11 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 | `predicates.py` | Frozen dataclasses (`Login`, `DiscoveredIssue`, `LabelEvent`, `IssueSnapshot`, `ProjectItem`, `MarkerEvidence`, `EditEvidence`); pure functions for each Section 3 definition; `CLAIM_MARKER`; `is_intended_owner`; `approval_of(events, ..., snapshot=...) -> ApprovalResult` (takes an `ApproverSnapshot`, not an approver set), `implement_mover_check(events, project_id, snapshot)` (same), `verdict(snapshot, actor_id)` (the one membership function) and the membership types; `eligibility_order(...)` | Any I/O or clock read; every time is a parameter |
 | `record.py` | `Store` Protocol; `FileStore` (load, validate, migrate, save); `Lock` (open with `O_NOFOLLOW`, `flock`, inode check); `Entry` and `StoreDoc` dataclasses; one function per section 7 transition row; `sweep(store, now)`; `day_cap_count(store, now)`; `disabled_present(state_dir)`; `init_state(state_dir, now)` | Run commands; read the wall clock |
 | `launch.py` | `ORCA_AGENT` constant; `build_claim_prompt(n)`; `find_orca(runner, which)`; `parse_origin(url)`; `check_origin(runner, worktree, timeout)`; `Launcher` Protocol; `OrcaLauncher.launch(...) -> LaunchOutcome` | Write state (it returns an outcome; the cycle writes) |
-| `audit.py` | `AuditLog.append(line)` (one `os.write` on an `O_APPEND` fd), `AuditLog.rotate_if_needed()` (called only by a lock holder), `AuditLog.read_tail(budget_bytes) -> AuditTail` (a read-only, lock-free tail reader over `audit.jsonl` and `audit.jsonl.1`, bounded by `STATUS_TAIL_BYTES`), `stderr_fallback(line)`; the `REASONS` frozenset with kind and exit per reason; line builders `cycle_line(...)`, `decision_line(...)`, `warning_line(...)` | Contain issue text (the builders accept only typed scalar fields) |
-| `cycle.py` | `Config` and `load_config`; `validate_approvers`; `Clock` Protocol and `SystemClock`; `Deadline` (240 s, 5 s floor, 120 s launch cutoff); `run_cycle(deps, dry_run) -> CycleResult`; `resolve_exit`; `status_report(store, audit, now)`; the pure reducers `classify_cycle`, `cycle_streak` (the three-bad-cycles rule of `status`), `shadow_acceptance` (the W6 shadow-run check) and the NFR-013 reducer `slo_numbers(lines, store, now)` | Call `subprocess` directly |
-| `cli.py` | `issue_watch_group` and its verbs; builds the real `Deps` (runner, store, launcher, clock); prints `status`; translates `CycleResult.exit_code` to `sys.exit` | Business logic |
+| `audit.py` | `AuditLog.append(line)` (one `os.write` on an `O_APPEND` fd), `AuditLog.rotate_if_needed()` (called only by a lock holder), `AuditLog.read_tail(budget_bytes) -> AuditTail` (a read-only, lock-free tail reader over `audit.jsonl` and `audit.jsonl.1`, bounded by `STATUS_TAIL_BYTES`), `AuditLog.read_history(budget_bytes) -> AuditTail` (the same reader over `audit.jsonl` and `audit.jsonl.1` to `.4`, bounded by `HISTORY_TAIL_BYTES`; both walk the files through one private method that skips a file whose `st_dev` and `st_ino` were already read), `stderr_fallback(line)`; the `REASONS` frozenset with kind and exit per reason; line builders `cycle_line(...)`, `decision_line(...)`, `warning_line(...)` | Contain issue text (the builders accept only typed scalar fields) |
+| `cycle.py` | `Config` and `load_config`; `validate_approvers`; `Clock` Protocol and `SystemClock`; `Deadline` (240 s, 5 s floor, 120 s launch cutoff); `run_cycle(deps, dry_run) -> CycleResult`; `resolve_exit`; `status_report(store, audit, now)`; the pure reducers `classify_cycle`, `cycle_streak` (the three-bad-cycles rule of `status`), `shadow_acceptance` (the W6 shadow-run check) and the NFR-013 reducer `slo_numbers(lines, store, now)` with its reader `slo_report(store, audit, now)` | Call `subprocess` directly |
+| `cli.py` | `issue_watch_group` and its verbs; builds the real `Deps` (runner, store, launcher, clock); prints `status` and `slo`; translates `CycleResult.exit_code` to `sys.exit` | Business logic |
 
-`slo_numbers` lives in `cycle.py` because NFR-014 fixes the module list; it is a pure reducer and needs no extra verb (the spec asks for "a helper", not a command).
+`slo_numbers` lives in `cycle.py` because NFR-014 fixes the module list; it is a pure reducer. Its reader `slo_report` and the read-only verb `slo` (issue 820) read the audit files and print the four numbers (section 10.3).
 
 ### 5.3 Dependency rules (NFR-014)
 
@@ -408,7 +409,7 @@ Orca probe calls (`skills list --json`) and `git` calls do not use the GitHub al
 | `state_dir/` | 0700 | `init-state` (`os.makedirs(mode=0o700)`, then `os.chmod` to defeat umask) | none | all verbs |
 | `dispatch.json` | 0600 | `init-state` | `once` (not dry-run), `reset` | `once`, `status`, `reset` |
 | `lock` | 0600 | `init-state` (`O_CREAT \| O_EXCL \| O_NOFOLLOW`) | nobody (only `flock`ed) | `once`, `reset` |
-| `audit.jsonl`, `.1`..`.4` | 0600 | first append (`O_CREAT \| O_APPEND`, mode 0600) | every exit of `once` and `reset` | `status`, the SLO reducer |
+| `audit.jsonl`, `.1`..`.4` | 0600 | first append (`O_CREAT \| O_APPEND`, mode 0600) | every exit of `once` and `reset` | `status`, `slo` |
 | `dry-run.json` | 0600 | first dry-run | `once --dry-run` only | `once --dry-run` only |
 | `DISABLED` | operator's choice | operator (`touch`) | nobody | `once`, `status` |
 
@@ -772,7 +773,14 @@ A line whose `exit` is not exactly an integer, or whose `dry_run` is not exactly
 
 ### 10.3 SLO helper
 
-`cycle.slo_numbers(lines: Iterable[dict], doc: StoreDoc, now) -> SloNumbers` reduces `audit.jsonl.4` to `audit.jsonl` (oldest first) plus the store to NFR-013's four numbers: (a) p95 of the `launched` decision `ts` minus its `approved_at`; (b) share of exit-0 cycle lines over 7 days, excluding `disabled`, `not_enabled` and `dry_run`; (c) share of `launched` entries that reached `claimed` before `lease_expires_at`; (d) count of `stale` entries. It is a library function with a fixture test, not a verb (no verb was specified). The W12 caller, when it is built, takes its input from the shared reader `AuditLog.read_tail` (section 10.2), which opens only `audit.jsonl` and `audit.jsonl.1`; reaching `audit.jsonl.2` to `.4` and a budget above `STATUS_TAIL_BYTES` is part of that change. Design constraint DC-1: the race argument of the reader needs a budget below `ROTATE_BYTES`, so the W12 caller, which will use a larger budget, must first add a handle-identity comparison (`st_dev` and `st_ino` of the two open handles) or an equivalent guard.
+`cycle.slo_numbers(lines: Iterable[dict], doc: StoreDoc, now) -> SloNumbers` reduces `audit.jsonl.4` to `audit.jsonl` (oldest first) plus the store to NFR-013's four numbers: (a) p95 of the `launched` decision `ts` minus its `approved_at`; (b) share of exit-0 cycle lines over 7 days, excluding `disabled`, `not_enabled` and `dry_run`; (c) share of `launched` entries that reached `claimed` before `lease_expires_at`; (d) count of `stale` entries. It is a pure reducer with a fixture test. Issue 820 (W12, FU-10) added its reader and a verb:
+
+- `AuditLog.read_history(budget_bytes=HISTORY_TAIL_BYTES) -> AuditTail` reads `audit.jsonl` and `audit.jsonl.1` to `.4` and returns the lines oldest first, under the same rules as `read_tail` (section 10.2): read-only, lock-free, plain `open(..., "rb")`, no gap bridged when a file was cut, `OSError` becomes `read_error`. `HISTORY_TAIL_BYTES` is the whole rotation set (five files of `ROTATE_BYTES`) plus 1 MiB, 27262976 bytes.
+- Design constraint DC-1 (the race argument of the reader needed a budget below `ROTATE_BYTES`) is met by a handle-identity guard: `read_tail` and `read_history` walk the files through one private method that keeps every handle open and skips a file whose `(st_dev, st_ino)` equals one already read. A rotation between two `open` calls then cannot count a line twice, and a budget above `ROTATE_BYTES` is safe.
+- `cycle.slo_report(store, audit, now) -> dict` reads the store first (a `StoreError` is raised before any audit file is opened), then `read_history`, and returns the four numbers with `window_days`, `lines_read`, `skipped_lines`, `files_read`, `oldest_line_ts`, `evidence` and `read_error`: typed scalars and file names only. `evidence` is `error` when the reader set `read_error`, else `missing` when no audit file was read, else `limited` when the budget cut a file before its start, else `complete`. `window_days` is the window of (b) only: (a) and (c) use every launched line that was read.
+- `superclaude issue-watch slo [--json]` prints that report. It is read-only like `status` (no lock, no write, no audit file created). It exits 0 whenever the report was computed, 2 for an invalid configuration and 6 for a missing or unreadable store: it is an operator report and not an alert sink.
+
+`status` keeps `read_tail` with its small budget, because a poller runs it every cycle. Who posts the numbers, whether a `status` field replaces the verb, and the first live enable date are open owner decisions (FU-10, section 16).
 
 ## 11. Files to create or change
 
@@ -784,9 +792,9 @@ A line whose `exit` is not exactly an integer, or whose `dry_run` is not exactly
 | `.../issue_watch/predicates.py` | Pure eligibility checks (approval, owner, unchanged, project, marker window) |
 | `.../issue_watch/record.py` | `Store` Protocol, schema, migrations, transitions, lock, atomic save |
 | `.../issue_watch/launch.py` | `Launcher` Protocol, `find_orca`, `parse_origin`, `build_claim_prompt`, `launch_argv`, outcome parse, `ORCA_AGENT` |
-| `.../issue_watch/audit.py` | `REASONS`, line builders, `AuditLog` append and rotation, stderr fallback |
-| `.../issue_watch/cycle.py` | `Clock` Protocol, `Deadline`, `run_cycle`, `slo_numbers` |
-| `.../issue_watch/cli.py` | click group `issue_watch_group` and the six verbs; exit-code mapping only |
+| `.../issue_watch/audit.py` | `REASONS`, line builders, `AuditLog` append and rotation, the readers `read_tail` and `read_history`, stderr fallback |
+| `.../issue_watch/cycle.py` | `Clock` Protocol, `Deadline`, `run_cycle`, `slo_numbers`, `slo_report` |
+| `.../issue_watch/cli.py` | click group `issue_watch_group` and the seven verbs; exit-code mapping only |
 | `src/superclaude/cli/main.py` | Two lines after line 561, same pattern as `reflect_group` (lines 559 and 561) |
 | `tests/issue_watch/__init__.py`, `conftest.py` | Package marker (C14); `FakeRunner`, `FakeClock`, `FakeLauncher`, `tmp_state` fixtures |
 | `tests/issue_watch/test_{runner,github,predicates,record,launch,audit,cycle,cli}.py` | One file per module |
@@ -889,7 +897,7 @@ The implementer records each UNVERIFIED answer in the matching `_assumed_shape`
 | FU-7 | Revisit D1 and D2 (D2 was revised twice: 2026-11-14 claim at its default level, then 2026-11-17 claim-only again, with a coordinator handoff) | spec section 2 conditions |
 | FU-8 | Automatic `--retry-launch`: built as W11 (issue 819, T-14 and T-15), behind `launch.AUTO_RETRY_ALLOWED`, which is False; the live test steps U1 to U12 have not been run | C20 argv confirmed in FU-1; the gate opens only by a reviewed commit after the live test |
 | FU-9 | The role check is built (issue 753; T14). What is left: confirm that the token of every watcher host can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential, on 2026-12-03; `docs/designs/issue-watcher-setup.md` section 3.6) | before `approver_roles` is set to `"on"` on a host |
-| FU-10 | SLO review with `slo_numbers` | after 7 days live |
+| FU-10 | SLO review with the `issue-watch slo` verb (reader built, issue 820). Open owner decisions: who posts the numbers; where the reader lives (the verb is the plan's default, a `status` field is the other option); the first live enable date | after 7 days live |
 | FU-11 | Tombstone bound for `entries` | store above 1 MiB |
 | FU-12 | Local-filesystem allow-list for `state_dir` | per-host facts gathered |
 
@@ -917,7 +925,7 @@ All criteria run under `uv run pytest tests/issue_watch/` with fakes or PATH stu
 | AC-14 | Every exit writes a schema-valid audit line or the stderr fallback; rotation keeps 4 files | FR-020, NFR-006 |
 | AC-15 | Shared-input failures map to exits 2, 3, 5, 6, 7 with the precedence 2, 6, 7, 5, 3, 4 | FR-022, NFR-007 |
 | AC-16 | Origin mismatch exits 2; parity table agrees with `origin_repo.py` | FR-025, NFR-003 |
-| AC-17 | Each verb's exit codes match section 4; `check-config` and `status` write nothing | FR-026, FR-021 |
+| AC-17 | Each verb's exit codes match section 4; `check-config`, `status` and `slo` write nothing | FR-026, FR-021 |
 | AC-18 | Rate limit persists `next_permitted_at`, clamps to 3600 s, and `reset --rate-limit` clears it | FR-028 |
 | AC-19 | A sleeping stub ends with `gh_timeout`; no launch starts after 120 s | FR-029, NFR-008 |
 | AC-20 | Argv prefix scan: only G1 to G7, `--method GET`, no upstream name | NFR-002, NFR-003 |


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes one document, docs/designs/issue-watcher.md. No code symbol changed. The names the changed text uses and where they are defined: AuditLog.read_history and AuditLog._read_chain and HISTORY_TAIL_BYTES in src/superclaude/cli/issue_watch/audit.py, cycle.slo_report in src/superclaude/cli/issue_watch/cycle.py, the `slo` verb in src/superclaude/cli/issue_watch/cli.py:256. HISTORY_TAIL_BYTES evaluates to 27262976 (orchestrator ran the import).
The orchestrator also changed, beyond the places the task names, four lines that would otherwise contradict the new text: the verb table of section 4.1 (a new `slo` row), the section 5.2 note under the component table (it said slo_numbers "needs no extra verb"), the audit-files table row at line 411 (readers `status`, `slo`) and AC-17 (`check-config`, `status` and `slo` write nothing).
Orchestrator check: a grep of the document finds no remaining "not a verb", "no verb was specified", "when it is built", "needs no extra verb", "must first add", "six verbs", "6 verbs" or "future work". Line 3 (the status banner saying `enabled` ships as `false`) is untouched. The FU-10 text the task asked for is in section 16; the later plan task 11 adds the DEFERRED wording to the same row, so it is not expected in this task.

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
