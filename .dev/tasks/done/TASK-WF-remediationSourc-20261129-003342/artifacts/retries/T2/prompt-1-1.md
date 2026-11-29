c7262e734da7636c0355779804c7bd146ad35af4
Review one task for spec compliance.

Task brief: ## Task 2: Replace the refusal branch in src/superclaude/skills/ccsession-tag/ccsession so only exit 1 with a reason is a refusal

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/ccsession`, function `setup_shim`, the lines 1201-1208 currently read `_upstream_rc=0`, then `_upstream_problem=$(python3 "$CCSESSION_MODELS" shim-upstream-check "$ANTHROPIC_BASE_URL" "${CC_SHIM_BASE_PORT:-4010}") || _upstream_rc=$?`, then `if [ "$_upstream_rc" = 1 ]; then` followed by two `echo ... >&2` lines and `exit 1`, then `fi`. Change only the `if` line and add an `elif` branch, exactly as in this diff (the lines `_upstream_rc=0` and the `$(...) ||` assignment stay as they are):

```diff
-  if [ "$_upstream_rc" = 1 ]; then
+  # A refusal is exit 1 with the reason on stdout. Any other failure, or exit 1
+  # with no reason (a crash: a traceback also exits 1), is not a refusal.
+  if [ "$_upstream_rc" = 1 ] && [ -n "$_upstream_problem" ]; then
     echo "[ccsession] ERROR: $_upstream_problem; refusing to start a shim that forwards to another shim" >&2
     echo "[ccsession] Set ANTHROPIC_BASE_URL to the gateway: check $CCSESSION_ENV_FILE and ~/.env" >&2
     exit 1
+  elif [ "$_upstream_rc" != 0 ]; then
+    echo "[ccsession] ERROR: the shim upstream check failed (helper exit $_upstream_rc${_upstream_problem:+, output: $_upstream_problem}); not starting a shim" >&2
+    echo "[ccsession] Check ANTHROPIC_BASE_URL and CC_SHIM_PORT (env file: $CCSESSION_ENV_FILE); any error above comes from the check itself" >&2
+    exit 1
   fi
```

The failure message must not print the gateway URL (a URL can carry credentials). Both new branches are safe under `set -e` (`if` and `elif` conditions are exempt). Do not redirect the helper's stderr. Do not change `models.py`.

Acceptance criteria:
- T2.AC1: `bash -n src/superclaude/skills/ccsession-tag/ccsession` prints nothing, and `git diff --stat` shows `src/superclaude/skills/ccsession-tag/ccsession` as the only changed file under `src/` (about 7 added lines and 1 changed line).
- T2.AC2: `uv run pytest tests/unit/test_ccsession_tag.py -k "upstream_check_is_not_a_refusal or genuine_refusal or refuses_a_shim_address" -v` now passes for every row, including the six rows that failed in Task 1; the output is saved to `./artifacts/t2-green.log`.
- T2.AC3: Positive witness against the real launcher, saved to `./artifacts/t2-replays.txt`: with a temp HOME, a fake `claude` and `env -i PATH="$PATH"` plus `HOME`, `CLAUDE_BIN`, `ANTHROPIC_BASE_URL=http://gateway.example:4000/cli`, `ANTHROPIC_AUTH_TOKEN=probe-sentinel`, `CC_SHIM_SCRIPT=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `CCSESSION_MODELS_REFRESH=0`, `AIDEV_AI_DEFAULTS_PATH=/nonexistent/ccsession-test/defaults.sh` (so the host defaults file cannot switch tier mode on, M-5) and `CC_SHIM_PORT=abc`, running `src/superclaude/skills/ccsession-tag/ccsession --shim work` exits 1, prints `[ccsession] ERROR: the shim upstream check failed (helper exit 1)` and does not print `refusing to start a shim` or `Starting model-alias shim`; the same run with `ANTHROPIC_BASE_URL='http://[::1/cli'` and `CC_SHIM_PORT=4010` behaves the same; and the same run with `ANTHROPIC_BASE_URL=http://127.0.0.1:4013` and `CC_SHIM_PORT=4010` still prints `[ccsession] ERROR: http://127.0.0.1:4013 is a ccsession shim address (port 4013), not the gateway; refusing to start a shim that forwards to another shim` and exits 1. Use a temporary directory for HOME and remove it afterwards.

