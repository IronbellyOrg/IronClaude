---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261221-212935
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Fix the worktree cleanup script so it stops keeping or failing to save worktrees for the wrong reasons (issue 1342)

Source: ./source.md
Goal: Archive and retire of a claimed worktree no longer stop over the claim's settings file, the sync-dev output styles, a dead session lock, a known generated folder, a nested checkout in the uv cache, an Orca helper process or a pull request that only mentions an issue; a save never writes more than SAVE_MAX_FILES files per package; a person can leave paths out with --skip; the other findings of the 2026-12-14 comment and the coordinator's follow-ups are fixed; every change is covered by a named test that fails on the current code.

## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.

## Phase 1: Recognise generated state without hiding a person's own files

## Task 1: Accept the claim's settings file and sync-dev output styles by content

Edit scripts/worktree_cleanup.py. Add the constant CLAIM_SETTINGS, a tuple holding the dict that the claim writes ({"promptSuggestionEnabled": False, "env": {"CLAIM_ENV_KEY": "false"}} where the key is CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION), copied from prepare_worker_settings in src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py (lines 552 to 625). Add a helper called from gather_facts (line 1428) right after facts.state = classify_status(out) (line 1464) that moves two kinds of path from state.ignored_unknown to state.ignored_generated. First, the exact path .claude/settings.local.json, only when it is a regular file (lstat, not a symlink) of at most 4096 bytes, decodes as strict UTF-8, parses with json using an object_pairs_hook that rejects duplicate keys and a parse_constant that rejects NaN and Infinity, and its canonical dump (sort_keys, fixed separators) equals the canonical dump of an entry of CLAIM_SETTINGS (compare booleans with is, never ==, so 0 does not pass for False). Second, a path .claude/output-styles/NAME (one level, no subfolder) only when src/superclaude/output-styles/NAME exists in the same worktree and both are regular non-symlink files of at most 1 MiB with identical bytes. Any read error, bad shape or difference leaves the path in ignored_unknown. Do not add output-styles or settings entries to BUILD_OUTPUT_PATHS. The existing pass of classify_status stays pure.

Acceptance criteria:
- A new file tests/worktree_cleanup/test_claimed_state.py (do not import fixtures into it) holds test_claim_settings_and_sync_dev_styles_do_not_keep_a_worktree: on a real throwaway repo with the claim's 107-byte file and two byte-identical style files ignored through .git/info/exclude, rule 5 returns None, decide is removable and state.ignored_unknown is empty; the same case fails on the current code with the text ignored local state followed by the three paths.
- Negative cases stay in ignored_unknown and are named in the refusal: an extra top-level key, an extra key in env, a merge with a person's keys, promptSuggestionEnabled set to 0, true or "false", env value "true" or false, missing env, an empty object, a list, null, invalid or truncated JSON, an empty file, a byte order mark, NaN in an extra key (must not raise), duplicate keys, a symlink to a valid claim file, a directory at the path, the claim plus 8 KiB of spaces, an unreadable file (skip when running as root).
- test_archive_of_a_claimed_worktree_with_only_generated_state_saves_nothing (R2:F7): archive of a real worktree holding only the claim settings file and byte-identical sync-dev output styles prints VERIFIED or nothing to save.
- test_a_changed_or_unknown_output_style_still_keeps_it: a style file with different bytes, a style file with no counterpart under src/superclaude/output-styles, a symlinked style file and a style file in a subfolder all stay refused.
- test_claim_settings_constant_matches_the_writer loads orca_worktree.py by file path with importlib, runs prepare_worker_settings on a real linked worktree from throwaway_repo.add_worktree and asserts the parsed file equals an entry of the script's CLAIM_SETTINGS, and that the same file plus one extra key does not.
- tests/worktree_cleanup/test_facts.py and test_rules.py tests that pin .env and uv.lock behaviour (test_facts.py lines 358 to 410, test_rules.py lines 613 to 621) still pass unchanged.

## Task 2: Treat a dead session's scheduled_tasks.lock as generated, with proc_root threaded through

Depends on: Task 1

