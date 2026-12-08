# Summary: #881 [FEATURE] /sc:worktrees also handles finished worktrees with no merged pull request, and generated .superclaude files

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/881
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm, Complex (script, command file, tests and an outside repo), plus open decision 1 on who may pass `--as`; hands off to `/sc:design`

## What the issue asks for

Make `/sc:worktrees` able to save and remove finished or abandoned worktrees that have no merged pull request, but only when a person states the reason with `--as <label>` on `archive` and `retire` (with `--apply`). It must save uncommitted edits as a patch and unpushed commits as a bundle, and refuse when anything would be lost. It must also save ignored `.superclaude/` files with `.dev/`, stop counting the uv cache and `.superclaude/.gitignore` as local state, and ignore an unreadable process entry outside the worktree. All four gaps still exist on `origin/integration`. Open decision 1: whether a coordinator may pass `--as` (today the coordinator route allows no other flag).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `scripts/worktree_cleanup.py` | Main change: `archive_worktree` (line 2274, merged check 2290), rule 2 (1688), `_rule5` (1731), `classify_status` and `BUILD_OUTPUT_*` (73-93, 953), `scan_processes` (1177-1189), `_rule6` (1755), removal (2592-2642) |
| `src/superclaude/commands/worktrees.md` | Document `--as`; coordinator wording and "no other flag" boundary (line 79) |
| `tests/commands/test_worktrees_command.py` | Pins the coordinator boundary (line 116); changes only if option (b) is chosen |
| `tests/worktree_cleanup/` | New cases next to `test_archive.py`, `test_rules.py`, `test_removal.py`, `test_pipeline.py` |
| `docs/designs/issue-closeout-coordinator-route.md` (D4, line 69) | Coordinator route from issue 771 (PRs 978, 987, 1012); `src/superclaude/core/WORKER-CONTRACT.md` also changes under option (b) |
| `scripts/worktree_cleanup_PROVENANCE.md` | Only if adapted Apache-2.0 text changes |
| `IronbellyOrg/run-evidence` (outside repo) | Retire `tools/archive-workspace.sh`, update `README.md` |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Requirements and decisions the plan must carry (accumulated through four plan reviews)

Requirements taken from the issue body (GitHub issue 881, "Proposed Solution" and "Acceptance Criteria"), which the summary above leaves out:

- Odd files: a symlink is saved as a symlink and listed in `saved-paths.txt`; a saved folder that is itself a git repository is stored as `.git-embedded` so git keeps its files.
- Acceptance: "Symlinks, nested git folders and local-only commits are saved and verified, each with a test that fails if its rule is removed."
- Acceptance: `archive` and `retire` refuse whenever something would be lost: a commit on no remote branch without a bundle, a patch that does not match the live edits, an open issue, a running process inside, or a possible secret.
- Acceptance: no `--force`, no `git branch -D`, no `rm`, no push to a source repo and no remote branch delete appears in any command the script runs; no output names an agent or a model.
- The reason is written into the saved folder's name and `MANIFEST.md`, for example `2026-10-28_abandoned_fix-ccsession-typed-input`; labels are `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` and `landed-pr<N>`; the 7-day idle wait, the open-issue rule and the evidence repo layout stay as they are.

Design decisions already settled by the reviews (the plan keeps them):

