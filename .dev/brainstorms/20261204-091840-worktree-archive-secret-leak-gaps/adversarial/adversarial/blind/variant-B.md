# Spec: close the secret-leak gaps in the worktree archive save (issue 1168)

Baseline: this worktree at HEAD 94f406cbd. All line numbers below were read from that checkout.

## 1. Scope and approach

The change closes gaps 1 to 4 of issue 1168 and settles items 5 to 12, touching only the save step of `scripts/worktree_cleanup.py`, the three test files under `tests/worktree_cleanup/`, and lines 654 and 657 of `docs/user-guide/commands.md`.

Guiding rules for this spec:

- Reuse the scanners and the git output the save already produces. The spec adds **no new git read shape**; it adds one new git call that the existing generic read table already accepts.
- Every structural cleanup (an extraction, a merged loop) lands in its own commit before the fix that uses it, and keeps every existing test green with its expected outcome unchanged.
- No existing test changes its expected result. Tests are added; one test (the prune spy) is corrected because it is vacuous today.
- No `--force`, no `git branch -D`, no new file deletion. Every refusal reason names a path, an entry name or a patch name, never matched text.

## 2. Verified facts that drive the decisions

- **F1. Context and removed lines are HEAD text that is already shared or already scanned.** Both patches are `git diff ... HEAD` (`_PATCH_TAIL`, line 298). A context or removed line is therefore text of a HEAD blob. Every HEAD blob is either reachable from a remote-tracking ref, or is listed by `rev-list --objects HEAD --not --remotes` and content-scanned for tokens **and** URL passwords in `_bundle_local_commits` (lines 3124-3137, through `_object_hit` and `_git_object_hit`, lines 2576-2579). The brief's worry that "an unpushed local commit is not" shared is already covered: such text is refused today as "(in the local commits)". Gap 1 only ever republishes text that is already on a remote.
- **F2. Tokens on context lines are allowed on purpose.** `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` (`tests/worktree_cleanup/test_archive.py` line 1841) asserts that an edit next to a committed fake-token fixture saves.
- **F3. `first_secret` is also the scan of every untracked and ignored saved file** (line 3603). This worktree's own untracked `.dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/seed-brief.md` contains `postgres://user:pass@localhost`, so adding the URL pattern to `file_has_secret` would refuse an archive of this very worktree.
- **F4. `git ls-files -z --cached` is already allowed.** The generic table `_GIT_READ_SHAPES["ls-files"]` (lines 272-278) accepts the flags `-z` and `--cached` with no plain argument, in any folder. `_check_git_save` (lines 517-595) returns False for it, so the generic table decides. The script never calls `ls-files` today.
- **F5. Every tree object of a nested store is already in hand.** `scan_nested_repos` runs `cat-file --batch-all-objects --batch` (lines 2650-2654), which prints every object (reachable or not) as `<oid> <type> <size>\n<bytes>\n`; `_git_object_hit` (lines 2556-2582) already walks those records.
- **F6. A per-entry name check matches today's rule.** `SECRET_NAME_RE` (lines 2316-2320) is anchored `(^|/)...$`. Today `rev-list --objects` names trees as well as blobs and both are checked (lines 2683-2688), so a reachable directory named `secrets` already refuses. The only alternative whose match can cross a `/` is `\.env(\..*)?`, and the path component that starts with `.env.` is itself a tree entry. So "check every tree-entry name" refuses exactly the reachable paths refused today, plus the unreachable ones.
- **F7. This repo holds example URL passwords in tracked test files**, on real hosts (`tests/issue_watch/test_origin_parity.py` line 55 and `tests/unit/test_ccsession_tag.py` line 3733, both `github.com`) and on reserved hosts (`tests/skills/test_issue_post_guards.py` line 334 `db.example.test`; `tests/worktree_cleanup/test_archive.py` lines 1155 and 1994 `example.invalid`).
- **F8. The prune spy cannot see the reason.** `remove_worktree` is called with `reason` as a positional argument (lines 4655-4658), but the spy in `tests/worktree_cleanup/test_verbs.py` lines 1154-1156 reads `kwargs.get("reason")`, so `seen == [None]` holds whatever reason is passed.
- **F9. `archive` never evaluates rules 7 and 8.** The archive verb stops only when the deciding rule number is below 6 (line 4826); a failure of rule 7 (idle floor) or rule 8 (pinning) does not block it.

