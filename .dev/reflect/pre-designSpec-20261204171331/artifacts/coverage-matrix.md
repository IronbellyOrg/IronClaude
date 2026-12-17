| ID | source | cite | method | tasks | best ratio | in Constraints (info) | quote |
|---|---|---|---|---|---|---|---|
| INF-001 | inferred | source.md:19 | none | - | 0.5 (Task 7) | 0.7 | It adds no command, no option, no file kind, no deletion, and one git read shape. |
| INF-002 | inferred | source.md:25 | containment | Task 4 | 0.812 (Task 4) | 0.438 | Gap 1 scans every hunk line kind and the hunk-header tail; gap 2 scans file bytes, never t |
| INF-003 | inferred | source.md:26 | containment | Task 3 | 0.733 (Task 3) | 0.4 | Gap 3 parses tree objects out of the `cat-file --batch-all-objects` output already read; o |
| INF-004 | inferred | source.md:27 | none | - | 0.5 (Task 5) | 0.25 | `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE`, `_URL_CREDENTIAL_BYTES_RE` stay byte-for- |
| INF-005 | inferred | source.md:28 | containment | Task 2 | 0.625 (Task 2) | 0.875 | A scan that cannot read its input refuses; every reason names a path, patch, tree-entry pa |
| INF-006 | inferred | source.md:29 | none | - | 0.286 (Task 3) | 0.714 | A refactor that moves code lands in its own behaviour-preserving commit. |
| INF-007 | inferred | source.md:31 | none | - | 0.318 (Task 9) | 0.545 | a URL check on saved `.dev` and `.superclaude` files; reading names kept only in an index' |
| INF-008 | inferred | source.md:63 | none | - | 0.333 (Task 4) | 0.2 | so no scan may rewrite, trim or normalise what `_read_tracked` returns; this is why stripp |
| INF-009 | inferred | source.md:73 | containment | Task 4 | 0.909 (Task 4) | 0.364 | The one walker of a unified patch: yields `(kind, payload)` for every hunk line and header |
| INF-010 | inferred | source.md:74 | containment | Task 5 | 0.765 (Task 5) | 0.588 | Decides whether the non-added hunk text of one patch holds a URL password outside a docume |
| INF-011 | inferred | source.md:75 | containment | Task 5 | 0.75 (Task 5) | 0.25 | The context-only URL rule (P3), the cut-tail rule and the measured cut length |
| INF-012 | inferred | source.md:76 | containment | Task 2 | 0.667 (Task 2) | 0.333 | Reads `index <old>..<new>` lines of a `--full-index` patch: path to blob id for the chosen |
| INF-013 | inferred | source.md:77 | containment | Task 7 | 0.714 (Task 7) | 0.357 | Reads the HEAD blob of every changed binary path in one `cat-file --batch` and applies the |
| INF-014 | inferred | source.md:78 | containment | Task 1 | 0.909 (Task 1) | 0.182 | Frames the output of `cat-file --batch[-all-objects]` into `(oid, type, start, stop)` reco |
| INF-015 | inferred | source.md:79 | containment | Task 2 | 1.0 (Task 2) | 0.3 | The one per-part name rule: split on `/` and newline, return the first part `SECRET_NAME_R |
| INF-016 | inferred | source.md:80 | containment | Task 2 | 0.929 (Task 2) | 0.357 | Parses every tree object of a nested store and returns the first secret-named entry part;  |
| INF-017 | inferred | source.md:86 | containment | Task 4 | 0.889 (Task 4) | 0.222 | byte-identical output; direct test at `test_archive.py:1863-1865` |
| INF-018 | inferred | source.md:88 | containment | Task 1 | 1.0 (Task 1) | 0.125 | the triple `(hit, readable, ids)`, including the partial `ids` on an unreadable list |
| INF-019 | inferred | source.md:89 | containment | Task 8 | 1.0 (Task 8) | 0.125 | keyword-only `urls: bool = True`; `urls=False` skips the URL pattern |
| INF-020 | inferred | source.md:90 | containment | Task 8 | 0.818 (Task 8) | 0.273 | keyword-only `urls: bool = False`; regular files delegate to `_scan_stream`; link branch k |
| INF-021 | inferred | source.md:91 | containment | Task 5 | 0.647 (Task 5) | 0.529 | three insertions: context scan after each patch's added-line check; `file_has_secret(...,  |
| INF-022 | inferred | source.md:92 | containment | Task 3 | 0.667 (Task 3) | 0.917 | one new read (`ls-files -z --cached`), the tree check and the index check, in a fixed orde |
| INF-023 | inferred | source.md:93 | containment | Task 3 | 0.75 (Task 3) | 0.5 | name check on a symlink outside `objects/` |
| INF-024 | inferred | source.md:94 | containment | Task 10 | 1.0 (Task 10) | 0.5 | `--root` after `-m` |
| INF-025 | inferred | source.md:95 | containment | Task 3 | 0.833 (Task 3) | 1.0 | one entry `("ls-files", ("-z", "--cached"))` |
| INF-026 | inferred | source.md:96 | containment | Task 5 | 0.667 (Task 5) | 0.333 | comment only (the accepted residual) |
| INF-027 | inferred | source.md:108 | containment | Task 4 | 0.895 (Task 4) | 0.316 | Inside a hunk a line whose first byte is `+`, space or `-` is yielded with that byte remov |
| INF-028 | inferred | source.md:109 | none | - | 0.455 (Task 4) | 0.273 | Never raises. Linear in `len(patch)`. Does not modify or return the patch itself, so the s |
| INF-029 | inferred | source.md:113 | containment | Task 5 | 0.938 (Task 5) | 0.188 | True when `_URL_CONTEXT_BYTES_RE` matches the joined text, or when any header tail, one le |
| INF-030 | inferred | source.md:114 | none | - | 0.583 (Task 5) | 0.417 | Added lines (`b"+"`) are never considered: they keep the strict rule in `_scan_tracked` (R |
| INF-031 | inferred | source.md:121 | containment | Task 7 | 0.9 (Task 7) | 0.3 | Raises `_Refuse` with a path-only reason for: a binary path with no complete old id; outpu |
| INF-032 | inferred | source.md:122 | containment | Task 7 | 0.8 (Task 7) | 0.467 | Skips all-zero ids and deduplicates ids; one `git cat-file --batch` call per save (existin |
| INF-033 | inferred | source.md:126 | containment | Task 1 | 0.917 (Task 1) | 0.0 | Raises `ValueError` where the old loop returned "not readable". `_git_object_hit` maps `Va |
| INF-034 | inferred | source.md:131 | containment | Task 2 | 0.964 (Task 2) | 0.214 | Entry grammar `mode SP name NUL id`; id width 20 or 32 from the length of the record's own |
| INF-035 | inferred | source.md:132 | containment | Task 2 | 1.0 (Task 2) | 0.125 | Checks every entry, directories (`40000`) and gitlinks (`160000`) included, with `_secret_ |
| INF-036 | inferred | source.md:135 | containment | Task 8 | 0.8 (Task 8) | 0.4 | One block reader (1 MiB blocks, 1024-byte tail) serves both. |
| INF-037 | inferred | source.md:136 | containment | Task 8 | 0.778 (Task 8) | 0.333 | `file_has_secret` still reads a symlink by its link text only and never opens its target |
| INF-038 | inferred | source.md:148 | containment | Task 5 | 0.667 (Task 5) | 0.25 | Per patch, right after 2a: context lines, removed lines and header tails, context URL rule |
| INF-039 | inferred | source.md:151 | containment | Task 7 | 0.846 (Task 7) | 0.385 | HEAD blob of every changed binary path of both patches via one `cat-file --batch`: context |
| INF-040 | inferred | source.md:166 | none | - | 0.467 (Task 2) | 0.333 | All git reads of a folder happen first, inside one `try`, so the checks see one consistent |
| INF-041 | inferred | source.md:185 | containment | Task 2 | 0.714 (Task 2) | 0.357 | the existing exact reasons for reachable paths (asserted at `test_archive.py:1250-1252` an |
| INF-042 | inferred | source.md:189 | none | - | 0.583 (Task 10) | 0.5 | Adding `--root` makes a root commit list its files even when the user's `log.showRoot` is  |
| INF-043 | inferred | source.md:203 | containment | Task 2 | 0.769 (Task 2) | 0.923 | Every reason names a path, a patch, a folder, a tree-entry part or an index part. None hol |
| INF-044 | inferred | source.md:209 | containment | Task 5 | 1.0 (Task 5) | 0.5 | possible secret in a context or removed line of {patch} |
| INF-045 | inferred | source.md:210 | containment | Task 7 | 1.0 (Task 7) | 0.4 | possible secret in the HEAD version of {path} |
| INF-046 | inferred | source.md:215 | containment | Task 2 | 1.0 (Task 2) | 0.5 | {folder} could not be scanned (a tree object could not be read) |
| INF-047 | inferred | source.md:216 | containment | Task 2 | 1.0 (Task 2) | 0.714 | possible secret in {folder}: a secret-named path in its index ({part}) |
| INF-048 | inferred | source.md:227 | containment | Task 5 | 0.667 (Task 5) | 0.333 | The documentation-host exemption lives in a **separate compiled pattern** used only for HE |
| INF-049 | inferred | source.md:231 | containment | Task 7 | 0.7 (Task 7) | 0.2 | Old binary blobs through `cat-file --batch` and `_batch_objects` under the **context rule* |
| INF-050 | inferred | source.md:232 | containment | Task 10 | 1.0 (Task 10) | 1.0 | `--root` on `_LOCAL_PATHS_TAIL` only |
| INF-051 | inferred | source.md:233 | containment | Task 2 | 0.625 (Task 2) | 0.75 | One **per-part** name helper for tree entries and index paths |
| INF-052 | inferred | source.md:234 | containment | Task 2 | 0.714 (Task 2) | 0.286 | **Fail closed** on any unreadable tree, id set or object |
| INF-053 | inferred | source.md:235 | containment | Task 9 | 0.667 (Task 9) | 0.667 | Saved `.dev` and `.superclaude` files stay **name and token only** (accepted residual) |
| INF-054 | inferred | source.md:236 | containment | Task 3 | 1.0 (Task 3) | 0.833 | `ls-files -z --cached` is **registered nested-only** |
| INF-055 | inferred | source.md:237 | containment | Task 2 | 0.917 (Task 2) | 0.417 | Tree-parser cases are **no-git unit tests**; one real-git dangling fixture proves the gap |
| INF-056 | inferred | source.md:250 | none | - | 0.556 (Task 10) | 0.333 | Allowlist follows the constant; pinned lists in `test_runner.py` change in the same commit |
| INF-057 | inferred | source.md:254 | containment | Task 13 | 0.909 (Task 13) | 0.727 | The docs change is two sentences in `docs/user-guide/commands.md` outside the shared rules |
| INF-058 | inferred | source.md:264 | containment | Task 5 | 0.857 (Task 5) | 0.714 | the 24-probe exemption table (and that the strict pattern is unchanged) |
| INF-059 | inferred | source.md:265 | none | - | 0.476 (Task 9) | 0.381 | gap 1 (four line placements, header tail, cut tail), section 5 (deleted and modified binar |
| INF-060 | inferred | source.md:266 | containment | Task 2 | 0.706 (Task 2) | 0.529 | Gap 3 (commit, tree, packed variant) and gap 4 (two names and a newline name) refuse by th |
| INF-061 | inferred | source.md:267 | none | - | 0.5 (Task 3) | 0.7 | The new shape is accepted only in a registered nested folder; the changed tail follows the |
| INF-062 | inferred | source.md:268 | containment | Task 12 | 0.909 (Task 12) | 0.455 | Item 9: each test fails when the guarded line is removed; the prune spy is bound by signat |
| INF-063 | inferred | source.md:270 | none | - | 0.5 (Task 2) | 0.429 | assert the fixture's precondition inside the test; compare the whole reason string; assert |
| INF-064 | inferred | source.md:272 | containment | Task 3 | 0.64 (Task 3) | 0.52 | the deletion test's no-read assertion; the shape lists in `test_runner.py` (`WORKTREE_READ |
| INF-065 | inferred | source.md:292 | none | - | 0.429 (Task 2) | 0.571 | docs lines 654 and 657, one guide test |
| INF-066 | inferred | source.md:294 | none | - | 0.583 (Task 8) | 0.583 | Commit 8 changes behaviour (the tail grows from 256 to 1024 bytes), so it is a fix with it |
| INF-067 | inferred | source.md:294 | none | - | 0.364 (Task 2) | 0.318 | Dependencies between commits: 2 needs 1 (`_batch_objects`); 3 needs 2 (`_secret_name_part` |
| INF-068 | inferred | source.md:319 | containment | Task 5 | 0.667 (Task 5) | 0.5 | Name the defaults in a one-line comment at each definition. |
| INF-069 | inferred | source.md:321 | containment | Task 10 | 0.857 (Task 10) | 0.429 | `--root` must sit in the same position, after `-m`, in the constant, in `WORKTREE_READS`,  |
| INF-070 | inferred | source.md:323 | containment | Task 2 | 0.6 (Task 2) | 0.4 | Keep 3009 unchanged; do not "unify" it in this change. |
| INF-071 | inferred | source.md:338 | none | - | 0.44 (Task 5) | 0.36 | At implementation time: measure the hunk-header cut length and set `_HUNK_TAIL_CUT`; confi |
| INF-072 | inferred | source.md:340 | none | - | 0.533 (Task 5) | 0.9 | No `--force`, no `git branch -D`, no new file deletion; reasons name a path, patch, entry  |
