78ab0cf0c577cd5be5bf119ad8b1537acc9d165e
Review one task for spec compliance.

Task brief: ## Task 2: Add the launcher `scripts/ruff.sh`

Depends on: Task 1

Create `scripts/ruff.sh` (new file, bash) with file mode 755 on disk, so that `git add` records mode 100755; `scripts/precommit_block_claude_mirrors.sh` and `scripts/precommit_verify_bare_review_sync.sh` are tracked with mode 100755 and are the model for naming and mode. The launcher is the only way this repository runs ruff. Contract:
- First line `#!/usr/bin/env bash`, then `set -euo pipefail`.
- The repository root is the parent of the directory that holds the script, taken from the script's own real location (resolve `${BASH_SOURCE[0]}` through symlinks). The script never changes directory, so ruff's own config discovery still starts from the caller's directory.
- The version is read from `<root>/.ruff-version`. Trailing whitespace, a trailing carriage return and trailing newlines are stripped. The remaining text must match `^[0-9]+\.[0-9]+\.[0-9]+$` on a single line. A missing or unreadable file, an empty file, a multi-line file, a `v`-prefixed value, a two-part value or any other text makes the script print one line on stderr that names the file path and the first 40 characters of the offending value, and exit with code 2.
- If `uvx` is not on PATH the script prints one line on stderr that names uv as the requirement and exits 127.
- Otherwise the script runs `exec uvx "ruff@${version}" "$@"`. All arguments pass through unchanged; the launcher adds no ruff flag, and the exit code, stdout and stderr are ruff's. There is no environment-variable override of the version.
- Leave a comment of the form `shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one` next to the version check.
- The script writes nothing into the repository (ruff's own `.ruff_cache/` is ignored by `.gitignore` line 184).

Covers: REQ-618001, REQ-618003

Acceptance criteria:
- `test -x scripts/ruff.sh` succeeds, `stat -c %a scripts/ruff.sh` prints `755`, and after `git add scripts/ruff.sh` the command `git ls-files -s scripts/ruff.sh` prints a line that starts with `100755` (a `100644` entry would make every CI call of the launcher exit 126).
- `scripts/ruff.sh --version` prints `ruff 0.17.7` (the observed output of `uvx ruff@0.17.7 --version` in this workspace).
- In a temporary directory (created with `mktemp -d` under `/tmp`, outside the worktree and outside `./artifacts/`, and deleted after the check; D-3) laid out as `<tmp>/scripts/ruff.sh` (a copy of the script) with `<tmp>/.ruff-version` holding each of `abc`, `v0.17.7`, `0.17`, an empty file and two lines `0.17.7` and `0.17.8`, running the copy with `--version` exits 2 and names the file on stderr; with the file holding `0.17.7`, `0.17.7` plus CRLF, and `0.17.7` plus a trailing space, it exits 0 and prints `ruff 0.17.7`; with no `.ruff-version` in `<tmp>` it exits 2.
- With `<tmp>/.ruff-version` holding 40 letters `a` followed by 20 letters `Z`, the copy exits 2 and its stderr line contains the 40 letters `a` and no letter `Z`.
- Through a symlink to the copy placed in a second temporary directory, run from a third directory as working directory, `--version` prints `ruff 0.17.7`, and `grep -nE '^[[:space:]]*(cd|pushd)[[:space:]]' scripts/ruff.sh` prints nothing, so the root comes from the script's real location and the working directory is never changed.
- Run with a PATH that holds no `uvx` (a temporary directory with symlinks only to the executables the script itself calls), the copy exits 127 and its stderr line contains `uv`.
- `scripts/ruff.sh format --check --no-cache src/superclaude/cli/review/decide/eval/_proc.py` exits 1 and the same command with `--force-exclude` added exits 0, which shows that arguments pass through unchanged and that the frozen-scorer exclude list of `pyproject.toml` lines 185 to 194 still applies when a caller passes `--force-exclude`.
- `uvx pre-commit run shellcheck --files scripts/ruff.sh` exits 0 (the repository's shellcheck hook at `--severity=warning`); if the hook repository cannot be fetched, `uvx shellcheck-py --severity=warning scripts/ruff.sh` exits 0.
- Start state: none, reads no runtime id at start: .ruff-version:1

AC ids (source order):
T2.AC1: `test -x scripts/ruff.sh` succeeds, `stat -c %a scripts/ruff.sh` prints `755`, and after `git add scripts/ruff.sh` the command `git ls-files -s scripts/ruff.sh` prints a line that starts with `100755` (a `100644` entry would make every CI call of the launcher exit 126).
T2.AC2: `scripts/ruff.sh --version` prints `ruff 0.17.7` (the observed output of `uvx ruff@0.17.7 --version` in this workspace).
T2.AC3: In a temporary directory (created with `mktemp -d` under `/tmp`, outside the worktree and outside `./artifacts/`, and deleted after the check; D-3) laid out as `<tmp>/scripts/ruff.sh` (a copy of the script) with `<tmp>/.ruff-version` holding each of `abc`, `v0.17.7`, `0.17`, an empty file and two lines `0.17.7` and `0.17.8`, running the copy with `--version` exits 2 and names the file on stderr; with the file holding `0.17.7`, `0.17.7` plus CRLF, and `0.17.7` plus a trailing space, it exits 0 and prints `ruff 0.17.7`; with no `.ruff-version` in `<tmp>` it exits 2.
T2.AC4: With `<tmp>/.ruff-version` holding 40 letters `a` followed by 20 letters `Z`, the copy exits 2 and its stderr line contains the 40 letters `a` and no letter `Z`.
T2.AC5: Through a symlink to the copy placed in a second temporary directory, run from a third directory as working directory, `--version` prints `ruff 0.17.7`, and `grep -nE '^[[:space:]]*(cd|pushd)[[:space:]]' scripts/ruff.sh` prints nothing, so the root comes from the script's real location and the working directory is never changed.
T2.AC6: Run with a PATH that holds no `uvx` (a temporary directory with symlinks only to the executables the script itself calls), the copy exits 127 and its stderr line contains `uv`.
T2.AC7: `scripts/ruff.sh format --check --no-cache src/superclaude/cli/review/decide/eval/_proc.py` exits 1 and the same command with `--force-exclude` added exits 0, which shows that arguments pass through unchanged and that the frozen-scorer exclude list of `pyproject.toml` lines 185 to 194 still applies when a caller passes `--force-exclude`.
T2.AC8: `uvx pre-commit run shellcheck --files scripts/ruff.sh` exits 0 (the repository's shellcheck hook at `--severity=warning`); if the hook repository cannot be fetched, `uvx shellcheck-py --severity=warning scripts/ruff.sh` exits 0.
T2.AC9: Start state: none, reads no runtime id at start: .ruff-version:1
Global constraints: ## Constraints

- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
- No task commits anything, and no task stages anything except the one `git add scripts/ruff.sh` of Task 2's mode check (D-1). The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.
Start sha: 78ab0cf0c577cd5be5bf119ad8b1537acc9d165e
Diff against the start snapshot: 
diff --git a/scripts/ruff.sh b/scripts/ruff.sh
new file mode 100755
index 000000000..69f0f3050
--- /dev/null
+++ b/scripts/ruff.sh
@@ -0,0 +1,33 @@
+#!/usr/bin/env bash
+# Run ruff at the version named in .ruff-version, the only tracked place that names a ruff version.
+# Every argument goes to ruff unchanged; the exit code, stdout and stderr are ruff's.
+set -euo pipefail
+
+# The repository root is the parent of the directory that holds this script (real location,
+# symlinks resolved). The script never changes directory, so ruff finds its config from the caller's.
+script="$(readlink -f "${BASH_SOURCE[0]}")"
+root="$(dirname "$(dirname "$script")")"
+vfile="$root/.ruff-version"
+
+if [ ! -r "$vfile" ]; then
+  echo "ruff.sh: cannot read $vfile" >&2
+  exit 2
+fi
+
+version="$(cat "$vfile")"
+# strip trailing whitespace (spaces, tabs, a carriage return, newlines)
+version="${version%"${version##*[![:space:]]}"}"
+# shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one
+if ! [[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
+  shown="${version:0:40}"
+  shown="${shown//$'\n'/ }"
+  echo "ruff.sh: $vfile must hold one version like 0.17.7, got: $shown" >&2
+  exit 2
+fi
+
+if ! command -v uvx >/dev/null 2>&1; then
+  echo "ruff.sh: uv is required (uvx not found on PATH); install uv from https://docs.astral.sh/uv/" >&2
+  exit 127
+fi
+
+exec uvx "ruff@${version}" "$@"
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t2-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t2-checks.log
new file mode 100644
index 000000000..19d4c59d0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t2-checks.log
@@ -0,0 +1,45 @@
+== mode and index ==
+executable: yes
+mode on disk: 755
+100755 69f0f3050b51110831a8bba0ed573ce0b4a7702e 0	scripts/ruff.sh
+== version through the repo launcher ==
+ruff 0.17.7
+rc=0
+== bad values (expect rc=2, file named) ==
+abc                                rc=2 stdout=[] stderr=[ruff.sh: <tmp>/.ruff-version must hold one version like 0.17.7, got: abc]
+v0.17.7                            rc=2 stdout=[] stderr=[ruff.sh: <tmp>/.ruff-version must hold one version like 0.17.7, got: v0.17.7]
+0.17                               rc=2 stdout=[] stderr=[ruff.sh: <tmp>/.ruff-version must hold one version like 0.17.7, got: 0.17]
+empty file                         rc=2 stdout=[] stderr=[ruff.sh: <tmp>/.ruff-version must hold one version like 0.17.7, got: ]
+two lines                          rc=2 stdout=[] stderr=[ruff.sh: <tmp>/.ruff-version must hold one version like 0.17.7, got: 0.17.7 0.17.8]
+== good values (expect rc=0, ruff 0.17.7) ==
+0.17.7                             rc=0 stdout=[ruff 0.17.7] stderr=[]
+0.17.7 CRLF                        rc=0 stdout=[ruff 0.17.7] stderr=[]
+0.17.7 trailing space              rc=0 stdout=[ruff 0.17.7] stderr=[]
+== missing file (expect rc=2) ==
+no .ruff-version                   rc=2 stdout=[] stderr=[ruff.sh: cannot read <tmp>/.ruff-version]
+== long value: 40 a then 20 Z ==
+rc=2
+ruff.sh: <tmp>/.ruff-version must hold one version like 0.17.7, got: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
+letters Z after removing the temp path: 0
+40 a present: 1
+== symlink, other working directory ==
+ruff 0.17.7
+rc=0
+cd/pushd lines in scripts/ruff.sh (expect none):
+grep exit=1 (1 means none)
+== PATH without uvx ==
+rc=127
+ruff.sh: uv is required (uvx not found on PATH); install uv from https://docs.astral.sh/uv/
+== argument pass-through and frozen scorer exclude ==
+without --force-exclude rc=1
+with --force-exclude rc=0
+== shellcheck ==
+Downloading virtualenv (2.9MiB)
+ Downloaded virtualenv
+Installed 11 packages in 8ms
+[WARNING] top-level `default_stages` uses deprecated stage names (commit) which will be removed in a future version.  run: `pre-commit migrate-config` to automatically fix this.
+[INFO] Installing environment for https://github.com/shellcheck-py/shellcheck-py.
+[INFO] Once installed this environment will be reused.
+[INFO] This may take a few minutes...
+shellcheck...............................................................Passed
+pre-commit shellcheck rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol definition, signature or behaviour was changed by this task, so there is no dependent to list.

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
