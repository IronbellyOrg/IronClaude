**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 6 of 17. The auggie pass did not run.**

### cli L116. Cache loader raises on a YAML file that is not a mapping
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/cache.py:127` (error-handling)
- Evidence:
```python
if data.get("surface_hash") == surface_hash:
```
- Why: The docstring promises a fresh cache for a damaged body, but only a YAML parse error is handled. A file whose content parses to a list or a string raises AttributeError here and the command fails.
- Fix: Treat a non-mapping result the same as a parse error.
- Orchestrator check: cache.py:126-138: 'yaml.safe_load(...) or {}' keeps a non-empty list or string, data.get at line 127 then raises AttributeError, and only yaml.YAMLError is caught, against the docstring promise at lines 121-122 of a fresh cache for a damaged body.

### cli L117. Bad JSON on the cache put option ends in a traceback
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/commands.py:105` (error-handling)
- Evidence:
```python
row = json.loads(row_json)
```
- Why: The row text comes straight from the command line and is produced by a model. A parse error is not caught, so the caller gets a Python traceback instead of a usage error it can act on.
- Fix: Catch the parse error and raise a click usage error.
- Orchestrator check: src/superclaude/cli/recommend/commands.py:105 calls json.loads on the --row-json text with no try; the next lines handle only a wrong type or a missing key, so malformed JSON ends in a traceback.

### cli L118. Row key is used in a file path without validation
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/eval_pipeline.py:109` (security)
- Evidence:
```python
out_path = eval_runs_dir / f"row-{key}-results.json"
```
- Why: The key comes from the command line and is in practice a value produced by a model classifier. A key that holds path separators and parent-folder parts places the results file outside the runs folder, and the same key is used to build read paths.
- Fix: Accept only keys that match a plain-name pattern before building any path.
- Orchestrator check: eval_pipeline.py:46 and 109 join the --key value (commands.py:208-212, no validation) into a read path and a write path, so a key with separators and parent parts lands outside the runs folder. Lowered to low: the value is given by the local user running their own command, the written name always ends in -results.json, and no privilege boundary is crossed.

### cli L119. Result patch is skipped silently when the cache row is missing
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/eval_pipeline.py:117` (error-handling)
- Evidence:
```python
if row is not None:
```
- Why: When the row is absent, or was discarded by a hash change, nothing is written and the command still prints success. The history entry written on the other branch also always has a null date (line 124) because the caller never passes one.
- Fix: Report the missing row to the caller and pass today's date from the command.
- Orchestrator check: eval_pipeline.py:116-142 does nothing when get_row returns None, and commands.py:297-304 prints the best-model line regardless. finalize_eval's date defaults to None (line 88) and the only caller, commands.py:288-296, does not pass it, so line 124 always stores a null date.

### cli L120. Tmux launch crashes on a leftover session and assumes superclaude is on PATH
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/commands.py:586` (error-handling)
- Evidence:
```python
["tmux", "new-session", "-d", "-s", name, "-x", "120", "-y", "40", *inner],
```
- Why: The session name is derived from the output folder, so a session left by a detached or parallel run of the same commit makes new-session fail and check=True raises a traceback (exit 1, no blocked sentinel or sidecar). The inner command is the bare word 'superclaude' and runs in the tmux server's environment, which may lack the caller's model and proxy variables.
- Fix: Catch CalledProcessError and return the blocked code; launch with sys.executable and pass the needed environment explicitly.
- Orchestrator check: commands.py:585-588 runs `tmux new-session` with check=True and no handler, and the session name is a hash of the output folder (commands.py:514-517), so an existing session of that name raises CalledProcessError (non-zero exit, no sentinel or sidecar). The inner command starts with the bare word superclaude (commands.py:532). That the tmux server's environment differs from the caller's is tmux behaviour, not shown in the repository.

### cli L121. Ten second git timeout also applies to creating and removing the snapshot worktree
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/config.py:74` (correctness)
- Evidence:
```python
timeout=10,
```
- Why: create_review_snapshot runs `git worktree add` through the shared _git helper. A full checkout of a large repository can take longer than 10 seconds; the timeout kills git mid-checkout, the run stops with worktree-add-failed, and the half-made worktree is not torn down because snapshot_path stays None.
- Fix: Give worktree add/remove their own longer timeout and run `git worktree remove --force` on the path when add fails.
- Orchestrator check: config.py:74 sets timeout=10 for every _git call, including worktree add at config.py:239; a timeout raises TimeoutExpired, caught at config.py:243, which returns (None, reason) so runner.py:824-828 stops with snapshot_path None and runs no teardown. Lowered: the path is opt-in, fails closed (blocked), and the next run's pre-clean (config.py:215-219) tries to remove the leftover; whether a checkout takes over 10 seconds depends on repository size.

### cli L122. Base ref from frontmatter or --base reaches git without an option guard
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/config.py:166` (security)
- Evidence:
```python
repo_root, "diff", "--name-only", base, "--", "."
```
- Why: base comes verbatim from --base or the task file's start_commit (lines 126-130). A value that starts with a dash, for example `--output=<path>`, is read by git diff as an option and makes git write to that path. The task file is written by agents, so the value is not fully trusted. The evidence module guards the same kind of call with --end-of-options.
- Fix: Reject a base that starts with '-' in _resolve_base, and pass `--end-of-options` before user-supplied refs.
- Orchestrator check: config.py:126-130 returns --base or frontmatter start_commit unchecked and config.py:166 passes it to `git diff --name-only <base> -- .` with no option guard, while evidence/cli.py:481 uses --end-of-options for the same kind of call. Lowered: the diff call runs only with the opt-in --isolate-reviewers (config.py:360-362), and whoever can write the task file can already write files in the repository.

### cli L123. Reviewer isolation treats untracked files as clean and snapshots a tree without them
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/config.py:178` (correctness)
- Evidence:
```python
if status_code == "??":
```
- Why: New files that an implementation run created but did not add are untracked, so the dirty check returns False and the snapshot is a checkout of HEAD that does not contain them. The runner comment says the gate must stop rather than audit a snapshot that omits uncommitted work, yet brand new source files are exactly what gets omitted.
- Fix: Count untracked, non-ignored files as dirty for the isolation gate (stop with reason dirty), or list them in the sidecar.
- Orchestrator check: config.py:178-179 skips untracked entries and config.py:170-171 returns clean when the diff scope is empty, so the snapshot (config.py:239, a checkout of HEAD) lacks new unadded files. Lowered because the docstring states this as intended (config.py:153-154), the flag is opt-in, and on the route production runs only the scorer child is grounded in the snapshot (runner.py:884-888).

