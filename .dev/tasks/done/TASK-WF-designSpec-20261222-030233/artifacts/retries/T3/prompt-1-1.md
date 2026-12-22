7fc196978a7d58f473453a79d93f7ebd825fb4a0
Review one task for spec compliance.

Task brief: ## Task 3: Add the Coordinator default, holder check and refusal to `ccsession-orca`

Depends on: Task 2

Covers: REQ-925001, REQ-925002

In `src/superclaude/skills/ccsession-tag/ccsession-orca`:
- Add a flag `session_id_given`, initialised with the other flags and set where the `--session-id` and `--session-id=*` arms already set `task_carried` (lines 94-98), so a chosen session id can cancel the rule.
- Insert one block between the end of the plain-tab reopen block (line 191) and `name=""` (line 193). It sets `coord_name` only when all hold: `basename "$(pwd -P)"` equals `Coordinator` exactly (case-sensitive, physical path); `name_carried=0`; `resume_like=0`; `session_id_given=0`; `print_mode=0`; `no_session=0`; `autostart=1`; `ccsession --repo-name` succeeds; `ccsession --check-name "COORD-<repo>"` exits 0. Each call is written as `x=$(...) || x=""` or `rc=0; ... || rc=$?`, because the wrapper runs under `set -e` (line 42). When the rule applies set `ask=0`. A failure of any call skips the rule silently, with no error and no warning.
- When `coord_name` is set, call `ccsession --name-holder "$coord_name"` in the same `rc=0; holder=$(...) || rc=$?` form used at lines 205-208. On exit 0 print the two refusal lines to standard error and `exit 75` before any `exec`: `[ccsession] 'COORD-<repo>' is already running (process <pid>). Not starting a second copy of the same conversation.` then `[ccsession] Go to that terminal, or end process <pid> if it is stale, then start again, or set CCSESSION_NAME or pass --name to use another name.` The hint sits inside the second line, so the message stays two lines (MF8). On exit 1 continue. On exit 2 or any other status print `[ccsession] cannot check whether '<name>' is already running; starting it anyway` to standard error and continue.
- Add one arm `elif [ -n "$coord_name" ]; then name=$coord_name` to the name chain that starts at line 199, after the `name_from_env` arm and before `elif [ "$ask" = 1 ]`. Leave `origin=agent` (line 198) and the `auto` test (line 232) unchanged.

Design source: `./source.md` sections 5.1 to 5.4 and the failure matrix in section 6.

Acceptance criteria:
- In a git repository whose origin is `https://github.com/Org/Repo.git`, a launch of `ccsession-orca` with no arguments in a folder named exactly `Coordinator` starts the fake Claude with `--name COORD-Repo` exactly once and never prints the session-name question; the same launch in `work`, `coordinator` or `Coordinator-2` is unchanged and gets its ordinary automatic name.
- A relaunch resumes the saved conversation: with a saved label `COORD-Repo` and a saved transcript the fake Claude receives `--name COORD-Repo --resume <session id>` (ccsession's existing label rule), and a prompt argument stays the last argument.
- `CCSESSION_NAME`, `--name x`, `-n x`, `--name=x`, `--resume <id>`, `--continue`, `--session-id <id>`, `-p hi`, `--version` and `CCSESSION_AUTOSTART=0` in the Coordinator folder leave the launch exactly as it is today (no `COORD-` in the arguments).
- A live holder of `COORD-Repo` gives exit status 75 and both refusal lines with the holder's process id, and the fake Claude is never started; an unreadable process list prints the warning, exits 0 and starts Claude with `--name COORD-Repo`.
- A repository with no network origin, a folder that is not a git repository, and a 250-character repository name each leave the launch exactly as it is today, with no extra output.
- A tab Orca reopens still reopens its recorded session ahead of the new rule, and the 18 existing callers of `_orca_no_tty` and 38 of `_orca_tty` listed in `./artifacts/codegraph-grounding.md` still pass unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession-orca:191

AC ids (source order):
T3.AC1: In a git repository whose origin is `https://github.com/Org/Repo.git`, a launch of `ccsession-orca` with no arguments in a folder named exactly `Coordinator` starts the fake Claude with `--name COORD-Repo` exactly once and never prints the session-name question; the same launch in `work`, `coordinator` or `Coordinator-2` is unchanged and gets its ordinary automatic name.
T3.AC2: A relaunch resumes the saved conversation: with a saved label `COORD-Repo` and a saved transcript the fake Claude receives `--name COORD-Repo --resume <session id>` (ccsession's existing label rule), and a prompt argument stays the last argument.
T3.AC3: `CCSESSION_NAME`, `--name x`, `-n x`, `--name=x`, `--resume <id>`, `--continue`, `--session-id <id>`, `-p hi`, `--version` and `CCSESSION_AUTOSTART=0` in the Coordinator folder leave the launch exactly as it is today (no `COORD-` in the arguments).
T3.AC4: A live holder of `COORD-Repo` gives exit status 75 and both refusal lines with the holder's process id, and the fake Claude is never started; an unreadable process list prints the warning, exits 0 and starts Claude with `--name COORD-Repo`.
T3.AC5: A repository with no network origin, a folder that is not a git repository, and a 250-character repository name each leave the launch exactly as it is today, with no extra output.
T3.AC6: A tab Orca reopens still reopens its recorded session ahead of the new rule, and the 18 existing callers of `_orca_no_tty` and 38 of `_orca_tty` listed in `./artifacts/codegraph-grounding.md` still pass unchanged.
T3.AC7: Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession-orca:191
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: 7fc196978a7d58f473453a79d93f7ebd825fb4a0
Diff against the start snapshot: diff --git a/src/superclaude/skills/ccsession-tag/ccsession-orca b/src/superclaude/skills/ccsession-tag/ccsession-orca
index d0ad5e979..081cd40a9 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession-orca
+++ b/src/superclaude/skills/ccsession-tag/ccsession-orca
@@ -60,6 +60,7 @@ name_carried=0
 task_carried=0
 no_session=0
 print_mode=0
+session_id_given=0
 task_text=""
 _expect=""
 _dd=0
@@ -93,9 +94,13 @@ for _arg in "$@"; do
     --name=*) name_carried=1 ;;
     --session-id)
       task_carried=1
