**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 5 of 17. The auggie pass did not run.**

### cli L66. A handoff verb that ends blocked, failed or in conflict still exits 0
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_pipeline/cli.py:61` (error-handling)
- Evidence:
```python
click.echo(json.dumps(result, sort_keys=True))
```
- Why: handoff.create and handoff.mark return a result object for 'blocked' (handoff-open, intent-exists), 'failed' (write-failed) and 'conflict' instead of raising, and _run_record prints it and returns normally. A caller that checks only the exit code reads a failed disk write or a lost revision race as success; the complete and advance verbs in the same file exit 1 for their failed words.
- Fix: Exit non-zero when the result status is failed, blocked or conflict (the JSON line can stay as it is).
- Orchestrator check: issue_pipeline/cli.py:44-61 exits non-zero only for a raised ApprovalError; handoff.py:442, 447, 618, 632, 649, 653 and 657 return blocked, failed and conflict results, which line 61 prints and then returns with exit 0, while complete at cli.py:647-648 exits 1 for refused and failed words.

### cli L67. A blocked or failed handoff with no claim start time gets a new id on every retry
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_pipeline/cli.py:325` (correctness)
- Evidence:
```python
"started_at": claim_started_at or approval_record._now(),
```
- Why: The handoff id is a hash that includes the claim start time. When --claim-started-at is left out (allowed for blocked and failed outcomes) the current time is used, so a retry of the same command one second later computes a different id. handoff.create promises 'already' for an identical retry, but here the retry finds the first record under another id and returns blocked handoff-open.
- Fix: Require --claim-started-at for every outcome, or derive the fallback from something stable for the claim.
- Orchestrator check: issue_pipeline/cli.py:325 falls back to the current time when --claim-started-at is absent, handoff.py:116-121 hashes that time into the handoff id, and handoff.py:439-442 then finds no file of the new id and returns blocked handoff-open because the first record is not settled. A retry inside the same clock tick of _now would still get the same id.

### cli L68. pending-list can end with a Python error instead of a closed refusal word
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_pipeline/discover.py:424` (error-handling)
- Evidence:
```python
for name in sorted(os.listdir(root)):
```
- Why: build() checks the worktrees root with lstat only. A root that is a real directory but cannot be listed (no read permission), or one removed between the check and this line, makes os.listdir raise OSError. Nothing catches it, so the verb that promises one JSON line or a closed refusal prints a traceback.
- Fix: Catch OSError around the listing and raise Refused('worktrees-root-missing').
- Orchestrator check: discover.py:459-467 checks the root with lstat only (_real_dir at discover.py:329-334), discover.py:424 calls os.listdir with no handler, and issue_pipeline/cli.py:1117-1121 catches only discover.Refused, so an unlistable or just-removed root ends in a traceback.

### cli L69. Two separate parsers of next-steps.md accept different step lines
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_pipeline/stage_steps.py:102` (architecture)
- Evidence:
```python
ticked = _BACKTICKED.search(match.group(2))
```
- Why: stage_steps (the steps-check verb) takes the first backtick span anywhere on a numbered line, ignores lines such as '3a.', and its Stage and Level patterns keep a trailing carriage return. route_floor (handoff-create and route-floor check) needs the span directly after the number, reports '3a.' as unparsed-step, and strips carriage returns. A file such as '1. Run `/sc:workflow ...`' passes steps-check and is then refused by handoff-create as route-floor, and a file with Windows line ends fails steps-check with a stage mismatch. The append-step pattern is also written twice with different rules (quotes, placeholders).
- Fix: Keep one step parser and one append pattern (for example in route_floor, which imports nothing from the GitHub code) and have stage_steps use it.
- Orchestrator check: stage_steps.py:66-69 and 98-118 take the first backtick span anywhere on a line, skip '3a.' lines, and the Stage and Level patterns keep a trailing carriage return; route_floor.py:90 and 174-199 need the span directly after the number, report '3a.' as unparsed-step and strip carriage returns, and the two append patterns (stage_steps.py:59-65, route_floor.py:69-79) differ. Overstated in one point: route_floor.decide (route_floor.py:340-341) skips all parsing when the launch prompt has a Stage block, so the refusal by handoff-create happens only for claims without that block.

### cli L70. The sweep picks a repository's config by its Orca name only and never checks that the config belongs to that repository
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/dispatch.py:424` (correctness)
- Evidence:
```python
config_path = _config_path(base, repo.name)
```
- Why: The config file is looked up as issue-watch.d/<Orca repo name>.json, and from then on only the config's own repo and worktree are used (the pre-checks and the child). The repository's real origin (repo.slug) is never compared with the config's repo key. Two Orca repositories with the same name, or a new repository that reuses the name of a removed one, are both served by the first one's config: the child runs twice for the first repository, the second is never watched, and the report still prints it as ran. The name pattern check lives only in ensure_config, on the path where the file does not exist yet, so a name from the Orca list that holds a slash or dot-dot and points at an existing JSON file is used as a config path without that check.
- Fix: After loading the config, skip the repository with a closed reason when config.repo does not equal repo.slug (ignoring case), and apply the generate._NAME check before building the config path.
- Orchestrator check: src/superclaude/cli/issue_watch/dispatch.py:424-486 builds the config path from repo.name alone and never compares repo.slug with config.repo; _precheck (dispatch.py:298) only checks the config's own worktree origin against the config's own repo, and the name pattern check sits only in generate.ensure_config (generate.py:178), which is skipped when the file exists. The missing check is real, but the harm needs two Orca repositories with one name or a reused name, which the repository cannot show, so low rather than medium.

### cli L71. The default worktrees folder is one user's home path
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/generate.py:39` (anti-pattern)
- Evidence:
```python
WORKTREES_DIR = "/home/coder/workspaces/worktrees"
```
- Why: The config and state folders default to paths under the current user's home, but the worktrees folder is fixed to /home/coder. On a host with another user name, run-all without --worktrees-dir generates configs whose worktree does not exist, and the first run fails at the config step on every sweep.
- Fix: Read the default from the central defaults file or an environment value, or fail with a clear message when the folder is absent.
- Orchestrator check: generate.py:39 fixes WORKTREES_DIR to /home/coder/workspaces/worktrees while lines 40-41 use home-relative paths, and cli.py:621 uses it as the --worktrees-dir default; generate.py:215 writes it into the config. The 'fails at the config step every sweep' part matches the comment at dispatch.py:447-449 but I did not read first_run to confirm it.

