**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 9 of 17. The auggie pass did not run.**

### src-python M39. A claim line without an id key crashes every later step of a sealed report
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1178` (error-handling)
- Evidence:
```python
claims = {c["id"]: c for c in of_kind(records, "claim")}
```
- Why: seal tolerates a claim with no id (issue id-missing-or-duplicate) and the second seal seals it anyway. After that grade-prep (line 724), finalize and verdict (this line) and check index c["id"] directly and raise KeyError; an id that is a list raises TypeError in seal itself at line 545. main catches only Stop, so the run ends with a traceback and exit 1, which is not one of the documented codes 0, 3, 4, 5, 6, and the sealed ledger may not be edited to repair it.
- Fix: Refuse a claim whose id is not a non-empty string before sealing (exit 5), and catch KeyError, TypeError and ValueError in main as a stop on bad input.
- Orchestrator check: stoprule.py:542-545 tolerates a claim with no id (a list id raises TypeError at seen.add, line 545), the second seal seals it, and c["id"] at lines 724, 1178 and 1653 then raises KeyError; main (2053-2057) catches only Stop, so the run ends in a traceback outside the exit codes listed at line 8. The grade-prep crash at 724 happens only when at least one batch is pending.

### src-python L1. Stale second version file reports 0.4.0 while the package is 6.5.0
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/__version__.py:3` (dead-code)
- Evidence:
```python
__version__ = "0.4.0"
```
- Why: The package version is defined in src/superclaude/__init__.py (6.5.0, matching pyproject.toml) and every reader imports it from there. This file is imported by nothing, is not updated by the release scripts, and gives a wrong answer to anyone who runs `from superclaude.__version__ import __version__`.
- Fix: Delete the file, or make it re-export the value from the package.
- Orchestrator check: src/superclaude/__version__.py:3 says 0.4.0 while src/superclaude/__init__.py:8 and pyproject.toml:7 say 6.5.0; every reader found imports from the package itself and scripts/release_prep_write.py:104 updates only pyproject and __init__.py.

### src-python L2. The contracts constant registry has no consumer, yet a lint step guards it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/contracts/__init__.py:62` (dead-code)
- Evidence:
```python
ID_PATTERNS: Final[dict[str, str]] = {
```
- Why: A search of src finds no import of ID_PATTERNS, CONVERGENCE_THRESHOLDS, GATE_FIELD_NAMES, THRESHOLDS, RETURN_CONTRACTS, AdversarialReturn or roadmap_ids_pattern outside this module and the lint tool; the only importers of the package take the progress submodule. The docstring describes consumers in a 'former roadmap runner'. The module calls itself the single source of truth for values nothing reads, and the lint tool spends a Makefile check protecting them.
- Fix: Confirm with tests and scripts outside src, then remove the unused constants and the lint check together, or record which consumer is planned.
- Orchestrator check: A search of all Python files finds the constants of src/superclaude/contracts/__init__.py used only in that file, src/superclaude/tools/arch_lint.py and tests/contracts/test_arch_lint.py; the three importers in src/superclaude/cli take only the progress submodule. Makefile:520-522 runs the lint.

### src-python L3. Ledger with verdict lines but no start line skips the plan-changed check
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/contracts/progress.py:422` (correctness)
- Evidence:
```python
if ledger.started:
```
- Why: The plan pin is compared with the current plan and source hashes only when the ledger has at least one start line. A ledger that holds 'complete' verdict lines and no start line (counted as 'unstarted' tasks) is measured as done against whatever plan text is passed in, with no pin required, so completed counts survive a changed plan. The schema lists a reason 'orphan-complete' for this case that the producer never emits.
- Fix: Require and compare the pin whenever the ledger has any task record, or return the orphan-complete reason for verdicts without a start.
- Orchestrator check: src/superclaude/contracts/progress.py:422-428 compares the pin only when a start line set 'started' (line 184); verdict-only tasks count as done at 235-243, and 'orphan-complete' appears only in src/superclaude/contracts/progress.schema.json:118. The task ids must still exist in the plan (line 420).

### src-python L4. The documented usage example of intelligent_execute is blocked by its own confidence gate
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/execution/__init__.py:14` (docs)
- Evidence:
```python
context={"project_index": "...", "git_status": "..."},
```
- Why: For the example task 'Create user authentication system' the clarity stage scores 0.55 (four words costs 0.15), the context stage at most 0.5 because current_branch is missing, and the weighted total is at most 0.675, below the 0.7 threshold. The example returns status 'blocked' and runs nothing. No code in src calls intelligent_execute, the reflection engine or the self-correction engine; only ParallelExecutor is used (by the swarm command).
- Fix: Fix the example, or remove the three unused pieces and keep parallel.py.
- Orchestrator check: Recomputed from src/superclaude/execution/reflection.py:168-213 and 294-334: clarity 0.55, mistakes at most 1.0, context at most 0.5, weighted total 0.675, below the 0.7 threshold at line 122, so the example at src/superclaude/execution/__init__.py:12-16 returns 'blocked'. No caller of intelligent_execute exists in src or tests.