## 3. Decisions on the open questions

| Question | Decision | One-sentence reason |
|---|---|---|
| Gap 1: whole patch or context only | Scan context **and** removed lines (in addition to added lines) for the URL-password pattern only, with documentation hosts exempt on those two line kinds; tokens stay added-lines-only. | Both line kinds are copied into the evidence repo with the same exposure (F1); the issue names URL passwords, and the token rule on context lines is a pinned, deliberate policy (F2). |
| Gap 2: add URL to `file_has_secret`, or merge scanners | Neither as worded: the unstaged-binary check calls `_scan_stream` (tokens and URL, 1024-byte tail) directly, and `file_has_secret`'s duplicate loop is folded into `_scan_stream(path, urls=False)`. | Adding URLs to `file_has_secret` widens the untracked and ignored file scan and would refuse ordinary notes (F3); folding the loops removes duplication and fixes the 256-byte tail (item 6). |
| Gap 3: parse trees from cat-file, or `ls-tree -r` per commit | Parse tree entries out of the existing `cat-file --batch-all-objects` output. | No new git command or stdin path, one pass also covers dangling trees that no commit names, and per-commit `ls-tree` scales with the number of commits. |
| Gap 4: `ls-files -z --cached`; same hole in the worktree? | Call `git ls-files -z --cached` in each nested folder; no allowlist entry is needed (F4). The worktree has no such hole. | The worktree's staged and unstaged paths come from `diff --name-only -z` per path (lines 2911-2916), never from a blob listing, and its local commits from `log` (line 3125). |
| Item 7 (crafted loose object) | ACCEPT. | See section 8. |
| Item 8 (quoted non-ASCII staged binary path) | ACCEPT. | See section 8. |
| Item 11 (`.superclaude/.gitignore`) | ACCEPT. | See section 8. |

## 4. Gap 1: URL password on a context or removed line of a patch

**Requirements.**

- R1.1 The save shall refuse when a context line (` `) or removed line (`-`) inside a hunk of `tracked-changes.patch` or `tracked-changes-staged.patch` holds a URL password whose host is not a documentation host.
- R1.2 The refusal reason shall be exactly `possible secret in a context or removed line of <patch name>`.
- R1.3 The added-line check and its reason `possible secret in an added line of <patch name>` shall stay unchanged and run first.
- R1.4 Token shapes on context and removed lines shall stay allowed (F2).
- R1.5 Lines outside hunks (file headers, `index` lines, `GIT binary patch` base85 blocks) shall not be scanned, as today.

**Functions to change** (all in `scripts/worktree_cleanup.py`):

- Extract `_hunk_text(patch: bytes, marks: bytes) -> bytes` from `_added_text` (lines 2934-2949): the same hunk walk, keeping every in-hunk line whose first byte is in `marks`, without that byte. `_added_text(patch)` becomes `return _hunk_text(patch, b"+")`, so its direct test at `test_archive.py` lines 1863-1865 still holds.
- Add one bytes regex beside `_URL_CREDENTIAL_BYTES_RE` (line 2438): the existing `_URL_CREDENTIAL_PATTERN` followed by a negative lookahead that skips documentation hosts. A documentation host is, case-insensitively, `localhost`, `127.0.0.1`, `[::1]`, any name ending in `.example`, `.invalid`, `.test` or `.localhost`, and `example.com`, `example.net`, `example.org` or any subdomain of them (the names reserved for documentation and testing by RFC 2606 and RFC 6761). The host must end at a `:`, `/`, whitespace or end of text, so `localhost.evil.net` is not exempt. Because the password part `[^/\s@]{1,256}@` cannot contain `@`, the host after it is fixed and the lookahead cannot be dodged by backtracking.
- In `_scan_tracked` (lines 3028-3031), after the added-line check of each patch, scan `_hunk_text(patch, b" -")` with the new regex and raise `_Refuse` with R1.2.

**False-positive policy.** Added lines keep the strict pattern, so the existing tests at lines 1997-2012 (`example.invalid` on added lines) keep refusing. On context and removed lines a documentation host never refuses, which covers the brief's `postgres://user:pass@localhost` and the reserved-host fixtures of F7. A real-host example (F7: `github.com` lines) still refuses when an unpushed edit sits within three lines of it or deletes it. The remedy is to commit and push the edit, or keep the worktree; nothing is lost because a refusal keeps the worktree.

