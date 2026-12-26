2279b9e54dd1ac520f90c94cbc07e1d0ffa5842b
Review one task for spec compliance.

Task brief: 
## Task 6: Remove the personal folder from the skill and add the safety sentences

Depends on: Task 5

Tests first, in `tests/unit/test_crash_recovery_bootstrap.py`:

- `test_skill_pre_approves_only_these_tools` (lines 168-188): the expected set loses the entry `Bash(~/workspace/IronClaude/.claude/skills/sc-crash-recovery/scripts/*)`.
- `test_skill_names_no_personal_folder`: no Markdown file under `src/superclaude/skills/sc-crash-recovery` holds `~/workspace`.
- `test_quoting_sentence_is_in_all_four_places`: the quoting sentence below is in `SKILL.md` and inside each of the pipeline-artifacts, claude-sessions and git-state prompts of `refs/investigators.md`.
- `test_git_prompt_turns_fsmonitor_off`: the git-state prompt holds the sentence "Pass `-c core.fsmonitor=false` to every git command you run."
- `test_skill_names_the_installed_scripts`: `SKILL.md` holds `~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` and `--since`, and the claude-sessions prompt holds `~/.claude/skills/sc-crash-recovery/scripts/parse_session_log.py`.
- `test_skill_routes_by_every_named_place`: `SKILL.md` holds the routing sentence below. The unchanged text has no such sentence (F2).

Save the failing run to `./artifacts/t6-failing-run.log`, then edit the text.

In `src/superclaude/skills/sc-crash-recovery/SKILL.md`:

- Line 4: remove the pre-approval entry for `~/workspace/IronClaude/...`.
- Lines 25, 36 and 53: the sweep root becomes `--all <folder>` (every project folder directly under that folder). When `--all` comes without a folder, the skill asks the user which folder to sweep. The stop for a sweep with no project folder stays and now names the folder that was used. The example command of line 53 searches the given folder, written in single quotes.
- Line 60: the scan is named by its installed path `~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, with the project copy `.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` as the alternative when the installed file does not exist, and the user's time window is passed on as `--since <duration>`.
- Near line 26, the sentence: "The time value is a whole number from 1 to 99999 followed by lower-case `h` or `d`; for anything else, or if the scan prints its bad-value message, stop and ask the user."
- The quoting sentence: "In every command you run or suggest, write each path that comes from the user, the scan or the disk in single quotes, and write a single quote inside it as `'\''`."
- At the list of lines 62-65, the sentence: "The git counts cover the scanned folder only; the git-state investigator still looks at the whole repository."
- At the skip rule (lines 67 and 75-81) and the fallback section (lines 134-145), the routing sentence: "List and route by every place that any message on stderr names, `find` and git messages included: `~/.claude` paths go to claude-sessions, `.superclaude` paths to project-memory, whatever is about git to git-state, everything else to pipeline-artifacts." Each such place is listed once under "What I could not determine", and its investigator is still started. A search's `could not fully check:` line holds only the searched folder, so that folder is listed and routed only when no other message names a place for it, as after a `find` that fails without one (F2). A source named on stderr is `unscanned`, never "nothing there": a zero count with such a message must not trigger the skip rule.
- The sentence: "Never repeat or propose git's `safe.directory` advice, whether it comes from the scan or an investigator; list the project under 'What I could not determine'."

In `src/superclaude/skills/sc-crash-recovery/refs/investigators.md`:

- Line 60: the parser is named by its installed path `~/.claude/skills/sc-crash-recovery/scripts/parse_session_log.py`, with the project copy `.claude/skills/sc-crash-recovery/scripts/parse_session_log.py` as the alternative (a subagent starts in another folder, so a relative path fails there).
- The quoting sentence is added to the pipeline-artifacts, claude-sessions and git-state prompts.
- The git-state prompt also gets: "Pass `-c core.fsmonitor=false` to every git command you run." The six git lines 111-116 are not edited.

Acceptance criteria:
- `./artifacts/t6-failing-run.log` shows the six text tests (F2) failing on the unchanged text; after the edits they pass.
- `grep -rn '~/workspace' src/superclaude/skills/sc-crash-recovery` finds nothing, and `grep -rn 'src/superclaude' src/superclaude/skills/sc-crash-recovery` finds nothing.
- The lines named under Constraints as pinned are unchanged (`git diff` shows no change on them), and the description line of `SKILL.md` is unchanged.
- The whole file `tests/unit/test_crash_recovery_bootstrap.py` passes: the tests of sub-issue 1, the scan tests of Task 1 (a linked working copy, a subfolder, an unreadable folder and a commit title with `\d` all give exit 0 and JSON that parses), the parser tests and the text tests. Then `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_worker_agents.py` pass; then `make lint` passes; then `make sync-dev` followed by `make verify-sync` reports the components in sync. Output saved to `./artifacts/t6-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/SKILL.md:60