### src-python L5. intelligent_execute treats a None return value as a failure and discards the real exception
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/execution/__init__.py:134` (correctness)
- Evidence:
```python
if result is None
```
- Why: ParallelExecutor stores None for a task that raised and also for a task that legitimately returned None, and this caller cannot tell them apart. Any operation that only has a side effect (most callables) is reported as partial_failure and written to the mistake memory as 'Operation returned None', while a task that really raised loses its exception (task.error is never read; the code comment says 'Placeholder - need actual error').
- Fix: Read failures from the tasks (status FAILED and task.error) instead of from the result value, and pass the real error text to the root-cause step.
- Orchestrator check: src/superclaude/execution/__init__.py:131-149 counts every None result as a failure and never reads task.error, while src/superclaude/execution/parallel.py:233 and 241 store None for both a None return and a raised task. Lowered to low because a search of src and tests finds no caller of intelligent_execute outside its own module.

### src-python L6. Executor divides by the measured run time, which can be zero
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/execution/parallel.py:203` (correctness)
- Evidence:
```python
actual_speedup = plan.sequential_time_estimate / total_time
```
- Why: total_time is a difference of two time.time() readings. On a platform with a coarse clock, or with trivial tasks, the difference can be exactly 0.0 and execute raises ZeroDivisionError after all tasks have finished, losing their results. The value is used only for a printed line, and is computed even when quiet is set (the mode the swarm command uses).
- Fix: Compute it only when printing and guard against zero, as plan() already does for its own estimate.
- Orchestrator check: src/superclaude/execution/parallel.py:202-203 divides by the elapsed time with no zero guard and outside the quiet check, unlike line 157; src/superclaude/cli/swarm/dispatch.py:424 uses this executor. Whether the clock difference is ever exactly zero depends on the platform, so this is a possible, not a shown, crash.

### src-python L7. A failed task does not stop the tasks that depend on it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/execution/parallel.py:241` (error-handling)
- Evidence:
```python
results[task.id] = None
```
- Why: The plan orders groups by dependency, but execute runs every later group whatever happened in the earlier one. A task that raised is recorded as None and its dependants still run on missing input. The plan step also reports duplicate task ids or a dependency on an unknown id as 'Circular dependency detected', which sends the reader to the wrong cause.
- Fix: Skip (and mark failed) any task whose dependency failed, and validate ids before planning.
- Orchestrator check: src/superclaude/execution/parallel.py:189-196 runs every group regardless of earlier failures and 239-241 records a raised task as None; lines 121-132 report duplicate ids or an unknown dependency as a circular dependency.

### src-python L8. Reflection reads a field that the mistake writer never stores
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/execution/reflection.py:265` (correctness)
- Evidence:
```python
for mistake in similar_mistakes[:3]:  # Show max 3
```
- Why: The loop prints mistake.get('mistake', 'Unknown') for each similar past mistake, but the only writer of reflexion.json (FailureEntry.to_dict in self_correction.py) stores id, task, failure_type, error_message and root_cause, never a 'mistake' key. Every warning therefore reads 'Unknown', so the past-mistake stage lowers the score without telling the user what happened.
- Fix: Read error_message (or root_cause.description) to match what the writer stores.
- Orchestrator check: src/superclaude/execution/reflection.py:266 reads the key 'mistake', but the entry fields written by src/superclaude/execution/self_correction.py:43-60 and 327 have no such key, so each warning reads 'Unknown'.

### src-python L9. Engine singletons ignore the repository path on every call after the first
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/execution/reflection.py:382` (correctness)
- Evidence:
```python
if _reflection_engine is None:
```
- Why: get_reflection_engine(repo_path) and get_self_correction_engine(repo_path) build the engine once and then return it for any later path, so a second repository in the same process reads and writes the first repository's memory folder. Both constructors also create docs/memory (and one writes reflexion.json) in the working folder as a side effect of being built.
- Fix: Key the cache by resolved path, or drop the singletons; create folders on first write, not in the constructor.
- Orchestrator check: src/superclaude/execution/reflection.py:382-387 and src/superclaude/execution/self_correction.py:397-402 build the engine once and ignore later paths; the constructors create docs/memory (reflection.py:78, self_correction.py:85) and self_correction.py:90-91 writes reflexion.json.

### src-python L10. Mistake memory file is rewritten in place and a damaged file crashes the error handler itself
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/execution/self_correction.py:338` (data-integrity)
- Evidence:
```python
with open(self.reflexion_file, "w") as f:
```
- Why: learn_and_prevent reads reflexion.json, changes it and writes it back by truncating the same file, with no temporary file, no lock and no fsync. An interrupted write or two processes writing at once leaves an empty or partial file; the next json.load at line 310 is not guarded, so it raises. In intelligent_execute that exception is caught by the outer handler, which calls learn_and_prevent again (line 180) and raises a second time, so the function that promised a result dict crashes. record_reflection in reflection.py has the same read-modify-write shape.
- Fix: Write to a temporary file in the same folder and os.replace it; guard the load in learn_and_prevent the way _find_similar_failures already does.
- Orchestrator check: src/superclaude/execution/self_correction.py:310-311 loads the file with no guard and 338-339 truncates it in place; in src/superclaude/execution/__init__.py:168-180 the handler calls learn_and_prevent again, which raises out of the function. src/superclaude/execution/reflection.py:359-368 has the same shape but is guarded. Lowered to low because nothing in src or tests calls this engine.

### src-python L11. Hooks README names the plugin folder as the place to edit, against the project rule
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/README.md:15` (docs)
- Evidence:
```markdown
1. Edit files in `plugins/superclaude/hooks/`
```
- Why: The project instructions say `src/superclaude/` is the source of truth. The plugin folder holds only 15 of the 22 hook scripts (it lacks ask-format-check, block-detached-background, estimate-agent-guard, worker-stop-guard, sc-recommend-phase0, reject-workspace-writes and pragmatic-subagent), so following the README would lose changes. The file also describes only hooks.json and says nothing about scripts/.
- Fix: Rewrite the README: edit under src/superclaude/hooks, then run the sync and the installer; list the scripts folder.
- Orchestrator check: src/superclaude/hooks/README.md:11-19 says to edit under plugins/superclaude/hooks and lists only hooks.json. plugins/superclaude/hooks/scripts holds 15 scripts against 22 under src/superclaude/hooks/scripts; the 7 named in the finding are the missing ones.

