**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 2 of 17. The auggie pass did not run.**

### cli M2. A deeply nested ledger line raises RecursionError out of validate_line and breaks every read and append of that source
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decision_record.py:382` (correctness)
- Evidence:
```python
event = json.loads(text)
except ValueError:
```
- Why: json.loads raises RecursionError (not a ValueError) for a line with very deep nesting, and such a line fits easily under the per-line byte cap. validate_line is called for every line by read_source, and the append path parses the same way, so one such line in a source makes every read of that ledger (outstanding, answer, decided, mirror copy) end in an unhandled exception instead of a not_json problem that repair can acknowledge. The same package already catches RecursionError for this reason in decision_store.py lines 801 and 820, observe/parse.py line 494 and observe/sweepfile.py line 345.
- Fix: Catch (ValueError, RecursionError) here and at decision_store.py line 218, and report the line as not_json.
- Orchestrator check: src/superclaude/cli/asks/decision_record.py:381-384 catches only ValueError around json.loads, and the per-line cap is 262144 bytes (line 29), so a deeply nested line raises RecursionError out of validate_line; read_source (decision_store.py:504) and the append scan (decision_store.py:216-219) have the same gap while decision_store.py:801 and 820 do catch it. Overstated in one point: the commands catch Exception at the top (decision_commands.py:1242, decide_commands.py:228) and print reason 'exception' with exit 3, so it is not an unhandled traceback, but the line is never reported as not_json and repair cannot read the file either.

### cli M3. A reused worktree name with no ledger yet reads as missing_source because a retired worktree's mirror has the same name
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decision_store.py:705` (correctness)
- Evidence:
```python
and coordinator.mirrors_of(source.name)
```
- Why: read_registered treats any mirror named after the worktree as proof that the live source was deleted. _mirror_path (line 869) knows that a worktree name can be reused after an earlier worktree was retired, and the retired mirror is kept as history, so a new worktree of that name that has not written its first ask yet gets a file-level missing_source. _damage in decision_commands.py then stops asks answer and asks decided with exit 3 for every ask of the project until that worktree writes a ledger line. In the same case decision_commands.py line 214 marks the retired mirror as taken (live is None), so its history is not read either.
- Fix: Tell a deleted source from a never-created one with the creation marker that already exists for Coordinator.jsonl (created_marker), or treat the mirror as a retired source when the live file was never created.
- Orchestrator check: decision_store.py:700-709 returns a file-level missing_source whenever the live file is absent and mirrors_of(name) (lines 587-597, matches <name>.jsonl and <name>.<8 hex>.jsonl) finds any file; retire_copy (lines 1352-1402) keeps the mirror, so a new worktree with a reused name and no ledger yet hits it. decision_fold.py:389 carries the problem and decision_commands.py:949-950 stops with exit 3 missing_source; decision_commands.py:214 also marks every such mirror as taken when the live first line is None, so the retired history is skipped.

### cli M4. An exception from the batch function skips both the retry and the FAILED checkpoint
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/batch_retry.py:110` (error-handling)
- Evidence:
```python
result = execute_fn(batch_id)
```
- Why: Retries happen only when execute_fn returns success=False. If it raises (the usual way a batch fails), the exception leaves execute_batch and execute_all at once: no retry, no FAILED status written to progress.json, and the remaining batches never run. The module promises graceful batch failure handling.
- Fix: Catch Exception around the call and convert it to a failed BatchResult carrying the error text.
- Orchestrator check: src/superclaude/cli/audit/batch_retry.py:108-124 has no try around execute_fn(batch_id) at line 110, and execute_all (154-156) has none either, so a raised exception skips the retry, the FAILED checkpoint write at 127-134 and all later batches. 'The usual way a batch fails' is the reviewer's opinion, not something the code shows.

### cli M5. Every recorded usage inside the degrade band switches off one more capability
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/budget.py:197` (correctness)
- Evidence:
```python
self._degradation_handler.activate_next(self.utilization)
```
- Why: Once use is between 90 and 100 percent, each call to record activates the next level, even a call that adds zero tokens. Five small records at 91 percent reach 'minimum viable report' with nine percent of the budget unused. The docstring says levels activate as budget pressure increases, not once per call.
- Fix: Tie each level to a utilisation step (for example 90, 92, 94, 96, 98) and activate only when the step is crossed.
- Orchestrator check: src/superclaude/cli/audit/budget.py:194-197 calls activate_next on every record() whose total sits in the degrade band, and activate_next (302-324) always advances one level; five records between 90 and 100 percent, even of zero tokens, reach the minimum viable report level.

### cli M6. Test and config files with no references are classified DELETE, and the INVESTIGATE branch is unreachable
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/classification.py:139` (correctness)
- Evidence:
```python
elif not has_references:
```
- Why: The docstring says is_test_or_config biases toward KEEP, but the no-references branch comes first, so a conftest.py or pyproject.toml that nothing imports gets DELETE at 0.90 confidence. Because the branches test `not has_references` and then `has_references`, the final else (INVESTIGATE) can never run.
- Fix: Check is_test_or_config before the no-references branch and drop the dead else.
- Orchestrator check: src/superclaude/cli/audit/classification.py:139-142 returns DELETE at 0.90 for any file without references before the is_test_or_config test at line 143, against the docstring at line 124 (bias toward KEEP). The else at 151-154 follows 'not has_references' and 'has_references' and cannot run.

### cli M7. Highest-confidence-wins always picks DELETE over a KEEP that has references
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/consolidation.py:147` (correctness)
- Evidence:
```python
winner = max(group, key=lambda pf: pf.result.confidence)
```
- Why: classify_finding gives DELETE a fixed 0.90 and KEEP-with-references a fixed 0.85 (classification.py lines 142 and 150). When one phase found references and another did not, the phase that found nothing always wins, so the file is marked for deletion although positive evidence of use exists.
- Fix: On a KEEP versus DELETE conflict prefer KEEP or downgrade to INVESTIGATE; do not compare the fixed constants.
- Orchestrator check: src/superclaude/cli/audit/consolidation.py:147 picks the highest confidence, and classification.py:142 and 150 fix DELETE at 0.90 and plain KEEP at 0.85, so DELETE wins that conflict. 'Always' is too strong: a test or config KEEP is 0.95 (classification.py:146) and beats DELETE, and results built elsewhere carry other confidences.

