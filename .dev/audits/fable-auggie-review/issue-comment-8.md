**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 8 of 17. The auggie pass did not run.**

### src-python H2. The --since value of the crash-recovery scan is evaluated as shell arithmetic, which runs commands placed in it
- Severity: **high** (reviewer grade high; claude reviewer + independent verifier agent + orchestrator's own read (both))
- File: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:15` (security)
- Evidence:
```bash
*h) SINCE_HOURS="${RAW%h}" ;;
```
- Why: The text after --since is stored unchecked and later used inside $(( SINCE_HOURS * 60 )) (lines 60 and 126) and inside $(( ${RAW%d} * 24 )) (line 16). Bash arithmetic expands array subscripts, so a value such as a[$(some command)]h runs that command; this was confirmed with an in-memory snippet in this session. The value comes from the command line of /sc:crash-recovery, which an agent may fill from request text. A plain non-number such as 'abch' silently becomes 0 and the scan reports no recent files.
- Fix: Accept only digits followed by h or d (a case pattern such as ''|*[!0-9]*) and fall back to 72 or exit 2 for anything else, before any arithmetic.
- Orchestrator check: bootstrap_scan.sh:15 stores the --since text unchecked and lines 16, 60 and 126 put it inside $(( )), where bash evaluates an array subscript holding a command substitution; no digit check exists anywhere. One part of the why is wrong: under the script's set -u a plain non-number such as 'abch' does not become 0, bash stops with 'unbound variable' (checked with a one-line snippet), so the scan fails instead of reporting nothing. Orchestrator's own read: bootstrap_scan.sh:13-16 takes the third argument as typed and line 16 puts it inside $(( )) with no digit check.

### src-python M1. Auggie-first reminder never fires when the search server is registered as litellm
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/freshness-user-prompt.sh:156` (correctness)
- Evidence:
```bash
if jq -e '.mcpServers // {} | has("auggie")' "$HOME/.claude.json" >/dev/null 2>&1; then
```
- Why: The reminder is emitted only when ~/.claude.json has a server keyed exactly `auggie`. On this host the registered servers are `codegraph` and `litellm` (checked with jq, keys only), and the project instructions name the litellm proxy tool as the primary search tool, so AUGGIE_REG stays false and neither the flag nor the warning is ever printed. The clearing hook already knows the proxy names (auggie-flag-clear.sh line 23), so the two halves disagree. The same test is in freshness-session-start.sh line 135, and the warning text at line 182 names only the old tool.
- Fix: Accept the same server names the clearing hook accepts (auggie, auggie-mcp, litellm, the airis gateway) in both places and name the proxy tool in the warning.
- Orchestrator check: freshness-user-prompt.sh:156 and freshness-session-start.sh:135 require a server keyed exactly auggie, while auggie-flag-clear.sh:23 and hooks.json:179 also accept the auggie-mcp, airis and litellm proxy names; the warning at freshness-user-prompt.sh:182 names only the old tool. On this host ~/.claude.json registers codegraph and litellm only, so the reminder never fires here.

### src-python M2. Unknown gh subcommands pass when gh is not the first word of the segment
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/launch-level-guard.sh:797` (security)
- Evidence:
```bash
*) [ "$LL_CP" != "$i" ] || LL_CLASSES+='UNKNOWN ' ;;
```
- Why: A gh subcommand that is in no table is refused only when gh is in command position. The wrapper list at line 748 is fixed, so any other leading program leaves gh out of command position: `flock /tmp/l gh pr review 5 --approve`, `flock /tmp/l gh pr close 5`, `... gh release create`, `... gh workflow run` all fall to this line and add nothing. The same holds for git subcommands outside the table (line 842), for example `flock /tmp/l git remote add x <url>`. The message for LL-UNKNOWN says only known git and gh commands may run in a launched session.
- Fix: Raise UNKNOWN for an unlisted gh group or git subcommand in any position, or keep the position rule only for the read-only groups.
- Orchestrator check: launch-level-guard.sh:748 lists the skipped leading programs and flock is not one, so gh is not the command-position word; line 797 raises UNKNOWN only when it is, and line 842 skips the git subcommand table the same way. `flock /tmp/l gh pr review 5 --approve` reaches line 797 and adds no class; traced by reading, not run.

### src-python M3. Any word named gh in a command segment switches off the GitHub API and merge-URL check for that segment
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/launch-level-guard.sh:861` (security)
- Evidence:
```bash
[ "$LL_SGH" = 1 ] || LL_CLASSES+=$LL_H5 # H5 only where no gh word is
```
- Why: The check that refuses a merge endpoint or api.github.com in any word (lines 758-765) is dropped whenever the same segment holds a word whose base name is gh, in any position (LL_SGH is set at line 769 for every such word, not only in command position). A governed session can run `curl -X PUT -H "Authorization: Bearer $(gh auth token)" https://api.github.com/repos/o/r/pulls/5/merge -A gh`: the substitution is cut into its own segment, the URL segment ends with the word gh, that gh word has no group so line 789 adds nothing, and the MERGE and GHWRITE classes collected for the URL are thrown away. The text test at line 692 does not fire either because the URL stays one token and there is no separate word api. The result is a merge through the API at every launch level, which the guard says no level may do. Traced by reading the code, not by running the hook.
- Fix: Drop the H5 classes only when the gh word is in command position and was itself classified (LL_CP equals its index), or keep H5 always and exempt only the checked `gh api` read form.
- Orchestrator check: Traced by reading src/superclaude/hooks/scripts/launch-level-guard.sh:546-554 and 737-861: the URL segment's first word collects MERGE and GHWRITE at 761-764, the trailing word gh sets LL_SGH=1 at 769, line 789 adds nothing because gh is not in command position, and line 861 then drops the collected classes; line 692 needs a separate word api and does not fire. Lowered from high because the guard is text-only by its own comment (line 935) and a variable in the host name already passes it; the hook was not run.

