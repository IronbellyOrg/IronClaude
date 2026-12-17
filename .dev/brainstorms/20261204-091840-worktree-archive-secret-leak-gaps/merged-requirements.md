---
title: "Spec: close the secret-leak gaps in the worktree archive save"
issue: 1168
status: merged requirements
base: variant B
source: seed-brief
generated: 2026-12-04
adversarial_convergence: 100%
invariant_probe: resolved
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant B (variant-2-opus-refactorer) -->
<!-- Merge date: 2026-12-04 -->

<!-- Source: Base (original, modified) - title kept; status line and baseline sentence merged per Change #1 (scope gains the item 12 guide test, debate X-006) -->
# Spec: close the secret-leak gaps in the worktree archive save (issue 1168)

Status: merged requirements spec, the result of a three-way adversarial merge (base: variant B; strengths of variants A and C; debate outcomes and the invariant probe). Baseline: this worktree at HEAD 94f406cbd. All line numbers were read from that checkout; unless another file is named, a bare line number refers to `scripts/worktree_cleanup.py`. Anything not read or run is marked UNVERIFIED and listed in section 20.

## 1. Scope and approach

<!-- Source: Base (original, modified) - scope widened to one guide test, merged per Change #1 -->
The change closes gaps 1 to 4 of issue 1168 and settles items 5 to 12. It touches only the save step of `scripts/worktree_cleanup.py`, the tests `tests/worktree_cleanup/test_archive.py`, `tests/worktree_cleanup/test_runner.py` and `tests/worktree_cleanup/test_verbs.py`, one test in `tests/commands/test_worktrees_command.py` (item 12), and lines 654 and 657 of `docs/user-guide/commands.md`.

<!-- Source: Base (original, modified) - false "no new git read shape" and "no existing test changes" bullets replaced; Variant A, Section 1 (shortcut: convention) - merged per Change #2 -->
Guiding rules:

- Reuse the scanners and the git output the save already produces. The change adds **one** new git read shape, `ls-files -z --cached`, registered for nested folders only, and changes **one** existing shape, `_LOCAL_PATHS_TAIL`, which gains `--root` (section 11). No other git command or shape is added.
- Every structural cleanup (an extraction) lands in its own behaviour-preserving commit before the fix that uses it, with every existing test green and its expected outcome unchanged.
- Existing tests keep their expected outcomes, with three named exceptions, each listed in section 18: the deletion test's no-read assertion (`test_archive.py:1919-1920`) because the HEAD side of binary sections is now read; the allowed-shape lists of `test_runner.py` because of the new and the changed shape; and the prune spy (`test_verbs.py:1154-1156`), which is vacuous today. Two more existing tests are extended without changing what they already assert (section 18): `test_a_failing_scan_command_refuses_the_save` gains an `ls-files` case and `test_nested_scans_run_only_through_the_registered_nested_shapes` gains an `ls-files` assertion.
- Every new rule with a known limit carries a code comment of the form `shortcut: <the limit>, <when to upgrade>`.
- No `--force`, no `git branch -D`, no new file deletion. Every refusal reason names a path, an entry name or a patch name, never matched text.

## 2. Verified facts that drive the decisions

<!-- Source: Base (original, modified) - F1 last sentence replaced; F3, F4, F6, F9 replaced; F8 extended; F2, F5, F7 kept verbatim - merged per Change #3 -->
- **F1. Context and removed lines are HEAD text that is already shared or already scanned.** Both patches are `git diff ... HEAD` (`_PATCH_TAIL`, line 298). A context or removed line is therefore text of a HEAD blob. Every HEAD blob is either reachable from a remote-tracking ref, or is listed by `rev-list --objects HEAD --not --remotes` and content-scanned for tokens **and** URL passwords in `_bundle_local_commits` (lines 3124-3137, through `_object_hit` and `_git_object_hit`, lines 2576-2579). The brief's worry that "an unpushed local commit is not" shared is already covered: such text is refused today as "(in the local commits)". So every unshared byte of a context or removed line is already scanned; gap 1 republishes text that is already on a remote. Copying it into the evidence repo still widens who can read it, which is why gap 1 refuses URL passwords on those lines (section 4) while the token policy of F2 stays.
- **F2. Tokens on context lines are allowed on purpose.** `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` (`tests/worktree_cleanup/test_archive.py` line 1841) asserts that an edit next to a committed fake-token fixture saves.
- **F3.** `first_secret` (2425-2430) is the scan of every untracked and ignored saved file (call at 3603-3605). The state reader puts a path in those lists only when its first part is `.dev` or `.superclaude` (1280-1287). Adding the URL pattern there would refuse archives that hold notes about this very scanner: a read-only measurement during the debate (round 3) over the 27 worktrees under `/home/coder/workspaces/worktrees/IronClaude/` found 18 files with a non-documentation URL password in 3 worktrees (11%), including this one. The documentation-host exemption would not change that: every measured hit names a real-looking host.
- **F4.** `git ls-files -z --cached` is accepted today in any folder by the generic table `_GIT_READ_SHAPES["ls-files"]` (272-278), and the script never calls `ls-files`. Registering `("ls-files", ("-z", "--cached"))` in `_NESTED_READ_TAILS` (341-347) confines it: `_check_git` calls `_check_git_save` first (488-489), and `_check_git_save` raises `RefusedCommand` for a nested tail whose folder is not a registered nested folder (541-546), before the generic table (490-495) is read.
- **F5. Every tree object of a nested store is already in hand.** `scan_nested_repos` runs `cat-file --batch-all-objects --batch` (lines 2650-2654), which prints every object (reachable or not) as `<oid> <type> <size>\n<bytes>\n`; `_git_object_hit` (lines 2556-2582) already walks those records.
- **F6.** `SECRET_NAME_RE` (2316-2320) is anchored `(^|/)...$` with no MULTILINE flag. Two consequences. First, its `\.env(\..*)?` branch can match across a `/` (`a/.env.d/x.txt` matches though `x.txt` does not), but the component that starts `.env.` is then itself a matching part. Second, `$` matches only at the end or before a final newline, so a full path such as `secrets/a.txt` does not match, and neither does a name holding an inner newline (`docs\n.env`). Today `rev-list --objects` prints tree paths as well as blob paths and the loop at 2683-2688 splits its output on newlines and checks every printed path, so a reachable directory named `secrets` and a reachable entry `id_rsa\nx` (printed as `id_rsa`) both refuse. Checking every part of a name, split on `/` and on newline, therefore refuses every reachable path refused today, plus the unreachable ones.
- **F7. This repo holds example URL passwords in tracked test files**, on real hosts (`tests/issue_watch/test_origin_parity.py` line 55 and `tests/unit/test_ccsession_tag.py` line 3733, both `github.com`) and on reserved hosts (`tests/skills/test_issue_post_guards.py` line 334 `db.example.test`; `tests/worktree_cleanup/test_archive.py` lines 1155 and 1994 `example.invalid`).
- **F8. The prune spy cannot see the reason.** `remove_worktree` is called with `reason` as a positional argument (lines 4655-4658), but the spy in `tests/worktree_cleanup/test_verbs.py` lines 1154-1156 reads `kwargs.get("reason")`, so `seen == [None]` holds whatever reason is passed. `reason` is the eighth parameter of `remove_worktree` (3902).
- **F9.** The `archive` verb stops only when the deciding rule number is below 6 (4826); with `--as` it also stops on a failed process scan or a process inside the worktree (4830-4848). A failure of rule 6, 7 (idle floor) or 8 (pinning) never stops it.

