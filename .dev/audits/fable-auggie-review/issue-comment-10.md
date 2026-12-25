**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 10 of 17. The auggie pass did not run.**

### src-python L51. A loop that counts into a variable nobody reads, forking once per file per domain
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:148` (dead-code)
- Evidence:
```bash
echo "$FILE_LIST" | while IFS= read -r file; do
```
- Why: The loop raises count inside a pipeline subshell and the value is never used; the next line counts again with grep. It still starts one subshell per file for each of the 8 domains, on top of the two further passes that do the same, so a 10,000 file repository pays roughly 240,000 forks.
- Fix: Delete lines 147 to 153, and classify the list once (one awk call or one loop that prints 'domain<TAB>path') and reuse that output for the counts and the batches.
- Orchestrator check: repo-inventory.sh:147-153 raises count inside a pipeline subshell and nothing reads it; line 155 counts again with grep. Each classify_domain call is a command substitution, run once per file per domain on lines 149, 155 and 170.

### src-python L52. A short pull request title makes every verdict and summary sentence be refused
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:236` (correctness)
- Evidence:
```bash
if [ -n "$title" ] && grep -qiF -- "$title" "$file"; then
```
- Why: The check refuses any text that contains the title as a substring, in any letter case, with no minimum length and no word boundary. A pull request titled 'Docs', 'Fix' or 'Update' makes almost every verdict file fail ('prefix', 'fixed', 'updated' all match), so the issue step ends 'escalated why=no_verdict' on every run and the issue can never be settled by the script; the --what sentence silently falls back to '<n> files changed.'.
- Fix: Apply the title rule only to titles of a minimum length (for example 12 characters or 3 words), or match whole words.
- Orchestrator check: settle.sh:236 refuses any text that holds the title as a case-blind substring with no minimum length; verdict_load (lines 630-632) and write_done (lines 796-798) use it, and cmd_issue (lines 905-907) ends 'escalated why=no_verdict' on a refusal. Lowered from medium: it needs a title of one short common word, and the result is an escalation to a person, not a wrong write. 'Almost every verdict file' is the reviewer's estimate, not something the code shows.

### src-python L53. The merger's profile name goes into the posted note without the text checks every other free text gets
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:799` (security)
- Evidence:
```bash
name=$(merger_name)
```
- Why: The comment on lines 226 and 227 says text a person wrote must never carry a closeout marker into a posted note, because a later run counts a marker on a comment by a trusted author. The profile name read on line 693 is text a person wrote, and it is placed in the closing note and the not-done note without text_refused, while the precedent step checks its whole body (line 1193). A profile name that holds '<!-- sc:closeout pr=N -->', a dash or a token-shaped string is therefore posted under the script's own trusted account. The merger already has write access, so this is a gap in the rule rather than a way to gain rights.
- Fix: Run the rendered note body through text_refused (minus the script's own marker line) before posting, as cmd_precedent does, and fall back to the login when the name is refused.
- Orchestrator check: settle.sh:686-700 reads the merger's profile name from GitHub and lines 799-806 and 816-822 pass it as NAME to post_note, which (lines 734-757) renders and posts with no text_refused call, while cmd_precedent checks its whole body on line 1193. As the finding says, the merger already has write access, so this is a gap in the script's own rule (lines 226-227), not a way to gain rights.

### src-python L54. --turns 0 returns every turn instead of none, and a null message field ends the parser with a traceback
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py:95` (correctness)
- Evidence:
```python
last = turns[-args.turns :]
```
- Why: turns[-0:] is the whole list, so --turns 0 prints the full session, the opposite of the bounded output the docstring promises; a negative value drops turns from the front. On line 52 and 53 a line whose JSON is not an object, or whose 'message' is null, raises AttributeError and the script exits with a traceback instead of skipping the line, as it does for lines that are not JSON. The file is also opened with the platform default encoding.
- Fix: Use turns[len(turns) - max(args.turns, 0):], skip events that are not dicts, read message with 'ev.get("message") or {}', and open with encoding='utf-8', errors='replace'.
- Orchestrator check: parse_session_log.py:95 slices turns[-args.turns:], which is the whole list for 0. A null message makes msg None on line 52 and line 53 raises AttributeError; a line whose JSON is not an object already fails on line 46, earlier than the finding says. Line 32 opens the file with the platform default encoding.

### src-python L55. Every git call has a fixed 10 second limit, including the full work tree snapshot
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:908` (performance)
- Evidence:
```python
timeout: float = 10,
```
- Why: _snapshot runs 'add -A' in a fresh private index (line 2111), which has no cached file times and so hashes every file of the work tree; 'status --untracked-files=all' and 'ls-tree -r' run under the same limit. In a large repository these pass 10 seconds, the runner returns its timeout code, and verify then always reports 'outside-unverified' while stage-plan and reconcile end with exit 69. No caller passes another limit and no option sets one. Not measured in this session.
- Fix: Give the snapshot and status calls a longer limit (or an environment override read once in vcs.py), and say 'timeout' in the lookup-failed message so the cause is visible.
- Orchestrator check: The limit is fixed: vcs_plan.py:908 defaults timeout to 10, line 1002 applies it to every call, and no make_runner call in vcs.py passes another value. Whether the snapshot calls on line 2111 really pass 10 seconds in a large repository depends on machine and repository size and was not measured, as the finding itself says. Line 1006 already records 'timeout' in last_stderr.

### src-python L56. The private index is made in the temporary folder without the 'not inside the work tree' check that the plan path applies
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:926` (correctness)
- Evidence:
```python
folder = tempfile.mkdtemp(prefix="vcs-index-")
```
- Why: plan_stage refuses to work when the temporary folder lies inside the work tree (lines 1500 to 1503). verify and reconcile reach _snapshot and _tree_with without passing that check. With TMPDIR set to an unignored folder of the checkout, the 'add -A' snapshot takes the helper's own vcs-index-*/index file into the tree, so the comparison of paths outside the commit set reports a change that is the helper's own file.
- Fix: Do the same check once in GitRunner.private_index and raise LookupFailed.
- Orchestrator check: vcs_plan.py:926 makes the private index folder with tempfile.mkdtemp and no check, while the temporary-folder-inside-the-work-tree check exists only in plan_stage (lines 1500-1503); _snapshot (lines 2108-2118) runs 'add -A' with that index and is reached from _outside (line 2152). The effect needs TMPDIR set to an unignored folder of the checkout and ends in a false 'outside-changed' report, never a silent pass.