- Option (a): `--as` is typed by a person only; the coordinator route and `src/superclaude/core/WORKER-CONTRACT.md` stay unchanged. `--as` exists on `archive` and `retire` only; `prune` and `list` never take it. Every usage error exits 64 (an `ArgumentParser.error` override).
- Process scan: an unreadable own-user entry is ignored only when its command name is in a small named set (`chrome-sandbox`) AND its command line, read at scan time from the `proc_root` argument, is readable and does not name the worktree; an unreadable command line keeps the worktree.
- Under a reason the save always runs for patch and bundle (the "nothing to save" return, the `if _has_dev_files` guard of `remove_worktree` and the save-state gate of `assess` are skipped; an earlier saved folder is reused only when it also holds the current patch and bundle identity, see Revision 5).
- Patches: raw bytes with `--no-ext-diff --no-textconv`; one working-tree patch and one staged patch; each verified with `git apply --check --reverse` (`--cached` for the staged one); an empty patch is an explicit outcome (no file, `none` in the manifest, no apply check); restore only when the live bytes equal the verified saved copy read back from the evidence repo; if the removal is then refused, re-apply the saved patches and end `failed` with the patch path.
- Remote refs: `git fetch --prune origin` runs only with `--apply` (dry runs write nothing and run no fetch), fails closed, and the local-only commit count uses `--not --remotes`.
- The `archive` verb under a reason passes `reason` to `archive_worktree` only with `--apply`, and refuses a running process inside the worktree.
- Rules under a reason: pull request N for `closed-pr<N>` and `landed-pr<N>` is looked up in `assess` (rules stay pure) and must belong to the worktree's branch; `detached` lifts only rule 1's detached-HEAD keep; rule 6 (nested checkout) stays, so `retire --as` still keeps a worktree with a nested checkout and only `archive --as` reaches `.git-embedded`. The rule-3 keep is settled in Revision 5.
- With no pull request the folder name, the manifest and the evidence commit message do not read `pr.author`, `pr.merged_at` or `pr.number`; the subject keeps the `archive(` prefix a later run checks for; the folder name is `<repo>/<owner>/<YYYY-MM-DD>_<label>_<branch-words>` with the owner from the worktree's origin.
- The branch is removed by `git branch -d` only: a branch with a local-only commit is kept as "not fully merged" while the bundle holds the commit.
- The change in `IronbellyOrg/run-evidence` cannot be made in this pull request; the plan prepares the handover text (its script prints `archive <worktree> --as <label> --apply`) and records the follow-up as an owner decision.
- Constraint wording: "no `rm`" means no `rm` program; the `orca worktree rm` removal verb is allowed and the check reuses `forbidden()` from `tests/worktree_cleanup/test_safety.py`.
- The patch and bundle are split at `ARCHIVE_PART_BYTES` like the archive; `tests/worktree_cleanup/test_pipeline.py` gets one new case.

## Revision 5: the final scanning and write design (replaces earlier revisions where they differ)

The previous plan (package TASK-WF-regenerateSource-20261203-124916) fixed the six blockers of the one before it and then failed review with 8 blocking findings, NB1 to NB8 (report `.dev/tasks/archive/TASK-WF-regenerateSource-20261203-124916/artifacts/review-regenerate.md`). The one rule stays: scan the objects that will be published, and write nothing into the partial folder before every scan has passed. The new plan must carry exactly this design. Every sentence below is an instruction to the plan, in the order of the finding it fixes.

Facts of the real code the plan relies on (checked): `Runner.run(argv, cwd, stdin)` already takes standard input bytes (`scripts/worktree_cleanup.py` `Runner.run`, `_execute`, `_check_xargs`); `Runner._execute` decodes output as text; the shared fixtures in `tests/worktree_cleanup/conftest.py` are `wc`, `runner_cls`, `throwaway_repo`, `local_origin_repo`, `evidence_bare` and `never_run_runner`; the fixture `case` and the class `Case` are local to `tests/worktree_cleanup/test_archive.py`, and `test_removal.py` has its own helper class.

