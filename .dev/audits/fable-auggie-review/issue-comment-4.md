**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 4 of 17. The auggie pass did not run.**

### cli L11. Checkpoint write renames without flushing to disk
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/checkpoint.py:80` (data-integrity)
- Evidence:
```python
with os.fdopen(fd, "w") as f:
```
- Why: The docstring claims crash safety, but there is no fsync before os.replace, so after a power loss progress.json can be empty and CheckpointReader.read then raises. The cleanup also catches only Exception, so Ctrl-C during the dump leaves a .progress_*.tmp file.
- Fix: Call f.flush() and os.fsync(f.fileno()) before the rename and clean up in a finally block.
- Orchestrator check: src/superclaude/cli/audit/checkpoint.py:80-82 closes the temp file and calls os.replace without os.fsync, and CheckpointReader.read (101) has no handling for an empty or invalid file. The cleanup at 83-88 catches Exception only, so KeyboardInterrupt leaves the temp file. Whether a power loss really leaves an empty file depends on the filesystem.

### cli L12. Property that always returns zero with a comment saying it is set later
- Severity: **low** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/coverage.py:26` (dead-code)
- Evidence:
```python
return 0.0  # Set by CoverageTracker after totals known
```
- Why: A read-only property cannot be set, and CoverageTracker never tries; the real percentage is computed in to_dict. Any caller reading .percentage gets 0.0.
- Fix: Delete the property.
- Orchestrator check: src/superclaude/cli/audit/coverage.py:24-26 is a read-only property that returns 0.0, and the real value is computed in to_dict at line 29. A grep finds no reader of .percentage under src/superclaude, so this is a misleading leftover.

### cli L13. Third, weaker copy of the token patterns misses several GitHub and API key forms
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/credential_scanner.py:24` (architecture)
- Evidence:
```python
("github_token", re.compile(r"gh[ps]_[A-Za-z0-9_]{36,}")),
```
- Why: The evidence module's list (secrets.py lines 43-50) covers gho_, ghu_, ghr_, github_pat_, sk- keys, Google keys and JWTs; this list covers none of them, and the next line repeats the ghp_ pattern so one classic token is counted twice. Two lists that claim the same job will keep drifting.
- Fix: Reuse TOKEN_PATTERNS from superclaude.cli.evidence.secrets and drop the duplicate ghp_ row.
- Orchestrator check: credential_scanner.py:24-25 has gh[ps]_ and then ghp_ again, so one classic token yields two detections; evidence/secrets.py:43-50 covers gh[pousr]_, github_pat_, sk- keys, Google keys and JWTs, none of which appear in credential_scanner.py:18-49.

### cli L14. Broken-link check has an unused base_dir and misreads links with titles or absolute paths
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/docs_audit.py:105` (correctness)
- Evidence:
```python
base_dir: str = "",
```
- Why: base_dir is documented but never used. A link written as [x](file.md "Title"), a root-relative link, a percent-encoded path or a link inside a code fence is reported as broken because the raw target text is joined to the file's folder and looked up as is.
- Fix: Strip the optional title, unquote the path, skip fenced blocks and either use base_dir or remove it.
- Orchestrator check: src/superclaude/cli/audit/docs_audit.py:105 declares base_dir and lines 115-132 never use it. The link pattern at line 77 keeps everything inside the parentheses, and line 120 joins that raw text to the file's folder, so a title, a leading slash or percent-encoding yields a path that is not in known_files; there is no code-fence handling in lines 87-97.

### cli L15. A file named .env is classified as source, not config
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/filetype_rules.py:117` (correctness)
- Evidence:
```python
ext = os.path.splitext(base)[1].lower()
```
- Why: os.path.splitext('.env') returns ('.env', ''), so the extension is empty and the file falls through to the SOURCE default. The '.env' entry in _CONFIG_EXTS only ever matches names like 'prod.env'.
- Fix: Treat a base name that starts with '.env' as config before the extension lookup.
- Orchestrator check: src/superclaude/cli/audit/filetype_rules.py:115-117 takes os.path.splitext of the base name, which gives an empty extension for '.env', so the test at line 136 fails and line 144 returns SOURCE. '.env.example' also lands in SOURCE.

### cli L16. Coupling counts any import line that contains the file stem as a substring
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/profile_generator.py:175` (correctness)
- Evidence:
```python
if stem in imp or base_name in imp:
```
- Why: A file named os.py, re.py or io.py is 'imported' by nearly every file, so its coupling is close to 1.0. The loop is also files times files times imports, and profile_file starts two `git log --follow` processes per file (lines 252-253).
- Fix: Compare against the imported module's last dotted component; get age and churn for all files from one `git log --name-only` pass.
- Orchestrator check: src/superclaude/cli/audit/profile_generator.py:174-177 counts an importer when the file stem is a substring of any import line, so short stems such as re or os match unrelated imports; profile_batch calls it once per file (files times files times imports). Lines 252-253 call _git_file_age and _git_file_churn, each a 'git log --follow' process (113-121, 142-143).

### cli L17. TYPE_CHECKING flag is read but never set
- Severity: **low** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/reachability.py:265` (dead-code)
- Evidence:
```python
if self._in_type_checking:
```
- Why: _in_type_checking is initialised to False and never assigned again; visit_If handles the guard by not visiting the body. The check here is dead and visit_Import has no matching check, which misleads a reader.
- Fix: Remove the attribute and the check.
- Orchestrator check: src/superclaude/cli/audit/reachability.py:227 sets _in_type_checking to False and a grep of the file finds no other assignment; line 265 reads it in visit_ImportFrom only, and visit_If (229-237) does the real skipping. Dead check, no wrong behaviour.

### cli L18. modules_parsed counts modules that were not found or failed to parse
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/reachability.py:415` (correctness)
- Evidence:
```python
modules_parsed=len(self._parsed_modules),
```
- Why: A name is added to _parsed_modules before the file lookup (line 464), so standard library imports, missing modules and syntax-error files all count. The gate check 'modules_parsed must be > 0 (analysis actually ran)' is therefore true even when the entry module does not exist on disk.
- Fix: Count only modules whose source was parsed, in a separate set.
- Orchestrator check: reachability.py:464 adds the name before the file lookup at 465-468 and before parsing at 470-476, and reachability.py:415 reports the size of that set, so a missing or unparseable entry module still gives modules_parsed 1 and passes the check at 690-695. Overstated: standard library imports are not counted, because recursion only follows names that _extract_module finds on disk (reachability.py:489-503); a missing entry module also leaves its targets unreachable, so the verdict is FAIL anyway.

