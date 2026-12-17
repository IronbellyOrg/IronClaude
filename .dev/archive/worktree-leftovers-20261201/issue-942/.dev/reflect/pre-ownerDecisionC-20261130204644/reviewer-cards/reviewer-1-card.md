persona: analyzer
model_class: opus
model: claude-gw-tier1a[1m]   (alias pin from the orchestrator)
reviewer_model_self_report: claude-gw-tier1a (a gateway tier alias; I cannot see which model is behind it)
persisted by the orchestrator on receipt, 2026-11-30T21:00Z

## Verdict

**FAIL.** One finding blocks: F1, graded Blocking (Safety).

Task 1 tells the executor to rewrite an existing `.claude/settings.local.json` with `atomic_write_text` "as is", and its acceptance line requires that helper to stay unchanged. That helper always sets the new file to mode 0644 (Grounded, `orca_worktree.py:197`). So a person's local settings file that was 0600 and holds tokens in its `env` block becomes readable by other users of the host.

Everything else I checked holds or is Medium:
- The `finish()` placement leaves `out.status` and `write_record` alone.
- The `git ls-files` refusal test is sound.
- The preflight still accepts the file the writer produces.
- The contract bullet does not trip the existing contract tests.

The plan is otherwise close. Adding a mode-preserving step to Task 1, plus the Medium fixes below, would make it a PASS.

## Deviations table

| id | location | finding | label | grade | evidence |
|---|---|---|---|---|---|
| F1 | plan:36, plan:43, plan:58 | Rewriting an existing settings file through `atomic_write_text` makes it 0644, whatever its mode was before. The plan forbids changing the helper and adds no step to keep the old mode. Grounded. | HIGH | Blocking (Safety): affected action is Task 1's merge-and-rewrite of an existing `.claude/settings.local.json`. A file kept at 0600 because its `env` holds secrets becomes readable by other users (only when the parent folders let them in [INFERRED]). | `orca_worktree.py:197` "os.chmod(tmp_name, 0o644)"; plan:58 "`atomic_write_text` (...) ... are unchanged" |
| F2 | plan:39-43 | The plan says the writer "never raises" but names only `OSError`, and only for mkdir and write. Errors that could still escape: `UnicodeDecodeError` from a non-UTF-8 file (it is a `ValueError`); `RecursionError` from deeply nested JSON; on Python 3.10 and 3.11, `PermissionError` from `is_symlink`/`is_dir` [INFERRED from CPython pathlib]. Nothing in `main` catches them, so the step would stop after the copy with no `worktree.json` written and no JSON printed. Task 5 has no case that would catch this. | MEDIUM | Medium: the plan text itself is right (refuse when the file "cannot be read"); a wrong implementation would still pass every listed check. | `orca_worktree.py:11` "Every runtime outcome exits 0 with a JSON object"; `:1947-1952` no handler; `:966` `read_settings` catches `(OSError, ValueError)` |
| F3 | plan:21, plan:130 | "It stays untracked" rests on IronClaude's `.gitignore`. The skill works on "the origin repo" of any checkout, and its `full --submit` agents commit. In a repository without that ignore rule, the file is untracked but not ignored, and a `git add -A` would commit it. The untracked test only checks this repository. | MEDIUM | Medium, consumer-unknown: whether claims run in other repositories is [INFERRED]. If they do, the spec's "file must stay untracked" fails there. | `.gitignore:127-128`; `SKILL.md:17` "assign an existing issue of the origin repo ... commits, pushes a feature branch" |
| F4 | plan:15, plan:64 | The writer could land in the person's main checkout. When `orca worktree list` fails, `reuse_record` accepts any recorded path that shares the main git folder, and the main checkout does. `finish()` already tolerates source equal to destination. A bad `worktree.json` would therefore switch off suggestions for the owner's own sessions, against the plan's goal. Not reachable in normal flow, because the Orca lookup skips the main worktree. | MEDIUM | Medium: a scope leak with no realistic normal trigger. | `orca_worktree.py:372-381` (only checks the git folder), `:408` (skips main only in the Orca lookup), `:564` |
| F5 | plan:128 against plan:64 and plan:68 | Task 6 wants a test where "a copy failure and a settings refusal happen together". Under Task 2's placement, a copy that fails with errors returns before the writer runs. Only two paths give both warnings: the "not copied as is" note (`:569-570`) or a failed `write_record` (`:573-575`). The plan names neither, so an executor might move the call to make the test pass, which breaks Task 2's acceptance. | MEDIUM | Medium: an internal inconsistency; the test can still be written. | `orca_worktree.py:566-570` |
| F6 | plan:64 | "After ... the optional `out.note`" does not say which indentation level. If the call goes inside the `if real(source) != real(dest):` block, it is skipped whenever source equals destination (a claim run inside the issue worktree). No Task 5 test covers that case. | MEDIUM | Medium | `orca_worktree.py:564-571` |
| F7 | plan:91 | The bullet restates the input veto in a narrower form: type nothing when the text "cannot [be told] from a person's unsent draft". Read in reverse, it suggests typing is fine when the read can tell the text is a suggestion. The existing gates allow typing only on "an empty prompt". The bullet also states behaviour Task 7 has not yet observed ("normally shows no grey suggestion"). | MEDIUM | Medium: no gate line changes, but the paraphrase invites a looser reading by a coordinator. | `WORKER-CONTRACT.md:124` "the screen shows an empty prompt"; `:139` "only when the probe positively shows an idle, empty prompt"; `:141` input veto |
| F8 | plan:91 | The bullet goes into "Issue pipeline duties", which applies only to issues the watcher claimed, yet it speaks about all workers and about person sessions. It also says a person's session keeps suggestions, which is false for a person who starts Claude Code in a prepared worktree. | LOW | Note: wording and placement | `WORKER-CONTRACT.md:311` "These duties apply only to an issue that the issue watcher claimed" |
| F9 | plan:42 | If the "unchanged" check is written with `==`, an existing `0` (or `0.0`) counts as `false`. The function then returns "unchanged" and leaves a non-boolean in place. Little practical effect: the `env` entry overrides the setting. | LOW | Medium: a wrong status in substance; nothing named rests on it. | `source.md:15` "Takes precedence over the `promptSuggestionEnabled` setting" |
| F10 | plan:43 | `json.dumps(data, indent=2)` by default rewrites non-ASCII text as `\u` escapes, changes a person's layout to 2-space indent, and keeps only the last of any duplicate keys. The values Claude Code reads stay the same [INFERRED: Node's `JSON.parse` also keeps the last duplicate]. Key order is kept; new keys go at the end. | LOW | Note: bytes change, no value is lost | plan:43 |
| F11 | plan:68 | "When the copy fails (`W-WORKTREE-COPY-FAILED`, status `failed`), no settings file is written" is untrue for a failed `write_record`. That failure uses the same code and status and comes after the writer. | LOW | Note: true for copy errors, too broad as written | `orca_worktree.py:571-575` |
| F12 | plan:91 | "Use the installed-skill wording of the neighbouring bullet": if the executor puts `orca_worktree.py` in backticks, the script-file pattern matches, and `_check_repo_setup_gated` then requires the child-setup phrases on that line. The plan warns only about `--worktree new-child`. | LOW | Note | `test_worker_contract.py:906-907`; `WORKER-CONTRACT.md:316` names the script without backticks |