### src-python L12. Ask format check runs its Python check on every Orca task command
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/ask-format-check.sh:132` (performance)
- Evidence:
```bash
*ask*) ;;
```
- Why: The filter meant to pick out `orchestration ask` tests for the letters `ask` anywhere, which also matches `task`. Every `orca orchestration task-list`, `task-create` or `task-update` Bash call (the bulk of a coordinator's calls) passes both this filter and the same one at line 272, and then starts `superclaude asks check` with a 4 second cap inside a 5 second hook.
- Fix: Match the verb as a word, for example with `[[ $ASK_TEXT =~ orchestration[[:space:]]+ask([[:space:]]|$) ]]`.
- Orchestrator check: ask-format-check.sh:130-132 and :270-272 test for the letters ask anywhere in a text that holds orchestration, which matches task-list, task-create and task-update, so those calls reach `superclaude asks check` under `timeout 4` at line 335.

### src-python L13. External-change branch of the freshness gate can never run
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/freshness-pre-edit.sh:98` (dead-code)
- Evidence:
```bash
if [ -f "$CHANGES_FILE" ]; then
```
- Why: changes.jsonl is written only by freshness-file-changed.sh, which its own header says is not registered (lines 6-14) and which hooks.json does not list. So the `external_change` block, its message ('mtime change detected') and the changed_since_last_turn field of freshness-user-prompt.sh (lines 82-100) are dead. A file changed on disk by another tool after a Read is therefore not caught, although the block message and the instructions describe that protection.
- Fix: Either compare the file's modification time with the recorded read time inside the pre-edit hook (no watcher needed) or remove the dead branch and the claims about it.
- Orchestrator check: A search of src/superclaude finds freshness-file-changed.sh as the only writer of changes.jsonl; its header (lines 6-14) says it is not registered and hooks.json has no FileChanged entry. The branch at freshness-pre-edit.sh:98-105 and the field built at freshness-user-prompt.sh:82-100 therefore run only if someone registers the script by hand.

### src-python L14. Compaction of reads.jsonl takes a different lock from the hook that appends to it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/freshness-session-start.sh:41` (concurrency)
- Evidence:
```bash
exec 7>"$RF.lock"
```
- Why: The startup compaction locks `reads.jsonl.lock`, but freshness-post-read.sh appends under the per-session counter lock (`tool-call-counter/<session>.txt.lock`, line 34), so the lock excludes nothing. A read recorded by another session between the jq pass and the `mv` is lost, and that session's next Edit of the file is refused with 'you have not Read'. It needs a file over 5000 lines and a second active session, and the harm is one extra Read.
- Fix: Have the appender take the same `reads.jsonl.lock` for its append, or have the compaction append the tail it missed before the rename.
- Orchestrator check: freshness-session-start.sh:41 locks reads.jsonl.lock and replaces the file with mv at line 47, while freshness-post-read.sh:34 locks the per-session counter file and appends at line 53, so the two locks never exclude each other. The loss needs a file over 5000 lines (line 36) and an append between the jq pass and the mv.

### src-python L15. Memory index in the session start context is a row of frontmatter dashes
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/freshness-session-start.sh:66` (correctness)
- Evidence:
```bash
head -n 1 "$f" 2>/dev/null | cut -c1-80
```
- Why: The index takes the first line of each memory file, but the memory files start with a `---` frontmatter line (checked on one file of this host), so the injected field reads `memory_index=---;---;---;...` and carries no information. The folder key at line 61 also replaces only `/`, so a working directory with a dot, or a worktree whose memory lives under the main checkout's key, finds no folder at all.
- Fix: Read the `name:` or `description:` line of the frontmatter (or the first line after the closing `---`), or drop the field.
- Orchestrator check: freshness-session-start.sh:65-66 takes the first line of each lower-case-named memory file, and two memory files checked on this host start with ---. Line 61 replaces only slashes; for this worktree the resulting folder does not exist on this host, so here the field is simply omitted.

### src-python L16. Modified-file count also counts untracked and added paths that follow a space with a capital M
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/freshness-user-prompt.sh:71` (correctness)
- Evidence:
```bash
modified=$(printf '%s\n' "$porcelain_output" | grep -E -c '^.M| M|^M ' 2>/dev/null)
```
- Why: The middle alternative ` M` has no anchor, so it matches the status line `?? Makefile` or `?? docs/My notes.md`. Those untracked files are then counted both in the M figure and in the U figure of `dirty=<n>M/<n>U`, which the instructions tell the model to treat as ground truth.
- Fix: Anchor the pattern to the two status columns: `^.M|^M.`.
- Orchestrator check: freshness-user-prompt.sh:71 uses the pattern '^.M| M|^M ' whose middle part has no anchor, so a status line such as `?? Makefile` matches and is counted in both figures printed at line 78.

### src-python L17. Job identity hook starts uv and Python on every Bash call and its time limit fails open
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/launch-job-identity.sh:590` (error-handling)
- Evidence:
```bash
exec uv run --no-project python -I -c "$launch_identity_code" "$0" "$@"
```
- Why: Once the launch-level folder exists (line 21 tests only that), every Bash call of every session on the machine, governed or not, pays a `uv run` start before the hook can decide the session is ordinary. The hook has a 5 second limit in hooks.json (line 161). If uv is slow (cold cache, Python download, busy disk) the hook is cut off, Claude Code runs the command without the wrapper, no job record is written, and the pre-push hook then classes a push from that governed session as ordinary and skips all its checks. I did not test how Claude Code treats a timed-out PreToolUse hook; this rests on its documented non-blocking behaviour.
- Fix: Decide ordinary versus bound in shell before starting uv (the jq path at lines 31-50 already does this when uv is missing), and make the governed path fail closed on a slow start, for example by a short internal timeout that exits 2.
- Orchestrator check: launch-job-identity.sh:20-24 skips only when the launch-level folder is missing, and line 590 then starts uv and Python for every Bash call; hooks.json:161 gives the hook 5 seconds. Only that cost is confirmed: the claim that a timed-out hook lets the command run unwrapped and that the push check then treats the session as ordinary rests on Claude Code behaviour that the repository does not establish, so the severity is lowered from medium.

### src-python L18. Whole gh auth group is allowed in a governed session, including printing the token
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/hooks/scripts/launch-level-guard.sh:792` (security)
- Evidence:
```bash
'search '* | 'status '* | 'auth '* | 'browse '* | 'help '* | 'completion '*) ;;
```
- Why: The line treats every `gh auth` action as a harmless read. `gh auth token` prints the login token (the input the curl bypass in the first finding needs), and `gh auth logout`, `gh auth switch` and `gh auth setup-git` change the person's login state.
- Fix: Allow only `auth status` here and send the other auth actions to UNKNOWN.
- Orchestrator check: launch-level-guard.sh:792 lets every action of the gh auth group through with no class, so auth token, logout, switch and setup-git are all allowed in a governed session.