### cli L124. Infinity in a contract count raises an uncaught OverflowError
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/contract.py:98` (error-handling)
- Evidence:
```python
out[key] = int(raw.get(key, 0) or 0)
```
- Why: YAML `.inf` loads as a float infinity and int() of it raises OverflowError, which is not in the except tuple here or at line 348 (citations_dropped). The run ends in a traceback with reason runner-error instead of a blocked verdict for a malformed contract. The exit is still non-zero.
- Fix: Add OverflowError to both except clauses and route to blocked.
- Orchestrator check: contract.py:98-100 and contract.py:347-351 catch only TypeError and ValueError; int(float('inf')) raises OverflowError, which is neither. The error surfaces through commands.py:444-484 as a runner-error sidecar and a re-raise, so the exit stays non-zero. On the ensemble route these fields are written by the code itself as zeros (ensemble.py:780-785, 817), so only an outside-written contract can trigger it.

### cli L125. Scorer gets a fresh full timeout, so one run can last several times the --timeout value
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/ensemble.py:542` (api-contract)
- Evidence:
```python
timeout_seconds=config.timeout_seconds,
```
- Why: The shared deadline computed at lines 329-331 bounds only the fallback ladder. Primary dispatch may use the whole timeout and the scorer child then starts with the whole timeout again, so the wall-clock bound the comment calls 'single' is roughly two to three times the configured value.
- Fix: Pass the remaining time to the scorer, with a small floor.
- Orchestrator check: ensemble.py:329-331 computes one deadline that is passed only to the fallback ladder (ensemble.py:378), and the scorer child starts with the full config.timeout_seconds again (ensemble.py:542). Correction: the deadline is taken before primary dispatch, so reviewers plus fallback share one timeout and the total is about twice the configured value, not three times.

### cli L126. Write-back finds the frontmatter with search, so a body block can be rewritten instead
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/runner.py:176` (correctness)
- Evidence:
```python
fm_match = _FRONTMATTER_RE.search(text)
```
- Why: The preflight helper deliberately uses .match and its comment (lines 346-350) explains that .search can hit a later `--- ... ---` block in the body. write_reflect_post and _read_existing_reflect_post still use .search, so a task file with no leading frontmatter but two horizontal rules gets reflect_post spliced into its body and the write reports 'written'.
- Fix: Use .match in both functions so a file without leading frontmatter returns frontmatter-missing.
- Orchestrator check: runner.py:176 and runner.py:425 use _FRONTMATTER_RE.search with a MULTILINE pattern (runner.py:54), while runner.py:346-351 uses .match and explains that .search can hit a later block in the body. A file without leading frontmatter but with two `---` lines gets reflect_post spliced between them and returns written.

### cli L127. Dry run discards the preflight result and exits 0 even when a blocker was found
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/runner.py:745` (api-contract)
- Evidence:
```python
if config.print_command or config.dry_run:
```
- Why: preflight runs first and may return claude-binary-missing or phase-incomplete, but the dry-run branch returns a PASS result without looking at it. The --dry-run help says it performs derive plus preflight, so a user reads exit 0 as 'preflight passed'.
- Fix: Print the blocker in the preview and return a blocked result when one exists.
- Orchestrator check: runner.py:740 stores the preflight result in `blocker`, and runner.py:745-757 returns a PASS result with reason dry-run before `blocker` is read at runner.py:763. The help at commands.py:288 says the dry run does derive plus preflight.

### cli L128. The recommendation filter misses 'recommending' and similar forms
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/cases.py:99` (correctness)
- Evidence:
```python
r"(?i)\b(?:recommend(?:s|ed|ation|ations)?|my (?:pick|choice)"
```
- Why: The pattern ends in a word boundary, so 'recommending' (and 'suggesting') does not match: a line such as 'I am recommending option B' stays in the question and in every transcript excerpt although the case is stamped recommendation_stripped true. Nothing later checks excerpts for the agent's recommendation.
- Fix: Match the stems (recommend\w*, suggest\w*) and add a test with the -ing forms.
- Orchestrator check: cases.py:98-101: the alternatives recommend(s|ed|ation|ations)? and suggest(s|ed)? are followed by a word boundary, so 'recommending' and 'suggesting' do not match; strip_recommendation (cases.py:471-474) keeps such a line and the case is still stamped recommendation_stripped true (cases.py:1005). Leak check 4 (leak.py:61-63) looks only for owner and ruling words, not for these.

### cli L129. A spec with a wrongly shaped field ends build-case with a traceback instead of E-SPEC
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/cases.py:692` (error-handling)
- Evidence:
```python
for first, last in ranges:
```
- Why: transcript_ranges, issues, standing_rules and files are used without a type check: a range that is not a pair of integers, or an issues or standing_rules entry that is not an object (item.get at line 737, rule.get at line 775), raises TypeError, ValueError or AttributeError. build_case_main catches only OSError and CaseError, so the documented exit 2 with E-SPEC becomes a Python traceback.
- Fix: Validate these fields up front and raise CaseError with E-SPEC.
- Orchestrator check: cases.py:689-693 unpacks transcript_ranges without a type check, and cases.py:737 and 775 call .get on issues and standing_rules entries; build_case_main (cases.py:1084-1095) catches only OSError and CaseError, so TypeError, ValueError or AttributeError end as a traceback.

