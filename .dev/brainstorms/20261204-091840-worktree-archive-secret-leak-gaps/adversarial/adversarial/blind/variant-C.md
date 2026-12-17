# Archive Save Secret-Check Requirements

## Scope and evidence

This specification closes the four publication gaps in issue 1168 and gives a final disposition for items 5-12. It changes the save step, not removal eligibility, branch handling, restoration or evidence layout.

Verified inputs are the seed brief, both enrichment documents, the live issue body, and the source and tests in this checkout. The implementation file is `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py`. Regression tests belong in `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_runner.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_verbs.py`. Documentation changes are confined to the existing `--as` option and rules paragraph in `/home/coder/workspaces/worktrees/IronClaude/issue-1168/docs/user-guide/commands.md`, with a focused check in `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/commands/test_worktrees_command.py`.

Every refusal introduced here shall identify only the affected relative path, nested folder or patch filename. It shall not interpolate credential bytes, link targets, object bodies or command stderr. Existing private temporary-folder cleanup remains unchanged. No force flag, unsafe branch deletion, new deletion operation, dependency, command option or user-configured exception mechanism is authorized.

## Decisions on the open questions

1. Scan URL credentials in added, context and removed hunk payloads of both patches, not headers or encoded binary blocks. Reason: removed and unchanged payloads leave the machine too, but filenames and binary encodings are not source text.
2. Keep token-shape checks on added text only. Reason: the existing clean-context-token test explicitly permits a committed token fixture and changing that policy would add unrelated false refusals.
3. Reuse `_scan_stream` for regular files through `file_has_secret`, and add URL checking to the latter's symlink-text branch. Reason: one existing regular-file scanner already checks both pattern families without opening non-regular entries.
4. Keep the 1024-byte overlap but do not claim it solves arbitrarily long tokens. Reason: the JWT-like and private-key patterns have unbounded portions; item 6 is accepted explicitly below, rather than hidden behind an insufficient larger constant.
5. Parse tree bodies from the already-read all-object output, with no per-commit subprocess. Reason: this covers dangling trees as well as dangling commits without broadening the command boundary.
6. Add the exact nested read `ls-files -z --cached`. Reason: its path list is not collapsed by shared blob identity; the outer staged path union already uses the cached NUL-delimited diff and needs no corresponding command.
7. Accept items 7, 8 and 11 as stated below. Reason: they respectively require a separate object-integrity contract, already fail safely, and protect potentially user-authored state.

The narrow context/removed-line example exception shall accept only the literal placeholder URL `postgres://user:pass@localhost`, with an actual host boundary immediately after `localhost` (end, whitespace, quote, closing parenthesis, slash or a decimal port followed by a boundary). It shall not accept `localhost.evil`, other passwords, other users, other schemes or another credential elsewhere on the same line. Added text and raw file/object scans retain their current strict URL policy. This is an explicit inert-example tradeoff, not a claim that credential-like text can generally be classified as real or fake.

## Four required leak fixes

### 1. URL password on a patch context line

`_scan_tracked` shall check every added, context and removed text-hunk payload for URL credentials before any evidence write. `_added_text` shall remain the source of added-token checks. Add one hunk-payload iterator shared by the new URL checks; reset on each `diff --git` header, enter at `@@`, remove exactly one diff marker, and ignore the no-newline marker. Do not concatenate adjacent lines without their newline boundaries. Existing added-line reason strings shall remain stable; a new context/removal hit shall produce `possible secret in <patch filename>`.

False-positive policy: only the precisely bounded placeholder exception above applies to context and removed payloads. Token-looking context, token-looking filenames and ordinary patch headers shall remain accepted. A removed non-placeholder URL shall refuse even when it came from an already-pushed commit, because the saved patch still republishes it.

Failing-first test: `test_context_and_removed_url_password_refuse_patch_save`, in the archive tests, parameterized over working/staged and context/removed. Build a shared baseline containing `https://user:hunter2pass@example.invalid/r` with adjacent clean lines, then edit a neighboring line or remove the URL line. For staged-only coverage, stage the edit and restore the working bytes. Use `prep`, real fixture Git and `refused`; assert the relevant patch filename, no password in the reason or captured output, unchanged worktree snapshot and no evidence clone. Today `_added_text` discards the only credential-bearing line, so phase 1 succeeds.

Add passing controls for the exact placeholder in context/removal, credential-free URLs, existing token context and header-only token names. Negative controls shall reject the placeholder plus a second real URL and the misleading host suffix. Assert positive controls actually contain their intended payload in the patch so fixture drift cannot make them vacuous.

### 2. URL password in an unstaged binary change

`file_has_secret` shall delegate regular files to `_scan_stream`, preserving its lstat-based treatment of directories, pipes and symlinks. Its link-text branch shall use both existing pattern families without following the target. `_scan_tracked` and `first_secret` shall continue using this shared entry point. No binary-patch decoding is permitted: inspect the live bytes, while staged content continues through `_staged_binary_hit` and `_object_hit`.