Edit scripts/worktree_cleanup.py. Add the parameter proc_root="/proc" as the last parameter of gather_facts (line 1428) and assess (line 4747), and pass it from _assess_all (line 4825), _one_worktree (line 5172) and the re-check inside remove_worktree (line 4247) so the second read uses the same process folder as the first. In the helper added by Task 1, move the exact path .claude/scheduled_tasks.lock from ignored_unknown to ignored_generated only when: the file is a regular non-symlink file of at most 4096 bytes owned by the running user (os.getuid), it parses as JSON with an int pid above 0 that is not a bool, the folder proc_root/<os.getpid()> exists (so proc_root is real), and os.stat of proc_root/<pid> raises FileNotFoundError (any other error means unknown). Do not use procStart or machineHash. Everything else, including a live pid, a reused pid, a missing key, a wrong type, invalid JSON and any other .lock file, stays in ignored_unknown. Update the two test stubs that replace gather_facts so they accept an extra keyword (tests/worktree_cleanup/test_removal.py line 502 headless and tests/worktree_cleanup/test_verbs.py line 630 facts: signature (runner, wt, orca=None, **kw)). Rewrite the pin at tests/skills/test_closeout_protocol.py lines 6018 to 6021 (it asserts that scheduled_tasks never appears in the script) so it asserts the name is absent from BUILD_OUTPUT_NAMES, BUILD_OUTPUT_PATHS and inspect.getsource(classify_status), and keep the behaviour test that a live lock stays refused; do not build the name from parts to hide it.

Acceptance criteria:
- tests/worktree_cleanup/test_claimed_state.py holds a dead-lock table test using make_fake_proc with a "live" pid that does not exist in the real /proc (assert that precondition): own pid present and lock pid absent gives generated and removable; lock pid present, reused pid, pid key missing, "123", true, 0, -5, 1.5, null, invalid JSON, empty file, symlink, directory, oversize file, a lock owned by another user, proc_root missing, proc_root without the own pid, proc_root a regular file, .claude/other.lock with a dead pid and sub/.claude/scheduled_tasks.lock all stay refused; before the change the first case fails with ignored local state: .claude/scheduled_tasks.lock.
- A retire-path test drives main with proc_root set and tests/worktree_cleanup/test_pipeline.py's open_terminals on_close: the first read has no process for the lock pid, on_close creates it, and the result is kept with changed since the terminals were closed, no xargs command and the lock file still present; the test fails if the re-check at line 4247 still reads the real /proc.
- The same pattern for the settings file: on_close writes an extra key and the re-check keeps the worktree.
- The rewritten tests/skills/test_closeout_protocol.py test passes and still proves that a live lock is never whitelisted.
- tests/worktree_cleanup/test_removal.py and test_verbs.py tests that use the two stubs pass with the new keyword.

## Task 3: Add the fixed per-repo table of generated folders

Depends on: Task 1

Edit scripts/worktree_cleanup.py. Add GENERATED_FOLDERS_BY_REPO, a dict keyed by lowercase owner/repo (taken from facts.origin, the value gather_facts parses from git remote get-url origin; never the checkout folder name) whose values are tuples of folder paths anchored at the worktree top: .tmp/vitest-zod-cache, .anti-slop-plugin, .cache/typecheck and out. The implementer reads the exact owner/repo string for the IronOrca repo from that repo's own origin (read-only) and records it in a comment with the date; if it cannot be read, record the entry key as UNVERIFIED in the pull request and keep the table keyed by that best-known string. In the helper from Task 1, after facts.origin is known, move a path from ignored_unknown to ignored_generated only when its first path parts equal an entry for that repo and SECRET_NAME_RE (line 2365 area) does not match the full path. Unknown repos, an unreadable origin and a non-GitHub origin match nothing and refuse as today.

Acceptance criteria:
- test_generated_folders_table_matches_only_anchored_entries in tests/worktree_cleanup/test_claimed_state.py: the four folders under the table's repo key become generated; the same folder names under another repo, under a nested path (src/out/a), with a missing or non-GitHub origin and with an upper-case key variant behave as specified (key compared in lowercase, other repos refuse).
- test_a_secret_named_file_under_a_table_entry_stays_refused: a .pem file and an environment file under out/ stay in ignored_unknown.
- test_the_table_never_contains_a_never_generated_name fails if any entry equals or contains .env, .claude/history, .claude/projects, .serena (except a cache subfolder) or .git.
- Existing tests that pin an unknown ignored name as local state (tests/worktree_cleanup/test_rules.py line 613 and test_facts.py line 358) pass unchanged.

## Task 4: Stop counting the uv cache's .git as another checkout

