# Round 3: advocate for variant A (architect), invariant resolution

## Verification of the findings

All line numbers are `scripts/worktree_cleanup.py` at this checkout unless a test file is named. Read-only commands only; nothing tracked changed.

- **INV-001: confirmed.** `_added_text` sets `in_hunk` on any line starting `@@` and never reads the rest of it (2945-2946). `_PATCH_TAIL` (298) and `_DIFF_BASE` (289-291) carry nothing that drops the function-context text. The only `@@` test has an empty tail (`tests/worktree_cleanup/test_archive.py:1863`). The orchestrator verified that git writes the text. The 80-byte cut is UNVERIFIED by run.
- **INV-002: confirmed, and narrower than stated.** The save copies only `untracked_dev` and `ignored_dev` (3565-3574), and the state reader fills those only for paths whose first part is `.dev` or `.superclaude` (1280-1287). `first_secret` (2425-2430) calls `file_has_secret` (2403-2422), which checks tokens only. So every file this finding covers is under `.dev/` or `.superclaude/`.
- **INV-003: confirmed.** `--binary` is in `_PATCH_TAIL` (298). A deleted working-tree binary is never read (3036-3041), a staged deletion is skipped (3010-3013), and `_new_blob_ids` keeps only the new id (2994-2996). That the reverse `literal` holds the whole HEAD blob comes from the git patch format and is UNVERIFIED by run.
- **INV-004: confirmed.** `SECRET_NAME_RE` (2316-2320) ends in `$` with no MULTILINE flag, so `secrets/a.txt` matches no branch. The same full-path rule already applies to changed tracked paths (3026) and saved `.dev` files (2428). That is older behaviour, outside gap 4, and not reopened here.
- **INV-006: confirmed as a conditional hole; the probe's example is wrong.** Neither tail has `--root` (303-306, 338-340), and `_env_for` passes the user's environment through (817-831), so user git config applies. `log.showRoot` defaults to true (git documentation, from memory), so only a user who sets it to false is exposed. The example fails as written: `rev-list --objects` walks tree entries in name order, and `.env` sorts before `a.txt`, so the shared blob gets the name `.env` and is refused at 3126-3128. A red fixture has to pair the benign file with a secret name that sorts after it (`a.txt` plus `secrets.json`).
- **INV-007: confirmed.** The single constant `_URL_CREDENTIAL_PATTERN` (2434-2438) feeds 2459, 2578, 2716 and 3030. B's Round 2 says the exemption is "appended to `_URL_CREDENTIAL_PATTERN`" (`round2-advocate-B.md:27`).
- **INV-013: confirmed.** `make_nested` makes a commit (`test_archive.py:1102-1109`), so loose objects exist. A synthetic `--batch-all-objects` reply leaves their ids out of `ids`, so `_unread_git_data` (2612-2614, 2622) refuses at 2727. That refusal comes after the planned tree check (2693) but before any case could be accepted.

## Stances

| ID | Stance | Confidence | Concrete wording for the merged spec (30 words or fewer) |
|---|---|---|---|
| INV-001 | ADOPT-MODIFIED | 80 | Scan the text after the second `@@` of every hunk header in both patches under the context rule. A tail at git's cut length that ends inside URL userinfo also refuses. |
| INV-002 | ACCEPT-AS-RESIDUAL | 75 | Saved `.dev` and `.superclaude` files get name and token checks only, with no URL-password check. Record this in a `shortcut:` comment on `first_secret` and file a follow-up issue. |
| INV-003 | ADOPT-MODIFIED | 65 | For each binary section, scan the old blob from `index <old>..` under the context rule, read through the existing `cat-file --batch`. An all-zero id is skipped. |
| INV-004 | ADOPT | 85 | Gap 4 checks every part of each `ls-files -z --cached` path, split on `/` and newline. The tree parser shares the helper, and the reason names only the matching part. |
| INV-006 | ADOPT-MODIFIED | 75 | Add `--root` to `_LOCAL_PATHS_TAIL` only, updating its pinned shape in `test_runner.py`. The nested side is covered by gap 3's tree parser. Correct A-005 for `log.showRoot=false`. |
| INV-007 | ADOPT | 92 | Leave `_URL_CREDENTIAL_PATTERN` unchanged. Compile the exemption as a separate context-only pattern, used only for context lines, removed lines, header tails and old binary blobs. |
| INV-013 | ADOPT | 90 | Test the accepting parser cases (both id widths, empty tree, `40000` entry) as no-git unit tests. Use `Case(replies=...)` only for refusals, and assert the exact tree reason. |