### src-python L19. MCP config JSON files are read by nothing and name unpinned packages
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/mcp/configs/context7.json:6` (dead-code)
- Evidence:
```json
"@upstash/context7-mcp@latest"
```
- Why: No code under src/superclaude/cli reads the six files in mcp/configs; the installer carries its own inline server table. Two of the files are marked deprecated inside themselves, one points at a local port that differs from the port in the matching MCP document, and the others launch whatever the newest published package version is (or an unpinned source checkout) with automatic yes. Anyone who copies these files runs unreviewed remote code.
- Fix: Delete the folder, or wire it to the installer and pin versions.
- Orchestrator check: No code under src reads src/superclaude/mcp/configs (the installer has its own table at src/superclaude/cli/install_mcp.py:47-61); only tests such as tests/cli/test_install_mcp_registry.py:53 open the files. Two files carry a deprecation notice, mindbase.json uses port 8001 while src/superclaude/mcp/MCP_Mindbase.md:26 uses 9400, and the packages are unpinned. Playwright's entry has no automatic-yes flag, a small overstatement.

### src-python L20. Unused helpers and a constant in the PM agent classes
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pm_agent/confidence.py:205` (dead-code)
- Evidence:
```python
def _has_existing_patterns(self, context: Dict[str, Any]) -> bool:
```
- Why: _has_existing_patterns and _has_clear_path are called by nothing, and four of the five scoring checks are self-described placeholders that only read a flag. In self_check.py the HALLUCINATION_RED_FLAGS list ('7 Red Flags', three entries, four as comments) is never read. Readers are told these classes detect things they do not.
- Fix: Remove the two methods and the constant, and say in the docstrings that the checks read caller-supplied flags.
- Orchestrator check: A search of src and tests finds _has_existing_patterns and _has_clear_path only at their definitions (src/superclaude/pm_agent/confidence.py:205, 228) and HALLUCINATION_RED_FLAGS only at src/superclaude/pm_agent/self_check.py:54; the four placeholder comments are at confidence.py:144, 162, 180 and 198.

### src-python L21. get_solution reports a known solution for errors that were only recorded, never solved
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pm_agent/reflexion.py:209` (correctness)
- Evidence:
```python
if self._signatures_match(error_signature, stored_signature):
```
- Why: The pytest hook records every failure of a marked test without a solution. On the next similar failure the lookup returns a non-empty dict whose solution, root_cause and prevention are all None; the documented usage (`if solution:`) then prints 'Known error - Solution' with nothing in it and skips the new investigation.
- Fix: Skip records that have no solution, or return None when the matched record has none.
- Orchestrator check: src/superclaude/pm_agent/reflexion.py:209-215 returns a non-empty dict for any matching record, even with solution None; src/superclaude/pytest_plugin.py:188-196 records failures with no solution, so the documented 'if solution:' check at reflexion.py:50 is true.

### src-python L22. Mistake document file name is built from an unchecked test name
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pm_agent/reflexion.py:266` (security)
- Evidence:
```python
filename = f"{test_name}-{date}.md"
```
- Why: test_name goes straight into a path. A name containing a slash (a parametrised test id such as test_x[a/b]) makes write_text fail with a missing folder, and a name with '../' writes outside docs/mistakes. The pytest hook does not reach this code today because it records no root cause, so only direct callers are exposed.
- Fix: Replace every character outside letters, digits, dot, dash and underscore before building the file name.
- Orchestrator check: src/superclaude/pm_agent/reflexion.py:264-267 puts test_name straight into the file name and 316 writes it; a slash or '../' in the name breaks or escapes docs/mistakes. The pytest hook does not reach it because line 135 needs a root cause or solution.

### src-python L23. CI log parser only recognises paths under src/ or tests/
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/ci.py:19` (correctness)
- Evidence:
```python
_RUFF_LINE = re.compile(r"(?P<path>(?:src|tests)/\S+\.py):(?P<line>\d+):\d+:\s+\S+")
```
- Why: The command is installed for use in other projects, but both patterns require the failing file to live under src/ or tests/. A project with any other layout (package at the root, lib/, app/) gets no findings from a failed lint or test job, so the automatic CI fix has nothing to act on.
- Fix: Match any relative path ending in .py, or take the allowed roots as a parameter.
- Orchestrator check: src/superclaude/pr_submit/ci.py:19-20: both patterns require the path to start with src/ or tests/, so a failed job in a project with another layout yields no findings.

### src-python L24. CI classifier reports clean for checks it does not understand
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/ci.py:55` (correctness)
- Evidence:
```python
return STATE_CLEAN
```
- Why: Only the buckets pending, fail and cancel and the state action_required are recognised. A list whose entries have a missing or unknown bucket (or are not objects at all) falls through to clean, even with expect_checks true. The head comparison on line 40 is also skipped when the payload has no head_sha, so a payload for an unknown head is classified instead of polled. The package fails closed everywhere else.
- Fix: Return clean only when every entry is an object with a bucket of pass or skipping; treat anything else as polling, and require head_sha when wait_sha is given.
- Orchestrator check: src/superclaude/pr_submit/ci.py:47-55 returns clean for a non-empty list whose entries have no known bucket or are not objects, and line 40 skips the head comparison when head_sha is missing. Low because it needs a malformed checks payload.