### cli L130. build-case can leave a half-built case that it then refuses to rebuild
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/cases.py:1032` (error-handling)
- Evidence:
```python
write_json(public_path, public)
```
- Why: The public file is written before the request, the key and the build record. If a later step fails (load_public raises E-KEYS-PATH when the root's real path has a folder named keys, or a write fails), the public file stays without a key, and the next build stops at 'case cNN already exists'. The operator has to delete files by hand in the private root.
- Fix: Write the public file last (after request, key and build record), or remove the files written so far when a later step fails.
- Orchestrator check: cases.py:1030-1058 writes the excerpt files and the public file first, then load_public (which can raise E-KEYS-PATH, cases.py:330-333 and 348), the request, the key and the build record, with no cleanup; cases.py:886-887 then refuses the next build because the public file exists.

### cli L131. The env argument of _smoke is never used
- Severity: **low** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/decide_arm.py:561` (dead-code)
- Evidence:
```python
env: dict[str, str],
```
- Why: preflight_record passes the profile environment it built, but _smoke builds its own (call_env at line 569) and ignores the argument, which suggests to a reader that the passed environment is the one used.
- Fix: Remove the parameter and the argument at the call site.
- Orchestrator check: decide_arm.py:556-595: the env parameter of _smoke is never read; the function builds call_env at line 569 and uses that. The caller passes it at line 515.