False-positive policy: regular-file bytes and symlink target text use the current strict URL pattern, including its existing bounds; there is no binary-file placeholder exemption. Clean NUL-containing files and credential-free URLs shall pass. This also deliberately aligns untracked saved-file URL checking with nested Git files.

Failing-first test: `test_unstaged_binary_url_password_refuses_by_path`, in the archive tests. After `prep`, append a NUL-delimited, non-token-shaped password URL to tracked `bin.dat`, without staging. Assert numstat identifies the file as binary, phase 1 refuses exactly by `bin.dat`, the password never reaches notes/stdout, and neither evidence nor worktree content changes. It currently passes because `file_has_secret` checks token patterns only. Parameterize placement wholly within a block and across the 1 MiB boundary, using a bounded URL whose required prefix exceeds 256 bytes; add clean binary and link-target-not-followed controls.

### 3. Secret-named file only in a dangling nested commit

`_git_object_hit` shall gain an opt-in nested-tree-name check; `_object_hit` shall keep its existing content-only behavior. Extend the parsed result with a separate first tree-entry-name hit, updating both production callers, `_object_hit` and `scan_nested_repos`. Existing historical-path checks shall run before reporting this extra hit so their current path-specific reasons remain stable.

For each tree body, parse successive octal mode, space, nonempty entry name, NUL and fixed-width binary object ID. Derive ID width from the validated enclosing header ID: 20 bytes for 40 hex digits, 32 for 64. A missing terminator, truncated ID, invalid mode/header or unconsumed body shall refuse with the existing unreadable-object-list category. Parse inside the declared body bounds, never by searching the entire batch for names. Tree-name scanning shall not depend on ref reachability. Report a new name hit using only the nested folder path.

False-positive policy: apply `SECRET_NAME_RE` to each non-directory entry basename, including symlinks and gitlinks, without decoding failures losing bytes. Do not introduce substring matching or treat a directory named `secrets` as a secret file solely because this new parser encounters it. Existing reachable-history checks are not loosened. Credential-looking filenames may be valid work, but matching the existing secret-file-name rule remains a deliberate refusal.

Failing-first test: `test_secret_named_file_only_in_dangling_nested_commit_refuses`, in the archive tests. Start with `make_nested`, write harmless bytes to `secrets.json`, create its blob/tree/commit using plumbing fixture commands without updating any ref or reflog, and leave no working file. Assert the object listing contains the commit while history and index contain no secret path. Then assert a folder-only refusal and no evidence write. Current scanning reads harmless object content but never checks that tree entry name.

Add an unreachable tree without a commit, a clean dangling tree, harmless bytes under a secret-named file, a non-ASCII clean basename and malformed/truncated synthetic batch responses. Exercise both ID widths with deterministic parser fixtures; no claim about availability of a particular Git build is required. Include a dangling `secrets/readme.txt` directory control.

### 4. Index-only nested path sharing another file's blob

`scan_nested_repos` shall read and name-check every nonempty NUL-delimited index path through `ls-files -z --cached`. Add its exact shape to `_NESTED_READ_TAILS`. A command failure or output-cap refusal shall stop saving, using the existing Git-failed/output-too-large categories. Do not deduplicate by object ID or rely on a working file existing. A hit shall name the nested folder and index path, not blob content.

False-positive policy: use the unchanged `SECRET_NAME_RE` against each full index path, preserving literal bytes with filesystem decoding. Quoting, spaces and byte-identical content shall not exempt a path. Clean repeated blobs shall pass.

Failing-first test: `test_index_only_secret_name_sharing_blob_refuses`, in the archive tests. Commit harmless `aaa.txt` in `make_nested`; install an index-only `secrets.json` entry with exactly that blob using fixture plumbing, never creating the working file or committing the entry. Verify the index lists both names, history lacks the new name and rev-list's selected blob name is `aaa.txt`. Assert refusal naming `secrets.json`, no matched text and no evidence writes. It currently passes because history excludes the index and the object listing supplies only the harmless name. Include a clean index-only repeated-blob control.

## Decisions on remaining issue items

**5. Secret-named nested Git symlink: FIX.** In `_scan_git_folder`, check `SECRET_NAME_RE` on a symlink outside `objects/` before scanning its target text; preserve the unconditional refusal of links inside `objects/`. Test `test_secret_named_git_symlink_refuses_without_following_target` creates `.git/id_rsa` pointing at harmless text and asserts that path alone is reported; it currently passes. Keep the existing benign-link acceptance control.

**6. Arbitrarily long split token: ACCEPT.** The bounded overlap remains a heuristic limit for unusually long JWT-like/private-key matches; increasing 256 to 1024 through scanner reuse improves consistency but does not solve the issue's longer-than-1-KiB case. No completeness claim shall be made for these unbounded patterns.

**7. Crafted loose object shadowing a packed ID: ACCEPT.** `_unread_git_data` recognizes a listed loose pathname by ID, not by verifying that physical file's decoded payload; hostile object-store integrity is outside this accidental-secret follow-up and remains an explicit residual leak risk, not a proven safe condition.

**8. Quoted non-ASCII staged binary path: ACCEPT.** `_new_blob_ids` deliberately returns no mapping for a quoted header and `_staged_binary_hit` refuses, so valid work can be blocked but no unscanned content is published; do not change patch parsing in this security fix.

