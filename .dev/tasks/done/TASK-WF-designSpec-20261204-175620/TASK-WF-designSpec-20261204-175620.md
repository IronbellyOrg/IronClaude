---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261204-175620
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Close the secret-leak gaps in the worktree archive save (issue 1168)

Source: ./source.md
Goal: The save step of `/sc:worktrees archive` and `retire --as` refuses a secret that today reaches the evidence repository unscanned (gaps 1 to 4 of issue 1168), settles items 5 to 12 of the issue, and carries the two Low findings of review 1206, each with a test that fails without its change.

## Constraints

- Scope: `scripts/worktree_cleanup.py` (save step only), `tests/worktree_cleanup/`, one test in `tests/commands/test_worktrees_command.py`, and two sentences of `docs/user-guide/commands.md`. Nothing else changes.
- MR in the tasks below means `.dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md`, the normative requirements the source design points at. It holds the exact regexes, probe table, tree-parser contract, reason strings, test names and test-list edits. "Design" means `./source.md`. Line numbers in `scripts/worktree_cleanup.py` and in the test files were read at commit 94f406cbd and still hold at the time of writing; re-read each range before editing it.
- The two Low findings of review 1206 (Augment on MR) are part of this plan and take precedence over MR where they differ. Finding one: the documentation-host exemption of MR section 4 allows at most nine labels before `.test`, `.example`, `.invalid` or `.localhost`, so a valid name such as `a.b.c.d.e.f.g.h.i.j.test` is refused; Task 5 widens the bound. Finding two: MR's sentence S for item 12 omits that `archive --as` also stops when the process scan fails; Task 13 uses the corrected sentence. The same review's High finding (the cut-tail pattern anchored at the start of the tail) was checked and does not reproduce, because the pattern has no start anchor and is applied with `search`; no task changes it.
- No `--force`, no `git branch -D`, no new file deletion in production code. Test fixtures act only inside their own temporary repositories.
- Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text.
- Each task lands as its own commit in task order. An extraction task is behaviour-preserving: every existing test passes unchanged. Each fix task holds its tests, and each of its red tests is run against the parent commit and observed failing before the fix is kept; the evidence goes to `./artifacts/` as the task says.
- Gates that every task must leave green: `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check`, `uv run ruff format --check src/ tests/`.
- One new git read shape (`ls-files -z --cached`, nested folders only) and one changed tail (`--root` on `_LOCAL_PATHS_TAIL`); no other git command or shape is added.
- Items 8, 10 and 11 of issue 1168 are closed as accepted with the one-line reasons of MR section 10 and change no code or test: a quoted non-ASCII staged binary path still refuses and names the path (Task 7 extends the same refusal to unstaged changes), a save with only local commits writes no paths file and its reader treats a missing file as empty, and an untracked or tracked `.superclaude/.gitignore` stays counted as saved state. Those reasons, the follow-up candidates of MR section 21 and the red-run evidence go into the pull request description; no follow-up issue is filed by this work.

## Phase 1: Nested repository scans (gaps 3 and 4)

## Task 1: Extract `_batch_objects` from `_git_object_hit`

Edit `scripts/worktree_cleanup.py`. Add `_batch_objects(data: bytes) -> Iterator[tuple[str, bytes, int, int]]` that frames the output of `git cat-file --batch` and `--batch-all-objects --batch` (`<oid> <type> <size>` line, body, newline) and yields `(oid, type, start, stop)` per record, with exactly the framing rules of the loop in `_git_object_hit` (2556-2582): a header of three space-separated parts whose third is all digits, and a newline byte after the body. It raises `ValueError` where that loop returns "not readable". Rebuild `_git_object_hit` on it so its return triple `(hit, readable, ids)` is unchanged, including the partial `ids` on an unreadable list (`ValueError` maps back to `(None, False, ids_so_far)`). Dependents: `scan_nested_repos` (2678) and `_object_hit` (2965, called by `_staged_binary_hit` 3015 and `_bundle_local_commits` 3130). Design section 4 and MR section 7 describe the contract.

