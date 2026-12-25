**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 7 of 17. The auggie pass did not run.**

### cli L166. Schema accepts inline target kinds that the code treats as file paths
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/schema.py:279` (api-contract)
- Evidence:
```python
"enum": ["file", "inline_text", "inline_bytes_b64"],
```
- Why: A spec with target.kind 'inline_text' passes validation, but preflight and prompt assembly always read target.path from disk and never look at kind. The inline text is used as a file name and the job fails with 'target.path is not readable', or reads an unrelated file with that name.
- Fix: Remove the two inline kinds from the schema until they are implemented, or implement them in the target loader.
- Orchestrator check: schema.py:279 accepts inline_text and inline_bytes_b64, but a search of preflight.py and dispatch.py finds no read of target.kind; preflight.py:1774 and commands.py:1049 always treat target.path as a file path, so an inline spec fails as an unreadable target or reads a same-named file.

### cli L167. kill and attach refuse to work from inside any tmux session
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/tmux.py:105` (api-contract)
- Evidence:
```python
return "TMUX" not in os.environ
```
- Why: is_tmux_available returns False whenever the TMUX variable is set, and kill_cmd (commands.py line 4087) and the detached launcher exit with a usage error on that result. Killing a session or starting a detached one works fine from inside tmux, so an operator who works in tmux cannot stop a running job with 'swarm kill' at all. tmux.kill's own docstring says it only fails when tmux is not installed.
- Fix: Use the nested-session check only for attach; for kill and detached launch check only that the tmux program exists.
- Orchestrator check: tmux.py:105 returns False whenever TMUX is set, and kill_cmd (commands.py:4087-4094) and the detached launcher (1278-1285) exit with a usage error on that result; tmux.kill's own docstring (tmux.py:204) names only a missing tmux. Lowered to low because the command documents this limit itself: the kill_cmd docstring at 4068-4071 and the comment at 3944 list a nested tmux session as a usage error, so it is a stated design choice with a real usability cost, not a hidden contract break.

### cli L168. Docstring says the token limit defaults to 4096 but the code default is 32768
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/transports/openai_compat.py:314` (docs)
- Evidence:
```python
max_tokens: int = 32768,
```
- Why: The class docstring (lines 299 to 303) states that max_tokens defaults to 4096 and explains why that value is safe. The constructor default is 32768, eight times higher, which changes the cost ceiling per call and can be rejected by models with a lower output limit.
- Fix: Correct the docstring or the default so they agree, and state the reason for the value that is kept.
- Orchestrator check: transports/openai_compat.py:299-303 says max_tokens defaults to 4096 and explains why that value is safe; the constructor default at line 314 is 32768.

### cli L169. Per-worker timeout is applied per network phase, not as a total time limit
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/transports/openai_compat.py:404` (correctness)
- Evidence:
```python
timeout=httpx.Timeout(float(effective_timeout)),
```
- Why: httpx.Timeout(n) gives connect, read, write and pool waits n seconds each, and the read limit restarts on every received chunk. The docstring calls this a per-call wall-clock budget that the phases share. A proxy that trickles keep-alive bytes can hold a worker far beyond timeout_sec, and dispatch has no outer deadline.
- Fix: Enforce a real deadline (for example a total-time check around the request or a streamed read with a monotonic cutoff) or correct the documentation.
- Orchestrator check: transports/openai_compat.py:404 passes httpx.Timeout(float(effective_timeout)); the installed httpx (.venv/lib/python3.11/site-packages/httpx/_config.py:127-130) gives connect, read, write and pool that full value each, so the docstring at 371-373 (one wall-clock budget shared by the phases) is wrong. dispatch.py:168-170 adds no outer deadline. The trickling-proxy scenario was not reproduced; it follows from the per-read timeout semantics.

### cli L170. Ask detection rescans the rest of the transcript for every record
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/asks.py:123` (performance)
- Evidence:
```python
if any(_is_human_reply(r) for r in records[last + 1 :]):
```
- Why: For each assistant record the code slices and scans all later records, and the same pattern repeats in the selection, dispatch and file ask detectors. For a long worker transcript with no human reply this is quadratic in the record count, on every tick.
- Fix: Walk the records once from the end, keeping the index of the last human reply and of the last assistant record.
- Orchestrator check: src/superclaude/cli/sweep/asks.py:118-125 scans records[last + 1:] twice for every assistant record with text, and the same slice-and-scan appears at asks.py:263, 675, 774 and 813. The records are only the bounded transcript tail, and a nearby person's reply ends the first scan early, so the cost is limited.

### cli L171. Stalled (proved) and fenced rules can never match
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/classify.py:296` (dead-code)
- Evidence:
```python
and orca.worker_done_seen is False
```
- Why: The only places worker_done_seen and fenced_evidence appear in the package are their defaults in models.py (None and unreadable) and these comparisons; no probe sets them. Rule 2 and the fenced rule are therefore unreachable, while the watcher's wake classes and the report's inspection table still carry both. The report does print that they are not observed in Phase 1, so this is known but unmarked in the code.
- Fix: Mark both rules as not reachable until a probe fills the fields, or remove them and the two fields until that probe exists.
- Orchestrator check: A search of src/superclaude finds worker_done_seen and fenced_evidence only as defaults at src/superclaude/cli/sweep/models.py:225-226 and as comparisons at src/superclaude/cli/sweep/classify.py:296-297, 304 and 365; neither OrcaObservation construction in probes.py (709, 2682) sets them, so the stalled branch at classify.py:294-302 and the fenced rule at 363-367 cannot match. src/superclaude/cli/sweep/report.py:99-102 and coord_watch/observation.py:10 already say so.