### src-python M4. Tamper check misses the git hook and git config when the command first changes into .git
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/launch-level-guard.sh:931` (security)
- Evidence:
```bash
*.git/hooks* | *hooks/pre-push* | *pre-push.launch-level* | *--no-verify* | *hookspath* | *hook.pre-push*) LL_CLASSES+='TAMPER ' ;;
```
- Why: Every protected git path is matched as joined text (`.git/hooks`, `hooks/pre-push`, `.git/config` at line 922). `cd .git && cd hooks && mv pre-push pre-push.off` or `cd .git && sed -i s/a/b/ config` contains none of those joined texts, and `.git` is not a git word for the test at line 683, so no class is raised and the call is allowed. That removes the second layer (the pre-push hook) or rewrites the remote address with plain words, no variable or quoting trick. The `.claude` folder has a whole-word rule for this case (line 593); `.git` has none.
- Fix: Add a word rule like the one at line 593 for a word that is `.git` or ends in `/.git` or `/.git/`, and treat it as TAMPER in a governed session.
- Orchestrator check: launch-level-guard.sh:922 and :931 match only joined texts (.git/config, .git/hooks, hooks/pre-push), line 593 covers only a word ending in .claude, and the git test at line 683 needs a space or slash before git so the word .git does not count. `cd .git && cd hooks && mv pre-push pre-push.off` contains none of the matched texts; traced by reading, not run.

### src-python M5. Orca worktree gate does not see orca-ide worktree create
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` (correctness)
- Evidence:
```bash
if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }
```
- Why: The rule 'every Orca worktree gets an agent' is enforced only when the command word is `orca` or starts with `$`. `orca-ide worktree create --name x` (the program name the sweep and engine code use by default) is never tracked, so it passes without `--agent`. The header's list of known ceilings does not mention this. worker-stop-guard.sh has the mirror problem: it calls only `orca` (lines 177 and 203), so on a host that has only `orca-ide` it never identifies a worker.
- Fix: Treat `orca-ide` (and the base name of ORCA_CLI_COMMAND) as Orca in this scanner and resolve the program the same way in worker-stop-guard.sh.
- Orchestrator check: require-orca-worktree-agent.sh:145 tracks a command only when its base name is orca or starts with $, and the header's list of known gaps (lines 39-61) does not mention orca-ide. worker-stop-guard.sh:177 and :203 call and test only orca, so a host with only orca-ide gets tool_missing.

### src-python M6. Reminder hook prints plain text on a PreToolUse event, which is not added to the model's context
- Severity: **medium** (reviewer grade medium; claude-only, verifier uncertain)
- File: `src/superclaude/hooks/scripts/sc-recommend-phase0.sh:12` (api-contract)
- Evidence:
```bash
#   - exit 0: pass-through; stdout (if non-empty) is injected as additional context
```
- Why: The script prints its reminder with a bare `cat <<'EOF'` (line 38) and exits 0. For PreToolUse, Claude Code adds plain standard output to the context only for UserPromptSubmit and SessionStart; a PreToolUse hook has to print JSON with hookSpecificOutput.additionalContext, which is what ask-format-check.sh does at line 393. If that reading of the hook contract is right, the reminder never reaches the model and the header's claim is false. Not verified against a live session.
- Fix: Print the reminder as `{hookSpecificOutput:{hookEventName:"PreToolUse",additionalContext:...}}` built with jq, as the other hooks do, and add a test that parses the output as JSON.
- Orchestrator check: sc-recommend-phase0.sh:12 claims plain output is added to context and line 38 prints the reminder with a bare cat, while ask-format-check.sh:393 prints JSON with hookSpecificOutput.additionalContext for the same event. Whether Claude Code adds plain standard output of a PreToolUse hook to the model's context cannot be established from the repository; a live session or the Claude Code hook documentation is needed.

### src-python M7. Self-check accepts failing test output as passing
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pm_agent/self_check.py:127` (correctness)
- Evidence:
```python
return any(indicator in test_output for indicator in passing_indicators)
```
- Why: The check that is meant to stop unproven 'tests pass' claims only looks for the substrings 'passed' or 'OK' anywhere in the output. Output such as '3 failed, 1 passed' or any text containing 'TOKEN' or 'BROKEN' satisfies it, so a caller who sets tests_passed true with a failing run passes question 1.
- Fix: Reject output that contains failure words ('failed', 'error') and match the pytest summary line instead of a bare substring.
- Orchestrator check: src/superclaude/pm_agent/self_check.py:126-127 returns true when 'passed' or 'OK' appears anywhere in the output, so '3 failed, 1 passed' or any text containing TOKEN passes question 1 once the caller sets tests_passed.

### src-python M8. Lock trust gate checks only the root pyproject and path sources, not workspace members or direct file references
- Severity: **medium** (reviewer grade medium; claude-only, verifier uncertain)
- File: `src/superclaude/pr_submit/conflicts.py:251` (security)
- Evidence:
```python
sources = uv.get("sources", {}) if isinstance(uv, dict) else None
```
- Why: The gate exists so that the lock command does not run build code named by the merged pyproject.toml. It reports backend-path, a non-empty project.dynamic and sources with path or editable, all in the root file. A source declared as a workspace member (no path key), a [tool.uv.workspace] member list, or a dependency written as a direct file reference in project.dependencies, dependency-groups or build-system.requires points at other project folders whose own pyproject can carry backend-path or dynamic metadata; none of those produce a finding, so the gate returns [] and the lock command may still build them. I did not run uv to confirm which of these build during locking, and the tier that uses this gate is opt-in, which is why this is graded medium.
- Fix: Fail closed on a [tool.uv.workspace] table, on sources with workspace = true, and on any dependency string containing ' @ file:' or a relative path, or apply the same checks to each member's pyproject.
- Orchestrator check: src/superclaude/pr_submit/conflicts.py:245-273 does check only backend-path, project.dynamic and sources with path or editable in the root file; workspace members and direct file references produce no finding. Whether the lock command builds those is behaviour of the uv tool that the repository does not establish.

### src-python M9. Lock write is refused whenever the repository sits under any directory named src
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/contract_setup/lockgate.py:192` (correctness)
- Evidence:
```python
forbidden = ".claude" in resolved.parts or "src" in resolved.parts
```
- Why: The check looks for 'src' (and '.claude') in every component of the absolute resolved path, not in the part below the repository root. A checkout at ~/src/project, /usr/local/src/project or /workspace/src/app makes dest_under_pr_monitor fail for the only allowed destination, and the writer raises ContractSetupRefused for the same reason, so the local locked contract can never be written there. The message blames 'shipped refs or .claude mirrors', which is wrong for that case.
- Fix: Test the path relative to the repository root (resolved.relative_to(repo_root).parts). The equality check against the expected path already makes the forbidden test redundant, so it can simply be dropped.
- Orchestrator check: src/superclaude/pr_submit/contract_setup/lockgate.py:189-195 tests 'src' and '.claude' against every part of the absolute resolved path, so a checkout below any folder named src fails for the one allowed destination; src/superclaude/pr_submit/contract_setup/writer.py:136-141 raises for the same reason with a message about shipped refs.