**Regression tests** (`tests/worktree_cleanup/test_archive.py`, after line 2020):

- `test_a_url_password_on_a_context_or_removed_line_is_refused`, parametrized over `line` in `("context", "removed")` and `staged` in `(False, True)`. Fixture: before `prep(case)`, write `case.repo.main / "cfg.txt"` = `b"a\nurl = https://user:hunter2pass@db.corp.internal/r\nb\n"`, so `prep` commits it and it is on the remote (otherwise the bundle scan refuses it first, F1). Then edit line `b` to `b edited` (context) or delete the URL line (removed); for `staged`, `git add cfg.txt` and write the HEAD bytes back. Assert `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in a context or removed line of " + (STAGED if staged else TRACKED)`. It fails today because `_scan_tracked` reads added lines only, so `read_work` returns `UnsharedWork`.
- `test_a_documentation_url_on_a_context_line_is_not_refused`: same fixture with `postgres://user:pass@localhost/db` and `https://u:pw@db.example.test/x` on two lines; edit a neighbour line; assert `read_work` returns `UnsharedWork`. It fails if the exemption is removed (guards R1.1's host clause).

## 5. Gap 2: URL password in an unstaged binary change

**Requirements.**

- R2.1 A working-tree binary change (a path in `diff --numstat -z HEAD` with `-` counts that exists in the working tree) shall be refused when its file bytes hold a token shape or a URL password, with reason `possible secret in <path>`.
- R2.2 The untracked and ignored file scan (`first_secret` at line 3603) shall keep its current pattern set (tokens only).

**Functions to change.**

- `_scan_tracked` lines 3036-3041: replace `first_secret(worktree, [path])` with `_scan_stream(os.path.join(worktree, path))`. The name is already checked in the loop at lines 3023-3027 (the binary paths are a subset of `paths`, both from `diff ... HEAD`), so dropping `first_secret`'s name check loses nothing.
- `_scan_stream` (lines 2446-2462) is unchanged except for the keyword added for item 6 (section 8).

This matches the staged-binary path, which already reads the index blob through `_git_object_hit` with both pattern families (lines 2576-2579).

**False-positive policy.** The full URL pattern applies, as it already does to staged binaries and to nested `.git` files. A binary file that embeds a password URL is rare; F3 is why the wider untracked scan is left alone.

**Regression test.** `test_a_url_password_in_an_unstaged_binary_change_is_refused` (`test_archive.py`, next to line 1923): `prep(case)`; append `b"\x00https://user:hunter2pass@db.corp.internal/r\x00"` to `bin2.dat` (a committed binary, so numstat reports `-` counts); do not stage. Assert `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in bin2.dat"`. It fails today because `file_has_secret` checks tokens only. Add a `staged-restored` parameter (stage it, write the HEAD bytes back) as a guard that passes today and after.

## 6. Gap 3: secret-named path only in a dangling nested commit or tree

**Requirements.**

- R3.1 A nested repository shall be refused when any tree object in its store, reachable or not, has an entry whose name matches `SECRET_NAME_RE`, with reason `possible secret in <folder>: a secret-named path in its history (<entry name>)`. The wording is the same as the existing history reasons on purpose (see section 13).
- R3.2 A tree object whose bytes cannot be parsed shall refuse the save with `<folder> could not be scanned (a tree object could not be read)` (fail closed).
- R3.3 The check runs after the existing `rev-list` and `log` name checks, so their reasons (and the exact strings asserted at `test_archive.py` lines 1250-1252 and 1263-1265) still win for reachable paths.

**Functions to change.**

- Extract `_batch_objects(data: bytes) -> Iterator[tuple[str, bytes, int, int]]` from `_git_object_hit` (lines 2564-2581): yields `(oid, type, start, stop)` per record and raises `ValueError` on a malformed header or a missing trailing newline. Rewrite `_git_object_hit` on top of it, keeping its return contract `(hit, readable, ids)` exactly, including the partial `ids` on an unreadable list. This is a behaviour-preserving commit; the existing tests (for example `test_an_object_list_that_cannot_be_read_refuses_the_save`, line 1479) must pass untouched.
- Add `_secret_tree_entry(data: bytes) -> str | None`, raising `ValueError` when unreadable. For every record of type `b"tree"`, walk `<octal mode> SP <name> NUL <raw id>` entries, where the raw id is `len(oid) // 2` bytes (20 for SHA-1, 32 for SHA-256; any other `oid` length is unreadable). An entry is unreadable when the space or NUL is missing, the mode is empty or not octal digits, the name is empty or holds `/`, or the id runs past `stop`. Return `os.fsdecode(name)` of the first entry where `SECRET_NAME_RE.search` matches (F6 shows no directory special case is needed).
- In `scan_nested_repos`, after the loop over `history` (line 2692), call `_secret_tree_entry(objects.stdout_bytes or b"")` and return R3.1 or R3.2.

**False-positive policy.** For reachable trees the entry check refuses exactly what today's full-path checks refuse (F6). The only new refusals are secret-named entries in trees no ref or reflog reaches, which is the gap itself. Git-written trees always parse, so R3.2 refuses only hand-made or damaged stores.

**Regression tests** (`test_archive.py`, after line 1265):

- `test_a_secret_named_path_only_in_a_dangling_object_refuses_the_save_by_name`, parametrized over `kind` in `("commit", "tree")`. Fixture: `folder = make_nested(case)`; write a file `plain\n` under `tmp_path` and `blob = git_in(folder, "hash-object", "-w", file).strip()`; `git_in(folder, "update-index", "--add", "--cacheinfo", f"100644,{blob},keys/id_rsa")`; `tree = git_in(folder, "write-tree").strip()`; for `commit`, `git_in(folder, "commit-tree", tree, "-m", "dangling")` (no ref, no reflog entry); then `git_in(folder, "update-index", "--force-remove", "keys/id_rsa")`. Precondition asserts (they document the gap): `b"id_rsa"` is in neither `raw_git(folder, "rev-list", "--objects", "--all", "--reflog", "--indexed-objects")` nor `raw_git(folder, "log", "--format=", "--name-only", "-z", "--no-renames", "-m", "--all", "--reflog")`. Assert `scan(case, folder) == "possible secret in .dev/nested: a secret-named path in its history (id_rsa)"`. It fails today: the content `plain` holds no token, the loose files are in `ids`, and no name check sees `id_rsa`, so `scan` returns None.
- `test_a_tree_object_that_cannot_be_parsed_refuses_the_save`: in the style of line 1479, a reply handler returns `stdout_bytes=b"<40 hex> tree 5\nabcde\n"` for `--batch-all-objects`. Assert the R3.2 reason. Without the fail-closed branch the bad tree is skipped and the test fails.

## 7. Gap 4: index-only nested path that shares a blob

**Requirements.**

- R4.1 Every path in a nested repository's index shall be name-checked, with reason `possible secret in <folder>: a secret-named path in its index (<path>)`.
- R4.2 A failure of the index read shall refuse as the other nested reads do (`could not be scanned (git failed)`, or `its git output is too large`).

**Functions to change.** In `scan_nested_repos`, inside the existing `try` (lines 2649-2671), add `index = runner.run(["git", "ls-files", "-z", "--cached"], cwd=folder, binary=True)`; include `index.returncode` in the failure check at lines 2672-2677; after the tree check, split `index.stdout_bytes` on `b"\0"`, `os.fsdecode` each, and refuse on the first `SECRET_NAME_RE` match. With `-z`, names are printed verbatim, one line per index entry, so a blob shared with another path cannot hide it.

**False-positive policy.** The index holds paths the folder already has or is about to commit; a secret name there is exactly what the existing path rules target. No new false-refusal class.

**Regression tests.**

- `test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name` (`test_archive.py`, after the gap 3 test): `folder = make_nested(case)` (it commits `a.txt` = `hello\n`); `write(folder / "secrets.json", "hello\n")`; `git_in(folder, "add", "secrets.json")`; `os.remove(folder / "secrets.json")` (so the top-level file scan cannot see the name). Precondition: `b"secrets.json" not in raw_git(folder, "rev-list", "--objects", "--all", "--reflog", "--indexed-objects")` (the shared blob is named `a.txt`, which sorts first in both the index and the tree). Assert `scan(case, folder) == "possible secret in .dev/nested: a secret-named path in its index (secrets.json)"`, and that `case.run()` is not ok and the clone does not exist (as at lines 1159-1161). It fails today because nothing reads index names.
- Extend `test_a_failing_scan_command_refuses_the_save` (line 1445) with a `ls-files` case whose handler fails `git ls-files -z --cached`; expect `.dev/nested could not be scanned (git failed)`.
- In `test_nested_scans_run_only_through_the_registered_nested_shapes` (line 1501), assert `("git", "ls-files", "-z", "--cached") in shapes`.

## 8. Items 5 to 12

| Item | Decision | Detail |
|---|---|---|
| 5. Secret-named symlink in a nested `.git` | **FIX** | In `_scan_git_folder`, the link branch (lines 2712-2720) shall also refuse when `SECRET_NAME_RE.search(rel)` matches, with the existing reason `possible secret in <folder>/.git/<rel>`. Test `test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name` (after line 1402): `(folder / ".git" / "id_rsa").symlink_to("plain-target")`; assert `scan(case, folder) == "possible secret in .dev/nested/.git/id_rsa"`. Fails today: the link text holds no token, so the branch continues. |
| 6. Token across a 1 MiB read edge | **FIX in part, ACCEPT the rest** | Fold `file_has_secret`'s regular-file loop (lines 2414-2422) into `_scan_stream(path, *, urls: bool = True)`; `file_has_secret` keeps its symlink branch and returns `_scan_stream(path, urls=False)` otherwise, so its tail grows from 256 to 1024 bytes and one block reader remains. Test `test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge` (near line 482): bytes `b"x" * ((1 << 20) - 300) + b" " + b"eyJ" + b"a" * 500 + b"." + b"b" * 20 + b"." + b"c" * 20 + b" tail"`; assert `file_has_secret` is True. Fails today: the kept 256 bytes lose `eyJ`. ACCEPT the residual, one line: only the unbounded JWT shape can run past 1 KiB before its match completes, and finding it at an exact block edge would need unbounded memory, so the 1024-byte tail is the stated limit for both scanners. |
| 7. Crafted loose object repeating a packed id | **ACCEPT** | The save guards against accidental secrets; a loose file holding other bytes under a packed object's id must be built on purpose by someone who could publish the secret directly, and no allowed git command reads a loose object by its file path. |
| 8. Quoted non-ASCII staged binary path | **ACCEPT** | It fails closed with the path named (`_staged_binary_hit`, line 3009), and a fix needs either a C-quote parser for `diff --git` headers or a new `diff --raw --no-abbrev` read shape (the code notes at lines 2976-2977 that `--raw` abbreviates ids even with `--full-index`), both new surface for a rare name. |
| 9a. Object-list comparison after the bundle untested | **FIX (test only)** | `test_a_remote_ref_that_moves_during_the_bundle_step_is_refused`: `prep(case)`; `local_commit(case)`; a git hook (`hook_git`, line 1709) that, before `bundle verify`, runs `git update-ref refs/remotes/origin/main HEAD` in the worktree, so HEAD is unchanged but the local object list shrinks. Assert `refused(case, tmp_path, untouched=False) == "saved copy failed: a commit landed while the save was running"`. It passes today and fails if `or sorted(_local_objects(...)) != ids` (line 3149) is removed. |
| 9b. Final HEAD comparison untested | **FIX (test only)** | `test_a_commit_made_after_the_bundle_step_is_refused`: `prep(case)`; an unstaged edit of `tracked.txt` only (no local commit, so the bundle step returns early); a hook that, before the third `diff ... --binary` call (the re-read at line 3181), runs `git commit --allow-empty -q -m x`. The patches stay equal, HEAD moves. Assert reason `saved copy failed: the worktree changed while it was being checked`. Fails if `or _read_head(runner, worktree) != tip` (line 3182) is removed. |
| 9c. Prune spy reads keyword arguments only | **FIX (test only)** | In `test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree` (`test_verbs.py` lines 1154-1156), bind the call: `bound = inspect.signature(real).bind(*args, **kwargs); bound.apply_defaults(); seen.append(bound.arguments["reason"])`. Today the spy would record `None` even if prune passed a reason positionally (F8). Show the test fails by temporarily passing `"x"` for `reason` at line 4657; do not commit that edit. |
| 10. No paths file for a commits-only save | **ACCEPT** | By design an empty list gets no file, like an empty patch, and the only reader, `_read_saved_edits` (line 3856), reads a missing file as empty through `archive_parts` (lines 2794-2803) and compares it with the recorded empty tuple. |
| 11. `.superclaude/.gitignore` not ignored | **ACCEPT** | An untracked or tracked copy is real state git does not ignore, so counting it as saved state or a change (lines 1277-1295) is the conservative outcome: it costs one small saved file and never lets a removal lose an edit. |
| 12. Docs wording | **FIX (docs only)** | Line 654: after "`retire --as` keeps the idle floor and the pinning keeps." add "`archive --as` never checks them, because it removes nothing." Line 657: after "For `retire --as` the other rules apply as written." add "`archive`, with or without `--as`, stops only on rules 1 to 5; it never checks rules 7 and 8." Evidence: F9 (line 4826). No test. |

## 9. Git read shapes and the allowlist

**New git read shapes: none.**

- Gap 1, gap 2, item 5 and item 6 add no git call.
- Gap 3 reuses the `cat-file --batch-all-objects --batch` output that `scan_nested_repos` already reads (entry in `_NESTED_READ_TAILS`, line 344).
- Gap 4 adds one call, `git ls-files -z --cached` with `cwd` set to the nested folder. It is accepted by `_GIT_READ_SHAPES["ls-files"]` (lines 272-278), which allows `-z` and `--cached`, zero plain arguments, in any folder (F4). Adding it to `_NESTED_READ_TAILS` would add an allowlist entry with no security gain, because `_check_git_save` would accept it only in registered nested folders while the generic table still accepts it everywhere.

**Allowlist and allowed-shape tests.**

- `_WORKTREE_READ_TAILS` (line 307) and `_NESTED_READ_TAILS` (line 341): no change.
- `tests/worktree_cleanup/test_runner.py`: no change to `WORKTREE_READS` (line 566), `NESTED_READS` (line 600), the refused list (lines 649-695) or `test_nested_read_shapes_only_for_a_registered_nested_folder` (line 729). Add `["git", "ls-files", "-z", "--cached"]` to the accepted generic-read list beside line 518, so a later narrowing of the generic table fails a test before it breaks the nested scan.
- `tests/worktree_cleanup/test_archive.py` line 1501: assert the `ls-files` call is made (section 7).

## 10. Implementation order and commit slicing

Each commit passes `uv run pytest tests/worktree_cleanup tests/commands`, `ruff check` and `ruff format --check src/ tests/` on its own. Each fix commit holds its test; before committing, confirm the new test fails with the fix reverted (the "fails without" evidence).

1. `refactor: extract _batch_objects from _git_object_hit` (no behaviour change, no new test).
2. `fix: name-check tree entries of every nested object (gap 3)`: `_secret_tree_entry`, its call, both gap 3 tests.
3. `fix: name-check the nested index (gap 4)`: the `ls-files` call, the gap 4 test, the failing-command case, the shape assertions in `test_archive.py` and `test_runner.py`.
4. `refactor: extract _hunk_text from _added_text` (no behaviour change).
5. `fix: scan context and removed lines for URL passwords (gap 1)`: the regex, the `_scan_tracked` check, both gap 1 tests.
6. `refactor: fold file_has_secret into _scan_stream (item 6)`: the `urls` keyword, the 1024-byte tail, the item 6 test (this commit changes behaviour only by the longer tail).
7. `fix: scan unstaged binary changes for URL passwords (gap 2)`: the one-line `_scan_tracked` change and the gap 2 test.
8. `fix: refuse a secret-named link in a nested .git (item 5)`.
9. `test: cover the object-list and final HEAD checks and bind the prune spy (item 9)`.
10. `docs: archive never checks the idle floor or pinning (item 12)`.

Gaps come first (commits 1 to 7) as the issue's pick-up note asks. Items 7, 8, 10 and 11 need no commit; their one-line reasons go into the pull request body and the issue's closing comment.

**Effort shape.** Production code: about 60 added lines and about 15 removed (the duplicate block loop and the inline record walk). Tests: about 11 new tests and 3 edited ones.

## 11. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| False refusal: gap 1 on a real-host example URL near an edit (F7, `github.com` lines) | An archive of unpushed edits next to such a line is refused; the worktree is kept | Documentation hosts are exempt; the reason names the patch; committing and pushing the edit clears it. Accepted cost. |
| False refusal: removing a real-host password line (gap 1, removed line) | Cleaning a credential out of a pushed file blocks archiving the unpushed cleanup | Same remedy (push the cleanup). The removed text is already on the remote (F1), so refusing is still correct for the evidence repo. |
| False refusal: binary file embedding a password URL (gap 2) | Archive refused | Same rule already applies to staged binaries; rare. |
| Wider scan by accident | Adding URLs to `first_secret` would refuse ordinary notes (F3) | R2.2 keeps `first_secret`'s pattern set; the gap 2 change is confined to `_scan_tracked`. |
| Hostile or damaged tree object | Archive refused with R3.2 | Fail closed by design; git-written trees always parse. |
| Extraction changes behaviour (`_batch_objects`, `_hunk_text`, `_scan_stream`) | Silent regression in an existing scan | Each extraction is its own commit with all existing tests unchanged and green, including the unreadable-list test at line 1479 and the `_added_text` test at line 1863. |
| Larger nested output (index listing, tree walk) | `its git output is too large` on very big nested repos | Same cap (`SAVE_MAX_BYTES`) and same reason as the existing nested reads; tree parsing is linear in the bytes already read. |
| Reason leaks matched text | A secret printed in a log | Every new reason names a patch, a path or a tree-entry name; each new test passes the secret to `refused(...)` or `assert_names_only`, which assert it is absent. |
| Test fixture depends on git ordering (gap 4) | Test passes on current code, so it does not prove the gap | The precondition assert on the `rev-list` output proves the hidden name in the fixture itself. |

## 12. Acceptance criteria

Matching the issue's "Done when":

1. Gaps 1 to 4 are fixed. Each has a regression test (sections 4 to 7) that fails on 94f406cbd and passes after its commit; the evidence (test name plus the failing assertion on the old code) is recorded in the pull request body.
2. Every refusal added by this change names a patch, path or tree-entry name only; each new refusing test asserts the secret text is absent from the reason.
3. Items 5, 6 (in part), 9 and 12 are fixed, each code or test fix with a test that fails without it (item 9's tests fail when the line they guard is removed; item 12 is docs only). Items 6 (residual), 7, 8, 10 and 11 are closed with the one-line reasons in section 8.
4. No existing test changes its expected outcome. The prune spy test changes only how it reads the argument.
5. `_WORKTREE_READ_TAILS` and `_NESTED_READ_TAILS` are unchanged; the only new git call is `git ls-files -z --cached` in a nested folder, pinned in `test_runner.py` and `test_archive.py`.
6. No `--force`, no `git branch -D`, no new file deletion; nothing outside the save step of `scripts/worktree_cleanup.py`, `tests/worktree_cleanup/` and `docs/user-guide/commands.md` lines 654 and 657 changes.
7. `uv run pytest tests/worktree_cleanup tests/commands`, `ruff check` and `ruff format --check src/ tests/` pass.

## 13. Follow-up candidates (not in this change)

Recorded for the owner to decide; none is part of this change.

- **Drop the now-redundant nested name reads.** After gaps 3 and 4, the tree-entry check plus the index check name-check every path that `rev-list --objects --all --reflog --indexed-objects` and `log --all --reflog --name-only` do (F6). Because R3.1 reuses their reason text, both calls (and their two `_NESTED_READ_TAILS` entries) could later be deleted with only the shape lists in `test_runner.py` (line 600), the shape assertion at `test_archive.py` line 1501 and the `rev-list` case of line 1445 changing. Kept here to hold the scope to the gaps.
- **Unused allowlist entry.** `("diff", ("--raw", "-z", "--no-renames", "--full-index", "--cached", "HEAD"))` (line 315, listed in `test_runner.py` line 573) is not called anywhere in the script (a search for `--raw` finds only the table). Removing it shrinks the allowlist.
- **Tokens on context lines.** Extending gap 1 to token shapes would reverse the policy pinned at `test_archive.py` line 1841 and would refuse edits next to the many fake-token fixtures in this repo's tests.

UNVERIFIED in this spec: the RFC numbers for the reserved documentation names (from memory, not re-read); the ordering claim inside `rev-list` for shared blobs (the gap 4 test's precondition assert checks it at run time instead of relying on it).