### src-python L57. The q0-head file is used as a git revision without checking that it is a 40-character commit id
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:2661` (correctness)
- Evidence:
```python
q0 = text.strip() if text else None
```
- Why: For a boundary with no prepared attempt this text becomes the 'parent', and resolve-check passes it to 'merge-base --is-ancestor <parent> <head>' on line 2989. A file that holds a branch name or 'HEAD~1' is accepted as a revision, so the adopt answer can be offered against a moving or wrong parent. A value that starts with '-' is stopped by the allow-list, but as ForbiddenArgv, which vcs.py does not catch (line 767 catches only LookupFailed and OSError): the helper ends with a traceback and exit 1, outside its documented exit codes 0, 64 and 69.
- Fix: Accept the file only when it matches _SHA40 (treat anything else as unknown, which already fails closed), and map ForbiddenArgv to exit 69 in vcs.main.
- Orchestrator check: vcs_plan.py:2658-2661 takes the stripped text of the q0-head file with no check against _SHA40 (line 1558, used elsewhere on line 1629); resolve_check uses it as the parent on line 3100 and line 2989 passes it to merge-base. ForbiddenArgv (vcs_rules.py:68) derives from Exception and vcs.py:767 catches only LookupFailed and OSError, so a refused value ends in a traceback outside the exit codes of vcs.py:4-9. Lowered from medium: the file is written by the tooling itself, so a wrong value needs a faulty writer or a hand edit.

### src-python L58. A moved submodule is reported as clean because its status record is skipped
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py:185` (correctness)
- Evidence:
```python
if kind == "2":  # a rename or copy: the next record is the original path
```
- Why: A rename record carries the same submodule field as an ordinary record, but the whole record is dropped. The row then takes the default on line 241 (no status line means unchanged), so commit_changed, tracked_dirty and untracked_dirty read False for a submodule that was moved with git mv and has changes inside. The module docstring (lines 10 and 11) promises that a value that cannot be read is None, never a made-up clean state. The eligibility columns still refuse, because the gitlink of the new path is unknown, so only the displayed flags are wrong. The comment on line 188 also miscounts: a type 1 record has 8 fields before the path, as the code uses.
- Fix: Parse the submodule field of a type 2 record too (9 fields before the path) before skipping the original-path record.
- Orchestrator check: The code part holds: vcs_submodules.py:185-187 drops every type 2 record, and line 241 then defaults the three flags to False although lines 10-11 promise None for an unreadable value; the comment on line 188 says 9 fields before the path where the code on line 189 uses 8. Whether git status prints a type 2 record for a moved submodule is behaviour of git that no test or file in the repository settles.

### src-python L59. A marker left without its owner file can never be cleared by --clear-marker
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:511` (error-handling)
- Evidence:
```python
(loc.todo / MARKER / "owner").write_text(token + "\n", encoding="utf-8")
```
- Why: The marker folder is made on line 501 and its owner file ten lines later. If the write fails (disk full) or the process is killed between the two, the cleanup on line 530 opens 'owner', fails, and leaves an empty .archiving folder. Every later run stops on it, and --clear-marker also opens 'owner' first (line 452), so the only documented recovery path reports 'cannot safely clear marker' for ever. The person must remove the folder by hand, which the messages never say.
- Fix: In _remove_marker treat a marker folder with no owner file as removable by its creator (rmdir when the folder is empty and the caller is the failed archive run), or say in the error text that an empty marker folder may be removed by hand.
- Orchestrator check: archive_workspace.py:501 makes the marker folder and line 511 writes its owner file later; when that write fails the cleanup on line 530 calls _remove_marker, which opens 'owner' first (line 452) and raises, leaving the empty folder. validate (lines 294-299) then stops every run and clear_marker (lines 564-576) goes through the same _remove_marker, so it fails the same way.

### src-python L60. The write step creates the report directory without applying the check-dir rules
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:1185` (security)
- Evidence:
```python
os.makedirs(a.report_dir, exist_ok=True)
```
- Why: check_dir (lines 245 to 297) keeps the report directory inside <checkout>/.dev/, away from symlinks, .git, the package and the ledger folder, but only when the caller runs the separate check-dir command first. write itself accepts any --report-dir, including an absolute path or one with '..', creates the folders and writes return-contract.yaml there. The directory name comes from the brief text, so the limit rests on the agent remembering the earlier step. The damage is bounded: one new file with a fixed name, never an overwrite.
- Fix: Call check_dir(a.report_dir, a.root, ...) at the start of write_contract and raise Refuse on any reason.
- Orchestrator check: unattended_report.py:1174-1187 (write_contract) creates a.report_dir with os.makedirs and writes the contract there; check_dir (lines 245-297) is called only by the separate check-dir command on line 1272. Lowered from medium: the write is one new file with a fixed name that never replaces an existing one (lines 1180 and 1197), and the caller is the agent, which can already write files.