AC ids: the bullets under 'Acceptance criteria:' are T6.AC1, T6.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`, `src/superclaude/skills/sc-crash-recovery/SKILL.md`, `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` and `tests/unit/test_crash_recovery_bootstrap.py`. No file is added to or removed from the skill (`tests/unit/test_cli_install.py` lists its files by name).
- Line numbers in this plan are those of the files before this plan's changes. The Source gives older numbers for `bootstrap_scan.sh` (from before sub-issue 1 was merged); the current ones are in `./artifacts/codegraph-grounding.md`.
- The JSON the scan prints keeps every key, the order of the keys and the type of every value (top level: `project`, `path`, `since_hours`, `session_log_dir`, `session_log_dir_exists`, `recent_sessions`, `has_dev`, `has_docs`, `has_memory`, `memory_count`, `git`, `sprints`, `tasks`, `recent_roadmap_states`, `recent_manifests`, `recent_execution_logs`, `recent_exit_codes`, `most_recent_mtimes`). White space inside the JSON may change. The reported `path` stays the value of `pwd` as today.
- The work of sub-issue 1 stays: the `--since` check (lines 12-25) runs before every use of the value, and every test already in `tests/unit/test_crash_recovery_bootstrap.py` keeps passing. Only the two pinned folder-name expectations (lines 196 and 248) and the expected tool list (lines 173-188) are changed, as the Source asks; no other existing test is removed or weakened.
- Every test runs the scripts with a temporary home folder under pytest's `tmp_path` and made-up data, through the existing helpers `_scan_env`, `_run_scan` and `_project` (the shared short environment of sub-issue 1). No test and no hand check runs the scan or the parser against the real home folder or real session logs.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- The scan stays read-only: no temporary file, no write. It never passes `safe.directory` to git. Every `python3` call in the scan uses `-I`.
- The scan already needs GNU `find` and `date`; GNU `sort -z` and `sed -z` may be used. macOS support is out of scope.
- Out of scope, as in the Source: other git settings that can run programs (such as a clean filter), how Claude Code names the folder of a very long path or of a path with accented letters, and the two documents outside the skill that cite line numbers of the scan.
- Lines pinned by other tests are not edited: in `SKILL.md` the line that starts "- **No artifacts found anywhere**" (line 128) and the line that starts "The synthesis output should " (line 120); in `refs/investigators.md` the six git lines 111-116. The description line of `SKILL.md` (line 3) is not edited either.
- A test that needs a folder or file the current user cannot read is skipped when the tests run as root (root can read everything).
- While building, run only `tests/unit/test_crash_recovery_bootstrap.py` (named tests, then the whole file), plus the two skill test files named in Task 6. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: 2279b9e54dd1ac520f90c94cbc07e1d0ffa5842b
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-crash-recovery/SKILL.md b/src/superclaude/skills/sc-crash-recovery/SKILL.md
index bb3a4b01b..d7b6a98da 100644
--- a/src/superclaude/skills/sc-crash-recovery/SKILL.md
+++ b/src/superclaude/skills/sc-crash-recovery/SKILL.md
@@ -1,7 +1,7 @@
 ---
 name: sc-crash-recovery
 description: Post-crash work-state recovery. Fans parallel subagents across pipeline artifacts (.dev/releases, manifest.json, execution-log.jsonl, .roadmap-state.json), recent Claude Code session logs, project memory (`.superclaude/memory/`), git status, and auggie semantic sweeps to produce a structured "where was I, what's in-flight, what to resume" report with concrete resume commands. Use this skill whenever the user mentions a server crash, reboot, machine restart, lost session, dropped pipelines, "where was I", "what was I working on", "what's in flight", "resume", "pick up where I left off", "recover state", or logs back in after an outage — even when they don't explicitly say "crash recovery". Also use after `/sc:implement` or `/sc:task` runs fail or get interrupted, when investigating stalled work, or when starting a fresh session on a project that has unfinished pipeline runs. Supports a single project (default, current cwd) or fleet sweep across all workspaces with `--all`.
-allowed-tools: Read, Glob, Grep, Bash(ls *), Bash(wc *), Bash(cat *), Bash(head *), Bash(tail *), Bash(stat *), Bash(git status *), Bash(git ls-files *), Bash(~/.claude/skills/sc-crash-recovery/scripts/*), Bash(~/workspace/IronClaude/.claude/skills/sc-crash-recovery/scripts/*), Task
+allowed-tools: Read, Glob, Grep, Bash(ls *), Bash(wc *), Bash(cat *), Bash(head *), Bash(tail *), Bash(stat *), Bash(git status *), Bash(git ls-files *), Bash(~/.claude/skills/sc-crash-recovery/scripts/*), Task
 metadata:
   type: workflow
 ---
@@ -22,18 +22,20 @@ Every investigator, and the final synthesis, must enumerate every initiative it
 
 Parse the invocation for these arguments (all optional):
 
-- `--all` — sweep every project under `~/workspace/`. Default is current cwd only.
-- `--since <duration>` — limit signals to last N hours/days (e.g. `--since 24h`). Default: last 72 hours of activity.
+- `--all <folder>` — sweep every project folder directly under `<folder>`. When `--all` comes without a folder, ask the user which folder to sweep. Default is current cwd only.
+- `--since <duration>` — limit signals to last N hours/days (e.g. `--since 24h`). Default: last 72 hours of activity. The time value is a whole number from 1 to 99999 followed by lower-case `h` or `d`; for anything else, or if the scan prints its bad-value message, stop and ask the user.
 - `<project-path>` — explicit project path overrides cwd.
 
 If the user is vague ("the server crashed, help me figure out where I was"), default to current cwd, 72-hour window.
 
+In every command you run or suggest, write each path that comes from the user, the scan or the disk in single quotes, and write a single quote inside it as `'\''`.
+
 ### Input validation (STOP conditions)
 
 Before launching any investigation:
 
 - **STOP** if `<project-path>` was supplied but does not resolve to an existing directory. Tell the user the path is invalid and ask them to clarify. Do not fall back to cwd silently — a typo'd path producing a confidently-empty "no in-flight state" report is worse than no report at all.
-- **STOP** if `--all` was supplied and `~/workspace/` contains zero project directories. Report the configuration issue.
+- **STOP** if `--all <folder>` was supplied and that folder contains zero project directories. Report the configuration issue and name the folder that was used.
 - **WARN** (don't stop) if the resolved project path exists but has no `.dev/`, no `.git/`, no `.superclaude/`, and no recent session logs. Tell the user the project looks untouched; ask whether they want to continue anyway.
 
 ## How to work
@@ -49,23 +51,29 @@ Determine the target projects.
 PROJECT="$(pwd)"            # or the path the user supplied
 PROJECTS=("$PROJECT")
 
-# Fleet mode (--all)
-PROJECTS=$(find ~/workspace -maxdepth 1 -mindepth 1 -type d)
+# Fleet mode (--all <folder>): the folder the user gave, in single quotes
+PROJECTS=$(find '<folder>' -maxdepth 1 -mindepth 1 -type d)
 ```
 
 If you got `--all`, tell the user how many projects you're sweeping and warn this will fan out a lot of subagents. Confirm before launching if there are more than 6 projects.
 
 ### Step 2: Run the bootstrap scan (sequential, fast)
 
