# Round 3: advocate for variant B (refactorer), invariant resolution

## Verification of the findings and of A's claims

Line numbers are `scripts/worktree_cleanup.py` at this checkout unless a test file is named. Only reads, `sed -n`, grep and `git grep` were run; nothing changed.

- **INV-001: confirmed.** `_added_text` switches `in_hunk` on any `@@` line and never reads the rest of it (2945-2946); `_PATCH_TAIL` (298) and `_DIFF_BASE` (289-291) cannot turn the header text off. The orchestrator verified that git writes the text. The 80-byte cut is UNVERIFIED by run. I did not re-read the `@@` test A cites (test_archive.py:1863).
- **INV-002: confirmed, and A's narrowing is correct.** The state reader puts a path in `untracked_dev`/`ignored_dev` only when its first part is `.dev` or `.superclaude` (1280-1287), and the save takes only those two lists (3565-3574); nested working files come from `expand_nested` over the same lists (3582-3583). `file_has_secret` checks tokens only (2403-2422). A's 27-worktree measurement was not re-run by me (UNVERIFIED here).
- **INV-003: confirmed, narrower than stated, and A's design does not do what A's wording says.** Narrower: a HEAD blob introduced by an unpushed commit is already listed by `_local_objects` and read through `_object_hit` with tokens and the plain URL rule (3124-3137), so the unscanned case is a HEAD binary already reachable from a remote, republished into the evidence repo. Gap 1's adopted republication policy counts that as an exposure, so the inconsistency is real. A's flaw: a URL-pattern keyword on `_git_object_hit` leaves the token loop (2576-2578) running, so the old blob gets tokens plus the URL rule, not "the context rule" (which allows tokens: diff-analysis line 115). Either tokens stay on (stricter, which plain reuse already gives) or a second keyword is needed. Measured cost of the stricter reading: `git grep -P` with the token and URL-password shapes printed no `Binary file ... matches` line over all tracked files, so no tracked binary here would newly refuse.
- **INV-004: confirmed.** `SECRET_NAME_RE` ends `)$` with no MULTILINE (2316-2320), so `secrets/a.txt` matches nothing, while the reachable side refuses the folder through the tree path `rev-list --objects` prints (2683-2688).
- **INV-006: confirmed as a conditional hole; A's correction of the example is correct.** Neither tail has `--root` (303-306, 338-340). `.env` (0x2E) sorts before `a.txt` (0x61) in a tree, so the blob is first named `.env` and refused at 3126-3128; the red fixture needs a later-sorting secret name (`secrets.json`). Two limits A did not state: it needs `log.showRoot=false` (default true per git documentation, from memory) and a root commit not reachable from a remote (`HEAD --not --remotes`, 303-306), that is an orphan branch or a repo with no remote history.
- **INV-007: confirmed; the defect is my own Round 2 wording** (`round2-advocate-B.md:27`, "appended to `_URL_CREDENTIAL_PATTERN`"). That constant (2434-2438) feeds 2459, 2578, 2716 and 3030. Conceded.
- **INV-013: confirmed.** `make_nested` commits (test_archive.py:1102-1109), and a `replies` handler replaces the whole batch output (1479-1497), so loose objects missing from `ids` refuse through `_unread_git_data` (2612-2614, 2622) at 2727.

## Stances

| ID | Stance | Confidence | Concrete wording for the merged spec (30 words or fewer) |
|---|---|---|---|
| INV-001 | ADOPT-MODIFIED | 75 | The gap 1 iterator's `@@` branch also yields the text after the second `@@` under the context rule. A tail at git's measured cut length ending inside URL userinfo refuses. |
| INV-002 | ACCEPT-AS-RESIDUAL | 80 | Saved `.dev` and `.superclaude` files get name and token checks only, no URL-password check: recorded in a `shortcut:` comment on `first_secret`, with a follow-up issue. |
| INV-003 | ADOPT-MODIFIED | 60 | `_new_blob_ids` returns old and new ids for both patches; old ids of binary paths join the existing `_object_hit` call unchanged (tokens plus plain URL rule). All-zero ids skipped. |
| INV-004 | ADOPT | 85 | One helper checks each part of a name split on `/` and newline; gap 4's `ls-files` paths and the tree parser both use it; the reason names the matching part. |
| INV-006 | ADOPT-MODIFIED | 75 | Add `--root` to `_LOCAL_PATHS_TAIL` only and its pinned list in `test_runner.py`. Gap 3's tree parser covers the nested side. A-005 corrected for `log.showRoot=false`. |
| INV-007 | ADOPT | 92 | `_URL_CREDENTIAL_PATTERN` stays unchanged. The exemption is a separate compiled pattern used only by the gap 1 iterator (context lines, removed lines, header tails). |
| INV-013 | ADOPT-MODIFIED | 88 | Every tree-parser case, accepting and malformed, is a no-git unit test of the parser. The real-git dangling fixture is the only integration test; no `Case(replies=...)` tree cases. |