### src-python L61. An issue body can close its own block in the judge file and add text outside it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:102` (security)
- Evidence:
```python
wrap(r["body"]),
```
- Why: The judge is told that everything between the `======== issue #N ========` lines is data. The body is written unchanged, so a body that holds the line `======== end of issue #N ========` followed by its own text, or by a fake block for another issue of the group, moves that text outside the fence the judge was told to distrust. The quote check of `validate_related_issues.py` limits the damage to wrong rulings, but a wrong Duplicate or None ruling is what decides whether an issue is filed.
- Fix: Change any body or title line that starts with `========` before writing it (for example prefix it with a space or a backslash).
- Orchestrator check: build_shortlist.py:95-106 writes wrap(r['body']) unchanged between the '======== issue #N' and '======== end of issue #N' lines, and wrap (72-82) only cuts long lines, so a body can hold its own closing line. The title is collapsed to one line at 96, so only the body can do it.

### src-python L62. The wait after HTTP 429 has no upper limit
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:99` (correctness)
- Evidence:
```python
return max(0.0, float(headers.get("Retry-After", "1")))
```
- Why: The script sleeps for whatever number the server sends, so `Retry-After: 3600` blocks the claim for an hour inside one Bash call, and a search of up to 20 pages can hit that on each page. The value is read from a remote reply and is never capped.
- Fix: Cap the wait (for example at 30 seconds) and return `rate_limited` when the header asks for more.
- Orchestrator check: clickup_claim.py:97-101 returns the Retry-After number with a floor of 0 and no ceiling, and 121 sleeps for it once per request. The hour-long block in the finding is bounded in practice by the caller's own command timeout, which is outside this file.

### src-python L63. The ClickUp token follows a redirect to another address
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:114` (security)
- Evidence:
```python
with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
```
- Why: The default opener of urllib follows a redirect of a GET and sends the request headers, the `Authorization` header with the personal token included, to the new address. `jev_trial.py` installs a `_NoRedirect` handler for exactly this reason (`never send the key on to another address`); this script, which the docstring says sends the token only in the Authorization header to api.clickup.com, has no such guard.
- Fix: Build an opener with a redirect handler that returns None, as `jev_trial.post` does.
- Orchestrator check: clickup_claim.py:108-114 sets the token as the Authorization header and calls urllib.request.urlopen with the default opener, which follows redirects and keeps request headers; jev_trial.py:435-451 installs _NoRedirect for this reason. It needs api.clickup.com itself (HTTPS, fixed at line 73) to answer with a redirect, so it is hardening, not a hole open today.

### src-python L64. Issue text can add its own "Merged pull requests" or "Commits" section to the estimate input
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:257` (security)
- Evidence:
```python
lines.append(line)
```
- Why: Body and comment lines are kept as they are unless a mask pattern matches, and the heading pattern masks only headings that name effort, size or hours. A body line `## Merged pull requests` followed by `- #1 | title | date | many paths` therefore appears in `input.md` exactly like the section the script builds from the scout report, and the estimate agent cannot tell the two apart; the paths it predicts decide `complex` or `not-complex`.
- Fix: Mask or escape a body or comment line that starts with `#` and equals one of the fixed section headings of input.md (or indent every kept untrusted line).
- Orchestrator check: estimate_filter.py:253-258 keeps every line no mask pattern matches, and the heading pattern at 168-172 masks only headings with effort, size or hours words, so a body line '## Merged pull requests' is kept and has the same form as the real section built at 394-395.

### src-python L65. The estimate block markers are counted anywhere in the summary, also inside quoted text or code
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1315` (correctness)
- Evidence:
```python
begins, ends = text.count(BEGIN_MARKER), text.count(END_MARKER)
```
- Why: A summary that quotes `<!-- estimate:begin -->` once (an issue about the estimate feature itself, or text copied from an issue) makes every `apply` end as refused; a summary that quotes both markers in order gets everything between the two quotes replaced by the block. `issue_criteria.find_blocks` matches whole lines and skips fenced code; this function and `place_block` of precedent_lookup.py (line 1515) do neither, and the `^- Complexity:` and `^- Effort estimate:` patterns match inside fenced code as well.
- Fix: Match the markers as whole lines outside fenced code, as `find_blocks` of issue_criteria.py does.
- Orchestrator check: estimate_lookup.py:1315-1322 counts and finds the markers anywhere in the text with str.count and str.find, with no whole-line or fenced-code rule; _finish (1600-1605) refuses on a count other than one. precedent_lookup.py:1515-1523 does the same, while issue_criteria.py:348-385 skips fenced code and matches line starts.

### src-python L66. The summary is replaced through a temporary file with a fixed name
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1607` (data-integrity)
- Evidence:
```python
scratch = target.with_name(target.name + ".estimate-tmp")
```
- Why: `write_bytes` on a fixed name follows a symlink planted at that name and two runs on one summary write the same scratch file; `write_record` does the same with `result.json.tmp` (line 1684), and the restore of a kept summary (line 1760) is a plain in-place write that a crash leaves half written. `atomic_write_text` of orca_worktree.py explains in its docstring why a fixed temp name is unsafe and uses `mkstemp`.
- Fix: Use `tempfile.mkstemp` in the target folder plus `os.replace`, as the other scripts of this folder do.
- Orchestrator check: estimate_lookup.py:1607-1610 writes the fixed name '<summary>.estimate-tmp' with write_bytes, 1684-1692 does the same with 'result.json.tmp', and 1760 restores the summary with an in-place write_bytes. orca_worktree.py:194-213 states why a fixed temp name is unsafe and uses mkstemp.