### cli L172. Ledger build indexes Run rows without checking their shape or id
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/ledger.py:171` (correctness)
- Evidence:
```python
run_id = run["id"]
```
- Why: The shared run-list reader passes rows through even when they are not objects or have no string id, yet decide and build_ledger call run.get and run["id"] on every row, so one malformed row ends `sweep ledger` with a traceback instead of the OrcaFailure exit the command documents. The id is also never matched against RUN_ID_RE before it is put in an Orca argv and written to the ledger, while read_ledger rejects the whole file when any id fails that pattern, so the builder can write a ledger its own reader refuses.
- Fix: Validate each Run row once at the top of build_ledger (object, string id matching RUN_ID_RE) and raise OrcaFailure or skip the row with a count.
- Orchestrator check: src/superclaude/cli/engine/orca.py:71-94 keeps rows that are not objects or have no string id, and src/superclaude/cli/sweep/ledger.py:75-76, 171 and 496-499 call run.get and run["id"] on every row with no shape or RUN_ID_RE check, while ledger_command (ledger.py:804) catches only OrcaFailure and Implausible and read_ledger (ledger.py:597-598) rejects the whole file on one bad id. Lowered from medium because it only fires if Orca returns a malformed Run row, which nothing in the repository shows happening.

### cli L173. Ledger Orca call catches two exception types only
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/ledger.py:254` (error-handling)
- Evidence:
```python
except FileNotFoundError:
```
- Why: _call turns a missing binary and a timeout into OrcaFailure, but any other OSError from starting the process (permission denied, exec format error) escapes. ledger_command catches only OrcaFailure and Implausible, so the user gets a traceback and exit 1 instead of the documented failure message.
- Fix: Catch OSError in _call and raise OrcaFailure with the error name.
- Orchestrator check: src/superclaude/cli/sweep/ledger.py:252-259 catches only FileNotFoundError and TimeoutExpired around the runner, _fetch_runs (ledger.py:439-452) does the same, and ledger_command (ledger.py:802-805) catches only OrcaFailure and Implausible, so another OSError from subprocess.run in src/superclaude/cli/engine/orca.py:134 ends in a traceback. Rare in practice because shutil.which only returns executable files.

### cli L174. One serial Orca call per Run ever kept on every ledger build
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/ledger.py:499` (performance)
- Evidence:
```python
_call(runner, ["orchestration", "task-list", "--run", run["id"], "--json"]),
```
- Why: build_ledger runs a task-list subprocess for every non-legacy Run and a worker-list for most of them, one after another, each with its own 30 second timeout. The module's own header says Orca keeps every Run for ever, so the cost of a build grows without limit as the project ages.
- Fix: Skip Runs that the previous ledger already settled as out and that are older than a cutoff, or cap the number of per-Run calls and report the rest as not read.
- Orchestrator check: src/superclaude/cli/sweep/ledger.py:497-515 runs one task-list call per non-legacy Run and one worker-list call for each Run not already kept, serially, and _date_entry (ledger.py:402-404) fetches workers for the other kept Runs. "Without limit" is overstated: src/superclaude/cli/engine/orca.py:23 and 86-88 fail the read above 20 pages of 100 Runs, so the ceiling is about 2000 Runs.

### cli L175. One repository name is hardcoded in installed package code
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/pr_source.py:28` (anti-pattern)
- Evidence:
```python
WATCHED_REPO = "ironbellyorg/ironclaude"
```
- Why: The package is installed and run in other projects, where this constant makes the pull request source permanently unscanned and the report's issue links always null. The same literal is repeated in report.py.
- Fix: Read the allowed repositories from one configuration value, with this repository as the default.
- Orchestrator check: src/superclaude/cli/sweep/pr_source.py:28 and 91-92 mark the pull request source unscanned for any other origin, and src/superclaude/cli/sweep/report.py:897 and 921-925 give a null issue URL for any other repository (the issue number is still reported). The module docstring (pr_source.py:4) states this as intended, and the same literal is hardcoded across other cli packages.

### cli L176. One timeout value reused for several git calls of a worktree read
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/probes.py:2164` (performance)
- Evidence:
```python
timeout = budget.call_timeout()
```
- Why: The timeout is taken once and then passed to the config read and the ls-files call inside _filter_blocks_status and to git status, so one budget check can cover several full per-call timeouts. With many slow worktrees the 90 second scan budget can be overrun by a multiple of the per-call limit, unlike pr_source.read, which asks the budget again before each call.
- Fix: Call budget.call_timeout() before each git call, as pr_source.read does.
- Orchestrator check: src/superclaude/cli/sweep/probes.py:2164 takes one timeout and passes it to _filter_blocks_status (config read at 1681, ls-files at 1686, plus a further full window for the attribute walk at 1694) and to git status at 2174, so one budget check can cover up to four per-call windows; src/superclaude/cli/sweep/pr_source.py:80 and 93 ask the budget again before each call.

### cli L177. Every transcript file of each project folder is read on every tick
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/probes.py:3368` (performance)
- Evidence:
```python
for file_name in files:
```
- Why: The loop reads the tail of every .jsonl file in the folder, with no check of the file's modification time against the sweep window before the read. Project folders only grow, so the only limit is the time budget, and when that is spent the remaining files become unscanned sources and ask coverage turns incomplete.
- Fix: Stat each file first and skip (as a named, counted outcome) files not modified inside the window plus a margin.
- Orchestrator check: src/superclaude/cli/sweep/probes.py:3355-3383 lists every .jsonl file of the folder and calls _transcript on each; _transcript (probes.py:1444-1468) reads the modification time but reads the file tail regardless, and the only stop is budget.spent() at 3370, which records the remaining files as unscanned.

### cli L178. Vocabulary module names users that do not import it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/vocabulary.py:4` (dead-code)
- Evidence:
```python
- obligation_scanner.py: detection patterns for scaffold/discharge matching
```
- Why: The module text says two other modules use it. A search of src found no import of the module or its names, so the stated single source of truth is not used by anything and can drift from the real patterns.
- Fix: Delete the module or make the named modules import it.
- Orchestrator check: src/superclaude/cli/vocabulary.py:3-5 names two user modules, but a search of src, tests, scripts, plugins and .github for the module path, import forms and its four public names found them only inside vocabulary.py itself; not even a test imports it.

### cli N1. The check command's size cap counts characters, not bytes
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/commands.py:293` (naming)
- Evidence:
```python
raw = sys.stdin.read(CHECK_MAX_BYTES + 1)
```
- Why: sys.stdin is a text stream, so read(n) and len(raw) count characters. The constant is named in bytes, and input with multi-byte characters can be up to four times the stated size before it is refused.
- Fix: Read from sys.stdin.buffer and decode, or rename the constant.
- Orchestrator check: asks/commands.py:293-296 reads sys.stdin (a text stream) with read(CHECK_MAX_BYTES + 1) and compares len(raw) to CHECK_MAX_BYTES, so the cap counts characters although the constant is named in bytes.

### cli N2. Comments cite line numbers that no longer match the code
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/asks/decision_ingest.py:729` (docs)
- Evidence:
```python
CURSOR_FOLDER = "asks"  # the asks module's folder under engine_dir (asks/module.py:224)
```
- Why: The asks module is registered with name="asks" at asks/module.py line 437, not 224; the same stale reference is in the module docstring at line 50, and line 13 cites relay.py lines 166 to 183. Line references in comments go stale with every edit of the cited file.
- Fix: Name the symbol instead of the line number.
- Orchestrator check: decision_ingest.py:729 and :50 cite asks/module.py:224, which is 'ledger |= self._forward(...)'; name="asks" is at module.py:437. decision_ingest.py:13 cites relay.py:166-183 for own_project_asks, and those lines hold the expired-row code and _project_key instead.