### cli L19. Reachability report frontmatter is written without YAML escaping
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/reachability.py:777` (correctness)
- Evidence:
```python
lines.append(f"{key}: {value}")
```
- Why: manifest_path and source_root are interpolated raw. A path containing ': ' or ' #' yields frontmatter that a YAML parser reads differently or rejects. The sibling wiring report uses yaml.safe_dump and says it does so to prevent this.
- Fix: Build the block with yaml.safe_dump as wiring_gate.emit_report does.
- Orchestrator check: reachability.py:774-778 writes each frontmatter value with an f-string, including str(manifest_path) and str(source_root) (765-766), with no quoting, while wiring_gate.py:818 uses yaml.safe_dump. The gate's own checks read the block with regular expressions (reachability.py:661-695), so only a real YAML reader is affected.

### cli L20. No renderer produces any of the sections the completeness check requires
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/report_completeness.py:13` (api-contract)
- Evidence:
```python
MANDATED_SECTIONS = [
```
- Why: The required keys are executive_summary, findings_by_tier, action_items, coverage_metrics, validation_results and dependency_graph_summary. render_summary, render_standard and render_detailed emit depth, total_findings, tier_counts, sections or files, and conflicts, so every rendered report fails the check on all six.
- Fix: Align the key names in one place, or have the renderers emit the mandated sections.
- Orchestrator check: src/superclaude/cli/audit/report_completeness.py:13-20 requires six keys, and none of them is produced in report_depth.py:76-83, 123-129 or 159-165; a grep finds 'executive_summary' nowhere else under src/superclaude. No code passes a rendered report to validate_report_completeness, so the failure appears only when a caller joins the two.

### cli L21. Limitations text states edge weights that differ from the code
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/report_limitations.py:72` (docs)
- Evidence:
```python
"Tier-C weighted at 40% vs Tier-A 100%, dead code detection "
```
- Why: dependency_graph.py sets Tier A to 0.90 and Tier C to 0.35 (lines 36-38), and nothing weights edges at all in dead-code detection. The same catalogue mentions 'Tier-2/3 files' although only two tiers exist. This text is copied into every final report.
- Fix: Derive the numbers from TIER_CONFIDENCE or reword without figures.
- Orchestrator check: src/superclaude/cli/audit/report_limitations.py:72 says Tier-C 40% against Tier-A 100%, while dependency_graph.py:35-39 sets 0.90 and 0.35, and dead_code.py:176-177 only counts Tier A and Tier B importers without weights. 'Copied into every final report' is not shown: no caller of build_limitations_section or render_limitations_markdown exists under src/superclaude.

### cli L22. Resume treats a phase as done by batch-id prefix, which the decomposer's ids never have
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/resume.py:101` (correctness)
- Evidence:
```python
phase_batches = [b for b in all_batch_ids if b.startswith(phase)]
```
- Why: batch_decomposer creates ids of the form 'B-0001' (line 180) with no phase in them, so completed_phases stays empty and next_phase is always the first phase. With prefixed ids, 'phase-1' would also claim 'phase-10' batches. MergedResults.is_complete is never set to True either.
- Fix: Store the phase on BatchStatus and group by that field.
- Orchestrator check: src/superclaude/cli/audit/resume.py:101 selects a phase's batches by startswith(phase), while batch_decomposer.py:180 builds ids as 'B-0001'; with those ids completed_phases stays empty. is_complete is never set True (resume.py:150-153 and a grep of src/superclaude). No caller of determine_resume_point exists under src/superclaude, so the ids a real caller passes are not established.

### cli L23. Unreachable JS import branch in the default analyzer
- Severity: **low** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/tool_orchestrator.py:124` (dead-code)
- Evidence:
```python
elif stripped.startswith("import "):
```
- Why: The first condition at line 121 already matches every line that starts with 'import ', so this branch never runs.
- Fix: Delete the branch.
- Orchestrator check: src/superclaude/cli/audit/tool_orchestrator.py:121 already tests startswith('import '), so the elif at line 124 with the same test can never run. Both branches do the same append, so nothing is lost.

### cli L24. Registry check ignores annotated assignments
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/wiring_gate.py:591` (correctness)
- Evidence:
```python
if not isinstance(node, ast.Assign):
```
- Why: A registry written as `STEP_REGISTRY: dict[str, Callable] = {...}` is an ast.AnnAssign node and is skipped, so broken entries in typed registries are never reported. _resolve_name_in_scope has the same blind spot for annotated module-level names.
- Fix: Handle ast.AnnAssign with a Name target and a value alongside ast.Assign.
- Orchestrator check: wiring_gate.py:591-592 skips every node that is not ast.Assign, so an annotated registry (ast.AnnAssign) is never checked, and _resolve_name_in_scope handles only ast.Assign for module-level names (wiring_gate.py:545-548).