Edit scripts/worktree_cleanup.py. Add GENERATED_CHECKOUT_PATHS equal to ((".cache", "uv"),). In walk_worktree (line 1397), after the loop, drop from the nested list every entry whose relative path parts contain a consecutive pair from GENERATED_CHECKOUT_PATHS (one filter after the loop covers both append sites at lines 1413 and 1415, directory and file form). Do not reuse BUILD_OUTPUT_PATHS: a clone under .claude/skills/x/.git must still count.

Acceptance criteria:
- test_walk_worktree_skips_a_git_inside_the_uv_cache in tests/worktree_cleanup/test_claimed_state.py builds a tmp tree (no git needed): .cache/uv/sdists-v9/.git as a directory, relative-home/.cache/uv/sdists-v9/.git and a .git file inside .cache/uv/x disappear from nested_checkouts; .claude/skills/x/.git, .cache/other/.git, uv/.git and .cache/uvx/.git stay.
- An end-to-end case with real git: before the change rule 6 returns holds another checkout for a worktree with an ignored relative-home/.cache/uv/sdists-v9/.git, after it the worktree is removable; the existing nested-checkout test (tests/worktree_cleanup/test_facts.py line 434 area) passes unchanged.

## Phase 2: Process scan and issue counting

## Task 5: Ignore Orca's own helper processes by command line, not by name

Edit scripts/worktree_cleanup.py. Add ORCA_HELPER_DIR = "/opt/Orca/". Add a helper _is_outside_helper(command, cmdline) used by processes_inside (lines 1587 to 1608) and by the note text in scan_processes (lines 1575 to 1578) so the note and the rule cannot drift: true for the existing chrome-sandbox case, and also when cmdline was read, os.path.normpath of the first word starts with ORCA_HELPER_DIR, a later word starts with --type=, and neither the worktree path nor its real path appears in the command line. A missing command line still keeps the worktree. The helper covers orca-ide (observed: pid 625 /opt/Orca/orca-ide --type=zygote) and any later name. The three callers (_rule6 line 2209, remove_worktree line 4149 area, _one_worktree line 5146 area) share the one function and need no signature change.

Acceptance criteria:
- A parametrized test beside tests/worktree_cleanup/test_facts.py line 683 (_denied_entry) asserts processes_inside gives an empty list for /opt/Orca/orca-ide --type=zygote and --type=zygote --no-zygote-sandbox (any command name), and keeps the worktree for: no --type= argument, --type= together with a worktree path in the line, /opt/Orca/../tmp/evil --type=utility, /opt/Orca/x/../../tmp/evil --type=utility, /opt/OrcaX/o --type=z, /opt/orca/o --type=z, a bare /opt/Orca, opt/Orca/o, //opt/Orca/o, --type=zygote placed before the path, /opt/Orca/o --foo=--type=x and an unreadable command line; a process with a readable folder inside the worktree and an Orca command line still counts.
- A row in tests/worktree_cleanup/test_removal.py near line 431 covers the second scan at remove_worktree line 4325 area.
- The existing chrome-sandbox tests (test_facts.py line 700, test_rules.py line 709) pass unchanged.

## Task 6: Make rule 4 count only the branch or folder name issue and the issues the pull request closes

Edit scripts/worktree_cleanup.py. Add COUNTED_SOURCES = ("closing reference", "branch name", "folder name"). Change IssueFacts.open_issues (line 1853) to keep an issue only when one of its sources (the tuple on Issue, line 1840) is in COUNTED_SOURCES; issues from the other sources (title or body, Orca card comment, Orca reference, Orca linked issue) stay in IssueFacts.issues and in the table cell (table_row, line 2293 area) and never count. Add a notes field to IssueFacts as its last, defaulted member; in collect_issues (line 1894) a failed lookup (lines 1963 and 1973) of a key with no counted source becomes a note, not a failure, and an uncounted issue whose lookup failed is shown with state UNKNOWN; a counted source still fails closed. The unreadable Orca references failure at lines 1927 to 1929 stays a failure. Record the open points in the pull request body: the name pattern at line 1862 matches only two to four digits, so a one-digit issue number is not found in a branch or folder name; and Orca-linked issues are excluded on a literal reading of the owner's words.