### src-python L25. conflict_action can raise although it is documented as never raising
- Severity: **low** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/conflicts.py:935` (api-contract)
- Evidence:
```python
if echoed and plan_reason not in _ECHO_PLAN_REASONS[plan_tier]:
```
- Why: The echo table holds frozensets, so a plan_reason that cannot be hashed (a list or dict from malformed input) raises TypeError in the membership test instead of returning DEFAULT_ACTION. merge_guard avoids the same trap on purpose by using a tuple.
- Fix: Check isinstance(plan_reason, str) first in the domain guard.
- Orchestrator check: src/superclaude/pr_submit/conflicts.py:935 tests membership in a frozenset (defined at 891-894), which raises TypeError for an unhashable plan_reason, while the docstring at 1043 says the function never raises. Only reachable with a wrongly typed argument.

### src-python L26. Expected-result guess reads the word 'issue' in a clean review as findings
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/contract_setup/candidate.py:325` (correctness)
- Evidence:
```python
if _has_augmented_body(evidence, "finding") or _has_augmented_body(
```
- Why: Any reviewer body containing 'issue' or 'finding' (including 'No issues found' and 'no findings') sets the expected classifier result to findings, and an entry with no author counts as the reviewer. The classifier then returns clean, the comparison fails, and validation blocks on the most ordinary clean payload until the operator overrides the answer by hand.
- Fix: Derive the default from the classifier's own result on the evidence, or drop the guess and require the operator's answer.
- Orchestrator check: src/superclaude/pr_submit/contract_setup/candidate.py:325-328 and 339-349 return 'findings' for any body containing 'issue' or 'finding', including 'No issues found', and count an entry with no login; line 106 uses this only when the operator gave no answer. I did not trace what the classifier returns for such a payload, so the stated blocking is likely but not proven.

### src-python L27. Readiness diagnosis treats a validation report without a hash, repo or PR as fresh
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/contract_setup/diagnosis.py:357` (correctness)
- Evidence:
```python
if report_hash and report_hash != evidence_sha256:
```
- Why: Each staleness test runs only when the report carries the field. A hand-written validation-report.yaml that says only `result: ok` has no hash, repo or PR number, raises no blocker and yields the READY state for any evidence. The report this package writes always includes the hash, so a missing one is itself a sign the report is not ours.
- Fix: Treat a missing evidence hash as stale, and accept only the result word this package writes ('passed').
- Orchestrator check: src/superclaude/pr_submit/contract_setup/diagnosis.py:345-360 runs each staleness test only when the report carries that field, and 326 accepts 'ok', so a report holding only result: ok reaches READY at lines 183-191.

### src-python L28. Three validation checks can never fail
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/contract_setup/validation.py:180` (tests)
- Evidence:
```python
True,
```
- Why: pagination_recorded and severity_path_recorded are hard-coded True, and candidate_loads tests isinstance on the return value of a constructor. They inflate the count of passed checks in the report; in particular evidence whose pagination_complete is False (a partial capture) is recorded as a passed check and can still be locked.
- Fix: Make pagination_recorded fail when pagination_complete is False, and remove the two checks that assert nothing.
- Orchestrator check: src/superclaude/pr_submit/contract_setup/validation.py:180 and 222 are hard-coded True and 153-156 tests isinstance on a constructor result; src/superclaude/pr_submit/contract_setup/lockgate.py has no pagination predicate, so a capture with pagination_complete False can still be locked.

### src-python L29. Report destination check accepts any path that merely contains the three folder names
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/contract_setup/writer.py:119` (security)
- Evidence:
```python
if ".dev" not in parts or "pr-monitor" not in parts or "probes" not in parts:
```
- Why: The message says reports must be written under .dev/pr-monitor/probes, but the test only requires the three names to appear somewhere in the absolute path, in any order and outside the repository (for example /tmp/probes/x/.dev/pr-monitor). The lock path is checked by exact equality; the report path is not anchored at all. The atomic writer below it also leaves its temporary file behind if the write fails and never syncs before the rename.
- Fix: Resolve the path and require it to be inside <repo root>/.dev/pr-monitor/probes with relative_to.
- Orchestrator check: src/superclaude/pr_submit/contract_setup/writer.py:114-122 only requires the three folder names somewhere in the absolute path, in any order; lines 184-190 leave the temporary file behind on a failed write and do not sync before the rename.

### src-python L30. --timeout has no lower bound and can pull the silence timeout under its own minimum
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/fsm.py:169` (correctness)
- Evidence:
```python
silence_timeout=min(ns.silence_timeout, ns.timeout),
```
- Why: parse_args rejects --silence-timeout below 30 seconds, then sets it to min(silence_timeout, timeout) without checking --timeout. `--timeout 0` or a negative value is accepted and produces a silence timeout of 0 or less, which makes poll_outcome report no response on the first poll.
- Fix: Reject --timeout below the 30 second minimum, the same way as the other two intervals.
- Orchestrator check: src/superclaude/pr_submit/fsm.py:150-159 checks the poll interval and silence timeout but never --timeout (plain int at line 109), and line 169 then takes the smaller of the two, so a timeout under 30 pulls the silence timeout under its minimum.