+      session_id_given=1
       _expect=value
       ;;
-    --session-id=*) task_carried=1 ;;
+    --session-id=*)
+      task_carried=1
+      session_id_given=1
+      ;;
     -p | --print)
       task_carried=1
       print_mode=1
@@ -190,6 +195,42 @@ if [ "$ask_ok" = 1 ] && [ -n "${ORCA_PANE_KEY:-}" ] && [ "$name_from_env" = 0 ];
   fi
 fi
 
+# A launch in a folder named exactly Coordinator (the real folder, case-sensitive)
+# takes the name COORD-<RepoName>, so a relaunch resumes that conversation, and a
+# second live copy of it is refused. It applies only where nothing else names or
+# resumes the session: no name (CCSESSION_NAME, --name), no resume option, no
+# chosen --session-id (a chosen id plus the saved label's resume id would give
+# Claude two session ids), not print mode, not a launch that starts no session,
+# and not CCSESSION_AUTOSTART=0. A prompt does not matter. Every call below is
+# guarded because the script runs under set -e; when any step cannot be done
+# (no network origin, not a git repo, an invalid name) the rule is skipped
+# silently and the launch is exactly as without it.
+coord_name=""
+if [ "$name_carried" = 0 ] && [ "$resume_like" = 0 ] && [ "$session_id_given" = 0 ] &&
+  [ "$print_mode" = 0 ] && [ "$no_session" = 0 ] && [ "$autostart" = 1 ] &&
+  [ "$(basename "$(pwd -P)")" = Coordinator ]; then
+  _repo=$("$CCSESSION" --repo-name 2>/dev/null) || _repo=""
+  if [ -n "$_repo" ] && "$CCSESSION" --check-name "COORD-$_repo" 2>/dev/null; then
+    coord_name="COORD-$_repo"
+  fi
+fi
+if [ -n "$coord_name" ]; then
+  ask=0
+  # Refuse a second live copy of the same conversation. A listing that cannot be
+  # read does not block the launch: warn and start.
+  rc=0
+  holder=$("$CCSESSION" --name-holder "$coord_name" 2>/dev/null) || rc=$?
+  case "$rc" in
+    0)
+      echo "[ccsession] '$coord_name' is already running (process $holder). Not starting a second copy of the same conversation." >&2
+      echo "[ccsession] Go to that terminal, or end process $holder if it is stale, then start again, or set CCSESSION_NAME or pass --name to use another name." >&2
+      exit 75
+      ;;
+    1) : ;;
+    *) echo "[ccsession] cannot check whether '$coord_name' is already running; starting it anyway" >&2 ;;
+  esac
+fi
+
 name=""
 message=""
 # Who chose this launch's name, for the hook's new-session marker (R2.1): a
@@ -198,6 +239,8 @@ message=""
 origin=agent
 if [ "$name_from_env" = 1 ]; then
   name=$env_name
+elif [ -n "$coord_name" ]; then
+  name=$coord_name
 elif [ "$ask" = 1 ]; then
   # The time limit is ccsession's (CCSESSION_ASK_TIMEOUT, default 30); @LIMIT@
   # in the hint becomes that number.

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the bash files are not indexed (graph:empty). Grep floor: the wrapper's dependents are the tests that launch it through the helpers `_orca_no_tty` (18 callers) and `_orca_tty` (38 callers) in tests/unit/test_ccsession_tag.py, listed in artifacts/codegraph-grounding.md; they run in folders named `work`, so the new folder rule does not apply to them. The two flags the block calls (`--repo-name`, `--name-holder`) exist from Tasks 1 and 2. Checked by running real launches in scratch repositories: Coordinator, work, coordinator, Coordinator-2, a prompt, --name/-n/--name=, --resume, --continue, --session-id, -p, --version, CCSESSION_NAME, CCSESSION_AUTOSTART=0, no origin, file origin, a live holder (exit 75), and a failing ps (warning, starts).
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
