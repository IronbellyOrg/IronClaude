d76d88b6ccf097bc32ef7f3ea7327c397f8ebc17
Review one task for spec compliance.

Task brief: ## Task 6: Replace the profile-lookup branch in src/superclaude/skills/ccsession-tag/ccsession so only exit 3 is an unknown profile

Depends on: Task 5

In `src/superclaude/skills/ccsession-tag/ccsession`, function `apply_profile`, lines 1393 to 1397 currently read `if ! _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE"); then`, then `echo "ccsession: unknown profile '$PROFILE'" >&2`, then the `echo "Valid profiles: $(python3 "$CCSESSION_MODELS" profiles | cut -d$'\x1f' -f1 | paste -sd, - | sed 's/,/, /g'), plus any in $CCSESSION_PROFILES_DIR" >&2` line, then `exit 2`, then `fi`. Replace those five lines by the block below; the two `echo` lines of the unknown-profile case and its `exit 2` stay byte for byte as they are, and the `while IFS='=' read ... done <<< "$_resolved"` loop that follows is untouched. The helper `resolve` (`models.py` lines 850 to 859 and 915 to 916) returns 0 for a known profile and exactly 3 for an unknown one, so any other non-zero exit is a failed lookup.

```bash
    _resolve_rc=0
    _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE") || _resolve_rc=$?
    if [ "$_resolve_rc" = 3 ]; then
      echo "ccsession: unknown profile '$PROFILE'" >&2
      echo "Valid profiles: $(python3 "$CCSESSION_MODELS" profiles | cut -d$'\x1f' -f1 | paste -sd, - | sed 's/,/, /g'), plus any in $CCSESSION_PROFILES_DIR" >&2
      exit 2
    elif [ "$_resolve_rc" != 0 ]; then
      echo "ccsession: the profile lookup failed (helper exit $_resolve_rc${_resolved:+, output: $_resolved}); not starting" >&2
      echo "ccsession: any error above comes from the lookup itself" >&2
      exit 1
    fi
```

A failed lookup exits 1 and an unknown profile keeps exit 2 (the same split as the shim check of pull request 934); the failure message names no profile list and no URL; the helper's stderr stays visible (no redirect); both new conditions are safe under `set -e` (the capture sits in an `||` list and `if` and `elif` conditions are exempt). Do not edit `models.py` and do not touch `apply_tier_selection`.