### cli L25. files_analyzed counts collected files, not parsed ones, and the tree is collected and parsed several times
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/wiring_gate.py:694` (docs)
- Evidence:
```python
files_analyzed = len(files)
```
- Why: The dataclass says files_analyzed is the number successfully parsed and files_skipped includes unparseable files; files that fail to parse are counted as analysed. Lines 692 and 693 run the same collection twice, and each of the three analysers then walks and parses the whole tree again.
- Fix: Parse once in run_wiring_analysis, pass the trees to the analysers, and count parse failures as skipped.
- Orchestrator check: wiring_gate.py:694 sets files_analyzed to the collected count although the dataclass text says successfully parsed (wiring_gate.py:75-76) and parse failures return None without being counted (164-174). Lines 692 and 693 make the same collection call twice, and each analyser collects and parses again (338-344, 432-439, 575-583).

### cli L26. send.sender is used only by its own test
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/coord_watch/send.py:80` (dead-code)
- Evidence:
```python
def sender(ctx: ModuleContext, run_id: str) -> Sender:
```
- Why: The module that runs the watcher imports only send_wake and builds its own sender; a search of src and tests finds this function called only in tests/coord_watch/test_send.py. The test therefore covers a path production never takes.
- Fix: Use this function from module.py or delete it and point the test at the real sender.
- Orchestrator check: src/superclaude/cli/coord_watch/send.py:80-86 is called only at tests/coord_watch/test_send.py:179; src/superclaude/cli/coord_watch/module.py:51 imports send_wake alone. The function is a three-line wrapper around send_wake, which production does use, so the test still exercises the real send path.

### cli L27. Pending slot check misses keys the resend reads
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/coord_watch/state.py:153` (error-handling)
- Evidence:
```python
and all(isinstance(slot.get(name), kind) for name, kind in _SLOT_TYPES.items())
```
- Why: The docstring says the slot has every key the resend reads, but _SLOT_TYPES has no supersedes or first_tried_at, the payload's inner keys are not checked, and a change kind is checked only to be a string although KIND_ORDER.index raises on an unknown one. A damaged or older watch.json then fails every tick with an exception instead of ending as invalid state.
- Fix: Add the missing keys and a kind-in-KIND_ORDER test to the validators.
- Orchestrator check: src/superclaude/cli/coord_watch/state.py:113-122 and 149-156 do not check supersedes, first_tried_at, the payload's inner keys or that a change kind is in KIND_ORDER, while src/superclaude/cli/coord_watch/pending.py:124, 136, 145 and 434-436 read them with plain indexing. The failure needs a hand-damaged or older watch.json and, for line 145, an event file that is not on disk yet; how the engine reports the exception was not traced.

### cli L28. Doctor crashes on an unreadable command file
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/doctor.py:354` (error-handling)
- Evidence:
```python
required_skills.update(skill_activation_targets(command_path))
```
- Why: The health command reads every command file with no handling for a read or decode error. One bad file ends the whole report with a traceback, which is the case the command exists to diagnose.
- Fix: Catch the read error and report the file as a failed check.
- Orchestrator check: src/superclaude/cli/doctor.py:353-354 calls skill_activation_targets, which does read_text(encoding='utf-8') with no handling (install_skills.py:37), and the call site at doctor.py:38 has no try, so one unreadable command file ends the report with a traceback.

### cli L29. Engine Orca resolver falls back to bare orca, which the sweep forbids
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/engine/orca.py:107` (architecture)
- Evidence:
```python
for name in (configured,) if configured else ("orca-ide", "orca"):
```
- Why: The docstring says the binary is resolved the way the sweep does, but the sweep's default is orca-ide with a comment that it is never bare orca (INV-017). The ledger build, Run discovery and the watcher's send can therefore run a different binary than the probes of the same tick when orca-ide is not on PATH.
- Fix: Decide one rule and keep it in one place: either drop the orca fallback here or have probes use this resolver, and correct the docstring.
- Orchestrator check: src/superclaude/cli/engine/orca.py:107 tries orca-ide and then bare orca, while src/superclaude/cli/sweep/probes.py:68 and 339-341 use orca-ide only and say never bare orca (INV-017). The engine docstring (orca.py:98-101) does state the orca fallback openly, so the gap is the two rules disagreeing, not a hidden behaviour.

### cli L30. end_group can return while the process group is still alive
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/engine/worker.py:263` (docs)
- Evidence:
```python
Returns only when no process of the group is left, so the caller can keep the lock until then.
```
- Why: Both wait loops stop after a grace period and the function returns whether or not the group is gone, so the promise the tick lock relies on is not kept in the worst case. _group_alive also treats a permission error as alive while _signal_group lets that same error propagate.
- Fix: Return a flag (or raise) when the group outlives the last grace period so the caller can record it, and correct the docstring.
- Orchestrator check: src/superclaude/cli/engine/worker.py:275-282 stops both wait loops after grace_s and returns either way, against the docstring at line 263, and its caller at worker.py:587 relies on that to hold the lock. _group_alive (245-252) treats PermissionError as alive while _signal_group (255-257) suppresses only ProcessLookupError.

### cli L31. A timestamp without a time zone is read as the machine's local time
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `src/superclaude/cli/estimate/adapters.py:49` (correctness)
- Evidence:
```python
return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()
```
- Why: For a text with no `Z` and no offset, fromisoformat returns a naive value and timestamp() interprets it in the local zone of the machine, so the same input gives different seconds on different machines and all gaps against UTC stamps shift by the zone offset. active_time.whole (line 43) and the interval check (line 86) both use this function. Whether any current source produces such a stamp was not checked; GitHub and transcript stamps normally end in Z.
- Fix: Reject a naive value with an error, or attach UTC explicitly before calling timestamp().
- Orchestrator check: adapters.py:49 calls fromisoformat(...).timestamp() with no check for a missing zone, so a zoneless text would be read in the machine's local zone. Every stamp the estimate code writes itself ends in Z (active_time.py:47, collect.py:356, survey.py:59); the rest come from GitHub and from Claude Code transcripts (transcripts.py:85-88), whose format the repository cannot settle.