Acceptance criteria:
- `_batch_objects` exists, is a generator, and raises `ValueError` for each input the old loop reported as unreadable (header not three parts, third part not digits, body not followed by a newline, body running past the data).
- `_git_object_hit` returns exactly the same triple as before for every input, including the partial id set on an unreadable list.
- Every existing test in `tests/worktree_cleanup/test_archive.py` passes unchanged, in particular the unreadable object list test (near line 1479) and the clean packed store test (near line 1288), and `uv run pytest tests/worktree_cleanup tests/commands` passes.

## Task 2: Refuse a secret-named path that exists only in an unreachable nested object (gap 3)

Depends on: Task 1

Edit `scripts/worktree_cleanup.py`. Add `_secret_name_part(name: str) -> str | None` (split on `/` and on newline, return the first non-empty part that `SECRET_NAME_RE` (2316) matches) and `_secret_tree_entry(data: bytes) -> str | None` (raises `ValueError`) that reads every record of type `tree` from `_batch_objects` and checks every entry name, directories (`40000`) and gitlinks (`160000`) included. Entry grammar `mode SP name NUL id`: mode is one to six octal digits, name is one or more bytes holding no `/` and no NUL, id is raw binary of width 20 or 32 taken from the length of the record's own header id (40 or 64 hex); any other length, bad mode, missing separator, empty name, name with `/`, truncated id or trailing bytes is unreadable. In `scan_nested_repos` (2625), after the `history` loop (ends 2692) and before `_scan_git_folder` (2693), call it on `objects.stdout_bytes`: `ValueError` returns `<folder> could not be scanned (a tree object could not be read)`; a part returns `possible secret in <folder>: a secret-named path in its history (<part>)`. No new git read. Add tests to `tests/worktree_cleanup/test_archive.py` after line 1265 using helpers `make_nested` (1102), `scan` (1112), `git_in`: the real-git dangling fixture parametrized over commit, tree and commit-packed (plumbing `hash-object -w`, `update-index --add --cacheinfo`, `write-tree`, `commit-tree`, `repack -a -d --keep-unreachable`), with in-test precondition asserts that the name is absent from the `rev-list --objects --all --reflog --indexed-objects` and `log` outputs; no-git parser unit tests for valid trees (both id widths, empty tree, directory entry, gitlink, newline name, blob record ignored) and unreadable trees (the ten cases of MR section 7); the per-part parity test against the full-path rule; and a propagation test that monkeypatches `_secret_tree_entry` to raise `ValueError` and asserts the exact reason. Exact test names, fixtures and reasons are in MR section 7.

Acceptance criteria:
- A nested repository whose only secret-named path sits in a commit or tree that no ref or reflog reaches (loose and packed) is refused with the exact reason above and writes nothing; the dangling-fixture red tests fail on the parent commit and pass after the change, recorded in `./artifacts/t2-red.log`.
- A clean packed store still passes (the clean-store test near line 1288 is unchanged), and reachable-path refusals keep their exact existing reasons (tests near lines 1250 and 1263 unchanged).
- A reason never holds a raw newline and never holds content; the parser unit tests cover both id widths and every unreadable case.
- `scan_nested_repos` still has `archive_worktree` (3600) as its only caller and its return type is unchanged.

## Task 3: Refuse an index-only nested path that shares a blob (gap 4)

Depends on: Task 2

Edit `scripts/worktree_cleanup.py`. In `scan_nested_repos`, inside the existing `try` (2649-2671), add `runner.run(["git", "ls-files", "-z", "--cached"], cwd=folder, binary=True)`, add its return code to the failure check (2672-2677), and after the Task 2 tree check split its output on NUL, skip empty records and refuse on the first `_secret_name_part(os.fsdecode(raw))` with `possible secret in <folder>: a secret-named path in its index (<part>)`. Add `("ls-files", ("-z", "--cached"))` to `_NESTED_READ_TAILS` (341-347); `Runner._check_git_save` (541-546) then refuses the call outside a registered nested folder before the generic table is read. Edit `tests/worktree_cleanup/test_runner.py`: append `["ls-files", "-z", "--cached"]` to `NESTED_READS` (600-613); add a nested-only `ls-files` entry to the refused list of `test_a_new_shape_with_an_added_flag_or_another_ref_is_refused` (647-695) after the `cat-file` entry near 694; do not add it to `WORKTREE_READS`, `WORKTREE_WITH_INPUT` or the generic list near 518. Edit `tests/worktree_cleanup/test_archive.py`: add the index-only test parametrized over `secrets.json` and `secrets/a.txt` (committed `a.txt` blob reused through `update-index --add --cacheinfo`, no working file), the newline-name test, and the clean repeated-blob control (MR section 8); extend `test_a_failing_scan_command_refuses_the_save` (1446) with an `ls-files` case and the handler condition near 1450; add the `ls-files` assertion to `test_nested_scans_run_only_through_the_registered_nested_shapes` (1501).