### cli L72. Leftover approver-list code that nothing in the program uses
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/generate.py:94` (dead-code)
- Evidence:
```python
def argv_user_id(login: str) -> list[str]:
```
- Why: argv_user_id is called only from a test. In defaults.py the approver_logins key is still parsed and stored but no code reads it, and APPROVERS_DIR is referenced only by a test (APPROVERS_BRANCH by a script and tests). The comment in defaults.py says generation no longer uses the logins, so a reader of the defaults file is told that approvers are set there when they are not.
- Fix: Remove argv_user_id and the unused constants, and either drop approver_logins or reject it with a message that approvers now come from repository roles.
- Orchestrator check: A search of src, tests and scripts finds generate.argv_user_id (generate.py:94) only in tests/issue_watch/test_security_invariants.py, approver_logins only in defaults.py and tests, APPROVERS_DIR only in tests/issue_watch/test_generate.py:211, and APPROVERS_BRANCH in scripts/staging_parity.py and tests; defaults.py:5 still says the file holds 'who may approve'.

### cli L73. github.py says the repository is a fixed literal, but every call takes a repo with IronClaude as the silent default
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/github.py:6` (docs)
- Evidence:
```python
cursor, the trigger label and the login. The repository is the literal
```
- Why: The module text says there are five caller values and that the repository is the literal REPO. In the code every argv builder and typed read takes a repo argument, validated by _repo_arg, and about twenty of them default to REPO. A caller that serves another repository and forgets the argument reads the issue of the same number in IronbellyOrg/IronClaude with no error; reads.py already removed the default for that reason.
- Fix: Correct the module text and make repo a required keyword in the typed reads, as issue_pipeline/reads.py does.
- Orchestrator check: github.py:3-7 says five caller values and that the repository is the literal REPO, but 21 functions in the file take 'repo: str = REPO' (for example github.py:291, 513, 1398, 1445, 1627); reads.py:80-86 dropped the default for the reason the finding gives.

### cli L74. Launch replies are searched and parsed in stderr, but the runner keeps only the first 500 bytes of stderr
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/launch.py:530` (correctness)
- Evidence:
```python
for text in (result.stdout, result.stderr):
```
- Why: _unknown_id parses stderr as a JSON object to recover the operation id, and outcome_of looks for the lost-reply code and the local-refusal sentence in stderr. runner._cap_stderr cuts stderr to 500 bytes before the result reaches this module. A JSON error reply longer than 500 bytes on stderr can never parse, and a marker text after byte 500 is not seen, so the id is lost or a local refusal is recorded as a plain unknown launch that needs a manual reset.
- Fix: Give the launcher an uncapped (or much larger) stderr for the launch call, or state in launch.py that only stdout is reliable and drop the stderr JSON path.
- Orchestrator check: runner.py:57-64 and 126 cut stderr to 500 bytes before the result is returned, while launch.py:530-536 parses stderr as a JSON object and launch.py:563-566 searches stderr for the marker texts. A stderr reply over 500 bytes cannot parse; whether Orca really writes its JSON reply to stderr is not shown in the repository.

### cli L75. One old same-second pair of approval and label events blocks an issue's approval for good
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/predicates.py:388` (correctness)
- Evidence:
```python
if on_seconds & {_second(e.created_at) for e in appr_off} or on_seconds & {
```
- Why: The check compares the seconds of every approval-on event in the whole history with every approval-off and every trigger-label event. If any approval-on event ever shared a second with one of those (a script that sets the Approved field and the trigger label together, or a quick Yes then No), the result is events_incomplete on every later cycle. A later, clean approval does not help, because the old event stays in the history.
- Fix: Apply the same-second test only to the newest approval-on event (the one that would be accepted), not to all of them.
- Orchestrator check: predicates.py:387-391 compares the second of every approval-on event in the whole history with every approval-off and every trigger-on event and returns events_incomplete before the newest approval is even picked at line 394, so one old same-second pair blocks the issue on every later cycle.

### cli L76. A dangling DISABLED symlink switches the watcher off while status says it is not disabled
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/record.py:581` (correctness)
- Evidence:
```python
mtime = os.stat(self.state_dir / DISABLED_FILE).st_mtime
```
- Why: disabled() uses lexists and its text says a dangling symlink counts, so every cycle stops as disabled. disabled_since() follows the link with os.stat, gets FileNotFoundError and returns None, so status prints 'disabled since: no'. Any other OSError here (for example permission denied) is not caught and makes status crash.
- Fix: Use os.lstat (or os.stat with follow_symlinks=False) and catch OSError.
- Orchestrator check: record.py:574-576 uses lexists (a dangling link counts as disabled) while record.py:578-584 uses os.stat, which follows the link, and catches only FileNotFoundError; cycle.py:2636 and cli.py:177 then print 'disabled since: no', and any other OSError is not caught.

### cli L77. Module changes sys.path at import time
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/main.py:13` (anti-pattern)
- Evidence:
```python
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
```
- Why: Importing the CLI module puts the folder above the package at the front of the import path for the whole process. For an installed package that folder is site-packages or src, so the order of module lookup changes for every later import and a same-named module there can shadow another.
- Fix: Remove the line; the package is installed and imports resolve without it.
- Orchestrator check: src/superclaude/cli/main.py:13 inserts the folder three levels up (src or site-packages) at position 0 of sys.path whenever the module is imported, ahead of the standard library for the rest of the process.