### src-python L31. Validation gates accept any truthy value as green
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/fsm.py:562` (correctness)
- Evidence:
```python
if not results.get(gate):
```
- Why: run_validation_gates is the single definition behind the push predicate, and the rest of this package fails closed on wrong types, but here a gate result of the string "false", "failed" or 1 counts as passed. The conflict wrapper uses `is not True` for its extra gate, so the two checks disagree. A gate name outside the six known ones with a false value is also ignored, although the docstring says every gate that ran must be green.
- Fix: Require `results[gate] is True` for mandatory gates and fail on any non-bool or unknown false entry.
- Orchestrator check: src/superclaude/pr_submit/fsm.py:558-563 uses truthiness and loops only over the six known gate names, so the string 'false' passes and an unknown failing gate is ignored; src/superclaude/pr_submit/conflicts.py:1223 uses 'is not True'.

### src-python L32. origin_ok accepts a different repository whose name starts with the target name plus a dot
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/fsm.py:609` (correctness)
- Evidence:
```python
if rest == "" or rest.startswith("."):
```
- Why: The docstring promises a boundary-anchored match so that acme/widgets does not pass against acme/widgets-upstream, but anything after a dot is accepted as a 'VCS suffix'. Repository names may contain dots, so a target of acme/widgets passes for an origin of acme/widgets.js or acme/widgets.github.io. The host is never compared either. The sibling pr_target_ok has the same weakness in its second clause: pr_url.rstrip('/').endswith(target_repo) passes xacme/widgets for target acme/widgets.
- Fix: Accept only an empty remainder or exactly '.git', and in pr_target_ok require a '/' before the target in the endswith branch.
- Orchestrator check: src/superclaude/pr_submit/fsm.py:609 accepts any remainder starting with a dot, so acme/widgets passes for acme/widgets.js, and line 580's endswith passes xacme/widgets; no host is compared. Lowered to low because the docstring at 586-587 says the target is itself resolved from the origin remote, so a mismatch of this shape is hard to reach.

### src-python L33. is_cross_cutting counts tests/ as a second package, so a fix plus its test always escalates
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/fsm.py:793` (docs)
- Evidence:
```python
elif len(parts) >= 2:
```
- Why: The docstring says a change is cross-cutting when it touches two or more top-level packages under src/. The fallback branch adds the first path segment of any file outside the package, so src/superclaude/pr_submit/x.py plus tests/pr_submit/test_x.py gives {pr_submit, tests} and returns True. The most common fix shape therefore runs the full suite instead of targeted tests. The inner `if len(parts) > 1 else parts[0]` can never take its else arm.
- Fix: Ignore test paths when counting packages, or change the docstring to say that a source file plus a test file escalates.
- Orchestrator check: src/superclaude/pr_submit/fsm.py:789-801: a file under src/superclaude/pr_submit adds 'pr_submit' and a file under tests/ adds 'tests', giving two packages and True, against the docstring at 775; the inner else at 798-799 cannot run because len(parts) >= 2. The effect is a wider test run, not a wrong result.

### src-python L34. recovery.resume given a folder always reads monitor-run-0.jsonl and creates the folder
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/recovery.py:65` (correctness)
- Evidence:
```python
rl = RunLog(pr_number, output_dir)
```
- Why: The function explicitly supports a folder path, but the PR number is only recovered from a file name; for a folder it stays 0, so RunLog looks for monitor-run-0.jsonl, finds nothing and returns a blank state instead of the real log's state. RunLog also creates the folder, so a mistyped path is created on disk and reported as an empty run. No caller in src uses this function.
- Fix: For a folder, glob for the single monitor-run-*.jsonl and fail if there is none or more than one; do not create folders on a read path.
- Orchestrator check: src/superclaude/pr_submit/recovery.py:56-65 leaves pr_number at 0 for a folder path, and src/superclaude/pr_submit/run_log.py:87-88 creates the folder and looks for monitor-run-0.jsonl. No caller of this function exists in src.

### src-python L35. Crash-window detection ignores event order, so a crash during a re-driven push is never detected
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/recovery.py:90` (correctness)
- Evidence:
```python
if key not in finalized:
    return ev
```
- Why: The docstring says a push_initiated is dangling when its key has no LATER push_completed or push_aborted_or_not_landed, but the code collects finalized keys in a set with no ordering. After a first crash is settled as 'not landed' (Branch B appends push_aborted_or_not_landed with the same idempotency key), the push is re-driven for the same cycle; the key is built from run id, cycle id, pre-push SHA and branch, so it is identical. If the process dies during that re-driven push, the key is already in the finalized set and detect_crash_window returns None, so resume skips the three-way remote check entirely.
- Fix: Track the last event per key in log order (a later push_initiated re-opens the key), or give a re-driven push its own attempt suffix in the key. Add a test with initiated, aborted, initiated.
- Orchestrator check: src/superclaude/pr_submit/recovery.py:76-91 keeps finalized keys in an unordered set, so initiated, aborted, initiated with one key returns None. The 'never detected' wording overstates it: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:216 and its resume row 4b' say the key is already finalized on a re-drive and halt conflict cycles on purpose, so only an ordinary fix push loses the three-way remote check, and there the full head comparison on resume still catches a push that did not land.

### src-python L36. Run-log redaction misses secrets stored under a named key and inside tuples
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/run_log.py:75` (logging)
- Evidence:
```python
return {k: _redact(v) for k, v in value.items()}
```
- Why: Redaction is applied to each string value on its own. The pattern that catches 'password: value' or 'token=value' needs the key word and the value in the same string, so an event field such as {"token": "<value>"} or {"api_key": "<value>"} is written unchanged unless the value happens to carry a known prefix. Tuples are returned as they are (only list and dict are walked) and json.dumps then writes them as arrays. The module docstring states that no credential pattern ever reaches the log.
- Fix: Redact the value when the dict key itself matches the secret-name pattern, and walk tuples like lists.
- Orchestrator check: src/superclaude/pr_submit/run_log.py:67-78 scrubs each string value alone and walks only dict and list, so a value under a key named token or api_key with no known prefix, and any tuple, is written unchanged, against the docstring at lines 9-10. Lowered to low because I found no caller in the package that writes such a field.