### src-python L67. A project copy of the estimator is accepted when it equals a file of the same repository, and the path is split to dodge the source-path check
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1850` (security)
- Evidence:
```python
shipped = base / "src" / ("super" + "claude") / "agents" / AGENT_FILE
```
- Why: `preflight` is meant to refuse a project copy of the estimate agent that is not a vetted one. In any repository that holds both `.claude/agents/issue-estimator.md` and an identical `src/superclaude/agents/issue-estimator.md`, the project copy counts as `identical to a vetted copy` although both files come from the repository being worked on; `declares_guard` checks the front matter only, so the prompt body is free. The name is also built as `"super" + "claude"`, which hides this in-checkout path from the `grep 'src/superclaude'` check that the project rules require for installed scripts.
- Fix: Accept the in-checkout fallback only when origin is this project's own repository (or drop it and compare with the user-level file only), and write the path plainly so the grep check sees and justifies it.
- Orchestrator check: estimate_lookup.py:1850 and 1864-1875 accept a project copy that equals <root>/src/superclaude/agents/issue-estimator.md, both inside the repository being worked on, and declares_guard (1904-1948) reads only the front matter. The fallback is documented in the docstring (1832-1834) and labelled in the comment at 1848, and the guard hook and four-tool limit still apply to the copy, so 'dodge' overstates intent; the split string does hide the path from a plain grep.

### src-python L68. select picks the model from whatever results.json is on disk
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:610` (correctness)
- Evidence:
```python
results = load_json(work_dir / "results.json")
```
- Why: `select` verifies the frozen inputs and the gold list, then reads `results.json` without checking that it belongs to the current `calls.jsonl` or the current rule: the `rule_sha256` stored in the file is not compared, and rows added after the last `report` (or an edit by hand) are not seen. The chosen model that the agent is pinned to can therefore come from an older or altered report while the command prints `chosen:`.
- Fix: Recompute the summary in `select` (as `report` does) or store and compare a hash of `calls.jsonl` and the rule in `results.json`.
- Orchestrator check: eval_allowed_files.py:607-611 runs verify_all, whose STAGES (line 105) are only inputs and gold, then loads results.json and never compares its stored rule_sha256 (written at 596) or recomputes the summary from calls.jsonl as cmd_report does at 584. chosen-model.json records the hash of the results file it used (625), which makes the source traceable but does not check it.

### src-python L69. The proxy is taken as ready when anything listens on the chosen port
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:902` (concurrency)
- Evidence:
```python
with socket.create_connection(("127.0.0.1", port), timeout=0.2):
```
- Why: `free_port` closes its socket before the proxy binds the port. If another process takes the port in between, the first connect succeeds against that process before the proxy has had time to fail, the function returns its address as `ANTHROPIC_BASE_URL`, and the model call with its credentials goes to the wrong local listener. The row is then `unknown` at best, but the request was already sent.
- Fix: Let the proxy bind port 0 and report its port, or after the connect check that the proxy process is still alive and that its log file shows its start line.
- Orchestrator check: eval_allowed_files.py:855-858 closes the probe socket before the proxy is started at 887, and the ready loop (898-905) returns on the first successful connect to that port with only a poll of the process before it. The window is real but narrow and loopback only; no trigger is documented.

### src-python L70. The base commit of a case is passed to git archive without a check
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:985` (security)
- Evidence:
```python
["git", "archive", commit], cwd=repo, stdout=subprocess.PIPE
```
- Why: `base_commit` comes from `cases.json` and is never checked to be a commit id, so a value that starts with a dash is read by git as an option (`--output=<file>`, `--remote=`, `--exec=`). The picker id and the case number of the same files also go into file names (`replies/<role>-<picker_id>-<number>-<attempt>.md`) with no check for a slash. If `tar` is missing, `subprocess.run` raises and the started `git archive` process is left behind.
- Fix: Require `[0-9a-f]{7,40}` for `base_commit`, a closed character set for picker ids and case numbers, and wrap the tar call so the archive process is always waited for.
- Orchestrator check: eval_allowed_files.py:981-995 passes commit to 'git archive' with no check and 1269 feeds it case['base_commit']; no validation of base_commit, picker id or case number was found in the file, and 1217 and 1275 put the latter two into file names. The finding overstates the risk: the value is the only argument, so a value that is an option leaves git archive without a tree and it fails, and cases.json is a frozen, maintainer-written input. A missing tar does leave the archive process unwaited (987 raises before 993).