### cli L78. Update command runs install steps without the error wrapper install uses
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/main.py:394` (error-handling)
- Evidence:
```python
core_success, core_message = install_core_files(force=True)
```
- Why: The install command wraps each step so a file error becomes a failed step with a message (line 189). The update command calls the same steps directly, so the same error ends the command with a traceback and the later steps never run.
- Fix: Call the steps through the same wrapper in update.
- Orchestrator check: src/superclaude/cli/main.py:394-433 calls every install step directly in update, while install wraps the same steps in _run_step (lines 189-249), which turns an OSError into a failed step with a message (lines 18-24).

### cli L79. The collector thread has no guard: any unexpected exception in a cycle stops polling without a visible error
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/observe/collector.py:460` (error-handling)
- Evidence:
```python
result = self.run_once()
```
- Why: _loop runs in a daemon thread and calls run_once with no try/except. An exception there (the timestamp overflow above is one way) ends the thread; the main loop keeps drawing the last result, which only ages into STALE, so the person sees an old screen with no reason given. The observer is the tool people use to see that workers are alive, so a silent stop is misleading.
- Fix: Catch Exception around run_once, publish a result in an error state with the exception type, and keep polling.
- Orchestrator check: observe/collector.py:458-464 calls run_once with no try/except in a daemon thread and run_loop (observe/commands.py:343-379) only redraws collector.latest(), so a dead thread shows as an ageing screen. 'Without a visible error' is slightly overstated: no excepthook is set in the package, so Python's default prints the traceback to stderr, but the full-screen display is drawn over it.

### cli L80. After end of file on the terminal the key reader returns at once, so the main loop spins without waiting
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/observe/keys.py:172` (performance)
- Evidence:
```python
if not data:
```
- Why: An empty read (end of file, or a read error turned into empty bytes at line 171) returns None immediately instead of waiting out the timeout. run_loop in observe/commands.py line 359 treats None as no key and loops again, rebuilding the view each time, so once the input is closed the process uses a full core until a signal ends it.
- Fix: Return a quit key on end of file, or sleep for the rest of the timeout before returning None.
- Orchestrator check: observe/keys.py:168-173 returns None at once on an empty read or a read error, and run_loop (observe/commands.py:343-379) treats None as no key and loops again, calling build_view each pass with no wait. It needs the terminal input to reach end of file or fail without the hangup signal that line 123 handles.

### cli L81. An oversized integer timestamp from Orca raises OverflowError and silently ends the observer's polling thread
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/observe/parse.py:242` (correctness)
- Evidence:
```python
number = float(value)
```
- Why: float() of a JSON integer with a few hundred digits raises OverflowError, which the isfinite check on the next line never sees. parse_timestamp is called on values taken from Orca output (for example parse.py line 579 for created_at, and the row timestamps in view.py), and Collector._loop has no exception handling, so the daemon thread dies without a message and the screen only goes stale; with --once it is a traceback. The docstring promises None when the value cannot be parsed.
- Fix: Wrap the conversion in try/except (OverflowError, ValueError) and return None.
- Orchestrator check: observe/parse.py:241-243 calls float(value) on any int with no guard, and parse.py:579 passes the raw created_at from the Orca reply; collector.py:330-335 catches only ShapeError and _loop (458-464) has no guard, so OverflowError ends the polling thread. Lowered to low: it needs an integer of more than 308 digits in a timestamp from the local Orca tool and only on the question read path; adapter.py:438-444 does not reject such a number.

### cli L82. Symlink detection uses hard-coded Linux errno numbers
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/observe/sweepfile.py:239` (correctness)
- Evidence:
```python
if exc.errno in (40, 31):
```
- Why: 40 and 31 are ELOOP and EMLINK on Linux only; ELOOP is 62 on macOS, which the comment at line 213 of the same file names as a supported platform. There a symlinked latest.json is reported as unreadable instead of not-regular. decision_commands.py line 479 does the same test with errno.ELOOP.
- Fix: Use errno.ELOOP and errno.EMLINK.
- Orchestrator check: observe/sweepfile.py:239 tests exc.errno in (40, 31), the Linux numbers, while line 213 names macOS as supported and decision_commands.py:479 uses errno.ELOOP. On a system with another ELOOP number a symlinked file is still refused, only labelled 'unreadable' instead of 'not-regular' (line 241).

### cli L83. The combined section prints the registry table before the FMEA links are added to it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/combined_m2_pass.py:185` (correctness)
- Evidence:
```python
lines.append(invariant_output.section_markdown)
```
- Why: The registry markdown is rendered inside run_invariant_registry_pass (line 99) with its `Verification IDs` column. _cross_link_invariant_to_fmea then adds the fmea_test IDs to each entry (lines 124 to 127), but the markdown is not rendered again, so the printed table never shows the links the module header promises while the entry objects do hold them.
- Fix: Render the registry section again after cross-linking, or add a small table of the links to the combined section.
- Orchestrator check: The registry markdown is built inside run_invariant_registry_pass (invariant_pass.py:110, called at combined_m2_pass.py:99); the cross-link at combined_m2_pass.py:124-127 changes the entries afterwards and line 185 prints the older text. The module header promises the cross-link, not that the printed table shows it, so that part of the finding is overstated.

