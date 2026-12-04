# Requirements spec: close the secret-leak gaps in the archive save step (issue 1168)

Status: draft for comparison. Code facts were read from this worktree at `94f406cbd`; line numbers refer to it. Anything not read is marked UNVERIFIED.

## 1. Scope and design principles

Changes are limited to the save step of `scripts/worktree_cleanup.py`, its tests under `tests/worktree_cleanup/`, and `docs/user-guide/commands.md` lines 654 and 657. The rules of issue 881 stay: no `--force`, no `git branch -D`, no new file deletion, and every refusal reason names a path, a patch or an object id, never the matched text.

Four principles shape every decision below, so that the next person who adds a pattern or a scan source does not reopen these gaps:

- **P1. One block reader.** Every byte stream read from disk goes through one reader with one overlap constant. Today there are two copies (`file_has_secret` keeps 256 bytes, `_scan_stream` keeps 1024), which is how items 2 and 6 drifted apart.
- **P2. Pattern sets are named, not repeated.** Call sites pick a named set (tokens only, or tokens plus URL passwords) instead of writing `_bytes_have_secret(x) or _URL_CREDENTIAL_BYTES_RE.search(x)` inline (it appears at lines 2459, 2716 and 3030 today).
- **P3. Name checks derive from `SECRET_NAME_RE` only.** No hand-copied second regex. Where a check works on single tree-entry names instead of full paths, a parity test proves it agrees with `SECRET_NAME_RE` on full paths.
- **P4. Shared text is not refused.** Text already reachable from a remote-tracking ref is "shared" and is not refused; this is the rule the bundle step already follows (`rev-list --objects HEAD --not --remotes`, line 3063) and that `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` (test_archive.py line 1841) pins for patches. Every unshared byte that reaches the evidence repo must be scanned by name and by content.

## 2. Decisions on the open questions

| Question | Decision | Reason |
|---|---|---|
| Gap 1: whole patch or context lines only? | Neither: keep the added-line scan of patch text, and pin by test that context and removed lines are already covered. | Context and removed lines are always text of `HEAD`; an unshared `HEAD` blob is already scanned with both pattern families by `_bundle_local_commits`, and a shared one falls under P4 (section 3). |
| Gap 2: add the URL pattern to both scanners, or merge them? | Merge into one block reader with named pattern sets; tracked binaries use tokens plus URL passwords, ignored and untracked files keep tokens only. | One reader closes item 6 too; keeping ignored files on tokens only avoids new false refusals on notes that hold documented example URLs, which no gap asks for. |
| Gap 3: parse trees from existing output, or `ls-tree -r` per commit? | Parse tree objects out of the existing `cat-file --batch-all-objects --batch` output. | No new git call, it also covers trees that no commit points to, and it costs one pass over bytes already in memory; `ls-tree` needs one call per commit. |
| Gap 4: add `ls-files -z --cached`? Same hole in the worktree's own staged paths? | Yes, run it in each nested folder and register it in `_NESTED_READ_TAILS`. No hole in the worktree. | `ls-files` prints one line per index path, so a shared blob cannot hide a name; in the worktree every staged path that differs from `HEAD` is listed by `diff --cached --name-only` (`_with_cached(_NAMES_TAIL)`) and name-checked at line 3026, and a staged path equal to `HEAD` is `HEAD` content. |
| Item 7: crafted loose object | ACCEPT | Only a hand-made file can trigger it; the scan guards against accidental secrets, and the same class is already an accepted shortcut for packs in `_unread_git_data` (line 2605). |
| Item 8: quoted non-ASCII staged binary path | FIX | It refuses valid work; unquoting git's C-style header needs no new git call and stays fail-closed. |
| Item 11: `.superclaude/.gitignore` | ACCEPT | An untracked copy is saved and a tracked edited copy counts as a change; both err towards keeping or saving, never towards losing work. |

## 3. Gap 1: URL password on a context or removed line

**Finding (verified).** `_scan_tracked` (line 3019) scans only `_added_text(patch)` (line 2934). Both saved patches are made against `HEAD` (`_PATCH_TAIL`, line 298 ends in `HEAD`), so a context line and a removed line are, by definition of a diff, text of the `HEAD` version of that file. Two cases exist:

1. The `HEAD` blob of that file is not on any remote. Then it is listed by `rev-list --objects HEAD --not --remotes` (`_local_objects`, line 3059) and read through `_object_hit`, whose scanner `_git_object_hit` (line 2556) applies `SECRET_CONTENT_RES` and `_URL_CREDENTIAL_BYTES_RE` (line 2578). The save is refused with `possible secret in <path> (in the local commits)` (line 3134) before anything is written.
2. The `HEAD` blob is reachable from a remote-tracking ref. Then the text is shared, and P4 applies; the existing test at line 1841 asserts that a token on such a context line is not refused.

So no unshared byte of a context or removed line leaves unscanned. The review finding is correct only in the narrow sense that shared text is copied into the evidence repo unscanned, which is the deliberate policy.

**Requirements.**

- G1-R1. The save shall refuse when a context or removed line of either patch holds a token or URL password and the `HEAD` blob it comes from is not on a remote. (Already met; pinned below.)
- G1-R2. The save shall not refuse because of a token or URL password on a context or removed line whose `HEAD` blob is reachable from a remote-tracking ref.
- G1-R3. `_scan_tracked` shall carry a one-line comment stating the invariant (context and removed lines are `HEAD` text; unshared copies are scanned in `_bundle_local_commits`), so a later change of the diff base is seen as a change to this rule.

**Function changed.** `_scan_tracked`: comment only. No change to `_added_text`.

**False-positive policy.** Added lines: both families, as today. Context and removed lines: refused only through the local-object scan, never for shared text. A documented `postgres://user:pass@localhost` on a pushed line therefore never refuses; the same text in an added line or a local commit does, as today.

**Tests (test_archive.py, after line 2020).**

- `test_a_url_password_on_a_context_line_of_a_local_commit_is_refused`: `prep(case)`; `local_commit(case, "tracked.txt", b"one\ntwo\nthree\n" + URL_PASSWORD)`; then write `tracked.txt` as the same bytes plus `b"four\n"` (not committed). Assert that `raw_git(case.path, "diff", "HEAD")` holds `b"\n " + URL_PASSWORD.rstrip(b"\n")` (it is a context line), and that `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in tracked.txt (in the local commits)"`.
- `test_a_documented_example_url_on_a_shared_context_line_is_not_refused`: commit `doc.txt` holding `see postgres://user:pass@localhost/db\n` and make it shared by pushing it to the fixture's local bare origin (the exact helper is UNVERIFIED; `prep` sets the origin up at line 1664), then append a line and assert `read_work(case)` is an `UnsharedWork`.

**Failing-first status.** Both tests pass on the current code. A failing-first test for gap 1 does not exist without reversing the rule at line 1841. This conflicts with the issue's "Done when" for item 1 and is the one point the owner must confirm: closing item 1 as "already covered, pinned by test", or choosing the strict rule (scan every ` ` and `-` hunk line with both families, delete the test at line 1841, and accept refusals on every edit within three lines of a pushed fixture token or example URL). This spec recommends the first.

## 4. Gap 2: URL password in an unstaged binary change

**Finding (verified).** For a working-tree binary, `_scan_tracked` calls `first_secret` (line 3038), which calls `file_has_secret` (line 2403), which applies `_bytes_have_secret` only. The patch holds the change as `GIT binary patch` base85 text, which `_added_text` never sees (there is no `@@` line) and which cannot be scanned as text anyway. A staged binary is read as an index blob through `_object_hit` and does get the URL check, so the two paths disagree.

**Requirements.**

- G2-R1. A changed tracked binary that still exists in the working tree shall be refused when its bytes hold a token shape or a URL password, with reason `possible secret in <path>`.
- G2-R2. Ignored and untracked files (the `first_secret` call at line 3603) shall keep the token-only check.
- G2-R3. All file scans shall share one block reader (P1), which also closes item 6.

**Functions changed.**