Acceptance criteria:
- Rewritten tests assert: a closing reference, a branch number or a folder number that is OPEN keeps the worktree with issue #N is open; an OPEN issue named only in the title, body, Orca card comment or Orca reference gives a removable worktree whose table cell still shows it; the same issue as a body mention and in the branch name keeps the worktree; a text that names #917 and #924 with branch issue-926 and 926 closed is removable; a failed lookup of a mention gives failures empty and one note, and table_row still prints that issue as "#N UNKNOWN" (R2:F5); a failed lookup of a closing reference, branch or folder number still fails closed.
- The listed existing assertions are updated: tests/worktree_cleanup/test_rules.py lines 113, 822 to 823, 838 to 840, 853 to 856 and 1016 (source "x" is not counted), tests/worktree_cleanup/test_facts.py lines 1143, 1154, 1158 and 1206, tests/worktree_cleanup/test_verbs.py lines 900 to 906; IssueFacts((), ()) calls stay valid because the new field is defaulted.
- Before opening the change for review, one real merged pull request into integration was checked: closingIssuesReferences held its issue (pull request 1571 closes issue 1348), so the counted source works for this repository.

## Phase 3: Messages and selection

## Task 7: Name the --as route in the changed-tracked-files refusal

Edit scripts/worktree_cleanup.py _rule5 (lines 2185 to 2206). When there is no reason (not i.reason), append "; --as <label> saves them as a patch" to the changed-tracked-files refusal produced at lines 2189 to 2190 (the text is the same for list, archive, retire and prune, which cannot pass --as; that cost is accepted). The words must avoid the list in tests/worktree_cleanup/test_safety.py lines 28 to 31.

Acceptance criteria:
- test_changed_tracked_files_message_names_as asserts _rule5 returns "2 changed tracked files; --as <label> saves them as a patch" with no reason and decide(...).unread is False.
- The exact-text assertions are updated: tests/worktree_cleanup/test_rules.py lines 121, 596 (checked at 610) and 997, tests/worktree_cleanup/test_removal.py line 291; the substring checks at tests/worktree_cleanup/test_verbs.py line 406 and test_pipeline.py line 171 pass unchanged.

## Task 8: Accept REPO/FOLDER as a worktree selector

Edit scripts/worktree_cleanup.py resolve_selector (lines 4836 to 4853). After the real-path match and the unique folder-name match, also accept REPOFOLDER/WORKTREEFOLDER where REPOFOLDER equals os.path.basename of the worktree's repo_path (case-sensitive) and WORKTREEFOLDER its folder name, with a trailing slash allowed. A bare name that matches several worktrees stays refused with the existing text; two repos with the same base name and the same folder stay ambiguous.

Acceptance criteria:
- tests/worktree_cleanup/test_verbs.py near lines 370 to 378: with repo paths /a/IronFlow and /b/IronOrca and folder issue-5 in both, IronFlow/issue-5 and IronOrca/issue-5 resolve to their own worktree, Iron/issue-5 finds none, IronFlow/issue-5/ works, the bare issue-5 still gives "matches 2 worktrees; give the full path", and two repos with the same base name and the same folder stay ambiguous.
- Through main with the throwaway repo, retire main/done --apply resolves the worktree (ThrowawayRepo.main is named main).

## Phase 4: The save path: file limit, skip, dropped files

## Task 9: Add the pure helpers for not-saved names, skip matching and the drop ranking

Edit scripts/worktree_cleanup.py. Add module constants SAVE_MAX_FILES = 200 (next to ARCHIVE_PART_BYTES, line 74, with the comment that a test can lower it) and NOT_SAVED_NAME_GLOBS = ("gate-*.log", "gate-*.txt"). Add pure functions with no file reads except lstat: not_saved_name(path) true only for a path of exactly the form .dev/issues/<digits>/<name> whose name matches a glob; normalize_skips(values) that refuses (raises ValueError with a message that names the value) an empty value, ".", "./", a leading slash, any ".." part, a backslash, a NUL or a newline, and returns canonical posix paths; skip_matches(path, skips) true on an exact path or a whole path-component prefix (".dev/troubleshoot" must not match ".dev/troubleshoot-keys/x"); split_for_limit(units, limit) returning (kept, dropped) where a unit is a plain file or a whole nested git folder and weighs its file count, a nested git folder counting all its files including its .git files, so one unit over the limit is dropped whole (R2:F6), ranked by class (reports, results and summaries with extension .md .txt .json .yaml .patch and size under 1 MiB first), then shallower depth, then smaller size, then name, where any unit outside .dev and .superclaude is always kept and, if the always-kept units alone exceed the limit, the function reports an overflow instead of dropping; and dropped_path_ok(worktree, rel) applying the lexical checks of check_save_paths (lines 2558 to 2565: not empty, no newline, no NUL, not absolute, no .. part) and the real-path-inside-the-worktree tests (lines 2569, 2573, 2578) plus an lstat that says regular file or symlink. The ranking is a pure function of the candidates, their lstat sizes and nested listings, the limit and the skip list, with no coverage term.