### cli L132. Two lists of launcher files disagree and neither names the decide-arm launcher
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/freeze.py:69` (architecture)
- Evidence:
```python
LAUNCHERS = (
```
- Why: freeze.LAUNCHERS (the environment record) lists runner.py, evidence.py, process.py, runner_env.py, runner_supervisor.py and runner_judge.py; runner_env.launcher_files (the files re-hashed before each launch) lists runner*.py, evidence.py, proxy.py and process.py. proxy.py is missing from the first, and decide_arm.py (which builds the permission profile and the guarded launcher of every decide session) and case_view.py are in neither, so an edit to them during a study is neither reported nor refused.
- Fix: Keep one list (derive one from the other) and add decide_arm.py, proxy.py and case_view.py.
- Orchestrator check: freeze.py:69-76 lists runner.py, evidence.py, process.py, runner_env.py, runner_supervisor.py and runner_judge.py; runner_env.py:408-417 lists runner*.py, evidence.py, proxy.py and process.py. proxy.py is missing from the first list, and decide_arm.py and case_view.py (both exist in the eval folder) are in neither.

### cli L133. A freeze that fails after the frozen copy is written leaves the study reported as already frozen
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/freeze.py:1142` (error-handling)
- Evidence:
```python
view = committed_view(manifest)
```
- Why: The cleanup that removes frozen/ and the resolved files covers only the try block that ends at line 1129. committed_view (which raises E-COMMITTED-VIEW, for example for a frozen skill file whose name holds a character outside the public id pattern) and the write of freeze.json run after it. If either fails, frozen/ stays and no manifest exists, so the next freeze stops with E-ALREADY-FROZEN ('a change needs a new study id'), which contradicts the comment 'A refused freeze leaves nothing behind'.
- Fix: Move the manifest build, committed_view and the manifest write inside the try block so the same cleanup runs.
- Orchestrator check: freeze.py:1111-1129: the cleanup covers only the try block; committed_view and the manifest write at lines 1142-1143 run after it, and committed_view raises E-COMMITTED-VIEW for an item id outside _PUBLIC_ID_RE (freeze.py:922-923). frozen/ then stays with no freeze.json, and line 1071 refuses the next freeze with E-ALREADY-FROZEN.

### cli L134. leak-guard does not search the case folder of a study whose case_dir is not dev
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/leak.py:512` (correctness)
- Evidence:
```python
private = _private_sources(study, "")
```
- Why: guard_staged reads excerpts and keys from the study folder, the sibling dev folder and probes* folders only. freeze._case_root lets study.json name any plain sibling folder as case_dir; for such a study the real excerpts and key quotes are in that folder and are never searched, while dev or probes still supply some sources, so the guard prints a clean result instead of E-NOTHING-AUDITED.
- Fix: Resolve the case folder with the same rule as freeze._case_root (read study.json) and add it to the roots and private sources.
- Orchestrator check: leak.py:502-517 searches only the study folder, the sibling dev folder and probes* folders; freeze._case_root (freeze.py:353-363) accepts any plain sibling folder name as case_dir, and guard_staged never reads study.json. E-NOTHING-AUDITED is skipped only when dev or a probes folder still supplies a source (leak.py:518-523). The only named use of case_dir in the code comments is 'dev'.

### cli L135. The glm-5.4 ban is checked only at run time, after the study is frozen
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/runner.py:510` (correctness)
- Evidence:
```python
if any(name in seat for name in OUT_OF_TESTING):
```
- Why: freeze_study resolves and freezes every arm without this check, and a frozen study cannot be changed ('a change needs a new study id'). The shipped tier file still lists glm-5.4 first in tier3 (and in tier2 and tier2b), and the shipped eval templates decide-eval-small2 and decide-eval-solo-t3 take a fixed tier3 seat, so if the fixed strategy takes the first listed model such a study freezes cleanly and then every run stops with E-ARMS.
- Fix: Apply the same OUT_OF_TESTING check to the resolutions and judges in freeze_study before anything is written.
- Orchestrator check: OUT_OF_TESTING exists only in runner.py (lines 95, 328, 510); freeze_study (freeze.py:1047-1144) has no such check, so the ban is applied at run start only. The tier file lists glm-5.4 first in tier3 (review-tiers.default.json:9) and the solo-t3 template has a fixed tier3 seat, but the fixed seat takes the first of the candidates left after the availability and exclusion filters (panel.py:572-577), so whether a study really freezes with glm-5.4 depends on the environment; that part is conditional, as the finding says.

### cli L136. A failure while loading the run state leaves the study lock held for the life of the process
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/runner_supervisor.py:254` (resource-leak)
- Evidence:
```python
self._fd = fd
```
- Why: acquire() takes the flock and then reads run-state.json. When that read fails or the freeze root differs it raises RunnerError without releasing the lock. Because the error leaves __enter__, __exit__ and close() never run. In a one-shot command the process ends and the lock goes away, but a caller that handles the error and tries again in the same process (tests, a wrapper) gets E-LOCKED from its own earlier attempt.
- Fix: Wrap the part of acquire() after the flock in try/except and call close() before re-raising.
- Orchestrator check: runner_supervisor.py:248-254 takes the flock and stores the descriptor, then lines 262-267 raise RunnerError without calling close(); because the error leaves __enter__ (line 288), __exit__ never runs. The lock stays until the process ends, which only hurts a caller that retries in the same process.

### cli L137. Ctrl-C during a parallel run is caught and held until the running calls end
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/runner_supervisor.py:770` (error-handling)
- Evidence:
```python
except BaseException as exc:  # noqa: BLE001 - re-raised below
```
- Why: gather() catches BaseException inside the loop over futures. A KeyboardInterrupt raised while waiting on one future is stored, and the loop goes on to block on the next running future; a second Ctrl-C is swallowed the same way. With three slots and a long call timeout the operator can wait a long time before the stored interrupt is raised.
- Fix: Catch Exception in the loop and let KeyboardInterrupt and SystemExit leave at once after setting abort and cancelling the futures.
- Orchestrator check: runner_supervisor.py:767-775 catches BaseException per future, sets abort and keeps looping; abort is read only at the start of an attempt (line 552), so running calls go on and each Ctrl-C is stored, not raised. Note the recommended fix alone would not free the operator: the ThreadPoolExecutor block at lines 781-782 still waits for running threads on exit.

### cli L138. A crash between the two score files leaves a study that can be neither scored nor read
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/score.py:1157` (data-integrity)
- Evidence:
```python
_write_json(private_path, private)
```
- Why: score_study writes the private scores file and then the public one. assert_not_scored refuses with E-ALREADY-SCORED when either file exists. If the process stops after the first write, the public file is missing and every later score run is refused, with the message telling the operator that a change needs a new study id. The only way out is to delete a file by hand, which the score-once rule is meant to prevent.
- Fix: Write both files under temporary names and rename the private one last, or make assert_not_scored treat 'private without public' as an unfinished write.
- Orchestrator check: score.py:1157-1158 writes the private scores file and then the public one, and assert_not_scored (lines 245-260, called at line 1041) refuses when either file exists, so a stop between the two writes leaves a study that every later score run refuses. It needs the process to die between two consecutive writes.

### cli L139. The gate's 'not every claim was checked' test can never fail for a card the claim check wrote
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/cards.py:394` (dead-code)
- Evidence:
```python
if card.get("claims_total") != card.get("claims_checked"):
```
- Why: claims.check sets both fields in one statement to the same number (`card["claims_total"] = card["claims_checked"] = len(rows)`), and no other code writes them. The comparison is therefore always equal after a check, and a card author can make it equal by hand. The rendered line 'Claims checked: N of N' reads as a coverage figure but is the same number twice.
- Fix: Set claims_total from the extract step (the `extracted` count in checks.json) and claims_checked from the reply, or drop the test and the two fields.
- Orchestrator check: claims.py:449 sets claims_total and claims_checked to the same number in one statement and is the only writer in src; cards.py:394 compares the two, so the test cannot fail for a card the claim check wrote, and render.py:119 prints the same number twice.

### cli L140. The claim check rewrites card files one by one before checks.json, so an error on a later card wastes the verifier's reply
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/claims.py:450` (data-integrity)
- Evidence:
```python
_write(path, card)
```
- Why: check() writes each pending card back to disk inside the loop and writes checks.json only after the loop. If a later card raises (for example BadInput 'changed after its claims were extracted' at line 425), the earlier cards already have new bytes while checks.json still holds their old sha256. A retry with the same reply then refuses those earlier cards as changed, so the whole extract and verifier call must be repeated.
- Fix: Validate every pending card (digest and reply rows) before writing any file, then write the cards and checks.json.
- Orchestrator check: claims.py:420-461 writes each pending card inside the loop (line 450) and checks.json only at line 463; a BadInput at line 425 on a later card leaves earlier cards rewritten while checks.json keeps their old sha256, so a retry refuses them at line 425. It needs a card file to change between extract and check.

### cli L141. The debate stage replaces the whole run record file while the stage marker appends to it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/debate.py:227` (concurrency)
- Evidence:
```python
contract._write_atomic(record, lines + UNSHOWN_LINE + "\n")
```
- Why: run-record.jsonl is an append-only file: run.mark opens it in append mode and writes one line per stage context. _keep_unshown reads the file, adds one line and renames a new copy over it, with no lock. A `contract --stage ... --context` call that appends between the read and the rename loses its line, and the verifier's fresh-context check reads that file. The pipeline allows up to three parallel calls, so the two writers can overlap.
- Fix: Append the note line the same way run.mark does (open in append mode), or take the run folder lock around both writers.
- Orchestrator check: debate.py:225-227 reads run-record.jsonl and renames a new copy over it with no lock, while run.py:194-197 appends to the same file; an append that lands between the read and the rename is lost, and claims.py:244-264 reads that file for the fresh-context check. The window is a few lines wide and needs a debate batch and a stage mark to run at the same moment; the debate line is also written only once per run.

### cli L142. The evidence check exits 20 on every later run once any entry was ever dropped
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/evidence.py:326` (correctness)
- Evidence:
```python
sys.exit(1 if uncovered else 20 if data["dropped"] else 0)
```
- Why: check() starts its dropped list from the `dropped` rows already stored in evidence.json (line 278) and the file is rewritten with that list on every run (line 320). The exit code tests the whole stored list, not the entries dropped in this run. After one drop, a rerun in which every remaining entry is kept still exits 20 ('an entry was dropped') and can never reach the documented exit 0 ('everything is kept').
- Fix: Compute the exit code from the entries dropped in this run (compare the list length before and after), and keep the stored list only as a log.
- Orchestrator check: evidence.py:278 seeds the dropped list from the stored `dropped` rows, line 295 returns it, line 320 writes it back and line 326 exits 20 whenever that list is non-empty, so a rerun that drops nothing new still exits 20 and reprints the old rows, against the docstring at lines 17-19. What the caller does with a repeated exit 20 could not be found in the skill files, so the consequence is not established; lowered to low.

### cli L143. The cost of a call is priced with the requested model even when another model served it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/models.py:505` (correctness)
- Evidence:
```python
usd, usd_reason = price_usd(prices, record["requested_model"], counters)
```
- Why: finish() already holds the evidence dict with the served model and a status of substituted. It still looks up the price table by the requested model, so a row marked substituted carries a usd figure for a model that did not answer, with no reason attached. price_usd's docstring says 'never a guess'.
- Fix: Price by evidence["served_model"] when the status is served or substituted, and return (None, reason) when the served model is unknown.
- Orchestrator check: models.py:505 prices by record["requested_model"] although the evidence dict with served_model and status is built at lines 480-482. It only matters when prices are passed (the `finish` command at models.py:702-717); quick.py:465-471 passes none, so its rows get usd None.

### cli L144. The hook scan crashes the preflight on a matcher that is not a valid Python pattern or an entry that is not an object
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/preflight.py:180` (error-handling)
- Evidence:
```python
or any(re.search(matcher, tool) for tool in ("Agent", "Task"))
```
- Why: The matcher string comes straight from a settings.json file and is compiled as a regular expression with no error handling; a matcher such as "*.py" raises re.error. The try block above covers only the JSON read, and entry.get assumes a dict. preflight_main has no handler for either, so every Decide preflight on that machine ends with a traceback instead of an outcome. The docstring calls the scan best effort.
- Fix: Catch re.error (treat the hook as possibly matching and report it) and skip entries that are not objects.
- Orchestrator check: preflight.py:180 passes the settings matcher to re.search with no handler; the try at lines 171-174 covers only the JSON read, entry.get at line 177 assumes a dict, run_preflight calls check_environment at line 431 outside any try, and preflight_main (lines 504-526) and commands.py:89-93 catch nothing there. re.error is not a ValueError, so an invalid pattern such as "*.py" ends in a traceback.

### cli L145. Every finished quick call rescans all agent transcripts and rereads the whole proxy log
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/quick.py:326` (performance)
- Evidence:
```python
for path in _transcripts("agent-*.jsonl"):
```
- Why: _close_call calls measure() once per call. Each time, _transcript globs every subagent transcript of every project under the Claude config folder and opens each one to read its first line, and _proxy_slice reads the full proxy log and its rotated copy into memory. The work grows with (calls of the run) times (all transcripts ever written on the machine), and it also runs while the ledger lock is not held, so the numbers are not affected, only the time.
- Fix: Build the marker-to-transcript map and read the proxy log once per `--finish` and reuse them for every call.
- Orchestrator check: quick.py:470 calls measure() once per closed call; _transcript (lines 322-337) globs every subagent transcript under the config folder and opens each one, and _proxy_slice (lines 349-360) reads the whole proxy log and its rotated copy each time. No measured impact is shown.

### cli L146. quick-run turns damaged JSON files and bad timestamps into tracebacks instead of its documented exit codes
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/quick.py:812` (error-handling)
- Evidence:
```python
except (models.LedgerError, OSError) as exc:
```
- Why: The command handles Refused, LedgerError and OSError only. A panel-resolution.json or preflight-record.json that is not valid JSON or lacks `preflight_calls` (lines 156, 517), and a transcript line with a timestamp that datetime.fromisoformat rejects (line 383), raise ValueError or KeyError that reach the user as a traceback. The second case happens during --finish after ledger rows were already written.
- Fix: Add ValueError and KeyError to the handler (exit 1 with one line), as the sibling commands pack, render and record do.
- Orchestrator check: quick.py:809-814 handles only Refused, LedgerError and OSError, and commands.py:89-93 adds no wrapper; json.loads at line 156 and at lines 517-523, the ["preflight_calls"] index at line 518 and datetime.fromisoformat at line 309 (called from line 383, outside the try of lines 327-336) raise ValueError or KeyError that reach the user as a traceback.

### cli L147. An owner answer can be recorded without its card going back through the checks if the command dies between two writes
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/record.py:120` (data-integrity)
- Evidence:
```python
claims._write(run_dir / ANSWERS_FILE, {"answers": recorded + new})
```
- Why: answer() writes answers.json first and checks.json second. If the process stops between the two writes (kill, disk error, an exception in the second write), the answer is on record but the answered card and its dependents still read as passed. A retry of the same answer is skipped as already known (lines 85-86) and returns `reentered: []`, so the cards are never re-checked and record-plan will accept the stale passed card.
- Fix: Write checks.json (state repair) before answers.json, or on a retry re-enter any card whose newest answer is not yet reflected in checks.json.
- Orchestrator check: record.py:120 writes answers.json and line 121 writes checks.json; a stop between them leaves the answer on record, a retry is skipped at lines 85-86 and returns reentered [] at line 108, and record_plan (line 172) then accepts the still-passed card. Real, but it needs the process to die between two consecutive atomic writes and the result is only a plan file (nothing is written to GitHub), so low.

### cli L148. Panel files and reference files of the same skill are looked up in opposite orders
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/pipeline/resolve.py:58` (architecture)
- Evidence:
```python
Path.cwd() / ".claude" / SKILL,
```
- Why: panel_dirs() looks in the project copy of the skill first and the user copy second, while quick._ref_text (roles, rubric, card template of the same sc-decide-protocol skill) looks in the user copy first and the project copy second. When the two copies differ, one run takes its panel definition from one install and its role and rubric text from the other. The run digests in run.steering_files cover the reference files but not the panel files, so the mix is not detected.
- Fix: Use one lookup helper with one order for every file of the skill (the repository rule is user copy first for skills), and add the panel file to the run digests.
- Orchestrator check: resolve.py:57-61 looks in the project .claude copy first and the user copy second, while quick.py:111-115 looks in the user copy first; run.py:84-96 (steering_files) hashes rubric, stage table, card template, legend parser and agents but no panel file.

### cli L149. Anchor line numbers count only \n while the diff and section code split on every line break character
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/findings.py:482` (correctness)
- Evidence:
```python
if ch == "\n":
```
- Why: locate() numbers lines by counting "\n", but section_of() and opcodes() use str.splitlines(), which also splits on a form feed, a lone carriage return, U+2028 and a few other characters. In a document that holds one of those characters every span below it is off by one or more lines against the diff opcodes. apply_revision then tests the wrong lines, so a fix can be marked named_not_touched or an unrelated edit can move a row to resolved_check. _blocks_after has the same mismatch (lines 73-74).
- Fix: Use one line model everywhere: split with text.split("\n") in section_of, opcodes and _blocks_after, or count with splitlines(keepends=True) in locate.
- Orchestrator check: findings.py:482 counts only "\n" in locate(), while section_of (line 496), opcodes (line 605) and _blocks_after (line 74, after counting "\n" at line 73) use str.splitlines(), which also splits on form feed, lone carriage return, U+2028 and similar. Only documents that hold such characters are affected.

### cli L150. The quote check opens any path written in the checked document, including paths with ../
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/fixcheck.py:79` (security)
- Evidence:
```python
for candidate in (Path(cite), base.parent / cite):
```
- Why: The cited path comes from the text of the edited file (the _QUOTE_CITE pattern accepts dots and slashes, so ../../ sequences and absolute-looking names pass) and is read relative to the working directory and to the file's folder with no containment check. The output only says whether the quoted text is on that line, so the leak is one bit per probe, but the tool reads files outside the repository on the word of document text.
- Fix: Resolve the candidate and require it to stay under the repository root (or the file's folder) before reading.
- Orchestrator check: fixcheck.py:23 lets the cited path hold dots and slashes (so ../ and a leading /), and _cited_text (lines 78-83) reads Path(cite) and base.parent / cite with no containment check. The output is only found or not found for a quote of 8 or more characters, in a local read-only tool run by a user who can read those files anyway, so low.

### cli L151. The row-count check fires on a table cell that says 'N rows' and compares it with its own table
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/fixcheck.py:143` (correctness)
- Evidence:
```python
if counted and idx + 1 < len(lines) and lines[idx + 1].lstrip().startswith("|"):
```
- Why: The module says the count check is for a line 'right above a table'. The code does not test that the edited line is outside a table. An edited table row whose text contains for example '12 rows', followed by another row, makes _table_block return the whole surrounding table and reports a count FAIL that means nothing.
- Fix: Run the count check only when the edited line itself does not start with a pipe.
- Orchestrator check: fixcheck.py:142-144 runs the count check on any edited line that matches `N rows` and is followed by a pipe line, with no test that the edited line is outside a table; for an edited table row _table_block(lines, idx + 1) (lines 56-64) walks back over the row itself and returns the whole surrounding table.

### cli L152. The stoprule import (about 180 lines) is called only by tests and has unguarded conversions
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/ledger.py:478` (dead-code)
- Evidence:
```python
def from_stoprule(report_text: str) -> dict:
```
- Why: A repository search finds from_stoprule only in ledger.py and in two test files; no command or skill script calls it. Its docstring promises that every refusal is a StopruleMapError with a case name, but `int(begin["review"])` (line 538) and `int(begin["cap"])` (line 592) raise a bare KeyError or ValueError for a begin record without those keys.
- Fix: Either wire the import into a command or remove it with its helpers; if kept, turn the two conversions into StopruleMapError cases.
- Orchestrator check: A search of the repository finds from_stoprule only in ledger.py and in tests/review/test_review_ledger.py and tests/review/test_review_stoprule_roundtrip.py; ledger.py:538 `int(begin["review"])` and line 592 `int(begin["cap"])` raise a bare KeyError or ValueError although the docstring at lines 481-484 promises StopruleMapError.

### cli L153. The manifest commands change a loaded manifest without validating it first
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/manifest_cmd.py:224` (error-handling)
- Evidence:
```python
manifest = mf.load(path)
```
- Why: mf.load only checks that the file is a JSON object. advance_cmd and init_cmd then call fail, advance_stage, record_attempt or resume, which index m["state"], m["stages"], m["attempts"] and m["run_id"] directly. A manifest that is damaged or of another schema ends in a KeyError traceback instead of the Invalid refusal that `validate` and read_committed give, and `--stage failed` can stamp a failure onto a file that is not a manifest of this schema.
- Fix: Call mf.validate after every mf.load in the write commands and raise Invalid on errors.
- Orchestrator check: manifest.load (manifest.py:166-173) checks only that the file is a JSON object; advance_cmd (manifest_cmd.py:224-283) and init_cmd (lines 140-147) then call fail, record_attempt, advance_stage or resume, which index m["state"], m["stages"], m["attempts"] and m["run_id"], and the handlers at lines 284-287 and 159 catch only ManifestError and OSError, so a damaged manifest ends in a KeyError traceback.

### cli L154. The merged report is written before the ledger is saved, and not atomically
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/merge_cmd.py:114` (data-integrity)
- Evidence:
```python
with open(out, "w", encoding="utf-8") as fh:
```
- Why: The command writes the merged report that the reviser and the next reviewer read, then saves the ledger. If the save fails (disk full, permission), a merged report for round N exists while the ledger still expects round N. The report is also written in place, so a reader can see half a file. A rerun repairs it, but until then the two files disagree about the round.
- Fix: Save the ledger first, then write the report through a temporary file and os.replace.
- Orchestrator check: merge_cmd.py:114-115 writes the merged report in place with a plain open("w"), and only then line 116 saves the ledger (ledger.save is atomic, ledger.py:78-93). A failed save leaves a round N report beside a ledger that still expects round N; a rerun of the same merge repairs it.

### cli L155. A round_robin slot without --sequence resolves from today's local date, so the same run id gives another panel the next day
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/panel.py:667` (correctness)
- Evidence:
```python
(sequence if sequence is not None else date.today().toordinal())
```
- Why: The module is titled 'deterministic resolution' and the CLI says the run id seeds the slots. For a round_robin slot with no --sequence the seed is the local calendar day, so a resolve repeated after midnight (a resumed run, a re-review of the same loop) picks different models and changes nothing else in the output that would explain it. Only reflect templates are forced to pass a sequence.
- Fix: Derive the default sequence from the run id hash like the random strategy does, or require --sequence for every round_robin slot.
- Orchestrator check: panel.py:665-670 seeds a round_robin slot with date.today().toordinal() when --sequence is not given; only reflect templates are forced to pass a sequence (lines 128-129), so the same run id resolves to other models on another day.

### cli L156. The aggregate command crashes with a traceback on a seat file that is not a JSON object
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/panel_cmd.py:273` (error-handling)
- Evidence:
```python
seats[seat] = json.loads(Path(name).read_text(encoding="utf-8"))
```
- Why: A seat file holding a JSON list, number or string is passed to grader.aggregate unchecked. aggregate then raises TypeError (frozenset of a number, or indexing a list with a claim id), which the command does not catch: it handles GraderError, OSError and ValueError only.
- Fix: Check that every seat is a JSON object before aggregating and raise GraderError otherwise.
- Orchestrator check: panel_cmd.py:273 stores json.loads output unchecked; grader.py:58 frozenset(claims) raises TypeError for a number and grader.py:65 claims[cid] raises TypeError for a list of strings, and panel_cmd.py:275-278 catches only GraderError, OSError and ValueError.

### cli L157. The promise that no document text enters a telemetry record is enforced only for the context group
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/telemetry.py:3` (docs)
- Evidence:
```python
No document text, quote, anchor or claim ever enters a record. Standard library only.
```
- Why: validate_record checks the key names of the panel, slot, model, task, output and cost groups but not the type or length of their values, and does not check step or reviewer_id either. Only `context` values are limited to short labels (lines 386-397). A record with a paragraph of document text in task.specialization, output.verdict or step is valid and is appended and loaded into SQLite.
- Fix: Apply the short-label or number rule to every value of the required groups and top-level fields, or narrow the docstring to what is checked.
- Orchestrator check: telemetry.py:359-371 checks only the key names of the panel, slot, model, task, output and cost groups; value limits exist only for `context` (lines 386-397), ts_utc, run_id, record_id, round and stratum, and nothing checks step or reviewer_id. The sentence at line 3 is wider than what is enforced.

### cli L158. Patterns that end in $ accept a trailing newline, so a run id with a newline becomes a file name
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/telemetry.py:22` (correctness)
- Evidence:
```python
_RUN_ID = re.compile(r"^[A-Za-z0-9._-]{1,64}$")
```
- Why: In Python `$` also matches just before a final newline, and these patterns are used with match(). A run_id of "abc\n" passes validate_record and append_record then creates a file named with that newline. The same holds for _TS, for manifest._HEX64 (a hash with a trailing newline counts as valid) and for the id patterns in panel.py and findings.py.
- Fix: Use fullmatch() or end the patterns with \Z.
- Orchestrator check: telemetry.py:22-23 end in `$` and are used with match() at lines 416 and 420, so a run_id with one trailing newline passes validate_record and reaches the file name built at lines 439-443; manifest.py:64 with _HEX64.match (lines 214, 294) and the id patterns at panel.py:29-34 and findings.py:51 have the same form.

### cli L159. The loader adds missing columns to reviewer_runs only, so an older outcomes table can make every load fail
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/telemetry.py:564` (correctness)
- Evidence:
```python
have = {row[1] for row in con.execute("PRAGMA table_info(reviewer_runs)")}
```
- Why: CREATE TABLE IF NOT EXISTS keeps an existing table as it is. The code then adds missing columns to reviewer_runs but not to outcomes, whose column list is OUTCOME_KEYS plus the later `stratum`. A database whose outcomes table predates that column makes the INSERT at line 592 raise sqlite3.OperationalError, which load_cmd does not catch.
- Fix: Run the same add-missing-columns step for the outcomes table.
- Orchestrator check: telemetry.py:554-561 creates outcomes with IF NOT EXISTS, lines 564-567 add missing columns to reviewer_runs only, and the INSERT at lines 592-598 names every OUTCOME_COLUMNS column including stratum (line 111); telemetry_cmd.py:86 has no handler. The failure follows for a database whose outcomes table lacks stratum; whether such a database exists is not shown in the repository, and the database is a rebuildable load target.

### cli L160. Help text for --transport names the wrong default
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:1502` (docs)
- Evidence:
```python
"``openai_compat`` (default, FR-022) routes through the T2 "
```
- Why: The option has no default of its own: it leaves the spec's transport.kind alone, and the --lens shortcut sets that to 'stub' (line 903, repeated in the --lens help at line 1449). An operator who trusts this help line expects real model calls and gets canned stub output.
- Fix: Reword the help to say the option overrides the spec value and that the lens shortcut defaults to stub.
- Orchestrator check: The --transport option at commands.py:1495-1505 has default=None and its help calls openai_compat the default, while the --lens shortcut sets transport.kind to stub at 903 and the --lens help at 1449-1450 says the default is stub. The option only overrides the spec value.

### cli L161. Resume dispatch writes nothing to the execution log
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:2868` (logging)
- Evidence:
```python
logger=None,
```
- Why: The fresh run creates a Logger so worker start and finish events land in execution-log.jsonl, but the resume branch passes logger=None. Workers that are redispatched on resume leave no log record, so 'swarm logs' and the log files do not show which model ran, how long it took or why it failed on the resumed attempt.
- Fix: Create the same confined Logger in the resume branch and pass it to dispatch_wave1.
- Orchestrator check: The fresh run builds a Logger at commands.py:1910 and passes it to dispatch at 2015, while the resume branch passes logger=None at 2868; dispatch.py:495 only writes events when a logger is given, so redispatched workers leave no execution-log entries.

### cli L162. Log follower comment promises to re-read a split character but the code skips past it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:3563` (docs)
- Evidence:
```python
text = chunk.decode("utf-8", errors="replace")
```
- Why: The comment above says the partial multi-byte tail is dropped and picked up on the next poll, but new_pos was already set to the end of the chunk, so the bytes are consumed and printed as replacement characters and the rest of the character is printed as another replacement character on the next poll. _follow_log also reads the seed with read_text, which raises an uncaught UnicodeDecodeError on the same condition.
- Fix: Use an incremental UTF-8 decoder, or advance the position only to the last complete line as _tail_events does.
- Orchestrator check: In commands.py:3550-3565 new_pos is taken at end of file before decoding, and the fallback at 3563 decodes with errors="replace" and prints, so a split character is consumed and not re-read, contrary to the comment at 3561-3562. The seed read at 3476 catches only OSError, so a UnicodeDecodeError (a ValueError) from read_text is not handled.

### cli L163. SwarmConfig and several preflight helpers have no production caller
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/config.py:76` (dead-code)
- Evidence:
```python
class SwarmConfig:
```
- Why: A search of src/ finds no use of SwarmConfig outside its own module, and none for preflight.expand_lens_defaults, preflight.emit_manifest or commands._resolve_run_transport's openai_compat branch. SwarmConfig also collects model names differently from the transport reader (it does not strip whitespace or skip GLM entries), so it would give different answers if someone started using it.
- Fix: Delete the unused code or wire it in; do not keep two readers of the same environment contract.
- Orchestrator check: A search of src/ finds SwarmConfig only in config.py (plus one comment in cli/reflect/ensemble.py:212), expand_lens_defaults and emit_manifest only at their definitions, exports and comments, and _resolve_run_transport called once with "stub" (commands.py:723), so its openai_compat branch at 600-611 has no production caller. config.py:203-207 collects models without stripping or skipping GLM entries, unlike openai_compat.py:218-219. Tests were not searched.

### cli L164. The 'custom-py:module:callable' recipe loader can never be reached from a run
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/normalize.py:247` (dead-code)
- Evidence:
```python
if name not in REGISTRY:
```
- Why: Recipe lookup is a plain dictionary check, and nothing in the package calls load_custom_py. A spec with normalization.recipe 'custom-py:pkg.mod:Cls' raises KeyError after dispatch, and recipe 'custom' resolves to CustomPyDispatcher, whose normalize always raises, so every worker is downgraded to parse_error. The documented extension point does not work.
- Fix: Route names that start with the custom-py prefix through load_custom_py in _resolve_recipe (keeping the trusted-input warning), or remove the loader and its documentation.
- Orchestrator check: normalize.py:247 is a plain dictionary lookup and a search of src/ finds no caller of load_custom_py (only its definition at recipes/custom.py:198, the re-export and docstrings); the "custom" registry slot is CustomPyDispatcher (recipes/__init__.py:189) whose normalize always raises (custom.py:301-307), which normalize.py:420-444 turns into parse_error. custom.py:43 claims the loader is called at normalize time, which is false. Rated low under the dead-code ceiling; the after-dispatch failure it causes is already counted in finding 10.

### cli L165. Preflight enforces the injection-guard sentence even when the guard is switched off
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/preflight.py:1762` (correctness)
- Evidence:
```python
required_substring=job.target.injection_guard.required_substring,
```
- Why: The schema layer skips the sentence check when target.injection_guard.enabled is false (schema.py line 631), but preflight calls enforce_injection_guard with the required_substring without looking at enabled. A spec with enabled false and a non-empty required_substring that is absent from prompt.system passes 'swarm validate' and then fails 'swarm run'.
- Fix: Make both layers apply the same rule: either honour enabled=false in preflight or reject it in the schema.
- Orchestrator check: schema.py:631-637 skips the substring rule when injection_guard.enabled is false, but preflight.py:1759-1765 calls enforce_injection_guard with the required_substring and never reads enabled; the helper at preflight.py:1268 only treats an empty substring as disabled. A spec with enabled false and a non-empty substring missing from prompt.system passes the schema layer and fails preflight.