-Before fanning out, run `scripts/bootstrap_scan.sh <project>` for each project. This is a cheap shell scan that returns:
+Before fanning out, run `~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh '<project>' --since <duration>` for each project, passing on the user's time window (leave `--since` out when the user gave none). When that file does not exist, run the project copy `.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` the same way. This is a cheap shell scan that returns:
 
 - whether `.dev/`, `docs/`, `.superclaude/memory/`, `.git/` exist (`has_memory`) and how many `*.md` memory files it holds (`memory_count`)
 - file counts and most-recent mtimes for known artifact directories
 - the path of the most recent Claude Code session log for the cwd
 - recent `.roadmap-state.json` / `manifest.json` / `execution-log.jsonl` / `.sprint-exitcode` files
 
+The git counts cover the scanned folder only; the git-state investigator still looks at the whole repository.
+
 The bootstrap output tells you which investigators to actually spawn — skip ones whose signal source doesn't exist. There's no point fanning out a `project-memory` agent if `.superclaude/memory/` is empty.
 
+The scan prints what it could not read on stderr. List and route by every place that any message on stderr names, `find` and git messages included: `~/.claude` paths go to claude-sessions, `.superclaude` paths to project-memory, whatever is about git to git-state, everything else to pipeline-artifacts. Each such place is listed once under "What I could not determine", and its investigator is still started. A search's `could not fully check:` line holds only the searched folder, so that folder is listed and routed only when no other message names a place for it, as after a `find` that fails without one. A source named on stderr is `unscanned`, never "nothing there": a zero count with such a message must not trigger the skip rule.
+
+Never repeat or propose git's `safe.directory` advice, whether it comes from the scan or an investigator; list the project under 'What I could not determine'.
+
 Show the user a one-line summary per project after bootstrap (e.g. `tracel3t: 3 .dev/releases/current, 1 stalled task package, 2 recent sessions, dirty git`). This gives them feedback while the heavy fan-out runs.
 
 ### Step 3: Fan out parallel investigators (parallel)
