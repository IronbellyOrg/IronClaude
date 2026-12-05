---
title: "Component design spec: secret-leak scans of the worktree archive save (issue 1168)"
type: component
format: spec
issue: 1168
status: design for approval; nothing is implemented
source: .dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md
generated: 2026-12-04
---

# Component design spec: secret-leak scans of the worktree archive save (issue 1168)

Grounding: index_state: fresh (checked_at 2026-12-04T11:02:38Z, projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-1168`); codegraph tools used: `codegraph_status`, `codegraph_callers` (`file_has_secret`, `_scan_stream`, `_git_object_hit`, `_new_blob_ids`, `_added_text`, `first_secret`, `scan_nested_repos`), `codegraph_search` (four new names), `codegraph_impact` (`_git_object_hit`, `file_has_secret`, `_scan_stream`). Caller rows were confirmed with Grep at the call sites listed in section 3; every cited line was read in `scripts/worktree_cleanup.py` at HEAD 94f406cbd. Tokens: none (no `graph:*` degradation).

How to read this document: the **normative requirements** (the "shall" sentences R1.1 to R9.1, exact regexes, probe table, test names and reason strings) live in `merged-requirements.md` and are not copied here, so each fact is authored once. This document adds the **component design**: what each piece is, its interface and contract, how the pieces connect, why the shape was chosen, what a change reaches, and how it is built and tested. Section numbers written `R-section N` refer to `merged-requirements.md`.

## 1. Scope and design principles

**Scope.** One module (`scripts/worktree_cleanup.py`), its tests (`tests/worktree_cleanup/`, one test in `tests/commands/`), and two lines of `docs/user-guide/commands.md`. The design changes the *scan components* of the save step of `/sc:worktrees archive` and `retire --as`: what each scanner reads, what it matches, and which refusal it raises. It adds no command, no option, no file kind, no deletion, and one git read shape.

**Principles** (each one decided a design choice below):

| # | Principle | Consequence in the design |
|---|---|---|
| P1 | A scan reads **the bytes that are saved**, not a summary of them. | Gap 1 scans every hunk line kind and the hunk-header tail; gap 2 scans file bytes, never the base85 block of a binary patch. |
| P2 | **Reuse the reader that already runs**; add a git call only when the data is not already in hand. | Gap 3 parses tree objects out of the `cat-file --batch-all-objects` output already read; only gap 4 (`ls-files`) adds a read. |
| P3 | **Two URL-password rules, never one weakened rule.** Strict pattern for new bytes; a separate, context-only pattern with documentation-host exemption for HEAD text. | `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE`, `_URL_CREDENTIAL_BYTES_RE` stay byte-for-byte unchanged (R1.7). |
| P4 | **Fail closed, name only.** A scan that cannot read its input refuses; every reason names a path, patch, tree-entry part or index part, never matched text. | `ValueError` from a parser becomes a refusal; reasons are in the catalog (section 6). |
| P5 | **Extract before you change.** A refactor that moves code lands in its own behaviour-preserving commit. | `_batch_objects`, `_hunk_lines`, `_index_blob_ids` are extractions first, fixes second (section 10). |

**Out of scope (by decision, with the reason in R-section 16):** a URL check on saved `.dev` and `.superclaude` files; reading names kept only in an index's resolve-undo extension; completeness for unbounded token shapes; a parser for git's quoted `diff --git` names.

## 2. Existing architecture and where the four gaps sit

The save has two phases. Phase 1 reads and scans the tracked edits and the local-only commits in memory and writes nothing. Phase 2 scans the saved untracked and ignored files and the nested git folders, then writes. Both are called from the archive and retire verbs; both raise a path-only reason.

```
read_unshared_work (3188)                         phase 1, writes nothing
 └─ _read_unshared (3155)
     ├─ git fetch --prune origin
     ├─ _read_tracked (2904) ─ (working patch, staged patch, changed paths)   <- call sites: 3158 and 3181 (this save); 3871, 3878, 4019, 4088 (removal side)
     ├─ _scan_tracked (3019)
     │    A. name check of every changed path                              (3023-3027)
     │    B. added lines of both patches: tokens + strict URL            (3028-3031)   GAP 1: context, removed lines and
     │                                                                                  hunk-header tails are saved but never read
     │    C. unstaged binary paths -> first_secret -> file_has_secret       (3036-3041)   GAP 2: tokens only, no URL pattern
     │    D. staged binary paths -> index blob via cat-file -> _git_object_hit (3042-3045)  (strict URL pattern; HEAD side never read)
     ├─ git apply --check (both patches)
     ├─ _bundle_local_commits (3105): local-only objects, names + tokens + strict URL
     └─ re-read and compare (race guard)                                   (3180-3184)

archive_worktree (3535)                           phase 2, then writes
 ├─ scan_nested_repos (2625) per nested git folder                         (call at 3600)
 │    cat-file --batch-all-objects --batch  -> _git_object_hit (content of every object)
 │    rev-list --objects --all --reflog --indexed-objects -> name check of printed paths
 │    log --all --reflog --name-only        -> name check
 │    _scan_git_folder (2699): every file of .git, bytes via _scan_stream (2725)
 │                                          GAP 3: names of objects no ref reaches are never checked
 │                                          GAP 4: names only in the index, sharing a blob, are never printed
 └─ first_secret (3603) over saved untracked and ignored .dev/.superclaude files: name + tokens
```

The two things the design must not disturb: the **bytes** of the saved patches and the **return contract** of `_git_object_hit`. The removal step reads the live patches again and compares them byte for byte with the saved ones (`_read_saved_edits` 3840-3862 checks the saved digests; `_put_edits_back` 3871 and 3878 and the live comparison at 4088 compare against them; 4019 re-reads the changed paths), so no scan may rewrite, trim or normalise what `_read_tracked` returns; this is why stripping hunk-header tails from the saved patch was rejected. `_git_object_hit` has two callers, `_object_hit` (2965) and `scan_nested_repos` (2678), and reaches six symbols in all (`codegraph_impact`: `_object_hit`, `_staged_binary_hit`, `_bundle_local_commits`, `scan_nested_repos`, `archive_worktree`).

## 3. Component inventory

Line numbers are the current ones in `scripts/worktree_cleanup.py`. "Callers" are call sites confirmed by Grep (the graph gave the caller's definition line only). New names were searched in `scripts/`, `tests/` and `src/`: none exists.

### New components

| Component | Kind | Responsibility | Used by (after the change) | Requirement |
|---|---|---|---|---|
| `_hunk_lines(patch)` | function (generator) | The one walker of a unified patch: yields `(kind, payload)` for every hunk line and header tail | `_added_text`, `_context_has_url_password` | R1.1, R1.8 |
| `_context_has_url_password(patch)` | function | Decides whether the non-added hunk text of one patch holds a URL password outside a documentation host, or a header tail cut inside userinfo | `_scan_tracked` | R1.1 to R1.3 |
| `_DOC_HOST_EXEMPTION`, `_URL_CONTEXT_BYTES_RE`, `_URL_CUT_TAIL_RE`, `_HUNK_TAIL_CUT` | constants | The context-only URL rule (P3), the cut-tail rule and the measured cut length | `_context_has_url_password`, `_old_binary_hit` | R1.2, R1.6, R1.7 |
| `_index_blob_ids(patch, side)` | function | Reads `index <old>..<new>` lines of a `--full-index` patch: path to blob id for the chosen side | `_new_blob_ids`, `_old_binary_hit` | R5.1, R5.2 |
| `_old_binary_hit(runner, worktree, sections)` | function | Reads the HEAD blob of every changed binary path in one `cat-file --batch` and applies the context URL rule | `_scan_tracked` | R5.1 to R5.3 |
| `_batch_objects(data)` | function (generator) | Frames the output of `cat-file --batch[-all-objects]` into `(oid, type, start, stop)` records | `_git_object_hit`, `_secret_tree_entry`, `_old_binary_hit` | R3.3, R5.3 |
| `_secret_name_part(name)` | function | The one per-part name rule: split on `/` and newline, return the first part `SECRET_NAME_RE` matches | `_secret_tree_entry`, the index check in `scan_nested_repos` | R3.1, R4.1 |
| `_secret_tree_entry(data)` | function | Parses every tree object of a nested store and returns the first secret-named entry part; raises `ValueError` for an unreadable tree | `scan_nested_repos` | R3.1, R3.2 |

### Changed components

| Component | Change | Callers (verified) | Contract kept |
|---|---|---|---|
| `_added_text` (2934) | rebuilt on `_hunk_lines`; same output | `_scan_tracked` 3029 | byte-identical output; direct test at `test_archive.py:1863-1865` |
| `_new_blob_ids` (2973) | thin wrapper `_index_blob_ids(staged, 1)` | `_staged_binary_hit` 3004 | same dict, same "no entry for a quoted header" rule |
| `_git_object_hit` (2556) | rebuilt on `_batch_objects` | `scan_nested_repos` 2678; `_object_hit` 2965 | the triple `(hit, readable, ids)`, including the partial `ids` on an unreadable list |
| `_scan_stream` (2446) | keyword-only `urls: bool = True`; `urls=False` skips the URL pattern | `_scan_git_folder` 2725 (only caller) | default keeps URL checks for nested `.git` files |
| `file_has_secret` (2403) | keyword-only `urls: bool = False`; regular files delegate to `_scan_stream`; link branch kept | `first_secret` 2428 (only caller) | default stays token-only; no-follow and non-regular behaviour unchanged |
| `_scan_tracked` (3019) | three insertions: context scan after each patch's added-line check; `file_has_secret(..., urls=True)` in the unstaged-binary loop; `_old_binary_hit` after the staged-binary check | `_read_unshared` 3159 | reasons are path or patch only |
| `scan_nested_repos` (2625) | one new read (`ls-files -z --cached`), the tree check and the index check, in a fixed order | `archive_worktree` 3600 | returns a reason string or None; existing reasons win for reachable paths |
| `_scan_git_folder` (2699) | name check on a symlink outside `objects/` | `scan_nested_repos` 2693 | links inside `objects/` still refuse first |
| `_LOCAL_PATHS_TAIL` (303) | `--root` after `-m` | the `log` read at 3125 and the allowlist entry at 318 | allowlist follows the constant |
| `_NESTED_READ_TAILS` (341) | one entry `("ls-files", ("-z", "--cached"))` | `Runner._check_git_save` 541 | confines the shape to registered nested folders |
| `first_secret` (2425) | comment only (the accepted residual) | `_scan_tracked` 3038; `archive_worktree` 3603 | none |

### Unchanged components the design depends on

`_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE`, `_URL_CREDENTIAL_BYTES_RE` (2434-2438); `SECRET_NAME_RE`, `SECRET_CONTENT_RES` (2316-2334); `_object_hit` (2952; callers 3015, 3130); `_staged_binary_hit` (3000); `_read_tracked` (2904); `_read` (2889) and `_Refuse` (2885); `Runner` and `_GIT_READ_SHAPES`; `_unread_git_data` (code; comment only for item 7).

## 4. Interface contracts

Each contract lists what the caller may rely on. Pure means: no I/O, no mutation of its arguments.

**`_hunk_lines(patch: bytes) -> Iterator[tuple[bytes, bytes]]`** (pure)
- Yields `(kind, payload)`; `kind` is one of `b"+"`, `b" "`, `b"-"`, `b"@"`. For `b"@"` the payload is the text after the second `@@` (leading space kept) or `b""` when there is none.
- State: outside a hunk at the start and after each line beginning `diff --git `; inside a hunk after each line beginning `@@`. Inside a hunk a line whose first byte is `+`, space or `-` is yielded with that byte removed; every other line (file headers, `index`, mode lines, `GIT binary patch` base85 lines, the `\` no-newline marker) is skipped.
- Never raises. Linear in `len(patch)`. Does not modify or return the patch itself, so the saved bytes are untouched.

**`_context_has_url_password(patch: bytes) -> bool`** (pure)
- Considers kinds `b" "`, `b"-"` and `b"@"` only. Joins payloads with `b"\n"` (the join keeps `\s` from letting one match span two lines).
- True when `_URL_CONTEXT_BYTES_RE` matches the joined text, or when any header tail, one leading space removed, is at least `_HUNK_TAIL_CUT` bytes long and `_URL_CUT_TAIL_RE` matches it.
- Added lines (`b"+"`) are never considered: they keep the strict rule in `_scan_tracked` (R1.4).

**`_index_blob_ids(patch: bytes, side: int) -> dict[str, str]`** (pure)
- `side` 0 is the old id, 1 the new id of the first `index <old>..<new>` line of each file section. The path is taken only from a `diff --git a/<p> b/<p>` header of the same-path shape, so a quoted name gives no entry (the caller then refuses; item 8).
- Ids are as printed (`--full-index`: 40 or 64 hex digits). An all-zero id means "absent on that side".

**`_old_binary_hit(runner, worktree, sections) -> str | None`**
- `sections` is a sequence of `(patch name, patch bytes, binary paths)`. Raises `_Refuse` with a path-only reason for: a binary path with no complete old id; output over the cap; an unreadable record list; a missing object; a set of ids read that differs from the set requested.
- Skips all-zero ids and deduplicates ids; one `git cat-file --batch` call per save (existing worktree shape `_CAT_FILE_TAIL`). Returns the path of the first record whose bytes match `_URL_CONTEXT_BYTES_RE`, else None. Tokens are accepted here by design (R1.5).

**`_batch_objects(data: bytes) -> Iterator[tuple[str, bytes, int, int]]`** (pure)
- Yields `(oid, type, start, stop)` for each `<oid> <type> <size>\n<bytes>\n` record, with exactly the framing rules `_git_object_hit` has today (three space-separated header parts, the third all digits; the byte after the body is a newline).
- Raises `ValueError` where the old loop returned "not readable". `_git_object_hit` maps `ValueError` back to `(None, False, ids_so_far)`.

**`_secret_name_part(name: str) -> str | None`** (pure): the first non-empty part of `name` split on `/` and `\n` that `SECRET_NAME_RE` matches, else None. Because the regex looks only at the last component (with one slash-crossing exception, `\.env(\..*)?`, whose first matching part is itself a match), the per-part rule refuses every path the full-path rule refuses, plus directory names (R-section 7 false-positive policy; parity test).

**`_secret_tree_entry(data: bytes) -> str | None`** (pure; raises `ValueError`)
- Reads only records of type `tree`. Entry grammar `mode SP name NUL id`; id width 20 or 32 from the length of the record's own header id (40 or 64 hex); any other length, a bad mode, a missing separator, an empty name, a name holding `/`, a truncated id or trailing bytes make the tree unreadable.
- Checks every entry, directories (`40000`) and gitlinks (`160000`) included, with `_secret_name_part`. Returns the first part found.

**`_scan_stream(path, *, urls=True)` and `file_has_secret(path, *, urls=False)`**
- One block reader (1 MiB blocks, 1024-byte tail) serves both. `urls` selects whether `_URL_CREDENTIAL_BYTES_RE` is applied next to the token shapes. The defaults differ on purpose (section 11, O1): the default of each function is what its only production caller needs today.
- `file_has_secret` still reads a symlink by its link text only and never opens its target; the link text gets the URL pattern only when `urls=True`; any other non-regular entry returns False.

## 5. Data flow and sequences

### 5.1 Tracked edits (phase 1, `_scan_tracked`)

Order after the change. New steps are marked NEW; every pre-existing step keeps its position and its reason, so a case that refused before refuses with the same text.

| Step | Check | Source of the bytes | Status |
|---|---|---|---|
| 1 | Name of every changed path (`SECRET_NAME_RE`), line break in a name | `_read_tracked` names (3023-3027) | unchanged |
| 2a | Per patch (working, then staged): added lines, tokens and strict URL | `_added_text(patch)` = `_hunk_lines` kind `+` | unchanged output |
| 2b | Per patch, right after 2a: context lines, removed lines and header tails, context URL rule and cut-tail rule | `_context_has_url_password(patch)` = `_hunk_lines` kinds ` `, `-`, `@` | NEW (gap 1) |
| 3 | Unstaged binary paths that still exist: file bytes, tokens and strict URL | `file_has_secret(path, urls=True)` through the shared reader | NEW call options (gap 2) |
| 4 | Staged binary paths: new blob via `cat-file --batch`, tokens and strict URL | `_staged_binary_hit` (unchanged) | unchanged |
| 5 | HEAD blob of every changed binary path of both patches via one `cat-file --batch`: context URL rule | `_old_binary_hit` | NEW (section 5 of the requirements) |

After `_scan_tracked` the save continues unchanged: `git apply --check` of both patches, the bundle of local-only commits (strict scan of every local object, names from `log` with `--root`), then the re-read that must equal the first read. Step 5 runs before the bundle scan on purpose: for a HEAD binary that is *not* on any remote the bundle scan is the stricter backstop (tokens plus strict URL), so the context rule only decides the case the bundle never sees, a HEAD binary already pushed (design observation O2).

Data flow of a patch through the new walker (one pass per patch, nothing is copied back):

```
patch bytes ──> _hunk_lines ──┬─ kind "+" ──> _added_text ──> strict scan (tokens + _URL_CREDENTIAL_BYTES_RE)   [as today]
                              ├─ kind " " ─┐
                              ├─ kind "-" ─┼─> join with "\n" ──> _URL_CONTEXT_BYTES_RE (doc hosts exempt)
                              └─ kind "@" ─┘                  └─> tail >= _HUNK_TAIL_CUT and _URL_CUT_TAIL_RE (no exemption)
```

### 5.2 Nested git folders (phase 2, `scan_nested_repos`)

All git reads of a folder happen first, inside one `try`, so the checks see one consistent snapshot of the outputs; then the checks run in a fixed order. The new read joins the existing three.

```
for each registered nested folder
  guard: .git is a folder of its own; no modules, worktrees or alternates                          (2638-2648, unchanged)
  reads:  cat-file --batch-all-objects --batch      -> objects
          rev-list --objects --all --reflog --indexed-objects -> listing
          log --all --reflog --name-only -z          -> history
          ls-files -z --cached                       -> index                                   NEW (gap 4)
  failure of any read: "its git output is too large" (OutputTooLarge, RefusedCommand) or "git failed" (non-zero)
  checks, first hit returns its reason:
    1  _git_object_hit(objects): token or strict URL in any object's bytes; unreadable list      (unchanged)
    2  names printed by rev-list (blobs and trees)                                                (unchanged)
    3  names printed by log                                                                       (unchanged)
    4  _secret_tree_entry(objects): every tree entry part, reachable or not                       NEW (gap 3); ValueError -> "a tree object could not be read"
    5  _secret_name_part over each NUL-separated index path                                       NEW (gap 4)
    6  _scan_git_folder: every file of .git; link outside objects/ also name-checked              (item 5)
```

Why checks 4 and 5 sit after 2 and 3 and before 6: the existing exact reasons for reachable paths (asserted at `test_archive.py:1250-1252` and `1263-1265`) must keep winning; the two new checks use only bytes already read, so they cost no further I/O and refuse before the file walk of `.git`.

### 5.3 Local commits (worktree side)

`_local_objects` (3059) and the name check at 3126-3128 use `log` with `_LOCAL_PATHS_TAIL`. Adding `--root` makes a root commit list its files even when the user's `log.showRoot` is false. No other step of the bundle scan changes.

### 5.4 Error propagation

| Raised by | Becomes | Result |
|---|---|---|
| `_Refuse` in `_scan_tracked`, `_old_binary_hit`, `_read` | `ArchiveResult` failure `saved copy failed: <reason>` from `read_unshared_work` | nothing written, worktree untouched |
| a returned string from `scan_nested_repos` | `_fail(problem)` in `archive_worktree` (3601-3602) | nothing written |
| `ValueError` from `_batch_objects` inside `_git_object_hit` | `(None, False, ids)` as today, then the existing "object list could not be read" reason | unchanged |
| `ValueError` from `_secret_tree_entry` | `<folder> could not be scanned (a tree object could not be read)` | fail closed |
| `OSError` from `file_has_secret` (file vanished between `lexists` and `lstat`) | existing handler in `_scan_tracked`'s caller | refuses as today |

## 6. Refusal reason catalog

Every reason names a path, a patch, a folder, a tree-entry part or an index part. None holds matched text. "Existing" reasons keep their exact wording.

| Reason (pattern) | Raised by | Status |
|---|---|---|
| `possible secret in {path}` | `_scan_tracked` steps 1, 3, 4 | existing |
| `possible secret in an added line of {patch}` | step 2a | existing |
| `possible secret in a context or removed line of {patch}` | step 2b | NEW (R1.3); also covers a header tail and a cut tail |
| `possible secret in the HEAD version of {path}` | step 5 | NEW (R5.1) |
| `{path} could not be matched in {patch}` | step 5 when a binary path has no complete old id | NEW wording for the unstaged case; the existing staged text at 3009 reads "in the staged patch" and stays as it is |
| `git objects could not be read back`; `git cat-file gave more output than a save may hold` | step 5 through `_read` and the ids check | existing wording of `_object_hit` and `_read` |
| `possible secret in {path} (in the local commits)` | bundle name check (3128), now also for root commits | existing |
| `possible secret in {folder}: a secret-named path in its history ({part})` | nested checks 2, 3 and 4 | existing for 2 and 3; check 4 reuses the wording on purpose (R3.1) |
| `{folder} could not be scanned (a tree object could not be read)` | check 4 | NEW (R3.2) |
| `possible secret in {folder}: a secret-named path in its index ({part})` | check 5 | NEW (R4.1) |
| `{folder} could not be scanned (git failed)` / `(its git output is too large)` / `(its object list could not be read)` | the reads and check 1 | existing, now also for `ls-files` |
| `possible secret in {folder}/.git/{rel}` | `_scan_git_folder`, regular files and now secret-named links | existing wording; item 5 adds a trigger |
| `possible secret in a git object of {folder} ({oid})` | check 1 | existing (the id is an object id, not content) |

## 7. Design decisions

Each row records the choice, what was rejected, the reason and the cost the choice carries. The debate that produced them is summarised in `merged-requirements.md` sections 3, 4, 15 and 16.

| # | Decision | Rejected alternative | Reason | Consequence to manage |
|---|---|---|---|---|
| D1 | The documentation-host exemption lives in a **separate compiled pattern** used only for HEAD text (context and removed lines, header tails, old binary blobs) | Append it to `_URL_CREDENTIAL_PATTERN` | That constant feeds four scanners (`_scan_stream`, `_git_object_hit`, link text, added lines); appending would let `db.example.test` passwords through all of them (INV-007) | Two patterns must stay aligned; a probe test asserts the strict pattern is unchanged |
| D2 | Gap 3 parses **tree objects out of the bytes already read** (`_batch_objects`, `_secret_tree_entry`) | `ls-tree -r` per commit (the issue's idea); `git fsck --lost-found` | No new git shape or stdin ids; one pass covers dangling commits and trees no commit names; `fsck --lost-found` writes files | A parser to keep correct (grammar, id width); malformed trees refuse |
| D3 | One block reader with a keyword `urls`; **different defaults** per function | Named pattern sets and rewriting inline pattern pairs; adding the URL check to `file_has_secret` for everyone | Smallest diff that leaves one reader and one 1024-byte tail; each default is what the function's only production caller needs | Asymmetric defaults need guard tests (O1) |
| D4 | Header tails scanned **through the same walker**, with a cut-tail rule | Strip tails from the saved patch; suppress them with a git option | The saved bytes are compared at removal (4088 and friends); no git option turns the function-context text off | The cut length is measured by a test; a git that cuts elsewhere leaves a cut password unrefused until that test fails |
| D5 | Old binary blobs through `cat-file --batch` and `_batch_objects` under the **context rule** | Plain reuse of `_object_hit` (tokens plus strict URL) | Plain reuse would newly refuse documentation hosts and token-bearing deletions that an existing test accepts (`test_archive.py:1917`) | `_git_object_hit` and `_object_hit` stay untouched; the deletion test's no-read assertion changes |
| D6 | `--root` on `_LOCAL_PATHS_TAIL` only | Both tails; a tree walk in the worktree | The nested side is covered by D2; a nested `--root` would have no red test | One changed allowlist entry and its pinned test lists |
| D7 | One **per-part** name helper for tree entries and index paths | Full-path regex on each index path; `name + "/_"` for folders | `rev-list` already name-checks directory paths today; the full-path regex misses `secrets/a.txt` and names with a newline | A parity test against the full-path rule |
| D8 | **Fail closed** on any unreadable tree, id set or object | Skip what cannot be read | P4 | Hand-made or damaged stores refuse; git-written trees always parse |
| D9 | Saved `.dev` and `.superclaude` files stay **name and token only** (accepted residual) | Add `urls=True` to `first_secret` | A measured 3 of 27 worktrees would newly refuse archive and retire | A `shortcut:` comment and a follow-up candidate; a real password pasted into a note is copied |
| D10 | `ls-files -z --cached` is **registered nested-only** | Rely on the generic `_GIT_READ_SHAPES["ls-files"]` | Registration makes `_check_git_save` refuse the call outside a registered nested folder before the generic table is read (541-546) | Three test lists change (section 9) |
| D11 | Tree-parser cases are **no-git unit tests**; one real-git dangling fixture proves the gap | Synthetic `Case(replies=...)` accepting cases | A synthetic batch reply drops the store's loose-object ids, so an accepting case would refuse through `_unread_git_data` for an unrelated reason | The dangling fixture is the only integration proof and carries precondition asserts |

## 8. Blast radius and compatibility

`codegraph_impact` (depth 2) and a repository search (`scripts/`, `tests/`, `src/`, `docs/`, Python and Markdown) agree: the changed symbols are referenced in exactly two files, `scripts/worktree_cleanup.py` (21 references) and `tests/worktree_cleanup/test_archive.py` (20). The graph result is a lead, not proof of absence; the search is what supports "no other file".

| Changed symbol | Reaches (graph, call sites confirmed) | Compatibility rule |
|---|---|---|
| `_git_object_hit` | `_object_hit` (callers 3015, 3130), `_staged_binary_hit`, `_bundle_local_commits`, `scan_nested_repos`, `archive_worktree` (6 symbols) | Return triple and partial-`ids` behaviour unchanged; proven by the unreadable-list test (`test_archive.py:1479-1498`) and the clean packed-store test (1288-1302) running unchanged |
| `file_has_secret` | `first_secret`, `archive_worktree`, `_scan_tracked` (4 symbols) | New parameter is keyword-only with a default that keeps today's behaviour; existing tests call it with one argument |
| `_scan_stream` | `_scan_git_folder`, `scan_nested_repos` (3 symbols) | Same; default keeps URL checks on |
| `_added_text` | `_scan_tracked` only | Byte-identical output (extraction commit) |
| `_new_blob_ids` | `_staged_binary_hit` only | Same dict (extraction commit) |
| `_LOCAL_PATHS_TAIL` | the `log` read at 3125 and the allowlist (318) | Allowlist follows the constant; pinned lists in `test_runner.py` change in the same commit |
| `_NESTED_READ_TAILS` | `Runner._check_git_save` (541) | Adds one nested-only shape; nothing else widens |
| `scan_nested_repos` | `archive_worktree` (3600) | Same return type; two new reasons; existing reasons still win for reachable paths |

Not reached: `_read_tracked` and every removal-side use of the patches (the bytes are never altered), `Runner` beyond the two table entries, the CLI surface, and the command files. The docs change is two sentences in `docs/user-guide/commands.md` outside the shared rules block.

## 9. Test architecture

**Seams already in the test code** (reused, none new): `prep`, `raw_git`, `refused`, `read_work`, `PATCH_FLAGS`, `TRACKED`, `STAGED`, `make_nested`, `scan`, `git_in`, `Case(..., replies=...)` and `case.runner.replies` for reply interception. Plumbing (`hash-object -w`, `update-index --cacheinfo`, `write-tree`, `commit-tree`, `repack`) runs only inside each test's temporary repository through `git_in`.

**Which kind of test proves what**

| Layer | What it proves | Components |
|---|---|---|
| No-git unit tests | Pure contracts and rules: `_hunk_lines`/`_context_has_url_password` probes, the 24-probe exemption table (and that the strict pattern is unchanged), `_secret_tree_entry` valid and unreadable cases for both id widths, `_secret_name_part` parity with the full-path rule, `file_has_secret(urls=...)` link and file behaviour | all pure components |
| Phase-1 integration (`refused`, `read_work`) | The gap is closed at the real scan order, with a clean control and a negative control: gap 1 (four line placements, header tail, cut tail), section 5 (deleted and modified binaries), gap 2 (in-block and across a 1 MiB edge), the root-commit hole | `_scan_tracked`, `_old_binary_hit`, `_scan_stream`, `file_has_secret` |
| Nested integration (`scan`, then `case.run()`) | Gap 3 (commit, tree, packed variant) and gap 4 (two names and a newline name) refuse by the exact reason, and no evidence clone exists | `scan_nested_repos`, `_secret_tree_entry`, the index check |
| Allowlist and shape tests | The new shape is accepted only in a registered nested folder; the changed tail follows the constant | `Runner._check_git_save`, `_NESTED_READ_TAILS`, `_LOCAL_PATHS_TAIL` |
| Mutation-guard tests | Item 9: each test fails when the guarded line is removed; the prune spy is bound by signature | `test_verbs.py`, `test_archive.py` |

**Rules every test follows** (R-section 12): assert the fixture's precondition inside the test; compare the whole reason string; assert the secret is absent from the reason (and from notes and output for nested cases); pair every red test with a control that saves; observe each red test failing on the parent commit and record the names in the pull request body.

**Test edits to existing tests** (R-section 18): the deletion test's no-read assertion; the shape lists in `test_runner.py` (`WORKTREE_READS`, `NESTED_READS`, the refused list); `test_a_failing_scan_command_refuses_the_save` (new `ls-files` case and handler condition); `test_nested_scans_run_only_through_the_registered_nested_shapes` (one assertion); the prune spy extraction. Everything else keeps its expected outcome.

## 10. Delivery slices mapped to components

The requirements fix 13 commits (R-section 13). Mapped to the components above, so each commit has one reason to exist and each extraction precedes its use:

| # | Commit | Components touched | Kind |
|---|---|---|---|
| 1 | extract `_batch_objects` | `_batch_objects`, `_git_object_hit` | behaviour-preserving |
| 2 | gap 3 | `_secret_name_part`, `_secret_tree_entry`, `scan_nested_repos` | fix |
| 3 | gap 4 | `scan_nested_repos`, `_NESTED_READ_TAILS`, shape tests | fix |
| 4 | extract `_hunk_lines` | `_hunk_lines`, `_added_text` | behaviour-preserving |
| 5 | gap 1 | constants, `_context_has_url_password`, `_scan_tracked`, comment at 2433 | fix |
| 6 | extract `_index_blob_ids` | `_index_blob_ids`, `_new_blob_ids` | behaviour-preserving |
| 7 | binary sections | `_old_binary_hit`, `_scan_tracked`, deletion test | fix |
| 8 | item 6, one reader | `_scan_stream`, `file_has_secret` (keywords, fold) | fix (the tail grows from 256 to 1024) |
| 9 | gap 2 | `_scan_tracked`, `first_secret` comment | fix |
| 10 | root commits | `_LOCAL_PATHS_TAIL`, shape tests | fix |
| 11 | item 5 and item 7 text | `_scan_git_folder`, `_unread_git_data` comment | fix |
| 12 | item 9 | tests only | test |
| 13 | item 12 | docs lines 654 and 657, one guide test | docs |

Gaps first, as the issue's pick-up note asks. Dependencies between commits: 2 needs 1 (`_batch_objects`); 3 needs 2 (`_secret_name_part`); 5 needs 4 (`_hunk_lines`); 7 needs 1 and 6 (`_batch_objects`, `_index_blob_ids`); 9 needs 8 (gap 2 calls the new `urls` keyword). Commit 8 changes behaviour (the tail grows from 256 to 1024 bytes), so it is a fix with its own test, not a refactor.

## 11. Design validation record

### What was checked against the real code

| # | Claim the design rests on | How it was checked | Result |
|---|---|---|---|
| V1 | None of the 12 new names exists | `codegraph_search` for four of them (no result, or an unrelated experiment test for `_hunk_lines`); Grep over `scripts/`, `tests/`, `src/` for all twelve names | Free |
| V2 | Callers of every changed function | Graph rows, then Grep of the call names in the module: `file_has_secret` 2428; `_scan_stream` 2725; `first_secret` 3038 and 3603; `_git_object_hit` 2678 and 2965; `_object_hit` 3015 and 3130; `_new_blob_ids` 3004; `_added_text` 3029; `scan_nested_repos` 3600; `_scan_tracked` 3159 | Match the design |
| V3 | Order of scans in phase 1 and phase 2 | Read `_scan_tracked` 3019-3045, `_read_unshared` 3155-3185, `archive_worktree` 3590-3609, `scan_nested_repos` 2625-2696 | Match section 5 |
| V4 | The saved patch bytes are compared on the removal side | Read `_read_saved_edits` 3840-3862, `_put_edits_back` 3865-3882, the checks at 4019 and 4088 | Confirmed: bytes must not change |
| V5 | `_read` raises `_Refuse` for size and failure, so `_old_binary_hit` inherits the cap and path-only reasons | Read `_read` 2889-2901; `SAVE_MAX_BYTES` = 268435456 | Confirmed |
| V6 | Patch and file names used in reasons | Grep of the constants: `tracked-changes.patch`, `tracked-changes-staged.patch` (2850-2851) | Confirmed |
| V7 | A nested-tail key is refused outside a registered nested folder, before the generic table | Read `Runner._check_git_save` 517-595 (lines 541-546) | Confirmed |
| V8 | The only files that reference the changed names | Repository search, Python and Markdown | `scripts/worktree_cleanup.py` and `tests/worktree_cleanup/test_archive.py` only |

Line numbers in `scripts/worktree_cleanup.py` were read in this run. **Line numbers in the test files** (`test_archive.py`, `test_runner.py`, `test_verbs.py`, `test_worktrees_command.py`) are taken from `merged-requirements.md`, where the debate advocates read them; they were not re-read for this design (UNVERIFIED here), so the implementer re-checks each before editing.

Not checked by running anything (this stage produces a design, not code): the length at which git cuts a hunk-header tail, git's behaviour for the dangling, packed and orphan-root fixtures, helper execution under a hostile nested config, regex worst-case time. The full list is `merged-requirements.md` section 20; each item is guarded by a precondition assert or a measuring test.

### Design observations (what the requirements leave implicit)

None of these contradicts the requirements; each tells the implementer something the requirement text does not say outright.

- **O1. The `urls` defaults are asymmetric on purpose.** `_scan_stream` defaults to True (its only caller, `_scan_git_folder`, needs URL checks), `file_has_secret` to False (its only caller, `first_secret`, must stay token-only for notes). A reader who "makes them consistent" would either weaken nested `.git` scanning or refuse ordinary notes. Guards: `test_archive.py:1153-1162` and `1393-1402` (nested, URL on) and the new `file_has_secret` unit test (default token-only). Name the defaults in a one-line comment at each definition.
- **O2. Step 5 runs before the bundle scan.** For an unpushed HEAD binary the later bundle scan applies the stricter rule (tokens plus strict URL), so the context rule only decides HEAD binaries already on a remote. The two rules therefore never disagree in the direction of leaking.
- **O3. The allowlist compares exact tuples.** `_LOCAL_PATHS_TAIL` is matched as `("log", tail)`; `--root` must sit in the same position, after `-m`, in the constant, in `WORKTREE_READS`, and in the "registered tail plus one flag" entry of the refused list (`test_runner.py` 576-587 and 663-675), or the shape tests fail for an ordering reason.
- **O4. Two linear passes over the same bytes.** `_git_object_hit` and `_secret_tree_entry` each walk the `cat-file --batch-all-objects` output. Fusing them would change `_git_object_hit`'s contract; the cost is one extra linear pass over output already capped at 256 MiB.
- **O5. Two wordings for one condition.** An unmatched binary path in the staged patch refuses with the existing text "could not be matched in the staged patch" (3009, step 4, which runs first); the same condition found by step 5 uses the patch name (R5.3). Keep 3009 unchanged; do not "unify" it in this change.
- **O6. The walker is read-only by contract.** `_hunk_lines` slices copies of lines for scanning and never touches the patch bytes that `_read_tracked` returns; any future change that normalises them (strip, decode) would break the removal-side comparison (V4).

## 12. Risks, open items and next step

**Design-level risks** (the full table is `merged-requirements.md` section 14; these are the ones the structure creates):

| Risk | Where it comes from | Control in the design |
|---|---|---|
| A refactor changes behaviour silently | Three extractions touch scanners that guard secrets | Each extraction is its own commit; every existing test passes unchanged before the fix commit that uses it |
| The context rule leaks into strict scanners | One constant feeds four scanners | D1: a separate pattern; the probe test also asserts the strict pattern's results |
| A parser rejects what git writes | New hand-written tree grammar | Both id widths, an empty tree and a directory entry in unit tests; the real-git dangling and clean packed-store tests |
| Fixtures prove nothing | Gaps 3 and 4 depend on git ordering and object layout | Precondition asserts in every red test; each red run is observed on the parent commit |
| Larger refusals than intended | Gap 1 and section 5 refuse more text | Documentation hosts exempt; measured cost 0.13% of lines; refusal keeps the worktree; remedy is to push |

**Open items.** None blocks approval. At implementation time: measure the hunk-header cut length and set `_HUNK_TAIL_CUT`; confirm the orphan-root and packed fixtures run as described (otherwise skip with the recorded reason); record each red run in the pull request body.

**Constraints honoured.** No `--force`, no `git branch -D`, no new file deletion; reasons name a path, patch, entry part or index part only; one new git read shape, registered nested-only, plus one changed tail; nothing outside the save step, its tests and two documentation lines changes; no implementation code is included here beyond signatures and contracts.

**Follow-up candidates (not part of this change, no issue filed).** URL check on saved `.dev` and `.superclaude` files; `_c_unquote` for quoted `diff --git` headers; `--remotes` freshness; dropping the now-redundant nested name reads; the unused `diff --raw` allowlist entry (`merged-requirements.md` section 21).

**Next step.** After approval, `/sc:implement` builds the components in the slice order of section 10. This stage stops at the design: nothing is implemented, committed or staged by it.

## Revision 1

- Replaces package: TASK-WF-designSpec-20261204-170618 (archived under .dev/tasks/archive/TASK-WF-designSpec-20261204-170618/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1168/.dev/reflect/pre-designSpec-20261204171331/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
