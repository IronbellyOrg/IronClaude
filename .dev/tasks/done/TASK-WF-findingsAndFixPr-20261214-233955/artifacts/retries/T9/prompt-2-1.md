cec8b576016d8e2e41faaf7984a3f082552f71c3
Review one task for spec compliance.

Task brief: ## Task 9: Rewrite the ledger guide for the 7-day rule

Depends on: Task 3

Edit `docs/user-guide/run-ledger.md`. Replace the sentence in the bullet beginning "It is rebuilt from scratch every time" that says "No age cutoff exists ... so the owner can decide on a cutoff" with the rule: each built entry carries `last_active_at` (the latest of the Run's `updated_at` and its Tasks' `created_at` and `completed_at`); the sweep leaves out a Run idle for more than 7 days unless it holds a live worktree or was just added by the hook; an entry without the field follows the `stale_open_tasks_only` flag; and the plain sentence "A Run idle for more than 7 days drops out of sweep reports even with unfinished Tasks". Also update the list of why a Run is kept so it does not promise that a Run with an old unfinished Task stays in the sweep, mention that the sweep header counts the Runs left out, and update the `--dry-run` sentence. Check `docs/user-guide/orchestrator-mode.md` (the `--run` row of the options table, about line 53, and the sweep section that says which Runs it reads); change it only where it describes the ledger fallback as taking every ledger Run.

Acceptance criteria:
- `docs/user-guide/run-ledger.md` no longer contains the sentence "No age cutoff exists", states the 7-day rule, the two exceptions, the fallback for entries without `last_active_at`, and the consequence sentence above.
- `docs/user-guide/orchestrator-mode.md` is changed only if it described the fallback, and says the same thing as the ledger guide when it is.
- `uv run pytest tests/docs tests/sweep tests/run_ledger -q` passes; `make lint` passes.
Global constraints: 
- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).
Start sha: cec8b576016d8e2e41faaf7984a3f082552f71c3
Diff against the start snapshot: diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index 1d9f698ff..a739888dc 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -50,7 +50,7 @@ superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <di
 
 | Option | Default | Meaning |
 |---|---|---|
-| `--run <id>` | the Run bound to this terminal; with none bound, the Runs of the [Run ledger](run-ledger.md) | An Orca Run id (`run_` plus 12 lowercase hex digits). Repeat for several Runs. With no `--run` and no bound Run, the sweep reads the Run ids from the Run ledger (no Orca call for that) and says so in the report header. It stops, with exit `2` and a message ending `run "superclaude sweep ledger" first`, only when no usable ledger exists. |
+| `--run <id>` | the Run bound to this terminal; with none bound, the Runs of the [Run ledger](run-ledger.md) | An Orca Run id (`run_` plus 12 lowercase hex digits). Repeat for several Runs. With no `--run` and no bound Run, the sweep reads the Run ids from the Run ledger (no Orca call for that), leaves out the Runs idle for more than 7 days unless one holds a live worktree or was just added by the hook (an entry written before the cutoff existed follows its old stale flag; see [Run ledger](run-ledger.md)), and says so in the report header, with how many it left out. It stops, with exit `2` and a message ending `run "superclaude sweep ledger" first`, only when no usable ledger exists. |
 | `--window <N>h\|<N>d` | `6h` | How far back a session counts as active (at most `720h` or `30d`). Open Tasks, questions and unread reports are listed whatever their age. |
 | `--root <dir>` | the checkout above the current folder | The checkout root; it must hold `.git`. It also decides which project is read. |
 | `--output <dir>` | `<root>/.dev/sweeps/` | That folder or one below it. |
diff --git a/docs/user-guide/run-ledger.md b/docs/user-guide/run-ledger.md
index cd98ef036..1d630431c 100644
--- a/docs/user-guide/run-ledger.md
+++ b/docs/user-guide/run-ledger.md
@@ -10,9 +10,10 @@ Source issue: IronbellyOrg/IronClaude#895. The schedule and the hook registratio
 - File: `${XDG_STATE_HOME:-~/.local/state}/superclaude/run-ledger.json`. Use `--ledger <path>` or the environment variable `SUPERCLAUDE_RUN_LEDGER` to point somewhere else. It is never written inside a repository, so there is nothing to stage or ignore.
 - A Run is kept when any one of these holds (the legacy Run `run_legacy_local` is always left out):
   - a worker of the Run used a worktree that Orca still lists, the main checkout included;
-  - the Run has a Task whose status is not `completed`, `failed` or `cancelled`;
+  - the Run has a Task whose status is not `completed`, `failed` or `cancelled` (the file lists it, but the sweep still leaves it out when it has been idle for more than 7 days, see the cutoff below);
   - the Run was created since the previous build (24 hours back when there is no readable previous ledger).