## Tier 1 card rebuttal

- **D1 CONFIRMED.** `claim.md:109` ends "...(printed in the final output below):" and the table starts at `:111`.
- **D2 CONFIRMED.** `` `.claude/settings.local.json` `` does not match `test_worker_contract.py:903-908`, because `.js` must be followed by a space or a backtick. `_bullet` searches `_duties()` (`:3617-3620`, `:3787-3790`). The backtick caveat is F12.
- **D3 CONFIRMED (partly).** `GIT_CONFIG_*` isolation is at `test_issue_orca_worktree.py:127-128`; `tracked_under` is a separate call (`orca_worktree.py:425-432`). Not read: `:760-775`.
- **D4 CONFIRMED (partly).** The porcelain comparison is at `test_issue_orca_worktree.py:2283-2290`, inside a launch test that has no worktree step. fo18 not read.
- **D5 CONFIRMED.** plan:70.
- **D6 CONFIRMED.** `mkstemp(dir=path.parent)` follows a swapped `.claude` (`orca_worktree.py:191-193`). The read-then-replace window for lost updates is real [INFERRED].
- **D7 PARTLY REFUTED.** The fake serves `responses[min(n, len - 1)]` (`test_issue_orca_worktree.py:36`, `:61`). A one-response `respond()` answers every call the same way, so counter state only matters for lists with several responses.
- **D8 CONFIRMED.** Nothing has been run.
- **R1 UNVERIFIED.** Issue 949's plan is not readable here.
- **R2 UNVERIFIED.** Those imports were not read.
- **R3 CONFIRMED.** `finish` is called at `orca_worktree.py:652`, `:676` and `:737`.
- **R4 PARTLY REFUTED.** The preflight already reads `settings.local.json` on every launch at HEAD (`orca_worktree.py:1045-1048`). An invalid file fails the launch today; only the earlier warning is new.
- **R5 CONFIRMED [INFERRED].** The preflight sits in `cmd_launch` (docstring `:48-51`), and the contract's coordinator path goes straight to `worker-start` (`WORKER-CONTRACT.md:316`).
- **R6 CONFIRMED.** plan:25 says this is unverified, while plan:91 writes it into the contract.
- **R7 CONFIRMED.** Task 4 has no `Depends on:` line (plan:89-98).
- **R8 PARTLY REFUTED.** The counter half falls with D7. The read-only folder half is UNVERIFIED (pytest's temp-folder cleanup handles permission errors [INFERRED]).
- **G1 CONFIRMED.** plan:19 only.
- **G2 CONFIRMED.** plan:70.
- **G3 CONFIRMED.** plan:91 against plan:25 and plan:28.
- **G4 CONFIRMED.** `read_settings` catches `(OSError, ValueError)` at `orca_worktree.py:966`; plan:43 names only `OSError`. Extended in F2.

## What I checked

1. **JSON handling (all [INFERRED] from Python behaviour):** `ensure_ascii` and indent rewriting: F10. `0 == False`: F9; `1 == True` is harmless because a `true` value gets overwritten. Top-level `null`: refused under "not an object" (plan:40). Duplicate keys: F10. UTF-8 BOM: `read_text(encoding="utf-8")` keeps U+FEFF and `json.loads` raises `JSONDecodeError`, so the file is refused. Empty file: `JSONDecodeError`, so refused. Non-UTF-8 file: F2.
2. **Path and git handling:** `git ls-files -- <path>` exits 0 with no output for a file that is untracked, ignored or missing, including one under a missing `.claude` [INFERRED; no `--error-unmatch`]; so "fails or lists the path" correctly marks a file as tracked or unknown. `first_symlink` returns None for components that do not exist yet, because `is_symlink` is False for a missing path (`orca_worktree.py:442-447`); the exception is EACCES on Python versions before 3.12 (F2). A tracked `.claude` folder, as in this repository, is fine: `.gitignore:127-128` ignores everything in it except `settings.json`.
3. **`finish()` placement:** `out.status` is set only at `:576`. `write_record` (`:518-535`) does not read the settings file, and `close_first_tab` runs after `finish` (`:747-748`), so nothing depends on the new state. Problems found: F4, F6, F11.
4. **`enforcement_preflight`:** a dict without `disableAllHooks` adds no failure (`:1045-1055`). The remedy "the claim never edits it" stays true because other keys are kept. R4 is not a new failure.
5. **Task 4 contract wording:** no contradiction with `:316`. The rewording of the veto (F7) and the scope placement (F8) are the risks. The plan's text does not authorise typing, but the reverse reading is possible. The pinned lines `:124`, `:139` and `:141` stay untouched if the "one added line" acceptance check is enforced.
6. **"Never raises":** holds for `run` (`:144-166`) and for the mkdir and write once `OSError` is caught. Does not hold as specified for the read and parse, or for path checks on Python 3.10 and 3.11: F2. `atomic_write_text` re-raises after cleanup (`:199-201`), so its callers must catch errors, which the plan says.
7. **Repository rules:** Tasks 1, 2 and 4 stage nothing under `.claude/`, put no `src/superclaude` path in contract text, and create no worktree. Task 7's throwaway worktree is set up by a person and gets an agent, so no breach in the tasks reviewed.

## Recommendations

- **Task 1 (plan:43), fixes F1.** Before rewriting an existing file, record its mode; after `atomic_write_text`, apply that mode again. Alternative: refuse when the existing mode is narrower than 0644. Criterion: a Task 5 test with a 0600 file gets "written" and the file is still 0600 afterwards.
- **Task 1 (plan:39-40), fixes F2.** Wrap the whole body of the function in one `except (OSError, ValueError, RecursionError)` that returns "refused", and add a Task 5 case for a non-UTF-8 file. Criterion: the step prints JSON with `W-WORKER-SETTINGS-FAILED` and the original bytes are unchanged.
- **Task 1 (plan:42), fixes F9.** Write the check as `is False` and `== "false"`. Criterion: a test with a stored `0` gets "written".
- **Task 1 (plan:40), fixes F3.** Add a refusal, or a warning, when `git -C <wt> check-ignore -q -- .claude/settings.local.json` does not exit 0. Criterion: in a fixture repository without the ignore rule, the step reports `W-WORKER-SETTINGS-FAILED` and writes nothing.
- **Task 1 (plan:40), fixes F4.** Refuse when `real(wt) == main_checkout(main_common)`. Criterion: a test with a `worktree.json` pointing at the main checkout, run while the Orca list fails, leaves no settings file there.
- **Task 2 (plan:64), fixes F6.** Say the call sits at function level, directly above `try:`, outside the `if real(...)` block. Criterion: a test where source equals destination still writes the file.
- **Task 6 (plan:128), fixes F5.** Name the "not copied as is" note path (a tracked, differing file under `.dev/issues/<N>`) as the way to produce both warnings. Criterion: the test passes with Task 2's placement unchanged.
- **Task 4 (plan:91), fixes F7 and F8.** Point to the existing gates instead of paraphrasing them ("the idle, empty prompt gates apply unchanged; text after `❯` is never an empty prompt"). Drop "normally shows" until Task 7 has results, and drop the person-session claim. Criterion: the bullet contains "empty prompt" and contains no sentence that states unverified behaviour.
- **Task 2 acceptance (plan:68), fixes F11.** Narrow it to "when the copy step fails". Criterion: the sentence is true for `:573-575`.

## Self-report

Confidence: 0.7. The thing most likely to make me wrong is grading F1 as Blocking (Safety). It needs an existing local settings file narrower than 0644 that holds a secret, on a host where other users can reach the worktree. Another grader could reasonably call that Medium, which would turn the verdict into PASS with notes. The Python-version specifics in F2 come from memory of CPython's pathlib, not from reading it here.

Skipped: R2's imports and test lines `:760-775`. Nothing was run.