- New `_stream_matches(path, patterns) -> bool`: `lstat`, regular files only, 1 MiB blocks, overlap `_SCAN_OVERLAP` (section 7, item 6).
- New module constants `_TOKEN_RES = SECRET_CONTENT_RES` and `_TOKEN_AND_URL_RES = (*SECRET_CONTENT_RES, _URL_CREDENTIAL_BYTES_RE)`.
- `file_has_secret(path, patterns=_TOKEN_RES)`: a link is checked by its link text against `patterns`; a regular file goes to `_stream_matches`; other entries return False, as today.
- `_scan_stream(path)` becomes `_stream_matches(path, _TOKEN_AND_URL_RES)`.
- `_scan_tracked` binary loop: `file_has_secret(full, _TOKEN_AND_URL_RES)` in place of `first_secret` (the name check already ran at line 3026 for every changed path).
- Same commit: lines 2716 and 3030 use `_TOKEN_AND_URL_RES` instead of the inline pair (P2).

**False-positive policy.** The whole file is scanned, as for staged binaries today (the index blob is scanned whole). A binary that holds an example connection string will now refuse in both states, which is the existing staged behaviour.

**Test.** `test_a_url_password_in_an_unstaged_binary_change_is_refused` (test_archive.py, next to line 1924): `prep(case)`; append `b"\x00" + URL_PASSWORD + b"\x00"` to `bin2.dat`; assert `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in bin2.dat"`. It fails today because `read_unshared_work` returns an `UnsharedWork`, so `refused` fails its `ArchiveResult` assertion.

## 5. Gap 3: secret-named path only in a dangling nested commit

**Finding (verified).** `scan_nested_repos` (line 2625) content-scans every object from `cat-file --batch-all-objects --batch`, but name-checks only the paths printed by `rev-list --objects --all --reflog --indexed-objects` and `log --all --reflog --name-only` (lines 2683-2692). Neither walks a commit that no ref or reflog entry reaches, so a dangling commit's `.env` is saved without a name check.

**Correction to the brief.** The brief says `SECRET_NAME_RE` matches only the last path component. That is not exact: its `\.env(\..*)?` branch lets `.*` cross a slash, so `a/.env.d/x.txt` matches although `x.txt` does not. A per-entry check that looks only at blob names would be weaker than today's full-path check. The rule below keeps exact parity (P3).

**Requirements.**

- G3-R1. Every tree object in a nested store, reachable or not, shall have each entry name checked, so that a secret-named path in any commit, stash or loose tree refuses the save.
- G3-R2. The entry rule shall give the same answer as `SECRET_NAME_RE.search(full_path)` for every path built from those entries: a non-tree entry (blob, link, gitlink) matches when `SECRET_NAME_RE.search(name)` does; a tree entry matches when `SECRET_NAME_RE.search(name + "/_")` does (true only for a folder whose name starts with `.env.`). A folder named `secrets` or `credentials` therefore does not refuse, as today for reachable history.
- G3-R3. A tree object that cannot be parsed shall refuse the save (fail closed).
- G3-R4. Reasons name the entry only: `possible secret in <folder>: a secret-named path in a git tree object (<entry>)`; an unparsable tree gives `<folder> could not be scanned (a tree object could not be read)`.
- G3-R5. The new check runs after the existing `rev-list` and `log` name checks and the new index check, so every reason the existing tests expect (full paths, lines 1250 and 1263) is unchanged; the tree scan is the backstop.

**Functions changed.**

- New generator `_batch_records(data) -> Iterator[tuple[str, bytes, int, int]]` yielding `(oid, type, start, stop)` and raising `ValueError` on a malformed header. The header loop of `_git_object_hit` moves into it; `_git_object_hit` keeps its exact return contract `(hit, readable, ids)`, mapping `ValueError` to `readable=False`.
- New `_tree_entries(data, start, stop, id_len) -> Iterator[tuple[int, bytes]]` yielding `(mode, name)`. Raw tree format is `<octal mode> <name>\0<binary id>`; `id_len` is `len(oid) // 2` (20 for a 40-hex store, 32 for a 64-hex one, matching `_OBJECT_ID_RE` at line 348). It raises `ValueError` when the space or NUL is missing, the name is empty, the mode is not octal, or fewer than `id_len` bytes remain. A tree entry is `mode & 0o170000 == 0o040000` (this also reads a `040000` written by old tools).
- New `_secret_tree_entry(data) -> tuple[str | None, bool]` (entry name, readable), using the two above. Names are decoded with `os.fsdecode`, as the history check does at line 2690.
- `scan_nested_repos`: one call after the index check of gap 4.