Reasons for the modifications:

- **INV-001.** A truncated tail can hold `scheme://user:` plus part of the password with no `@` (the cut is UNVERIFIED by run). Applying the no-`@` rule to every tail would falsely refuse ordinary lines such as `REDIS = "redis://cache:6379"`. So the rule applies only at the cut length, which the red test measures.
- **Why INV-001 does not strip the tails.** Rewriting the saved patch to remove the tails would close the hole with no false refusals. It would also change the saved bytes that the removal step checks against `patch_digests` (3850, 4130), which is outside the save step. Rejected for scope.
- **INV-003.** Without this change the merged policy refuses a real-host password on a HEAD text line but republishes the same text inside a deleted HEAD binary, and that inconsistency is what invites the next gap report. The change adds roughly ten lines: `_new_blob_ids` also returns the old ids, and `_git_object_hit` takes the URL pattern as a keyword that keeps its current default. It needs no new read shape. Confidence is lower because a large deleted binary now counts against the read cap.
- **INV-006.** On the nested side, a `--root` test cannot fail without the change once gap 3 parses every tree, so that half would break the rule that every new rule has a red test.

## INV-002 decision and evidence

- **"Add it except under `.dev/`" is the same as not adding it.** Every saved file sits under `.dev/` or `.superclaude/` (1280-1287, 3565-3574).
- **Measurement method.** Read-only. In each of the 27 worktrees under `/home/coder/workspaces/worktrees/IronClaude/`, `git --no-optional-locks ls-files -z --others [--ignored] --exclude-standard -- .dev .superclaude` listed the candidate files, leaving out `__pycache__`, `node_modules` and `.venv`. `grep -P -I` then searched them with the exact pattern at 2435 and a lookahead that skips documentation hosts.
- **Result.** 6,269 candidate files (one worktree capped at 5,000). 18 files in 3 worktrees hold a non-documentation URL password: `issue-1168` 5 of 29, `issue-881` 12 of 33, and `Coordinator` 1 (its content was not read or classified). The 5 files here are this debate's own notes (probe hosts such as `db.corp.internal`, `evil.net` and `prod.db`).
- **Ignored files outside `.dev/` are never saved.** This worktree has 2,199 of them, mostly `.venv`.
- **Cost of adding the check.** Today it would refuse `archive` and `retire` for 3 of 27 worktrees (11%). At least 2 of those are the worktrees doing this scanner work, and a refusal blocks removal. Gap 1's cost was about 0.13% of lines, and only for uncommitted edits.
- **The probe's argument holds only for the seed brief.** The seed brief's `localhost` example now passes, but every measured hit names a real-looking host.
- **Decision.** Accept this as a residual risk, stated in the spec and in a `shortcut:` comment. File a follow-up issue to choose between refusing, warning and a per-note allow marker. The residual: a real password pasted into a `.dev` note is copied to the evidence repo.

## Test impact

- **INV-001:** a red test with a real-host password URL on a letter-initial line at least 4 lines above an edit; its precondition asserts the URL appears only in a header tail. A second red test covers a truncated tail and asserts the observed tail length. A control shows a documentation-host tail passes.
- **INV-003:** red tests for a deleted committed binary whose HEAD blob holds a real-host URL password, in a working-tree variant and a staged variant. Controls show a clean deleted binary and a documentation-host binary pass.
- **INV-004:** a red test for a nested index-only `secrets/a.txt` that shares `a.txt`'s blob. A second test shows a newline-bearing index name refuses with a single-line reason.
- **INV-006:** a red test with a local orphan root commit holding `a.txt` and a byte-identical `secrets.json`, with `log.showRoot=false` set in the repo config. Its precondition asserts that `rev-list` names the blob `a.txt` only. The `test_runner.py` shape lists are updated.
- **INV-007:** tests show that a documentation-host password in a nested `.git` file, and in a staged binary, still refuses. The existing added-line `example.invalid` tests stay red if the change is reverted.
- **INV-013:** the parser's accepting cases move to no-git unit tests. No behaviour test is added.
- **INV-002:** none, since it is accepted as a residual and goes to the follow-up issue.