### cli N3. Candidate fields agree_count and last_obs_id are written once and never updated
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/coord_watch/changes.py:331` (dead-code)
- Evidence:
```python
"agree_count": 1,
```
- Why: agree_count is never read or incremented, and last_obs_id always equals first_obs_at, so the comparison against it in confirmed() adds nothing beyond the hysteresis test. The stored state suggests an agreement counter that does not exist.
- Fix: Remove both fields (keeping the state validator in step) or update them on each agreeing observation.
- Orchestrator check: A search of src/superclaude finds agree_count only where it is written at src/superclaude/cli/coord_watch/changes.py:331, and last_obs_id written only at 332 with the same value as first_obs_at and read only at 321, so the comparison adds nothing beyond the hysteresis test at 322. src/superclaude/cli/coord_watch/state.py:143 still requires last_obs_id in a saved file.

### cli N4. Workspace tick reports nothing_due when projects failed or were skipped
- Severity: **nit** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/engine/cli.py:62` (error-handling)
- Evidence:
```python
"ran" if any(p.status == "ran" for p in result.projects) else "nothing_due"
```
- Why: The overall status word is nothing_due whenever no project ran, including when every project's controller failed or was skipped for overlap. A caller or cron wrapper that reads only the top-level status cannot tell a healthy idle tick from a tick in which nothing worked.
- Fix: Use a distinct overall word (or a non-zero exit) when any project status is a failure.
- Orchestrator check: src/superclaude/cli/engine/cli.py:60-63 prints nothing_due whenever no project ran, including controller_failed and skipped_overlap projects. The stated consequence is overstated: cli.py:82-86 exits 1 and prints the error names when a controller failed, and each project's own status is in the same JSON, so only the top-level word is misleading.

### cli N5. Stale comments in commands.py describe an earlier milestone
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/eval/commands.py:662` (docs)
- Evidence:
```python
only ships ``suite.schema.json`` and an ``__init__.py``; built-in
```
- Why: The suites directory now ships 17 manifests. The --check-coverage help still says the full gate lands in a later milestone although it runs and can exit 2, and the doctor docstring's exit code list omits that case.
- Fix: Update the docstring and the --check-coverage help text.
- Orchestrator check: commands.py:661-663 says the suites directory ships only the schema and __init__.py while 17 manifests exist; the --check-coverage help at 786-787 says the full gate lands later although 884-888 runs it and 922-927 exits 2, and the doctor docstring's exit list at 834-845 omits that case.

### cli N6. The re-read text says 3 reserved calls; the constant is 4 and paging can need more
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/issue_watch/cycle.py:1793` (docs)
- Evidence:
```python
"""FR-011: G7, G3' and G6' with the 3 reserved calls.
```
- Why: The re-read makes four kinds of call (issue, label events, Approved field events, Project items) and RESERVED_CALLS is 4. Each paged read can also take more than one call, so an issue with more than 100 events cannot finish the re-read inside the reserve once the shared budget is used up.
- Fix: Update the sentence to name the four calls and the paging limit.
- Orchestrator check: cycle.py:1793 says '3 reserved calls', but _revalidate makes four reads (reread at 1799, label events and Approved field events through _events at 1461-1482, Project items at 1830) and github.py:56-57 sets RESERVED_CALLS to 4 and names those four.

### cli N7. Comment gives a key range that does not exist
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/recommend/prompts.py:23` (docs)
- Evidence:
```python
# are eval-backed (iteration-1 evals 1,2,3,6); keys 5-10 are surface-derived
```
- Why: The table below the comment has nine keys, so there is no key 10. A reader cannot tell which rows the comment means.
- Fix: Correct the range.
- Orchestrator check: src/superclaude/cli/recommend/prompts.py:22-23 says keys 5-10, but the tuple at lines 28-38 has nine entries, so the surface-derived keys are 5 to 9.

### cli N8. Unreachable branch in the missing-contract reason
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/reflect/contract.py:173` (dead-code)
- Evidence:
```python
reason = "child-crash" if child_rc != 0 else "contract-missing"
```
- Why: Every non-zero child_rc already returned at lines 160-171, so the child-crash arm here can never be taken.
- Fix: Use the literal "contract-missing".
- Orchestrator check: contract.py:168-171 returns for every non-zero child_rc, so at contract.py:173 child_rc is always 0 and the child-crash arm cannot be taken.

### cli N9. stage_limit accepts a boolean where the sibling number checks refuse one
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/contract.py:454` (correctness)
- Evidence:
```python
if limit != "none set" and not (isinstance(limit, (int, float)) and limit > 0):
```
- Why: True is an int in Python and is above 0, so stage_limit: true passes, while stage_timeout_s (line 145) and the timings checks (line 382) exclude bool explicitly.
- Fix: Add the same 'not isinstance(limit, bool)' test.
- Orchestrator check: contract.py:454 tests isinstance(limit, (int, float)) and limit > 0 with no bool exclusion, so true passes; contract.py:145 and 382 both exclude bool. No failure follows beyond accepting the value.

### cli N10. The comment says no study seat uses the orchestrator model, but nothing checks it
- Severity: **nit** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/review/decide/eval/decide_arm.py:61` (docs)
- Evidence:
```python
ORCHESTRATOR = "muse-spark-1.3"  # a model no seat of a study uses
```
- Why: The shipped tier file lists muse-spark-1.3 in tier2, so a panel seat can resolve to the same model that runs the session. Neither freeze nor Run refuses that, and _seat_row falls back to ORCHESTRATOR as the requested model of a seat with no rows, so a seat's evidence and the orchestrator's own calls could then name the same model. I could not verify how models.read_served tells them apart.
- Fix: Refuse, at freeze and at run start, a decide arm whose resolved seats include ORCHESTRATOR, or drop the claim from the comment.
- Orchestrator check: decide_arm.py:61 carries the comment, muse-spark-1.3 is in tier2 of the tier file (review-tiers.default.json:7), and ORCHESTRATOR is used only at decide_arm.py:248, 637, 639 and 700, none of them a check. Only the unenforced comment is established; the finding itself says it could not verify any wrong result when a seat and the orchestrator share the model.