@@ -139,6 +147,7 @@ When an investigator's tool layer fails, do not silently drop its signal — the
 |---|---|---|
 | `bootstrap_scan.sh` exits non-zero or returns malformed JSON | Continue with the investigators that don't depend on it (git-state, claude-sessions); mark pipeline-artifacts and project-memory as `unscanned: bootstrap_failed` in the final report | Read .dev/releases/current/* directly via Glob+Read as a degraded fallback |
 | Codebase search unreachable (neither `mcp__litellm__augment_code-augment_code_search` nor `mcp__auggie__codebase-retrieval` answers) | Skip the auggie-semantic investigator; emit `unscanned: auggie_unavailable` in the report; offer the user the option to run a Grep-based fallback for `TODO-WIP`/`status: 🟡` markers | Grep over the tree for the explicit marker strings |
+| `bootstrap_scan.sh` exits 0 with messages on stderr | List and route by every place that any message on stderr names, `find` and git messages included: `~/.claude` paths go to claude-sessions, `.superclaude` paths to project-memory, whatever is about git to git-state, everything else to pipeline-artifacts. Mark each such place `unscanned: could_not_check` and still start its investigator; a zero count beside such a message is never "nothing there" | The investigator reads the place directly and reports what it could not open |
 | Task subagent times out or returns empty string | Re-spawn that one investigator once with a tighter prompt (cap output, narrower scope); if still empty, emit `unscanned: subagent_failure` and continue synthesis | None — the report is honest about the gap |
 | Wave exit criterion: any investigator that returns neither a structured fragment nor an explicit "no signal" marker | Wait briefly, then treat as `unscanned`. Never let a silent-empty investigator slip through into a synthesis that looks complete | None |
 
diff --git a/src/superclaude/skills/sc-crash-recovery/refs/investigators.md b/src/superclaude/skills/sc-crash-recovery/refs/investigators.md
index 8f6c466a3..a8b377351 100644
--- a/src/superclaude/skills/sc-crash-recovery/refs/investigators.md
+++ b/src/superclaude/skills/sc-crash-recovery/refs/investigators.md
@@ -38,6 +38,8 @@ For tasks: report frontmatter `status:` and count of checked vs unchecked checkl
 Return as a markdown table grouped by pipeline type. Be terse — paths, statuses, timestamps. No prose.
 
 If you find more than 10 artifact bundles, return all of them anyway. The user wants completeness.
+
+In every command you run or suggest, write each path that comes from the user, the scan or the disk in single quotes, and write a single quote inside it as `'\''`.
 ```
 
 **Estimated time:** 30–90s depending on tree size.
@@ -57,7 +59,7 @@ Session log directory: <SESSION_LOG_DIR>
 Most recent session files (already identified): <up to 3 paths>
 
 For each of the top 3 most recent sessions (by mtime):
-1. Run scripts/parse_session_log.py <session-file> --turns 8 to get the last 8 conversational turns
+1. Run ~/.claude/skills/sc-crash-recovery/scripts/parse_session_log.py '<session-file>' --turns 8 to get the last 8 conversational turns (when that file does not exist, run the project copy .claude/skills/sc-crash-recovery/scripts/parse_session_log.py the same way)
 2. From those turns, extract:
    - the last user prompt (verbatim, truncated to ~300 chars)
    - the last 1-2 assistant text replies (verbatim, truncated to ~600 chars each)
@@ -67,6 +69,8 @@ For each of the top 3 most recent sessions (by mtime):
 The point is to reconstruct "what was the user asking, what was the assistant doing, when did it stop". Multiple sessions because the user may have had multiple instances running at crash time.
 
 Return as markdown with one subsection per session. Lead each subsection with the session file path and timestamp. DO NOT dump the raw JSONL or speculate about content you didn't read.
+
+In every command you run or suggest, write each path that comes from the user, the scan or the disk in single quotes, and write a single quote inside it as `'\''`.
 ```
 
 **Estimated time:** 15–30s. The parse script handles the heavy lifting.