### cli L32. The per pull request path accounting check compares the classifier's output with its own input
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/estimate/classify_paths.py:238` (correctness)
- Evidence:
```python
acc = accounting(part, pr["paths"])
```
- Why: part is classify(pr["paths"], ...), which puts each input path into exactly one of the three lists, so mapped plus ignored plus unmapped always equals pr["paths"]. The check can never be false, the FAIL status on line 239 is unreachable, and check_accounting has no caller in the estimate package. The docstring presents this as a control that the totals match the acquired paths, but a path lost during acquisition is not detected because no independent count (for example the file count GitHub reports for the pull request) is compared.
- Fix: Compare against an independent number such as the pull request's reported changed-file count, or describe the check as an internal self-test.
- Orchestrator check: classify (classify_paths.py:161-169) puts each input path into exactly one of three lists, so accounting(part, pr['paths']) at line 238 always returns ok and the FAIL value at line 239 cannot occur; check_accounting (line 203) is called only from tests/estimate/test_classify_paths.py. The docstring at lines 11-13 presents this as a check against the acquired paths.

### cli L33. A claim whose file list was cut short still gets a firm complex or not-complex word
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/estimate/classify_paths.py:258` (correctness)
- Evidence:
```python
word = structural_word(whole["entry_count"], bool(flags))
```
- Why: When a pull request is flagged files_truncated only part of its paths are known, so the count of touched entries is a lower bound, yet the word is computed the same way and can come out `not-complex`. The basis is recorded as `files-truncated` (line 256), but table.py structural_class (lines 83 to 89) reads only the word, so such a record is counted in the not-complex class of the shipped table.
- Fix: Give a truncated claim its own word or leave it out of the draft_registry family unless it already reached two entries.
- Orchestrator check: classify_paths.py:255-258 records the basis 'files-truncated' but computes the word from the partial entry count in the same way, and structural_of (lines 276-280) and table.py:83-89 look only at the word and the no-linked-pr basis, so a truncated record with fewer than two known entries is counted as not-complex.

### cli L34. A crash during the shadow copy leaves a cut-off file that is never replaced
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/estimate/collect.py:365` (data-integrity)
- Evidence:
```python
with open(dest, "xb") as handle:
```
- Why: Exclusive create means an existing file is never overwritten. If the process stops during the write, the partial file stays and every later run treats it as already collected.
- Fix: Write to a temporary name and rename it into place.
- Orchestrator check: src/superclaude/cli/estimate/collect.py:365 creates the file with mode xb and writes in place; on a later run lines 339-340 see that it exists and _same_record (lines 123-133) returns False for cut-off JSON, so the file is reported as kept and never rewritten. The window is small because the file is small.

### cli L35. The guard against other organization repositories in the shipped table is case-sensitive
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `src/superclaude/cli/estimate/estimate_table.py:46` (security)
- Evidence:
```python
r"#\d|record_key|IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))|\.dev/estimation/local"
```
- Why: The pattern is the last check before the table file is written and is meant to stop the name of any non-public repository of the organization. It matches only the exact spelling `IronbellyOrg`, while the estimate code lower-cases repository names when it builds keys (adapters.py line 9 states the key is lower case). A lower-case `ironbellyorg/<other repository>` in the output would pass. The first line of defence (the visibility filter on line 107) still applies, so this is a gap in a backstop and not a known leak.
- Fix: Compile the pattern with re.IGNORECASE.
- Orchestrator check: The pattern at estimate_table.py:45-47 is compiled without IGNORECASE, so a lower-case organization name would pass. I found no path that puts one in the table text: manifest names come from GitHub's nameWithOwner (survey.py:104, build_dataset.py:228) and the only lower-cased form, the record key (transcripts.py:72), always carries '#<number>', which the same pattern blocks. Whether a manifest can hold a lower-case name depends on survey input the repository does not fix.

### cli L36. A failed finalize leaves pending folders that block every later rebuild
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/estimate/rebuild.py:174` (error-handling)
- Evidence:
```python
sid = build_dataset.finalize(root)
```
- Why: The finalize call is outside the try block that cleans up the pending folders. If it raises, the folders stay, and the guard near line 114 refuses the next rebuild until someone removes them by hand.
- Fix: Move the call inside the cleanup block.
- Orchestrator check: src/superclaude/cli/estimate/rebuild.py:174 calls build_dataset.finalize after the try block that ends at line 173, so a raise there (for example the 'snapshot folder already exists' error at visibility.py:132-134) leaves both pending folders, and the guard at rebuild.py:113-117 refuses the next rebuild.

### cli L37. Issue-number patterns are defined three times with small differences
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/estimate/records.py:80` (anti-pattern)
- Evidence:
```python
_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
```
- Why: The same branch and keyword patterns exist in acquire.py, and transcripts.py has a third variant that differs slightly. A branch name can then be linked to an issue by one module and not by another, which changes the dataset without any error.
- Fix: Keep one definition and import it in the other two modules.
- Orchestrator check: src/superclaude/cli/estimate/records.py:80-84 and acquire.py:115-119 hold the same two patterns character for character, and transcripts.py:34 has a variant ending in '(?:-|$)' instead of '(?!\d)', so a name like issue-12_x matches the first two and not the third.

### cli L38. Survey makes one API call per closed issue with no rate budget
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/estimate/survey.py:214` (performance)
- Evidence:
```python
1 for n in numbers if has_complexity(field_values(gh, repo, n))
```
- Why: The count calls the API once for each issue number, in sequence, with none of the budget check the acquire module uses. On a repository with thousands of closed issues it is slow and can use up the rate limit; a non-list answer also raises an error type the caller does not handle.
- Fix: Reuse the budget check from acquire and validate the answer's type.
- Orchestrator check: src/superclaude/cli/estimate/survey.py:212-215 makes one field_values call per closed issue, in sequence, when the repository has claims; the Gh wrapper (lines 67-88) only retries and has no rate budget like acquire.py:223-248. has_complexity (line 186) raises AttributeError on a mapping answer, which the 'except SurveyError' at line 216 does not catch.