### cli N11. Leftover placeholder helper and stale comments in the package init file
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/__init__.py:116` (dead-code)
- Evidence:
```python
def _not_yet_implemented(subcommand: str) -> None:
```
- Why: All eight subcommands are now real, so _not_yet_implemented and _PLACEHOLDER_EXIT_CODE are never called, and the comment block above still says each subcommand prints 'not yet implemented' and exits 2. The run_cmd docstring similarly still describes the output as a 'return-contract stub'.
- Fix: Remove the helper, the constant and the outdated comment text.
- Orchestrator check: __init__.py:113-122 defines _PLACEHOLDER_EXIT_CODE and _not_yet_implemented, which a search of src/ shows are never called; the comment at 102-105 still says each subcommand prints not yet implemented, while 125-154 registers the real commands. The run_cmd docstring at commands.py:1664 still calls the output a return-contract stub.

### cli N12. Log files are opened without an explicit text encoding
- Severity: **nit** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/swarm/logging_.py:155` (correctness)
- Evidence:
```python
with open(self.jsonl_path, "a") as jsonl_fh:
```
- Why: Both appends use the process locale encoding, while every reader in commands.py decodes the files as UTF-8. Under a C or POSIX locale, a Markdown line with a non-ASCII payload value (for example a model label) raises UnicodeEncodeError inside a worker thread after the JSON line was already written, so the two logs drift and the worker result is replaced by a synthetic proxy_error.
- Fix: Open both files with encoding="utf-8".
- Orchestrator check: logging_.py:155 and 157 open both files without an encoding while readers decode as UTF-8 (commands.py:3426), so the mismatch is real. The stated trigger is wrong: the project requires Python 3.10 or later (pyproject.toml:16), where a C or POSIX locale switches Python to UTF-8 by default, so the failure needs a non-UTF-8 locale such as Latin-1. Severity lowered for that overstatement.

### cli N13. Fallback evidence text names eight rules; there are more now
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/classify.py:611` (docs)
- Evidence:
```python
evidence = f"no rule 1 to 8 matched ({seen}; person_started {row.person_started})"
```
- Why: The rule list now holds more than eight rules before the fallback (the terminal ask and silent rules were added), so the text printed in every could-not-determine row is out of date.
- Fix: Say "no earlier rule matched" or derive the count from the rule list.
- Orchestrator check: src/superclaude/cli/sweep/classify.py:617-629 lists ten rules before the fallback while line 611 prints "no rule 1 to 8 matched". The numbers follow the design's eight numbered rules (the comment at 612 calls the finished rule "rule 6"), so the text is stale only by the two added, unnumbered rules terminal_ask and silent.

### cli N14. Watcher contract list omits the lifecycle field the watcher reads
- Severity: **nit** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/contract.py:50` (docs)
- Evidence:
```python
WATCH_CONSUMED_FIELDS = (
```
- Why: The list is described as the paths the change watcher reads and a test pins each name against report.to_json. It lists detail.dimensions.result and progress but not detail.dimensions.lifecycle, which coord_watch/observation.py reads for its settled logic, so renaming or dropping that key would pass the contract test and silently change the watcher.
- Fix: Add rows[].detail.dimensions.lifecycle to WATCH_CONSUMED_FIELDS.
- Orchestrator check: src/superclaude/cli/sweep/contract.py:50-68 lacks rows[].detail.dimensions.lifecycle although src/superclaude/cli/coord_watch/observation.py:234 reads it. The claim that a rename would pass the contract test is wrong: tests/sweep/test_watch_contract.py:156-173 pins that path separately against the real payload, so only the list and its comment are incomplete.