### cli M8. Credential scanner prints a real secret unredacted when the same line looks like a placeholder
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/credential_scanner.py:119` (security)
- Evidence:
```python
if pat.search(line):
```
- Why: _is_placeholder ignores match_text and tests the whole line, so a line that holds a real key plus the text 'changeme', 'xxx', 'os.getenv(' or similar anywhere is filed under placeholders. to_dict then returns the raw line for placeholder entries (lines 82-86), so the secret value goes into the report in clear text and is not counted as a real secret. This breaks the module's stated purpose of safe redaction.
- Fix: Test the placeholder patterns against match_text only, and always redact match_text in to_dict.
- Orchestrator check: audit/credential_scanner.py:116-121 tests the whole line and never uses match_text, scan_content files such a hit under placeholders_excluded (148-150), and to_dict returns the raw line for placeholder entries (82-86), so a real key on a line that also holds changeme, xxx or os.getenv( is printed in clear and not counted. Lowered from high because a search of src finds no caller of this module outside tests/audit.

### cli M9. Redacted line hides only its own match, so other secrets on the same line stay visible
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/credential_scanner.py:138` (security)
- Evidence:
```python
match = pattern.search(line)
```
- Why: Each pattern reports only its first match per line, and each detection's redacted_line replaces only that one match. A line with a password and a token yields two entries, each showing the other secret, and a second secret of the same kind on the line is neither reported nor removed by redact_output.
- Fix: Collect all matches of all patterns per line with finditer and redact every one before the line is stored.
- Orchestrator check: credential_scanner.py:137-138 takes one pattern.search hit per pattern per line and to_dict (82-84) replaces only that detection's match_text, so two entries from one line each show the other's value; a second match of the same pattern is never recorded and redact_output (157-163) only replaces recorded match_text. No caller outside tests.