(AC ids: T2.AC1 to T2.AC3)
Global constraints: ## Constraints

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py` and do not touch the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, `ccsession` port loop).
- Do not define a second function named `_launch_env`: one already exists at `tests/unit/test_ccsession_tiers.py` line 391 with five callers. The sibling `os.environ.copy()` uses elsewhere in the test files are out of scope (a follow-up issue is filed by the owner).
- Put every statement of new Python test code on its own line (no `a; b`), because the repo's ruff selects E, F, I, N, W and TID and rejects semicolon-joined statements.
- The allowed list for `_real_launch` starts with PATH only (plus the explicit settings the helper already sets and `CCSESSION_MODELS_REFRESH`); widen it only by a named variable when a named test goes red, citing the test and the variable's reader.
- Keep the refusal text, its two stderr lines and its `exit 1` unchanged; keep the helper's stderr visible (no redirect at the `shim-upstream-check` call). A reason counts as non-empty by the plain `-n` test on the helper's output, so a whitespace-only reason is a reason (M-6); record that decision in the pull request body.
- The 30 repeat runs of the tier test file named in the issue are the owner step at the end of this plan (M-1), run in CI once a pull request is open. It is not a task, because `/sc:implement` cannot finish a task that needs a pull request while none exists; the owner records its result in the issue. If the fix for issue 352 (pull request 908) already explains the earlier failures, the owner says so in the pull request and keeps the run count at one batch.
- The pipeline-hardening closure stays recorded as blocked: the positive witness in Task 2 and an off-path review (`/sc:reflect --mode post`, which must include dirty and staged work) are the proofs still owed.
Start sha: c7262e734da7636c0355779804c7bd146ad35af4
Diff against the start snapshot: diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index 1ee3aec2c..fb96c2f21 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -1201,10 +1201,16 @@ setup_shim() {
   _upstream_rc=0
   _upstream_problem=$(python3 "$CCSESSION_MODELS" shim-upstream-check \
     "$ANTHROPIC_BASE_URL" "${CC_SHIM_BASE_PORT:-4010}") || _upstream_rc=$?
-  if [ "$_upstream_rc" = 1 ]; then
+  # A refusal is exit 1 with the reason on stdout. Any other failure, or exit 1
+  # with no reason (a crash: a traceback also exits 1), is not a refusal.
+  if [ "$_upstream_rc" = 1 ] && [ -n "$_upstream_problem" ]; then
     echo "[ccsession] ERROR: $_upstream_problem; refusing to start a shim that forwards to another shim" >&2
     echo "[ccsession] Set ANTHROPIC_BASE_URL to the gateway: check $CCSESSION_ENV_FILE and ~/.env" >&2
     exit 1
+  elif [ "$_upstream_rc" != 0 ]; then
+    echo "[ccsession] ERROR: the shim upstream check failed (helper exit $_upstream_rc${_upstream_problem:+, output: $_upstream_problem}); not starting a shim" >&2
+    echo "[ccsession] Check ANTHROPIC_BASE_URL and CC_SHIM_PORT (env file: $CCSESSION_ENV_FILE); any error above comes from the check itself" >&2
+    exit 1
   fi
   # Find a usable port: reuse a shim with this session's settings and code.
   # Never stop another shim: sessions may be attached to it even when no

Codegraph context
index_state=fresh checked_at=2026-11-29T00:40:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-879 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed branch sits inside the bash function setup_shim, which is not indexed (bash is not a codegraph language), so Q2b ran on the Grep floor. Grep for the helper subcommand name finds one consumer of shim-upstream-check in the launcher (this branch) and one pinned test of the refusal text, tests/unit/test_ccsession_tag.py test_launch_refuses_a_shim_address_as_upstream, which passes unchanged (see ./artifacts/t2-green.log). The README documents only the refusal, which is unchanged.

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