Reasons, read through smallest diff and lowest risk:

- **INV-001.** The smallest closure needs no new function: the consensus iterator already has an `@@` branch, and yielding `line.split(b"@@", 2)[2]` there sends the tail through the same context scanner. The `@@ -a,b +c,d @@ ` prefix cannot start a URL or token match (a scheme needs a letter before `://`; userinfo excludes spaces). The truncated-tail rule is the stricter option and I adopt it anyway: a cut tail can publish 40 or more bytes of a long generated password with no `@`, which is a real partial leak. It is one anchored pattern applied only at the measured cut length, so `REDIS = "redis://cache:6379"` in a short tail still passes. Stripping tails from the saved patch is rejected: it mutates evidence bytes.
- **INV-002.** Adding the URL check means a `urls=True` call in `first_secret` (one token), but A measured 3 of 27 worktrees refusing, and the brief's false-refusal constraint (seed-brief line 34) weighs against a rule that blocks removal for notes about this very scanner. The residual is honest and the follow-up issue holds the policy choice.
- **INV-003.** Plain reuse is the smallest closure: about 5 changed lines in `_new_blob_ids` and `_scan_tracked`, no new keyword, no new read shape (`cat-file --batch` is `_CAT_FILE_TAIL`). It is stricter than the text context rule (tokens refuse), which I accept because no tracked binary here matches and a refusal keeps the worktree. Lower confidence because a large, highly compressible deleted binary may now hit the read cap and refuse (fails closed).
- **INV-004.** The helper is shared with the tree parser that Round 2 already specified (B section 3b), so this adds a caller, not a function.
- **INV-006.** One token in production. Adding it to `_NESTED_PATHS_TAIL` too would add a shape change with no red test, since the tree parser already refuses that case.
- **INV-013.** Pure-function tests are smaller and faster than `Case` fixtures and cannot depend on the order of the tree check and `_scan_git_folder` (2693), which is the order dependence the probe names.

## Diff budget

Estimates for the whole merged design (Round 2 consensus plus my stances above), not measured diffs.

| Item | Round 2 consensus | Added by Round 3 (my stances) | Total |
|---|---|---|---|
| New functions | 3: hunk-payload iterator, shared batch-object reader, tree-entry parser | 1: per-part name helper (shared by tree parser and `ls-files`) | 4 |
| New keywords on existing functions | 2: `file_has_secret(urls=)`, `_scan_stream(urls=)` | 0 (INV-003 reuses `_object_hit` unchanged; A's design adds 1 or 2) | 2 |
| New module constants | 1: exemption regex | 1: truncated-tail pattern; INV-007 makes the exemption its own compiled pattern (no extra count) | 2 |
| New git read shapes | 1: nested `ls-files -z --cached` | 0 new; 1 changed: `_LOCAL_PATHS_TAIL` gains `--root` | 1 new, 1 changed |
| New tests (red plus controls) | about 16 (four gaps, items 5, 6, 9, 12, probe table) | about 9 (list below) | about 25 |

## Test impact

- **INV-001:** one red test with a real-host password URL on a letter-initial line at least 4 lines above an edit (precondition: the URL appears only in a header tail); one red test for a cut tail that asserts the observed tail length; one control with a documentation-host tail.
- **INV-003:** one red test for a deleted committed binary whose HEAD blob holds a real-host URL password, parametrized over working-tree and staged deletion (the HEAD commit must be reachable from the remote, else the bundle scan refuses first); one clean deleted-binary control.
- **INV-004:** one red test for a nested index-only `secrets/a.txt` sharing `a.txt`'s blob (precondition: `rev-list` and `log` omit the name); one newline-name case added to the existing parametrized parser unit test, asserting a single-line reason.
- **INV-006:** one red test: local orphan root commit with `a.txt` and byte-identical `secrets.json`, `log.showRoot=false` in the repo config, precondition that `rev-list` names the blob `a.txt` only. Fixture feasibility of an orphan HEAD through `archive` is UNVERIFIED. `test_runner.py:576-587` and the bad-flag entry at 663-675 gain `--root`.
- **INV-007:** one test parametrized over a nested `.git` file and a staged binary, each holding a documentation-host password, both refusing. Existing added-line `example.invalid` tests stay as they are.
- **INV-013:** no new behaviour test; the planned `Case(replies=...)` tree cases become parser unit tests.
- **INV-002:** none; the residual goes to the follow-up issue.
