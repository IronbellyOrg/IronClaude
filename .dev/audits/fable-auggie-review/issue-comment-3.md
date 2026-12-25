**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 3 of 17. The auggie pass did not run.**

### cli M49. Forced skill reinstall removes the installed folder before copying, with no backup
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_skill.py:47` (data-integrity)
- Evidence:
```python
if skill_target.exists() and force:
```
- Why: The update path deletes the installed skill folder and then copies the new one. A user edit or an added file in that folder is lost without a copy, and an interruption between the two steps (the install runs under a time limit) leaves the skill missing. Other installer steps keep a backup of a changed file through install_keep.
- Fix: Copy to a temporary sibling folder and swap it in with a rename, keeping the old folder until the swap succeeds.
- Orchestrator check: src/superclaude/cli/install_skill.py:47-57 deletes the installed folder and then copies, with no backup, and update calls it with force=True for every skill (main.py:413) while commands get a saved copy (install_commands.py:68). The 'runs under a time limit' part is not true for the skills step (no timeout there); a failed copy still leaves the skill missing.

### cli M50. Install-skill with --force deletes a folder chosen by an unvalidated skill name
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_skill.py:48` (data-integrity)
- Evidence:
```python
shutil.rmtree(skill_target)
```
- Why: The skill name from the command line is joined to the source and target folders with no check. The validity test accepts any folder that holds a .py, .ts, .js or .json file, and the skills package folder holds __init__.py, so the name "." or an empty name resolves the target to the whole ~/.claude/skills folder and ".." resolves it to ~/.claude, which is then removed before the copy. An absolute path as the name makes source and target the same folder and deletes it.
- Fix: Reject names that are not a plain folder name (one path part, no dots-only, not absolute) and require the resolved target's parent to equal the target root before any delete.
- Orchestrator check: src/superclaude/cli/install_skill.py:36-48 joins the raw name to source and target and removes the target under --force; line 114-116 accepts any folder holding a .py file and src/superclaude/skills/__init__.py exists, so the names '.', '', '..' and an absolute path all pass and the target folder (the whole skills folder, ~/.claude, or the named folder) is deleted. Lowered from high because only the operator's own odd name plus --force triggers it; no outside input reaches it.