### src-python L71. The criteria and precedent writers leave the summary readable by its owner only
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:471` (anti-pattern)
- Evidence:
```python
handle, temp = tempfile.mkstemp(
```
- Why: `mkstemp` creates the file with mode 0600 and the rename keeps that mode, so `append` turns a 0644 `issue-summary.md` into 0600. `issue_allowed_files._atomic_write` copies the old mode first (its comment says why), `precedent_lookup._atomic_write` (line 663) does not either, and `estimate_lookup._finish` writes with the default mode again, so the mode of the one summary file depends on which of the four scripts wrote it last.
- Fix: Copy the mode of an existing target before the rename (`shutil.copymode`), or share one helper.
- Orchestrator check: issue_criteria.py:467-482 and precedent_lookup.py:659-674 rename a mkstemp file (mode 0600) over the target with no mode copy, while issue_allowed_files.py:209 calls shutil.copymode with the comment 'mkstemp made it owner-only' and estimate_lookup.py:1609 writes with the default mode.

### src-python L72. append crashes or hides the block when the target ends inside an unclosed code fence
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:594` (correctness)
- Evidence:
```python
end = find_blocks(result)[0][1]
```
- Why: `find_blocks` ignores everything after an opening fence that is never closed. When the target has such a fence and no block yet, the new block is added at the end, inside the open fence: with a handed-off record this line raises IndexError (a traceback instead of the documented exit codes), and without one the command prints `appended` and exits 0 although `verify --document` on the same file then exits 4 with `no criteria block`.
- Fix: After building the result, run `find_blocks` on it and raise a CriteriaError (exit 3) when the new block is not found.
- Orchestrator check: issue_criteria.py:348-368 skips every line after a fence that is never closed, so in cmd_append (585-591) the new block is added inside the open fence; find_blocks(result)[0] at 594 then raises IndexError, which main (673-677) does not catch because it handles CriteriaError only. Without a hand-off record the command prints 'appended' and _single_block (438-439) later reports no criteria block.

### src-python L73. The watcher config is matched to the repository with exact letter case
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:528` (correctness)
- Evidence:
```python
if not data or data.get("repo") != repo:
```
- Why: GitHub repository names are not case-sensitive, and `--repo` is the text of the origin remote. With `--repo` in another letter case than the config file, no config is found: the run only prints `watcher config: not found`, the defaults-file Project (line 517, also an exact lookup) and the per-repository trigger label are ignored, and the `project_mismatch` protection of `resolve_project` never fires, so Status and Pipeline can be written on a Project the watcher does not read.
- Fix: Compare with `casefold()` on both sides, here and for the `projects` lookup of the defaults file.
- Orchestrator check: issue_prepare.py:528 compares data.get('repo') with repo by exact string and 517 does an exact dict lookup, while the rest of the file uses casefold for names. With no config found, config_project stays None and the mismatch test at 975 cannot fire. It needs --repo in another letter case than the config file.

### src-python L74. A failed read of the issue's field values is treated as "no value set"
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:857` (error-handling)
- Evidence:
```python
current = read_field_values(ctx) or {}
```
- Why: `read_field_values` returns None when the read failed, and `or {}` turns that into an empty answer. The priority check then prints `field unset` and `mismatch (field)` for a value it never read, and the script sends the POST without knowing the current value. The Project side of the same check has an explicit `unread` state (`_project_unread`); the field side has none.
- Fix: Keep None apart: report `lookup failed` for the item and mark the field as unread in `priority_seen`, as is done for the Project.
- Orchestrator check: issue_prepare.py:857 and 865 turn the None of a failed read_field_values (775-789) into an empty dict, so priority_seen['field'] becomes None and priority_check (1280-1285) prints 'field unset' and 'mismatch (field)'; the value is queued and POSTed at 866-872. The Project side has _project_unread (1190-1199); the field side has nothing like it.

### src-python L75. The trial sender is started even when the record update did not happen
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:968` (error-handling)
- Evidence:
```python
update_record(store, filing, fields, figures)
```
- Why: `update_record` returns False when the lock is not had within 2 seconds, and the return value is ignored. The sender then runs and later stores status `ok`, but the record never received `withheld`, the planned request count or today's Duplicate and Overlap rulings, so the report counts that filing as usable with no rulings to cover and no held-back issues, which shifts the coverage figures without a trace.
- Fix: When `update_record` returns False, do not launch; record nothing more and return a reason such as `locked`.
- Orchestrator check: jev_trial.py:968 ignores the bool of update_record (383-397), which is False when the 2 second lock (line 64, 297-317) is not had, and 970 starts the sender anyway. The sender's own update at 605 can then set status ok on a record whose withheld and today fields are still 'unavailable', and _targets (683-692) counts such a record as having no rulings.

### src-python L76. run() promises never to raise, but output that is not valid text for the locale raises
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:159` (error-handling)
- Evidence:
```python
text=True,
```
- Why: `subprocess.run(text=True)` decodes with the locale encoding in strict mode; a byte that does not decode raises UnicodeDecodeError, a ValueError that none of the three except clauses catches. The script then ends with a traceback instead of the one JSON object every caller reads. `find_related_comment.run_gh` (line 41), `issue_criteria._fetch_body` and `eval_allowed_files.call_model` have the same gap, while `fetch_candidates.run_gh`, `issue_prepare.make_runner` and `precedent_lookup._run` pass `encoding="utf-8", errors="replace"`.
- Fix: Pass `encoding="utf-8", errors="replace"` in every runner, as three of the scripts already do.
- Orchestrator check: orca_worktree.py:156-177 uses text=True with no encoding or errors argument and catches only TimeoutExpired and OSError, so a UnicodeDecodeError escapes although the Result docstring (107) says run never raises. find_related_comment.py:41, issue_criteria.py:504 and eval_allowed_files.py:668 have the same form; fetch_candidates.py:75-77, issue_prepare.py:256-258 and precedent_lookup.py:380-382 pass errors=replace. It needs output bytes that the locale cannot decode.

### src-python L77. The copy into the worktree follows symlinked source files
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:525` (security)
- Evidence:
```python
shutil.copyfile(src_file, dst_file)
```
- Why: A symlinked folder in the source is named and not copied (lines 483 to 486) and every destination component is checked for symlinks, but a symlinked file in `.dev/issues/<N>/` is read through: `copyfile` copies the content of whatever it points at into the worktree that the launched agent reads. The two halves of the same walk treat links differently.
- Fix: Skip a source file for which `src_file.is_symlink()` is true and name it in the result, as is done for folders.
- Orchestrator check: orca_worktree.py:483-486 names a symlinked source folder and skips it, but the file loop (487-529) has no is_symlink check on src_file and shutil.copyfile at 525 follows links by default, so the content of the link target is copied.

### src-python L78. The launch report calls the pre-push hook "version 1" while the code requires version 6
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1780` (docs)
- Evidence:
```python
"L2 pre-push: owned (the launch-level pre-push hook, version 1, refuses "
```
- Why: `L2_VERSION_LINE` is `# launch-level-pre-push-version: 6` (line 1023) and the docstring of `l2_status` also says `packaged version-1 hook` (line 1235). The same line tells the person the hook refuses pushes `to main and master`, while the self-test at line 1509 requires a refusal for main, master, integration and staging. A person who reads the layer line gets a wrong version and a narrower protection than the one in force.
- Fix: Build the text from `L2_VERSION_LINE` and the same branch list the self-test uses.
- Orchestrator check: orca_worktree.py:1780-1781 prints 'version 1' and 'pushes to main and master', while L2_VERSION_LINE at 1023 is version 6, the l2_status docstring at 1235 also says version-1, and the self-test at 1509 covers main, master, integration and staging.

### src-python L79. The full-submit pending record reads its branch from any folder the caller names
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1870` (security)
- Evidence:
```python
branch = issue_branch(args.worktree, args.number)
```
- Why: The comment says the branch comes from the worktree and never from the agent, but `--worktree` is an unchecked path: `launch` and `enforce` accept a worktree only when it shares the git common directory of this checkout (`guarded_record_path`), while `pending` runs `git symbolic-ref` in whatever folder is passed. Any git folder with a branch named `issue-<N>` therefore yields a record that grants the push permission for that branch name.
- Fix: In `cmd_pending` require that `--worktree` is a linked worktree of the current repository (compare `git_common_dir(args.worktree)` with `git_common_dir()`), as `guarded_record_path` does.
- Orchestrator check: orca_worktree.py:1863-1876 passes args.worktree straight to issue_branch (1806-1821), which only runs git symbolic-ref in that folder; no git common directory comparison like guarded_record_path (385-394) is made. The record only grants a branch name that matches issue-<N>, and the command is a coordinator step, so low.

### src-python L80. The enforce subcommand requires --level but never reads it, and the module text does not list the subcommand
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2386` (dead-code)
- Evidence:
```python
"--level", required=True, choices=["worktree", "full", "full-submit"]
```
- Why: `cmd_enforce` (lines 2134 to 2172) uses only `args.source` and `args.number`, so `--level full-submit` is checked exactly like `--level worktree`: no branch check runs, although a caller would expect the full-submit rules of `launch` and `pending`. The module docstring names the subcommands as preflight, worktree, prompt, launch and pending, and its `prompt` usage line leaves out `--stage`, `--round` and `--prior-pr`.
- Fix: Either drop the argument or use it (run `issue_branch` for full-submit), and add `enforce` and the three prompt options to the module text.
- Orchestrator check: orca_worktree.py:2385-2387 makes --level required for enforce, and cmd_enforce (2134-2172) reads only args.source and args.number. The module docstring (5-6) lists five subcommands without enforce, and its prompt usage line (50-51) lacks --stage, --round and --prior-pr, which the parser has at 2349-2351.

### src-python L81. A closing reference with a null repository crashes the derived-precedent lookup
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:873` (error-handling)
- Evidence:
```python
repo_of = ref.get("repository", {}) if isinstance(ref, dict) else {}
```
- Why: `ref.get("repository", {})` returns None when the key is present with a null value, and the next line calls `.get` on it: an AttributeError that `cmd_find` does not catch, so the lookup ends with a traceback and exit 1 instead of the documented exit 0 with a status. In the same function every validation failure of the derived entry is reported as `bad_merge_commit` (line 923), whatever rule failed.
- Fix: Use `ref.get("repository") or {}` and check it is a dict; return a separate closed word for a derived entry that fails validation.
- Orchestrator check: precedent_lookup.py:873-874 calls .get on the result of ref.get('repository', {}), which is None for a null value, and cmd_find (1292-1304) catches only Unavailable, so that would be a traceback. Whether the GitHub CLI ever returns a null repository there cannot be shown from the repository. Lines 920-923 do report every EntryError as bad_merge_commit.

### src-python L82. The revert check compares the repository name with exact letter case, so a revert can be missed
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1085` (correctness)
- Evidence:
```python
start = f"Reverts {reader.repo}#{pr}"
```
- Why: The search query is case-insensitive, but the jq filter keeps a hit only when its body `startswith` this exact string. `reader.repo` is the owner/repo text of the origin remote as typed, so with a remote written in another letter case than GitHub's own name (for example all lower case) no revert pull request ever matches and a reverted precedent is handed to create and claim as a starting set of files. Every other repository comparison in this file lowers both sides (lines 247, 725, 878).
- Fix: Compare case-insensitively in the jq program (`ascii_downcase` on the body prefix and on `start`).
- Orchestrator check: precedent_lookup.py:1078-1085 builds a jq startswith on the exact text of reader.repo, while lines 247, 725, 846 and 878 lower both sides. The miss needs an origin remote typed in a different letter case than the name GitHub writes into the revert body, which the repository cannot show to be common, so low rather than medium.

### src-python L83. A task with the same name counts as ours at derive but is refused at apply unless the text matches
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:473` (correctness)
- Evidence:
```python
item["live"] = {"id": hits[0]["id"], "url": hits[0]["url"]} if hits else None
```
- Why: derive marks a wanted item as already existing when any task of the list (closed ones included) has the same name and parent, with no look at its text. The apply step applies a stricter rule to the same question: a same-name task whose description differs is 'not ours' and is reported. A hand-made or older task with the same name that exists at read time is therefore adopted as the iteration's item, used as the parent of new subtasks and left out of the review of old items.
- Fix: Use one shared test in both places (name, parent and description, or a marker line in the description) and report a same-name task with other text as a finding at derive.
- Orchestrator check: derive at iterclick.py:468-475 treats any live task with the same name and parent as the wanted item (list_tasks includes closed tasks, clickup_api.py:257) with no look at its text, while apply at lines 1025-1042 adopts a same-name task only when the description matches. The adopted id goes into existing (line 480) and rollover.old_items skips those ids (rollover.py:124-129).

### src-python L84. One half-written line in the apply record blocks every later apply
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:786` (error-handling)
- Evidence:
```python
row = json.loads(raw)
```
- Why: record.jsonl is the ledger that prevents duplicate ClickUp tasks. If the process is killed while a line is being written, the cut line makes json.loads raise on every later read, apply stops with E-CLK-STATE and a class name, and there is no way forward except editing the file by hand. The file is also read again from disk for every row at line 909.
- Fix: Skip (and report as a finding) a last line that does not parse, treating its key as the uncertain state, and read the record once per run.
- Orchestrator check: iterclick.py:786 parses every line of record.jsonl with no guard; a cut line raises ValueError, caught at line 1303 as E-CLK-STATE on every later apply, and record.last() is read again per row at line 909. It needs a kill in the middle of one small write (lines 776-779 write, flush and sync a single line).

### src-python L85. A create answer without an id is recorded as a created task with the id None
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1058` (data-integrity)
- Evidence:
```python
made = {"id": str(answer.get("id")), "url": answer.get("url")}
```
- Why: Client.request returns an empty dict for an empty body, and a JSON body without id is also accepted. The create is then written to record.jsonl as created with the text 'None' as its id. Every later run trusts that line: it never creates or looks up the task again, uses 'None' as the parent of the subtasks and puts no link in the settle comments. The only sign is a readback finding in that one run.
- Fix: Treat a create answer with no id as the 'unknown' state (record it so, then look the task up by name on the next run) and never record created without a real id.
- Orchestrator check: clickup_api.py:175-176 returns an empty dict for an empty body and create_task (line 287-288) passes it on; iterclick.py:1058-1059 then records created with the text None as id, which later runs trust at lines 910 and 1005. Lowered: it needs a successful create answer with no id from ClickUp, which the repository cannot show to happen, and the readback at line 1066 reports it in that run.

### src-python L86. An apply that left writes undone or failed still reports ok and exits 0
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1190` (api-contract)
- Evidence:
```python
ctx.line("apply", "ok", outcome="partial", counts=counts, findings=len(findings))
```
- Why: A refused or lost create stops with E-CLK-WRITE-FAILED and exit 1, but a refused or lost settle write (comment or close) is only added to the findings, and so are skipped creates and failed readbacks. The verb then prints 'ITERCLICK apply ok' and returns 0. A calling agent that goes by the status word or the exit code, as the header describes them, treats an apply with failed ClickUp writes as done.
- Fix: Return a non-zero code (the stop code, or a new one for partial) and a status word other than ok whenever findings are left, or at least when a write failed.
- Orchestrator check: iterclick.py:1161-1164 only adds a failed settle write to the findings and lines 1190-1197 then print apply ok with outcome=partial and return 0. Lowered: this is the documented contract (SKILL.md:57 says partial lists findings and is never to be called a success), the line and the result block carry outcome=partial, and the apply step is not marked ended (line 1184 runs only when complete).

### src-python L87. The status verb is never written to the run's record although the header says every verb is
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:300` (docs)
- Evidence:
```python
if run is not None and run.p("state.json").exists():
```
- Why: status is registered as a verb that needs no run and opens the run itself, without handing it back in Result.run, so the driver's run stays empty and the record step is skipped. That includes status --final, the call that closes the run and writes result.md, which leaves no line in record.md.
- Fix: Return the opened run in Result.run from _status (the driver then logs it), or narrow the sentence in the header.
- Orchestrator check: status is registered with needs_run=False (iterplan.py:1957), opens the run itself at line 1936 and returns a Result without run (line 1954), so the driver's run stays None and the record step at lines 300-302 is skipped, against the header at iterplan.py:8-9. closeout.close only rewrites the first line of record.md (closeout.py:190-194).

### src-python L88. Running pairs twice before check links throws away the judgments that were kept
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:982` (data-integrity)
- Evidence:
```python
shutil.rmtree(ctx.run.p("plan", "links"), ignore_errors=True)
```
- Why: pairs keeps earlier judgments only from reports whose first line is Status: complete, then deletes the whole links folder and writes new stubs with those judgments pasted in. The new stubs start with Status: incomplete until check links flips them. A second pairs call before that (a rerun, or a return of 'failed' from the prompt step half way through the slices) finds no complete report, deletes the pasted judgments and sends every pair back to a worker.
- Fix: Move the old folder aside and delete it only after all new stubs and prompts are written, and let judged_before also trust a prefilled block whose signature matches.
- Orchestrator check: links.py:225-228 keeps judgments only from reports that start with Status: complete; iterplan.py:981-983 reads them and then deletes plan/links, and the new stubs with the pasted judgments (line 1046-1048) are not complete until check links runs. A second pairs call before that finds nothing to keep. The cost is repeated worker runs, not wrong data.

### src-python L89. The heading of apply-notes.md is never written
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:92` (correctness)
- Evidence:
```python
fh.write(("" if p.exists() else "# Apply notes\n") + text.rstrip("\n") + "\n")
```
- Why: The file is opened for appending on the line above, which creates it, so p.exists() is always true by the time it is asked and the heading branch can never run. The first notes file starts with a blank line and a second-level heading.
- Fix: Ask whether the file exists before opening it and keep the answer in a variable.
- Orchestrator check: apply.py:91 opens the file for appending, which creates it, so p.exists() at line 92 is always true and the heading is never written; the first call (apply.py:582) starts with a line break and a second-level heading. Cosmetic only.

### src-python L90. The read-only check for GitHub calls misses the joined short form of the method flag
- Severity: **low** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:244` (security)
- Evidence:
```python
if flag in rest or any(a.startswith(flag + "=") for a in rest):
```
- Why: The check refuses -X, --method and --input only as a separate word or with an equals sign. The GitHub program also accepts the method glued to the flag (for example -XDELETE or -XPOST), and such a call to a configured repository passes validate and Gh.read, although the module text says read and validate refuse every write. The same blind spot lets a glued -R<other repository> ride along with one valid --repo on issue and pr calls. No caller in this chunk passes outside text as arguments today, so this is a gap in the guard, not a live hole.
- Fix: Refuse any argument that starts with -X or -R beyond the exact allowed forms, or better, accept only a closed list of flags (--paginate, --slurp, -i, --jq, -f, -F for graphql) and refuse everything else.
- Orchestrator check: gh.py:243-244 refuses -X, --method and --input only as a separate word or with an equals sign, so a glued -XDELETE is neither refused nor taken as the path (line 238), and _repo_values at gh.py:168-175 ignores a glued -R value; the docstring at gh.py:6 says read and validate refuse every write. That the GitHub program accepts the glued forms is tool behaviour not provable from the repository, and every caller of Gh.read (gh.py:320-379) builds its arguments in code, so this is a gap in a second-line guard with no input path today.

### src-python L91. The search for issues that mention each other does a regular-expression search for every pair of issues
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py:90` (performance)
- Evidence:
```python
if re.search(rf"(?<![\w-]){re.escape(other)}(?!\d)", texts.get(k, "")) or (
```
- Why: For n open issues this builds and runs up to two fresh patterns per ordered pair over a body and comment text of up to 22,000 characters, so the work grows with the square of the issue count and the pattern cache (512 entries) is of no help. With a few hundred open issues the pairs verb can run for a minute or more, past the default time limit of the tool the agent runs it with. Not measured.
- Fix: Scan each text once for every key and every number sign reference, then look the hits up in the key set.
- Orchestrator check: links.py:86-93 builds up to two fresh patterns for every ordered pair of keys and searches the whole body and comment text of the first, so the work grows with the square of the issue count. The run time the finding names is not measured, as it says itself.

### src-python L92. Every pull and every live read downloads all pull requests the repository ever had
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py:80` (performance)
- Evidence:
```python
f"repos/{repo}/pulls?state=all&sort=updated&direction=desc&per_page=100",
```
- Why: The list is asked for with every page and only then cut down to the open ones and those merged since the iteration began. The pages are sorted newest first, so nearly all of them are thrown away. This runs per repository in pull, again when the count check forces a second pass, and again in every live read, and the whole answer is held in memory at once.
- Fix: Read the open pull requests in one call and the closed ones page by page, stopping at the first page whose newest update is older than the start date.
- Orchestrator check: snapshot.py:78-91 asks for every page of state=all pull requests and filters afterwards; it is called per repository inside the two-pass loop of pull (snapshot.py:230-236) and live.read calls snapshot.pull again (live.py:235). No measurement, so it stays low.

### src-python L93. An interrupted pull leaves new tables beside the old snapshot, against the module's own promise
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py:377` (data-integrity)
- Evidence:
```python
for name, rows in files.items():
```
- Why: The module text says a failed or partial pull leaves the previous snapshot current. write_pull overwrites the seven top-level tables (keys.tsv, issues.tsv, board.tsv and so on) one by one and only then updates snapshot/current. A kill or a refused row part way through leaves some tables new and some old while current still names the old JSON, so prepare can read a key from keys.tsv that the old issues.json does not hold, or mix two readings without any sign.
- Fix: Write the tables into the stamped snapshot folder and switch all of them with the current pointer (or copy them out only after current is set and treat a mismatch as no snapshot); at least narrow the docstring to what the code does.
- Orchestrator check: snapshot.py:377-379 overwrites the seven top-level tables one by one and only then writes snapshot/current, while the module text at snapshot.py:5 says a partial pull leaves the previous snapshot current; prepare then reads keys.tsv against the old issues.json (iterplan.py:646 and 676). Lowered: it needs a kill or a write error inside that short loop, and a new pull repairs it.

### src-python L94. finish rewrites a manifest that is already complete, against the 'never overwritten' statement
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:832` (api-contract)
- Evidence:
```python
data.update(status="complete", lineage=lineage)
```
- Why: The module text says a finished manifest is never overwritten. When no .new pair exists, finish takes the final manifest whatever its status and writes it again, so a second finish call with another --lineage value silently changes the lineage of a manifest that later releases use as their baseline. stub guards this case (mode beside); finish does not.
- Fix: In the in-place case refuse (or answer DONE without writing) when the manifest status is already complete and the requested lineage differs.
- Orchestrator check: resolve.py:794-803 picks the final manifest when no .new pair exists and lines 832-838 rewrite it with the new lineage without looking at its status, while the module text at line 45 says a finished manifest is never overwritten and stub guards the case at 743-744. A second finish call with another --lineage value changes a complete manifest.