### src-python M10. Every test marked confidence_check is always skipped
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pytest_plugin.py:168` (correctness)
- Evidence:
```python
if confidence < 0.7:
```
- Why: The setup hook builds a context holding only test_name, test_file and markers. Four of the five checks in ConfidenceChecker.assess read flags the hook never sets (duplicate_check_complete, architecture_check_complete, oss_reference_complete, root_cause_identified), so the score can reach at most 0.20 (the documentation check). The marker therefore means 'skip this test' in every project that installs the package, which silently removes tests instead of gating them.
- Fix: Either let the marker carry the flags (marker kwargs copied into the context) or remove the hook; do not ship a marker whose only possible outcome is a skip.
- Orchestrator check: src/superclaude/pytest_plugin.py:160-169 builds a context with only test_name, test_file and markers; in src/superclaude/pm_agent/confidence.py:148,166,184,202 four checks read flags that are never set, so the score tops out at 0.20 (documentation check, lines 112-131) and the test is always skipped below 0.7.

### src-python M11. Auto-loaded pytest plugin applies markers it never registers and matches them on the absolute path
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pytest_plugin.py:220` (correctness)
- Evidence:
```python
item.add_marker(pytest.mark.unit)
```
- Why: pytest_configure registers only confidence_check, self_check, reflexion and complexity, but collection adds unit, integration, hallucination and performance. The plugin is an entry point, so it loads in every project where the package is installed; a project that runs with strict markers and has a tests/unit/ folder fails at collection because pytest.mark.unit is not registered there (this repository only works because its own pyproject registers them). The match is also a substring test on the full path, so a checkout under a directory whose name contains 'performance', 'benchmark' or 'hallucination' marks every test.
- Fix: Register the four markers in pytest_configure and match on the path relative to the pytest root directory, not on the absolute path.
- Orchestrator check: src/superclaude/pytest_plugin.py:30-42 registers four markers but lines 219-228 add unit, integration, hallucination and performance, matched as substrings of the absolute path (line 216); pyproject.toml:108-115 shows this repository only works because it registers them itself. The strict-marker failure in other projects is documented pytest behaviour that I did not run.

### src-python M12. ic launcher stops with an unbound variable error on bash older than 4.4 when no arguments are forwarded
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/scripts/ic:128` (correctness)
- Evidence:
```text
exec claude --dangerously-skip-permissions "${claude_args[@]}"
```
- Why: The script runs with set -u and expands an array that is empty in the most common call (plain `ic` or `ic kimi`). Bash before 4.4 treats an empty array as unset under nounset, so the stock macOS shell (bash 3.2, which `env bash` finds when no newer one is installed) stops with 'claude_args[@]: unbound variable' before claude starts.
- Fix: Use the portable form "${claude_args[@]+"${claude_args[@]}"}" on both exec lines.
- Orchestrator check: src/superclaude/scripts/ic:23 sets nounset, line 84 creates an empty array and lines 128 and 130 expand it bare; src/superclaude/cli/ic.py:15 runs whatever bash is first on PATH. Other scripts in this repository already use the guarded form (for example src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh:162), which supports the old-bash claim; I did not run bash 3.2.

### src-python M13. Installer rewrites ~/.claude/settings.json in place with one fixed backup name
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/install.sh:165` (data-integrity)
- Evidence:
```bash
with open(settings_path, "w") as f:
```
- Why: The file that holds every hook and permission is truncated and rewritten directly, so an interrupted run (full disk, kill) leaves it empty or cut short and Claude Code then starts with no hooks. The backup at line 161 is always `settings.json.bak`, so a second run overwrites the only good copy. retention.py in the same folder already writes this file through a temporary file and os.replace with a time-stamped backup (lines 160-177).
- Fix: Write through a temporary file in the same folder and os.replace, and use a time-stamped backup name, as retention.py write_settings does.
- Orchestrator check: src/superclaude/skills/ccsession-tag/install.sh:161 copies to the fixed name settings.json.bak and line 165 opens the settings file for writing in place. retention.py:160-177 in the same folder writes through a temporary file and os.replace with a time-stamped backup.