### src-python L37. A caller-supplied event_id or schema_version overrides the log's own values
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/run_log.py:131` (data-integrity)
- Evidence:
```python
**_redact(event),
```
- Why: The record is built with the generated schema_version and event_id first and the caller's event spread last, so an event that carries either key (for example one copied from read_events and re-appended) replaces the monotonic id. _last_event_id then continues from a wrong number and ids repeat. There is also no file lock, so two processes on the same log hand out the same ids.
- Fix: Spread the event first and set schema_version and event_id after it, or reject events that contain those keys.
- Orchestrator check: src/superclaude/pr_submit/run_log.py:128-132 spreads the caller's event after schema_version and event_id, so either key in the event replaces the generated one; no file lock is taken.

### src-python L38. Each idempotency check re-reads and re-folds the whole run log
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/run_log.py:401` (performance)
- Evidence:
```python
state = self.rebuild_state()
```
- Why: check_idempotent parses every line of the log and also folds the draft-guard state just to test membership in one set. A run that checks each finding, reply and thread does this once per item, so the work grows with the square of the log length. The snapshot written beside it (line 381) is also written in place, so a reader can see a half-written cache.
- Fix: Keep the sets in memory and update them in append, and write the snapshot through a temporary file and os.replace.
- Orchestrator check: src/superclaude/pr_submit/run_log.py:401 rebuilds the whole state (read, fold and draft-guard fold at 255-375) for one membership test, and line 381 writes the snapshot in place.

### src-python L39. clean_command_names.py can never run: it looks for a plugin.json that is not in the repository
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/scripts/clean_command_names.py:38` (dead-code)
- Evidence:
```python
if (current_dir / "plugin.json").exists():
```
- Why: find_project_root walks three levels up from the script looking for plugin.json. No tracked plugin.json exists at src/superclaude, src, the repository root or plugins/superclaude, so both copies of the script always exit 1 with 'Could not find project root'. Nothing in src, the Makefile or pyproject calls it.
- Fix: Delete both copies (and the README lines that describe them) or point the script at the real commands folder.
- Orchestrator check: src/superclaude/scripts/clean_command_names.py:33-42 looks for plugin.json in three parent folders; the only plugin.json on disk is .claude-plugin/plugin.json, which neither copy of the script reaches, and no Makefile, pyproject or source file calls the script.

### src-python L40. Name-removal pattern is applied to the whole file, not to the front matter
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/scripts/clean_command_names.py:57` (correctness)
- Evidence:
```python
name_pattern = re.compile(r"^\s*name\s*:\s*.*$", re.MULTILINE | re.IGNORECASE)
```
- Why: The docstring says the function removes 'name:' from the YAML front matter, but the pattern runs over the full text, case-insensitively, and the file is rewritten in place. Any body line that starts with 'name:' or 'Name:' (YAML examples, lists in prose) would be deleted, blank-line runs collapsed and trailing whitespace stripped. Graded low only because the script cannot currently run (see the previous finding).
- Fix: If the script is kept, limit the substitution to the text between the first two '---' lines.
- Orchestrator check: src/superclaude/scripts/clean_command_names.py:57-70 applies a multiline, case-insensitive pattern to the whole file text and line 109 writes it back, so body lines starting with name: would be deleted too. It cannot run today (see finding 12).

### src-python L41. Session id is written to the env file without export
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `src/superclaude/skills/ccsession-tag/hooks/session-start.sh:30` (correctness)
- Evidence:
```bash
echo "CLAUDE_SESSION_ID=$SESSION_ID" >> "$CLAUDE_ENV_FILE" 2>/dev/null || true
```
- Why: Claude Code sources this file before each Bash call, so a line without `export` sets a shell variable only: `$CLAUDE_SESSION_ID` expands in the command text but a script or program started by that command does not inherit it. The value is also written unquoted into a file that is sourced, and a new line is appended at every start and resume.
- Fix: Write `export CLAUDE_SESSION_ID='<id>'` after checking the id against `^[A-Za-z0-9_-]+$`.
- Orchestrator check: src/superclaude/skills/ccsession-tag/hooks/session-start.sh:30 appends an unquoted line without export on every start and resume, and session_keep.py:1108 and :1188 read the name from the process environment. Whether a program started by a Bash call then lacks the value depends on how Claude Code loads the env file, which the repository does not show.

### src-python L42. Any 404 with not_found_error parks the model for an hour, on every POST path, not only on a message request
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:412` (correctness)
- Evidence:
```python
(404, ("not_found_error",), "retired model"),
```
- Why: _post sends every POST whose body names a tier or a tier model through _forward_tier (lines 735 to 743) without looking at the path. If the gateway answers 404 not_found_error because it does not serve a side endpoint (for example a token count path) rather than because the model is retired, the rule cools the model down for COOLDOWN_SECONDS and walks on, so one such request can park every model of the tier and real message requests then get 'all models are out of usage'. I could not confirm from the code what the gateway returns for such paths, hence the low confidence.
- Fix: Apply the switch rules only when the request path ends in /v1/messages, and forward other POST paths with the model name swapped but without parking.
- Orchestrator check: The code part holds: _post (local-gateway-alias-proxy.py:733-743) sends every POST naming a tier or tier model through _forward_tier with no path check, and line 412 parks a model on any 404 whose body holds not_found_error. Whether the gateway ever answers 404 not_found_error for a path other than /v1/messages cannot be read from the repository.

### src-python L43. A non-numeric or negative Content-Length is not handled
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:684` (error-handling)
- Evidence:
```python
length = int(self.headers.get("Content-Length", 0) or 0)
```
- Why: A header value that is not a number raises ValueError and ends the request with a traceback and no reply. A negative value reaches rfile.read(-1), which waits until the client closes its side, so the handler thread and the in-flight count reported by the health check stay up for as long as the client keeps the socket open. Only local clients can reach the port, so the effect is small.
- Fix: Parse inside try and answer 400 for a value that is not a whole number of 0 or more.
- Orchestrator check: local-gateway-alias-proxy.py:684 calls int() on the header with no guard, and line 685 passes a negative value to rfile.read, which reads until the client closes; _counted (lines 635-644) keeps the in-flight count raised meanwhile.