Acceptance criteria:
- A new file tests/worktree_cleanup/test_save_limit.py tests each function: not_saved_name matches .dev/issues/12/gate-a.log and gate-b.txt and does not match .dev/issues/12/sub/gate-a.log, .dev/tasks/x/gate-lint-result.txt, gate-x.txt outside .dev or .dev/issues/ab/gate-a.log; normalize_skips accepts and canonicalizes valid values and refuses each bad value listed above; skip_matches respects component boundaries; split_for_limit returns all kept at exactly L, exactly L kept and the lowest ranked dropped at L plus 1, is deterministic, keeps a nested unit whole, weighs it by its file count including its .git files and drops one nested unit over the limit whole (R2:F6), always keeps outside-.dev units and reports overflow when they alone exceed the limit; dropped_path_ok rejects a newline name, an absolute path, a .. part, a symlink target outside, a fifo and a plain folder and accepts a regular file and a symlink inside.
- test_the_drop_set_is_a_pure_function_of_candidates_their_sizes_the_limit_and_the_skip_list runs split_for_limit twice with shuffled input and gets the same result.
- tests/worktree_cleanup/test_runner.py's no .remove( and no literal guards still pass.

## Task 10: Restructure archive_worktree so dropped and skipped files never block or reach a scan

Depends on: Task 9

Edit scripts/worktree_cleanup.py archive_worktree (lines 3790 to 4060) and the ArchiveResult dataclass (line 2395 area). Add a defaulted last field dropped: frozenset[str] = frozenset() to ArchiveResult and set it on every successful return including the reuse return at lines 3949 to 3954 (build extra["dropped"] once). Add the parameter skip: Sequence[str] = () as the last parameter of archive_worktree. New order: enumerate candidates (untracked_dev, ignored_dev, and untracked_outside_dev when reason is set); remove not_saved_name paths and skip matches (a skip that matches nothing refuses with saved copy failed and nothing is written; a skip that matches some files of a nested git folder but not all refuses); run expand_nested per candidate (expand_nested(worktree, [rel]), catching OSError per unit: an unlistable unit counts as one file and ranks last, and if it is kept the save refuses as today at lines 3839 to 3840); apply split_for_limit by unit; join the not-saved and skipped paths to the limit's dropped paths as one dropped set (R2:F4); run dropped_path_ok on every path of that set (skipped and not-saved included, so each passes it before git clean) and leave a failing path out of the dropped set; only then run check_save_paths (the calls at lines 3832 and 3842 collapse into calls over the kept set), build stored, digests_now, nested, scanned and run scan_nested_repos and first_secret on the kept set only. Dropped, skipped and not-saved files are never opened, read, hashed or scanned (only lstat for size). An overflow of outside-.dev units refuses with a message that says N files outside .dev exceed the limit and that a person passes --skip for the ones to leave out. Archive and prune callers keep working with no new argument.

Acceptance criteria:
- tests/worktree_cleanup/test_save_limit.py holds test_the_save_keeps_exactly_the_limit_and_drops_the_rest (monkeypatch SAVE_MAX_FILES, L and L plus 1, a 150-file summary folder and a 5000-file output folder keeps the first and drops the second, a nested git folder is kept or dropped whole), test_a_refused_file_among_dropped_or_skipped_files_does_not_block_the_save (a newline name among the dropped files; the same file among kept files still refuses), test_a_secret_in_a_dropped_file_does_not_block_and_in_a_kept_file_blocks, test_untracked_source_outside_dev_is_kept_when_dev_output_is_dropped, test_outside_dev_files_over_the_limit_refuse, test_gate_logs_in_issue_folders_are_not_saved_and_other_gate_files_are, spies on digest_of and first_secret show only kept paths are read, and the default limit is an int between 100 and 300.
- A skip typo, a skip that is a prefix without a slash boundary, two skips with one typo (nothing half applied, clone untouched), a skip of a tracked path and a skip cutting through a nested repo all refuse before any write; a skip plus a token in .dev/local/notes.log still gives possible secret in .dev/local/notes.log; a clean nested folder that is skipped is archived without a scan of it.
- Existing tests/worktree_cleanup/test_archive.py tests pass unchanged (the exact VERIFIED line at lines 119 and 3035 is not changed when nothing is dropped).