### cli L84. detect_conflicts takes and documents an FMEA severity map that it never uses
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/conflict_detector.py:209` (api-contract)
- Evidence:
```python
fmea_severity_map: dict[str, str] | None = None,
```
- Why: The docstring says the map is used `for completeness enrichment`, and run_dataflow_tracing_pass passes it through (dataflow_pass.py line 202), but after the None check on lines 223 and 224 the name is never read. are_synonyms and the synonym table on lines 58 to 88 are likewise never called by the detector. A reader of the module header would believe both feed the result.
- Fix: Remove the parameter and the unused synonym helper, or implement the enrichment the docstring describes.
- Orchestrator check: conflict_detector.py:209 and 216 take and document fmea_severity_map, and after the None check at 223-224 the name is never read in lines 226-348; are_synonyms (line 81) has no caller in src, only in tests. dataflow_pass.py:202 passes the map through for nothing.

### cli L85. Comment says the unspecified-reader case is skipped, but the code reports it as an unspecified writer
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/conflict_detector.py:254` (correctness)
- Evidence:
```python
# Skip if reader is also unspecified (already flagged via needs_human_review)
```
- Why: The branch below the comment does not skip: it appends a high-severity conflict, and it labels it ConflictKind.UNSPECIFIED_WRITER (line 259) although the writer is specified and the reader is the missing side. The generated contract test deliverable then carries conflict_kind unspecified_writer for a reader problem. The word `also` is wrong too, because the writer-unspecified case already left the loop on line 252.
- Fix: Add an UNSPECIFIED_READER kind and use it here, and fix the comment.
- Orchestrator check: conflict_detector.py:254 says 'Skip if reader is also unspecified', but lines 255-271 append a severity 'high' conflict with kind UNSPECIFIED_WRITER although the writer case already left the loop at line 252; dataflow_pass.py:102 copies that kind into the generated deliverable.

### cli L86. Flat deliverable IDs (D-0015) are each treated as their own milestone
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/dataflow_graph.py:58` (correctness)
- Evidence:
```python
m = re.match(r"D-(\d+)", self.deliverable_id)
```
- Why: The number in a D-NNNN ID is the running number of the deliverable, not of a milestone (the rest of the code base pairs it with a separate T04.01 style phase ID). With such IDs every deliverable becomes a different milestone, so every write to read edge is flagged as crossing a milestone, and _count_milestones in dataflow_pass.py lines 67 to 69 returns the number of deliverables, which makes the 6-milestone threshold pass for any roadmap of 6 deliverables. The same rule is copied into the three _extract_milestone helpers, so generated IDs like D0015.1.inv carry a deliverable number where a milestone number is promised.
- Fix: Take the milestone from data (the unused milestone_map parameter, or a field on Deliverable) and do not derive it from a flat ID.
- Orchestrator check: dataflow_graph.py:58-60 and dataflow_pass.py:67-69 turn the number of a D-NNNN id into the milestone, and elsewhere in src that number runs per deliverable across phases (for example cli/audit headers pair D-0017 to D-0026 all with T03.xx), so each flat id becomes its own milestone and _count_milestones returns the deliverable count. The mapping is written into the docstrings on purpose (dataflow_graph.py:52), and no command calls the pass, hence low.

### cli L87. Cycle detection can never find a cycle in the graph this module builds
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/dataflow_graph.py:129` (dead-code)
- Evidence:
```python
def detect_cycles(self) -> list[list[DataFlowNode]]:
```
- Why: build_dataflow_graph only adds edges from a birth or write node to a read node (lines 329 to 333), and a node's operation is part of its identity, so a read node never has an outgoing edge. A path is at most one edge long and no cycle can exist, yet the pass runs the search and has a `Cycles detected` line in its report (dataflow_pass.py line 261). The `parent` dictionary inside the function is written and never read.
- Fix: Remove the cycle search, or model read then write inside one deliverable as an edge so that cycles are possible.
- Orchestrator check: build_dataflow_graph adds edges only from birth or write nodes to read nodes (dataflow_graph.py:329-333), and a read node is a separate object by its operation field (lines 46-48), so it never has an outgoing edge and detect_cycles (129-172) cannot find a cycle in a built graph; `parent` is written at 136, 144 and 166 and never read. A cycle is still possible in a graph built by hand through add_edge.

### cli L88. build_dataflow_graph documents a milestone_map parameter and never reads it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/dataflow_graph.py:242` (api-contract)
- Evidence:
```python
milestone_map: dict[str, str] | None = None,
```
- Why: The docstring says the map gives the milestone of each deliverable and that milestones are inferred from IDs only when it is absent. The function body never uses the name, so a caller who passes a map still gets milestones guessed from the ID text. This is the only hook that could correct the flat-ID problem and it does nothing.
- Fix: Pass the map into DataFlowEdge (source_milestone and target_milestone already exist as fields) or remove the parameter.
- Orchestrator check: dataflow_graph.py:242 declares milestone_map and lines 250-251 document it, but the body (lines 259-335) never reads the name; the only src caller (dataflow_pass.py:192) does not pass it. Low: no in-repo caller relies on it.

### cli L89. Read detection matches indicator words anywhere as substrings, and a false read can abort the whole pass
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/dataflow_graph.py:348` (correctness)
- Evidence:
```python
if indicator in desc_lower:
```
- Why: The comment on line 346 says the indicator must be near the variable, but the test is a substring search over the whole description, so `use` matches `because`, `get` matches `target`, `read` matches `already` and `load` matches `download`; the variable name is a substring test too (line 343). Almost any deliverable that contains the variable's letters counts as a reader. If such a deliverable comes earlier in the list than the birth deliverable, _check_read_before_birth raises ValueError (line 374) and run_dataflow_tracing_pass does not catch it, so one loose word match stops the pass.
- Fix: Match whole words with a regular expression and require the indicator within a window around the variable; report read-before-birth as a finding instead of raising.
- Orchestrator check: dataflow_graph.py:343 and 347-349 use plain substring tests over the whole description although the comment on 346 says 'near the variable reference', so 'use' matches 'because' and 'get' matches 'target'; _check_read_before_birth raises ValueError at line 374 and dataflow_pass.py:192 has no try around the call. The raise itself is documented (line 257); the loose trigger is the defect. Lowered from medium because no command runs this pass.

### cli L90. The highest-risk contract loop can never emit a deliverable
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/dataflow_pass.py:112` (dead-code)
- Evidence:
```python
if contract.highest_risk and not any(
```
- Why: highest_risk means both sides are UNSPECIFIED, and detect_conflicts always appends a conflict for a contract whose writer is UNSPECIFIED (conflict_detector.py lines 235 to 252). So every highest-risk contract already has a conflict, the `not any(...)` test is always false in this pass, and the 20 lines that build the `highest_risk_unspecified` deliverable never run.
- Fix: Delete the second loop, or mark the highest-risk case on the conflict produced in the first loop.
- Orchestrator check: contract_extractor.py:75-80 defines highest_risk as both sides UNSPECIFIED; conflict_detector.py:235-252 appends a conflict holding the same contract object for every UNSPECIFIED writer, so the test at dataflow_pass.py:112-114 is always false when the function is fed by run_dataflow_tracing_pass (lines 199-206). The loop can still run if a caller passes hand-built lists, as a test could.