**9. Three missing test protections: FIX all three.** Add `test_changed_bundle_object_set_refuses_with_unchanged_head` in the archive tests: intercept only the second local `rev-list --objects` result, append a valid-looking extra ID, keep HEAD constant, and assert the post-bundle refusal and existing scratch cleanup. Add `test_final_head_change_refuses_after_bundle_checks`: alter only the third `rev-parse HEAD` result in a local-commit save, leaving the earlier bundle check and reread patches unchanged, and assert the final worktree-changed refusal. Each shall fail when only its named comparison is removed. Fix the existing prune spy in the verb tests with `inspect.signature(real).bind(*args, **kwargs)` plus defaults, reading the bound `reason`. Test that spy's capture with a positional non-None reason using an inert callable of the same signature, not real removal; the old kwargs-only extraction shall fail that control. Preserve the real prune assertion that captured reasons are `[None]`.

**10. Missing commits-only paths file: ACCEPT.** `write_unshared_work` omits it for empty paths, `_read_saved_item` returns empty bytes when absent, and `_read_saved_edits` compares an empty tuple correctly; requiring the file would invent a new format rule.

**11. Generated ignore file classification: ACCEPT.** `classify_status` exempts only ignored `.superclaude/.gitignore`; an untracked or tracked copy can contain user-authored state and must retain normal preservation/change handling rather than be silently discarded.

**12. Archive versus retire documentation: FIX.** Add the explicit sentence "For `archive --as`, idle-floor and pinning rules do not block the save; `retire --as` still applies both." to the option explanation and rules paragraph. Keep the existing shared four-rule-change block verbatim so its command-file mirror remains untouched. Add `test_guide_distinguishes_archive_save_from_retire_idle_and_pinning` in the command tests, asserting this sentence in both guide locations; it fails against today's guide. `_one_worktree` already permits archive despite later eligibility-rule failures, with a separate process check, so no runtime change is needed.

## Command boundaries and test surfaces

Exactly one new Git read shape is needed: verb `ls-files`, argument tail `("-z", "--cached")`, for registered nested folders only. Add it to `_NESTED_READ_TAILS`, not `_WORKTREE_READ_TAILS`; `Runner._check_git_save` already dispatches exact table membership and needs no broader verb permission. Tree parsing consumes existing bytes and needs no new shape. No `ls-tree`, object-format query, fsck or per-object command is added.

In the runner tests, extend `NESTED_READS`, which drives `test_nested_read_shapes_only_for_a_registered_nested_folder`. Add the nested-only shape to the rejection cases in `test_a_new_shape_with_an_added_flag_or_another_ref_is_refused`. Verify registered nested acceptance, worktree/unregistered/absent-directory rejection and an added flag's rejection. Do not add it to `WORKTREE_READS` or `WORKTREE_WITH_INPUT`. Extend `test_nested_scans_run_only_through_the_registered_nested_shapes` in the archive tests to observe the actual call; extend failing-command coverage to `ls-files` and malformed tree data. Its result is paths, not object-ID stdin.

Use real temporary repositories for leak regressions, the existing capped runner for production calls, and synthetic responses only for corrupt output and precise race timing. Every new refusal rule requires an isolated failing-first case plus a clean control. Explicitly assert no evidence clone/push on the four pre-save refusals, unchanged source snapshots, and password/token absence from reasons, notes and captured output. Fixtures may create objects but shall not invoke force flags or delete project files.

## Delivery order, risks and acceptance

Implement and commit in three independently reviewable slices: (1) failing-first cases and fixes for gaps 1 and 2, including the explicit example policy; (2) gaps 3 and 4, tree-parser edge cases and exact command-boundary coverage; (3) symlink-name fix, three test-gap protections and guide clarification. Keep each behavior test beside its fix; do not commit a knowingly red suite. Accepted items require no speculative implementation.

Principal risks are false refusals of legitimate credential-looking URLs or secret-like filenames, changed diagnostic ordering, tree framing mistakes, SHA-256 width mistakes, failure handling for the new read, and test races that trip the wrong comparison. Raw URL scanning also rejects benign password examples in files, as it already does for nested Git files; the narrowly defined patch-context exception does not extend there. Quoted staged binary paths remain an acknowledged valid-work refusal. Long-token boundary and crafted-object coverage remain incomplete by explicit acceptance. Existing source-change detection and evidence verification shall not be weakened to make fixtures pass.

Done means all four leak fixtures fail against the original implementation and pass with their respective fixes, with clean controls still passing; items 5-12 have exactly the dispositions above; malformed new input refuses without printing content; and only the listed source, tests and guide locations change. Record the red/green test evidence rather than merely claiming a case would fail. For test-only protections, demonstrate failure after removing the exact comparison or restoring kwargs-only reason extraction, then restore it before completion.

Final gates are `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check`, and `uv run ruff format --check src/ tests/`, from the issue checkout. Report any skipped permission-sensitive tests and their existing skip reasons. This document specifies tests; none were executed while authoring it, and no implementation readiness claim substitutes for those runs.