<!-- Source: Debate INV-001, INV-003, INV-006, INV-007, INV-013, INV-015, INV-020 - merged per Change #3 -->
- **F10.** Every hunk header of a saved patch can hold old-file text after its second `@@`: by default git writes the nearest earlier line of the old file that starts with a letter, `_` or `$` (the function-context line), cut to a fixed length (the cut length is UNVERIFIED by run; xdiff's buffer is 80 bytes). `_PATCH_TAIL` (298) and `_DIFF_BASE` (289-291) cannot turn it off. `_added_text` (2934-2949) sets `in_hunk` on any line that starts `@@` and never reads the rest of it, and the only `@@` test (`test_archive.py:1863-1865`) has an empty tail.
- **F11.** With `--binary` (298) git writes both directions of a binary change: a changed binary's reverse hunk and a deleted binary's reverse `literal` hold HEAD bytes (git patch format; UNVERIFIED by run). Today a working-tree deletion is never read (3036-3041, "its name is checked, it is never read"), a staged deletion is skipped (3010-3013), and `_new_blob_ids` keeps only the new id of `index <old>..<new>` (2993-2996). A HEAD blob that is not on a remote is already scanned in `_bundle_local_commits` (3124-3137), so the unscanned case is a HEAD binary already reachable from a remote.
- **F12.** One constant, `_URL_CREDENTIAL_PATTERN` (2434-2436), feeds `_URL_CREDENTIAL_BYTES_RE` (2438), which is used by `_scan_stream` (2459; nested `.git` files), `_git_object_hit` (2576-2579; nested objects, staged binaries, the bundle), the link-text check (2716) and the added-line check (3030). A change to that constant changes all four.
- **F13.** `_LOCAL_PATHS_TAIL` (303-306) and `_NESTED_PATHS_TAIL` (338-340) have no `--root`, and the runner passes the user's environment and git config through (`_env_for`, 817-831). With `log.showRoot=false`, `git log` lists no files for a root commit (git documentation; UNVERIFIED by run). A local orphan root commit holding `a.txt` and a byte-identical `secrets.json` therefore hides `secrets.json`: `rev-list --objects` names the shared blob once, by the name that sorts first (comment at 301-302), and the name check at 3126-3128 never sees `secrets.json`. On the nested side the gap 3 tree parser (section 7) covers the same case.
- **F14.** `make_nested` (`test_archive.py:1102-1109`) commits, so a nested store has loose objects on disk. A `Case(..., replies=...)` handler replaces the whole `--batch-all-objects` output (1479-1498), so those objects' ids are missing from `ids` and `_scan_git_folder` refuses through `_unread_git_data` (2612-2614, 2622, 2727) with "git data in .git/objects that git did not read". A synthetic tree reply can therefore test a refusal only, and only because the tree check runs before `_scan_git_folder`.
- **F15.** The save writes these files and nothing else: the two patches (3246-3251), `tracked-paths.txt` with names already name-checked (3252-3253, 3023-3027), the bundle of scanned objects (3254, 3124-3137), `saved-paths.txt`, and `MANIFEST.md` with metadata and checksums. Refusal reasons carry a path or patch name only (3031, 3041, 3045).
- **F16.** The URL pattern is bounded: its longest match is 1 + 30 + 3 + 256 + 1 + 256 + 1 = 548 bytes (2435), under a 1024-byte tail. Two token shapes are unbounded: the JWT (2332, `{10,}` segments) and the private-key header (2331, `[A-Z ]*`).

## 3. Decisions on the open questions

<!-- Source: Base (original, modified) - gap 1, 2 and 4 rows changed by the debate; two rows added (binary sections, untracked .dev URL check) - merged per Change #4 -->
| Question | Decision | One-sentence reason |
|---|---|---|
| Gap 1: whole patch or context lines only? | Scan context lines, removed lines and hunk-header tails of both patches for URL passwords, through a separate compiled pattern that exempts documentation hosts; added lines keep the strict pattern; tokens stay added-lines-only. | All three line kinds are HEAD text copied into the evidence repo (F1, F10); the issue names URL passwords, and token acceptance on context lines is a pinned policy (F2). |
| Gap 1, binary sections (added by the debate) | Read the HEAD blob of every binary section through the existing `cat-file --batch` read and apply the same context rule (URL passwords, documentation hosts exempt, tokens accepted). | The patch republishes those bytes (F11); applying a different rule to the same text in a binary file is the inconsistency the next gap report would name. |
| Gap 2: add URL to `file_has_secret`, or merge the scanners? | Both, narrowly: `file_has_secret(path, *, urls=False)` delegates regular files to `_scan_stream(path, *, urls=...)` (one block reader, 1024-byte tail, closes item 6 in part) and keeps its link branch; only the unstaged-binary check passes `urls=True`. | Widening the untracked and ignored scan would refuse ordinary notes (F3); one reader removes the duplicate loop and the 256-byte tail. |
| Gap 3: parse trees from `cat-file`, or `ls-tree -r` per commit? | Parse tree entries out of the existing `cat-file --batch-all-objects --batch` output; check every part of every entry name, directories and gitlinks included. | No new git command or input path; one pass also covers dangling trees no commit names; per-commit `ls-tree` scales with the commit count. |
| Gap 4: `ls-files -z --cached`? Same hole in the worktree? | Call `git ls-files -z --cached` in each nested folder, registered in `_NESTED_READ_TAILS`; check every `/`- and newline-separated part of each path. The worktree has no index hole, but it has a root-commit hole under `log.showRoot=false`, closed by adding `--root` to `_LOCAL_PATHS_TAIL` (section 9). | The worktree's changed paths come from `diff --name-only -z` (2911-2916), never from a blob listing; its local commits' paths come from `log`, which omits root-commit files under that setting (F13). |
| Untracked and ignored `.dev` files: add the URL check? (added by the debate) | No. Accepted residual (section 16), recorded in a `shortcut:` comment on `first_secret`, follow-up candidate (section 21). | It would refuse 3 of 27 measured worktrees (F3). |
| Item 7 (crafted loose object) | ACCEPT, recorded in `_unread_git_data`'s `shortcut:` text. | Section 10. |
| Item 8 (quoted non-ASCII staged binary path) | ACCEPT (fails closed). | Section 10. |
| Item 11 (`.superclaude/.gitignore`) | ACCEPT. | Section 10. |

## 4. Gap 1: URL password on a context line, a removed line or a hunk-header tail

<!-- Source: Base (original, modified) - requirements widened to header tails; boundary rule replaced (Debate C-001 regex and probe table); exemption kept out of the shared constant (Debate INV-007); hunk walk from Variant C, Section gap 1 - merged per Change #5 -->
**Requirements.**

- R1.1 The save shall refuse when, in `tracked-changes.patch` or `tracked-changes-staged.patch` (`TRACKED_PATCH_NAME` and `STAGED_PATCH_NAME`, 2850-2851), a context line (` `) or a removed line (`-`) inside a hunk, or the text after the second `@@` of a hunk header, holds a URL password whose host is not a documentation host (R1.6).
- R1.2 The save shall also refuse when a hunk-header tail is at least `_HUNK_TAIL_CUT` bytes long (after its leading space) and ends inside URL userinfo: a scheme, `://`, a user part, `:` and at least one password byte, with no `@` before the end. No documentation-host exemption applies to such a cut tail, because its host is not in the text.
- R1.3 The refusal reason for R1.1 and R1.2 shall be exactly `possible secret in a context or removed line of <patch name>` (a header tail is a line of the HEAD file, F10).
- R1.4 The added-line check and its reason `possible secret in an added line of <patch name>` shall stay unchanged and run first for each patch; added lines keep the strict pattern `_URL_CREDENTIAL_BYTES_RE` with no exemption.
- R1.5 Token shapes on context lines, removed lines and header tails shall stay allowed (F2). This is a stated false-positive trade, not a claim that shared tokens are harmless.
- R1.6 A documentation host is, case-insensitively, `localhost`, `127.0.0.1`, `[::1]`, any name ending in `.example`, `.invalid`, `.test` or `.localhost`, and `example.com`, `example.net`, `example.org` or any subdomain of them; optionally followed by `:` and 1 to 5 digits; then a character that cannot continue a host (not a letter, digit, `.`, `_`, `~`, `%`, `@`, `:`, `\` or `-`); then no `@` before the address part ends at `/`, `?`, `#`, whitespace or the end of the text. A second `@` before the address ends makes a URL parser take the last `@` as the host boundary, so such text is never exempt.
- R1.7 `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE` and `_URL_CREDENTIAL_BYTES_RE` (2434-2438) shall stay unchanged. The exemption shall be a separate compiled pattern used only by the gap 1 context scan and the binary-section scan of section 5.
- R1.8 Other lines outside hunks (`diff --git`, `index`, `---`, `+++`, mode lines, `GIT binary patch` base85 blocks) shall not be scanned, as today. The no-newline marker line (`\`) is skipped.

**Functions to change** (all in `scripts/worktree_cleanup.py`):

- Add `_hunk_lines(patch: bytes) -> Iterator[tuple[bytes, bytes]]` and rewrite `_added_text` (2934-2949) on top of it, in a behaviour-preserving commit. The iterator walks `patch.split(b"\n")`: a line starting `diff --git ` leaves the hunk; a line starting `@@` enters a hunk and yields `(b"@", tail)`, where `tail` is `line.split(b"@@", 2)[2]` when the line has a second `@@` and `b""` otherwise; inside a hunk a line whose first byte is `+`, ` ` or `-` yields `(that byte, line[1:])`; every other line is skipped. `_added_text(patch)` becomes `b"\n".join(p for k, p in _hunk_lines(patch) if k == b"+")`, so its direct test at `test_archive.py:1863-1865` and every added-line test keep passing unchanged.
- Add, beside `_URL_CREDENTIAL_BYTES_RE` (2438), these constants. Every quantifier is bounded, as the comment at 2433 requires:

```python
# A documentation host (RFC 2606 and RFC 6761 names, loopback), its optional port, a
# character that ends the host, and no second "@" before the address part ends.
_DOC_HOST_EXEMPTION = (
    r"(?!(?:localhost|127\.0\.0\.1|\[::1\]"
    r"|(?:[a-z0-9-]{1,63}\.){0,8}[a-z0-9-]{1,63}\.(?:example|invalid|test|localhost)"
    r"|(?:[a-z0-9-]{1,63}\.){0,8}example\.(?:com|net|org))"
    r"(?::\d{1,5})?(?![A-Za-z0-9._~%@:\\-])[^@/?#\s]{0,256}(?:[/?#\s]|$))"
)
# shortcut: a real password on a documentation host is saved when it sits on a context
# line, a removed line, a header tail or the HEAD side of a binary; narrow the host list
# if such a host ever carries real credentials.
_URL_CONTEXT_BYTES_RE = re.compile(
    (_URL_CREDENTIAL_PATTERN + _DOC_HOST_EXEMPTION).encode("ascii"), re.IGNORECASE
)
# A hunk-header tail cut by git inside URL userinfo (no "@" left to bound the host).
_URL_CUT_TAIL_RE = re.compile(
    rb"[A-Za-z][A-Za-z0-9+.-]{0,30}://[^/\s:@]{1,256}:[^/\s@]{1,256}\Z"
)
# shortcut: the length at which git cuts a hunk-header tail, measured on the git in use
# (test_git_cuts_a_hunk_header_tail_at_the_known_length); a git that cuts elsewhere
# leaves a cut password unrefused, and that test fails first.
_HUNK_TAIL_CUT = <the length measured when the change is made; expected 80, UNVERIFIED>
```

  The implementer sets `_HUNK_TAIL_CUT` to the value the measuring test observes (the regression tests below) and records the observed value in the pull request body.
- Add `_context_has_url_password(patch: bytes) -> bool`: collect the payloads of kinds `b" "`, `b"-"` and `b"@"` from `_hunk_lines(patch)`; return True when `_URL_CONTEXT_BYTES_RE.search(b"\n".join(payloads))` matches (lines are joined with their newline, never concatenated), or when any header tail `t`, with one leading space removed, has `len(t) >= _HUNK_TAIL_CUT` and `_URL_CUT_TAIL_RE.search(t)` matches.
- In `_scan_tracked`, inside the loop at 3028-3031, after the added-line check of each patch: `if _context_has_url_password(patch): raise _Refuse(f"possible secret in a context or removed line of {name}")`.
- Reword the comment at 2433 to `# scheme://user:password@host.example, the password being any non-empty text. Every part is bounded.`, so an uncommitted edit of the pattern lines (2434-2436), which carries line 2433 as context, is not refused by this very rule. The new comment is exempt (probe table below).

<!-- Source: Base (original, modified) - false-positive policy extended with the cost measurement of Variant A (debate round 2) and Debate INV-008 - merged per Change #6 -->
**False-positive policy.** Added lines keep the strict pattern, so the existing tests at `test_archive.py:1997-2012` (`example.invalid` on added lines) keep refusing. On context lines, removed lines, header tails and the HEAD side of binary sections (section 5), a documentation host never refuses: that covers the brief's `postgres://user:pass@localhost` and the reserved-host fixtures (F7). Tokens never refuse there (R1.5).

Measured cost (`git grep -I -n -P` with the exact `_URL_CREDENTIAL_PATTERN` over every tracked file, classified by the R1.6 rule; measured in debate round 2 and reproduced independently): 87 matching lines in 56 files; 64 lines in 52 files have a non-documentation host; 49 of those files are write-once logs and archived task files under `.dev/`; outside `.dev/` exactly 3 lines refuse (`scripts/worktree_cleanup.py:2433`, reworded by this change; `tests/issue_watch/test_origin_parity.py:55`; `tests/unit/test_ccsession_tag.py:3733`). Across the 52 files, 426 of 326,336 lines (0.13%) lie within three lines of an offender. Only an edit still uncommitted at archive time counts, because both patches are working tree or index against `HEAD` (298). The window is three lines only under git's default; a user's `diff.context` or `diff.interHunkContext` setting reaches the save through the inherited config (817-831) and widens it, which can only add false refusals, never leak (INV-008, accepted in section 16). A refusal keeps the worktree, and the remedy (commit and push the edit, or keep the worktree) loses nothing.

A cut header tail (R1.2) refuses whatever its host, because the host is not in the text; `_URL_CUT_TAIL_RE` needs a scheme, `://`, a user, `:` and a password byte at the very end of a tail at least `_HUNK_TAIL_CUT` bytes long, so a short tail such as `REDIS = "redis://cache:6379"` never refuses under R1.2.

<!-- Source: Base (original, modified) - B's red test kept with an added precondition; header-tail tests (Debate INV-001), controls (Variant C, Section gap 1), probe table (Debate C-001), mutation guards (Debate INV-007) - merged per Change #7 -->
**Regression tests** (`tests/worktree_cleanup/test_archive.py`, after line 2020; helpers `prep`, `raw_git`, `refused`, `read_work`, `PATCH_FLAGS`, `TRACKED`, `STAGED` already exist there):

- `test_a_url_password_on_a_context_or_removed_line_is_refused`, parametrized over `line` in `("context", "removed")` and `staged` in `(False, True)`. Fixture: before `prep(case)`, write `case.repo.main / "cfg.txt"` = `b"a\nurl = https://user:hunter2pass@db.corp.internal/r\nb\n"` (a file name `prep` does not write), so `prep` commits and pushes it and the bundle scan cannot refuse it first (F1). Then in the worktree edit line `b` to `b edited` (context) or delete the URL line (removed); for `staged`, `git add cfg.txt` and write the HEAD bytes back. Precondition: in `raw_git(case.path, "diff", *PATCH_FLAGS, *(["--cached"] if staged else []), "HEAD")` the only line holding `hunter2pass` starts with `b" "` (context) or `b"-"` (removed). Assert `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in a context or removed line of " + (STAGED if staged else TRACKED)` and `not Path(case.clone).exists()`. Red on 94f406cbd: `_scan_tracked` reads added lines only, so `read_work` returns `UnsharedWork` and `refused` fails its `ArchiveResult` assertion.
- `test_a_url_password_in_a_hunk_header_tail_is_refused`, parametrized over `staged` in `(False, True)`. Fixture: before `prep`, write `case.repo.main / "func.txt"` = `b"DATABASE_URL=postgres://app:hunter2pass@db.corp.internal/x\n" + b"    pad\n" * 6 + b"    last\n"` (only the first line starts with a letter, so git picks it as the function-context line). In the worktree change `    last` to `    last edited` (staged variant: `git add`, then write the HEAD bytes back). Precondition: every line of the matching `raw_git` diff that holds `hunter2pass` starts with `b"@@"` and holds it after the second `@@` (the URL is in no hunk payload). Assert the R1.3 reason for the matching patch name. Red on 94f406cbd: the `@@` line is never read.
- `test_a_hunk_header_tail_cut_inside_a_url_password_is_refused`. Measure the cut first, inside the test: in a scratch repository under `tmp_path` (`git_in(probe, "init", "-q")`, commit `long.txt` = `b"A" * 200 + b"\n" + b"    pad\n" * 6 + b"    last\n"`, edit `    last`, read `raw_git(probe, "diff", "HEAD")`), set `cut = len(tail) - 1`, where `tail` is the text after the second `@@` of the hunk header. Then, before `prep`, write `case.repo.main / "cut.txt"` = `b"DATABASE_URL=postgres://app:" + b"p" * (cut + 10) + b"@db.corp.internal/x\n" + b"    pad\n" * 6 + b"    last\n"`; edit `    last` in the worktree. Precondition: the header tail of `cut.txt`'s hunk is `cut + 1` bytes long, holds `b"://app:"` and holds no `@`. Assert `refused(case, tmp_path) == "saved copy failed: possible secret in a context or removed line of " + TRACKED`. Last, assert `cut == wc._HUNK_TAIL_CUT`. Red on 94f406cbd at the refusal assertion (the save succeeds); the last assertion is reached only after the fix.
- `test_git_cuts_a_hunk_header_tail_at_the_known_length` (no worktree; scratch repository under `tmp_path` as above): assert the measured `cut == wc._HUNK_TAIL_CUT`. This pins the constant to the git in use; it is not red evidence for the gap.
- Control `test_a_documentation_url_on_a_context_line_or_header_tail_is_not_refused`: before `prep`, write `case.repo.main / "doc.txt"` = `b"DATABASE_URL=postgres://user:pass@localhost/db\n" + b"    pad\n" * 4 + b"    https://u:pw@db.example.test/x\n" + b"    pad\n" + b"    last\n"`; edit `    last` (the hunk then holds the three lines above it as context, the `db.example.test` line among them, and the header tail is the first line). Precondition (payload present): `b"user:pass@localhost"` appears after the second `@@` of the header and `b"u:pw@db.example.test"` on a context line of the diff. Assert `read_work(case)` is an `UnsharedWork`. Passes before and after; fails if the exemption is removed.
- Negative control `test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused`: as the first test (context, working), with the URL line `b"url = https://u:pw@localhost/ and https://u:hunter2pass@db.corp.internal/\n"`. Assert the R1.3 reason. Red on 94f406cbd as the first test.
- Existing control kept unchanged: `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` (`test_archive.py:1841-1849`), tokens on context lines still save.
- `test_documentation_host_exemption_probes` (no git), parametrized over `(probe, refuses)`; assert `bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses` for each of these 24 probes (bytes):

| Probe | Refuses |
|---|---|
| `https://u:pw@localhost:5432@evil.net/` | True |
| `https://u:pw@localhost"@evil.net/` | True |
| `https://u:pw@localhost\@evil.net/` | True |
| `https://u:pw@localhost)@evil.net/` | True |
| `"postgres://u:pw@localhost"` | False |
| `https://u:pw@localhost?x=1` | False |
| `https://u:pw@localhost#frag` | False |
| `(https://u:pw@db.example.test)` | False |
| `postgres://u:pw@LOCALHOST/db` | False |
| `postgres://u:pw@localhost:5432/db` | False |
| `postgres://u:pw@[::1]:8080/` | False |
| `postgres://user:pass@localhost` | False |
| `https://u:pw@api.example.com/x` | False |
| `scheme://user:password@host.example, the password` | False |
| `https://u:pw@localhost.evil.net/` | True |
| `https://u:pw@127.0.0.1.evil.net/` | True |
| `https://u:pw@example.com.evil.net/` | True |
| `https://u:pw@localhost@evil.net/` | True |
| `a https://u:pw@localhost/ b https://u:pw@evil.net/` | True |
| `{"a":"postgres://u:pw@localhost","b":"x@y.z/"}` | True (accepted false refusal) |
| `https://u:pw@0.0.0.0/` | True (accepted false refusal) |
| `https://u:pw@127.0.0.2/` | True (accepted false refusal) |
| `https://u:pw@localhost./` | True (accepted false refusal) |
| `https://u:pw@db.corp.internal/r` | True |

  The same test asserts `bool(wc._URL_CREDENTIAL_BYTES_RE.search(probe))` is True for every probe, so the strict pattern is shown unchanged (R1.7).
- `test_a_documentation_host_password_still_refuses_outside_context_lines` (INV-007 guard), parametrized over `where` in `("added-line", "staged-binary", "nested-git-file")`: added line: `prep`, write `tracked.txt` as `b"one\ntwo\nthree\nurl = https://user:hunter2pass@localhost/r\n"`, assert `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in an added line of " + TRACKED`; staged binary: `prep`, append `b"\x00https://user:hunter2pass@localhost/r\x00"` to `bin2.dat`, `git add bin2.dat`, write the HEAD bytes back, assert `"saved copy failed: possible secret in bin2.dat"`; nested file: `folder = make_nested(case)`, `git_in(folder, "remote", "add", "origin", "https://someone:hunter2pass@localhost/r.git")`, assert `scan(case, folder) == "possible secret in .dev/nested/.git/config"`. Each passes on 94f406cbd and turns red only if the exemption reaches `_URL_CREDENTIAL_BYTES_RE`; it is a mutation guard, not red evidence.

## 5. Gap 1, binary sections: the HEAD version of a changed binary file

<!-- Source: Debate INV-003 - merged per Change #8 (policy from Variants A and C, mechanism corrected in debate round 3) -->
**Requirements.**

- R5.1 For every binary path of either patch (`_binary_paths` of the two numstat reads, 3032-3035), the save shall read the HEAD blob named by the old id of that path's `index <old>..<new>` line and refuse when it holds a URL password under the context rule (`_URL_CONTEXT_BYTES_RE`: documentation hosts exempt, tokens accepted), with reason `possible secret in the HEAD version of <path>`.
- R5.2 An all-zero old id (a binary added by the change) shall be skipped. Ids are deduplicated and read in one `git cat-file --batch` call per save, with the ids on standard input (the existing `_CAT_FILE_TAIL` shape, 324).
- R5.3 The read shall fail closed: a path whose section has no complete old id (`_OBJECT_ID_RE`, 348; for example a quoted name, item 8) refuses with `<path> could not be matched in <patch name>`; output over `SAVE_MAX_BYTES` refuses through `_read` (2895-2896); unreadable output, a missing object, or a set of ids read that differs from the set requested refuses with `git objects could not be read back`, as `_object_hit` does (2968-2969).
- R5.4 `_git_object_hit`'s return contract and its callers (`_object_hit`, `scan_nested_repos`) shall not change; `_object_hit` keeps tokens plus the strict URL pattern for new blobs and local commits.

**Functions to change.**

- Behaviour-preserving extraction: generalize `_new_blob_ids` (2973-2997) into `_index_blob_ids(patch: bytes, side: int) -> dict[str, str]` (side 0 is the old id, 1 the new id; the same header rule, so a quoted name still gives no entry), and keep `_new_blob_ids(staged)` as `return _index_blob_ids(staged, 1)` so `_staged_binary_hit` and every existing test are untouched.
- Add `_old_binary_hit(runner, worktree, sections: Sequence[tuple[str, bytes, Sequence[str]]]) -> str | None`, where each section is `(patch name, patch, binary paths)`: build `{old id: path}` from `_index_blob_ids(patch, 0)` with R5.2 and R5.3, read the ids with `_read(runner, worktree, ["cat-file", *_CAT_FILE_TAIL], stdin)`, iterate the records with `_batch_objects` (section 7; a `ValueError` refuses per R5.3), return the path of the first record where `_URL_CONTEXT_BYTES_RE.search(data, start, stop)` matches, then refuse when the ids read differ from the ids requested.
- In `_scan_tracked`, after the staged-binary check (3042-3045): `hit = _old_binary_hit(runner, worktree, ((TRACKED_PATCH_NAME, working, binary_w), (STAGED_PATCH_NAME, staged, binary_s)))`; on a hit raise `_Refuse(f"possible secret in the HEAD version of {hit}")`.

**False-positive policy.** The same as context lines (section 4). The stricter alternative was measured during the debate with `git grep -P` over every tracked file: no tracked binary holds a token or URL-password shape, so no existing binary here newly refuses. A binary path with a quoted (non-ASCII) name now also refuses when it changes in the working tree, not only when staged (R5.3): this extends item 8's accepted fail-closed refusal and is listed in section 14.

**Regression tests** (`test_archive.py`, after the gap 1 tests):

- `test_a_url_password_in_the_head_version_of_a_changed_binary_is_refused`, parametrized over `how` in `("deleted-working", "deleted-staged", "modified-working")`. Fixture: before `prep`, write `case.repo.main / "urlbin.dat"` = `b"\x00url https://user:hunter2pass@db.corp.internal/r\x00"` (shared after `prep`, so the bundle scan cannot refuse it first). Then: `os.remove` it (deleted-working); `git rm -q urlbin.dat` (deleted-staged); or write `b"\x00clean\x00"` (modified-working). These removals act on the test's temporary worktree only. Preconditions: `urlbin.dat` is listed with `-\t-` in the matching numstat; the old id of its `index` line in the matching `raw_git` patch equals `git_in(case.path, "rev-parse", "HEAD:urlbin.dat").strip()`; the new bytes hold no URL password. Assert `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in the HEAD version of urlbin.dat"`. Red on 94f406cbd: a deleted binary is checked by name only and a changed one only by its new bytes.
- Controls (each asserts `read_work(case)` is an `UnsharedWork`): a deleted clean binary (`os.remove(case.path / "bin.dat")`); a deleted binary whose HEAD blob holds only a documentation-host password (before `prep`, `docbin.dat` = `b"\x00https://u:pw@localhost/r\x00"`, then remove it). The existing `test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only` (`test_archive.py:1910-1920`) is the token-only control: it keeps its acceptance assertion; only its no-read assertion changes (section 18). New-side tokens still refuse: `test_a_token_in_a_changed_binary_file_is_refused_by_name` (1923-1935) stays unchanged.

## 6. Gap 2: URL password in an unstaged binary change

<!-- Source: Base (original, modified) - direct _scan_stream call replaced by file_has_secret(urls=True) with the link branch kept (Debate C-003); delegation and controls from Variant C, Section gap 2; residual comment per Debate INV-002 - merged per Change #9 -->
**Requirements.**

- R2.1 A working-tree binary change (a path listed with `-` counts by `diff --numstat -z HEAD` that exists in the working tree) shall be refused when its bytes hold a token shape or a URL password (strict pattern), with reason `possible secret in <path>`. A path that is a symlink is checked by its link text, with both pattern families, and its target is never opened.
- R2.2 The untracked and ignored file scan (`first_secret`, call at 3603-3605) shall keep its current pattern set: name and tokens, no URL check. This is an accepted residual (section 16).

**Functions to change.**

- `_scan_stream(path: str, *, urls: bool = True) -> bool` (2446-2462): unchanged except the keyword; with `urls=False` it checks tokens only. The default stays True so `_scan_git_folder` (2725) keeps the URL check, guarded by `test_archive.py:1153-1162` and `1393-1402` (INV-017).
- `file_has_secret(path: str, *, urls: bool = False) -> bool` (2403-2422): keeps its `lstat` dispatch and link branch; the link text is checked with `_bytes_have_secret` and, when `urls` is True, also `_URL_CREDENTIAL_BYTES_RE`; a regular file returns `_scan_stream(path, urls=urls)`; any other entry returns False. Its own block loop (2414-2422) is removed from the code (item 6, section 10).
- `_scan_tracked` binary loop (3036-3041): replace `first_secret(worktree, [path])` with `file_has_secret(os.path.join(worktree, path), urls=True)`. The name was already checked at 3023-3027 for every changed path (the binary paths are a subset of `paths`, both from `diff ... HEAD`), so dropping `first_secret`'s name check loses nothing. A file that disappears between `lexists` (3038) and `lstat` raises `OSError`, which refuses the save as today (INV-023).
- `first_secret` (2425-2430): unchanged code; add the comment `# shortcut: saved .dev and .superclaude files get name and token checks only, no URL-password check, so a real password pasted into a note is copied to the evidence repo; add urls=True here once the follow-up chooses between refusing, warning and a per-note allow marker.`

This matches the staged-binary path, which already reads the index blob through `_git_object_hit` with both pattern families (2576-2579).

**False-positive policy.** The full strict URL pattern applies, as it already does to staged binaries and to nested `.git` files; there is no documentation-host exemption for new binary bytes. A binary file that embeds a password URL is rare. F3 is why the wider untracked scan is left alone.

**Regression tests** (`test_archive.py`, next to line 1923):

- `test_a_url_password_in_an_unstaged_binary_change_is_refused`, parametrized over `place` in `("in-block", "across-the-block-edge")` and `how` in `("working", "staged-restored")`. `prep(case)`. In-block: append `b"\x00https://user:hunter2pass@db.corp.internal/r\x00"` to `bin2.dat`. Across the edge: write `bin2.dat` as `b"\x00" + b"x" * ((1 << 20) - 300) + b" https://" + b"u" * 200 + b":" + b"p" * 200 + b"@db.corp.internal/r\x00"`, so the 1 MiB block edge falls inside the password and the match needs more than 256 bytes of the first block. Staged-restored: `git add bin2.dat`, then write the HEAD bytes back (a guard that passes before and after, through the staged path). Precondition: `bin2.dat` is listed with `-\t-` in the matching `raw_git` numstat. Assert `refused(case, tmp_path, "hunter2pass") == "saved copy failed: possible secret in bin2.dat"` and `not Path(case.clone).exists()`. The `working` cases are red on 94f406cbd (`file_has_secret` checks tokens only).
- Control `test_a_clean_unstaged_binary_change_is_saved`: append `b"\x00clean\x00"` to `bin2.dat`; assert `read_work(case)` is an `UnsharedWork`.
- Unit test `test_file_has_secret_checks_link_text_for_urls_only_when_asked` (no git, next to `test_archive.py:1010`): a link whose text is `https://u:hunter2pass@db.corp.internal/r` gives `file_has_secret(link) is False` and `file_has_secret(link, urls=True) is True`; a link whose target file holds that URL gives False with `urls=True` (the target is never opened); a regular file holding the URL gives False by default and True with `urls=True` (the default stays token-only).

## 7. Gap 3: secret-named path only in a dangling nested commit or tree

<!-- Source: Base (original, modified) - whole-name check replaced by the per-part helper (Debate A-003, INV-004); parser contract from debate round 2; directory and gitlink entries checked (Debate X-005) - merged per Change #11 -->
**Requirements.**

- R3.1 A nested repository shall be refused when any tree object in its store, reachable or not, has an entry name with a part (split on `/` and on newline) that matches `SECRET_NAME_RE`, directory (`40000`) and gitlink (`160000`) entries included, with reason `possible secret in <folder>: a secret-named path in its history (<part>)`. The wording is the same as the existing history reasons on purpose (section 21).
- R3.2 A tree object whose body cannot be parsed shall refuse the save with `<folder> could not be scanned (a tree object could not be read)` (fail closed).
- R3.3 The check runs after the existing `rev-list` and `log` name checks (2683-2692), so their reasons (and the exact strings asserted at `test_archive.py:1250-1252` and `1263-1265`) still win for reachable paths, and before `_scan_git_folder` (2693).
- R3.4 The reason shall name the matching part only, so it is always a single line holding no raw newline.

**Functions to change.**

- Behaviour-preserving extraction: `_batch_objects(data: bytes) -> Iterator[tuple[str, bytes, int, int]]` from `_git_object_hit` (2564-2581). It yields `(oid, type, start, stop)` per record, with exactly today's framing rules (a header of three space-separated parts whose third is digits; `data[stop]` must be a newline), and raises `ValueError` where `_git_object_hit` returns `readable=False` today. `_git_object_hit` is rewritten on top of it and keeps its return contract `(hit, readable, ids)` exactly, including the partial `ids` on an unreadable list (`ValueError` maps to `(None, False, ids)`). The existing tests (for example `test_an_object_list_that_cannot_be_read_refuses_the_save`, `test_archive.py:1479-1498`) pass untouched.
- Add `_secret_name_part(name: str) -> str | None`: split `name` on `/` and on `\n`; return the first non-empty part for which `SECRET_NAME_RE.search(part)` matches, else None. It is used by the tree parser (here) and by the index check (section 8).
- Add `_secret_tree_entry(data: bytes) -> str | None`, raising `ValueError` when a tree is unreadable. Contract:
  - Input: every record of `_batch_objects(data)` whose type is `b"tree"`; the body is `data[start:stop]`. `_git_object_hit` runs first, so the framing is already proven readable.
  - Id width: `{40: 20, 64: 32}[len(oid)]`, from the record's own header id; any other length is unreadable.
  - Entry grammar: `mode SP name NUL id`. `mode` is 1 to 6 octal digits (git writes `40000`; older repositories may hold `040000`). `name` is one or more bytes holding no `/` and no NUL. `id` is raw binary of the id width. An empty body is a valid empty tree.
  - Unreadable (raise `ValueError`): no SP before `stop`; a mode that is empty, longer than 6 bytes or not octal digits; no NUL before `stop`; an empty name or a name holding `/`; `nul + 1 + width > stop` (a truncated id). Trailing bytes after the last whole entry fail the next entry's parse, so they need no separate rule (the debate confirmed that `100644 x\0<20 bytes>10` reads as unreadable).
  - Name check: every entry, whatever its mode: `part = _secret_name_part(os.fsdecode(name))`; return the first `part` found.
- In `scan_nested_repos`, after the `history` loop (2692) and before `_scan_git_folder` (2693): call `_secret_tree_entry(objects.stdout_bytes or b"")`; on `ValueError` return the R3.2 reason; on a part return the R3.1 reason. No new read is made; the bytes stay under the runner's `SAVE_MAX_BYTES` cap (`OutputTooLarge` subclasses `RefusedCommand`, caught at 2670); parsing is one linear pass.

**False-positive policy.** For reachable trees the per-part check refuses exactly what today's full-path checks refuse (F6): every full-path match of `SECRET_NAME_RE` is also a match on some single part (INV-021), and today's `rev-list` output already name-checks directory paths. The only new refusals are secret-named parts in trees no ref or reflog reaches, which is the gap itself. A nested repository that once committed `.env` and then rewrote history refuses until its dangling objects are pruned; this is intended, because those objects are copied into the evidence repo. Git-written trees always parse, so R3.2 refuses only hand-made or damaged stores. As a side effect, the parser also covers nested root commits hidden by `log.showRoot=false`, grafts and shallow cut points (INV-016).

<!-- Source: Base (original, modified) - real-git dangling fixture kept and extended (packed variant, archive run); synthetic tree test replaced by no-git parser tests (Debate INV-013, Variant C, Section gap 3), parity test (Variant A, Section 5), propagation test (Debate INV-013) - merged per Change #12 -->
**Regression tests** (`test_archive.py`, after line 1265):

- `test_a_secret_named_path_only_in_a_dangling_object_refuses_the_save_by_name`, parametrized over `kind` in `("commit", "tree", "commit-packed")`. Fixture: `folder = make_nested(case)`; write a file `plain\n` under `tmp_path` and `blob = git_in(folder, "hash-object", "-w", str(file)).strip()`; `git_in(folder, "update-index", "--add", "--cacheinfo", f"100644,{blob},keys/id_rsa")`; `tree = git_in(folder, "write-tree").strip()`; for `commit` and `commit-packed`, `git_in(folder, "commit-tree", tree, "-m", "dangling")` (no ref, no reflog entry); then `git_in(folder, "update-index", "--force-remove", "keys/id_rsa")` (drops the index entry of the test's own temporary nested repository; no file is touched); for `commit-packed`, also `git_in(folder, "repack", "-a", "-d", "--keep-unreachable", "-q")` (a pack inside the test's temporary store). Preconditions (they document the gap): `b"id_rsa"` is in neither `raw_git(folder, "rev-list", "--objects", "--all", "--reflog", "--indexed-objects")` nor `raw_git(folder, "log", "--format=", "--name-only", "-z", "--no-renames", "-m", "--all", "--reflog")`, and `tree` is listed in `raw_git(folder, "cat-file", "--batch-all-objects", "--batch-check")`. Assert `scan(case, folder) == "possible secret in .dev/nested: a secret-named path in its history (id_rsa)"`, then `result = case.run()`; assert `not result.ok`, `result.reason == "saved copy failed: " + reason` and `not Path(case.clone).exists()`. Red on 94f406cbd: the content `plain` holds no token, the loose or packed objects are listed in `ids`, and no name check sees `id_rsa`, so `scan` returns None.
- `test_the_tree_entry_parser_reads_valid_trees` (no git), parametrized: a SHA-1 tree (40-hex header, entries `100644 a.txt\0<20 bytes>` and `40000 docs\0<20 bytes>`) gives None; a SHA-256 tree (64-hex header, 32-byte ids) gives None; an empty tree body gives None; a `40000 secrets\0<20 bytes>` entry gives `"secrets"`; a `160000 id_rsa\0<20 bytes>` gitlink gives `"id_rsa"`; an entry named `b"docs\n.env"` gives `".env"` (a single-line part); a `040000 .env.d\0<20 bytes>` entry gives `".env.d"`; a `blob` record whose body looks like a tree entry named `id_rsa` gives None (only trees are parsed). Each body is wrapped as `b"<oid> <type> <len>\n" + body + b"\n"`.
- `test_the_tree_entry_parser_refuses_unreadable_trees` (no git), parametrized; each raises `ValueError`: 5 junk bytes `b"abcde"`; `b"100644 x"` (no NUL); `b"10x644 x\0" + 20 bytes` (mode not octal); `b" x\0" + 20 bytes` (empty mode); `b"1006440 x\0" + 20 bytes` (mode longer than 6); `b"100644 \0" + 20 bytes` (empty name); `b"100644 x\0" + 10 bytes` (truncated id); `b"100644 x\0" + 20 bytes + b"10"` (trailing bytes); a 64-hex header over a 20-byte id; a 50-hex header id.
- `test_the_per_part_name_rule_matches_the_full_path_rule` (no git): for each of `.env`, `x/.env.local`, `a/.env.d/x.txt`, `secrets/readme.md`, `k.pem`, `a.pem/x`, `dir/id_rsa`, `ok/notes.md`, `credentials/a`, `docs/notes.md`, assert `any(wc.SECRET_NAME_RE.search(prefix) for prefix in prefixes)` equals `wc._secret_name_part(path) is not None`, where `prefixes` are the path's `/`-joined leading parts (`a`, `a/.env.d`, `a/.env.d/x.txt`), which is what `rev-list --objects` prints for a reachable path. It fails when someone edits `SECRET_NAME_RE` or the helper so they diverge.
- `test_a_tree_object_that_cannot_be_parsed_refuses_the_save_with_the_exact_reason` (propagation): `folder = make_nested(case)`; `monkeypatch.setattr(wc, "_secret_tree_entry", raise_value_error)` where `raise_value_error` raises `ValueError`; assert `scan(case, folder) == ".dev/nested could not be scanned (a tree object could not be read)"`. It runs over the store's genuine object output, so it cannot refuse for an unrelated reason (F14). Not red evidence (the helper does not exist on 94f406cbd).
- Existing tests kept: `test_a_clean_repository_after_gc_commit_graph_and_multi_pack_index_passes` (`test_archive.py:1288-1302`) proves clean packed stores still pass the parser.

## 8. Gap 4: index-only nested path that shares a blob

<!-- Source: Base (original, modified) - per-part check (Debate INV-004); nested-only registration (Variant A, Section 6 and 8; Debate X-004); handler extension (Debate INV-012); clean control (Variant C, Section gap 4) - merged per Change #13 -->
**Requirements.**

- R4.1 Every path in a nested repository's index shall be name-checked part by part with `_secret_name_part` (section 7), with reason `possible secret in <folder>: a secret-named path in its index (<part>)`.
- R4.2 A failure of the index read shall refuse as the other nested reads do (`<folder> could not be scanned (git failed)`, or `<folder> could not be scanned (its git output is too large)`).
- R4.3 The read shall run only in a registered nested folder: `("ls-files", ("-z", "--cached"))` is added to `_NESTED_READ_TAILS` (341-347), so `_check_git_save` refuses it in the worktree, in an unregistered folder and with no folder (F4).

**Functions to change.** In `scan_nested_repos`, inside the existing `try` (2649-2671), add `index = runner.run(["git", "ls-files", "-z", "--cached"], cwd=folder, binary=True)`; add `or index.returncode != 0` to the failure check (2672-2677); after the gap 3 tree check, split `index.stdout_bytes or b""` on `b"\0"`, skip empty records, and refuse on the first `part = _secret_name_part(os.fsdecode(raw))`. With `-z`, names are printed verbatim, one record per index entry, so a blob shared with another path cannot hide it. Order of the nested name checks: `rev-list`, `log`, tree entries, index, then `_scan_git_folder`.

**False-positive policy.** The index holds paths the folder already has or is about to commit; a secret-named part there is exactly what the existing path rules target (an index-only folder `secrets/` refuses, as a reachable one does today through `rev-list`). No new false-refusal class. `ls-files --cached` lists cache entries only; names kept only in the resolve-undo extension are not listed (INV-005, accepted in section 16).

**Regression tests.**

- `test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name`, parametrized over `name` in `("secrets.json", "secrets/a.txt")` (`test_archive.py`, after the gap 3 tests): `folder = make_nested(case)` (it commits `a.txt` = `hello\n`); `blob = git_in(folder, "hash-object", "-w", str(folder / "a.txt")).strip()`; `git_in(folder, "update-index", "--add", "--cacheinfo", f"100644,{blob},{name}")` (no working file, no `write-tree`, no commit). Preconditions: `raw_git(folder, "ls-files", "-z", "--cached")` lists both `a.txt` and `name`; `name.encode()` is in neither `raw_git(folder, "rev-list", "--objects", "--all", "--reflog", "--indexed-objects")` nor the `log` output of `_NESTED_PATHS_TAIL`. Assert `scan(case, folder) == f"possible secret in .dev/nested: a secret-named path in its index ({part})"` with `part` = `secrets.json` or `secrets`; then `case.run()` is not ok and `not Path(case.clone).exists()` (as at 1159-1161). Red on 94f406cbd: nothing reads index names.
- `test_an_index_name_holding_a_newline_refuses_with_a_single_line_reason`: as above with `name` = `"docs\n.env"`; assert the reason ends `in its index (.env)` and holds no `\n`. (If `update-index --cacheinfo` rejects a newline in a path on the git in use, the test is skipped with that reason; the parser unit test of section 7 still covers the helper. UNVERIFIED by run.)
- Control `test_a_clean_index_only_path_sharing_a_blob_is_not_refused`: as the first test with `name` = `"b.txt"`; assert `scan(case, folder) is None`.
- Extend `test_a_failing_scan_command_refuses_the_save` (`test_archive.py:1445-1466`): parametrize `failing` over `["cat-file", "rev-list", "ls-files"]` and change the handler's condition (1450) to `failing in argv and ("--indexed-objects" in argv or "--batch" in argv or "--cached" in argv)`; expect `.dev/nested could not be scanned (git failed)`.
- In `test_nested_scans_run_only_through_the_registered_nested_shapes` (`test_archive.py:1501-1509`), add `assert ("git", "ls-files", "-z", "--cached") in shapes`.
- `test_runner.py` edits: section 11.

## 9. Worktree side: names hidden in a local root commit

<!-- Source: Debate INV-006 - merged per Change #14 (corrects assumption A-005; --root on _LOCAL_PATHS_TAIL only) -->
Assumption A-005 of the debate ("the worktree has no blind spot like gap 4") holds for the index (staged paths come from `diff --cached --name-only -z`, 2911-2916, name-checked at 3026) but not for local commits under `log.showRoot=false` (F13).

**Requirement.** R9.1 Every path that a local root commit adds shall be name-checked as the paths of other local commits are, with the existing reason `possible secret in <path> (in the local commits)` (3128).

**Change.** Add `--root` to `_LOCAL_PATHS_TAIL` (303-306), after `-m`: `("--format=", "--name-only", "-z", "--no-renames", "-m", "--root", "--diff-filter=d", "HEAD", "--not", "--remotes")`. `_WORKTREE_READ_TAILS` refers to the constant (318), so the allowlist follows. `--root` changes the output only for a root commit; every other local commit has a parent. `_NESTED_PATHS_TAIL` is unchanged (section 7 covers the nested side).

**Regression tests** (`test_archive.py`, after the gap 1 tests):

- `test_a_secret_name_hidden_by_a_byte_identical_file_in_a_local_root_commit_is_refused`: `prep(case)`; `git_in(case.path, "checkout", "-q", "--orphan", "lonely")`; `git_in(case.path, "rm", "-r", "-q", "--cached", ".")` (unstages; deletes no file); write `a.txt` and `secrets.json`, both `b"same\n"`; `git_in(case.path, "add", "-f", "a.txt", "secrets.json")`; `git_in(case.path, "commit", "-q", "-m", "root")`; `git_in(case.path, "config", "log.showRoot", "false")`. Preconditions: `b"secrets.json"` is not in `raw_git(case.path, "rev-list", "--objects", "HEAD", "--not", "--remotes")` (the blob is named `a.txt`, which sorts first) and not in `raw_git(case.path, "log", "--format=", "--name-only", "-z", "--no-renames", "-m", "--diff-filter=d", "HEAD", "--not", "--remotes")` (the old tail under the setting). Assert `refused(case, tmp_path) == "saved copy failed: possible secret in secrets.json (in the local commits)"`. Red on 94f406cbd: no check sees `secrets.json`, and the content is clean.
- Control: the same with `b.txt` in place of `secrets.json`; assert `read_work(case)` is an `UnsharedWork`.
- `test_runner.py` edits: section 11.

## 10. Items 5 to 12

<!-- Source (per row; an HTML comment cannot sit inside a table): row 5 Base (original, modified) - controls from Variant C, Section item 5 - merged per Change #15; row 6 Base (original, modified) - Debate C-008 and INV-015 - merged per Change #10; row 7 Base (original, modified) - shortcut sentence from Variant A, Section 7 - merged per Change #15; row 8 Base (original, modified) - reason from Variant C, Section item 8 (Debate C-009) - merged per Change #16; rows 9a to 9c Variant A, Section 7 and Variant C, Section item 9 (Debate C-010, INV-018) - merged per Change #17; rows 10 and 11 Base (original, modified) - line citation corrected - merged per Change #18; row 12 Variant A wording (Debate C-011) and Variant C, Section item 12 test (Debate X-006) - merged per Change #19 -->
| Item | Decision | Detail |
|---|---|---|
| 5. Secret-named symlink in a nested `.git` | **FIX** | In `_scan_git_folder`, the link branch outside `objects/` (2715-2720) shall also refuse when `SECRET_NAME_RE.search(rel)` matches, with the existing reason `possible secret in <folder>/.git/<rel>`; links inside `objects/` keep refusing first (2713-2714). Test `test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name` (after `test_archive.py:1402`): `(folder / ".git" / "id_rsa").symlink_to("plain-target")`; assert `scan(case, folder) == "possible secret in .dev/nested/.git/id_rsa"`. Red on 94f406cbd: the link text holds no token, so the branch continues, and the top-level `first_secret` skips every path under the scanned `.git` prefix (3604). Control in the same test: replace the link by `(folder / ".git" / "plain-link").symlink_to("plain-target")` and assert `scan(...)` is None. Existing controls kept unchanged: `test_a_link_under_objects_refuses_the_save` (1372-1382) and `test_a_link_outside_objects_is_scanned_by_its_text_only` (1393-1402). |
| 6. Token across a 1 MiB read edge | **FIX in part, ACCEPT the rest** | `file_has_secret`'s regular-file loop (2414-2422) is folded into `_scan_stream(path, *, urls=...)` (section 6), so one block reader remains and both scans keep a 1024-byte tail. The `keep = 1024` line of `_scan_stream` (2454) gets the comment `# shortcut: a JWT whose segments together run past 1 KiB, or a "-----BEGIN ... PRIVATE KEY-----" header longer than 1 KiB, split across a 1 MiB block edge is missed; bound those patterns or keep a longer tail if such tokens appear.` Test `test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge` (near `test_archive.py:482`): bytes `b"x" * ((1 << 20) - 300) + b" " + b"eyJ" + b"a" * 500 + b"." + b"b" * 20 + b"." + b"c" * 20 + b" tail"`; assert `file_has_secret` and `_scan_stream` are both True. Red on 94f406cbd for `file_has_secret`: the kept 256 bytes lose `eyJ`. ACCEPT the residual, one line: the JWT shape (2332) and the private-key header (2331) are unbounded, so no finite tail finds every split match; every bounded shape, the 548-byte URL pattern included (F16), fits in 1024 bytes. |
| 7. Crafted loose object repeating a packed id | **ACCEPT** | The save guards against accidental secrets; a loose file holding other bytes under a packed object's id must be built on purpose by someone who could publish the secret directly, and no allowed git command reads a loose object by its file path. Recorded in code: append to the `shortcut:` text of `_unread_git_data` (2605-2608) the sentence `A loose file named by the id of an object cat-file listed is taken as that object without decoding it, so a hand-made file holding other bytes under that id is not scanned as git data (item 7 of issue 1168, accepted: it must be made on purpose).` No test (comment only). |
| 8. Quoted non-ASCII staged binary path | **ACCEPT** | It fails closed with the path named (`_staged_binary_hit`, 3009): `_new_blob_ids` gives no entry for a quoted `diff --git` header (2973-2997), so the save is refused and nothing unscanned is published. A fix needs a C-quote parser for the header (variant A's `_c_unquote`, which needs no new git call); it is recorded as a follow-up candidate (section 21), not part of this security change. Section 5 extends the same fail-closed refusal to unstaged changes of such files (R5.3). |
| 9a. Object-list comparison after the bundle untested | **FIX (test only)** | `test_an_object_list_that_changes_after_the_bundle_is_refused`: `prep(case)`; `local_commit(case)`; install `case.runner.replies["git"] = handler`, where `handler(argv, cwd)` counts calls whose `argv` is exactly `["git", "rev-list", "--objects", "HEAD", "--not", "--remotes"]` and, on the second (the re-read at 3149; the first is 3124), records that it fired and returns `wc.Result(0, "", "", stdout_bytes=raw_git(case.path, "rev-list", "--objects", "HEAD", "--not", "--remotes") + b"f" * 40 + b"\n")`; every other call returns None (runs for real). Assert `refused(case, tmp_path) == "saved copy failed: a commit landed while the save was running"`, that the handler fired exactly once and that the count is 2. It passes today; recorded mutation proof: it fails when `or sorted(_local_objects(runner, worktree)) != ids` (3149) is removed (the edit is not committed). |
| 9b. Final HEAD comparison untested | **FIX (test only)** | `test_a_head_that_moves_after_every_check_is_refused`: `prep(case)`; an unstaged edit of `tracked.txt` only (no local commit, so the bundle step returns at 3122-3123 without reading `HEAD`); a handler that counts calls whose `argv` is exactly `["git", "rev-parse", "HEAD"]` and, on the second (the read at 3182; the first is 3177), records that it fired and returns `wc.Result(0, "", "", stdout_bytes=b"f" * 40 + b"\n")`. Assert the reason `saved copy failed: the worktree changed while it was being checked`, that the handler fired exactly once and that the count is 2. If the facts read of `HEAD` (1398) ever goes through `case.runner`, the count and the fired assertion fail loudly instead of hitting the wrong call (INV-018). Mutation proof: it fails when `or _read_head(runner, worktree) != tip` (3182) is removed. |
| 9c. Prune spy reads keyword arguments only | **FIX (test only)** | In `tests/worktree_cleanup/test_verbs.py`, add a helper `_reason_of(fn, *args, **kwargs)` that returns `inspect.signature(fn).bind(*args, **kwargs)` after `apply_defaults()`, then `.arguments["reason"]`; the spy in `test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree` (1154-1156) appends `_reason_of(real, *args, **kwargs)`; the assertions at 1159-1165 (`seen == [None]`, the real removal, no fetch, no restore) stay. Control test `test_the_prune_spy_reads_a_positional_reason`: an inert callable with `remove_worktree`'s signature (`runner, inp, pr, evidence_dir, evidence_repo, proc_root="/proc", log=None, reason=None`) that removes nothing; assert `_reason_of(inert, 1, 2, 3, "e", "r", "/proc", None, "x") == "x"` and that the old extraction `{}.get("reason")` for the same positional call gives None. Mutation proof: passing `"x"` for `reason` at 4657 makes the prune test fail (not committed). |
| 10. No paths file for a commits-only save | **ACCEPT** | By design an empty list gets no file, like an empty patch (3246-3253), and the only reader, `_read_saved_edits` (3840), reads a missing file as empty through `archive_parts` (2794-2803) and compares it with the recorded empty tuple; existing coverage is `test_an_empty_patch_is_recorded_as_none_with_no_file_and_no_check` (`test_archive.py:1791-1821`). |
| 11. `.superclaude/.gitignore` not ignored | **ACCEPT** | Only an ignored `.superclaude/.gitignore` is treated as generated (1277-1279); an untracked or tracked copy is real state git does not ignore, so counting it as saved state or a change (1280-1295) is the conservative outcome: it costs one small saved file and never lets a removal lose an edit. |
| 12. Docs wording | **FIX (docs, with one test)** | Sentence S = "`archive` stops only for rules 1 to 5, plus a process inside under `--as`; idle floor and pinning never block a save." Line 654 (`docs/user-guide/commands.md`, the `--as <label>` row): insert S right after "`retire --as` keeps the idle floor and the pinning keeps." Line 657 (the eight-rules paragraph): append S right after "For `retire --as` the other rules apply as written.", which stays the tail of the shared block. Evidence: F9 (4826, 4830-4848). Test `test_guide_distinguishes_archive_save_from_retire_idle_and_pinning` in `tests/commands/test_worktrees_command.py`: read the guide's `/sc:worktrees` section as `test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces` does (164-168); assert `section.count(S) == 2` and `RULES_UNDER_AS in section`. Red on 94f406cbd (S is absent). The command file is not changed. |

## 11. Git read shapes and the allowlist

<!-- Source: Base (original, modified) - "no new git read shape" and the generic-list pin withdrawn; registration and exact edit list from Variant A, Section 8; worktree-list exclusions from Variant C, Section "Command boundaries"; --root rows per Debate INV-006 - merged per Change #20 -->
**New git read shape: one. Changed shape: one.**

| Read | Where | Allowlist change |
|---|---|---|
| `git ls-files -z --cached` (new) | each registered nested folder (gap 4) | Add `("ls-files", ("-z", "--cached"))` to `_NESTED_READ_TAILS` (341-347). Without the entry the read is accepted in any folder by the generic `_GIT_READ_SHAPES["ls-files"]` (272-278); with it, `_check_git_save` refuses it outside a registered nested folder (541-546) before the generic table is read (488-495). |
| `git log` with `_LOCAL_PATHS_TAIL` (changed) | the worktree (section 9) | `--root` added after `-m` in `_LOCAL_PATHS_TAIL` (303-306); `_WORKTREE_READ_TAILS` follows through the constant (318). |

No other read is added. Gap 1, gap 2, item 5 and item 6 add no git call. Gap 3 reuses the `cat-file --batch-all-objects --batch` output already read (entry at 344). Section 5 reads HEAD blobs through the existing worktree shape `cat-file --batch` with ids on standard input (`_CAT_FILE_TAIL`, 324; ids checked by `_check_object_ids`). `_GIT_READ_SHAPES` is unchanged.

**Test-list edits in `tests/worktree_cleanup/test_runner.py`:**

- `NESTED_READS` (600-613): append `["ls-files", "-z", "--cached"]`. `test_nested_read_shapes_only_for_a_registered_nested_folder` (729-745) then checks it is accepted in the registered nested folder and refused in the worktree, in an unregistered folder, with no folder, and with an added force flag (the existing refusal case; no instruction here uses that flag).
- The refused list of `test_a_new_shape_with_an_added_flag_or_another_ref_is_refused` (649-695): add `["ls-files", "-z", "--cached"],  # nested only` right after the `cat-file` entry at 694.
- `WORKTREE_READS` (566-589): in the `log` entry (576-587), insert `"--root"` after `"-m"`.
- The bad-flag `log` entry of the refused list (663-675, the registered tail plus `-p`): insert `"--root"` after `"-m"`, so it stays "the registered tail plus one added flag".
- Do not add the `ls-files` tail to `WORKTREE_READS`, `WORKTREE_WITH_INPUT` or the generic accepted list at 518; the generic form at 518 (`-z --others --ignored --exclude-standard`) is a different tail and is unaffected.

**Test edits in `tests/worktree_cleanup/test_archive.py`:** `test_a_failing_scan_command_refuses_the_save` (1445-1466, parameter and handler condition) and `test_nested_scans_run_only_through_the_registered_nested_shapes` (1501-1509, the `ls-files` assertion), as in section 8.

## 12. Test policy

<!-- Source: Variant C, Section "Command boundaries and test surfaces" and gap sections - merged per Change #21 (Debate C-012, A-007) -->
- **Red, control, negative.** Every new refusal rule has a red test that fails on 94f406cbd for the reason the gap names, a clean control that saves, and, where the rule has an exemption or a boundary, a negative control that still refuses.
- **Self-proving fixtures.** Every red test asserts its own precondition in the test (the hidden name is absent from the old listings; the payload sits on the intended patch line or header tail; numstat reports the file as binary). A fixture whose git behaviour differs from the assumption then fails loudly instead of passing (A-007).
- **Payload-present controls.** A control that expects a save asserts that its payload really is in the patch or the store, so fixture drift cannot make it vacuous.
- **Worktree-side refusals** (gap 1, section 5, gap 2, section 9) are tested at phase one with `refused(case, tmp_path, secret)`, which asserts the reason, that the secret is absent from it, and that the worktree snapshot is unchanged; each test also asserts `not Path(case.clone).exists()`.
- **Nested refusals** (gaps 3 and 4, item 5 where it runs the archive) assert the exact `scan(...)` reason and then that `case.run()` is not ok and the evidence clone does not exist, and, where the fixture holds secret-shaped content, that it is absent from `case.notes` and captured output, as at `test_archive.py:1153-1162`.
- **Exact reasons.** Every refusal assertion compares the whole reason string; a generic failure (a missing helper, an unrelated refusal) is never red evidence.
- **Fixtures.** Plumbing (`hash-object -w`, `update-index --cacheinfo`, `write-tree`, `commit-tree`, `repack`) runs only inside the tests' temporary repositories through `git_in`; no fixture uses a force flag on the project or deletes project files.
- **Red-run evidence.** Before each fix commit, its red tests are run against the parent commit and observed failing; the test names and failing assertions are recorded in the pull request body. Test-only protections (item 9) are proven by a local mutation of the guarded line, run, then restored before the commit.

## 13. Implementation order and commit slicing

<!-- Source: Base (original, modified) - order kept, item 6 commit relabelled fix (Debate S-003), commits added for the binary-section scan and --root, effort shape replaced - merged per Change #22 -->
Each commit passes `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check` and `uv run ruff format --check src/ tests/` on its own. Each fix commit holds its tests; before committing, its red tests are observed failing with the fix reverted, and that evidence goes into the pull request body (section 12).

1. `refactor: extract _batch_objects from _git_object_hit` (no behaviour change, no new test).
2. `fix: name-check every tree entry of a nested store (gap 3)`: `_secret_name_part`, `_secret_tree_entry`, its call, and every section 7 test.
3. `fix: name-check the nested index (gap 4)`: the `ls-files` call and its `_NESTED_READ_TAILS` entry, every section 8 test, the `test_runner.py` and `test_archive.py` list edits for `ls-files` (section 11).
4. `refactor: walk patch hunks with _hunk_lines` (`_added_text` rewritten on it; no behaviour change).
5. `fix: scan context lines, removed lines and hunk-header tails for URL passwords (gap 1)`: `_DOC_HOST_EXEMPTION`, `_URL_CONTEXT_BYTES_RE`, `_URL_CUT_TAIL_RE`, `_HUNK_TAIL_CUT`, `_context_has_url_password`, the `_scan_tracked` check, the comment at 2433, and every section 4 test (probe table and INV-007 guards included).
6. `refactor: read both ids of a patch's index lines (_index_blob_ids)` (no behaviour change).
7. `fix: scan the HEAD version of changed binary files (gap 1, binary sections)`: `_old_binary_hit`, its call, the section 5 tests, and the edit of the deletion test's no-read assertion.
8. `fix: one block reader with a 1024-byte tail for file_has_secret (item 6)`: the `urls` keywords, the fold, the `shortcut:` comment, the item 6 test. (It lengthens `file_has_secret`'s tail from 256 to 1024 bytes, so it changes behaviour and is a `fix`, not a behaviour-preserving extraction.)
9. `fix: scan unstaged binary changes for URL passwords (gap 2)`: the `_scan_tracked` call, the `first_secret` `shortcut:` comment, the section 6 tests.
10. `fix: list the files of a local root commit (--root)`: `_LOCAL_PATHS_TAIL`, the `test_runner.py` edits for `--root`, the section 9 tests.
11. `fix: refuse a secret-named link in a nested .git (item 5)`, with the item 7 sentence in `_unread_git_data`'s `shortcut:` text.
12. `test: cover the object-list and final HEAD checks and bind the prune spy (item 9)`.
13. `docs: archive stops only for rules 1 to 5 (item 12)`, with the guide test.

Gaps come first (commits 1 to 10) as the issue's pick-up note asks. Items 6 (residual), 7, 8, 10 and 11 are closed with the one-line reasons of section 10, which also go into the pull request body and the issue's closing comment.

**Effort shape** (estimates, not measured): new functions `_batch_objects`, `_hunk_lines`, `_secret_name_part`, `_secret_tree_entry`, `_context_has_url_password`, `_index_blob_ids`, `_old_binary_hit`; new keywords `urls=` on `file_has_secret` and `_scan_stream`; new constants `_DOC_HOST_EXEMPTION`, `_URL_CONTEXT_BYTES_RE`, `_URL_CUT_TAIL_RE`, `_HUNK_TAIL_CUT`; about 25 to 30 new tests (red plus controls) and 6 edited ones.

## 14. Risks

<!-- Source: Base (original, modified) - rows kept where true; rows added from Variant A, Section 10, Variant C, Section "Delivery order, risks and acceptance" and Debate INV-001, INV-003, INV-006, INV-008, INV-019 - merged per Change #23 -->
| Risk | Effect | Mitigation |
|---|---|---|
| False refusal: gap 1 on a real-host example URL within the context window of an uncommitted edit (F7: `github.com` lines) | Archive refused; the worktree is kept | Documentation hosts exempt; measured cost 0.13% of lines, 3 lines outside `.dev/` (section 4); the reason names the patch; committing and pushing the edit clears it. Accepted cost. |
| False refusal: removing a real-host password line from a pushed file (gap 1, removed line) | The unpushed cleanup cannot be archived | Same remedy (push it). The removed text is already on the remote (F1) and the patch would republish it, so refusing is still correct for the evidence repo. |
| False refusal: a header tail cut inside URL userinfo (R1.2) whatever its host | Archive refused | Needs a letter-initial line with a URL whose userinfo runs past the cut length within reach of an edit; rare. Fail closed is chosen because a cut tail can publish part of a password with no `@`. |
| `_HUNK_TAIL_CUT` differs on another git | A cut password tail is not refused | `test_git_cuts_a_hunk_header_tail_at_the_known_length` fails first; the `shortcut:` comment names the upgrade. No claim of complete closure for cut tails. |
| False refusal: a HEAD binary on a remote that holds a real-host password, changed or deleted (section 5) | Archive refused | Measured during the debate: no tracked binary in this repo holds a token or URL-password shape. |
| HEAD-blob read over the cap (section 5) | A large, highly compressible HEAD binary refuses with "git cat-file gave more output than a save may hold" | Fails closed; same cap as every other read. |
| Quoted (non-ASCII) binary path changed in the working tree (section 5, R5.3) | Now refused, not only when staged | Extends item 8's accepted fail-closed refusal; `_c_unquote` is the follow-up that removes both (section 21). |
| False refusal: binary file embedding a password URL (gap 2) | Archive refused | The same rule already applies to staged binaries and nested `.git` files; rare. |
| False refusal: a nested repository that rewrote away a committed secret-named file (gap 3) | Archive refused until its dangling objects are pruned | Intended: those objects are copied into the evidence repo; the reason names the entry part. |
| False refusal: a local orphan root commit with a secret-named path under `log.showRoot=false` (section 9) | Archive refused | Intended: the bundle would carry that path. |
| A user's `diff.context` or `diff.interHunkContext` widens the window (INV-008) | More context lines, so more possible gap 1 refusals | Only false refusals, never a leak; accepted (section 16). |
| Wider scan by accident | Adding URLs to `first_secret` would refuse ordinary notes (F3) | R2.2; `file_has_secret` defaults to `urls=False`; only the unstaged-binary call passes `urls=True`; unit test of section 6. |
| The exemption leaks into the strict pattern | Documentation-host passwords pass every scanner | R1.7: a separate compiled pattern; INV-007 guard tests (section 4) and the probe test's strict-pattern assertion. |
| Regex cost on long input | Slow scans | Every quantifier is bounded; three crafted inputs of 10 KB to 200 KB were run during the debate with no slowdown. That was not a full worst-case analysis (UNVERIFIED). |
| Hostile or damaged tree object | Archive refused with R3.2 | Fail closed by design; git-written trees always parse. |
| Extraction changes behaviour (`_batch_objects`, `_hunk_lines`, `_index_blob_ids`) | Silent regression in an existing scan | Each extraction is its own commit with every existing test unchanged and green, including the unreadable-list test (`test_archive.py:1479-1498`) and the `_added_text` test (1852-1865). |
| Larger nested output (index listing, tree walk) | `its git output is too large` on very big nested repositories | Same cap (`SAVE_MAX_BYTES`, 155) and reason as the existing nested reads; tree parsing is linear in bytes already read. |
| A nested repository's own config makes `ls-files --cached` run a helper (A-004, INV-019) | Code from an untrusted nested repository runs | Same exposure as the existing `rev-list --indexed-objects`, which already reads that index; UNVERIFIED whether git runs any helper on a plain index read (section 20). |
| `--remotes` trusts every remote-tracking ref (A-006) | Text on another remote's stale ref counts as shared for the bundle | Pre-existing assumption of issue 881, not widened here; gap 1 refuses URL text whether or not it is shared, so it does not depend on it; follow-up candidate (section 21). |
| Reason leaks matched text | A secret printed in a log | Every new reason names a patch, a path, a tree-entry part or an index part; each red test passes the secret to `refused(...)` or asserts it absent from notes and output. |
| A fixture depends on git ordering or format (gaps 3 and 4, section 9, header tails) | A test passes on current code and proves nothing | Precondition asserts in every red test (section 12). |

## 15. Invariant-probe outcomes

<!-- Source: Debate INV-001 to INV-023 (invariant probe, 23 findings; round 3 stances) - merged per Change #24 -->
| ID | Finding (short) | Outcome | Where |
|---|---|---|---|
| INV-001 | Hunk-header tails carry old-file text no scan reads | ADOPTED: tails scanned under the context rule; cut-tail rule at the measured length | Sections 4, 14 |
| INV-002 | Untracked and ignored `.dev` and `.superclaude` saved files get no URL check | ACCEPTED residual: it would refuse 3 of 27 measured worktrees (F3); `shortcut:` comment on `first_secret`; follow-up candidate | Sections 6, 16, 21 |
| INV-003 | HEAD side of binary sections republished with no URL check | ADOPTED: old blobs read through `cat-file --batch` and scanned under the context rule | Section 5 |
| INV-004 | Full index paths hide `secrets/a.txt` and newline names | ADOPTED: one per-part helper for tree entries and index paths; reason names the part | Sections 7, 8 |
| INV-005 | `ls-files --cached` omits resolve-undo names | ACCEPTED residual: the blobs still get the token and URL scan, and gap 3 sees the name while the conflict's trees exist | Section 16 |
| INV-006 | `log.showRoot=false` hides root-commit files in the worktree bundle | ADOPTED: `--root` on `_LOCAL_PATHS_TAIL` only; A-005 corrected | Section 9 |
| INV-007 | Exemption appended to the shared URL constant would weaken four scanners | ADOPTED: separate compiled pattern; guard tests | Section 4 |
| INV-008 | The context window is not pinned to 3 lines | ACCEPTED residual: a wider window adds false refusals only; pinning `-U3` would change the saved patch shape | Sections 4, 14, 16 |
| INV-009 | Hunk iterator state across sections and binary blocks | ADDRESSED: marker-driven state; base85 lines never start with `@@`, ` `, `+` or `-`; pinned by `test_archive.py:1852-1865` | Section 4 |
| INV-010 | Scanned binary bytes differ from saved patch bytes | ADDRESSED: the re-read at 3180-3184 refuses a changed patch; an A-to-B-to-A swap during the save is outside the accidental-secret threat model | Section 16 (other limits) |
| INV-011 | Nested files change between checks and copy | ADDRESSED: digests first (3596-3599), compared in the copy; `GIT_OPTIONAL_LOCKS=0` keeps reads from writing the index | No change |
| INV-012 | `ls-files` failure handling and a non-vacuous failure test | ADOPTED: read inside the `try` and the return-code check; the failure handler's condition is extended | Section 8 |
| INV-013 | Synthetic batch replies cannot hold accepting tree cases | ADOPTED: parser cases as no-git unit tests; one real-git dangling fixture; one exact-reason propagation test | Section 7 |
| INV-014 | Tree id width and entry bounds | ADDRESSED: width from the header id (`{40: 20, 64: 32}`), `nul + 1 + width > stop` unreadable, trailing bytes fail | Section 7 |
| INV-015 | A 1024-byte tail and the unbounded shapes | ACCEPTED residual: the `shortcut:` comment names the JWT and the private-key header | Sections 10, 16 |
| INV-016 | Dangling trees that live only in a pack | ADDRESSED: `cat-file --batch-all-objects` lists packed objects; a `commit-packed` variant of the dangling fixture is added (its behaviour is UNVERIFIED by run) | Sections 7, 20 |
| INV-017 | Early-return order and URL coverage of nested scans unchanged | ADDRESSED: `_scan_stream` keeps `urls=True` by default for `_scan_git_folder`; `_git_object_hit`'s triple unchanged | Sections 6, 7 |
| INV-018 | Item 9b could intercept the wrong `rev-parse HEAD` | ADDRESSED: each item 9 test asserts the call count, that its reply fired once, and the exact reason | Section 10 |
| INV-019 | One more read inside an untrusted nested repository | ADDRESSED as the same exposure as `rev-list --indexed-objects`; helper execution UNVERIFIED | Sections 14, 20 |
| INV-020 | Patch text echoed elsewhere | ADDRESSED: the save writes only the files of F15; reasons carry names only | Section 2 |
| INV-021 | The per-part check is never looser than the full-path check | ADDRESSED: parity unit test | Section 7 |
| INV-022 | Empty and single-element inputs | ADDRESSED: empty object list, empty tree body (unit case), empty index output, empty patch all handled | Sections 7, 8 |
| INV-023 | Gap 2 call on a symlink or a vanished file | ADDRESSED: `file_has_secret` keeps its link branch; `OSError` refuses as today | Section 6 |

## 16. Accepted residuals

<!-- Source: Debate INV-002, INV-005, INV-008, INV-015 and items 6, 7, 8, A-004, A-006 (residuals recorded in debate round 3) - merged per Change #25 -->
Each is accepted with the one-line reason given; none is claimed safe.

- **Saved `.dev` and `.superclaude` files get no URL-password check (INV-002).** Adding it would block `archive` and `retire` for 3 of 27 measured worktrees whose notes discuss this scanner; a real password pasted into a note is copied to the evidence repo. Recorded in a `shortcut:` comment on `first_secret`.
- **Resolve-undo names (INV-005).** `ls-files --cached` lists cache entries only; the blobs are still content-scanned and gap 3 sees the name while the conflict's trees exist, so the name hides only in a rare pruned state (UNVERIFIED by run).
- **Configurable context width (INV-008).** A user's diff settings can widen the refused window; widening adds false refusals, never a missed scan.
- **Unbounded split matches (INV-015, item 6).** A 1024-byte tail cannot find every split JWT or private-key header; bounded shapes all fit; recorded in the `shortcut:` comment.
- **Documentation-host policy.** A password on a documentation host is saved when it sits on a context line, a removed line, a header tail or the HEAD side of a binary; it is a false-refusal trade, not proof the password is fake, and the second-`@` controls stay.
- **Cut header tails.** Closed only for git's measured cut length; a git that cuts elsewhere is caught by the measuring test, not by the save.
- **Item 7.** A hand-made loose file under a listed id is not decoded; it must be made on purpose.
- **Item 8.** A quoted non-ASCII binary path refuses (fails closed) in both patches.
- **Other limits kept.** Hostile object-store tricks stay outside accidental-secret protection; a byte swap of a working file and back during the save (INV-010) is outside the threat model; whether a hostile nested config can run a helper on an index read is UNVERIFIED (A-004); `--remotes` freshness is a pre-existing assumption (A-006).

## 17. Traceability: the issue's Done-when to tests

<!-- Source: Variant C, Section "Traceability" (debate round 2) - merged per Change #27 -->
| Done-when criterion (issue 1168, seed brief) | Test or decision | Status before the change |
|---|---|---|
| Gap 1: fix plus failing-first test | `test_a_url_password_on_a_context_or_removed_line_is_refused` (4 cases); `test_a_url_password_in_a_hunk_header_tail_is_refused`; `test_a_hunk_header_tail_cut_inside_a_url_password_is_refused`; `test_a_url_password_in_the_head_version_of_a_changed_binary_is_refused`; controls and probe table | Red on 94f406cbd |
| Gap 2: fix plus failing-first test | `test_a_url_password_in_an_unstaged_binary_change_is_refused` (working cases red; staged-restored guard); clean control; link-text unit test | Red on 94f406cbd |
| Gap 3: fix plus failing-first test | `test_a_secret_named_path_only_in_a_dangling_object_refuses_the_save_by_name` (commit, tree, commit-packed); parser unit tests; parity test; propagation test | Red on 94f406cbd |
| Gap 4: fix plus failing-first test | `test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name` (two names); newline test; clean control; failing-command and shape tests | Red on 94f406cbd |
| Worktree root-commit hole (debate addition) | `test_a_secret_name_hidden_by_a_byte_identical_file_in_a_local_root_commit_is_refused`; control | Red on 94f406cbd (fixture path UNVERIFIED by run) |
| Refusals name a path or patch only | Every red test passes the secret to `refused(...)` or asserts it absent; nested reasons name the part | Asserted in each test |
| Item 5 | `test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name` with its control | Red on 94f406cbd |
| Item 6 | `test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge`; residual accepted | Red on 94f406cbd (partial fix; no test proves completeness) |
| Item 7 | ACCEPT; `shortcut:` sentence | No test (acceptance) |
| Item 8 | ACCEPT (fails closed); follow-up candidate | No new test (acceptance) |
| Item 9 | 9a and 9b reply-interception tests; 9c bound spy plus control | Pass on 94f406cbd; mutation proofs recorded |
| Item 10 | ACCEPT; existing `test_archive.py:1791-1821` | No new test (acceptance) |
| Item 11 | ACCEPT | No new test (acceptance) |
| Item 12 | `test_guide_distinguishes_archive_save_from_retire_idle_and_pinning` | Red on 94f406cbd |
| False-positive policy stated (gap 1 context and removed lines; gap 3 entry names) | Sections 4, 5 and 7 | Decision |
| Every new git read shape listed | Section 11 | Decision |
| Gates | `uv run pytest tests/worktree_cleanup tests/commands`; `uv run ruff check`; `uv run ruff format --check src/ tests/` | To run; record any skipped tests and their reasons |

## 18. Regression risk: existing tests to update or protect

<!-- Source: Variant C, Section "Regression risk" (debate round 2), extended with the edits of Changes #8, #13, #17, #20 - merged per Change #28 -->
| Existing test (file:lines) | Action |
|---|---|
| `test_archive.py:482-491` `test_the_secret_check_finds_a_token_split_across_read_blocks`; 494-505 `test_other_token_shapes_are_found`; 534-546 `test_ordinary_file_names_and_text_do_not_trip_the_check` | Protect, unchanged: `file_has_secret` stays token-only by default. |
| `test_archive.py:1010-1024` `test_a_link_is_scanned_by_its_text_and_a_folder_is_skipped_without_raising`; 1512-1514 folder `first_secret` | Protect, unchanged: no-follow, dangling link and folder-by-name behaviour. |
| `test_archive.py:1153-1162` remote URL in nested config; 1393-1402 link outside `objects` (text and URL) | Protect, unchanged: `_scan_stream` keeps URLs by default; the link branch keeps its URL check (INV-017). |
| `test_archive.py:1240-1252`, 1255-1265 historical-name reasons | Protect, unchanged: exact reasons still win (R3.3). |
| `test_archive.py:1288-1302` clean packed stores | Protect, unchanged: the parser accepts git-written trees. |
| `test_archive.py:1372-1382` link under `objects` | Protect, unchanged (item 5). |
| `test_archive.py:1445-1466` `test_a_failing_scan_command_refuses_the_save` | **Update**: add the `ls-files` parameter and extend the handler condition (1450). |
| `test_archive.py:1469-1476` output over the cap; 1479-1498 unreadable object list | Protect, unchanged (`_batch_objects` extraction). |
| `test_archive.py:1501-1509` `test_nested_scans_run_only_through_the_registered_nested_shapes` | **Update**: assert the `ls-files` call. |
| `test_archive.py:1517-1529` `_scan_stream` split, URL, clean and pipe | Protect, unchanged. |
| `test_archive.py:1841-1849` token on a context line saves | Protect, unchanged (R1.5). |
| `test_archive.py:1852-1865` `++` line and `_added_text` | Protect, unchanged (`_hunk_lines` extraction). |
| `test_archive.py:1868-1876` token-shaped file name in a header | Protect, unchanged (file headers are not scanned; R1.8). |
| `test_archive.py:1910-1920` `test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only` | **Update** the no-read assertion only: replace `assert read == []` (1920) with `assert read == [["git", "cat-file", "--batch"]]` (one batch read of the HEAD blob shared by `tokenbin.dat` and `tokenbin2.dat`; the staged deletion's all-zero new id is still never read), and update its comment to say so; keep the acceptance assertions (1917-1918). Rename the test to `test_deleted_binary_files_are_name_checked_and_their_head_blobs_scanned_for_urls_only`. |
| `test_archive.py:1923-1935` token in a changed binary | Protect, unchanged (new-side tokens still refuse). |
| `test_archive.py:1997-2020` URL password in an added line, staged edit and local commit | Protect, unchanged: `example.invalid` on added lines still refuses (R1.4, R1.7). |
| `test_runner.py:566-589` `WORKTREE_READS` | **Update**: `"--root"` after `"-m"` in the `log` entry (576-587). |
| `test_runner.py:600-613` `NESTED_READS` | **Update**: append `["ls-files", "-z", "--cached"]`. |
| `test_runner.py:649-695` refused list | **Update**: `"--root"` in the `-p` entry (663-675); add the nested-only `ls-files` entry after 694. |
| `test_runner.py:729-745` registered-folder test | Protect: now also covers `ls-files` through `NESTED_READS`. |
| `test_runner.py:518` generic `ls-files` form | Protect, unchanged. |
| `test_verbs.py:1146-1165` prune spy | **Update**: bound extraction through `_reason_of`; keep every assertion. |
| `tests/commands/test_worktrees_command.py:164-168` shared block | Protect, unchanged (S goes after the block's tail). |

## 19. Acceptance criteria

<!-- Source: Base (original, modified) - criteria 4 and 5 corrected (Debate X-004, W14 fix); evidence wording from Variant C, Section "Done means" - merged per Change #29 -->
1. Gaps 1 to 4, the binary-section scan (section 5) and the root-commit hole (section 9) are fixed. Each has a red test that fails on 94f406cbd and passes after its commit, with its clean control passing throughout; the test names and failing assertions on the old code are recorded in the pull request body.
2. Every refusal added by this change names a patch, a path, a tree-entry part or an index part only; each refusing test asserts the secret text is absent from the reason (and, for nested refusals, from notes and output).
3. Items 5, 6 (in part), 9 and 12 are fixed, each with a test that fails without it (item 9's tests fail when the line they guard is removed, shown by mutation). Items 6 (residual), 7, 8, 10 and 11 are closed with the one-line reasons in section 10.
4. Existing tests keep their expected outcomes except the edits listed in section 18 (the deletion test's no-read assertion, the runner shape lists, the failing-command and nested-shape tests, the prune spy's extraction).
5. `_NESTED_READ_TAILS` gains exactly `("ls-files", ("-z", "--cached"))` and `_LOCAL_PATHS_TAIL` gains exactly `--root`; `_GIT_READ_SHAPES` and every other tail are unchanged; `_URL_CREDENTIAL_PATTERN` is unchanged.
6. No `--force`, no `git branch -D`, no new file deletion; nothing outside the save step of `scripts/worktree_cleanup.py`, `tests/worktree_cleanup/`, one test in `tests/commands/test_worktrees_command.py`, and `docs/user-guide/commands.md` lines 654 and 657 changes.
7. `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check` and `uv run ruff format --check src/ tests/` pass, with any skipped test and its reason reported.

## 20. UNVERIFIED

<!-- Source: Base (original, modified) - closing UNVERIFIED sentence replaced by the full list from the invariant probe and debate round 3 - merged per Change #30 -->
Not read in code or not run here; each is either checked at run time by a precondition assert or is only a caveat.

- The length at which git cuts a hunk-header tail (expected 80 from xdiff's buffer); measured by `test_git_cuts_a_hunk_header_tail_at_the_known_length` and set into `_HUNK_TAIL_CUT` when the change is made.
- That git writes both directions of a binary change with `--binary` (a deleted binary's reverse `literal` holds the whole HEAD blob); section 5 reads the HEAD blob by id, so it does not rely on the patch bytes.
- `log.showRoot` defaulting to true, and that `log.showRoot=false` hides root-commit files; and whether the orphan-root fixture runs through `read_work` (phase one) and through `archive` as described.
- Whether git runs any helper (fsmonitor, hooks, filters) for `ls-files --cached` or other reads under a hostile nested config (A-004, INV-019).
- That `cat-file --batch-all-objects` lists unreachable trees kept only in a pack (the `commit-packed` fixture checks it).
- The RFC numbers for the reserved documentation names (RFC 2606, RFC 6761), from memory; the host list in R1.6 is spelled out literally and does not depend on them.
- How `diff.context` and `diff.interHunkContext` settings change the window through the inherited config.
- Whether `update-index --add --cacheinfo` accepts a path holding a newline (the newline index test skips if not), and whether `rev-list --indexed-objects` names a cache-tree path after `update-index --add` (preconditions check it).
- The dangling-commit, dangling-tree and index-only fixtures on the CI git version (precondition asserts check each).
- Regex worst-case time on adversarial input (only three crafted long inputs were tried).

## 21. Open follow-up candidates (not part of this change)

<!-- Source: Base (original, modified) - B's "tokens on context lines" bullet moved into R1.5; candidates added from Variant A, Section 10 and Section 7 item 8, and Debate S-004, C-009, INV-002 - merged per Change #26; placed last per the merge brief -->
Candidates only, for the owner to decide; this work files no issue.

- **URL check on saved `.dev` and `.superclaude` files.** Choose between refusing, warning and a per-note allow marker (INV-002, section 16).
- **`_c_unquote` for quoted `diff --git` headers.** Variant A's design: unquote git's C-style quoting (`\a \b \t \n \v \f \r \" \\` and three-digit octal), accept only when both names give the same `<p>`, else fail closed; no new git call. Removes item 8's refusal in both patches.
- **`--remotes` freshness.** `fetch --prune origin` (3156) refreshes only `origin`; refs of other remotes can make unpushed text look shared to the bundle step (A-006).
- **Drop the now-redundant nested name reads.** After gaps 3 and 4, the tree-entry check plus the index check name-check every path that `rev-list --objects --all --reflog --indexed-objects` and `log --all --reflog --name-only` do (F6). Because R3.1 reuses their reason text, both calls and their two `_NESTED_READ_TAILS` entries could later be removed, with the shape lists in `test_runner.py` (600-613), the shape assertion at `test_archive.py:1501-1509` and the `rev-list` case of 1445-1466 changing.
- **Unused allowlist entry.** `("diff", ("--raw", "-z", "--no-renames", "--full-index", "--cached", "HEAD"))` (315, listed in `test_runner.py` at 573) is called nowhere in the script; removing it shrinks the allowlist.