The `rev-list` and `log` reads stay. The tree scan covers everything they name, so removing them later is a possible clean-up, but not in this change.

**False-positive policy.** Same names as today's full-path check, now also for unreachable history. A nested repo that once committed `.env` and then rewrote history will refuse until its dangling objects are pruned; this is intended, because those objects are copied into the evidence repo.

**Tests (test_archive.py, after line 1265).**

- `test_a_secret_named_file_only_in_a_dangling_commit_refuses_the_save`: `folder = make_nested(case)`; write `.env` as `NAME=placeholder\n`, `git add -f .env`, commit, `git reset -q --hard HEAD~1`, `git reflog expire --expire=now --all`. The commit is now dangling (`ORIG_HEAD` still names it, but it is not under `refs/`, so `--all` does not reach it; UNVERIFIED on every git version, so the test also asserts `rev-list --all --reflog` in that folder does not list the commit), its objects remain, and its blob holds no token. Assert `scan(case, folder) == "possible secret in .dev/nested: a secret-named path in a git tree object (.env)"`. Today the scan returns None, so the test fails.
- `test_a_secret_folder_name_in_a_dangling_commit_does_not_refuse`: the same, but commit `secrets/readme.md` holding `hello\n`; assert the scan returns None. It passes today and guards the folder rule of G3-R2.
- `test_tree_entry_rule_matches_the_full_path_rule` (unit, no git): for each of `.env`, `x/.env.local`, `a/.env.d/x.txt`, `secrets/readme.md`, `k.pem`, `a.pem/x`, `dir/id_rsa`, `ok/notes.md`, assert `bool(SECRET_NAME_RE.search(p))` equals the entry rule applied to every component (folders as tree entries, the last as a blob). It fails when anyone edits `SECRET_NAME_RE` in a way that breaks the derivation.
- `test_an_unreadable_tree_object_refuses_the_save`: reply to `--batch-all-objects` with one well-formed header of type `tree` whose body is `b"100644 x"` (no NUL); assert the unreadable reason. Uses the `Case(..., replies=...)` pattern of line 1479.

## 6. Gap 4: index-only nested path that shares a blob