### cli L39. Unused helper would write a private repository's name into the committed dataset
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/estimate/visibility.py:99` (dead-code)
- Evidence:
```python
def write_aggregate_counts(owner_repo, counts, root=ROOT):
```
- Why: The function has no caller in src. It writes without the visibility check the other writers use, which goes against the module's own rule that a committed file never names a non-public repository, so it is a trap for the next person who calls it.
- Fix: Delete it, or route it through the same check as the other writers.
- Orchestrator check: src/superclaude/cli/estimate/visibility.py:99-116 writes the repository name into the file name and body under dataset/pending (the committed side, lines 9-11) without check_write, against the comment at lines 28-29 that a committed file never names a non-public repository. Grep of src and scripts found only the definition, no caller, no dynamic or string reference.

### cli L40. Layout path-safety guard accepts '.' and '..' as eval ids
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/artifact_layout.py:101` (security)
- Evidence:
```python
_EVAL_ID_PATH_SAFETY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
```
- Why: The character class contains the dot, so compose_per_eval_dir(run_dir, '..') returns run_dir/per-eval/.. and allocate_per_eval_paths creates an artifacts directory one level up. The guard also uses match with a trailing $, which accepts an id ending in a newline. The comment says this layer exists to reject path-traversal candidates independently of the stricter loader regex, and it does not do that for the two classic traversal names.
- Fix: Use fullmatch and reject ids that are '.' or '..' or start with a dot, or simply reuse EVAL_ID_PATTERN here.
- Orchestrator check: artifact_layout.py:101 allows dots and 240 uses match with a trailing $, so '..', '.' and an id ending in a newline pass the guard the comment at 96-100 says rejects traversal names. Lowered from medium: the loader's stricter id pattern (artifact_layout.py:108, schema line 67) runs first on every manifest id, and '..' only moves the artifacts folder up one level inside the same run directory.

### cli L41. Run id has one-second resolution, so two runs of the same suite started in the same second share one run directory
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/artifact_layout.py:171` (concurrency)
- Evidence:
```python
return f"{time_segment}-{digest}"
```
- Why: The id is derived only from the start time truncated to seconds and the --suite text. Two eval run processes launched together from the same directory (a CI matrix, a shell loop) get the same directory, create it with exist_ok, and overwrite each other's summaries and per-eval folders; each disk poller also counts the other run's files. allocate_session_id nevertheless states the run id is unique per invocation.
- Fix: Add a random or pid-based suffix to the directory name (keep the deterministic part as a prefix if the determinism test needs it), or fail when the run directory already exists.
- Orchestrator check: commands.py:1320 stamps the start time to whole seconds, artifact_layout.py:166-171 derives the id only from that stamp and the suite text, and commands.py:1796 creates the directory with exist_ok, so two same-second runs share it. The module docstring at artifact_layout.py:26-31 says this collision is intended, while orchestrator.py:97-98 calls the run id unique per invocation.

### cli L42. Eval harness imports a model constant from the review decide eval package
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/claude_process.py:253` (layering)
- Evidence:
```python
from superclaude.cli.review.decide.eval import case_audit  # loads fcntl
```
- Why: The adapter reaches into an unrelated feature package at call time to read one string (READER_MODEL), and the same import and merge block is duplicated in build_env and _build_process. A change or import failure in the decide eval code breaks spawning for the eval harness, and the trailing comment does not explain the dependency.
- Fix: Move the pinned model id to a shared constants module (or EvalConfig) and build the merged env in one helper.
- Orchestrator check: claude_process.py:253 and 286 import superclaude.cli.review.decide.eval.case_audit at call time only to read READER_MODEL (case_audit.py:86), and the same merge block appears twice (255-259 and 288-293).

### cli L43. manifest_n is the expanded count, not the pre-expansion row count it is documented to be
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/commands.py:1781` (correctness)
- Evidence:
```python
manifest_n = len(parsed.evals)
```
- Why: parsed.evals is the list after parameterize expansion, while RunCounts, the summary schema and _compute_run_stats all define manifest_n as the number of manifest rows before expansion. For a suite with a three-row parameterized eval the summary reports manifest_n one or more too high, so the N versus N' accounting in summary.json cannot be used as intended.
- Fix: Have the loader expose the raw row count on ParsedSuite and use that.
- Orchestrator check: commands.py:1781 sets manifest_n to len(parsed.evals), which loader.py:432-438 and 556 define as the list after parameterize expansion, while models.py:750-751 and commands.py:1494 define manifest_n as the row count before expansion.

### cli L44. Disk budget advice tells operators to pass '--keep-home False', which the CLI rejects
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/disk_budget.py:155` (docs)
- Evidence:
```python
"--keep-home False on the next invocation; see docs/eval/retention.md "
```
- Why: --keep-home is declared as a boolean flag with no value, so following the printed advice makes click fail on an unexpected extra argument. The same text also says junit.xml is retained, although it is only written when --junit was passed.
- Fix: Reword to 'omit --keep-home' and mention junit.xml only conditionally.
- Orchestrator check: disk_budget.py:154-155 advises passing --keep-home False, but commands.py:1612-1615 declares --keep-home as a flag with no value, so the extra word is rejected. The same text at 151 lists junit.xml as retained although it is written only with --junit (commands.py:1655-1659).