### cli L91. The data flow pass reads its own earlier contract test deliverables as new readers
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/dataflow_pass.py:192` (correctness)
- Evidence:
```python
graph = build_dataflow_graph(detections, inventory_results, deliverables)
```
- Why: The M2 pass filters out its own generated kinds before it scans (combined_m2_pass.py lines 92 to 96), but this pass does not filter CONTRACT_TEST deliverables. Their descriptions (lines 91 to 96) contain the variable name and the word `reader`, which the substring test in dataflow_graph.py line 348 counts as a read. A second run over a list that includes the first run's output adds read nodes, contracts and further contract tests.
- Fix: Drop deliverables of kind CONTRACT_TEST (and the other generated kinds) before building the graph.
- Orchestrator check: dataflow_pass.py:192 passes the whole list to the graph builder with no filter by kind, unlike combined_m2_pass.py:92-96; a contract test description (lines 91-96) holds the variable name and the word 'reader', which dataflow_graph.py:343-349 counts as a read. It only bites if a caller feeds the pass its own earlier output, and no caller exists in src.

### cli L92. Pass output and warnings tell the user to use command-line flags that do not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/dataflow_pass.py:237` (api-contract)
- Evidence:
```python
"Use `--force-dataflow` to enable full data flow tracing regardless of milestone count.",
```
- Why: A search of src finds --force-dataflow, --dataflow-threshold (line 10), --skip-dataflow (dataflow_graph.py line 262, in a runtime warning) and --max-fmea-domains (fmea_domains.py line 7) only in these texts; no command defines any of them. The skip summary and the performance warning therefore point the user at options no command accepts.
- Fix: Remove the flag names from the rendered text and docstrings until a command offers them.
- Orchestrator check: A search of src finds --force-dataflow (dataflow_pass.py:171, 237), --dataflow-threshold (dataflow_pass.py:10), --skip-dataflow (dataflow_graph.py:262) and --max-fmea-domains (fmea_domains.py:7) only in these docstrings and message strings; no command option defines them. Since no command runs the passes, the text does not reach a user today.

### cli L93. Documentation verbs are matched as substrings
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/deliverables.py:119` (correctness)
- Evidence:
```python
doc_signals = sum(1 for v in _DOC_VERBS if v in lower)
```
- Why: The computational verbs are matched on word boundaries but the documentation verbs are matched anywhere in the text, so "listener" counts as "list" and "rewrite" as "write". A code deliverable can be classed as documentation and lose its verification deliverable.
- Fix: Use the same word-boundary match for both verb sets.
- Orchestrator check: src/superclaude/cli/pipeline/deliverables.py:119 tests the documentation verbs with 'v in lower' (substring), while lines 122-123 and 129-130 match computational verbs as whole words; 'Implement event listener' gives one doc hit and one verb hit, so line 125 returns False. is_behavioral is called only inside the pipeline package (fmea_domains.py:127, deliverables.py:170).

### cli L94. Diagnostic chain stages ignore the output of the stage before
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/diagnostic_chain.py:93` (dead-code)
- Evidence:
```python
troubleshoot_output: str,
```
- Why: The parameter is never used in the function body, and the same holds for the root-causes parameter of the next stage (line 113). Each stage returns fixed template text, while the docstrings describe analysis built on the earlier stage.
- Fix: Use the inputs or say plainly in the docstrings that the stages are placeholders.
- Orchestrator check: src/superclaude/cli/pipeline/diagnostic_chain.py:92-109: troubleshoot_output is not used in the body, and root_causes_output at lines 112-130 is not used either; both stages return fixed text with only failure_reason or step_id filled in. run_diagnostic_chain has no caller in src outside the package export.

### cli L95. Trailing gate failures are logged and the step stays passed
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/executor.py:181` (correctness)
- Evidence:
```python
if not tr.passed:
```
- Why: At the end of the run the trailing results are drained and a failed one only produces a log line. The step result keeps its PASS status and the pipeline's return value does not show the failure, so a caller that reads the results sees success. Draining also empties a runner the caller supplied.
- Fix: Set the matching step result to FAIL (or return the trailing results) so the caller can see the failure.
- Orchestrator check: executor.py:176-186 drains the trailing results and only logs a warning for a failed one; the step result made at lines 253-262 stays PASS and all_results is returned unchanged at line 188. wait_for_pending (trailing_gate.py:193-211) drains the queue of a caller-supplied runner too. Lowered to low because execute_pipeline has no caller outside its package.

### cli L96. A step the runner reported as failed can be turned into a pass by the gate
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/executor.py:246` (correctness)
- Evidence:
```python
if result.status in (StepStatus.TIMEOUT, StepStatus.CANCELLED):
```
- Why: The comment on the line above says a runner-reported failure or timeout skips the gate, but FAIL is not in the tuple. A failed step goes on to the gate, and when an older output file from a previous run passes it the status is rewritten to PASS; in trailing mode this happens always.
- Fix: Add StepStatus.FAIL to the tuple so the code matches its comment.
- Orchestrator check: src/superclaude/cli/pipeline/executor.py:245-246: the comment says failure or timeout skips the gate, but the tuple holds only TIMEOUT and CANCELLED, so a runner FAIL reaches the trailing branch (lines 251-262, always PASS) or the gate (267-278, PASS if the file passes). Lowered to low because a Grep of src and scripts found no caller of execute_pipeline outside the pipeline package (only the export in pipeline/__init__.py:47), also no dynamic import or string reference.