## Task 11: Register dropped paths separately and clear them at retire

Depends on: Task 10

Edit scripts/worktree_cleanup.py. Add Runner.register_dropped(worktree, paths) next to register_saved (line 414); it refuses (raises RefusedCommand) a path that is in the saved set and is called only by archive_worktree or remove_worktree with the dropped set of Task 10 (limit drops, skipped and not-saved paths) (R2:F4). Runner._check_xargs (lines 793 to 810) accepts a path for git clean when it is in the saved set or the dropped set of that worktree; git restore and every other check (line 620 area) accept the saved set only. In remove_worktree (lines 4206 to 4449) register the dropped set next to register_saved (line 4211, after a verified save), change the clear step guard if digests: (line 4412) to if digests or dropped and clear sorted(digests) plus sorted(dropped); dropped paths stay out of digests so the re-check at lines 4256 to 4274 does not hash them. A dropped path that was left in place because dropped_path_ok failed keeps the worktree: add a defaulted field on ArchiveResult (for example left_in_place) and a check before the removal step that stops with a message "N files could not be cleared: <first 3 names>"; the removal helper returns failed through failed_after_restore as for any refused removal. Only regular files and symlinks are ever registered.

Acceptance criteria:
- tests/worktree_cleanup/test_safety.py's Spy (lines 54 to 59) is rewritten with an independent oracle in test_clean_paths_are_saved_or_dropped_and_never_other: the dropped set is the git clean stdin paths minus the union of all saved-paths.txt files; assert the dropped paths are disjoint from saved-paths.txt, each is in the test's own pre-run git status --porcelain --ignored --untracked-files=all listing (files inside a nested repo must lie under a listed nested root), each is untracked or ignored, and each is under .dev or .superclaude or in the run's skip list.
- test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path, test_dropped_paths_never_reach_git_restore and test_all_dropped_worktree_is_cleared_and_removed (every candidate dropped or skipped, nothing kept, the worktree is cleared and removed) pass; a retire test with SAVE_MAX_FILES lowered by monkeypatch (--skip comes in Task 13) shows the worktree removed, the xargs stdin paths equal digests plus dropped, and an edit to a dropped file during on_close does not keep the worktree while an edit to a saved file does; the same test also shows a not-saved gate log under .dev/issues is gone after retire (R2:F4; the skipped file is checked in Task 13).
- test_unsafe_dropped_paths_are_left_in_place_and_keep_the_worktree: an untracked file with a newline in its name among 300 dropped files, the save succeeds and the worktree is kept with the could not be cleared message (the test builds the facts for a fifo and a symlink pointing outside directly, because git status does not list a fifo).
- The existing tests/worktree_cleanup/test_removal.py tests (including lines 200 to 204, 392 to 394, 345 to 360 and 559 to 573) pass unchanged.

## Task 12: Record dropped and skipped files in MANIFEST and the VERIFIED line, and handle late drops

Depends on: Task 11

Edit scripts/worktree_cleanup.py _manifest (lines 3747 to 3787) and archive_worktree. Give _manifest trailing optional parameters so it writes, only when non-empty, a count of files not saved, the dropped group names (a group is the first three path parts of a dropped path, or the root of a nested unit), the skipped paths and the not-saved gate log count, each name passed through the existing one_line helper (lines 3751 to 3752); list at most 200 dropped paths, then only the count. The VERIFIED line (built where lines 3951 and 4057 return) gains " dropped=<d> limit=<L>" (and " late=<n>" for late drops) only when d is greater than zero, so the exact line VERIFIED <folder> files=<n> in tests/worktree_cleanup/test_archive.py lines 119 and 3035 stays unchanged otherwise. When nothing is kept but something is dropped, write a MANIFEST-only folder with an empty saved-paths.txt so the deletion is recorded; when both are empty keep the existing nothing to save return (line 3830 area) and carry dropped through it. On the reuse path (lines 3949 to 3954) read the union of the MANIFEST dropped groups of all existing folders of the pull request; if a recomputed dropped group is not named there, write a new folder (-r2, -r3) like a new uncovered file; at the three-folder cap (lines 3955 to 3957) reuse the last folder and state the late drop in the log lines and the VERIFIED line instead of failing. _folder_identity (lines 3639 to 3658) must ignore the new MANIFEST lines.