### cli N15. Quadratic identity scan to list removed workers
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/cli/sweep/probes.py:2498` (performance)
- Evidence:
```python
removed = [w for w in workers if not any(w is a for a in admitted)]
```
- Why: Each worker is compared against every admitted worker, which is quadratic in the worker count of a Run. With the paging cap this can be millions of comparisons for one Run.
- Fix: Build a set of id(a) for the admitted rows and test membership.
- Orchestrator check: src/superclaude/cli/sweep/probes.py:2498 compares each worker against every admitted worker by identity, which is quadratic in the worker count of one Run. The comparisons are cheap identity tests, so the cost is small next to the Orca calls around it.

### cli: cross-cutting observations (not tied to one line; NOT re-checked by a second agent)
- **The whole cli/audit package is imported only by tests** (dead-code, reviewer grade medium): A search of the repository for 'superclaude.cli.audit' and 'cli/audit' finds only two imports inside the package itself, tests under tests/audit and a few docs. No command, pipeline step, skill or script calls run_wiring_analysis, run_reachability_gate, classify_finding or any other entry point. About 9,000 lines in 42 modules ship in the package without a production caller, which is also why the cross-module mismatches below were never noticed. Fix: Decide whether the package is to be wired into a command or removed; until then every audit finding in this file has no production impact, and the gates named in its docstrings give no protection. Files: `src/superclaude/cli/audit/__init__.py`, `src/superclaude/cli/audit/wiring_gate.py`, `src/superclaude/cli/audit/reachability.py`, `src/superclaude/cli/audit/tool_orchestrator.py`, `src/superclaude/cli/audit/classification.py`
- **Audit modules were written one by one and do not agree with each other** (architecture, reviewer grade medium): There is no orchestrator that joins the pieces, and several joins cannot work as written: resume expects phase-prefixed batch ids the decomposer does not make, the generated config uses report words the report module rejects, the completeness check wants sections no renderer emits, the dynamic-import target set is never filled, the anti-lazy guard only sets a reanalysis flag nothing reads, and the wiring failure_reason is never emitted. Each module has passing unit tests because each is tested alone. Fix: Add one end-to-end test that runs profile, decompose, classify, consolidate, validate and render on a small fixture tree; it would expose most of these at once. Files: `src/superclaude/cli/audit/resume.py`, `src/superclaude/cli/audit/batch_decomposer.py`, `src/superclaude/cli/audit/auto_config.py`, `src/superclaude/cli/audit/report_depth.py`, `src/superclaude/cli/audit/report_completeness.py`, `src/superclaude/cli/audit/dynamic_imports.py`, `src/superclaude/cli/audit/anti_lazy.py`, `src/superclaude/cli/audit/wiring_gate.py`
- **Heuristics across the audit package rely on bare substring tests** (anti-pattern, reviewer grade medium): Evidence strings, module names, file stems and path patterns are all compared with `x in y`. The same fault produces wrong answers in at least eight modules: negated evidence counted as positive, short module names never orphaned, common stems linked to every file, files placed in the wrong domain. Decisions as weighty as DELETE rest on these tests. Fix: Pass structured evidence (kind plus count) between modules and compare names on path or dotted components. Files: `src/superclaude/cli/audit/escalation.py`, `src/superclaude/cli/audit/tiered_keep.py`, `src/superclaude/cli/audit/filetype_rules.py`, `src/superclaude/cli/audit/wiring_gate.py`, `src/superclaude/cli/audit/dependency_graph.py`, `src/superclaude/cli/audit/profile_generator.py`, `src/superclaude/cli/audit/profiler.py`, `src/superclaude/cli/audit/dead_code.py`
- **Three separate secret-pattern lists exist** (architecture, reviewer grade low): secrets.py states it is a copy of a list in scripts/worktree_cleanup.py kept equal by a test; credential_scanner.py holds a third, older and narrower list that no test compares. A token form added to one is not caught by the other. Fix: Make credential_scanner import the evidence list, or delete it with the rest of the unused package. Files: `src/superclaude/cli/evidence/secrets.py`, `src/superclaude/cli/audit/credential_scanner.py`
- **Reflect gate behaviour differs between the code path tests exercise and the one production runs** (tests, reviewer grade medium): The runner picks its route by checking whether ClaudeProcess is the real class. Tests that patch it cover the /sc:reflect launch, the fix loop and the halted verdicts; production always takes the ensemble route, where those parts cannot run. The fix loop, the halted verdict and promotion are therefore tested behaviour that users never get, and the tmux path (dry-run leak, stale sentinel) has gaps of the same kind. Fix: Select the route with an explicit config field and add tests that run the command through the stub transport with --fix, --dry-run and --tmux. Files: `src/superclaude/cli/reflect/runner.py`, `src/superclaude/cli/reflect/ensemble.py`, `src/superclaude/cli/reflect/commands.py`
- **The real execution stack is built and exported but not connected to eval run** (architecture, reviewer grade medium): No production code constructs ClaudeProcessAdapter, PtyDriver, PtyStream or RetryOncePolicy, calls Expect.from_mapping, or builds an EvalResult; eval run uses a null executor and an empty expect list. About 2,500 lines are exercised only by unit tests with stand-ins, which is how several defects listed above (log never written, timeout multiplier ignored, environment replaced, split escape sequences) stayed invisible. Fix: Either wire one end-to-end path (non-interactive ClaudeProcessAdapter plus Expect.from_mapping is the shortest) with an integration test that uses the real HomeIsolation, or mark the command as preview in its help and output. Files: `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/claude_process.py`, `src/superclaude/cli/eval/pty_driver.py`, `src/superclaude/cli/eval/pty_stream.py`, `src/superclaude/cli/eval/expect.py`, `src/superclaude/cli/eval/retry.py`, `src/superclaude/cli/eval/models.py`
- **Manifest fields are validated by the schema but ignored at run time** (api-contract, reviewer grade medium): defaults (per_eval_timeout_sec, keep_home_on_success, capture_tty), isolation (home_strategy, seed_state), inputs, expects, parameterize row values, required_binaries and optional_capabilities are loaded and echoed by eval describe, but no code acts on them. Parameterized entries expand into copies that all carry every row with no binding to their own row. Authors get no signal that what they wrote is inert. Fix: Implement the fields that the shipped suites rely on, and have the loader warn for fields that are accepted but not yet honoured. Files: `src/superclaude/cli/eval/loader.py`, `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/suites/suite.schema.json`
- **Docstrings carry roadmap history and promises that the code no longer matches** (docs, reviewer grade low): Many docstrings describe future wiring as if present (the orchestrator serializing spawns, workers raising KeyboardInterrupt, error tags reaching outcome artifacts, an explicit --output-dir bypassing the layout module, the CLI catching ReporterContractViolation). Roughly half of each file is such prose, and several statements are now false, which makes the comments an unreliable guide to behaviour. Fix: Trim docstrings to current behaviour and move milestone history to the release notes. Files: `src/superclaude/cli/eval/runner.py`, `src/superclaude/cli/eval/orchestrator.py`, `src/superclaude/cli/eval/isolation.py`, `src/superclaude/cli/eval/hook_adapter.py`, `src/superclaude/cli/eval/artifact_layout.py`, `src/superclaude/cli/eval/claude_process.py`
- **Modules reach into each other's private names** (coupling, reviewer grade low): reads.py imports eight underscore names from issue_watch.github, handoff.py imports _Guard, _now, _fsync_dir and four patterns from approval_record, the pipeline cli calls approval_record._now, generate and repo_init import github._repo_arg, dispatch imports generate._projects and cycle reads launch._ORCA_CLIS. A rename or behaviour change of any of these helpers breaks another package with no public contract to warn about it. Fix: Give the shared helpers public names (or a small shared module) and import those. Files: `src/superclaude/cli/issue_pipeline/reads.py`, `src/superclaude/cli/issue_pipeline/handoff.py`, `src/superclaude/cli/issue_pipeline/cli.py`, `src/superclaude/cli/issue_watch/generate.py`, `src/superclaude/cli/issue_watch/dispatch.py`, `src/superclaude/cli/issue_watch/repo_init.py`, `src/superclaude/cli/issue_watch/cycle.py`
- **The same identifier patterns are written many times with different rules** (anti-pattern, reviewer grade low): The login pattern exists in at least six files, the owner/name pattern in four and the Project id pattern in four. They do not agree: github.valid_repo refuses a name of '.' or '..' and a leading dash, while handoff._REPO and approval_record._REPOSITORY accept '../..' and '-x/y'; complete._PROJECT_ID has no length limit while cycle._PROJECT_ID stops at 64. None of the login patterns accepts an underscore, which managed-enterprise logins contain, so such an account as the signed-in user ends the cycle as login_invalid and as a commenter makes the pipeline comment read unreadable. Fix: Define each pattern once (predicates.py already serves as the import-free shared module) and import it everywhere. Files: `src/superclaude/cli/issue_watch/github.py`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/generate.py`, `src/superclaude/cli/issue_watch/defaults.py`, `src/superclaude/cli/issue_watch/repo_init.py`, `src/superclaude/cli/issue_pipeline/complete.py`, `src/superclaude/cli/issue_pipeline/handoff.py`, `src/superclaude/cli/issue_pipeline/approval_record.py`, `src/superclaude/cli/issue_pipeline/reads.py`
- **cycle.py holds six unrelated jobs in 3066 lines** (architecture, reviewer grade low): One file holds the config loader, the approvers file and cache code, the roster report, the poll cycle, the status report, the service-level numbers and the shadow-run verdict. The pipeline cli, discover, defaults, dispatch and first_run all import it for different parts, so any change to the cycle loads and risks all of them. Fix: Split out the config and approvers code and the three report functions into their own modules; keep the cycle class alone. Files: `src/superclaude/cli/issue_watch/cycle.py`
- **Small state files are written with a fixed temporary name and no flush to disk** (data-integrity, reviewer grade low): launch-prompts.json, rotation.json, account-rate-wait.json, the enabled config rewrite and the generated config are written to a fixed staging name and renamed without fsync, unlike dispatch.json and the approval rows. All run under a lock and most are best effort, so the practical risk is a lost or empty file after a power cut; for the enabled config that means a repository skipped as config_unreadable until a person repairs it. launch-prompts.json also grows by one entry per issue and is never pruned. Fix: Use the existing write_prepared_bytes helper for these files, at least for the config rewrite in first_run._enable. Files: `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/dispatch.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/generate.py`
- **Parsing of untrusted JSON catches different exception sets in different modules** (error-handling, reviewer grade low): Some json.loads call sites on worker or Orca controlled text catch (ValueError, RecursionError) and others in the same packages catch only ValueError, and numeric conversion of parsed values is not guarded against OverflowError. Each gap turns one hostile or damaged line into an unhandled exception. Fix: Put one shared safe-loads helper in the package and use it at every site that parses text the process did not write. Files: `src/superclaude/cli/asks/decision_record.py`, `src/superclaude/cli/asks/decision_store.py`, `src/superclaude/cli/asks/decision_ingest.py`, `src/superclaude/cli/observe/parse.py`, `src/superclaude/cli/observe/sweepfile.py`
- **The same small helpers are written several times with different guarantees** (architecture, reviewer grade low): There are five write-then-rename helpers (contract._write_atomic, calls.write_run_state, cases.write_text, runner_env.atomic_write, report._write). Only two sync the file to disk, and cases.write_text uses a fixed '<name>.tmp' that two processes would share. The duplicate-key JSON loader exists in contract.py and cases.py, _strings in leak.py and evidence.py, and secret patterns in cases.py and runner_env.py with different rules. Part of this is forced by the frozen-copy rule (scorer modules may import only the decide package), but the copies have already drifted. Fix: Put one atomic-write and one strict-JSON helper in a module inside the decide package that the frozen closure can hold, and use it everywhere. Files: `src/superclaude/cli/review/decide/contract.py`, `src/superclaude/cli/review/decide/eval/calls.py`, `src/superclaude/cli/review/decide/eval/cases.py`, `src/superclaude/cli/review/decide/eval/runner_env.py`, `src/superclaude/cli/review/decide/eval/report.py`, `src/superclaude/cli/review/decide/eval/leak.py`, `src/superclaude/cli/review/decide/eval/evidence.py`
- **Command entry points catch a fixed list of error classes, so other faults end as tracebacks** (error-handling, reviewer grade low): runner.guarded and case_audit_main catch RunnerError, FreezeError, CallsError and CaseError only. ValueError from decide_arm._case_request, proxy.ProxyError, evidence.EvidenceError, subprocess.TimeoutExpired or FileNotFoundError from _proc.run_readonly (cases._git, freeze._resolve_arm) and UnicodeDecodeError from read_pool all escape. The exit status is still 1, but the documented 'CODE: message' line is replaced by a traceback that may print private paths. Fix: Catch these classes at the command boundary and print a named code, or make them subclasses of one eval error base. Files: `src/superclaude/cli/review/decide/eval/runner.py`, `src/superclaude/cli/review/decide/eval/case_audit.py`, `src/superclaude/cli/review/decide/eval/freeze.py`, `src/superclaude/cli/review/decide/eval/cases.py`, `src/superclaude/cli/review/decide/eval/harvest.py`
- **Modules reach into each other's private names** (coupling, reviewer grade low): Examples: findings._ID and findings_v2._check_citation (card_convert, cluster), card_convert._snapshot_entries (cluster_cmd), cases._entry_text, _blocks, _role, _parse_iso, _secret_hit, _DN_RE, _PAIR_RE (harvest, leak), freeze._case_root (runner), and decide_arm.guarded_cli assigning contract.NOT_READY at run time. A rename or a change of meaning in one module breaks another without any public signature changing. Fix: Export the shared names without the underscore (or through __all__) and pass the switched-off set as a parameter instead of assigning a module global. Files: `src/superclaude/cli/review/card_convert.py`, `src/superclaude/cli/review/cluster.py`, `src/superclaude/cli/review/cluster_cmd.py`, `src/superclaude/cli/review/decide/eval/harvest.py`, `src/superclaude/cli/review/decide/eval/leak.py`, `src/superclaude/cli/review/decide/eval/runner.py`, `src/superclaude/cli/review/decide/eval/decide_arm.py`
- **Modules reach into each other's underscore-private helpers** (coupling, reviewer grade low): Names that start with an underscore are imported across module and package borders as if they were the public interface: quick._ref_text and quick._refuse_links, claims._write, claims._load, claims._block_dependents and claims._card_files, contract._write_atomic, contract._load and contract._grade_one, models._Lock and models._slot_info, cluster_cmd._read, _sidecar and _snapshot_files, evidence._models_module. A change to any of these 'private' helpers breaks callers that the name says do not exist, and quick.py has become the home of shared helpers for the full pipeline although it is the quick path. Fix: Move the shared helpers (reference lookup, symlink refusal, atomic JSON write, run-file load) into one small public module and import from there. Files: `src/superclaude/cli/review/decide/pipeline/claims.py`, `src/superclaude/cli/review/decide/pipeline/cards.py`, `src/superclaude/cli/review/decide/pipeline/run.py`, `src/superclaude/cli/review/decide/pipeline/record.py`, `src/superclaude/cli/review/decide/pipeline/quick.py`, `src/superclaude/cli/review/decide/pipeline/collision.py`, `src/superclaude/cli/review/verify_cmd.py`, `src/superclaude/cli/review/findings_v2.py`, `src/superclaude/cli/review/grader_eval/validity.py`
- **Production code depends on the evaluation package** (layering, reviewer grade low): pipeline/evidence.py, which every full Decide run uses, imports decide.eval._proc to call gh, while pipeline/models.py states that it imports nothing of the eval package. The grader evaluation in turn builds on decide.eval internals (Supervisor, evidence.capture, stats) whose files are hash-frozen for other studies, so a fix there invalidates a freeze elsewhere, and validity.py already has to patch two of evidence.capture's rules from outside. Fix: Move the read-only subprocess helper and the supervisor into a shared package that neither study freezes as its own scorer, and keep pipeline code free of eval imports. Files: `src/superclaude/cli/review/decide/pipeline/evidence.py`, `src/superclaude/cli/review/grader_eval/runner.py`, `src/superclaude/cli/review/grader_eval/validity.py`, `src/superclaude/cli/review/grader_eval/scoring.py`
- **Five separate atomic-write helpers and several plain writes of state files** (anti-pattern, reviewer grade low): ledger.save, manifest.save, models._publish, score._write_json and contract._write_atomic each implement write-then-rename with different guarantees (manifest.save and score._write_json do not fsync; two use a pid-named temporary opened in exclusive mode, which a leftover file from a killed process with the same pid would block). Other state files are written in place with no temporary at all: freeze.json, scores.json and shipping.json, pack.md and the views, precheck.json, the capture export and the merged report. Fix: Keep one atomic write helper (temporary from mkstemp, fsync, os.replace) and use it for every state and result file. Files: `src/superclaude/cli/review/ledger.py`, `src/superclaude/cli/review/manifest.py`, `src/superclaude/cli/review/decide/pipeline/models.py`, `src/superclaude/cli/review/decide/eval/score.py`, `src/superclaude/cli/review/decide/pipeline/render.py`, `src/superclaude/cli/review/grader_eval/freeze.py`, `src/superclaude/cli/review/grader_eval/scorecard.py`, `src/superclaude/cli/review/ledger_cmd.py`, `src/superclaude/cli/review/verify_cmd.py`
- **The roadmap analysis passes have no caller in the product, only in tests** (dead-code, reviewer grade low): A text search of src for run_combined_m2_pass, run_guard_analysis_pass, run_dataflow_tracing_pass and run_invariant_registry_pass finds them only in these modules and in the re-exports of pipeline/__init__.py; the only other Python files that name them are four test files under tests/pipeline. About 3,200 lines are imported on every `import superclaude.cli.pipeline` and kept green by tests, but no command runs them, which is why the defects listed above have had no visible effect. Dynamic imports would not show in a text search. Fix: Decide whether these passes will be wired into a command. If not, remove them and their tests; if yes, fix the ID, milestone and word-matching defects first. Files: `src/superclaude/cli/pipeline/combined_m2_pass.py`, `src/superclaude/cli/pipeline/invariant_pass.py`, `src/superclaude/cli/pipeline/guard_pass.py`, `src/superclaude/cli/pipeline/dataflow_pass.py`, `src/superclaude/cli/pipeline/dataflow_graph.py`, `src/superclaude/cli/pipeline/contract_extractor.py`, `src/superclaude/cli/pipeline/conflict_detector.py`, `src/superclaude/cli/pipeline/fmea_classifier.py`, `src/superclaude/cli/pipeline/fmea_domains.py`, `src/superclaude/cli/pipeline/fmea_promotion.py`, `src/superclaude/cli/pipeline/invariants.py`, `src/superclaude/cli/pipeline/mutation_inventory.py`
- **All detection in these passes rests on loose word and substring matching of free text** (anti-pattern, reviewer grade low): Variable references are tested with `var_lower in desc_lower` in three modules, so a variable named `id` or `count` matches `provide` or `account`. The contract extractor uses the variable name only for a 0.05 confidence bonus, so two variables in one description get the same extracted meaning, and the weak `X is Y` pattern reaches the 0.60 threshold exactly through that bonus. The results then drive hard outcomes: blocking release gate violations and a ValueError. Fix: Match variables as whole words, tie extracted meaning to the sentence that names the variable, and keep heuristic results advisory. Files: `src/superclaude/cli/pipeline/dataflow_graph.py`, `src/superclaude/cli/pipeline/mutation_inventory.py`, `src/superclaude/cli/pipeline/fmea_classifier.py`, `src/superclaude/cli/pipeline/fmea_domains.py`, `src/superclaude/cli/pipeline/contract_extractor.py`, `src/superclaude/cli/pipeline/conflict_detector.py`
- **Most of the pipeline package is used only by its tests** (dead-code, reviewer grade medium): Outside the package, production code imports only ClaudeProcess, GateCriteria, SemanticCheck and extract_frontmatter. The executor, the trailing gate, the diagnostic chain, the conflict review and all the analysis passes (FMEA, guard, invariant, data flow, contract and mutation modules, about 6,000 lines) had no importer outside the package in src, scripts, the Makefile, pyproject or the workflows. Several findings above are in code that nothing runs, and the code still costs review and test time. Fix: Decide whether the executor and the analysis passes are still planned; if not, remove them and keep the three used pieces. Files: `src/superclaude/cli/pipeline/__init__.py`, `src/superclaude/cli/pipeline/executor.py`, `src/superclaude/cli/pipeline/trailing_gate.py`, `src/superclaude/cli/pipeline/diagnostic_chain.py`, `src/superclaude/cli/pipeline/conflict_review.py`, `src/superclaude/cli/pipeline/combined_m2_pass.py`, `src/superclaude/cli/pipeline/validation_text.py`
- **Five atomic-write helpers and two backup namers with different guarantees** (anti-pattern, reviewer grade medium): Each helper differs on fsync, file mode and temporary name: one uses mkstemp and fsync, one writes 0600 with a fixed temporary name, one keeps neither the mode nor flushes. The two backup namers differ on collision handling. The permission and backup findings above come from the weaker copies. Fix: Keep one helper (the mkstemp and fsync one, with mode kept) and one backup namer, and use them everywhere. Files: `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/init_lite.py`, `src/superclaude/cli/contract.py`, `src/superclaude/cli/install_codegraph.py`, `src/superclaude/cli/recommend/cache.py`, `src/superclaude/cli/install_keep.py`
- **Installer copy loops are repeated with small drift** (anti-pattern, reviewer grade low): The same loop (list, skip or copy, collect installed, skipped and failed, build a message) is written out in each installer. The missing no-failures check in the skills installer is one result of the copies drifting, and the update command's missing error wrapper is another. Fix: Move the loop and the result message into one shared function. Files: `src/superclaude/cli/install_core.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/install_agents.py`, `src/superclaude/cli/install_templates.py`, `src/superclaude/cli/install_skills.py`, `src/superclaude/cli/install_user_setup.py`
- **Two ways of running external commands in the MCP installer** (architecture, reviewer grade medium): The older helper builds a string and runs it through the user's shell and prints the command's error output; the newer one runs an argument list in its own session and discards output because it can hold old secrets. Code paths that carry an API key still use the older helper. Fix: Move every call to the newer helper and delete the shell one. Files: `src/superclaude/cli/install_mcp.py`
- **Many fields the schema requires in a job spec have no effect at run time** (api-contract, reviewer grade medium): A search of commands, preflight, dispatch, normalize and reduce finds no reader for prompt.variables (custom meta.yaml variables are loaded but never substituted into the template), target.delimiters, runtime.on_completion.print_contract_to_stdout, runtime.log_level, output.atomic_write, output.emit_meta_sidecar, normalization.template_path, normalization.schema_version, normalization.on_parse_error.salvage, transport.base_url_env and transport.api_key_env. Operators can set them, validation passes, and behaviour does not change. Fix: For each field either implement it or drop it from the schema; at minimum warn at preflight when a non-default value is set for an ignored field. Files: `src/superclaude/cli/swarm/schema.py`, `src/superclaude/cli/swarm/commands.py`, `src/superclaude/cli/swarm/preflight.py`
- **Atomic file writing is implemented seven times with different guarantees** (architecture, reviewer grade low): atomic.write_prepared_bytes uses a unique temporary file and fsync. state.write_state (line 172), the detached snapshot writer (commands.py line 1331) and the killed-marker writer (commands.py line 3992) use a fixed '<name>.tmp' with no fsync, so two writers of the same file (for example 'swarm kill --output' and the running job both writing .swarm-state.json) share one temporary file and one can fail or publish the other's bytes. preflight has two more private copies and scaffold a third. Fix: Route every write through atomic.write_prepared_bytes. Files: `src/superclaude/cli/swarm/atomic.py`, `src/superclaude/cli/swarm/state.py`, `src/superclaude/cli/swarm/preflight.py`, `src/superclaude/cli/swarm/commands.py`
- **Module and function docstrings describe earlier development stages rather than current behaviour** (docs, reviewer grade low): Examples read in this session: the commands.py module docstring lists only validate and validate-lenses as implemented; run_cmd says the transport is passed as None and the output is a stub; dispatch.py says the retry loop 'lands in T03.09' although it is present; logging_.py names the files event-log.jsonl and event-log.md while the real names are execution-log.*; transports/__init__.py says dispatch uses ThreadPoolExecutor while dispatch.py forbids it. commands.py is 4312 lines, of which well over half is comment text of this kind, which hides the real control flow. Fix: Trim historical task narration from docstrings and keep only statements that are true of the current code. Files: `src/superclaude/cli/swarm/commands.py`, `src/superclaude/cli/swarm/dispatch.py`, `src/superclaude/cli/swarm/preflight.py`, `src/superclaude/cli/swarm/logging_.py`, `src/superclaude/cli/swarm/transports/__init__.py`
- **Transports created for a run are never closed** (resource-leak, reviewer grade low): _resolve_run_transport_factory builds one OpenAICompatTransport (each with its own httpx.Client) per model and caches them in a local dictionary; neither run_cmd nor the resume branch calls close. This is harmless for a one-shot command-line process but leaks connection pools for any caller that invokes these functions in a long-lived process. The cache is also filled from worker threads without a lock, so duplicate model names can create two clients and drop one. Fix: Return the cache alongside the factory and close every transport in a finally block after reduce. Files: `src/superclaude/cli/swarm/commands.py`, `src/superclaude/cli/swarm/transports/openai_compat.py`
- **Orca calling and paging logic is copied in four places** (architecture, reviewer grade low): Each file has its own call wrapper and its own worker or Run paging loop, with different page caps and different sets of caught exceptions, and several patterns and reason strings are copied between modules and kept equal only by tests. Fixes such as the exception handling in the ledger's _call have to be repeated in each copy. Fix: Move one call wrapper and one paging helper into engine/orca.py and have the other three use it. Files: `src/superclaude/cli/engine/orca.py`, `src/superclaude/cli/sweep/ledger.py`, `src/superclaude/cli/coord_standing/owned.py`, `src/superclaude/cli/sweep/probes.py`
- **probes.py is one 3,400 line module and the sweep and watcher import each other** (coupling, reviewer grade low): All subprocess, git, Orca, transcript and worktree reading lives in one file, which makes its allowlist rules hard to review as a unit. coord_watch imports the sweep, and sweep/inbox_source imports coord_watch.target inside a function to avoid the import cycle. Fix: Split probes.py by source (git, orca, transcripts) behind the same public names, and move the shared target lookup to the engine package. Files: `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/inbox_source.py`, `src/superclaude/cli/coord_watch/module.py`