### cli L97. Remediation path and gate disagree on what a failing semantic check returns
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/executor.py:309` (correctness)
- Evidence:
```python
else bool(sc_result)
```
- Why: The gate treats any result other than True as a failure, so a check that returns a reason string fails the gate. Here the same result is turned into a bool, and a non-empty string is True, so the search for the failing check finds none and the remediator is told the generic non-semantic gate failed (line 318). The remediation then works on the wrong failure.
- Fix: Use the same test as the gate (`result is True`) in both places.
- Orchestrator check: executor.py:306-310 turns a non-bool check result into bool, so a reason string (allowed by models.py:91, bool | str) counts as passing, while gates.py:92 fails anything that is not True; the loop then finds no failing check and line 318 sends 'non_semantic_gate'. Lowered to low: no code in src sets cosmetic_remediator (only models.py:288 declares it) and nothing outside the package calls the executor.

### cli L98. Every silent result is raised to wrong_state, so plain wording alone produces blocking release gate violations
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/fmea_classifier.py:343` (correctness)
- Evidence:
```python
if result.detection_difficulty == DetectionDifficulty.SILENT:
```
- Why: The second signal returns DEGRADED on lines 268 and 285, but this block lifts any silent result to WRONG_STATE, so those DEGRADED values can never survive when detection is silent. A description such as `Compute the hash of the input` (a return-type verb, no error word) gives a silent result for each degenerate domain, each is promoted at the default threshold, and fmea_promotion.py line 116 adds a blocking violation for each. has_blocking_violations is therefore true for almost any roadmap with a computing deliverable that does not mention an error.
- Fix: Decide which is intended: keep DEGRADED for the weaker signal and block only on signal 1 or on both signals, or remove the DEGRADED branches.
- Orchestrator check: fmea_classifier.py:343-353 lifts any single-signal SILENT result below WRONG_STATE to WRONG_STATE, so the DEGRADED values from lines 268 and 285 survive only when detection is DELAYED; fmea_promotion.py:86 then promotes them and line 116 adds a blocking violation. The comment at line 342 shows the lift is deliberate, so this is a design consequence, not an accident.

### cli L99. Domain lists start with the normal case, so a low cap drops the degenerate cases first
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/fmea_domains.py:136` (correctness)
- Evidence:
```python
categories = categories[:max_domains]
```
- Why: The docstrings (lines 3 and 4, line 22, line 125) say degenerate cases come first, but every rule list starts with NORMAL and the cap cuts from the end: max_domains of 1 leaves only the normal case, and for the `filter` rule a cap of 2 drops `filter removes all`. Separately, _select_domains (line 169) picks the rule by substring in dictionary order, so `account` or `discount` selects the `count` rule and a description with both `filter` and `aggregate` always gets `filter`.
- Fix: Order each list with the degenerate categories first and match the verb as a whole word.
- Orchestrator check: Every list in fmea_domains.py:46-97 starts with NORMAL and line 136 cuts from the end, so a cap of 1 keeps only the normal case and a cap of 2 on the filter rule drops FILTER_ALL, against lines 3-4, 22 and 125. _select_domains (lines 166-170) tests `verb in desc_lower` in dictionary order, so 'account' picks the count rule and filter beats aggregate.

### cli L100. Frontmatter scan can consume the real opening delimiter after a rejected block
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/frontmatter.py:106` (correctness)
- Evidence:
```python
for match in _FRONTMATTER_RE.finditer(content):
```
- Why: Matches do not overlap, so when two horizontal rules come before the frontmatter and the text between them is rejected, the scan continues after the second rule, which may be the real opening line. Any prose between two rules that has a line of the form word, colon, text is also accepted as frontmatter.
- Fix: After a rejected match, restart the search at the closing delimiter of that match instead of after it.
- Orchestrator check: src/superclaude/cli/pipeline/frontmatter.py:56-59 and 106-110: finditer matches do not overlap, so with one rule before the frontmatter the first match spans rule to opening line, is rejected, and the scan resumes after the real opening line, losing the block. Line 66 and 108 accept any text between two rules that has a 'word:' line. This parser is used in production by reflect/config.py:25.

### cli L101. Gate check crashes on output that is not valid UTF-8
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/gates.py:60` (error-handling)
- Evidence:
```python
content = output_file.read_text(encoding="utf-8")
```
- Why: A model output with a bad byte raises UnicodeDecodeError here, which is not turned into a gate failure. The exception leaves the gate function and stops the pipeline instead of failing the one step with a reason.
- Fix: Catch the decode error and return a failed gate with a message.
- Orchestrator check: src/superclaude/cli/pipeline/gates.py:60 reads with encoding utf-8 and nothing in gate_passed catches UnicodeDecodeError; the blocking call at executor.py:267 is not in a try, so the error leaves the pipeline. The trailing path does catch it (trailing_gate.py:171). gate_passed has no caller in src outside the pipeline package, so the impact is limited to code only tests run.

### cli L102. Guard elevation compares against severity words the FMEA pass never produces
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/guard_pass.py:147` (correctness)
- Evidence:
```python
high_severities = {"high", "critical"}
```
- Why: The module says it uses FMEA severity from the M2 pass, but the M2 Severity values are data_loss, wrong_state, degraded and cosmetic (fmea_classifier.py lines 38 to 41). A map built from M2 output can never contain `high` or `critical`, so no guard is ever elevated. No code in src builds this map at all; only tests pass one in by hand.
- Fix: Compare against the Severity enum (for example rank at or above WRONG_STATE) and add a helper that builds the map from the M2 failure modes.
- Orchestrator check: guard_pass.py:147-153 compares the map value with {'high','critical'}, but fmea_classifier.py:38-41 defines Severity values data_loss, wrong_state, degraded and cosmetic, so a map built from those values never elevates. A search of src finds fmea_severity_map only as a parameter (guard_pass, dataflow_pass, conflict_detector); nothing builds it. Lowered from medium: the map is a free dict[str, str] that only tests fill, and no command runs the pass.