### cli L45. EvalResult cannot parse the 'Z' timestamps the harness produces on Python 3.10, and the class is unused
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/models.py:467` (correctness)
- Evidence:
```python
datetime.fromisoformat(self.end) - datetime.fromisoformat(self.start)
```
- Why: The harness stamps times as '...Z' (see _utc_iso_now), and datetime.fromisoformat only accepts the Z suffix from Python 3.11, while the project supports 3.10. Constructing an EvalResult with harness timestamps on 3.10 raises ValueError. No production code builds an EvalResult, so this is latent.
- Fix: Reuse artifact_layout._parse_iso for the subtraction, or remove EvalResult until something needs it.
- Orchestrator check: models.py:465-468 calls datetime.fromisoformat on the raw start and end strings, the harness stamps a Z suffix (commands.py:1320), and pyproject.toml:16 allows Python 3.10, whose fromisoformat does not accept Z (artifact_layout.py:133-134 works around the same limit). No code under cli/eval constructs EvalResult; the 3.10 behaviour is recalled, not run, since the local environment is 3.11.15.

### cli L46. PtyDriver.read_stdout is documented as non-blocking but waits up to the default 30 seconds
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/pty_driver.py:321` (docs)
- Evidence:
```python
wait = self._default_timeout if timeout is None else float(timeout)
```
- Why: The module and method docstrings say the call returns an empty string immediately when no data is available, but with the default timeout=None it blocks for default_timeout. The terminate docstring likewise says SIGTERM, while pexpect's terminate sends SIGHUP and SIGINT (and SIGKILL when forced). A caller relying on the documented behaviour will stall or pick the wrong signal handling.
- Fix: Default timeout to 0 for a true poll, or fix both docstrings to describe what happens.
- Orchestrator check: pty_driver.py:19-20 and 306-310 call read_stdout non-blocking, but 321 waits default_timeout (30.0, line 137) when timeout is None; the docstring at 312-314 does state that, so the fault is a self-contradicting docstring, slightly narrower than the finding says. The terminate docstring at 391 says SIGTERM while the installed pexpect (pty_spawn.py:641-654) sends SIGHUP, SIGCONT, SIGINT and SIGKILL when forced.

### cli L47. busy loop in PtyStream.read_line after the child has exited
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/pty_stream.py:231` (performance)
- Evidence:
```python
if not chunk:
```
- Why: PtyDriver.read_stdout turns end-of-file into an empty string and returns at once, and read_line treats an empty chunk as 'try again' with no sleep. Once the child is gone, read_line spins at full CPU until its timeout expires and then reports a timeout rather than end of stream, so a crashed child looks like a stall and costs the whole budget.
- Fix: Let the driver signal end-of-file distinctly (raise or return None) and have read_line stop, returning the buffered tail or raising a dedicated error.
- Orchestrator check: pty_driver.py:326-327 returns an empty string at once on end of file and pty_stream.py:231-232 loops again with no sleep, so after the child exits read_line spins until the deadline at 223-227 and raises a timeout. PtyStream is not used in production yet.

### cli L48. Unused constant _JUNIT_FAILURE_STATUSES
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/run_report.py:254` (dead-code)
- Evidence:
```python
_JUNIT_FAILURE_STATUSES: frozenset[str] = frozenset(
```
- Why: The set is defined and never referenced; render_junit_xml uses two inline literal sets instead, and the same five statuses are already in _FAILURE_STATUSES. A reader may change the constant expecting the JUnit output to follow.
- Fix: Delete it, or use it in render_junit_xml.
- Orchestrator check: run_report.py:254-256 defines _JUNIT_FAILURE_STATUSES and a search of src/superclaude finds no other reference; render_junit_xml uses inline sets at 311 and 320 and the same five statuses already sit in _FAILURE_STATUSES at 62-64.

### cli L49. JUnit suite totals disagree with the testcase elements for TIMEOUT
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/run_report.py:284` (correctness)
- Evidence:
```python
"failures": str(totals.failed + totals.timeout),
```
- Why: The testsuite attribute counts timeouts as failures, but each TIMEOUT testcase gets an <error> child (line 320), and the errors attribute counts only errored plus interrupted. A run with one timeout reports failures=1 errors=0 while the body contains zero <failure> and one <error>, which strict JUnit consumers flag as inconsistent and which misreports the breakdown in CI dashboards.
- Fix: Count timeout under errors (errored + interrupted + timeout) to match the element mapping, or emit <failure> for TIMEOUT; keep the two in step.
- Orchestrator check: run_report.py:284 adds timeouts to the failures attribute while 320-328 gives each TIMEOUT case an <error> child and 285 leaves timeouts out of errors, so attribute and body disagree. Lowered from medium: the total of non-passing cases is still right and the claim that strict consumers reject the file was not established from the repository.

### cli L50. Signal handler takes a non-reentrant lock that the interrupted code may already hold
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/signal_handler.py:99` (concurrency)
- Evidence:
```python
with self._signum_lock:
```
- Why: The handler runs on the main thread between bytecodes. If a second signal (SIGINT then SIGTERM, or a double Ctrl-C) arrives while the first handler is inside this with block before the event is set, the nested handler sees the token as not cancelled, tries to take the same plain Lock and blocks forever. The same happens if the main thread is reading the signum property when a signal lands. The window is small but the result is a hang.
- Fix: Do not lock in the handler path: set the event first and store signum without a lock (assignment is atomic), or use an RLock.
- Orchestrator check: signal_handler.py:97-103 tests the event and then takes a plain Lock inside the handler path (242-243); a second signal delivered on the same main thread before the event is set at 103 would block on that lock forever. The second scenario is weaker than stated: no code under src/superclaude reads the signum property, so only the tiny double-signal window is real.

### cli L51. Suites README is out of date: wrong line references, 'sole shipped suite', and a callbacks feature that does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/suites/README.md:31` (docs)
- Evidence:
```markdown
glob (`suites_dir.glob("*.yaml")` at `commands.py:606`).
```
- Why: discover_suite_manifests is at commands.py lines 669 to 684 and resolve_suite_manifest at 1091 to 1127, not the cited 591-606 and 1008-1044. The table calls real.yaml the only shipped suite while 17 manifests ship and most are missing from the inventory. It also says *_callbacks.py modules are imported lazily for 'callback:' entries, but no Python code reads such entries and the schema forbids the field.
- Fix: Replace line numbers with function names, complete the inventory, and mark the callback escape hatch as not implemented.
- Orchestrator check: suites/README.md:31, 40, 50, 137 and 171-173 cite commands.py:591-606 and 1008-1044, but discover_suite_manifests is at commands.py:669-684 and resolve_suite_manifest at 1091-1127. README line 19 calls real.yaml the sole shipped suite while 17 manifests are on disk and the table lists six; line 27 describes callbacks modules, yet no Python code under cli/eval reads a callback entry and suite.schema.json:128 forbids extra eval fields.