**Finding (verified).** `rev-list --objects` names a blob once (it is first named from `HEAD`'s tree), and the index is not in `log`. A path that exists only in the nested index and has the same bytes as a committed file is never name-checked.

**Requirements.**

- G4-R1. Every path in a nested folder's index shall be name-checked with `SECRET_NAME_RE`, with reason `possible secret in <folder>: a secret-named path in its index (<path>)`.
- G4-R2. A non-zero exit refuses with the existing `could not be scanned (git failed)`; output over the cap refuses through the existing `RefusedCommand` branch (line 2670).

**Function changed.** `scan_nested_repos`: add `git ls-files -z --cached` to the reads at lines 2650-2669 and to the return-code check at line 2672; split the output on `\0` and name-check each path with `os.fsdecode`, after the `log` check.

**Worktree side.** No change (see section 2).

**Tests.**

- `test_an_index_only_secret_named_file_equal_to_a_committed_file_is_refused` (test_archive.py, after line 1253): `folder = make_nested(case)` (it commits `a.txt` = `hello\n`); write `secrets.json` = `hello\n`, `git add secrets.json`, then delete the file from disk. Assert `scan(case, folder) == "possible secret in .dev/nested: a secret-named path in its index (secrets.json)"`. Today the scan returns None (the blob is named `a.txt`, no tree holds the name, so the gap 3 check does not catch it either), so it fails.
- `test_a_failing_scan_command_refuses_the_save` (line 1446): add `"ls-files"` to its parameters and to the handler's match.
- `test_nested_scans_run_only_through_the_registered_nested_shapes` (line 1501): assert `("git", "ls-files", "-z", "--cached")` is among the recorded commands.

## 7. Items 5 to 12

**Item 5, secret-named symlink under a nested `.git`: FIX.** In `_scan_git_folder`, the link branch (lines 2712-2720) checks only the link text; the name check at line 2725 is reached only by regular files. Requirement: a link outside `objects/` whose `rel` matches `SECRET_NAME_RE` shall refuse with `possible secret in <folder>/.git/<rel>`. Change: add `SECRET_NAME_RE.search(rel)` to the link branch's condition. Test `test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save`: `(folder / ".git" / "id_rsa").symlink_to("plain")`; assert `scan(...) == "possible secret in .dev/nested/.git/id_rsa"`. It fails today: the link text is clean, and the top-level `first_secret` skips every path under the scanned `.git` prefix (line 3604).

**Item 6, token across a 1 MiB read boundary: FIX.** One reader (section 4) with `_SCAN_OVERLAP = 64 * 1024` and the comment `shortcut: a token-shaped match longer than 64 KiB split across a block edge is missed; raise the overlap or bound the pattern if such tokens appear`. The bounded shapes (URL password at most about 550 bytes) were already covered by 1024; the unbounded JWT shape (`{10,}` segments, line 2332) needs its whole header and payload inside the window, which neither 256 nor 1024 gives. Rescanning 64 KiB per 1 MiB block costs about 6 percent of read time. Test `test_a_long_jwt_shape_split_across_a_block_edge_is_found` (next to line 482): build at run time `b"ey" + b"J" + b"h" * 30 + b"." + b"ey" + b"J" + b"p" * 3000 + b"." + b"s" * 43`, place it after `b" " * ((1 << 20) - 1500)` so the edge falls inside the payload, and assert both `file_has_secret` and `_scan_stream` return True. Both return False today.

**Item 7, crafted loose object: ACCEPT.** Reason in section 2. Change: one sentence added to the existing `shortcut:` text of `_unread_git_data` (line 2605) naming this case, so the accepted limit is recorded where the next reader looks.

**Item 8, quoted non-ASCII staged binary path: FIX.** `_new_blob_ids` (line 2973) accepts only `diff --git a/<p> b/<p>`; git writes `diff --git "a/caf\303\251.dat" "b/caf\303\251.dat"` for such a name, so `_staged_binary_hit` refuses at line 3009. Requirement: a header of two double-quoted tokens shall be unquoted with git's C-style rules (`\a \b \t \n \v \f \r \" \\` and three-digit octal) and accepted when the results are `a/<p>` and `b/<p>` with the same bytes `<p>`; anything else still gives no entry, so the path is still refused (fail closed). Change: a small `_c_unquote(token: bytes) -> bytes | None` used only by `_new_blob_ids`; no new git call. Tests: `test_a_staged_binary_with_a_non_ascii_name_is_saved` (stage `café.dat` holding `b"\x00clean"`, assert `read_work` is an `UnsharedWork`; it fails today with "could not be matched in the staged patch") and `test_a_staged_binary_with_a_non_ascii_name_and_a_token_is_refused_by_name` (assert the reason is `possible secret in café.dat`).

**Item 9, three test gaps: FIX (tests only).**

- Sorted object list after the bundle: `test_an_object_list_that_changes_after_the_bundle_is_refused`. With one local commit, a handler counts `rev-list --objects HEAD --not --remotes` calls and, on the second, returns `wc.Result(0, "", "", stdout_bytes=b"f" * 40 + b"\n")`. Assert the reason `a commit landed while the save was running`. It fails if the list half of the check at lines 3147-3150 is removed.
- Final `HEAD` comparison: `test_a_head_that_moves_after_every_check_is_refused`. With no local commits (no `rev-parse` inside the bundle step), the second `rev-parse HEAD` (line 3182) returns `"f" * 40`. Assert `the worktree changed while it was being checked`. It fails if the `HEAD` half at line 3182 is removed.
- Prune spy (test_verbs.py line 1154): read the reason with `inspect.signature(real).bind(*args, **kwargs).arguments.get("reason")` instead of `kwargs.get("reason")`. `reason` is a positional-or-keyword parameter of `remove_worktree` (line 3902), so a positional pass is possible today and the spy would miss it.

For these three the "fails without it" proof is a mutation: the pull request description records each test failing against a local edit that removes the guarded half (the edit is not committed).

**Item 10, no paths file for a commits-only save: ACCEPT.** The only reader, `_read_saved_edits` (line 3840), reads it through `_read_saved_item`, which returns `b""` when `archive_parts` finds no file (line 2797), and compares the result with the recorded empty `tracked_paths`; no reader requires the file.

**Item 11, `.superclaude/.gitignore`: ACCEPT.** Reason in section 2; verified in `classify_status` (lines 1277-1284).

**Item 12, documentation: FIX.** Verified in the verb handler: `archive` stops only on rules 1 to 5 (`d.rule < 6`, line 4826), and under `--as` also on any process inside (lines 4833-4848); a failed rule 6, 7 or 8 never stops it. Line 654: replace "`retire --as` keeps the idle floor and the pinning keeps" with "`retire --as` still applies the idle floor and pinning; `archive --as` never checks them". Line 657: add after the `--as` changes: "`archive`, with or without `--as`, is stopped only by rules 1 to 5; under `--as` a process inside also refuses it, and the idle floor and pinning never stop it." No test (documentation only).

## 8. Git read shapes and allowlist changes

One new read, no new allowlist entry needed for it to run, one entry added on purpose:

| Read | Where | Allowlist today | Change |
|---|---|---|---|
| `git ls-files -z --cached` | each registered nested folder (gap 4) | Already accepted in any folder by the generic table `_GIT_READ_SHAPES["ls-files"]` (lines 272-278: flags `-z`, `--cached` allowed, no plain argument) | Add `("ls-files", ("-z", "--cached"))` to `_NESTED_READ_TAILS` (line 341) |

Reason for the entry: every read the nested scan makes then sits in one table, and `_check_git_save` (line 541) confines that exact tail to registered nested folders. Nothing in the script calls `ls-files` today (only the table at line 272 names it), so no existing caller is narrowed. The smaller option, relying on the generic table with no edit, works but leaves the nested read set split across two tables.

Gap 3 and item 8 read nothing new: gap 3 parses bytes from `cat-file --batch-all-objects --batch` already read at line 2650, and item 8 parses the staged patch already read. Gap 2 reads the working file, as `file_has_secret` already does.

Test changes in `tests/worktree_cleanup/test_runner.py`:

- `NESTED_READS` (lines 600-613): add `["ls-files", "-z", "--cached"]`. `test_nested_read_shapes_only_for_a_registered_nested_folder` (line 729) then checks it is refused in the worktree, in an unregistered folder, with no folder, and with `--force` appended.
- The refused list of `test_a_new_shape_with_an_added_flag_or_another_ref_is_refused` (lines 649-695): add `["ls-files", "-z", "--cached"],  # nested only`, next to the `cat-file` entry at line 694.
- The generic `ls-files` form at line 518 (`-z --others --ignored --exclude-standard`) is a different tail and is unaffected.

## 9. Implementation order and commit slicing

Each commit carries its fix and its tests together, passes `uv run pytest tests/worktree_cleanup tests/commands`, `ruff check` and `ruff format --check src/ tests/` on its own, and its new tests are shown failing against the parent commit (recorded in the pull request description). Order: the shared reader first, because gap 2 builds on it; then the leak gaps; then the lower-risk items.

1. **Shared block reader (P1, P2) and item 6.** `_stream_matches`, `_SCAN_OVERLAP`, the named pattern sets, `file_has_secret(path, patterns)`, `_scan_stream` rewired; the inline pairs at lines 2716 and 3030 use the named set. Test: the long JWT test. Existing tests at lines 482, 497, 534 and 1517 must pass unchanged.
2. **Gap 2.** `_scan_tracked` binary loop uses `file_has_secret(full, _TOKEN_AND_URL_RES)`. Test: unstaged binary URL password.
3. **Item 5.** Name check on the link branch of `_scan_git_folder`. Test: secret-named link.
4. **Gap 4.** `ls-files -z --cached` read, `_NESTED_READ_TAILS` entry, `test_runner.py` lists, the two nested test updates. Test: index-only shared-blob file.
5. **Gap 3.** `_batch_records` extracted from `_git_object_hit` (no behaviour change; all current nested and `_object_hit` tests pass), then `_tree_entries`, `_secret_tree_entry` and the call in `scan_nested_repos`. Tests: dangling commit, folder guard, parity unit test, unreadable tree. Kept after gap 4 so that the gap 4 test proves the index check alone closes gap 4.
6. **Gap 1.** Invariant comment in `_scan_tracked` and the two pin tests.
7. **Item 8.** `_c_unquote` and the two non-ASCII tests.
8. **Item 9.** The three test changes.
9. **Items 7 and 12.** The shortcut sentence in `_unread_git_data` and the two documentation edits.

Commits 1 to 5 can be one pull request with commit 6 to 9; nothing in 6 to 9 depends on 1 to 5 except that the gap 1 pin test reads cleaner after P2.

## 10. Risks

| Risk | Effect | Handling |
|---|---|---|
| Gap 1 stays as policy, not code | The owner may expect a code fix and a failing-first test | Stated in section 3 as the one owner decision, with the strict alternative and its cost |
| `--remotes` trusts every remote-tracking ref, including refs of other remotes that `fetch --prune origin` does not refresh | Text on such a ref counts as shared for patches and for the bundle | Existing assumption of issue 881, not widened here; listed as a follow-up candidate |
| Unstaged binaries now get the URL check (gap 2) | A binary holding an example connection string refuses | Same as staged binaries today; the reason names the path so the person can see why |
| Dangling objects in nested repos now name-checked (gap 3) | A nested repo that rewrote away a committed `.env` refuses until its dangling objects are pruned (false refusal on valid work, from the person's view) | Intended: those objects are copied into the evidence repo; the reason says "git tree object" so the source is findable |
| A valid but unusual tree fails to parse | Refusal of valid work | Parser accepts any octal mode and both id widths; fail-closed is preferred to a silent skip |
| Overlap of 64 KiB | About 6 percent more read work; tokens over 64 KiB still split | Recorded as a `shortcut:` comment |
| `ls-files` reads the nested index; a nested repo's own config could ask git to run an index helper | Same exposure as the existing `rev-list --indexed-objects`, which also reads the index (UNVERIFIED whether git runs such a helper on a plain index read) | No new class of risk; not changed here |
| `_c_unquote` bug | A quoted path is still refused | Fail-closed by construction: no entry means refusal |
| Extracting `_batch_records` changes `_git_object_hit` | A regression in the worktree's local-object scan | Commit 5 does the extraction first with no behaviour change, gated by every existing test |

Out of scope, noted for follow-up: ignored and untracked files saved under `.dev/` get no URL-password check (G2-R2 keeps that on purpose); a plain-password URL in a `.dev` note reaches the evidence repo.

## 11. Acceptance criteria

1. Gaps 2, 3 and 4 each have a test that fails on `94f406cbd` and passes after the fix, and each refusal reason names a path, patch or object id and never the matched text (every new test asserts the secret string is absent from the reason).
2. Gap 1 has the two pin tests of section 3 and the invariant comment, and the owner's choice between "already covered" and the strict rule is recorded on issue 1168 before merge.
3. Items 5, 6, 8 and 9 are fixed with the tests of section 7; items 7, 10 and 11 are closed with the one-line reasons of sections 2 and 7; item 12's two documentation edits are made.
4. `_NESTED_READ_TAILS` holds the `ls-files` tail and `test_runner.py` lists it in `NESTED_READS` and in the refused-in-worktree list; no other allowlist entry changes.
5. Existing tests pass unchanged, in particular lines 1841 (shared context token accepted), 1250 and 1263 (history reasons), 482 and 1517 (block splits).
6. No change outside the save step of `scripts/worktree_cleanup.py`, `tests/worktree_cleanup/`, and `docs/user-guide/commands.md` lines 654 and 657. No `--force`, no `git branch -D`, no new file deletion.
7. `uv run pytest tests/worktree_cleanup tests/commands`, `ruff check` and `ruff format --check src/ tests/` pass.