### cli L103. Guard resolution counts as complete without a review date
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/guard_resolution.py:54` (docs)
- Evidence:
```python
return bool(self.owner and self.owner.strip()) or self.accepted_risk is not None
```
- Why: The module text says an owner and a review date are mandatory. The check accepts an owner alone, so a resolution with no review date is treated as complete.
- Fix: Include the review date in the check, or correct the module text.
- Orchestrator check: src/superclaude/cli/pipeline/guard_resolution.py:8 says owner plus review date are mandatory, but is_resolved at lines 52-54 is true with an owner alone or an accepted risk; review_date (line 48) is never checked.

### cli L104. A rejected invariant entry is dropped silently although the comment promises a warning
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/invariant_pass.py:92` (error-handling)
- Evidence:
```python
except ValueError:
```
- Why: The comment says `skip with warning`, but the body is `pass`: nothing is added to the warnings list of InvariantRegistryOutput and nothing is logged. A detected state variable whose predicate fails validation disappears from the registry with no trace, and the mutation inventory entry built for it is then skipped by the emitter as well.
- Fix: Append a message to a warnings list that is returned in InvariantRegistryOutput.warnings.
- Orchestrator check: invariant_pass.py:92-94 has the comment 'skip with warning' over a bare `pass`; nothing reaches the warnings field (line 107 fills it from duplicates only), and verification_emitter.py:58-60 then skips the variable. In practice the branch is close to unreachable, because _generate_predicate (lines 128-137) always builds '<var> >= 0' or '<var> is not None', which the validator accepts.

### cli L105. Predicate validator accepts ordinary English sentences although it promises to reject free-form text
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/invariants.py:50` (correctness)
- Evidence:
```python
r"^(.+?)\s+(==|!=|<=|>=|<|>|is\s+not|is|not\s+in|in)\s+(.+)$",
```
- Why: The left and right sides are `.+`, so any text with the word `is` or `in` between two other words passes: `the offset is always valid in production` is accepted as a predicate. The module docstring (lines 7 and 11 to 14) says the left side is an identifier and the right side holds no comparison or logic word, and that free-form text is rejected. InvariantEntry relies on this check in __post_init__ (line 152).
- Fix: Restrict the left side to an identifier pattern (letters, digits, underscore, dots, brackets) and add tests with English sentences that must fail.
- Orchestrator check: invariants.py:49-52 uses `.+?` and `.+` for both sides, so 'the offset is always valid in production' matches with operator 'is' and validate_predicate returns True, against the docstring at lines 7 and 11-14. Lowered from medium because the only src producer of predicates (invariant_pass.py:128-137) builds well-formed ones, so nothing in the product feeds free text to it.

### cli L106. The assignment pattern also matches an equality comparison
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/mutation_inventory.py:31` (correctness)
- Evidence:
```python
(re.compile(r"\b(\w+)\s*(?:\+=|-=|\*=|/=|=)", re.IGNORECASE), "assignment_op"),
```
- Why: The last alternative is a bare `=`, so the text `offset == 0` matches with `offset` as the target. A deliverable that only checks the variable (`return early when offset == 0`) is recorded as a mutation site, gets an invariant check deliverable, and is then excluded from the reader list in the data flow graph because it counts as a writer.
- Fix: Use `=(?!=)` for the last alternative.
- Orchestrator check: mutation_inventory.py:31 ends its alternation with a bare '=', so on 'offset == 0' the pattern captures 'offset' and matches the first '='; lines 96-108 then record the deliverable as a mutation site, and dataflow_graph.py:314 drops it from the readers.

### cli L107. Ambiguous mutation sites are collected and then never shown or used
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/mutation_inventory.py:48` (dead-code)
- Evidence:
```python
ambiguous_sites: list[MutationSite]
```
- Why: The module header says ambiguous mutations are `flagged rather than silently dropped`. A search of src finds no reader of ambiguous_sites outside this module: the invariant pass, the emitter, the data flow graph and every rendered section use mutation_sites only. A `change X` or `adjust X` mutation therefore has no effect on any output.
- Fix: Render the ambiguous sites in the registry section (for example a `needs review` column) or remove the field and the claim.
- Orchestrator check: A search of src finds ambiguous_sites only inside mutation_inventory.py (lines 48, 52, 71, 116, 129) and total_sites only at its own definition; invariant_pass.py:89 and the other consumers read mutation_sites only, against the header claim at line 7 that ambiguous mutations are flagged.

### cli L108. Process group setup uses preexec_fn while steps run in threads
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/process.py:213` (concurrency)
- Evidence:
```python
popen_kwargs["preexec_fn"] = os.setpgrp
```
- Why: Python documents preexec_fn as unsafe when the parent has threads, because the child can deadlock between fork and exec. The executor starts parallel steps in threads, and other callers run this class from worker threads too.
- Fix: Use start_new_session=True (or process_group=0), which does the same job without running Python code in the child.
- Orchestrator check: src/superclaude/cli/pipeline/process.py:212-213 sets preexec_fn=os.setpgrp, which Python documents as unsafe when the parent has threads, and executor.py:424-429 starts steps in threads. Lowered: execute_pipeline has no caller outside the pipeline package in src, and I found no thread use in the reflect callers of this class, so the 'other callers run it from worker threads' part is not shown; the fix (start_new_session) is still right.