### cli L52. eval_smoke ES1 asserts a JSON key that eval doctor --json never emits
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/suites/eval_smoke.yaml:65` (tests)
- Evidence:
```yaml
contains: '"capabilities"'
```
- Why: The doctor payload keys are report, blocked_evals, skip_flags, hard_failures, soft_skips, soft_xfails and coverage_gate; no key or value is the quoted string "capabilities". If the expects were ever evaluated against real output this smoke eval would fail on a healthy host. It is hidden today only because eval run does not evaluate expects.
- Fix: Assert on '"hard_failures"' (or another real key) instead.
- Orchestrator check: eval_smoke.yaml:65 expects the quoted text capabilities in stdout, while the doctor payload keys are report, blocked_evals, skip_flags, hard_failures, soft_skips, soft_xfails (capabilities.py:147-154) plus coverage_gate (commands.py:556), and no Python file under cli/eval contains that quoted literal. Caveat: the checked stdout is a model session's reply, which could in principle contain the text, and expects are not evaluated today.

### cli L53. Every capture without --attempt leaves a lock file and a record file behind for good
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/evidence/spool.py:291` (resource-leak)
- Evidence:
```python
path = self.dir / f".{self.identity.key()}.lock"
```
- Why: The capture command uses a random attempt id when none is given (cli.py line 334), so each run has a new identity key and creates a new hidden lock file plus a JSON record in the owner's spool folder. Nothing ever removes them, and _records globs that folder on every later run.
- Fix: Unlink the lock file in __exit__ after a successful publish when the identity used a generated attempt id, or add a prune step.
- Orchestrator check: evidence/cli.py:334 substitutes a random id when --attempt is absent, the id is part of Identity.key() (spool.py:60-63), spool.py:291-293 creates .<key>.lock and __exit__ (spool.py:172-186) only closes the descriptor; no unlink of a lock exists in the evidence package. Narrowed: the JSON record is kept on purpose as the identity of the raw copy that also stays in the spool (spool.py:266-267), so the avoidable leftover is the empty lock file.

### cli L54. Scaffold write skips the protected-path check
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/init_lite.py:278` (correctness)
- Evidence:
```python
_atomic_write(path, body)
```
- Why: The module says writes under the protected context folder are forbidden under every flag combination (line 204), but this write is not passed through the check. If the guidance folder is a link into that folder, the scaffold files are written there.
- Fix: Resolve the path and run the protected-path check before this write.
- Orchestrator check: src/superclaude/cli/init_lite.py:267-282 writes the scaffold files with _atomic_write and never calls _is_protected_context_path, which the report write does at 247; the scaffold path under .dev/superclaude/project-guidance is not resolved, so a link into .claude would be followed. It needs the user to have made that link.

### cli L55. Receipt-listed version folder is always deleted and downloaded again when discovery fails
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_codegraph.py:348` (correctness)
- Evidence:
```python
if listed and os.path.lexists(vdir):
```
- Why: A version folder that is not in the receipt is reused when its binary prints the pinned version (line 296), but one that is in the receipt is removed and fetched again whenever the earlier discovery did not accept the install, for example because the launcher link is the user's own and was left alone. Each install then re-downloads and deletes the folder the registered server is running from.
- Fix: Apply the same prints-the-pin reuse test to a listed folder before deleting it.
- Orchestrator check: src/superclaude/cli/install_codegraph.py:125-128 discovery looks only at PATH and ~/.local/bin; when it fails and the version folder is in the receipt, 296 skips the reuse test and 348-350 deletes and replaces the folder after a new download, and a user-owned link is left alone at 258-260 so the next run repeats. Low: each run still ends in a correct, checksum-verified install; the cost is a repeated download in an unusual setup.

### cli L56. Installed-commands listing ignores a custom target folder
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_commands.py:190` (api-contract)
- Evidence:
```python
commands_dir = Path.home() / ".claude" / "commands" / "sc"
```
- Why: The install function accepts a target path, but the listing function always reads the home folder. After an install to a custom target the listing reports the commands as not installed.
- Fix: Give the listing function the same optional target argument.
- Orchestrator check: src/superclaude/cli/install_commands.py:183-190 always reads ~/.claude/commands/sc, and main.py:114 calls it with no argument even when install --list is given --target, so a custom target shows as not installed.

### cli L57. Unreadable settings file crashes the hook merge
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_hooks.py:355` (error-handling)
- Evidence:
```python
existing = json.loads(target_path.read_text(encoding="utf-8"))
```
- Why: Only a JSON parse error is handled around this read. A settings file that is not valid UTF-8 raises UnicodeDecodeError and the install step ends with a traceback instead of the clear message used for bad JSON.
- Fix: Catch UnicodeDecodeError (and OSError) with the JSON error and report the same message.
- Orchestrator check: src/superclaude/cli/install_hooks.py:354-356 catches only json.JSONDecodeError around read_text; UnicodeDecodeError is not a subclass of it and the step wrapper at main.py:21-24 catches only OSError, so a settings file with bad bytes ends in a traceback.