@@ -115,6 +119,8 @@ Run these commands (read-only, no modifications):
 - git -C <PROJECT_PATH> stash list
 - git -C <PROJECT_PATH> branch --show-current
 
+Pass `-c core.fsmonitor=false` to every git command you run. In every command you run or suggest, write each path that comes from the user, the scan or the disk in single quotes, and write a single quote inside it as `'\''`.
+
 Return:
 - current branch
 - last 5 commits (oneline)
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
index 1a996f54d..0bf39ca5b 100644
--- a/tests/unit/test_crash_recovery_bootstrap.py
+++ b/tests/unit/test_crash_recovery_bootstrap.py
@@ -251,7 +251,6 @@ def test_skill_pre_approves_only_these_tools():
         "Bash(git status *)",
         "Bash(git ls-files *)",
         "Bash(~/.claude/skills/sc-crash-recovery/scripts/*)",
-        "Bash(~/workspace/IronClaude/.claude/skills/sc-crash-recovery/scripts/*)",
         "Task",
     }
 
@@ -747,3 +746,59 @@ def test_parser_skips_lines_that_are_not_messages(tmp_path):
     assert result.returncode == 0, result.stderr
     out = json.loads(result.stdout)
     assert [turn["text"] for turn in out["turns"]] == ["good"]
+
+
+SKILL_DIR = BOOTSTRAP_SCAN.parents[1]
+QUOTING = (
+    "In every command you run or suggest, write each path that comes from the user, "
+    "the scan or the disk in single quotes, and write a single quote inside it as `'\\''`."
+)
+ROUTING = (
+    "List and route by every place that any message on stderr names, `find` and git "
+    "messages included: `~/.claude` paths go to claude-sessions, `.superclaude` paths "
+    "to project-memory, whatever is about git to git-state, everything else to "
+    "pipeline-artifacts."
+)
+
+
+def _skill_text():
+    return (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
+
+
+def _investigator_prompt(heading):
+    """The fenced prompt of one investigator section of refs/investigators.md."""
+    text = (SKILL_DIR / "refs/investigators.md").read_text(encoding="utf-8")
+    section = text.split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]
+    return section.split("```\n", 1)[1].split("\n```", 1)[0]
+
+
+def test_skill_names_no_personal_folder():
+    for path in sorted(SKILL_DIR.rglob("*.md")):
+        assert "~/workspace" not in path.read_text(encoding="utf-8"), path
+
+
+def test_quoting_sentence_is_in_all_four_places():
+    assert QUOTING in _skill_text()
+    for heading in ("1. pipeline-artifacts", "2. claude-sessions", "4. git-state"):
+        assert QUOTING in _investigator_prompt(heading), heading
+
+
+def test_git_prompt_turns_fsmonitor_off():
+    assert (
+        "Pass `-c core.fsmonitor=false` to every git command you run."
+        in _investigator_prompt("4. git-state")
+    )
+
+
+def test_skill_names_the_installed_scripts():
+    skill = _skill_text()
+    assert "~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh" in skill
+    assert "--since" in skill
+    assert (
+        "~/.claude/skills/sc-crash-recovery/scripts/parse_session_log.py"
+        in _investigator_prompt("2. claude-sessions")
+    )
+
+
+def test_skill_routes_by_every_named_place():
+    assert ROUTING in _skill_text()

--- context from the parent (not part of the diff) ---
Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T21:43:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1779.
Q2b dependents: this task changes Markdown text only (SKILL.md and refs/investigators.md of the crash recovery skill) and the test file. Grep finds these readers of the skill text: tests/skills/test_worker_contract.py and tests/skills/test_issue_worker_agents.py (they pin parts of the text; both pass, see the log), and tests/unit/test_cli_install.py (lists the skill's files by name only).
./artifacts/t6-failing-run.log is the run of the six text tests on the unchanged text. ./artifacts/t6-test.log holds, after the edits: the two greps (rc=1 means no line found), the whole test file, the two skill test files, make lint, make sync-dev and make verify-sync, each followed by its exit code.
The routing sentence stands twice in SKILL.md on purpose: once at the skip rule of Step 2 and once in a new row of the fallback table, because the task names both places.
Line numbers you cite must be line numbers of the files on disk (read them in the checkout), not line numbers of this prompt.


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