Acceptance criteria:
- test_a_late_drop_forces_a_new_folder_with_its_own_manifest (a gate log created after archive) and test_a_late_drop_at_the_three_folder_cap_reuses_and_logs pass; test_all_dropped_worktree_writes_a_manifest_only_folder passes; test_the_manifest_lists_dropped_groups_skipped_paths_and_counts checks the lines, that a dropped name with a line break and a pipe stays on one line, and that more than 200 dropped paths list only the count.
- The VERIFIED line is unchanged when nothing is dropped and carries dropped and limit when something is dropped; the existing manifest-identity tests (tests/worktree_cleanup/test_archive.py reuse tests) pass.
- A second archive run with identical inputs reuses the same folder and writes no new commit.

## Task 13: Add the --skip option to archive and retire

Depends on: Task 10

Edit scripts/worktree_cleanup.py. In parse_args (line 4579) add --skip PATH with action append to the loop over archive and retire only (the loop at lines 4612 to 4622); validate with normalize_skips and exit with EXIT_USAGE (64) through the UsageParser for a bad value; list and prune reject --skip with exit 64. Pass skip=args.skip from _one_worktree (lines 5229 and 5249) through _apply_removal and remove_worktree, adding skip as the last parameter of remove_worktree (passed by keyword, after before_removal, because _apply_removal passes its other arguments positionally) and of _apply_removal. prune never passes skip. A skip that matches no enumerated candidate refuses with nothing written, on archive and on retire, even when no save runs: archive_worktree matches skips before its nothing to save return (the Task 10 order), and remove_worktree with no reason and no .dev files refuses any skip with the same saved copy failed text before the first close or clear. A dry run (no --apply) does not reach either path, so it checks only the value shape and a no-match skip refuses on --apply. The help text says --skip is for a person only.

Acceptance criteria:
- Start state: none, reads no runtime id at start: scripts/worktree_cleanup.py:4612
- tests/worktree_cleanup/test_verbs.py: a parse test (beside lines 700 to 706) shows --skip is repeatable and lands in the namespace; list --skip x and prune --skip x exit 64 (beside lines 727 to 744); empty, ".", "./", "/", "..", "../x", an absolute path, ".dev/../README.md" and a path with NUL or newline exit 64; prune never passes skip (copy the helper at lines 1147 to 1151).
- test_a_skipped_secret_named_file_no_longer_stops_the_save: .dev/troubleshoot/gw-key.pem refuses without --skip with possible secret in that path and succeeds with --skip .dev/troubleshoot/, the file absent from saved-paths.txt and the clone; retire --skip clears it and removes the worktree; retire without --skip refuses before any close or clear.
- Skip is not remembered: after a skip archive, archive without --skip refuses again; a nested git folder named in --skip with a password in its remote URL still refuses unless the whole folder is skipped.
- A skip that matches no candidate refuses with nothing written in four cases: retire without --as for a worktree with no .dev files, retire --as with no .dev files, archive with no candidates, and retire with only filtered .dev files (gate logs); the same skip in a dry run exits 0.

## Task 14: Let --as save a person's untracked files outside .dev, with the URL-password check

Depends on: Task 10

Edit scripts/worktree_cleanup.py. In _rule5 (lines 2185 to 2206) change the untracked-outside-.dev refusal at lines 2191 to 2192 to if s.untracked_outside_dev and not i.reason. In archive_worktree add untracked_outside_dev to the candidates when reason is set (they join the untracked list, so they get check_save_paths, the secret-name check, digests, the copy loop and the git clean registration like .dev files; they are never dropped by the limit). Give first_secret (line 2469) a keyword-only parameter urls=False and call file_has_secret with urls=urls (line 2454 already supports it); archive passes urls=True for every kept candidate whose first path part is not .dev or .superclaude. Plain archive without --as still refuses untracked files outside .dev at rule 5 (exit 64 with 1 untracked file outside .dev).