Acceptance criteria:
- An index-only `secrets.json` or `secrets/a.txt` that shares a blob with a committed file is refused with the index reason; the red test asserts in-fixture that the name is absent from the `rev-list --indexed-objects` and `log` outputs, fails on the parent commit, and passes after the change (`./artifacts/t3-red.log`).
- The clean repeated-blob control is accepted, and a failing or oversized `ls-files` read refuses with `git failed` or `its git output is too large`.
- The runner accepts `ls-files -z --cached` only in a registered nested folder: accepted there, refused in the worktree, in an unregistered folder, with no folder, and with an added flag.
- `_GIT_READ_SHAPES` and every other tail are unchanged.

## Phase 2: Patch scans (gap 1 and the HEAD side of binary changes)

## Task 4: Extract `_hunk_lines` and rebuild `_added_text` on it

Edit `scripts/worktree_cleanup.py`. Add `_hunk_lines(patch: bytes) -> Iterator[tuple[bytes, bytes]]`, the one walker of a unified patch. It splits on newline; a line starting `diff --git ` leaves the hunk; a line starting `@@` enters a hunk and yields `(b"@", tail)` where `tail` is the text after the second `@@` (leading space kept) or `b""`; inside a hunk a line whose first byte is `+`, space or `-` yields `(that byte, line[1:])`; every other line (file headers, `index`, mode lines, `GIT binary patch` base85 lines, the `\` no-newline marker) is skipped. It never raises, is linear, and never changes or returns the patch bytes. Rewrite `_added_text` (2934-2949) as `b"\n".join(p for k, p in _hunk_lines(patch) if k == b"+")`. Its only caller is `_scan_tracked` (3029). Design section 4 and MR section 4 give the contract.

Acceptance criteria:
- `_added_text` returns byte-identical output for every input; its direct test (near `tests/worktree_cleanup/test_archive.py` 1852-1865, including the `++` line case) and every added-line URL and token test pass unchanged.
- `_hunk_lines` yields kind `b"@"` entries carrying the header tail, and never yields lines of a base85 binary block or file headers.
- `uv run pytest tests/worktree_cleanup tests/commands` passes with no test edited.

## Task 5: Refuse a URL password on a context line, a removed line or a hunk-header tail (gap 1)

Depends on: Task 4

Edit `scripts/worktree_cleanup.py`. Beside `_URL_CREDENTIAL_BYTES_RE` (2438) add `_DOC_HOST_EXEMPTION`, `_URL_CONTEXT_BYTES_RE` (`_URL_CREDENTIAL_PATTERN` plus the exemption, case-insensitive, a separate compiled pattern), `_URL_CUT_TAIL_RE` and `_HUNK_TAIL_CUT`, exactly as MR section 4 gives them, with one change that carries Low finding one: in both label groups of the exemption replace the repeat `{0,8}` by `{0,125}` so any documentation name up to the DNS limit (253 characters, 126 labels before the last one) is exempt; every quantifier stays bounded and the `shortcut:` comment above the pattern states that names beyond the DNS limit are not exempt. Add `_context_has_url_password(patch: bytes) -> bool`: collect kinds space, `-` and `@` from `_hunk_lines`, join payloads with a newline, return True when `_URL_CONTEXT_BYTES_RE` matches, or when a header tail (one leading space removed) is at least `_HUNK_TAIL_CUT` bytes long and `_URL_CUT_TAIL_RE` matches. In `_scan_tracked` (3019), inside the loop at 3028-3031 and after each patch's added-line check, raise `_Refuse("possible secret in a context or removed line of " + name)`. Leave `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE` and `_URL_CREDENTIAL_BYTES_RE` (2434-2438) unchanged; added lines keep the strict pattern. Reword the comment at 2433 to `# scheme://user:password@host.example, the password being any non-empty text. Every part is bounded.` Set `_HUNK_TAIL_CUT` to the length the measuring test observes and record it in `./artifacts/t5-cut-length.log`. Add the tests of MR section 4 to `tests/worktree_cleanup/test_archive.py` after line 2020 (helpers `prep` 1645, `raw_git` 1638, `refused` 1683, `read_work` 1679, `PATCH_FLAGS`, `TRACKED`, `STAGED`): context and removed placement for working and staged patches, the header-tail test, the cut-tail test with its measuring step, the measuring test, the documentation-host and second-credential controls, the INV-007 guard parametrized over added line, staged binary and nested git file, and the no-git probe test over the 24 probes of MR section 4 plus three new probes for Low finding one: a name with ten labels before `.test` is not refused, a name of 126 labels before `.test` is not refused, a name of 130 labels before `.test` is refused (accepted false refusal). The probe test also asserts that `_URL_CREDENTIAL_BYTES_RE` still matches every probe.

Acceptance criteria:
- A password URL on a real host sitting on a context line, a removed line or only in a hunk-header tail, in the working or the staged patch, is refused with `saved copy failed: possible secret in a context or removed line of <patch name>`; each red test asserts its precondition in-test, fails on the parent commit and passes after (`./artifacts/t5-red.log`).
- A documentation-host URL (`localhost`, `.example`, `.invalid`, `.test`, `.localhost`, `example.com`, `example.net`, `example.org`, ports, quotes, queries, brackets) on a context line or header tail is not refused, a second credential after one is refused, and `a.b.c.d.e.f.g.h.i.j.test` is exempt, which is the fix for Low finding one.
- Added-line refusals, `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` (near line 1841), the `@@` test (1852-1865) and the `example.invalid` added-line tests (near 1997-2012) pass unchanged.
- The measured run time of the exemption on two crafted 200 KB inputs is recorded in `./artifacts/t5-regex-timing.log`; the claim stays "not a full worst-case analysis".

## Task 6: Extract `_index_blob_ids` and keep `_new_blob_ids` as a wrapper

Edit `scripts/worktree_cleanup.py`. Generalise `_new_blob_ids` (2973-2997) into `_index_blob_ids(patch: bytes, side: int) -> dict[str, str]` where side 0 is the old id and side 1 the new id of the first `index <old>..<new>` line of each file section, with the same header rule (a quoted name gives no entry). Keep `_new_blob_ids(staged)` as `return _index_blob_ids(staged, 1)` so `_staged_binary_hit` (caller at 3004) and every existing test are untouched. Behaviour-preserving.

Acceptance criteria:
- `_new_blob_ids` returns the same dictionary as before for every input, and `_staged_binary_hit` is not edited.
- `_index_blob_ids(patch, 0)` returns old ids, with the all-zero id kept as printed.
- `uv run pytest tests/worktree_cleanup tests/commands` passes with no test edited.

## Task 7: Scan the HEAD version of every changed binary file for a URL password

Depends on: Task 1, Task 5, Task 6

Edit `scripts/worktree_cleanup.py`. Add `_old_binary_hit(runner, worktree, sections) -> str | None` where each section is `(patch name, patch, binary paths)`: build `{old id: path}` from `_index_blob_ids(patch, 0)`, skip all-zero ids and deduplicate (after that, read nothing and return None when no id remains, as `_object_hit` does, keyed on the id set that is left and not on the list of binary paths (F1)), read the ids in one `_read(runner, worktree, ["cat-file", *_CAT_FILE_TAIL], stdin)` call, iterate records with `_batch_objects`, return the path of the first record whose bytes match `_URL_CONTEXT_BYTES_RE` (tokens accepted, documentation hosts exempt), and refuse when the set of ids read differs from the set requested. Failure modes: a binary path with no complete old id refuses with `<path> could not be matched in <patch name>`; output over the cap refuses through `_read`; unreadable output or a missing object refuses with `git objects could not be read back`. In `_scan_tracked`, after the staged-binary check (3042-3045), call it over the working and staged patches and raise `_Refuse("possible secret in the HEAD version of " + hit)`. Do not change `_git_object_hit`, `_object_hit` or the existing staged reason at 3009. Tests in `tests/worktree_cleanup/test_archive.py` after the gap 1 tests (MR section 5): the red test parametrized over deleted-working, deleted-staged and modified-working (the HEAD blob of `urlbin.dat` committed and pushed through `prep`), the two controls (clean deleted binary, documentation-host binary), and the edit of `test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only` (near 1910-1920): replace `assert read == []` with one batch read of the shared HEAD blob and rename it as MR section 18 says, keeping its acceptance assertions.

Acceptance criteria:
- A deleted or modified binary whose HEAD blob holds a real-host password URL is refused with `possible secret in the HEAD version of <path>`; the red test fails on the parent commit and passes after (`./artifacts/t7-red.log`).
- A clean deleted binary and a documentation-host HEAD binary are accepted; `test_a_token_in_a_changed_binary_file_is_refused_by_name` (near 1923) passes unchanged.
- A save with no changed binary file and a save whose only changed binary is a newly added file (old id all zeros) are both accepted without an empty cat-file read: `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` is the unchanged text-only case and a new control test "a staged new binary only is saved" is the all-zero case (F1).
- `_git_object_hit` and `_object_hit` have no edit, and `cat-file --batch` is issued through the existing worktree shape with object ids on standard input.

## Phase 3: One block reader and unstaged binary changes (item 6 and gap 2)

## Task 8: Fold `file_has_secret` into the shared block reader with a 1024-byte tail (item 6)

Edit `scripts/worktree_cleanup.py`. Give `_scan_stream` (2446-2462) a keyword-only parameter `urls: bool = True` (False skips `_URL_CREDENTIAL_BYTES_RE`, tokens still checked). Give `file_has_secret` (2403-2422) a keyword-only parameter `urls: bool = False`: it keeps its `lstat` dispatch and symlink branch (the link text is checked with the token shapes and, when `urls` is True, the URL pattern; the target is never opened), returns False for any other non-regular entry, and for a regular file returns `_scan_stream(path, urls=urls)`, so its own 256-byte block loop is removed and both scans keep a 1024-byte tail. Put the comment `# shortcut: a JWT whose segments together run past 1 KiB, or a "-----BEGIN ... PRIVATE KEY-----" header longer than 1 KiB, split across a 1 MiB block edge is missed; bound those patterns or keep a longer tail if such tokens appear.` on the `keep = 1024` line, and a one-line comment at each definition naming its default (`_scan_stream` True because `_scan_git_folder` (2725) needs URL checks; `file_has_secret` False because `first_secret` (2428) must stay token-only for notes). Add `test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge` near `tests/worktree_cleanup/test_archive.py` line 482 (a 500-byte JWT segment placed so the 1 MiB edge falls inside it; both `file_has_secret` and `_scan_stream` return True).

Acceptance criteria:
- The new test fails on the parent commit for `file_has_secret` (the kept 256 bytes lose the start of the token) and passes after (`./artifacts/t8-red.log`).
- Existing one-argument calls keep their meaning: `file_has_secret` tests at 488, 491, 505, 546, 763, 769, 1016-1020 and `_scan_stream` tests at 1521-1529 pass unchanged, and `first_secret` (2425) and `_scan_git_folder` (2725) need no edit.
- The residual (unbounded JWT and private-key header shapes) is recorded only in the `shortcut:` comment; no completeness claim is made.

## Task 9: Refuse a URL password in an unstaged binary change (gap 2)

Depends on: Task 8

Edit `scripts/worktree_cleanup.py`. In the unstaged-binary loop of `_scan_tracked` (3036-3041) replace `first_secret(worktree, [path])` with `file_has_secret(os.path.join(worktree, path), urls=True)` (the path was already name-checked at 3023-3027, and a vanished file still raises `OSError` and refuses as today). Leave `first_secret` (2425-2430) code unchanged and add the comment `# shortcut: saved .dev and .superclaude files get name and token checks only, no URL-password check, so a real password pasted into a note is copied to the evidence repo; add urls=True here once the follow-up chooses between refusing, warning and a per-note allow marker.` Add tests to `tests/worktree_cleanup/test_archive.py` next to line 1923 (MR section 6): `test_a_url_password_in_an_unstaged_binary_change_is_refused` parametrized over in-block and across the 1 MiB edge and over working and staged-restored (`bin2.dat`, asserting the `-\t-` numstat precondition and `saved copy failed: possible secret in bin2.dat`), the clean control, and the link-text unit test near line 1010 (default token-only, `urls=True` checks link text, target never opened).

Acceptance criteria:
- An unstaged binary change holding a real-host password URL is refused by path with no evidence clone created; the working cases fail on the parent commit and pass after (`./artifacts/t9-red.log`), the staged-restored case is a guard that passes before and after.
- A clean unstaged binary change is saved, and untracked or ignored `.dev` notes holding a URL are still not refused (`file_has_secret` default stays token-only).
- The refusal reason is the path only.

## Phase 4: Local root commits and nested link names (items 5 and 7)

## Task 10: List the files of a local root commit (`--root` on `_LOCAL_PATHS_TAIL`)

Edit `scripts/worktree_cleanup.py`: add `--root` right after `-m` in `_LOCAL_PATHS_TAIL` (303-306); `_WORKTREE_READ_TAILS` (318) and the `log` read at 3125 follow through the constant, and `_NESTED_PATHS_TAIL` (338) is unchanged. Edit `tests/worktree_cleanup/test_runner.py`: insert `"--root"` after `"-m"` in the `log` entry of `WORKTREE_READS` (566-589) and in the bad-flag `log` entry of the refused list (663-675), so it stays the registered tail plus one added flag. Add to `tests/worktree_cleanup/test_archive.py` (MR section 9) `test_a_secret_name_hidden_by_a_byte_identical_file_in_a_local_root_commit_is_refused`: an orphan branch root commit holding `a.txt` and a byte-identical `secrets.json` with `log.showRoot` set to false in the repository config, asserting in-test that `secrets.json` is absent from the `rev-list --objects HEAD --not --remotes` output and from the old `log` tail output, and the control with `b.txt`. Correct assumption A-005 of the design in the pull request description only; the design file is not edited here.

Acceptance criteria:
- With `log.showRoot=false`, a local orphan root commit that hides `secrets.json` behind a byte-identical `a.txt` is refused with `possible secret in secrets.json (in the local commits)`; the red test fails on the parent commit and passes after (`./artifacts/t10-red.log`), and the control with a harmless name is saved.
- The allowlist accepts the new `log` tail and refuses it with an added flag; no other tail changed.
- If the orphan-root fixture cannot run through `read_work` on the CI git, the test is skipped with the recorded reason and the reason is stated in the pull request description.

## Task 11: Refuse a secret-named link in a nested `.git` (item 5) and record item 7

Edit `scripts/worktree_cleanup.py`. In `_scan_git_folder` (2699-2731), the link branch outside `objects/` (2715-2720) also refuses when `SECRET_NAME_RE.search(rel)` matches, with the existing reason `possible secret in <folder>/.git/<rel>`; links inside `objects/` keep refusing first (2713-2714). Append to the `shortcut:` text of `_unread_git_data` (2600-2608, caller `_scan_git_folder` 2727) the sentence `A loose file named by the id of an object cat-file listed is taken as that object without decoding it, so a hand-made file holding other bytes under that id is not scanned as git data (item 7 of issue 1168, accepted: it must be made on purpose).` Add `test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name` after `tests/worktree_cleanup/test_archive.py` line 1402 (a link `.git/id_rsa` to a plain target refuses with `possible secret in .dev/nested/.git/id_rsa`, and a link `.git/plain-link` to the same target is accepted).

Acceptance criteria:
- The secret-named link is refused by name although its text holds no token; the test fails on the parent commit and passes after (`./artifacts/t11-red.log`), and the benign link control is accepted.
- `test_a_link_under_objects_refuses_the_save` (near 1373) and `test_a_link_outside_objects_is_scanned_by_its_text_only` (near 1393) pass unchanged.
- Item 7 is closed by the comment sentence alone; no test and no code change for it.

## Phase 5: Test protections and documentation (items 9 and 12)

## Task 12: Protect the object-list, final HEAD and prune-reason checks with tests (item 9)

Edit tests only. In `tests/worktree_cleanup/test_archive.py` add `test_an_object_list_that_changes_after_the_bundle_is_refused` (after `prep` and `local_commit` (1673), install `case.runner.replies["git"]` to count calls whose argv is exactly `["git", "rev-list", "--objects", "HEAD", "--not", "--remotes"]` and on the second, the re-read at 3149, return the real list plus a fake object id; assert the reason `saved copy failed: a commit landed while the save was running`, that the handler fired once and the count is 2) and `test_a_head_that_moves_after_every_check_is_refused` (an unstaged edit only, no local commit; on the second `["git", "rev-parse", "HEAD"]` call, the read at 3182, return forty `f`; assert `saved copy failed: the worktree changed while it was being checked`, fired once, count 2). In `tests/worktree_cleanup/test_verbs.py` (spy in `test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree`, 1146-1165) add a helper `_reason_of(fn, *args, **kwargs)` that binds with `inspect.signature(fn).bind(...)`, applies defaults and returns `arguments["reason"]`, use it in the spy so a positional reason is seen (`remove_worktree` takes `reason` as its eighth parameter, and prune passes it positionally at 4655-4658), keep every existing assertion, and add `test_the_prune_spy_reads_a_positional_reason` with an inert callable of `remove_worktree`'s signature. Record mutation proofs in `./artifacts/t12-mutation.log`: remove the guarded line (3149, 3182, and the reason argument at 4657 set to `"x"`), run the test, see it fail, restore the line.

Acceptance criteria:
- Each of the three tests fails when the line it guards is removed or changed, shown in `./artifacts/t12-mutation.log`, and every mutation is restored before the commit (`git diff` of `scripts/worktree_cleanup.py` is empty for this task).
- The new tests pass on the unmodified code, and each asserts that its injected reply was consumed, so an unrelated refusal cannot make it pass.
- The control test fails against the old keyword-only extraction and passes with `_reason_of`.

## Task 13: Document that `archive` never evaluates idle floor and pinning, with a guide test (item 12)

Edit `docs/user-guide/commands.md`: the `--as <label>` row of the options table (currently line 661, ends "`retire --as` keeps the idle floor and the pinning keeps. A worktree holding a nested checkout ...") and the eight-rules paragraph (currently line 664, ends "For `retire --as` the other rules apply as written."); find both by their text, the line numbers moved after commit 94f406cbd. Insert the corrected sentence S, which carries Low finding two, once right after "`retire --as` keeps the idle floor and the pinning keeps." in the row, and once right after "For `retire --as` the other rules apply as written." in the paragraph: S = "`archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save." S matches `scripts/worktree_cleanup.py` (`archive` stops when `d.rule < 6` at 4826; under `--as` it stops on a failed process scan at 4833-4839 and on a process inside at 4840-4848). The shared rules block `RULES_UNDER_AS` must stay verbatim and the command file `src/superclaude/commands/worktrees.md` is not edited. Add `test_guide_distinguishes_archive_save_from_retire_idle_and_pinning` to `tests/commands/test_worktrees_command.py`: read the guide section like `test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces` (164-168), assert `section.count(S) == 2` and `RULES_UNDER_AS in section`, and assert the script text holds `in use: the process scan failed` and `d.rule is not None and d.rule < 6`, so the sentence cannot drift from the code.

Acceptance criteria:
- The new test fails on the parent commit (S is absent) and passes after (`./artifacts/t13-red.log`); `test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces` and `test_the_shared_block_matches_the_script` pass unchanged.
- The sentence names the failed process scan, so it is accurate for the case Low finding two raised, and it is present exactly twice in the guide's `/sc:worktrees` section.
- `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check` and `uv run ruff format --check src/ tests/` pass for the whole change.