- NB1 (submodule object stores in a nested repository): the nested save is refused, naming the folder only, when the nested `.git` is a file (a gitfile pointing elsewhere), or holds `modules`, `worktrees` or `objects/info/alternates`. Then the only object store is the top-level `objects/`, and the all-objects scan covers it.
- NB2 (a commit landing between the scan and the bundle): phase 1 records the HEAD commit id (read shape `git rev-parse HEAD`) and the sorted list of object ids from `git rev-list --objects HEAD --not --remotes`. After `git bundle create` the script reads both again and refuses when either differs, naming no value. The bundle bytes are what get stored, so the stored bundle is the one that was scanned.
- NB3 (staged binary content, and text versus binary): decide binary or text per path from the exact read shape `git diff --numstat -z --no-renames HEAD` (and the same with `--cached` before `HEAD`; a binary path shows `-` for both counts). For a text path scan the added lines of the patch with `SECRET_CONTENT_RES` and check the name with `SECRET_NAME_RE` (so an edit next to an existing token-shaped fixture is not refused). For a binary path in the working-tree patch scan the whole working file with `first_secret`; for a binary path in the staged patch read the index blob and scan its raw bytes: get the new-side blob ids from the exact read shape `git diff --raw -z --no-renames --cached HEAD` and read them with `git cat-file --batch`. Every path of the union list (working-tree and staged, deleted and renamed-away included) also gets the `SECRET_NAME_RE` check, and a symlink is scanned by its link text. A directory path (a submodule pointer) is skipped for raw bytes and only its name is checked.
- NB4 (credentials in a URL): add one new check, `url_credential(text)`, that matches a URL whose userinfo holds a password (`scheme://user:password@host`), and run it on every file under the nested `.git` except `objects/` (config, `FETCH_HEAD`, logs, packed refs, hooks) together with `first_secret`. A hit refuses with the file name only. The test uses a plain password that no token shape matches.
- NB5 (exit code of a failed lookup): a failed `git fetch --prune origin` or a failed `git rev-list --count` is an unread fact like every other failed lookup, so the verb ends with exit 69 and the keep reason says the lookup failed. Do not write "never exit 69". A known local-only count never keeps the worktree under a reason (the bundle holds the commits). `decide` computes `after_unknown` exactly as it does today.
- NB6 (checking a patch before anything is written): every `git apply` shape reads the patch from standard input and takes no patch file: `git apply --check --reverse`, `git apply --check --reverse --cached`, and the four rollback shapes `git apply`, `git apply --reverse`, `git apply --cached`, `git apply --reverse --cached`, each run in a worktree folder with the patch bytes as standard input (the rollback reads the saved patch back from the evidence repo and joins its parts in memory). No temporary file, no deletion of any file.
- Bundle written and verified without a file: `git bundle create - HEAD --not --remotes` writes the bundle to standard output; the script reads the bytes (a bytes-returning run with a stated size cap) and writes them through the part writer at `ARCHIVE_PART_BYTES`, so a split needs no copy and no deletion. `git bundle verify -` reads the joined bundle from standard input in the worktree. The plan's test round-trips a bundle written this way; if the installed git does not accept `-`, the task stops and says so (do not invent a file route).
- NB7 (whole-file scan of a tracked edit): resolved by the text and binary rule of NB3; the acceptance check "an edit next to an existing token-shaped fixture is not refused" and the scan instruction must agree. New files that are untracked and saved (`.dev`, `.superclaude`) keep the existing whole-file `first_secret`.
- NB8 (fixtures): tests name the fixtures that exist. Shared ones are `wc`, `runner_cls`, `throwaway_repo`, `local_origin_repo`, `evidence_bare`, `never_run_runner`. New archive tests use the `case` fixture that exists in `tests/worktree_cleanup/test_archive.py`. For `test_removal.py`, `test_verbs.py`, `test_rules.py` and `test_pipeline.py` the plan names the helper that module really uses (read it before naming it) or the shared fixtures. The plan does not move `case` into `conftest.py`.

High-impact and medium findings of the same review the plan must not repeat:

- Folder reuse (H2): an earlier saved folder is reused only when its `MANIFEST.md` records the same `tip` (the HEAD id) and the same `objects-digest` (SHA-256 of the sorted object-id list) and the same digests of the patch files as the live state; compare identities, not bundle bytes.
- A scan command that exits non-zero, or whose output cannot be parsed, or whose output is over the cap, refuses the save (H3). The cap is a named constant `SAVE_MAX_BYTES = 268435456` (256 MiB) for any single read of a patch, bundle, object stream or nested object scan; `Runner` takes a `max_bytes` argument for the bytes-returning run; a test lowers the constant.
- The bytes-returning run is added in the same task as the allowlist shapes (the Runner task), because the nested scan uses it (M1).
- The dependency graph is fixed so each acceptance check only needs earlier tasks: the dry-run check of `archive --as` without `--apply` and the checks that run `archive --as --apply` belong to the task that wires `archive_worktree` under a reason, not to the flag task or to the symlink task (M2). The two dependencies of the flag task and the allowlist task on earlier tasks are dropped when they have no reason (N2).
- The Runner has no list of worktree folders: add `register_worktree(folder)`, called by `_one_worktree` and `_apply_removal`, and refuse the worktree-only shapes (fetch, apply, bundle verify, rev-parse, the diff reads) for any other working folder (M4).
- `_count_files` must count a symlink to a directory that sits under a saved folder, so `_verify_folder` agrees with `git ls-tree` (M6).
- `ProcScan` is frozen: the note about an ignored unreadable entry is built at scan time, not added later (N1).
- The run-evidence handover texts live at a path that does not move: `docs/designs/issue-881-run-evidence-handover/archive-workspace.sh` and `README-paragraph.md` (tracked, repo-relative), and the test fails when the file is missing instead of skipping (M7).