### src-python M14. Prune calls a saved name stale when its conversation lives in a symlinked project folder, which ccsession itself still opens
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/session_keep.py:416` (data-integrity)
- Evidence:
```python
or folder.is_symlink()
```
- Why: transcripts() and has_conversation() (line 471) skip every project folder that is a symbolic link, while the lookup ccsession uses to resume a session (scan_sessions.py line 54, os.path.isdir, which follows links) accepts such folders. A person who moved a project's session store to another disk and left a link gets every name of those sessions listed as 'conversation is gone' after the two day grace period, and prune --apply deletes the name files, marker and tab records, whatever their origin (lines 695 to 705). The conversations survive but the names a person gave them are lost.
- Fix: Treat a skipped symlinked folder as 'inventory incomplete' (set complete to False, and return True from has_conversation), so nothing is called gone while such a folder exists, or apply one shared rule in both scripts.
- Orchestrator check: session_keep.py:414-419 (transcripts) and :471 (has_conversation) skip a project folder that is a symbolic link without marking the inventory incomplete, while scan_sessions.py:54 uses os.path.isdir, which follows links. plan (lines 698-705) then lists names of those sessions as stale after the two day grace (line 65) and apply_plan (lines 857-865) deletes the name file when has_conversation says no. The delete happens only after the confirmation step on lines 1198-1203, which shows the plan.

### src-python M15. The inventory checks git in the working directory, not in the target, and applies target-relative exclusion rules to paths that are not target-relative
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:63` (correctness)
- Evidence:
```bash
if FILE_LIST=$(git ls-files -- "$TARGET" 2>/dev/null | apply_scope); then
```
- Why: Line 62 asks whether the current directory is a repository; a target outside it makes git ls-files fail, the error is hidden, and the script prints 'Total files: 0' with exit 0. With a target such as sub/dir the paths start with sub/dir/, so the anchored rules (^_bmad/, ^\.claude-audit/) never match. In the find branch the paths keep the target prefix, so a project stored under any dotted folder (for example /home/u/.local/proj) has every file removed by the hidden-path rule and again reports zero files without an error.
- Fix: cd into the target first and list '.', so both branches produce target-relative paths, and fail with a message when git ls-files itself fails.
- Orchestrator check: repo-inventory.sh:62 asks git about the current directory, not $TARGET; line 63 hides the ls-files error and apply_scope returns 0 for empty input (lines 43-44), so a target outside the repository prints 'Total files: 0' with exit 0. Paths keep the target prefix in both branches (line 63 and line 73, where sed only strips './'), so the anchored rules on line 20 do not match under a sub-folder target and the hidden-path rule removes every file of a target under a dotted folder.