### cli M10. Dependency graph build rescans the whole edge list inside a files-by-files loop
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/dependency_graph.py:245` (performance)
- Evidence:
```python
already_tier_a = any(
```
- Why: For every source file the code loops over every other file and, on each hit, scans all edges built so far; the Tier C block at lines 269-274 does the same. With a few thousand files this is millions of pair checks times a growing edge list. The Tier B test is also a plain substring of the file stem, so stems like 'index' or '__init__' match almost every file and inflate the edge list further.
- Fix: Keep a set of (source, target) pairs per tier for the duplicate check and match stems on word boundaries.
- Orchestrator check: src/superclaude/cli/audit/dependency_graph.py:237-250 and 264-274 loop every file against every file and scan graph.edges on each hit; _find_grep_references (line 166) is a plain 'stem in content' test, so a stem such as __init__ or index matches most sources and adds false Tier B edges, which dead_code.py:177 counts as references.

### cli M11. Files loaded by dynamic import are never protected, only the files that contain the import call
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/dynamic_imports.py:136` (correctness)
- Evidence:
```python
is_dynamic = classification.file_path in dynamic_report.dynamically_loaded_files
```
- Why: dynamically_loaded_files is declared at line 68 and never filled, as the comment at lines 173-175 admits. The module docstring and report_limitations.py present 'KEEP:monitor for dynamically imported files, never DELETE' as an active safeguard, yet a plugin module loaded through importlib still receives DELETE.
- Fix: Resolve literal and glob targets into dynamically_loaded_files, or change the stated policy to say only loaders are protected.
- Orchestrator check: A grep of src/superclaude shows dynamically_loaded_files only declared (dynamic_imports.py:68), serialised (74) and read (136), never filled; the comment at 173-175 says targets are not resolved. Only files that contain a dynamic import call are protected, while the module docstring (11-12) and report_limitations.py:61-62 describe protection for the loaded files.

### cli M12. Env drift only recognises sources named exactly .env and .env.example
- Severity: **medium** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/env_matrix.py:45` (correctness)
- Evidence:
```python
in_env = self.present_in.get(".env", False)
```
- Why: build_matrix uses the caller's file name as the source key, so 'config/.env' or '.env.production' never count. Every key used in code is then reported as missing_from_env and missing_from_example although the header lists .env.production as a covered source.
- Fix: Normalise sources to their base name and treat any '.env*' file other than the example as an env source.
- Orchestrator check: src/superclaude/cli/audit/env_matrix.py:45-46 reads only the keys '.env' and '.env.example', and build_matrix (159-162) stores whatever file name the caller gives, so 'config/.env' or '.env.production' never count and code keys are reported as missing from both. The header at lines 3-4 names .env.production as a source.

### cli M13. Evidence that says 'no references' is counted as having references
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/escalation.py:190` (correctness)
- Evidence:
```python
has_refs = any("ref" in e.lower() or "import" in e.lower() for e in new_evidence)
```
- Why: The test is a substring search for 'ref', so 'zero references found' or 'no ref' sets has_refs to True and escalation turns a DELETE into KEEP. detect_signals (lines 103-109) for the same reason reports conflicting evidence for a single 'no references' line. tiered_keep._count_references and filetype_rules._check_rule count the same strings as supporting evidence.
- Fix: Pass reference counts as structured data, or at least exclude negated phrases before counting.
- Orchestrator check: src/superclaude/cli/audit/escalation.py:190 and 103-109 test for the substring 'ref', so 'zero references found' sets both the keep and the delete indicator, fires the conflicting-evidence signal, and re-classifies with has_references=True (KEEP). tiered_keep.py:59-63 and filetype_rules.py:265-269 use the same substring test. The error direction is toward keeping a file, not deleting one.

### cli M14. Gitignore check reimplements ignore matching and gets negation, anchors and nested files wrong
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/gitignore_checker.py:90` (correctness)
- Evidence:
```python
if fnmatch.fnmatch(filename, clean):
```
- Why: Patterns starting with '!' are not treated as re-includes, so files deliberately kept (this repository's .claude/settings.json is such a case) are reported as inconsistent. Patterns starting with '/' never match, nested .gitignore files are not read, and a git failure returns an empty list that reads as 'no inconsistencies'.
- Fix: Ask git directly: `git ls-files -ci --exclude-standard` lists tracked files that match ignore rules.
- Orchestrator check: src/superclaude/cli/audit/gitignore_checker.py:81-111 has no handling for a leading '!' or '/', only the root .gitignore is parsed (line 132), and get_tracked_files returns [] on git failure (74-78). This repository's .gitignore has '.claude/*' at line 136 and '!.claude/settings.json' at line 137, so the tracked settings file matches the first pattern and is reported.

### cli M15. Docstring says entries expire on load, but loading never expires anything
- Severity: **medium** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/known_issues.py:12` (docs)
- Evidence:
```python
- Expires entries exceeding TTL on registry load
```
- Why: load_registry (lines 259-268) only parses the file. Expiry and eviction happen only if a caller invokes apply_lifecycle, so stale suppressions keep hiding findings unless every caller remembers to do so.
- Fix: Call apply_lifecycle inside load_registry or correct the docstring.
- Orchestrator check: src/superclaude/cli/audit/known_issues.py:12 says entries expire on registry load, but load_registry (259-268) only parses the file; expiry lives in apply_lifecycle (232-240), and a grep of src/superclaude finds no call to it.

### cli M16. Known-issues registry is saved with a plain overwrite
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/known_issues.py:275` (data-integrity)
- Evidence:
```python
p.write_text(
```
- Why: The registry is persistent state carried between runs. A crash or a second writer during write_text leaves a truncated file, and load_registry then raises a JSON error with no fallback. checkpoint.py in the same package already writes through a temp file and rename.
- Fix: Write to a temp file in the same folder and os.replace it, as CheckpointWriter does.
- Orchestrator check: src/superclaude/cli/audit/known_issues.py:275-278 writes with Path.write_text directly, and load_registry (264-268) calls json.loads with no error handling, while checkpoint.py:74-82 uses a temp file and os.replace. No caller of save_registry or load_registry exists under src/superclaude, so the exposure today is through tests or outside callers only.

### cli M17. Domain rules match substrings anywhere in the path, and the suffix branch can never run
- Severity: **medium** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/profiler.py:234` (correctness)
- Evidence:
```python
if pat_lower in lower:
```
- Why: 'test_' matches 'latest_news.py', 'README' matches 'readme_parser.py', 'ui/' matches 'gui/' and 'api/' matches 'rapi/', so files land in the wrong domain. The endswith test two lines below is dead because any suffix match is already a substring match.
- Fix: Match directory patterns on path components and file patterns on the base name; delete the dead branch.
- Orchestrator check: src/superclaude/cli/audit/profiler.py:234 tests 'pattern in path' for patterns such as 'test_' (line 27), 'README' (41), 'ui/' (84) and 'api/' (106), so the reviewer's four examples do match. The endswith test at 237 can never be reached with a true result because a suffix is also a substring. dry_run.py:66 uses this profiling.

### cli M18. Reachability graph names methods without their class
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/reachability.py:301` (correctness)
- Evidence:
```python
fqn = f"{self.module_name}.{node.name}"
```
- Why: A method run on class A and a method run on class B in one module both become 'module.run' and their call edges are merged, so a target can look reachable through the wrong class. A manifest target written as 'pkg.mod.Class.method' can never match a node, because _is_target_match needs one string to end with the other. Calls made at module level or in a class body are dropped as well.
- Fix: Keep a class stack in the visitor and include the class name in the node id; resolve self.x against the current class.
- Orchestrator check: audit/reachability.py:301 names every function module.name and the visitor has no class handling, so same-named methods of two classes share one node; self.x resolves to module.x (reachability.py:564-565) and calls outside a function are dropped (315-317). Narrowed: a target pkg.mod.Class.method can still be matched by a call written Class.method(), which stays unresolved as 'Class.method' or resolves through an import and then passes _is_target_match (reachability.py:653); it never matches a self.method() call.

### cli M19. Suffix match lets any unresolved call with the same bare name count as reaching the target
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/reachability.py:653` (correctness)
- Evidence:
```python
return candidate.endswith(target) or target.endswith(candidate)
```
- Why: Unresolved callees stay as bare names (line 573). For target 'pkg.io.open', a call to the builtin open() anywhere on the path gives candidate 'open', and 'pkg.io.open'.endswith('open') is True, so the gate reports the target reachable. The comparison is also not aligned on dots, so 'run.func' matches 'pkg.subrun.func'.
- Fix: Accept a suffix match only on a dot boundary and only when the candidate has at least one module component.
- Orchestrator check: reachability.py:647-653 compares the last dotted parts and then accepts target.endswith(candidate) with no dot-boundary check, and unresolved callees stay bare (reachability.py:573), so a call to builtin open() matches target pkg.io.open and 'run.func' matches 'pkg.subrun.func'.

### cli M20. Analysis cache keyed only by content returns another file's result for identical content
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/tool_orchestrator.py:196` (correctness)
- Evidence:
```python
cached = self._cache.get(content_hash)
```
- Why: Two files with the same bytes (empty __init__.py files, copied modules) share one cache entry, so analyze_file for the second path returns a FileAnalysis whose file_path is the first path. Callers that index results by analysis.file_path lose or mislabel the second file.
- Fix: Key the cache on (file_path, content_hash), or return dataclasses.replace(cached, file_path=file_path).
- Orchestrator check: src/superclaude/cli/audit/tool_orchestrator.py:194-206 looks up and stores by content hash only, so a second path with identical content gets the first path's FileAnalysis (file_path and plugin output included). The only in-package caller, profile_generator.py:281, keys by its own loop path, so the loss the finding describes needs a caller that keys by analysis.file_path.

### cli M21. Consistency validation re-derives its input from the original answer, so it measures nothing
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/validation.py:120` (tests)
- Evidence:
```python
has_refs = original.action not in (V2Action.DELETE, V2Action.ARCHIVE)
```
- Why: The 're-classification' is given has_references computed from the action it is supposed to check. KEEP and DELETE always agree, and ARCHIVE, INVESTIGATE, MODIFY, REORGANIZE and FLAG always disagree, so the reported rate is just the action mix. spot_check.py does the same by default (line 117) while its docstring claims fresh, independent evidence gathering.
- Fix: Require a reclassify function that gathers evidence again; remove the circular default.
- Orchestrator check: src/superclaude/cli/audit/validation.py:120-124 derives has_references from the original action and passes only that to classify_fn, so with classify_finding KEEP and DELETE reproduce themselves and every other action cannot. spot_check.py:116-121 does the same when no reclassify_fn is given, against its docstring at line 7 (fresh evidence); a caller that supplies reclassify_fn avoids it there.

### cli M22. Relative import level is dropped, so relative imports resolve as top-level modules or not at all
- Severity: **medium** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/wiring_analyzer.py:103` (correctness)
- Evidence:
```python
module = node.module or ""
```
- Why: `from .foo import bar` is emitted as 'from foo import bar', and dependency_graph._resolve_import_target then looks for foo.py at the repository root. Packages that use relative imports get no Tier A edges, or an edge to an unrelated top-level file with the same name.
- Fix: Keep node.level in the emitted string and resolve it against the source file's folder.
- Orchestrator check: src/superclaude/cli/audit/wiring_analyzer.py:103-105 uses node.module and ignores node.level, so 'from .foo import bar' becomes 'from foo import bar'; dependency_graph.py:128-139 then tries foo.py, foo/__init__.py and the src/ forms from the repository root only. Relative imports get no Tier A edge or one to a same-named top-level file.

### cli M23. Unwired-callable check misses 'Callable[...] | None' and keyword-only parameters
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/wiring_gate.py:253` (correctness)
- Evidence:
```python
isinstance(left, ast.Name)
```
- Why: The Optional[...] branch accepts a subscripted Callable, but the union branch requires a bare name, so `hook: Callable[[int], str] | None = None` is not detected. The loop at line 210 reads only args.args, so parameters after `*` are skipped, and typing.Optional[Callable[...]] is missed in the attribute branch. These are the most common modern spellings, so the check silently passes them.
- Fix: Normalise the annotation with one helper that strips a subscript before comparing the name, and iterate args.args plus args.kwonlyargs with kw_defaults.
- Orchestrator check: wiring_gate.py:250-265 accepts the union form only when one side is a bare Name Callable, so a subscripted Callable[...] | None is missed; wiring_gate.py:243-247 accepts typing.Optional only with a bare Callable slice; wiring_gate.py:210 iterates args.args only, so keyword-only parameters are never looked at. The effect is missed detections, not false alarms.

### cli M24. Orphan-module check uses substring matching, so short module names are never orphans
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/wiring_gate.py:480` (correctness)
- Evidence:
```python
if module_dotpath in imp or module_stem in imp:
```
- Why: A provider file named run.py, base.py or io.py counts as imported whenever any import string anywhere contains those letters (for example 'superclaude.cli.runner'). The reference check at line 491 has the same fault. The result is missed orphans, which is the failure this gate exists to catch.
- Fix: Compare dotted path components: the import, split on '.', must end with the module's own path parts.
- Orchestrator check: wiring_gate.py:480 uses `module_dotpath in imp or module_stem in imp` on strings and wiring_gate.py:491 does the same for references, so a provider file with a short stem such as run or io counts as imported whenever any outside import string contains those letters.

### cli M25. Registry check flags every handler imported with 'from x import name' as unresolvable
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/wiring_gate.py:551` (correctness)
- Evidence:
```python
if name in all_imports:
```
- Why: _extract_imports stores the module and 'module.name' (lines 392-395) but never the bare imported name or its alias. A registry such as HANDLERS = {'a': run_a} with `from .steps import run_a` therefore produces a critical unwired_registry finding, which blocks in soft and full mode. Builtins used as values (str, int, print) are flagged the same way.
- Fix: Also record alias.asname or alias.name for each import, and treat builtins as resolvable.
- Orchestrator check: audit/wiring_gate.py:391-395 records node.module and 'module.name' only, and wiring_gate.py:551 tests the bare name against that set, so `from .steps import run_a` followed by a registry value run_a fails _resolve_name_in_scope and produces a critical finding at wiring_gate.py:613-633; builtins fail the same way. Critical findings block in soft and full mode (wiring_gate.py:131-134). No caller of the module outside tests.

### cli M26. The zero-files failure never reaches the written report, which then passes every check
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/wiring_gate.py:798` (correctness)
- Evidence:
```python
"analysis_complete": True,
```
- Why: run_wiring_analysis returns a report with failure_reason set when no file was analysed (line 714) and its docstring calls this a FAIL. emit_report hardcodes analysis_complete to True and never writes failure_reason, and nothing else reads that field, so the emitted report has zero findings and check_wiring_report returns passed. The guard against a silent pass ends in a silent pass.
- Fix: Emit analysis_complete as `not report.failure_reason` and add the reason to the report body.
- Orchestrator check: run_wiring_analysis sets failure_reason at wiring_gate.py:708-715, but emit_report writes analysis_complete: True unconditionally (wiring_gate.py:798) and no line in src reads WiringReport.failure_reason; with zero findings every WIRING_GATE check (wiring_gate.py:961-1011) passes.

### cli M27. Events in the same second are ordered by type name, which misfiles human wait as other idle time
- Severity: **medium** (reviewer grade medium; claude-only, verifier uncertain)
- File: `src/superclaude/cli/estimate/active_time.py:75` (correctness)
- Evidence:
```python
return sorted(e for e in events if start <= e[0] <= end)
```
- Why: Events are tuples of (whole second, session, type), so two events of one session in the same second sort by the type word: `assistant` always comes before `user`. When a tool result (type user) and the assistant's closing message fall in the same second and the human then waits ten minutes, the pair that measure() sees is user then user, and the excess goes to other_idle instead of human_wait (lines 110 to 113). The same sort raises TypeError if two same-second events have a session ID or type of None and a string.
- Fix: Keep the original sub-second time (or the line order) as a tie-breaker in the event tuple and floor to seconds only when computing gaps.
- Orchestrator check: The mechanism is real: active_time.py:71-75 sorts tuples of (second, session, type), so in one second 'assistant' always sorts before 'user', and lines 110-113 then file a user-user pair under other_idle. Whether a tool result and the assistant's next message ever share one floored second in real transcripts (written by Claude Code, read at transcripts.py:75-93), or whether a None session id meets a string one in the same second, cannot be established from the repository; no test fixture shows it.

### cli M28. ClaudeProcessAdapter.spawn changes the process-wide working directory although workers run in parallel
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/claude_process.py:365` (concurrency)
- Evidence:
```python
os.chdir(str(self._cwd))
```
- Why: The docstring says the orchestrator serializes spawn calls, but RunOrchestrator runs up to 15 workers concurrently with no spawn lock, so two spawns can interleave and a child can start in another eval's HOME. While the directory is switched, other threads also resolve relative paths (the default '.dev/eval-runs' allowlist entry, Path.cwd for run directories) against the wrong directory. The stated reason for chdir is also stale: ClaudeProcess now accepts a cwd argument and passes it to Popen.
- Fix: Drop the chdir and pass cwd=self._cwd to ClaudeProcess; correct the docstring.
- Orchestrator check: claude_process.py:363-376 changes the process-wide working directory around start(), the docstring at 348-351 claims the orchestrator serializes spawns, and orchestrator.py:227-251 runs up to 15 workers with no such lock; pipeline/process.py:103 and 215-216 already accept cwd and pass it to Popen. Latent: no production code constructs ClaudeProcessAdapter.

### cli M29. A corrupt settings.json fails the coverage gate with an empty list and, in doctor, after printing 'passed'
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/commands.py:629` (error-handling)
- Evidence:
```python
if not result.matchers:
```
- Why: When settings.json cannot be parsed, coverage_gate returns a result with parse_error set and no matchers. The doctor summary then prints 'coverage gate: no in-scope matchers (passed)' and the command exits 2 with the header 'uncovered matcher patterns:' followed by nothing; eval run prints the same empty roster. The parse error text is never shown outside the --json payload, so the operator cannot tell why the run was refused.
- Fix: Check result.parse_error first in both formatters and print it as the failure reason.
- Orchestrator check: coverage.py:308-311 returns a result with parse_error and no matchers and 163-164 makes passed False; commands.py:629-630 then prints 'no in-scope matchers (passed)' and 647-650 prints the failure header with an empty roster before exit 2 (922-927, 1839-1841). parse_error is shown only inside the --json payload (coverage.py:178).

### cli M30. --timeout-mult has no effect and suite default timeouts are never applied
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/commands.py:1467` (api-contract)
- Evidence:
```python
default_timeout = float(spec_timeout) * float(timeout_mult)
```
- Why: The multiplied value is passed as the runner's fallback timeout, but EvalRunner._resolve_timeout returns spec.timeout_sec first whenever it is set, and the fallback is only computed when spec.timeout_sec is set. So the flag changes nothing in either case. When a spec has no timeout_sec the fallback is None and the eval is unbounded, because defaults.per_eval_timeout_sec from the manifest is never read by any Python code.
- Fix: Pass the scaled value as the effective timeout (for example via a copy of the spec or a runner override) and fall back to the suite's defaults.per_eval_timeout_sec when the spec has none.
- Orchestrator check: commands.py:1464-1467 computes the multiplied value only when spec.timeout_sec is set, and runner.py:1019-1021 returns spec.timeout_sec first in exactly that case, so --timeout-mult never changes the budget. With no spec timeout the fallback is None (runner.py:1024, unbounded) and per_eval_timeout_sec appears in no Python file under src/superclaude.

### cli M31. --no-mcp and the manifest's requires, required_binaries and optional_capabilities have no effect in eval run
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/commands.py:1855` (api-contract)
- Evidence:
```python
del _gates  # construction is the wiring; instance unused at M2.
```
- Why: The capability gate object is built and deleted, and SuiteLoader is constructed with the permissive resolver that approves everything, so no eval is ever skipped or blocked for a missing capability and --no-mcp changes nothing. The flag help says it marks MCP capabilities as skipped, and the manifests declare hard binaries and soft capabilities that operators will assume are enforced.
- Fix: Wire a resolver backed by CapabilityGates into SuiteLoader for eval run (turning unmet soft capabilities into SKIPPED outcomes), or state in the help text that the flag is not yet effective.
- Orchestrator check: commands.py:1849-1855 builds CapabilityGates from the flags and deletes it at once, and 1774 constructs SuiteLoader with its default resolver, which approves everything (loader.py:414-428, 486-488). So --no-mcp (help at 1593) and the manifest capability fields change nothing in eval run.

### cli M32. Scratch-root policy text and --output-dir help describe behaviour the code does not have
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/config.py:48` (api-contract)
- Evidence:
```python
"    3. --output-dir <path>    -- extends the allowlist for the current\n"
```
- Why: This policy text is printed to the operator on every scratch-root rejection, and it says --output-dir extends the allowlist. In fact eval run and eval doctor validate --output-dir against the base allowlist only, and the docstring of resolve_scratch_root forbids passing it as an extension, so 'eval run --output-dir /home/me/out' is rejected with a message that says it should have been accepted. The --output-dir help also says summaries land in that directory and default to .dev/eval-runs/<run-id>/, while the code writes to <output-dir>/.dev/eval-runs/<date>/<run-id>/, and the artifact_layout docstring says an explicit --output-dir bypasses the layout module, which is no longer true.
- Fix: Remove item 3 from SCRATCH_ROOT_POLICY (or implement it deliberately), and correct the --output-dir help and the artifact_layout module docstring to the real layout.
- Orchestrator check: config.py:48-50 tells operators --output-dir extends the allowlist, yet commands.py:1737-1740 and 856 validate it as a candidate against the base allowlist only and config.py:201-205 forbids passing it as an extension. The help at commands.py:1607-1609 gives a default of .dev/eval-runs/<run-id>/ while 1741-1743 writes <output-dir>/.dev/eval-runs/<date>/<run-id>/, and artifact_layout.py:43-44 still says an explicit --output-dir bypasses the layout module.

### cli M33. Allowlist roots are resolved through symlinks, so a symlinked /tmp/eval-runs or .dev/eval-runs redirects all harness writes
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/config.py:162` (security)
- Evidence:
```python
return Path(prefix).expanduser().resolve(strict=False)
```
- Why: Both the candidate path and the allowlist entry are resolved, so if the allowlist root itself is a symlink the check compares target against target and passes. /tmp/eval-runs is a fixed name in a world-writable directory that another local user can pre-create as a symlink (or as a directory they own), and .dev/eval-runs is resolved against the current directory, so a checked-out repository can ship it as a symlink. In both cases run directories, per-eval HOMEs, hook scripts and settings.json are created with the operator's rights in a location the attacker chose; the hook adapter only refuses the real ~/.claude.
- Fix: Refuse allowlist roots that are symlinks or not owned by the current user (check with lstat before use), create /tmp roots with mode 0700, and anchor the repo-relative root to the repository root rather than the current directory.
- Orchestrator check: config.py:162 and 239 resolve both the allowlist root and the candidate through symlinks, so a symlinked /tmp/eval-runs or .dev/eval-runs (roots at 68-69, relative one anchored to the current directory) passes the check at 245 and writes land at the link target; hook_adapter.py:148-155 only refuses the real ~/.claude. Lowered from high: it needs a hostile local user or a hostile checkout and the files written are harness-generated, not attacker content.

### cli M34. Disk budget poller thread can die silently when a per-eval HOME is deleted during its directory walk
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/disk_budget.py:435` (correctness)
- Evidence:
```python
for entry in root.rglob("*"):
```
- Why: Only the stat of each entry is inside the try block; the rglob iteration is not. On Python 3.10 and 3.11 (the project allows 3.10 and later) pathlib's recursive walk catches only PermissionError, so a directory removed between listing and descent raises FileNotFoundError out of the generator. Passing evals delete their HOME by default while the poller walks the same tree, so the exception ends the daemon thread and the budget is no longer enforced for the rest of the run, with no flag set.
- Fix: Wrap the whole walk in try/except OSError (retry on the next tick), or use os.walk with an onerror handler.
- Orchestrator check: disk_budget.py:435 iterates rglob outside the try block at 438-446, and the project's Python 3.11.15 pathlib (_iterate_directories, pathlib.py:383-400) catches only PermissionError around scandir, so a directory deleted mid-walk raises FileNotFoundError out of the loop; _poll_loop (412-416) has no handler, so the thread ends without setting the breach flag. Small correction: the thread prints a traceback to stderr, so it is not fully silent.

### cli M35. Expect.file passes when the file is missing and exists was not specified
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/expect.py:229` (correctness)
- Evidence:
```python
if not file_exists:
```
- Why: A row such as {file: {path: out.md, contains: 'done'}} returns PASS with the message 'file absent (per exists=False)' when out.md was never created, because the early return does not check whether contains, regex or equals were requested. The docstring says that with no options the primitive asserts the file is readable, which is the opposite of what happens. An eval whose product is missing would be scored as passing.
- Fix: Return the PASS-on-absent result only when exists is explicitly False; otherwise fail with 'file not found'.
- Orchestrator check: expect.py:214 only fails on existence when exists is given, and 229-236 returns PASS with the text 'file absent (per exists=False)' for a missing file even when contains, regex or equals were requested; the docstring at 200-202 says the opposite. No production code calls Expect.from_mapping yet, so the fault is not reachable from eval run today.

### cli M36. Expect.from_mapping silently discards a non-mapping value and asserts the default instead
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/expect.py:797` (correctness)
- Evidence:
```python
kwargs: Mapping[str, Any] = value if isinstance(value, Mapping) else {}
```
- Why: A manifest row written as 'exit_code: 1' becomes Expect.exit_code() which asserts exit code 0, and 'stdout: "ready"' becomes a predicate with no conditions that always passes. The suite schema only requires each expects item to be an object, so nothing rejects these shapes at load time. The author gets a different assertion from the one written, with no error.
- Fix: Raise ValueError when the value is neither a mapping nor None, and tighten suite.schema.json so each expects row must be a single-key object whose value is an object.
- Orchestrator check: expect.py:797 replaces any non-mapping value with an empty dict, so exit_code: 1 becomes the default equals=0 check (expect.py:599) and stdout: ready becomes a predicate with no conditions that always passes (expect.py:863); suite.schema.json:143-146 only requires each expects item to be an object. Not reachable from eval run today because nothing calls from_mapping.

### cli M37. Loader accepts duplicate eval ids, including a static id that collides with an expanded one
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/loader.py:546` (correctness)
- Evidence:
```python
for entry in raw_evals:
```
- Why: Nothing in the schema, the loader or the orchestrator checks that ids are unique. Two entries named E1, or an E2 with one parameterize row next to a static E2.1, load without error and then share the same per-eval directory, the same session id and the same log file name, while --eval E1 selects both and reports and JUnit show two rows with one name.
- Fix: After expansion, raise a SchemaError listing any id that appears more than once.
- Orchestrator check: loader.py:533-558 validates each id against the pattern and expands rows (606) but never checks uniqueness, and suite.schema.json:53-57 has no uniqueness rule; no duplicate check exists anywhere under cli/eval. Duplicates then share the per-eval directory (commands.py:1450) and the session id (orchestrator.py:107).

### cli M38. Disk budget breach cannot stop queued evals because every spec is submitted to the pool before the first poll
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/orchestrator.py:250` (correctness)
- Evidence:
```python
future = pool.submit(self._invoke_worker, spec)
```
- Why: The breach check sits in the submission loop, but pool.submit never blocks, so the loop queues all specs within microseconds while the poller's first measurement happens 5 seconds later. After a breach nothing consults the poller again, so with 100 specs and --parallel 8 the 92 queued evals still run and keep writing to the full disk. The documented behaviour (stop scheduling, mark the rest SKIPPED with disk_budget_exceeded) can never occur in a real run; only the final exit code changes.
- Fix: Check poller.is_breached() (and the cancellation token) inside _invoke_worker before calling run_one, returning the SKIPPED outcome there, or submit lazily with a bounded window.
- Orchestrator check: orchestrator.py:232-251 submits every spec in one non-blocking loop, disk_budget.py:412 waits a full tick (5.0 s, line 129) before the first measurement, and orchestrator.py:302-304 never rechecks the poller, so queued evals still run after a breach and only the exit code changes (commands.py:2003). Lowered from high because a disk breach is a rare path and the run still exits 2.

### cli M39. PtyDriver documents env as an overlay but pexpect replaces the whole environment
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/pty_driver.py:183` (api-contract)
- Evidence:
```python
env=self._env,
```
- Why: The parameter doc says 'Optional environment overlay' and tells callers to pass HomeIsolation.env(), which holds only HOME and CLAUDE_SESSION_ID (plus an optional time offset). pexpect.spawn uses the given mapping as the complete child environment, so a caller that follows the doc starts claude without PATH, TERM, API credentials or proxy settings. The sibling ClaudeProcessAdapter does merge on top of os.environ, so the two spawners behave differently for the same input.
- Fix: Merge the supplied mapping over os.environ inside spawn() (as the doc promises) or change the doc and name to say the mapping must be complete.
- Orchestrator check: pty_driver.py:108-111 documents env as an overlay and suggests HomeIsolation.env() (isolation.py:652-655, two keys), but 183 passes it straight to pexpect.spawn, and the installed ptyprocess (ptyprocess.py:288-291) calls execvpe with that mapping as the whole environment. ClaudeProcessAdapter merges over the parent environment instead (claude_process.py:255-261). PtyDriver is not constructed in production yet.

### cli M40. ANSI escape sequences split across two PTY chunks leak fragments into the text
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/pty_stream.py:234` (correctness)
- Evidence:
```python
chunk = ANSI_ESCAPE_RE.sub("", chunk)
```
- Why: Stripping is applied to each chunk before it is appended to the buffer. If a read ends in the middle of a sequence, for example ESC [ 3 in one chunk and 1 m in the next, the catch-all alternative removes only 'ESC [' and the leftover '3' and '1m' end up in the line. Chunk boundaries inside sequences are normal for a busy terminal program, so stdout substring and regex assertions will fail intermittently.
- Fix: Append raw chunks to a pending buffer, hold back a trailing incomplete escape sequence, and strip only complete text (or strip per completed line).
- Orchestrator check: pty_stream.py:233-235 strips each chunk before buffering, and the pattern at 94-102 falls back to the catch-all at line 100 for an incomplete sequence, removing only the escape byte and the bracket and leaving the digits and the tail from the next chunk in the text. Nothing in production constructs PtyStream yet, so the effect is latent.

### cli M41. Harness failure message and traceback are thrown away; only the exception class name survives
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/runner.py:417` (error-handling)
- Evidence:
```python
return "ERRORED", f"{cls.__module__}.{cls.__qualname__}"
```
- Why: When setup, hook deploy, spawn, inject, observe or an expect raises, the exception is stored on the private state and then reduced to its class name; no log event with the message is emitted for those steps, and the JSONL log is not written anyway. The orchestrator does the same for worker exceptions. An operator sees 'builtins.RuntimeError' or 'HookDeployFailed' with no text, and the error_tag that hook_adapter documents as flowing into outcome.artifacts is never copied there.
- Fix: Record str(exc) and the formatted traceback in the outcome (an artifacts entry or a failure record) and emit a step_failed log event carrying them.
- Orchestrator check: runner.py:414-417 and orchestrator.py:372-383 keep only the exception class name; the logging proxies at runner.py:604-615 and 653-672 emit no failure event with the message for setup, spawn, inject or observe. error_tag (hook_adapter.py:35-40, 110) is referenced nowhere outside hook_adapter.py, so it never reaches outcome.artifacts.

### cli M42. Ctrl-C never reaches an eval that is already running, and later signals are swallowed
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/runner.py:965` (concurrency)
- Evidence:
```python
thread.join(timeout=timeout_sec)
```
- Why: The runner checks the cancellation token once at entry and then blocks in join without watching it; Python never raises KeyboardInterrupt in worker threads, so the 'worker raised KeyboardInterrupt' branch described in the docstrings cannot fire. The installed handler only sets the token and stays installed, so a second SIGINT or SIGTERM does nothing either. With a real executor and a spec that has no timeout_sec (the fallback is None), a hung eval makes the process impossible to stop except with SIGKILL.
- Fix: Wait in a loop that polls the token (for example token.wait with a short interval) and, on cancellation, call _cancel_executor and return INTERRUPTED; restore default signal handling after the first signal so a second one terminates.
- Orchestrator check: runner.py:898-902 checks the token once and 965 blocks in thread.join without watching it; the KeyboardInterrupt branch at 984-988 cannot fire for a signal because Python delivers it only to the main thread, and signal_handler.py:242-243 only sets a one-shot token (cancel at 97-106 is a no-op the second time). The hang scenario needs a real executor, which is not wired today (the null executor returns at once), so the effect is latent.

### cli M43. After a timeout the worker thread keeps running and can set up a HOME and spawn a process that nobody cleans up
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/runner.py:968` (resource-leak)
- Evidence:
```python
return self._handle_timeout(spec=spec, log=log, timeout_sec=timeout_sec)
```
- Why: The timeout path cancels the executor and tears down the HOME once, from the main thread, then returns while the daemon worker continues the lifecycle. If the budget expired during setup or hook deploy, is_set_up may still be false, so teardown is skipped, and the worker then finishes setup, spawns the child after cancel() already ran, and nothing ever kills it. When a retry policy is wired, the second attempt also reuses the same executor object while the first worker may still be using it.
- Fix: Give the worker a stop flag that run_eval checks between steps, and have the timeout path wait briefly for the worker to stop (or cancel again after it does) before returning.
- Orchestrator check: runner.py:967-968 returns through _handle_timeout, which cancels the executor once (1054) and tears down only if is_set_up is already true (1067-1068), while run_eval (runner.py:222-357) has no stop check between steps, so the daemon worker can still finish setup and spawn afterwards. Retry reuses self._executor (870-876). Latent today: the wired null executor has no cancel method and spawns nothing.

### cli M44. Per-eval JSONL log is never written when a real HomeIsolation is used
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/runner.py:1249` (correctness)
- Evidence:
```python
return Path(self._home.home_path)
```
- Why: Every path flushes the log after teardown: run_eval's _finalize, _handle_timeout and _make_interrupted_outcome all call teardown first, and HomeIsolation.teardown always clears the stored path, so home_path raises RuntimeError, _resolve_home_path returns None and _flush_log silently drops the events. The log only appears in tests because their FakeHome keeps home_path after teardown. The per-eval/<id>/logs.jsonl path promised by the artifact layout is never written by any production code either.
- Fix: Capture the home path before teardown (or write the log to the already allocated per-eval logs.jsonl path under the run directory, which also survives HOME removal on PASS) and add a test that uses the real HomeIsolation.
- Orchestrator check: runner.py:445 (_finalize), 1067-1068 and 1178-1185 all tear down before _flush_log; isolation.py:693 clears the stored path and 416-430 then raises RuntimeError, which runner.py:1248-1251 turns into None so 1229-1230 drops the log. tests/cli/eval/test_runner_class.py:73-74 uses a fake teardown that keeps the path, and logs_jsonl is referenced only in artifact_layout.py, so no production code writes per-eval/<id>/logs.jsonl.

### cli M45. Settings file rewrite drops the file's permission bits
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_hooks.py:523` (security)
- Evidence:
```python
tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
```
- Why: The helper writes a new temporary file with the default mode and renames it over settings.json. A settings file the user restricted to owner-only (it can hold tokens in its env block) comes back readable by other users after any install or update. The data is also not flushed to disk before the rename, so a crash can leave an empty settings file.
- Fix: Create the temporary file with the old file's mode (or 0600 when the file is new) and fsync before os.replace.
- Orchestrator check: src/superclaude/cli/install_hooks.py:521-524 writes a new temp file with the default mode and renames it over the target, with no fsync and no mode copy; it is used for settings.json at install_hooks.py:486 and install_user_setup.py:168. An owner-only settings file comes back with default permissions. Medium, not high: exposure needs another local user who can reach the folder and a secret stored in that file.

### cli M46. Backup name has one-second resolution and no collision check
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_hooks.py:538` (data-integrity)
- Evidence:
```python
return target.with_suffix(target.suffix + f".bak.{stamp}")
```
- Why: One install run backs up settings.json several times (hook merge, rules, settings defaults, browser setup). Two backups in the same second get the same name, so the copy of the file as it was before the install is overwritten by a mid-install state. The hook merge also makes a backup on every run, so backup files grow without limit.
- Fix: Reuse the collision loop in install_keep (add a counter while the name exists) and skip the backup when the merged content is unchanged.
- Orchestrator check: src/superclaude/cli/install_hooks.py:537-538 builds the backup name from a one-second stamp with no existence check, and shutil.copy2 at install_hooks.py:346 and install_user_setup.py:166 overwrites silently; the rules and settings-defaults writes run back to back in one install. The hook merge backs up at 342-346 and writes at 486 on every run with no unchanged check, so backups pile up.

### cli M47. Gateway install reports success when the gateway is unhealthy or not registered
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_mcp.py:486` (correctness)
- Evidence:
```python
return True
```
- Why: The health check and the registration step before this line only print a warning when they fail (lines 446 to 477). The function then prints the installed-successfully message at line 479 and returns True, so the caller and the user are told the gateway works when it does not.
- Fix: Return False, or a distinct partial result, when the health check or the registration failed.
- Orchestrator check: src/superclaude/cli/install_mcp.py:446-450 only warns when the health check never passes, 468-477 only warns when registration fails, and 479-486 then prints 'installed successfully' and returns True, so install_mcp_servers counts the gateway as installed.

### cli M48. Server registration is removed before the API key is obtained
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_mcp.py:1202` (correctness)
- Evidence:
```python
remove_result = _run_command(
```
- Why: On a re-register, the existing registration is removed first and the key prompt comes after it. In a run with no terminal and no key in the environment the prompt aborts, which the caller does not catch, and the server and its stored key are gone with nothing put back. The codegraph installer in the same folder restores the old entry in this case.
- Fix: Resolve the key before removing the old registration, or restore the old entry when the new add fails.
- Orchestrator check: src/superclaude/cli/install_mcp.py:1199-1215 removes the old registration and only then calls prompt_for_api_key at 1231; that function (685-706) calls click.confirm when the variable is unset, which aborts with no terminal input, and the caller at 1442 catches only OSError and SubprocessError. The server stays removed. I did not check the claim that the codegraph installer restores its old entry.