Acceptance criteria (ids):
T6.AC1: `bash -n src/superclaude/skills/ccsession-tag/ccsession` prints nothing, and `git diff --stat` shows `src/superclaude/skills/ccsession-tag/ccsession` as the only changed file under `src/` (about 7 added lines and 1 changed line).
T6.AC2: `uv run pytest tests/unit/test_ccsession_tag.py -k "failed_profile_lookup or exit_three or renamed_profiles or unknown_profile or local_addon_that_others_can_write" -q --tb=line -p no:cacheprovider` passes for every row, including the 4 rows that failed in Task 5; the existing real-helper unknown-profile tests (`test_renamed_profiles_are_rejected` and `test_help_and_unknown_profile_list_data_profiles`, plus the test that asserts `unknown profile 'loose'`) still pass; the output is saved to `./artifacts/t6-green.log` (credential count 0).
T6.AC3: A real-launcher replay saved to `./artifacts/t6-replays.txt` (use a temporary directory for HOME, remove it afterwards): `env -i PATH="$PATH" HOME=<temp> CCSESSION_MODELS_REFRESH=0 AIDEV_AI_DEFAULTS_PATH=/nonexistent/ccsession-test/defaults.sh src/superclaude/skills/ccsession-tag/ccsession --profile nope` (K7: a workspace that has the tier defaults file would otherwise print `--profile is not used in this workspace` and exit 2 before the unknown-profile text) still prints `ccsession: unknown profile 'nope'` followed by the `Valid profiles:` line and exits 2. A real crash of `resolve` cannot be provoked from outside (`load()` falls back to a built-in minimum), so the stub rows of Task 5 carry that case; say so in the file.
Global constraints: - Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under the `.claude/` folder.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py`, the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, the `ccsession` port loop), `tests/unit/test_install_ccsession.py` or any other test file. Do not change `_real_launch` in `tests/unit/test_ccsession_tiers.py` (already fixed by pull request 934). Do not define a second function named `_launch_env` (one exists at `tests/unit/test_ccsession_tiers.py` line 398). Do not touch the other `|| exit 2` calls in `apply_tier_selection` of `ccsession`. The `user:password` echo of a crashed `urlsplit` in `models.py` and the sibling copies in `tests/unit/test_install_ccsession.py` are separate follow-ups that the owner decides on: not in this plan.
- Put every statement of new Python test code on its own line (no `a; b`): the repo's ruff selects E, F, I, N, W and TID. After editing a test file run `uvx --offline ruff@0.15.20 format <that file by name>` (ruff 0.15.20 is the version CI pins; `uv run ruff` resolves to 0.17.3 here; never `format src/ tests/`). Use `uv run` for all Python; never `python -m`, `pip install` or a bare `python` or `python3` command.
- Credential safety (a lesson of pull request 934): the environment of the person or runner holds real tokens. A saved log or any output must never contain an environment value. Run pytest with `-q --tb=line -p no:cacheprovider`, never save the full output of a failing run, and before saving or staging any log count (never print) its lines that contain a value of an environment variable whose name contains TOKEN, KEY, SECRET or PASSWORD (values of 12 characters or more) and require 0. The counting command is the block below. Every new test asserts on names or `file:line` pairs only.
- The widening rule: the new helper `_allowed_env` carries only PATH and the names the file's autouse fixture sets (K1). If a site's test goes red because it needs one more inherited variable, add only that variable, at that site, by name, and record the test name and the file and line of the code that reads the variable in `./artifacts/t-widening.md`. Never add `LANG`, `LC_*`, `TMPDIR`, `TERM`, `USER` or similar speculatively.
- The file `.dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/t6-repeat-ci-runs.md` is the 30-run record of the first pull request, left staged after that pull request merged. Leave it staged; it goes into this work's commit and the pull request body says so. The folders under `.dev/issues/`, `.dev/reflect/` and `.dev/troubleshoot/` stay unstaged. The 30 repeat CI runs of pull request 934 are not repeated here.

```bash
T=$(mktemp -d)
env | grep -E '^[A-Za-z0-9_]*(TOKEN|KEY|SECRET|PASSWORD)[A-Za-z0-9_]*=' | grep -vE '^(GIT_CONFIG_KEY_|STARSHIP_SESSION_KEY)' | sed -E 's/^[^=]*=//' | awk 'length >= 12' > "$T/values"
grep -cF -f "$T/values" <the log file>
```
Start sha: d76d88b6ccf097bc32ef7f3ea7327c397f8ebc17
Diff against the start snapshot: --- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -1390,10 +1390,16 @@
 
   if [ "$CCSESSION_EXT_PROFILE" != 1 ]; then
     # Built-in profiles come from the model data file (validated, never run).
-    if ! _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE"); then
+    _resolve_rc=0
+    _resolved=$(python3 "$CCSESSION_MODELS" resolve "$PROFILE") || _resolve_rc=$?
+    if [ "$_resolve_rc" = 3 ]; then
       echo "ccsession: unknown profile '$PROFILE'" >&2
       echo "Valid profiles: $(python3 "$CCSESSION_MODELS" profiles | cut -d$'\x1f' -f1 | paste -sd, - | sed 's/,/, /g'), plus any in $CCSESSION_PROFILES_DIR" >&2
       exit 2
+    elif [ "$_resolve_rc" != 0 ]; then
+      echo "ccsession: the profile lookup failed (helper exit $_resolve_rc${_resolved:+, output: $_resolved}); not starting" >&2
+      echo "ccsession: any error above comes from the lookup itself" >&2
+      exit 1
     fi
     while IFS='=' read -r _key _value; do
       case "$_key" in

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t6-green.log
(new file, full contents)
PASSED tests/unit/test_ccsession_tag.py::test_local_addon_that_others_can_write_is_ignored
PASSED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[1-]
PASSED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[2-]
PASSED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[2-boom\n]
PASSED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[127-]
PASSED tests/unit/test_ccsession_tag.py::test_an_unknown_profile_exit_three_is_still_an_unknown_profile
PASSED tests/unit/test_ccsession_tag.py::test_renamed_profiles_are_rejected
PASSED tests/unit/test_ccsession_tag.py::test_help_and_unknown_profile_list_data_profiles
====================== 8 passed, 493 deselected in 2.80s =======================

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t6-replays.txt
(new file, full contents)
Real-launcher replay on the fixed launcher (Task 6).
Command: env -i PATH=$PATH HOME=<temp dir> CCSESSION_MODELS_REFRESH=0 AIDEV_AI_DEFAULTS_PATH=/nonexistent/ccsession-test/defaults.sh src/superclaude/skills/ccsession-tag/ccsession --profile nope
ccsession: unknown profile 'nope'
Valid profiles: claude, gpt, grok, muse, wonderfull, wonder, qwen, glm, plus any in <temp>/.config/ccsession/profiles.d
exit code: 2
Note: a real crash of the lookup helper cannot be provoked from outside (load() falls back to a built-in minimum), so the stub rows of Task 5 carry that case.


Codegraph context
index_state: fresh
checked_at: 2026-11-29T03:51:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-879
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed function apply_profile (bash, not in the graph; Grep) has one caller, src/superclaude/skills/ccsession-tag/ccsession:2374, and reads _resolved in the while loop below the branch; both are in the touched file. Tests that call it through the launcher: tests/unit/test_ccsession_tag.py (not in this task's touched set; their results are in the green log).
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