Acceptance criteria:
- tests/worktree_cleanup/test_rules.py lines 998 to 1004 and the (untracked, 5) parameter at line 1016 are updated: under a reason the case is removable with the note as abandoned; without a reason it is still rule 5; ignored_unknown and an environment file still refuse under --as (line 1000 unchanged).
- test_outside_dev_untracked_file_is_saved_with_as: docs/memory/reflect/x.md untracked, as_reason is ok, the folder holds files/docs/memory/reflect/x.md and Setup.remove_as removes the worktree.
- test_outside_dev_file_with_a_url_password_refuses_and_skip_clears_it: a file under docs with a URL that carries a password refuses with possible secret in docs/x.md (the value never printed), --skip docs/x.md lets the save succeed and the file is cleared at retire; a token in an outside-.dev file refuses; a file edited while terminals close keeps the worktree with changed since the terminals were closed; the existing tests that call first_secret with the default (tests/worktree_cleanup/test_archive.py lines 1035 and 1743) keep passing.

## Phase 5: Test hygiene

## Task 15: Stop a hook test from leaving relative-home in the repository root

Edit tests/hooks/test_launch_job_identity.py. In test_bad_home_and_symlinked_home_are_not_identity_authority (lines 575 to 581) add the monkeypatch fixture and call monkeypatch.chdir(tmp_path) before the loop, so the relative HOME relative-home resolves under tmp_path (job.call at lines 53 to 61 passes no cwd). Add test_the_relative_home_test_leaves_the_repository_root_clean that records whether relative-home exists under the repository root, runs the loop of that test in a subprocess or directly, and asserts the folder is still absent afterwards. Remove nothing else.

Acceptance criteria:
- Running only that test with uv run pytest and then listing the repository root shows no relative-home folder (before the change the test created relative-home/.cache/uv/sdists-v9/.git).
- The rest of tests/hooks/test_launch_job_identity.py passes unchanged.

## Phase 6: Documentation of the command and its tests

## Task 16: Document --skip, the per-package limit and the new rules in the command text and the user guide

Depends on: Task 6, Task 8, Task 13, Task 14

Edit src/superclaude/commands/worktrees.md and docs/user-guide/commands.md (lines 929 to 971 area, syntax at 936, options at 941 to 949, rules paragraph at 951). Add the --skip option row and a separate bullet under Will Not that says --skip is for a person only, like --as, and that the coordinator and workers never pass it (do not reword the --as sentence pinned at tests/commands/test_worktrees_command.py lines 29 to 32); insert [--skip <path>] after [--apply]] in the archive usage line so the pinned "archive <worktree> [--as <label> [--apply]]" substring still holds; update the shared rules block that says "Rule 5 no longer keeps changed tracked files." (worktrees.md line 15, commands.md line 951) to also say that untracked files outside .dev are saved under --as, and describe: the per-package limit of about 200 files and what is dropped (summaries first) and deleted at retire, the not-saved gate logs under .dev/issues, the narrower rule 4 (only the closing reference, the branch name and the folder name count), the dead-session lock, the generated-folder table, the Orca helper rule and the REPO/FOLDER selector. No em dashes or en dashes, no src/superclaude path inside worktrees.md, and the file stays at most 110 lines. Run make sync-dev then make verify-sync; never stage anything under .claude/.

Acceptance criteria:
- Start state: none, launch path unchanged: src/superclaude/commands/worktrees.md:15
- tests/commands/test_worktrees_command.py passes with updated OPTION_ROWS (line 15, checked near 117), the argument-hint pin (lines 96 to 99), RULES_UNDER_AS (lines 34 to 43) and a new pin for the --skip Will Not bullet; the 110-line cap (lines 293 to 294), the em dash rule and the forbidden src/superclaude text still pass.
- make verify-sync passes after make sync-dev, and git status shows no staged path under .claude/.
- docs/user-guide/commands.md describes the same option, limit and rules as worktrees.md, and docs/designs/issue-closeout-coordinator-route.md is not edited (the coordinator route stays archive then retire --apply with no new flag).
- Against a baseline taken before Task 1 (make lint, make test and uv run mypy on scripts/worktree_cleanup.py, tests/hooks/test_launch_job_identity.py and the new test files): make lint and make test show no failure the baseline did not, and mypy shows no new error on those files.

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure, spec section 5.4.)