-- It is rebuilt from scratch every time, so a settled Run drops out on the next build. No age cutoff exists: a Run held in only by an old `ready` or `blocked` Task stays until that Task is settled. `superclaude sweep ledger --dry-run` prints how many Runs are in that state, so the owner can decide on a cutoff.
+- It is rebuilt from scratch every time, so a settled Run drops out on the next build. The file still lists every Run that meets a rule above, however old; the 7-day cutoff below is applied when the sweep reads it. `superclaude sweep ledger --dry-run` prints how many Runs are held in only by an old `ready` or `blocked` Task (the count `open_task_stale_7d_only`).
+- **7-day cutoff.** Each Run the build lists carries `last_active_at`: the latest of the Run's `updated_at` and its Tasks' `created_at` and `completed_at` (the Run's `created_at` when it has no `updated_at`). When the sweep takes its Run ids from the ledger (no `--run`, no bound Run), it leaves out a Run whose `last_active_at` is more than 7 days old, unless the Run holds a live worktree or was just added by the hook (`hook_added`). So a Run created 30 days ago and last active 5 days ago is swept, and a Run created 15 days ago and last active 10 days ago is not. An entry written before this field existed has no `last_active_at`; it is left out only when it is held in by old `ready` or `blocked` Tasks alone, as before. The sweep header says how many Runs the cutoff left out ("N Runs idle over 7 days left out"). A Run idle for more than 7 days drops out of sweep reports even with unfinished Tasks. The live-worktree check runs only for Runs not already held in by an unfinished Task or by the 24-hour rule, so a Run held in by an unfinished Task alone is judged by its age even when one of its workers is still running. `--run <id>` is never cut: a Run you name is always read.
 - Safe failure: on any Orca failure, or on a result that looks broken (no worktrees listed, no Runs listed while a ledger exists, or zero Runs kept while the old ledger had Runs and a Run is under 24 hours old), the old ledger is left untouched, one reason starting `orca-failure:` or `implausible:` goes to stderr, and the exit code is 1. Exit 2 is a usage error and exit 3 is a lock timeout. `--accept-empty` overrides only the zero-Runs check.
 - `superclaude sweep ledger --add <run_id>` appends one Run to the existing ledger at once, with no Orca call. The hook below uses it.
 - The ledger file also holds one more field, `last_scan_at`: the time of the last complete ask scan, written by `superclaude asks relay` (master only; see [Ask relay](orchestrator-mode.md#ask-relay)). `--check` writes it only when it finds nothing to relay, and `--send` writes it after a complete scan; a scan whose payload has no usable root counts as coverage unknown and writes nothing. It is absent until the first scan, a rebuild carries it over, and the relay never creates a ledger just to hold it (with no readable ledger the time is not recorded). The sweep report reads it to show whether the ask safety net has lapsed.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index ebfd607fb..a739888dc 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -50,7 +50,7 @@ superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <di
 
 | Option | Default | Meaning |
 |---|---|---|
-| `--run <id>` | the Run bound to this terminal; with none bound, the Runs of the [Run ledger](run-ledger.md) | An Orca Run id (`run_` plus 12 lowercase hex digits). Repeat for several Runs. With no `--run` and no bound Run, the sweep reads the Run ids from the Run ledger (no Orca call for that), leaves out the Runs idle for more than 7 days unless one holds a live worktree (see [Run ledger](run-ledger.md)), and says so in the report header, with how many it left out. It stops, with exit `2` and a message ending `run "superclaude sweep ledger" first`, only when no usable ledger exists. |
+| `--run <id>` | the Run bound to this terminal; with none bound, the Runs of the [Run ledger](run-ledger.md) | An Orca Run id (`run_` plus 12 lowercase hex digits). Repeat for several Runs. With no `--run` and no bound Run, the sweep reads the Run ids from the Run ledger (no Orca call for that), leaves out the Runs idle for more than 7 days unless one holds a live worktree or was just added by the hook (an entry written before the cutoff existed follows its old stale flag; see [Run ledger](run-ledger.md)), and says so in the report header, with how many it left out. It stops, with exit `2` and a message ending `run "superclaude sweep ledger" first`, only when no usable ledger exists. |
 | `--window <N>h\|<N>d` | `6h` | How far back a session counts as active (at most `720h` or `30d`). Open Tasks, questions and unread reports are listed whatever their age. |
 | `--root <dir>` | the checkout above the current folder | The checkout root; it must hold `.git`. It also decides which project is read. |
 | `--output <dir>` | `<root>/.dev/sweeps/` | That folder or one below it. |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T9.AC2 at=docs/user-guide/orchestrator-mode.md:53 anchor=src/superclaude/cli/sweep/ledger.py:112 chk=n,y,n,n family=doc-parity fix=in the --run row say "unless one holds a live worktree or was just added by the hook" first=A1 origin=new: the row names only the live-worktree exception, but entry_recent also keeps hook_added entries (ledger.py:112) and run-ledger.md:16 lists both
Saved-probe re-check hit locations (may be empty): docs/user-guide/orchestrator-mode.md:53
docs/user-guide/run-ledger.md:16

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