### cli L58. Session id check accepts a trailing newline and has no caller
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_hooks.py:620` (dead-code)
- Evidence:
```python
return bool(_SESSION_ID_PATTERN.match(session_id or ""))
```
- Why: A pattern ending in $ used with match() also accepts the value followed by a newline. A search of src found no caller of this function, so it is unused code that would be wrong for a path-safety check if someone started to use it.
- Fix: Delete the function, or switch it to fullmatch.
- Orchestrator check: src/superclaude/cli/install_hooks.py:608-620 uses match() with a pattern ending in $, which accepts a trailing newline. A repository-wide search (excluding .dev) found the name only in its definition, CHANGELOG.md:1149 and tests/cli/test_install_hooks.py; no source or hook script calls it.

### cli L59. Installed-server check is a substring search over the whole list output
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_mcp.py:567` (correctness)
- Evidence:
```python
return server_name.lower() in output.lower()
```
- Why: Any appearance of the name anywhere in the output counts, including inside another server's name, a path or a plugin-provided entry, and an empty name always matches. The listing function also runs the list command once per known server, each call with its own long time limit.
- Fix: Parse the server names from the output once and compare whole names.
- Orchestrator check: src/superclaude/cli/install_mcp.py:567 is a substring test over the whole list output (an empty name is always true), and list_available_servers calls it once per server at 1342, each with a 60 second limit. The install path already knows about this and re-checks with an exact lookup at 1150-1158, so the wrong answer mainly affects listings and the plugin precondition.

### cli L60. API key is passed on a shell command line
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_mcp.py:1238` (security)
- Evidence:
```python
env_args = ["-e", f"{api_key_env}={api_key}"]
```
- Why: The key becomes an argument of a command that is joined to a string and run through the user's shell (line 147), so it is visible in the process list while the command runs. The comment at line 141 gives alias support as the reason for the shell, but a non-interactive shell does not expand aliases, so the shell layer adds exposure and quoting risk for no gain. The newer helper in the same file runs the argument list directly.
- Fix: Run the argument list without a shell, as the bounded helper does, and pass the key through the child's environment where the client allows it.
- Orchestrator check: src/superclaude/cli/install_mcp.py:1238 puts the key in the argument list and 142-148 joins it into a shell string run with shell=True, so the key shows in the process list for the life of the command. Low: the exposure is local and short, shlex.quote makes the quoting safe, and the key would still be an argument of the claude command without the shell, so removing the shell only removes one extra process.

### cli L61. Retire step treats any binary of the old name as installed by this tool
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_retired_mcp.py:175` (correctness)
- Evidence:
```python
return "remove", "IronClaude shape"
```
- Why: A registration whose command is any absolute path ending in the retired binary name, with no arguments or environment, is classed as this tool's and removed. A user who registered their own copy by hand has the same shape, while the module text says a shape another writer could produce is kept.
- Fix: Limit the remove class to the exact paths this installer wrote, or require the receipt as proof.
- Orchestrator check: src/superclaude/cli/install_retired_mcp.py:154-175 returns 'remove' for any absolute command whose file name is the retired binary, with no arguments or environment and not under a .local/bin folder; no receipt is consulted, and a hand-made registration with an absolute path has the same shape, against the module text at lines 4-7. Low: only the registration is removed, the binary stays, and re-adding is one command.

### cli L62. Stale skill removal deletes a folder with no proof the installer created it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_skills.py:97` (data-integrity)
- Evidence:
```python
shutil.rmtree(stale)
```
- Why: An installed skill folder that matches a command name is removed whether or not --force was given and without the content proof the retire steps use. The decision at line 57 compares the hyphen form of the name with activation targets as written, while doctor.py normalizes a colon to a hyphen first, so a command that activates its skill in colon form would get its own skill folder deleted. rmtree also raises when the entry is a link.
- Fix: Normalize the activation targets the way doctor.py does and require the same ownership proof as the retire step before deleting.
- Orchestrator check: src/superclaude/cli/install_skills.py:93-97 removes the installed folder with no --force test and no content proof, and line 57 compares the hyphen name with targets as written while doctor.py:360 converts a colon first. The colon case is latent only: the one bare sc- skill with a matching command today (recommend.md:60) activates it in hyphen form, so nothing is wrongly deleted now.

### cli L63. Skill topic probe can raise outside its try block
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_user_setup.py:312` (error-handling)
- Evidence:
```python
if probe.returncode == 0 and any(t.get("name") == "orca-cli" for t in topics):
```
- Why: The parsed topic list is used after the try block that guards the parse. An entry that is not a mapping (a string, for example) raises AttributeError here and aborts the setup step.
- Fix: Test isinstance(t, dict) in the generator or move the line inside the try.
- Orchestrator check: src/superclaude/cli/install_user_setup.py:309-311 guards the parse, but line 312 calls t.get on each topic outside the try, so a topics list holding a non-mapping raises AttributeError (or TypeError for a non-iterable). It needs a program named like the Orca CLI that prints such JSON, so it is a narrow edge.

### cli L64. Browser setup runs an unpinned package from the registry
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_user_setup.py:575` (security)
- Evidence:
```python
[npx, "-y", "playwright", "install", "chromium", "--no-shell"],
```
- Why: The install fetches and runs whatever version of the package is current, with automatic yes, while the plugins installed in the same step are pinned. The code that runs during install is therefore not fixed by this repository.
- Fix: Pin the package version in the command.
- Orchestrator check: src/superclaude/cli/install_user_setup.py:575 runs npx -y playwright with no version, while the module text at lines 18-19 says each plugin entry pins a commit. Kept low: it is the widely used official package and the same file set already runs other unpinned npx commands (install_mcp.py:47-61).

### cli L65. claim-status reports the launch account from the policy before the signed-in account was added
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_pipeline/claim_status.py:202` (correctness)
- Evidence:
```python
launch_account_known=bool(inputs.policy.launch_ids),
```
- Why: Line 158 builds policy with the signed-in account added, and the approval is judged with that policy, but the printed launch_account line reads inputs.policy, the one from before. stage-status prints the same field from the updated policy. For a config with no approvers file and no owner_account_id, claim-status prints 'launch_account: unknown' and stage-status prints 'known' for the same issue.
- Fix: Use the local policy variable here, as stage-status does, or document why the two verbs differ.
- Orchestrator check: claim_status.py:158 builds policy with the signed-in account but line 202 reads inputs.policy.launch_ids, which cli.py:966-970 fills from owner_account_id only; stage-status at cli.py:786 and 834 reads the updated policy. predicates.py:251-262 adds the account only when there is no local approvers file, which is exactly the case named in the finding.