## Area: src/superclaude (other Python packages, hooks, skill scripts)

Report: `.dev/audits/fable-auggie-review/src-python/REVIEW.md`. 157 findings.

### src-python H1. Launch-level guard only recognises the Orca program as orca, not as orca-ide
- Severity: **high** (reviewer grade high; claude reviewer + independent verifier agent + orchestrator's own read (both))
- File: `src/superclaude/hooks/scripts/launch-level-guard.sh:600` (security)
- Evidence:
```bash
orca)
```
- Why: The escape classifier matches the base name `orca` exactly, and the send/ask form check at line 645 is also written for `orca` only. The same package names `orca-ide` as the default Orca program (src/superclaude/cli/sweep/probes.py:68, src/superclaude/cli/engine/orca.py:107), and both programs are on PATH on this host. A governed session that runs `orca-ide worktree create --agent claude --prompt ...` or `orca-ide orchestration send --to <other> ...` gets no ESCAPE class, so it can start or message another agent outside its launch level.
- Fix: Match `orca | orca-ide` (and the base name of ORCA_CLI_COMMAND, as run-ledger-record.sh already does) in the case at line 600 and in LL_RE_CALL at line 645.
- Orchestrator check: launch-level-guard.sh:600 matches the base name orca exactly and the send/ask pattern at line 645 names only orca; a search of the file finds no orca-ide and no ORCA_CLI_COMMAND. src/superclaude/cli/sweep/probes.py:68 and cli/engine/orca.py:107 make orca-ide the default name, and both orca and orca-ide are on PATH on this host, so the standard program name passes with no ESCAPE class. Orchestrator's own read: launch-level-guard.sh:600 and 645 name only orca; the file holds no orca-ide; engine/orca.py:107 tries orca-ide first.