### cli M51. Skill install reports nothing to install when every skill failed
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/install_skills.py:144` (correctness)
- Evidence:
```python
if not installed and not skipped and not served_by_command:
```
- Why: The check leaves out the failed list. When every skill copy fails, the function returns success with the text that there were no skills to install, and the failures are never shown. The sibling installers for core files, agents and commands all include a no-failures condition in the same check.
- Fix: Add `and not failed` to the condition, as the sibling installers do.
- Orchestrator check: src/superclaude/cli/install_skills.py:144-145 returns (True, 'No skills to install') without testing the failed list filled at line 115, so a run where every copy fails (for example a read-only skills folder) reports success and drops the failure lines; install_commands.py:120 includes the failed list in the same test.

### cli M52. A failed record write after the start intent is created leaves the handoff with no way forward
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_pipeline/handoff.py:648` (data-integrity)
- Evidence:
```python
if not create_start_intent(base, hid):
```
- Why: mark() creates the start-intent file first and rewrites the record second. If the rewrite fails (disk full, I/O error) the function returns failed write-failed, the record still says handed-off, and the intent file stays because nothing in the module ever removes one. Every later mark to start-reserved then returns blocked intent-exists, so the one start is used up without a worker having started. The comment three lines above says a refused mark never burns the one start, which holds for refusals only, not for this failure.
- Fix: On a failed rewrite directly after this call created the intent, remove that intent again under the same lock (it is known to be this call's own), or accept an existing intent whose record is still handed-off at the same revision as a resume.
- Orchestrator check: handoff.py:646-657 creates the intent file, then a failed _rewrite returns failed write-failed with the record still handed-off; no code removes an intent (handoff.py:545 says so), so every later start-reserved mark returns blocked intent-exists at line 649, and _check_move (handoff.py:491-492) also refuses to settle a ready record from handed-off. It fails closed (no second start) and needs a disk error between two writes, so medium.

### cli M53. reset --rate-limit says the rate limit is cleared but the sweep's own wait file still blocks every repository
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/cli.py:423` (api-contract)
- Evidence:
```python
_save(store, record.reset_rate_limit(doc))
```
- Why: The verb clears next_permitted_at in one repository's dispatch.json and prints 'rate limit cleared'. The run-all sweep keeps a second copy of the wait in account-rate-wait.json and returns before listing any repository while that time is in the future. Nothing ever deletes or shortens that file, so after an operator reset the sweep still starts no child for up to an hour.
- Fix: Have reset --rate-limit also remove the sweep's account-rate-wait.json (or have the sweep ignore a wait file when the store that set it no longer holds a wait), or say in the printed line that the sweep wait is separate.
- Orchestrator check: cli.py:423 only clears next_permitted_at in one repository's store (record.py:1264-1266) and cli.py:519 prints 'rate limit cleared'; dispatch.py:380-383 returns before listing any repository while account-rate-wait.json is in the future, and a search for RATE_WAIT_FILE and _rate_wait_path finds only the read and the write in dispatch.py, never a delete. The wait is at most 3600 seconds (github.py:687-692).

### cli M54. The one-hour clamp wait is turned into an account-wide wait one sweep later, against the comment that says it writes nothing
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/dispatch.py:488` (correctness)
- Evidence:
```python
if child.reason == "rate_limited":
```
- Why: The comment on the next line says only a plain rate_limited child writes the account wait and that the 3600 second clamp (rate_limit_clamped) writes nothing. But the clamp saves next_permitted_at in that repository's store, and on the next sweep the same child stops in the cycle's load step with the plain reason rate_limited. The sweep then reads the clamped time from the store and writes it to account-rate-wait.json, so a wait of unknown length for one repository stops every repository for the rest of the hour.
- Fix: Decide which behaviour is wanted. To keep the clamp local, write the account wait only when the child's cycle read a real Retry-After or reset header this cycle (for example a distinct reason for the stored-wait stop in cycle._load).
- Orchestrator check: cycle.py:1189-1194 saves now plus 3600 s in the store and stops as rate_limit_clamped; on the next sweep cycle.py:1352-1354 stops the same child with the plain reason rate_limited, cli.py:145 prints it as 'cycle: rate_limited', and dispatch.py:488-493 then reads that stored clamp time and writes it to the account wait file. This contradicts the comment at dispatch.py:489.

### cli M55. Prompt is written to the child's stdin in a blocking loop before start returns
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/pipeline/process.py:231` (correctness)
- Evidence:
```python
self._write_prompt_to_stdin(self._prompt_bytes)
```
- Why: The whole prompt is written with blocking writes inside start(). The comment above says writing in chunks protects the parent from stalling, but a chunked blocking write still waits when the pipe is full. A child that never reads its input hangs the parent for a prompt larger than the pipe buffer, and the timeout in wait() is never reached.
- Fix: Write the prompt from a helper thread, or use communicate(input=..., timeout=...).
- Orchestrator check: process.py:231 calls _write_prompt_to_stdin inside start(), and lines 262-274 loop on a blocking os.write with no deadline; the timeout is applied only later in wait() (line 289). The comment at lines 225-227 claims chunking prevents a stall on a full pipe, which a blocking write does not do, so a child that never reads a prompt larger than the pipe buffer hangs the parent.

### cli M56. Confidence is always 1.0 for a two-model panel
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/best_model.py:64` (correctness)
- Evidence:
```python
return min(1.0, abs(runner_val - win_val) / spread)
```
- Why: With two models the spread between best and worst is the same number as the gap between winner and runner-up, so the ratio is 1.0 unless they tie exactly. The rule that hides a recommendation below 0.5 can then never apply in normal mode, and a tiny difference is reported with full confidence.
- Fix: Measure the gap against a fixed scale (for example the metric's own range) rather than the panel spread.
- Orchestrator check: src/superclaude/cli/recommend/best_model.py:59-64: with two values the spread (max minus min) equals the winner to runner-up gap, so the result is 1.0 unless they tie exactly (then 0.0). The normal panel is two models (eval_aggregate.py:19), so the below-0.5 suppression at line 126 fires only on an exact tie.

### cli M57. Missing run outputs are graded as empty text and still produce a best model
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/eval_pipeline.py:51` (correctness)
- Evidence:
```python
text = out.read_text(encoding="utf-8") if out.exists() else ""
```
- Why: A run whose output or timing file is absent is scored with zero values and no warning. In quick mode with one model the confidence function returns 1.0, so the cache row is given a best model with full confidence even when nothing was run.
- Fix: Fail the evaluation, or mark the run as missing and leave it out of the ranking, when an expected file is absent.
- Orchestrator check: src/superclaude/cli/recommend/eval_pipeline.py:51-57 uses empty text and empty timing for missing files with no warning; eval_aggregate.py:43-48 then records zeros. In quick mode (one model, eval_aggregate.py:18) the balanced tier has no pass-rate floor and best_model.py:57-58 returns confidence 1.0, so lines 117-119 store that model as best even when no run exists.

### cli M58. Plugin precondition with a missing field passes instead of failing closed
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/plugin_eval.py:49` (correctness)
- Evidence:
```python
return check_mcp_server_installed(precondition.get("server", ""))
return Path(precondition.get("path", "")).exists()
```
- Why: A precondition that lacks its server field passes an empty name to a substring check, which is true for any output, and one that lacks its path field tests Path(""), which is the current folder and exists. The module text says unknown or unmet preconditions fail closed to False, so a malformed row is treated as met.
- Fix: Return False when the field is missing or empty before calling the check.
- Orchestrator check: src/superclaude/cli/recommend/plugin_eval.py:49 passes '' when the server field is missing, which the substring test at install_mcp.py:567 accepts whenever the list command succeeds, and line 53 tests Path(''), which is the current folder and exists. The module text (lines 4-5 and 45) promises failing closed. A missing binary field does fail closed.

### cli M59. Unknown model ids each count as their own vendor, so the single-vendor check can pass wrongly
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/_diversity.py:61` (correctness)
- Evidence:
```python
return lowered.split("/", 1)[0].split(":", 1)[0] or "unknown"
```
- Why: A model id that matches none of the listed markers and has no slash or colon falls back to the whole id. Two models from the same unlisted vendor (for example sonar-pro and sonar-reasoning) are counted as two vendors, so vendor diversity reads multi and the single-vendor degrade never fires. The comment at lines 51-52 records that this already happened for other models. The marker 'o1' is also a bare substring that can match unrelated ids.
- Fix: Map unknown ids to one shared 'unknown' vendor (fail closed) and match markers on token boundaries.
- Orchestrator check: _diversity.py:61 returns the whole lowered id when no marker matches and the id has no slash or colon, so two unlisted models of one vendor give two vendors and compute_vendor_diversity (_diversity.py:36) returns multi, which keeps contract.py:286 from degrading. The markers are tested with `marker in lowered` (_diversity.py:58), so 'o1' matches as a bare substring.

### cli M60. Stale adversarial contract from an earlier run can be read as the new score
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/ensemble.py:576` (correctness)
- Evidence:
```python
parsed = parse_contract(candidate)
```
- Why: The t2-adversarial folder is reused between runs on the same commit and is never cleared. If the scorer child exits 0 without writing a new return-contract.yaml, the previous run's file is parsed and its convergence score and status feed the new verdict. The top-level contract is unlinked for the same reason (lines 887-891), the nested one is not.
- Fix: Delete both candidate contract files before starting the scorer, or require the file's modification time to be later than the launch.
- Orchestrator check: run_adversarial_scorer only does mkdir(exist_ok=True) on the t2-adversarial folder (ensemble.py:535) and after a zero exit parses whatever return-contract.yaml is there (ensemble.py:556, 572-578); nothing in the reflect package deletes the nested file, the only unlink is the top-level contract at ensemble.py:889. The failure needs a rerun in the same output folder and a scorer child that exits 0 without writing a new contract.

### cli M61. Production route is chosen by whether a test replaced a global, leaving --fix and other flags without effect
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/runner.py:605` (api-contract)
- Evidence:
```python
return self.config.depth in _TIER2_DEPTHS and (
```
- Why: The CLI only allows depth standard or deep, so outside tests the ensemble route always runs and the /sc:reflect launch path (_build_prompt, the Tier 1 ClaudeProcess) is reachable only when a test patches runner.ClaudeProcess. The ensemble contract never carries remediation_plan_path and can never be HALTED, so the --fix loop always stops before applying anything; --promote, --no-reachability, the spec path and the executor model are likewise unused. Only the dry-run preview text (lines 541-550) admits this; the option help still says the gates pass --fix.
- Fix: Route on configuration instead of object identity, and either remove the dead legacy path and flags or mark them as no-ops in the help text.
- Orchestrator check: runner.py:605-607 routes on `ClaudeProcess is _ProductionClaudeProcess`; the CLI allows only standard or deep (commands.py:255) and config.py:355 floors quick, so the only production caller (commands.py:443) always takes the ensemble route. On that route the verdict is never HALTED and the contract has no remediation_plan_path, so the fix loop breaks at runner.py:846-852 or 861; spec path, executor model and --no-reachability are listed as unused at runner.py:541-550. Correction: --promote is still passed to derive_verdict (runner.py:675) but cannot change the result because the skip reason is always no-verification-stage (ensemble.py:809, contract.py:337-343).

### cli M62. --resume skips the audit when HEAD is unchanged even if uncommitted work changed
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/runner.py:788` (correctness)
- Evidence:
```python
and prior.get("head") == config.head
```
- Why: The audit is defined as base ref against the working tree so that uncommitted task work is covered (comment at lines 473-478). The resume check compares only the commit id, so edits made after a pass without a new commit are skipped and the run exits 0 with reason resume-clean-head. The previous verdict is also read from the task file the audited work can edit.
- Fix: Skip only when HEAD matches and `git status --porcelain` shows no tracked changes other than the task file, or store a tree hash in reflect_post and compare it.
- Orchestrator check: runner.py:784-808 skips the audit when the reflect_post block in the task file says pass and its head equals config.head; nothing looks at the working tree, although the base is deliberately a single ref so uncommitted work is covered (runner.py:473-478). Only reached with the opt-in --resume flag.

### cli M63. A standing rule read from outside the repository is taken at its current content, with the date only claimed by the spec
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/cases.py:789` (correctness)
- Evidence:
```python
text = Path(path).read_text(encoding="utf-8")
```
- Why: For a rule whose 'from' is not 'repo', build_case checks only that the spec's 'dated' value is before the cutoff, then reads whatever the file holds today and stamps the excerpt with the claimed date. A memory or rule file edited after the owner answered (for example a note that records the decision in other words) enters the case context as pre-cutoff text. The only guard is the six-word overlap with the owner's words, which a paraphrase or a short answer passes.
- Fix: Refuse a non-repository rule file whose modification time is at or after the cutoff (or require a content hash recorded before the cutoff), and record the file's sha256 in the build record.
- Orchestrator check: cases.py:784-792: for a rule not from the repository only the spec's own 'dated' value is compared with the cutoff, then the file's present content is read and stamped with that date (line 792). The other guards are the six-word overlap with the owner's words (line 793) and the check that the transcript names the path (line 779), neither of which looks at when the file was last changed.

### cli M64. A malformed file written by the decide session crashes the run and leaves the cell blocked for good
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/decide_arm.py:618` (error-handling)
- Evidence:
```python
return [json.loads(line) for line in lines if line.strip()]
```
- Why: out/models.jsonl and out/result.json sit in the run folder that the session under test may write (the profile allows Write on that folder). One line that is not JSON, a row that is not an object (row.get at line 740), a row without call_evidence (line 627) or a result.json that is a list (line 614) raises ValueError, AttributeError or KeyError, none of which runner.guarded catches, and Supervisor.gather re-raises it and stops every launch. Because stdout.jsonl already exists and no completion record was written, the next run takes the _arrived branch: the cell is marked interrupted, blocks scoring and is never launched again.
- Fix: Parse these files defensively (skip or reject non-object rows, catch ValueError and UnicodeDecodeError) and turn any such fault into an invalid, non-retryable attempt with a reason, so the attempt still gets its completion record.
- Orchestrator check: decide_arm.py:618 parses each line with json.loads and is called at line 720 outside the try that guards result.json; lines 614, 627 and 740 assume objects with call_evidence. runner.guarded (runner.py:138-143) catches only RunnerError, FreezeError, CallsError and CaseError, and gather re-raises (runner_supervisor.py:770-777). stdout.jsonl is already renamed (decide_arm.py:706-708) and no completion record exists, so the next run takes the _arrived branch (decide_arm.py:785-792). It needs the session itself to write a broken file in its run folder, which the Write rule at line 293 allows.

### cli M65. Decide-arm served-model proof is read from a file the session under test can write
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/decide_arm.py:627` (correctness)
- Evidence:
```python
checks = [r["call_evidence"] for r in rows]
```
- Why: A seat counts as served with gateway proof purely from the call_evidence fields of rows in the models file that result.json names inside the run folder. The session's own Write tool is allowed on that folder (line 293), and result.json itself chooses which file is read. The runner never compares these rows with the proxy log it owns (attempt-N/proxy.log), so the rule 'no score without gateway proof' rests on text the orchestrating model could have written or rewritten.
- Fix: After the session ends, recompute or cross-check each seat's served model from the runner's own proxy log (as evidence.capture does for the other arm kinds) and treat a mismatch with the session's rows as invalid.
- Orchestrator check: _pipeline_rows (decide_arm.py:612-618) reads the file that result.json names inside the run folder, and _seat_row (decide_arm.py:627-647) takes served, proof and status from those rows alone; the session may Edit and Write in that folder (decide_arm.py:292-293). _attempt (decide_arm.py:650-762) never reads attempt-N/proxy.log again, and a search of the decide package found no other reader of it for this arm kind (evidence.capture at evidence.py:308 is used only from runner_supervisor.py:674).

### cli M66. A refused preflight marks the cell complete and invalid, so it is never run again
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/decide_arm.py:797` (correctness)
- Evidence:
```python
valid, reason = [False] * len(keys), "preflight refused"
```
- Why: When preflight_record returns None (for example one smoke call hit a gateway fault), run_cell skips the attempt loop, writes the cell's complete.json through run.marker and sets every unit to complete-invalid. On the next run the completion record exists, so the cell returns at once: no session ever ran, yet the cell is permanently invalid and counts toward the 10 percent arm stop. The module's own text says an infrastructure fault is retried at most twice; this path has no retry, and because no preflight record is saved every later cell of that arm and repeat repeats the smoke calls and can fail the same way.
- Fix: Do not write a completion marker when preflight was refused for an infrastructure reason: leave the units pending (or interrupted with a departure line) so a rerun tries again, and retry the smoke calls with the RETRY_DELAYS schedule.
- Orchestrator check: decide_arm.py:796-810: a None record skips the attempt loop, then run.marker writes complete.json (runner.py:642) and every unit is set complete-invalid; the next run returns at line 779-781, and stop_arms counts complete-invalid cells (runner.py:713-721). preflight_record (decide_arm.py:484-526) saves no record on refusal and has no retry of the smoke calls. One overstatement: the docstring's 'retried at most twice' (decide_arm.py:20-22) lists session faults, not preflight, and the branch is written on purpose; the permanent invalid mark after a passing gateway fault is still real.

### cli M67. Unhashed files in the frozen folder can replace the frozen scorer without verify noticing
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/freeze.py:715` (correctness)
- Evidence:
```python
if path.suffix in (".py", ".md") and "__pycache__" not in path.parts:
```
- Why: The scorers group hashes only .py and .md files under frozen/superclaude plus frozen_entry.py. The generated entry script puts frozen/ first on sys.path, so a file added after the freeze at frozen/json.py (shadows the standard library) or a compiled extension such as frozen/superclaude/cli/review/decide/eval/stats.so (extension modules are found before .py source) is loaded by the scorer, yet verify builds no item for it and reports neither 'unlisted' nor 'changed'. The frozen proxy script (frozen/proxy/), which writes the served-model lines every gateway proof rests on, is likewise only in the environment record, which never gates and whose changes runner.open_study does not even print.
- Fix: Hash every file under frozen/ (or refuse any file that is not an expected item) in collect_scorer_items, add the frozen proxy copy to a gated group, and run the entry script in isolated mode so its own folder cannot shadow the standard library.
- Orchestrator check: freeze.py:714-721 builds scorer items only for .py and .md files under frozen/superclaude plus frozen_entry.py, and verify_study (freeze.py:1237-1260) compares only those items, so frozen/json.py or a .so file is never listed; the entry script puts frozen/ first on sys.path (freeze.py:114-115) and runner.py:177-225 checks only .py/.md content and that superclaude modules lie under frozen/. The proxy copy is only in the environment record (freeze.py:482), which never fails, and open_study (runner.py:272-275) reads only result["root"]. It needs someone able to write in the private folder after the freeze.

### cli M68. Harvest crashes on a question entry that is not an object, while build-case skips it
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/harvest.py:342` (correctness)
- Evidence:
```python
raw = [o for o in q.get("options") or [] if isinstance(o, dict)]
```
- Why: _asks_in calls q.get on every element of an AskUserQuestion call's 'questions' without checking its type. A recorded tool call whose 'questions' is a string (a model that passed the list as JSON text) or holds a non-object makes q a character or other value, and q.get raises AttributeError. harvest() catches only CaseError and UnicodeDecodeError per transcript, so one such line in any session file aborts the whole harvest with a traceback. The twin reader cases._selection_answer filters with isinstance(q, dict), so the two functions that must count asks the same way disagree on this input.
- Fix: Filter with isinstance(q, dict) in _asks_in exactly as cases._selection_answer does (ideally share one helper), and guard a non-object 'input' the same way.
- Orchestrator check: harvest.py:341-342 calls q.get on every element of 'questions' with no type check (a string gives characters, so AttributeError; a non-object 'input' fails the same way). s1_candidates calls it at harvest.py:373 and 404, and harvest() catches only CaseError and UnicodeDecodeError (harvest.py:731-734). cases.py:602 filters with isinstance(q, dict). It needs a malformed recorded tool call in a session file.

### cli M69. Leak checks 1 and 5 silently check nothing when the owner's typed answer is short
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/leak.py:113` (correctness)
- Evidence:
```python
return any(q[i : i + RUN_LEN] in t for i in range(len(q) - RUN_LEN + 1))
```
- Why: For an owner answer shorter than 25 characters the range is empty, so has_char_run is always False, and with fewer than 6 words six_grams is empty, so check 5 is always False too. A typed answer such as 'use sonnet for the seats' that appears word for word in an excerpt therefore passes leak-check with 'OK cNN' and no flag. The audit command prints a NOTE for such keys, but check_case (and the same six-word rule in cases._six_word_overlap for standing rules) says nothing.
- Fix: When the typed words are shorter than RUN_LEN characters, search for the whole folded quote (above a small minimum length) and at least emit a FLAG finding that the case could not be checked, as audit_main already does.
- Orchestrator check: leak.py:113 loops over range(len(q) - 25 + 1), which is empty for a quote under 25 characters, and six_grams (leak.py:104-107) is empty under 6 words; check_case (leak.py:229-238) adds no finding in that case, so leak_check_main prints OK (leak.py:345-346). Only audit_main prints a NOTE for short keys (leak.py:402-405); cases._six_word_overlap (cases.py:514-518) has the same gap.

### cli M70. A blocking finding whose anchor quote is not found in the document can never be resolved by a revision
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/ledger.py:371` (correctness)
- Evidence:
```python
if fnd.hunks_touch(row.get("span"), ops) or fnd.hunks_touch(
```
- Why: findings.annotate sets span to None when the reviewer's anchor text is not located in the document (anchor_status 'missing'), and nothing in the package ever reads anchor_status or anchor_ambiguous. A row with span None always fails hunks_touch, so an 'applied' fix map entry only records named_not_touched and the row stays open and blocking. Rows clear only through resolved_check, so one misquoted anchor on a blocking finding forces REVISE every round and ESCALATE at the cap, whatever the reviser does. The comment at ledger.py:239 admits this for rows with no anchor at all, but not for rows whose anchor exists and simply does not match.
- Fix: Reject or warn on a blocking finding whose anchor is not found at merge time (use anchor_status), or let an applied fix move a span-less row to resolved_check so the next reviewer decides.
- Orchestrator check: src/superclaude/cli/review/findings.py:537-542 sets span to None when the anchor is not located, findings.py:636-637 makes hunks_touch return False for a None span, and ledger.py:370-379 then only records named_not_touched; rows clear only from resolved_check (ledger.py:294-298) and no code reads anchor_status. Slight overstatement: a later round that re-finds the defect with a locatable anchor and shared refs re-anchors the row (ledger.py:266-271), so it is not stuck whatever happens, but the reviser alone cannot clear it.

### cli M71. A small model can take three or four seats although the comment and the docstring say two
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/panel.py:520` (correctness)
- Evidence:
```python
# Small models that may hold two seats of one panel; every other model seats once.
```
- Why: Nothing counts how many seats a repeatable model already holds. In resolve() a repeatable model is left out of `exclude` when distinct_across_slots is false (line 676), and in resolve_slot the fixed strategy takes candidates[0] without looking at `exclude` at all, while the random and round_robin strategies fall back to the full candidate list when the pool is empty. A fixed slot with count 3 or 4 whose first model matches _MAY_REPEAT (flash, ember, luna, haiku) therefore seats that one model 3 or 4 times, and a panel of small models can be one model throughout.
- Fix: Track seats per model in resolve() and block a repeatable model once it holds two seats; add a test with a count-3 slot on a repeatable tier.
- Orchestrator check: panel.py:555 blocks only non-repeatable models of `exclude`, line 577 (fixed) takes candidates[0] without looking at exclude, lines 579-583 fall back to the full candidate list when the pool is empty, and line 676 drops repeatable models from exclude; nothing counts seats per model, and validate_panel allows count 1..4 (line 230). Without --strict-distinct a small model can therefore take 3 or 4 seats although the comment at line 520 says two.

### cli M72. File name template, recipe name and next-command template are first checked after the workers have run
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:1110` (error-handling)
- Evidence:
```python
rendered = template.format(lens=lens_name, index=worker.index, model_slug=slug)
```
- Why: The schema only requires output.filename_template to be a non-empty string and puts no rule on normalization.recipe or the next-command template. A template with an unknown field raises KeyError here, an absolute path raises OutputConfinementError, an unregistered recipe raises KeyError in normalize, and a next-command template with stray braces raises in reduce: all after dispatch, so paid worker results are lost with a traceback. A template without {index} is accepted on a fresh run and makes all workers overwrite the same files (resume rejects it at line 2399).
- Fix: Validate the file name template fields, recipe registration and the next-command template during preflight, using the same checks discover_succeeded_slots already applies.
- Orchestrator check: schema.py:356 only requires filename_template to be a non-empty string and schema.py:335 puts no rule on the recipe; a search of schema.py and preflight.py finds no recipe-registry check. template.format at commands.py:1110 and confine_path at 1112 run after dispatch, as do the registry lookup at normalize.py:247 and format_map at reduce.py:467 (which raises on stray braces). The index-field check exists only in the resume reader at commands.py:2399.

### cli M73. The spec's transport environment-variable names and model list are ignored for the real transport
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:1958` (api-contract)
- Evidence:
```python
run_transport_factory = _resolve_run_transport_factory(
```
- Why: The schema requires transport.base_url_env, transport.api_key_env and workers.models, but the factory is called without the environment-name parameters, so it always reads T2ProxyUrl, T2ProxyKey and T2Model01 to T2Model09. A spec that names a different proxy or lists real model ids silently talks to the T2 proxy with the T2 models. The worker count is still clamped against the length of the ignored workers.models list, so the two can disagree.
- Fix: Either pass the spec's base_url_env and api_key_env (and honour workers.models) to the factory, or reject specs whose values differ from the fixed T2 contract.
- Orchestrator check: commands.py:1958-1963 calls the factory without proxy_url_env, proxy_key_env or model_prefix, so lines 741-753 fall back to the fixed T2 names (config.py:52-64) and the factory docstring at 683-686 says workers.models is ignored for openai_compat. schema.py:292-296 still requires base_url_env and api_key_env, and preflight.py:1814-1825 clamps the worker count against the ignored workers.models list.

### cli M74. A run that fails or is interrupted after preflight never reaches a terminal state or writes a done marker
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:1964` (error-handling)
- Evidence:
```python
except (TransportEnvError, ModelPoolTooSmallError) as exc:
```
- Why: Once preflight has written the manifest and the 'preflight_ok' state, every later failure leaves the state file as it is: missing T2 environment variables or a too-small model pool exit 1 here, Ctrl-C under --tui exits 130 (line 2135), and any exception in stamping, normalize or reduce propagates with the state stuck at 'dispatching'. No failed contract and no done.json are written, so 'swarm status --watch', 'swarm logs --follow' and the documented 'until [ -f done.json ]' polling loop wait forever. The comment at line 521 claims the environment-missing case is wired end to end, but that only covers an empty workers.models list in the spec, not missing environment variables.
- Fix: Wrap the post-preflight pipeline in a try/finally that writes the terminal state plus a failed contract and done marker on any exit path, including the transport-construction failure.
- Orchestrator check: After the preflight_ok state write at commands.py:1923, the transport failure branch at 1964-1970 exits 1 with no state change, the interrupt path exits 130 at 2135, and nothing wraps stamping, normalize or reduce (2159-2261) in a try/finally, so the state file stays at preflight_ok or dispatching. status --watch (3306) and logs --follow (3501) only stop on the terminal state, and the comment at 521-527 covers only the empty workers.models case handled inside run_preflight (preflight.py:1845).

### cli M75. The spec's parse-error salvage switch and normalization schema version are never passed to normalize
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:2178` (api-contract)
- Evidence:
```python
normalized_workers = normalize_wave2(
```
- Why: normalize_wave2 takes salvage_enabled and schema_version, but both call sites (fresh run here and resume at line 2909) pass only the recipe name and arguments. A spec with normalization.on_parse_error.salvage set to false still has parse-error workers promoted to success, which raises the success count and can turn a 'partial' or 'failed' run into 'success'. The schema_version in the spec is likewise ignored and every sidecar says 1.0.
- Fix: Pass salvage_enabled=job.normalization.on_parse_error.salvage and schema_version=job.normalization.schema_version at both call sites.
- Orchestrator check: normalize_wave2 (normalize.py:489-496) takes schema_version and salvage_enabled with defaults "1.0" and True, and both call sites (commands.py:2178-2182 and 2909-2913) pass only recipe_name and recipe_args. The schema requires on_parse_error.salvage and normalization.schema_version (schema.py:316-337) but neither value reaches normalize. Only spec-file jobs that set salvage false or a different version are affected.

### cli M76. Return contract always has empty start and finish times and zero elapsed time
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:2246` (api-contract)
- Evidence:
```python
result_contract = reduce_wave3(
```
- Why: reduce_wave3 accepts started, finished and elapsed_ms and copies them to the contract, but neither the fresh-run call nor the resume call (line 3003) passes them, so every return-contract.yaml written by the command line has started '', finished '' and elapsed_ms 0. Consumers of the contract cannot tell how long a job took or when it ran.
- Fix: Record the start time before preflight and pass started, finished and elapsed_ms at both call sites.
- Orchestrator check: reduce_wave3 (reduce.py:544-546) defaults started and finished to "" and elapsed_ms to 0 and copies them to the contract at 699-701; the fresh-run call (commands.py:2246-2261) and the resume call (3003-3018) pass none of the three, so every contract written by the command line carries empty times.

### cli M77. 'swarm run' exits 0 even when the contract status is failed or partial
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/commands.py:2294` (api-contract)
- Evidence:
```python
raise click.exceptions.Exit(EXIT_OK)
```
- Why: After reduce, the command prints 'dispatched job' and exits 0 whatever result_contract.status is, so a run where every worker timed out looks successful to a shell script. 'swarm status' on the same directory exits 1 for partial or failed (line 3189), so the two commands disagree about the same job; resume has the same behaviour at line 3039.
- Fix: Exit non-zero from run and resume when the contract status is not success, or document clearly that callers must read the contract, and make status and run agree.
- Orchestrator check: commands.py:2294 exits with EXIT_OK without looking at result_contract.status, and the resume branch does the same at 3039, while _read_status_once returns a non-zero code for a terminal partial or failed contract at 3189-3193. The two commands report different exit codes for the same finished job.

### cli M78. Merged report can include a stale file from an earlier run for a worker that failed this time
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/merge.py:54` (data-integrity)
- Evidence:
```python
body = path.read_text(encoding="utf-8") if path and path.is_file() else ""
```
- Why: Every worker, failed or not, gets a final_path stamped before normalize, and failed workers keep it (normalize returns the worker unchanged for timeout and proxy_error). The merge reads whatever file exists at that path. When an output directory is reused and a slot that succeeded before now fails with the same model name, merged.md presents the old run's review under this run's header; failed workers with no old file get an empty section.
- Fix: Merge only workers whose status is success and whose final file was written in this run (bytes greater than zero), or clear final_path for every non-success worker before reduce.
- Orchestrator check: commands.py:1112-1121 stamps final_path on every worker before normalize, normalize.py:392-403 returns timeout and proxy_error workers unchanged, reduce.py:265 passes the full worker list to the merge, and merge.py:53-54 reads whatever file exists at final_path. Nothing blocks reuse of an output directory (the claim at commands.py:102-118 is in-process only), so a file left by an earlier run with the same slot and model name is merged under this run's header; failed workers with no file get an empty section.

### cli M79. Per-reviewer output files never record which model wrote them and always say the target was not truncated
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/normalize.py:416` (correctness)
- Evidence:
```python
args = {**args, "status": worker.status}
```
- Why: The recipes read model_id, model_label, elapsed_ms and target_truncated from the arguments, but the shared arguments built by commands._normalization_recipe_args hold only target, target_checksum and an optional caller label, and the per-worker copy adds only status. With several real models, every normalized review has an empty reviewer_model_id and reviewer_model_label, elapsed_ms 0 and target_truncated false, even when the target was cut at the line cap. The comment at commands.py line 2172 admits this was written for the single-model stub path.
- Fix: Add the worker's model_id and model_label to the per-worker arguments and pass the preflight truncation flag in the shared arguments; keep elapsed_ms out only where byte-stable golden files need it.
- Orchestrator check: commands.py:1028-1033 builds the shared arguments from recipe_args plus target and target_checksum only, and normalize.py:416 adds only status per worker. The recipes read model_id, model_label, elapsed_ms and target_truncated from those arguments with empty, 0 and False defaults (recipes/bare_review_v1.py:244-251, findings_table_v1.py:279-289), so those fields are always blank in the per-reviewer output; the comment at commands.py:2172 confirms the single-model assumption.

### cli M80. tmux session lookups use prefix matching, so kill or attach can hit a different job
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/tmux.py:130` (correctness)
- Evidence:
```python
["tmux", "has-session", "-t", target],
```
- Why: tmux resolves '-t name' as an exact name first, then as a name prefix, then as a wildcard pattern. With job ids 'job1' (finished) and 'job10' (running), 'swarm kill job1' finds no exact session, matches 'swarm-job10' by prefix and kills the wrong job; 'swarm run --detached' for job1 is refused as 'already exists'. session_name also allows '*' and '?', so a job id can act as a pattern.
- Fix: Pass the exact-match form '-t =swarm-<job_id>' to has-session, attach-session and kill-session, and reject wildcard characters in session_name.
- Orchestrator check: tmux.py:130, 195 and 213 pass the bare name with -t, and the local tmux manual states a session target is tried as an exact name, then the start of a session name, then an fnmatch pattern; kill_cmd (commands.py:4081-4097) adds no other guard, and session_name (tmux.py:117) does not reject * or ?. Lowered to medium because ids made by the --lens shortcut all have the same length (commands.py:871), so a prefix collision needs caller-chosen job ids where the shorter one has no live session.

### cli M81. Default settings silence the dangerous-mode permission prompt for every installing user
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/user_settings_defaults.json:9` (security)
- Evidence:
```json
"skipDangerousModePermissionPrompt": true,
```
- Why: apply_settings_defaults (install_user_setup.py lines 244 to 262) writes every top-level key the user does not already have into ~/.claude/settings.json, so a fresh install turns off the confirmation Claude Code shows before running with permission checks bypassed. The key does not switch that mode on by itself, which is why this is graded medium and not high, but it removes the one warning a user would see. The install report lists it only as one added key name.
- Fix: Leave this key out of the defaults, or apply it only on explicit opt-in, and say so in the install output.
- Orchestrator check: user_settings_defaults.json:9 holds the key as true; it is not in _NESTED_KEYS (install_user_setup.py:48), so lines 260-262 write it whenever the user has no such key, and the report (line 280) lists only the key name. What the key does inside Claude Code is not stated in the repository (docs/getting-started/installation.md:625 declines to explain the settings), so the effect rests on the key's name.

### cli L1. The decided line with route answer is written before the reply text is built, so a refused reply leaves a durable answer route and exit 3
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decide_commands.py:494` (error-handling)
- Evidence:
```python
reply = dd.reply_text(
```
- Why: The decided annotation is appended at line 479 and only afterwards is reply_text called. reply_text refuses a reply it cannot build (for example an empty pick label), and that surfaces as a generic failure after the ledger already says the ask was routed to an answer. The caller then has a recorded answer route and no reply to send.
- Fix: Build the reply text before the append, and route to the owner when it cannot be built.
- Orchestrator check: decide_commands.py:479-486 appends the decided line before reply_text is called at 494-499; decision_decide.py:529-533 raises ReplyRefused (a ValueError) for an empty pick, and _finish (decide_commands.py:228-234) turns it into exit 3 reason 'exception'. The route 'answer' with an empty label is reachable only when an option has an empty label (decision_decide.py:261 writes '' for it) and the asker gave no recommend label, so it is rare.

### cli L2. shadow-record's once-per-ask-hash check is a read then an append with no lock
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decide_commands.py:946` (concurrency)
- Evidence:
```python
held = handle.read()
```
- Why: The docstring says a line is appended once for each ask hash, but the file is read and then written without any lock. Two calls for the same ask at the same time both find no match and both append, so the results file can hold the same ask hash twice and the shadow trial counts it twice.
- Fix: Take an exclusive flock on the handle before the read, as the ledger code does with its lock file.
- Orchestrator check: decide_commands.py:944-954 opens the results file, reads it, checks for the ask hash and writes, with no flock or lock file, so two calls at the same moment can both append the same ask hash. Low because nothing in the repository shows two shadow-record calls for one ask running at once.

### cli L3. asked_code reads and validates the whole destination ledger once per relayed ask
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decision_ingest.py:221` (performance)
- Evidence:
```python
for event in read_source(dest).events:
```
- Why: The lookup of one ask's code parses every line of the source file, and the relay calls it once for each ask it sends. A sweep that relays several asks from one worktree re-reads the same file each time, and the file only grows.
- Fix: Read each destination once per relay pass and look the codes up from that result.
- Orchestrator check: decision_ingest.py:221 runs read_source(dest) over the whole file for one ask, and relay.py:598-617 calls asked_code once per row inside the send loop with no cache. The same loop also re-reads the asks store per row (relay.py:613), so this is the existing pattern, not a new cost.

### cli L4. The transcript cursor never drops entries for transcripts that are gone, and the whole file is rewritten for each changed transcript
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decision_ingest.py:1075` (performance)
- Evidence:
```python
return {k: v for k, v in listed.items() if _entry_ok(v)}
```
- Why: Every valid entry is loaded and kept, and nothing removes an entry whose transcript no longer exists, so decision-cursor.json grows with every session a project ever had. The save at lines 1234 to 1235 rewrites the full file once per changed transcript in a sweep, so the cost of a sweep grows with the project's history.
- Fix: Drop entries whose transcript path no longer exists when loading, and save once at the end of a pass.
- Orchestrator check: decision_ingest.py:1067-1075 loads every valid entry and the only writes to self.entries are the load at 1120 and the set at 1218; nothing removes an entry for a transcript that is gone. Lines 1234-1235 call _save, which rewrites the whole file (1077-1083), once for each transcript whose entry changed.

### cli L5. Acknowledgement offsets from before a repair stay in force after the file shrinks
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decision_store.py:522` (data-integrity)
- Evidence:
```python
if p.offset in torn or any(low <= p.offset < high for low, high in repaired)
```
- Why: A damaged line counts as acknowledged when its byte offset equals the offset of a flagged torn_tail event or lies between a repaired event's valid_bytes and that event's own offset. Repair replays earlier flagged and repaired events into the rewritten, shorter file, and their recorded offsets describe the file as it was before the repair. A later bad line that lands on one of those old offsets is then reported as covered and never shows as damage. It needs an exact byte coincidence, so it is rare, but it hides damage in an append-only evidence file.
- Fix: Bind an acknowledgement to the damaged line (for example a hash of its bytes) or drop replayed acknowledgements whose range is before the new valid_bytes.
- Orchestrator check: Only half of the claim holds. decision_store.py:1187-1199 replays later valid lines unchanged, including a flagged torn_tail line whose 'offset' describes the file before the repair, and line 522 covers any later bad line that starts at exactly that byte. The repaired-range half does not hide later damage: a replayed repaired line's range ends at its own new offset (line 516), and every later line starts after it. Needs an exact byte coincidence.

### cli L6. Generated config uses report mode and depth words the report module rejects
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/auto_config.py:28` (api-contract)
- Evidence:
```python
report_mode: str = "full"  # "summary", "full", "verbose"
```
- Why: report_depth.parse_depth accepts only summary, standard and detailed (lines 25-27) and raises ValueError for the generated default 'full'. The config's depth field uses a third vocabulary (surface, standard, deep). No code maps one to the other.
- Fix: Use the ReportDepth values in AuditConfig.
- Orchestrator check: src/superclaude/cli/audit/auto_config.py:27-28 and 88 use 'full' and surface/standard/deep, while report_depth.py:22-39 accepts only summary, standard and detailed. The ValueError is hypothetical: a grep shows report_mode is read nowhere outside auto_config.py and parse_depth has no caller, so the two vocabularies never meet today.

### cli L7. Negative batch size silently drops every file
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/batch_decomposer.py:176` (correctness)
- Evidence:
```python
for i in range(0, len(seg_files), max_batch_size):
```
- Why: max_batch_size comes from a config file read without validation (auto_config.from_dict). A negative value gives an empty range, so the manifest has total_files set but no batches; zero raises a bare ValueError from range.
- Fix: Raise a clear error when max_batch_size is below 1.
- Orchestrator check: src/superclaude/cli/audit/batch_decomposer.py:176 gives an empty range for a negative max_batch_size and raises ValueError for zero, with no check in 145-169. The stated route from the config file is not established: nothing under src/superclaude passes AuditConfig.batch_size to decompose (the only caller, dry_run.py:69-73, forwards its own argument).

### cli L8. max_retries is the attempt count, and zero means the batch never runs and None is returned
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/batch_retry.py:108` (correctness)
- Evidence:
```python
for attempt in range(1, self._max_retries + 1):
```
- Why: With the default of 2 the batch is tried twice, which is one retry. With max_retries=0 the loop body never runs, the batch is marked FAILED with 'Unknown failure' without being executed, and the function returns None despite its BatchResult return type.
- Fix: Loop over range(max_retries + 1) or rename the parameter to max_attempts and reject values below 1.
- Orchestrator check: src/superclaude/cli/audit/batch_retry.py:108 runs range(1, max_retries + 1), so 2 means two attempts in total; with 0 the loop is skipped, lines 127-135 mark the batch FAILED with 'Unknown failure' and return None. The module docstring at line 7 does say 'attempts', so only the method docstring at line 92 is misleading.

### cli L9. Per-phase limits are stored but never enforced, and re-registering a phase loses its count
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/budget.py:181` (api-contract)
- Evidence:
```python
self._phases[phase] = PhaseConsumption(phase=phase, limit=phase_limit)
```
- Why: The module header promises per-phase tracking with threshold enforcement, but _evaluate_enforcement looks only at the total. Calling register_phase for a phase that already has usage replaces its record with zero tokens while the total keeps the old amount, so the per-phase figures stop adding up.
- Fix: Keep the existing record when the phase is already registered, and either enforce the phase limit in record or drop the claim.
- Orchestrator check: src/superclaude/cli/audit/budget.py:211-219 compares only total use with the thresholds; the per-phase limit stored at 180-181 is used only for the reported utilization. register_phase (181) replaces the record, but record() calls it only for an unknown phase (188-189), so the lost count needs a caller that re-registers a phase by hand.

### cli L10. activate_up_to with a protected target activates every remaining level
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/audit/budget.py:332` (correctness)
- Evidence:
```python
for level in self._effective_order:
```
- Why: The loop stops only when it meets target_level, but a protected level is removed from _effective_order. Asking to degrade up to a protected level therefore runs to the end and turns on everything through 'minimum viable report'.
- Fix: Stop at the target's position in the default order, or return early when the target is protected.
- Orchestrator check: src/superclaude/cli/audit/budget.py:332-347 breaks only on level == target_level, and a protected level is left out of _effective_order (273-278), so a protected target activates every remaining level. A grep finds no caller of activate_up_to under src/superclaude.