### src-python L44. The audit log write (file open plus a cross-process lock) runs while the routing lock is held
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:782` (performance)
- Evidence:
```python
audit(f"map refreshed: {len(alias_to_real)} aliases")
```
- Why: audit() opens the log, takes an exclusive flock shared by every shim process and may rotate a 10 MB file. Here it is called inside 'with _lock', the lock every request takes in cooling_until, model_failed and the alias lookup, so all routing in this shim waits on disk and on other shims. Line 809 holds the same lock around a log_message call that is a no-op (log_message is overridden to do nothing on line 602), which is dead code.
- Fix: Read len(alias_to_real) under the lock, release it, then call audit; delete the no-op call on lines 808 and 809.
- Orchestrator check: local-gateway-alias-proxy.py:781-782 calls audit() inside 'with _lock'; audit (lines 162-177) takes a file lock shared between shim processes and opens a rotating log. The same _lock is taken on lines 485, 496 and 520 by the cool-down and failure functions. Lines 808-809 hold the lock around log_message, which line 602-605 defines as doing nothing.

### src-python L45. The model list handler catches only an HTTP error, so an unreachable gateway drops the connection with no reply
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:793` (error-handling)
- Evidence:
```python
except urllib.error.HTTPError as e:
```
- Why: urlopen raises URLError for a refused connection or a DNS failure and a timeout error after the 10 second limit; neither is an HTTPError. The exception leaves the handler, the server prints a traceback and the client gets a closed socket instead of the readable 502 'gateway unreachable' text that every other path sends (lines 814 to 817). Claude Code then shows an empty model list with no reason.
- Fix: Also catch OSError (URLError and timeouts derive from it) and answer with _send_error_json(502, 'api_error', unreachable_message(exc)).
- Orchestrator check: local-gateway-alias-proxy.py:789-797 catches only urllib.error.HTTPError around urlopen, so a refused connection or timeout leaves _handle_models with no reply, unlike _proxy on lines 814-817 which answers 502. Lowered from medium: the request fails either way and only the readable reason is lost; what Claude Code then shows is not established by the code.

### src-python L46. The 'port already in use' message tests the macOS error number, so on Linux the shim ends with a traceback
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1176` (correctness)
- Evidence:
```python
if e.errno == 48:  # EADDRINUSE
```
- Why: The number for 'address already in use' is 48 on macOS and 98 on Linux. The module docstring names Coder workspaces (Linux) as the tier-mode platform, and there the helpful message and exit 1 never run; the exception is raised again and the person sees a stack trace.
- Fix: Compare with errno.EADDRINUSE.
- Orchestrator check: local-gateway-alias-proxy.py:1176 compares e.errno with the literal 48, which is 'address in use' on macOS only (Linux uses 98); on Linux line 1184 raises the error again and the message on lines 1177-1183 never prints.

### src-python L47. The model data validator raises instead of answering when aliases is null or a number
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/models.py:162` (error-handling)
- Evidence:
```python
names = [name] + list(p.get("aliases", []))
```
- Why: list() is called before the type check on the next line, so a downloaded file with "aliases": null raises TypeError. validate is documented to return the first problem as text. In _fetch only HTTPError, OSError and ValueError are caught, so the worker thread dies with a traceback and refresh reports 'timed out' instead of 'rejected'. Nothing unsafe is cached, because the write comes after validation.
- Fix: Check isinstance(p.get('aliases', []), list) (through _ids) before building names.
- Orchestrator check: models.py:162 calls list(p.get('aliases', [])) before the type check on line 163, so a null or a number raises TypeError; _fetch (lines 295-298) catches only HTTPError, OSError and ValueError, so the worker thread dies and refresh keeps the initial 'timed out' status from line 305. Nothing is cached, because the write on lines 288-293 comes after validate.

### src-python L48. refresh is documented as 'never fails' but a non-numeric --wait value ends it with a traceback
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/models.py:1052` (api-contract)
- Evidence:
```python
wait = float(argv[3]) if len(argv) > 3 and argv[2] == "--wait" else 2.0
```
- Why: The module docstring (line 24 and 25) says refresh never fails, and ccsession calls it on every launch. float() of a bad value raises ValueError. The same unguarded conversion exists for shim-upstream-check and shim-port (int(argv[3]) on line 1198, int(argv[2]) on line 1204), which exit with a traceback instead of the usage exit 2.
- Fix: Wrap the conversions and fall back to 2.0 for refresh, exit 2 with the usage text for the port commands.
- Orchestrator check: models.py:1052 converts argv[3] with float() and no guard although lines 24-25 say refresh never fails; lines 1198 and 1204 call int() on arguments the same way.

### src-python L49. The 'Deleted N agent sessions (size)' line reports the size of everything planned, not of what was deleted
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/ccsession-tag/session_keep.py:1215` (correctness)
- Evidence:
```python
human_size(result.total_size),
```
- Why: total_size sums every candidate of the plan (line 544). When some candidates are skipped at apply time (changed meanwhile, list busy, unsafe path) the line still prints the full planned size next to the smaller deleted count, so it overstates the space freed. The command also exits 0 when entries were skipped or failed.
- Fix: Record the size of each removed candidate in apply_plan and print that sum.
- Orchestrator check: session_keep.py:1215 prints result.total_size, which lines 543-544 define as the sum over every planned candidate, next to result.deleted, which line 853 raises only for candidates really removed. Line 1205 returns 0 whatever was skipped.

### src-python L50. The header says the scope file holds one regex per line with # comments, but only lines starting with EXCLUDE: are read
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:5` (docs)
- Evidence:
```bash
#   SCOPE_FILE=path   — per-project file; one extra regex per line, '#' for comments
```
- Why: Lines 25 and 26 keep only lines that begin with 'EXCLUDE: '. A scope file written as the header describes is ignored without a message. An 'EXCLUDE: ' line that is followed only by spaces adds an empty alternative to the joined pattern, which matches every path and empties the inventory with exit 0.
- Fix: Correct the header to the EXCLUDE: form and drop empty patterns before joining them.
- Orchestrator check: repo-inventory.sh:5 says one regex per line with '#' comments, but lines 25-26 keep only lines starting with 'EXCLUDE: ' (line 22 says so too). An 'EXCLUDE: ' line with only spaces after it leaves an empty alternative in the joined pattern when another EXCLUDE line exists, which matches every path; alone it gives an empty string and has no effect.