### src-python M16. Test files in common languages are classified as backend, so the tests domain is nearly empty
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:130` (correctness)
- Evidence:
```bash
*.py|*.go|*.rs|*.java|*.rb|*.php|*/api/*|*/services/*|*/models/*|*/controllers/*)
```
- Why: The case statement takes the first match, and the extension patterns for infrastructure (*.sh, *.yml), frontend (*.tsx) and backend (*.py, *.go and so on) come before the *test*|*spec* pattern. tests/test_x.py is therefore 'backend' and a .tsx spec is 'frontend'. The batch order on line 167 puts tests before backend on purpose, which this ordering defeats.
- Fix: Move the *test*|*spec* case (better: */tests/*, */test_*, *_test.*, *.test.*, *.spec.*) above the extension cases.
- Orchestrator check: repo-inventory.sh:124-133: the case takes the first match and the *.sh/*.yml, *.tsx and *.py/*.go patterns come before *test*|*spec* on line 132, so tests/test_x.py is 'backend'. Only test files with an extension not listed earlier (for example .js or .ts) reach the tests domain.

### src-python M17. Batch numbers restart at 1 for every domain because the counters change inside a pipeline subshell
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:188` (correctness)
- Evidence:
```bash
echo "$domain_files" | while IFS= read -r file; do
```
- Why: In sh the loop on the right of a pipe runs in a subshell, so the changes to batch_num and file_count are lost when the loop ends. Every domain therefore starts again at batch-1 with a count of 0 (confirmed with an in-memory snippet). Files of different domains share the same batch label, a batch can hold several times batch_size files, and the 'Estimated batches' line no longer matches the labels the audit agents are given.
- Fix: Feed the loop from a here-document or a temporary variable instead of a pipe (for example 'while ...; done <<EOF' with the list), or number the lines with one awk call over the ordered list.
- Orchestrator check: repo-inventory.sh:188-194 changes batch_num and file_count inside the right side of a pipe (a subshell in sh), so the values set on lines 164-165 are unchanged when the next domain starts: every domain is numbered from batch-1 again, while line 200 computes the batch count from the total.

### src-python M18. The session log folder name is built with a different rule from the one Claude Code uses
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:31` (correctness)
- Evidence:
```bash
ENCODED_CWD="-$(echo "$ABS_PROJECT" | sed 's|^/||; s|/|-|g')"
```
- Why: Only '/' is turned into '-'. The sibling ccsession script states the store folder name is the path with every byte that is not a letter or digit turned into '-' (scan_sessions.py lines 27-28 and 44). A project path that holds '.', '_' or a space (for example /home/u/my_project or anything under a dotted folder) therefore gives a folder that does not exist, so session_log_dir_exists is false and recent_sessions is empty although logs are there.
- Fix: Replace every character outside A-Za-z0-9 with '-' (sed 's|[^A-Za-z0-9]|-|g' on the absolute path).
- Orchestrator check: bootstrap_scan.sh:31 turns only '/' into '-'. The repository's own code uses the every-non-letter-or-digit rule for the same folder name (ccsession:1696 want=${cwd//[^A-Za-z0-9]/-}, scan_sessions.py:27-28 and :44), and the session store on this machine holds folders such as ...IronClaude--dev-worktrees-..., where '.dev' became '-dev'. A path with '.', '_' or a space gives a folder name that does not exist.

### src-python M19. The scan exits with no output when find meets one unreadable folder
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:60` (correctness)
- Evidence:
```bash
find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null \
```
- Why: The script runs with set -euo pipefail. find returns non-zero when any folder under the project cannot be read (a root-owned cache or volume folder is enough), pipefail carries that status through the pipeline, and the top-level assignments on lines 137 to 141 then end the script under set -e with exit 1 and nothing printed. The same shape was confirmed with an in-memory snippet (exit 1, the next line never ran). The skill then treats the whole project as bootstrap_failed.
- Fix: End the find pipeline in recent_files with '|| true' (as mtime_of already does with '|| echo ""'), so a partial listing is still reported.
- Orchestrator check: bootstrap_scan.sh:8 sets -euo pipefail; recent_files (lines 60-61) pipes find into sed, so a find exit of 1 for an unreadable folder becomes the status of the command substitution on lines 137-141, and the assignment ends the script before the heredoc on line 143 prints anything.

### src-python M20. A git worktree or a subfolder of a repository is reported as not a repository
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:73` (correctness)
- Evidence:
```bash
if [[ -d "$ABS_PROJECT/.git" ]]; then
```
- Why: In a linked worktree .git is a file, not a folder, so the test is false and the scan prints is_repo false with no dirty count and no last commit. This project and its users work in worktrees by rule, so crash recovery loses the git signal exactly where it is used. A project path that is a subfolder of a repository fails the same way.
- Fix: Ask git instead: git -C "$ABS_PROJECT" rev-parse --is-inside-work-tree >/dev/null 2>&1.
- Orchestrator check: bootstrap_scan.sh:73 tests [[ -d "$ABS_PROJECT/.git" ]]; in a linked worktree .git is a file and in a subfolder it is absent, so line 82 prints is_repo false. No other git check exists in the script.

### src-python M21. The scan builds its JSON by pasting text, so a backslash or control character in a commit subject or path gives invalid JSON
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:78` (correctness)
- Evidence:
```bash
last_commit=$(git -C "$ABS_PROJECT" log -1 --format='%ci %h %s' 2>/dev/null | head -1)
```
- Why: Line 80 escapes only double quotes in the commit subject. A subject that holds a backslash (for example a regex such as \d or a Windows path) or a tab makes the whole document unparseable. The project path, session paths with spaces (awk prints only $2 on line 68), file names and the raw since value on line 147 are pasted the same way. The skill reads malformed JSON as a failed scan for the project.
- Fix: Build the output with jq -n --arg (or one small Python call) instead of printf and a heredoc, so every string is escaped.
- Orchestrator check: bootstrap_scan.sh:79-80 escapes only double quotes in the commit subject and the diff summary; a backslash or tab goes into the JSON as is. Lines 68, 129, 136-141 and 145-148 paste paths and the raw since value with no escaping, and awk '{print $2}' on line 68 cuts a session path at the first space.

### src-python M22. Flags written after the source path are read only while that file exists, so a waived managed run cannot write its final contract after the archive move
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:199` (correctness)
- Evidence:
```python
if source and os.path.isfile(source[0][0]):
```
- Why: command_waives (line 739) reuses this scan on the --command text at the end of the run. A managed package is moved from to-do/ to done/ before that last write call (refs/unattended.md line 102 tells the caller to pass the new done/ paths for --plan and --ledger, but --command stays the exact original line). The source path in the command no longer exists, so every token after it is treated as text, --waive-plan-review is not seen, and check_review_proof refuses with 'it has no plan-review proof'; passing a waived --plan-review-json is refused as contradicting the command. The same happens when the helper runs from another working directory than the one the relative source path was typed in. Flags placed before the source are not affected.
- Fix: In command_waives scan the tail for the standalone unquoted --waive-plan-review token without the file-exists condition (or accept the first source token as a file when it equals the old to-do path of --plan).
- Orchestrator check: unattended_report.py:199 reads options after the source only when the source path is an existing file; command_waives (lines 730-739) reuses parse_line, and build_contract (lines 958-969) then refuses a waived review file (line 964) or leaves review None so check_review_proof (lines 888-902) refuses. refs/unattended.md:102 has the package moved to done/ before the write call while line 101 keeps --command as the original line, so the to-do path in it no longer exists.

### src-python M23. A piece id such as "Complexity:" or "spec-route:" forges a headline line inside the estimate block
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:304` (correctness)
- Evidence:
```python
_TOKEN = re.compile(r"^[^\s|]+$")
```
- Why: A piece id only has to be free of spaces and pipes, and the block writes each piece as `- <id> | <kind> | ...` at the start of a line. A piece line `- Complexity: | code | 3 hours | a.py | x` from the estimate agent (which reads issue text written by other people) passes validation and then matches the `^- Complexity:` pattern, so the summary holds two Complexity lines: every later `apply` is refused with `two Complexity lines`, and an id of `spec-route:` makes the route-raise rule see two route lines and skip. The same re-check in `_usable_breakdown` also lets a newline in `text` through when the validated JSON file was edited.
- Fix: Restrict id and kind to a closed character set (for example `[A-Za-z0-9_.-]+`, no colon) in `parse_piece` and `_usable_breakdown`, and reject a newline in any piece field.
- Orchestrator check: estimate_lookup.py:304 accepts any id without spaces or pipes, parse_piece (360-389) and _usable_breakdown (1220-1255) add no colon check, and _piece_line (1271) writes the id right after '- ' at line start, so an id 'Complexity:' matches _COMPLEXITY_LINE (712). _refusal (1376-1384) runs on the summary before the block is replaced (1565), so every later apply is refused; _raise_route (1339) skips on two route lines. The text field is only checked to be a string (1239), so a newline passes.

### src-python M24. A failed read of the issues still replaces candidates.json with an empty list and deletes the index parts
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:181` (data-integrity)
- Evidence:
```python
records, skipped = result if result is not None else ([], 0)
```
- Why: The docstring says a failed read is never an empty list of issues, yet on a failed `gh` call the script writes `[]` to `candidates.json` and removes every `index-*.txt` before it exits 1. Run on that folder, `build_shortlist.py` exits 0 with zero parts and `merge_related_issues.py` writes the row `the screen flagged no issue`, so the only thing between a GitHub outage and a clean "no related issue" result is the caller obeying the exit code; a good earlier fetch in the same folder is lost too.
- Fix: On a failed read write nothing (or remove candidates.json and the index parts) and return 1, so the later steps exit 2 on the missing file.
- Orchestrator check: fetch_candidates.py:181-184 turns a failed read into an empty list, writes '[]' to candidates.json and write_parts (153-154) deletes every index part before the exit 1 at 190-192. build_shortlist.py:114-145 then finds zero parts and returns 0, and merge_related_issues.py:55 holds the 'the screen flagged no issue' row. Exit 1 and the printed line do signal the failure, so the damage needs a caller that goes on anyway.

### src-python M25. An unwritable --out makes issue_prepare exit 1 with a traceback after its GitHub writes were made
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1482` (api-contract)
- Evidence:
```python
target.write_text(
```
- Why: The documented meaning of exit 1 is `the issue could not be read (nothing written)`. `write_out` runs after every assignee, label, field and Project write, and an OSError there (a folder that cannot be created, `--out` naming a directory) is not caught, so the run ends with a traceback and exit 1 although the issue was changed. The skill turns exit 1 into the one line `prepare unchecked`, so the person is told nothing was checked when writes happened.
- Fix: Catch OSError around `write_out`, print a `note:` line and keep the exit code the report gives; write the file through a temporary file and a rename.
- Orchestrator check: issue_prepare.py:1479-1484 write_out has no OSError handling and main (1523-1528) calls it after prepare made its writes, so a bad --out ends in a traceback with exit 1, which line 46 documents as 'the issue could not be read (nothing written)' and SKILL.md:115 turns into 'prepare unchecked'. The item lines are printed at 1524-1525 before the crash, so they are not lost from stdout.

### src-python M26. A failed exclude-baseline write is thrown away and the launch still reports the pre-push hook as owned
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2122` (error-handling)
- Evidence:
```python
install_l2(wt)
```
- Why: `install_l2` returns `("unavailable", why)` when `_l2_write_exclude_baseline` fails (for example no `/usr/bin/git`, or the hooks folder is not writable), but its answer is discarded and `l2_status`, which never looks at the baseline file, answers `owned`. The claim then prints `L2 pre-push: owned` and starts the agent, and the hook later refuses every governed push with `no exclude baseline for this worktree`, with nothing in the launch result that explains it.
- Fix: Keep install_l2's answer when it is `unavailable` for a baseline reason and add it as a W-L2-ABSENT note, or make `l2_status` check that the baseline file exists.
- Orchestrator check: orca_worktree.py:2122 discards the answer of install_l2, and 2123 reports l2_status, whose check (_l2_entry_verdict, 1432-1458) never looks at the exclude baseline file; _l2_with_baseline (1679-1684) is the only place that turns a failed baseline write into unavailable. launch-level-pre-push.sh:705 then refuses with 'no exclude baseline for this worktree'. The push fails closed, so the harm is a wrong 'owned' line, not a bypass.

### src-python M27. The ClickUp skill cannot read the story list the planning skill writes today
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py:204` (api-contract)
- Evidence:
```python
if type(row.get(k)) is int and row[k] >= 0
```
- Why: read_handoff takes the issue number from a field named num, issue or key, and only when that field is a whole number. The planning skill writes handoff/stories.json with key as text (for example a repository nickname and a number joined by a hyphen) and the number under the name number, which read_handoff never looks at. Every row is therefore skipped with the warning that it has no issue number, so a run started with --previous pointing at a current handoff folder reviews zero previous stories and never settles the old ClickUp items. The tests only use an older fixture shape that still has num.
- Fix: Accept the number field (and the text key) that handoffs.build writes, and add a test that feeds read_handoff a stories.json produced by the planning skill's own build.
- Orchestrator check: clickup plan.py:200-213 takes the number only from num, issue or key when it is an int; planning handoffs.py:233-241 writes key as text (KEY-N) and the int under number, so every row is skipped with a warning. The older-folder reading is ruled out as far as the repo goes: the ClickUp SKILL.md (line 39), refs/apply.md and refs/texts.md define no stories.json shape and name no older folder, while the planning skill's refs/return-contract.md:33 lists handoff/stories.json among the run files the ClickUp skill reads; only the test fixtures (fixtures/handoff/iteration-4, test_flow.py:21) use the older num shape. Lowered from high: the miss is visible (intake prints 0 stories, derive adds the warnings to the findings at iterclick.py:506), nothing wrong is written, and the default path without --previous (previous_from_plan) is not affected.

### src-python M28. Any error outside a short list ends a verb in a traceback with the exit code of a failed check
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:289` (error-handling)
- Evidence:
```python
except KNOWN_ERRORS as exc:
```
- Why: The file header promises exactly one ITERPLAN line and one record line per call, with exit 1 meaning a check failed. Only usage errors and eight named error classes are caught. A missing input file (FileNotFoundError in pairs), output from GitHub that is not JSON (json.loads in Gh.api_json), a damaged facts.json, or a KeyError or TypeError from run data all escape: no ITERPLAN line, nothing in record.md, and Python's exit code 1, which the calling agent reads as an ordinary failed check.
- Fix: Add a last except Exception in _main that prints an ITERPLAN error line with the exception class, logs it to record.md and returns a distinct exit code (2), and catch ValueError around json.loads of GitHub output in gh.py as a read failure.
- Orchestrator check: iterplan.py:287-290 catches only UsageError and the eight classes of KNOWN_ERRORS (lines 64-73). json.loads at gh.py:338 and 350 is unguarded, the read_text at iterplan.py:963 can raise FileNotFoundError, and KeyError or TypeError from run data escape too: no ITERPLAN line, no record line, Python exit 1, against the header at iterplan.py:8-11.

### src-python M29. A refresh makes the new snapshot current before the later waves are marked unfinished
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:524` (data-integrity)
- Evidence:
```python
snapshot.write_pull(ctx.run, out)
```
- Why: In pull --refresh the new snapshot and tables are written first, then carryover and ongoing are rebuilt with live GitHub reads, and only at the end does state.clear_from mark waves 2 and later as not ended. If one of those reads fails (three failed tries raise an error with exit 3) the run keeps cards, themes, selection and even the approval marked as ended while they now sit on a different snapshot and stale carryover and ongoing tables.
- Fix: Call state.clear_from(ctx.run, 2) before write_pull (or directly after it, before any network read), so a failure can only leave the run less finished, never more.
- Orchestrator check: iterplan.py:524 writes the new snapshot and makes it current, lines 527-537 then call carryover_rows and ongoing_rows which read GitHub live (snapshot.py:544 comments, 447 branches), and only line 538 calls state.clear_from(run, 2). A GhError there is caught at iterplan.py:289 and returns exit 3 with waves 2 and later and the approval (state.py:109-115) still marked ended.

### src-python M30. An approval time without a time zone is accepted and then crashes apply
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:111` (correctness)
- Evidence:
```python
if not _time(newest.get("read_at", "1970-01-01T00:00:00Z")) > _time(row["time"]):
```
- Why: ruling approve checks --at only with datetime.fromisoformat, which also accepts a time with no zone (2026-12-25T10:00:00) or a bare date, and stores it in approvals.tsv. apply --approved then compares that zone-less time with the live read's time, which has a zone, and Python raises TypeError. The driver does not catch TypeError, so apply ends in a traceback for that approval every time until a new approval is recorded.
- Fix: In _approve refuse an --at value whose parsed time has no time zone (or treat it as UTC in both places), and make _time attach UTC when the zone is missing.
- Orchestrator check: iterplan.py:1764-1769 checks --at only with datetime.fromisoformat and line 1812 stores it as given; apply.py:111 compares it with read_at, which always carries Z (live.py:360 via state.iso), so a zone-less value raises TypeError. _apply catches only BriefError and QaRefused (iterplan.py:1869) and KNOWN_ERRORS (line 64-73) has no TypeError, so apply ends in a traceback each time.

### src-python M31. The team file check accepts values that later waves cannot handle
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py:189` (correctness)
- Evidence:
```python
_obj(p["access"], f"people[{i}].access", keys, keys)
```
- Why: validate checks which keys exist but not their values. An access level such as admin passes and then raises KeyError in selection.effective_access once a live read is known; a share of 0.5 or 0 passes and makes Fraction raise in assignment.ratio; an unknown release.status_word raises KeyError in intake.resolve_release; two people or two repositories with the same id or key silently overwrite each other in the lookup tables; and role, status, load, launch, project_number and the owner/name shape of repo are never checked. Each of these fails several waves after intake with a traceback, not at intake with the key path the module promises.
- Fix: Check each of these values in validate (closed word lists, a positive whole number for share and project_number, unique ids and keys, an owner/name pattern for repo) and refuse with the key path.
- Orchestrator check: config.py:189 checks only the keys of access, and share, status_word, role, status, load, launch, project_number and duplicate ids are never checked (config.py:176-253). selection.py:118 does ACCESS_RANK[v] over none, read, write only; assignment.py:121 builds Fraction(held, share), which fails for 0 or 0.5; intake.py:223 indexes status_words by the configured word; gh.py:99 builds the repository map by key so a duplicate overwrites.

### src-python M32. Templates said to be filled in one pass are filled name by name, so text from issues can break or rewrite the plan
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py:28` (correctness)
- Evidence:
```python
out = out.replace("{{" + name + "}}", value)
```
- Why: The module text says both templates are filled in one pass, but fill replaces one name after another over the whole text, including the values already put in. Section values hold text that workers wrote from issue text (gate text, questions, theme names, evidence) and render.untrusted_title does not remove curly braces. Such text containing a later field name (for example {{SECTION_12}} or {{RUN_ID}}) is replaced by that field, and any other upper-case name in double braces makes build map, build handoffs or brief fail with 'the template has fields nobody filled'. The ClickUp skill's own renderer does this correctly with a single regular-expression pass.
- Fix: Fill with one re.sub over the template, as items.render in the ClickUp skill does, and look for leftover fields in the template only.
- Orchestrator check: planrecord.py:26-28 replaces one name after another over the whole text, values already put in included, although planrecord.py:3 says one pass; render.py:44-46 removes backticks, angle and square brackets but not curly braces. Worker or issue text holding an upper-case name in double braces is either replaced by a later field or trips the leftover check at planrecord.py:29-31. The ClickUp renderer at items.py:156 uses one regular-expression pass.

### src-python M33. One made-up prerequisite number in a card stops the plan review with a GitHub read error
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py:85` (correctness)
- Evidence:
```python
issue = g.issue(*keymod.parse_key(d))
```
- Why: check_card accepts any well-formed key of a configured repository as a prerequisite, on purpose, because it may be closed. Here that key is read with Gh.issue, which treats a 404 as a failure: three tries, then the error E-ITER-GH-READ with exit 3. A worker that wrote a number that does not exist (or names a deleted issue) therefore blocks prepare qa every time with a message about GitHub being unreadable, and the 'not-found' fallback two lines below can never be reached.
- Fix: Read the prerequisite with api_json_optional and print not-found when it returns nothing.
- Orchestrator check: qareads.py:85 reads a prerequisite that is not in the plan with Gh.issue, which is api_json (gh.py:365-366) and so read without not_found_ok: a 404 is retried three times and raises E-ITER-GH-READ exit 3 (gh.py:313-317). The not-found default at qareads.py:87 cannot be reached for a missing issue, and cards.py:377-385 accepts any well-formed key of a configured repository on purpose.

### src-python M34. A card ruling's value is not checked against the field's word list and can crash select
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py:187` (correctness)
- Evidence:
```python
if field not in VOCAB["card_fields"]:
```
- Why: For a ruling of kind card only the field name is checked; the value is stored as given and later written straight into the card by apply_card_rulings. A mistyped value for iteration-fit (anything outside the closed words) reaches FIT_TIER[fit] in selection and raises KeyError, so select dies with a traceback instead of the ruling being refused when it was recorded. The story key part of the card ruling's key is not checked either.
- Fix: In _check_value validate the story key and, for the fields that have a closed word list (the same map check_card uses), refuse a value outside it.
- Orchestrator check: rulings.py:185-188 checks only the field name of a card ruling (card is not in STORY_KEY_KINDS at lines 33-50, so the story part is unchecked too); selection.py:342 writes the value into the card and selection.py:256 does FIT_TIER[fit] with only three keys (lines 24-28). An iteration-fit value outside the closed words that is not caught by rules 9 to 11 raises KeyError in decide, which _select (iterplan.py:1195) does not catch.

### src-python M35. Finish gate lets a conflicted file with conflict markers through when the manifest leaves it out
- Severity: **medium** (reviewer grade high; claude-only, verifier uncertain)
- File: `src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh:285` (correctness)
- Evidence:
```bash
git diff --cached --name-only --no-renames --ignore-submodules=none -z "$MT_OID" \
```
- Why: The marker count of step 4 runs only over the paths the manifest names, and step 5 only requires every other path to equal the merge-tree result. The tree that git merge-tree --write-tree writes for a conflict stores the conflicted file WITH its conflict markers (checked in a throwaway repository). So a conflicted path that the session stages unchanged and does not list in the manifest equals the merge-tree result, is never counted for markers, and is committed with markers in it. The manifest is built from a list of resolved paths the session supplies (finish_manifest), so the gate depends on the very session it is meant to check.
- Fix: Count markers for every path, not only manifest paths: for each path where the merge-tree result differs from both parents (or simply every path changed against HEAD), compare the marker count of the staged blob with its merge-base blob. Alternatively require the manifest to name every path that git merge-tree reports as conflicted.
- Orchestrator check: Read src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh:258-292: the marker count does run only over manifest paths and nothing forces the manifest to name every conflicted path (conflicts.py:1287-1316 takes the session's list). But the failure needs the staged file to be byte-equal to the merge-tree blob, and probe-merge.sh:227 runs git merge-tree with no conflict style while refs/conflict-mechanical.md:79 runs the real merge with merge.conflictStyle=zdiff3, so the marker text should differ and step 5 should refuse; whether they can be equal (for example with zdiff3 in stored git config) is git behaviour that reading cannot settle.

### src-python M36. Every release-testing command refuses once the repository has 500 open issues
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:288` (correctness)
- Evidence:
```bash
list=$(gh issue list --repo "$R" --state open --limit 500 --json number,title,body,author </dev/null 2>&1) ||
```
- Why: find_candidates lists all open issues with their bodies and filters by author and title afterwards; at 500 results it refuses gh_failed on purpose. It is called by file-tests.sh open and rows, by record.sh result, build and post, and by record.sh check, which release.sh uses as its gate, so in a repository with 500 or more open issues no candidate can be opened, recorded or released. Each call also downloads up to 500 issue bodies, once per posted row result. Standard error is merged into the JSON as well, so any warning gh prints on a successful call turns into the refusal 'printed no JSON array'.
- Fix: Let GitHub do the filtering: pass the author and a title search to gh issue list so only the candidate parents come back, and keep stderr in a separate file as the other gh calls of this file do.
- Orchestrator check: common.sh:288-294 lists open issues with --limit 500 and bodies, merges stderr into the JSON with 2>&1, and refuses gh_failed at 500 results; callers are file-tests.sh:351 and 518, record.sh:367 (find_parent) and record.sh:988 (check, used by release.sh:172-196). The refusal at 500 is a deliberate fail-closed choice stated in the comment at 290-291; the claim that gh prints a warning on stderr during a successful call is not something the code shows.

### src-python M37. The review cap of a loop can be raised on any re-review with --cap
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:423` (correctness)
- Evidence:
```python
if prior_n >= args.cap:
```
- Why: begin compares the prior review number with the --cap of the current call only. The cap the loop started with is in the prior sentinel (review=N/cap) and in the prior begin record, but it is only checked to be digits and never compared. A re-review started with --cap 9 after review 4 therefore opens review 5, although the script's own cap sentence says a fifth review never runs. The rubric hash is bound to the loop this way; the cap is not.
- Fix: On --re-review read the cap from the prior begin record (or the sentinel) and stop with exit 5 when args.cap differs, as is done for the rubric hash.
- Orchestrator check: stoprule.py:416 checks the prior sentinel's review=N/cap only as digits, line 423 compares prior_n with args.cap of this call, and line 469 stores args.cap; the prior cap is never compared, while the rubric hash is (lines 444-454). It needs a caller that passes a larger --cap on purpose or by mistake (default 4 at line 1951).

### src-python M38. A second claim line with the same id overwrites the status of a confirmed claim
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:948` (correctness)
- Evidence:
```python
out[cid] = entry
```
- Why: seal writes one mark per claim line; a repeated id only gets the issue id-missing-or-duplicate, and the second seal is final whatever issues remain. claim_statuses then walks the marks in order and stores each under its id, so the later mark (form_ok false, status minor-form) replaces the earlier one that a grader confirmed as blocking. The confirmed finding drops out of the verdict, the reviser brief and the frozen priors of the next review; the lookups by id (claims, marks) also keep only the last line.
- Fix: Make a duplicate or missing id a hard stop at the final seal (exit 5) instead of a minor-form mark, or key marks and statuses by line position rather than by id.
- Orchestrator check: stoprule.py:543-545 only adds the issue id-missing-or-duplicate, lines 588-613 write one mark per claim line on the final seal, and claim_statuses (931-948) stores each mark under its id, so the later form_ok=false mark turns a graded-confirmed id into minor-form; claims and marks dicts at 724-725 and 1178 also keep the last line. One softening fact the finding leaves out: minor-form is a demoted status (line 962), so the PASS-time audit still sees the id and can reinstate it.