## Revision 6: the six open blockers of the fourth plan review, two high-impact items and the cheap medium items

The previous plan (package TASK-WF-regenerateSource-20261203-130342) fixed NB1 to NB8 and failed review with 6 blocking findings (report `.dev/tasks/archive/TASK-WF-regenerateSource-20261203-130342/artifacts/review-regenerate.md`). The new plan keeps that plan and changes only what follows. The owner ruling for R1, given through the coordinator: refuse always.

Blocking findings to fix:

- B1 (added-line scan): inside a hunk every line that starts with `+` is an added line, including a line that starts with `+++`. Only the file header lines `+++ ` and `--- ` before the first `@@` of each file section are skipped. A test adds a line whose text is `++` followed by a token-shaped string.
- B2 (binary content read after the patch): ask for full object ids with `--full-index` on the diff reads. After every scan has run, read both patches and the changed-path union again and refuse unless the bytes are identical to the first read, so nothing changed while the scans ran. A test changes a binary file between the two reads. Binary paths are scanned as before (the whole working file; the staged blob read with `git cat-file --batch` by the id from `git diff --raw -z --no-renames --full-index --cached HEAD`). A deleted path, and a staged deletion with an all-zero blob id, is checked by name only and never read.
- B3 (exit code of a failed lookup under a reason): the keep reason of a failed fetch or a failed count starts with a fixed prefix that is added to `UNREAD_PREFIXES`, so `decide` marks it unread even when the branch has a merged pull request and `after` is known; the verb ends with exit 69. An acceptance check covers `landed-pr<N>` with a merged pull request and a failed count, and expects 69.
- R1 (process inside the worktree under `archive --as --apply`): refuse whenever `processes_inside` is non-empty or the process scan failed, with or without a live Orca terminal. `retire` keeps rule 6 as it is (its terminal exception stays).
- R2 (save-state gate): under a reason the gate of `assess` that skips the save when no `.dev` or `.superclaude` file exists is bypassed, so a worktree with only tracked edits or local-only commits is assessed as needing a save. A test uses a worktree with no `.dev` file and only a tracked edit.
- R3 (docs wording): `docs/user-guide/commands.md` and the command file say plain `archive` writes to the evidence repository without `--apply`, `archive --as` does not, and `prune` without `--apply` writes only its local report files.

High-impact items:

- `register_worktree(path)` is called in `_one_worktree` right after the selector is resolved and before `assess`, so the fetch and count lookups of `assess` are allowed in the retire dry run too.
- Test origins: a test that needs a working `git fetch --prune origin` in a worktree whose origin must still be accepted as ours sets `url.<local bare repo path>.insteadOf` for the origin address with `git_in`, so `parse_origin` sees the real address and the fetch goes to the local bare repo; a direct `archive_worktree` test can use `use_local_bare_origin` of `throwaway_repo`. No test contacts a network.
- A failure after the restore step, including a failed `git clean`, re-applies the saved patches and ends `failed` with the saved folder and patch name.

Medium items the plan must also carry (one sentence each): the patch reads add `--no-color --src-prefix=a/ --dst-prefix=b/`; the plan adds a test that walks every allowlist shape for forbidden words, and does not cite one that does not exist; the existing test in `tests/worktree_cleanup/test_facts.py` that expects `ok` false for an own-user denial is named and changed in the process task; `_PartWriter` takes a name parameter and `archive_parts` reads by that name; `save_unshared_work` is split into a read-and-scan step that runs before the reuse decision and a write step that needs the partial folder; `_folder_digests` switches to `digest_of`; `Runner._execute` reads the output in chunks and stops at `SAVE_MAX_BYTES`; the `assess` fetch runs only after rule 1 has passed.

## Revision 3

- Replaces package: TASK-WF-regenerateSource-20261203-132138 (archived under .dev/tasks/archive/TASK-WF-regenerateSource-20261203-132138/)
- Review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-132138/artifacts/review-regenerate.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-regenerateSource-20261203-133034 (archived under .dev/tasks/archive/TASK-WF-regenerateSource-20261203-133034/)
- Review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-133034/artifacts/rereview-cycle1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-regenerateSource-20261203-145532 (archived under .dev/tasks/archive/TASK-WF-regenerateSource-20261203-145532/)
- Review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-145532/artifacts/rereview-cycle1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