### cli L109. Output file handles leak when the child fails to start
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/process.py:218` (resource-leak)
- Evidence:
```python
self._process = subprocess.Popen(self.build_command(), **popen_kwargs)
```
- Why: The stdout and stderr files are opened just before this call (line 204 for the second one). If the second open or the spawn raises, for example when the binary is missing, the handles already opened are never closed, and a retry loop leaks more each time. The error file's parent folder is also never created.
- Fix: Wrap the opens and the spawn in try/except that closes the handles before raising again.
- Orchestrator check: src/superclaude/cli/pipeline/process.py:199-218 opens the two files and calls Popen with no try, and only output_file.parent is created (line 187), so the claim is true. It is overstated: the handles stay on the object (lines 131-132) and are closed by terminate() (lines 306-308) or when the object is freed, so the leak is not unbounded; severity lowered.

### cli L110. Pending counter is set and never read
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/trailing_gate.py:58` (dead-code)
- Evidence:
```python
self._pending = 0
```
- Why: The pending count is taken from the queue size, so this field is unused. In the same class the thread list is appended to without the lock and never pruned (line 186), so it grows for the life of the runner.
- Fix: Remove the field and drop finished threads from the list.
- Orchestrator check: trailing_gate.py:58, 65 and 80 only write _pending; pending_count (line 85) reads the queue size, so the field is never read. Line 186 appends to _threads outside the lock; the list is emptied only by cancel() (line 222), so 'never pruned' is slightly overstated but it does grow for a runner that is never cancelled.

### cli L111. Resume log is written in place with no handling for a cut-off file
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/trailing_gate.py:583` (data-integrity)
- Evidence:
```python
self._persist_path.write_text(self.serialize(), encoding="utf-8")
```
- Why: The remediation log used for resume is rewritten directly on every change. A crash during the write leaves a cut-off file, and the loader a few lines below parses it with no error handling, so the resume then fails on the file that was meant to make it possible.
- Fix: Write to a temporary file and os.replace it, and treat an unreadable file as an empty log with a warning.
- Orchestrator check: src/superclaude/cli/pipeline/trailing_gate.py:583 writes the file in place with write_text, and load_from_disk (lines 586-591) passes the text to json.loads (line 573) with no error handling, so a cut-off file raises on resume. Lowered to low: Grep found no user of DeferredRemediationLog in src or scripts outside the package export.

### cli L112. Invariant check deliverables get duplicate IDs when two variables share a milestone
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/verification_emitter.py:70` (correctness)
- Evidence:
```python
deliverable_id = f"D{milestone}.{seq}.inv"
```
- Why: seq is the position of the mutation site inside one variable (line 68, idx + 1), so it restarts at 1 for every variable. Two variables born in milestone 2 (for example in D2.1 and D2.4) both get the ID D2.1.inv. Any consumer that keys deliverables by ID loses one of them, for example the lookup `{d.id: d for d in deliverables}` in dataflow_pass.py line 195, and the registry table shows the same verification ID for two different variables.
- Fix: Use one running counter across the whole call (as fmea_promotion.py does with its seq) or put the variable name in the ID.
- Orchestrator check: verification_emitter.py:65-70 sets seq = idx + 1 inside the per-variable loop, so two variables born in the same milestone both get D<m>.1.inv; fmea_promotion.py:83-113 uses one running counter instead. Lowered from medium because a search of src finds no caller of these passes outside pipeline/__init__.py re-exports, so no command produces the duplicate today.

### cli L113. The milestone helper is copied three times and its fallback strips characters, not a prefix
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/verification_emitter.py:125` (correctness)
- Evidence:
```python
return deliverable_id.lstrip("D-")
```
- Why: lstrip takes a set of characters, so it removes every leading `D` and `-`: `DATA-1` becomes `ATA-1` and `DD-x` becomes `x`, although the comment says the ID is used as it is. The same function body exists in fmea_promotion.py (line 176) and dataflow_pass.py (line 139), and the same two patterns are repeated in dataflow_graph.py (line 55) and _count_milestones, so a fix has to be made in five places.
- Fix: Keep one helper in one module, use removeprefix, and import it everywhere.
- Orchestrator check: verification_emitter.py:125, fmea_promotion.py:184 and dataflow_pass.py:147 all end with lstrip('D-'), which strips every leading D and dash (DATA-1 becomes ATA-1) although the comment at verification_emitter.py:124 says the id is used as it is; the same two patterns are repeated at dataflow_graph.py:55-60 and dataflow_pass.py:63-69.

### cli L114. Prompt policy module reads a file at import and has no importer
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/prompt_policy.py:17` (dead-code)
- Evidence:
```python
BASH_INSPECTION_POLICY = load_bash_inspection_policy()
```
- Why: The module loads a file and can raise at import time. A search of src found no module that imports it, so the constant is unused and the import-time read only matters to tests.
- Fix: Remove the module, or wire it into the prompt builders it was written for and load lazily.
- Orchestrator check: src/superclaude/cli/prompt_policy.py:17 loads the file at import and line 14 raises RuntimeError when it is missing. A search of src, tests, scripts, plugins and .github for the module name and both of its names, including as strings, found only tests/cli/test_bash_inspection_policy.py:8.

### cli L115. Cache surface hash includes machine-specific paths while the cache file is tracked in git
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/cache.py:86` (correctness)
- Evidence:
```python
matches.extend(f"installed:{p.as_posix()}" for p in root.glob(pattern))
```
- Why: The hash covers absolute paths under the user's home folder and globs relative to the current folder. The lookup and plugin cache files are tracked in the repository, so on another user, machine or working folder the hash differs, the loader discards every row, and the next put or plugin evaluation saves the emptied file over the tracked one.
- Fix: Hash names relative to each root instead of absolute paths, or stop tracking the cache files.
- Orchestrator check: src/superclaude/cli/recommend/cache.py:45 and 82-86 hash absolute paths under the home folder and paths relative to the current folder, and lines 127-139 discard rows on a mismatch. Corrections: git ls-files shows only .claude/cache/sc-recommend-lookup.yaml is tracked (the plugin file is un-ignored by .gitignore:142 but not tracked), and the tracked file holds 'rows: []', so no rows are lost today; the real effect is that a committed row can never be valid on another machine and every put rewrites the tracked file. Severity lowered.

