# Round 2: Advocate C, QA rebuttal

## 1. Response to criticisms

- **“C widens `first_secret` to URLs”** (A/B Round 1; reiterated in both Round 2 assessments): conceded. Ordinary saved notes must remain token-only. Use `file_has_secret(path, *, urls=False)` and opt in only for changed tracked binaries; preserve link-text handling.
- **“Gap 1 exemption too narrow”** (A/B Round 1; both Round 2): conceded. Replace the single literal with documentation hosts. B's Round 2 strengthens A's hybrid boundary against another `@` before the address ends. Adopt that refinement with the entire probe table, including its admitted false refusal on adjacent JSON text. Neither inventory nor probes were independently run here.
- **“Changes `_git_object_hit`'s return contract”** (A Round 1; B's strength comparison): conceded. Extract batch iteration without changing the triple returned to existing callers; add a separate tree-name parser.
- **“Skips directory entries”** (A/B Round 1): conceded. Check directories and gitlinks too. B's Round 2 adds newline-bearing names: retain that conservative compatibility check, but test it against reachable-history behavior rather than asserting general basename/full-path equivalence.
- **“Reason strings unspecified”** (A/B Round 1): conceded. Pin `possible secret in <folder>: a secret-named path in its history (<entry>)` and `possible secret in <folder>: a secret-named path in its index (<path>)`; preserve older diagnostic precedence.
- **“Lengthens ... tail ... with no test”** (A/B Round 1): conceded. Add B's longer-than-256-byte crossing-token regression; accept and document the remaining unbounded-pattern limit.
- **“A test that pins prose has low value”** (B Round 1, disputed by A/B Round 2): both now concede the brief requires protection. Keep one focused guide assertion and the existing shared-block parity test.

## 2. Updated assessment

**A, steelman first:** A supplies the correct nested-command confinement, the regex-drift warning and deterministic race isolation. Its Round 2 abandons the unnecessary 64 KiB overlap and quoting-parser expansion. Adopt its diagnostic-preservation order and shortcut comments. Its first host-boundary repair is superseded by B's stronger second-`@` control; do not carry its estimated edit frequency forward as measured user behavior.

**B, steelman first:** B remains the best production mechanism: narrow scanner opt-in, stable object-reader contract and existing-byte tree parsing. Its Round 2 moves to nested registration, deterministic replies, an accepted quoted-path limitation and a guide test. Adopt those changes. The refined exemption is still a deliberate false-positive trade, not proof that documentation-host passwords are harmless; its synthetic probes need runnable regression tests.

## 3. New evidence
### Feasibility

All four failing-first fixtures are feasible by source inspection; none was executed here. Plumbing writes belong only inside temporary test repositories, not the checkout. The existing generic `git_in` helper accepts extra arguments, so no production command permission is needed for fixture construction.

| Gap | Existing fixture evidence | Construction and required plumbing |
|---|---|---|
| 1, patch URL | `prep`, `raw_git`, `refused`: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1638-1693`; staged-restored pattern at 1743-1748 | Add a new main-repository file before `prep` so its URL becomes shared; do not overwrite a filename `prep` itself populates. Edit neighbor/delete URL; cross staged/working with context/removed. No object plumbing. Use a non-documentation host, not C's original `example.invalid`. |
| 2, binary URL | NUL baselines in `prep`, and working/staged-restored token fixture: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1645-1669`, 1923-1935 | Append a password URL to `bin2.dat`; assert binary numstat. No plumbing beyond optional staging. Add block-crossing and clean controls. |
| 3, dangling name | `make_nested`, `scan`, existing unreachable `hash-object` case: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1102-1113`, 1211-1217 | `hash-object -w` on a harmless temporary file; `update-index --add --cacheinfo`; `write-tree`; optionally `commit-tree` without updating refs. Restore the index using `read-tree HEAD`. Assert history/index omit the name and all-object output includes the tree/commit. |
| 4, shared-blob index name | Duplicate-content history fixture: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1240-1252` | `make_nested`; `hash-object` on its committed `a.txt`; `update-index --add --cacheinfo` for `secrets.json`, with no working file. No `write-tree` or `commit-tree`: either would undermine the index-only isolation. Assert index contains both names and old listings hide the secret name. |

Malformed-tree fixtures reuse `Case(..., replies=...)` at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1479-1497`. They need synthetic batch bytes, not a special Git installation. Include both widths, empty trees, invalid modes, missing separators, truncated IDs and trailing bytes.

`refused` checks the reason and worktree snapshot, not publication: its empty `partial` directory is unrelated to the archive clone. Add explicit clone absence, unchanged evidence refs and secret-free captured stdout/stderr/notes, following `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1153-1162`.

### Traceability

These are planned checks, not existing green results. Rows marked **NO TEST** are explicit acceptances, not omitted fixes.

| Issue Done-when criterion | Merged test or decision | Coverage status |
|---|---|---|
| 1, fix plus failing test | Four-way context/removed and working/staged URL regression; documentation-host and second-credential controls | Proposed red/green |
| 2, fix plus failing test | Unstaged binary URL, staged-restored guard, block-boundary URL and clean binary | Proposed red/green |
| 3, fix plus failing test | Dangling commit and tree name; directory/newline/parity controls; malformed and both-width parser fixtures | Proposed red/green |
| 4, fix plus failing test | Index-only shared blob; clean duplicate; index-read failure/cap; registered-folder confinement | Proposed red/green |
| 5, fixed or reason | Secret-named Git symlink refuses; benign link passes; objects links remain refused | Proposed failing-first fix |
| 6, fixed or reason | 500-byte JWT crossing test demonstrates 256-to-1024 improvement; unbounded residual explicitly accepted | Partial fix; **NO TEST proving completeness** |
| 7, fixed or reason | Accept hostile loose-object shadowing as outside the accidental-secret/object-integrity contract; document residual in shortcut | **NO TEST**, acceptance |
| 8, fixed or reason | Accept quoted binary-path refusal because it prevents publication; parser repair deferred | **NO NEW TEST**, acceptance |
| 9, fixed or reason | Isolate second object-list reply and final HEAD reply; bind spy plus inert positional-reason control; mutation proofs | Proposed tests of existing protections |
| 10, fixed or reason | Accept absent empty paths file: reader treats absence as empty | **NO NEW TEST**, acceptance; existing local-only save coverage at 1791-1821 above |
| 11, fixed or reason | Accept conservative preservation of untracked/tracked generated-ignore state | **NO NEW TEST**, acceptance |
| 12, fixed or reason | Guide assertion distinguishes save from removal; shared block unchanged | Proposed failing-first docs check |
| Required pytest gate | `uv run pytest tests/worktree_cleanup tests/commands` | Not run; record actual skips |
| Required lint gate | `uv run ruff check` | Not run |
| Required formatting gate | `uv run ruff format --check src/ tests/` | Not run |

For item 9, the comparisons really are distinct: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:3147-3151` and 3180-3184. Assert the injected reply was consumed and earlier checks stayed unchanged; otherwise the wrong refusal could make the test pass.

### Regression risk

| Existing test surface and location | Required protection or update |
|---|---|
| `test_the_secret_check_finds_a_token_split_across_read_blocks`, `test_other_token_shapes_are_found`, ordinary-text control: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:482-546` | Keep default `file_has_secret` token-only; add a plain URL-bearing ordinary-note control and the longer crossing-token case. Existing short-token coverage cannot prove the larger tail. |
| `test_a_link_is_scanned_by_its_text_and_a_folder_is_skipped_without_raising`: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1010-1024`; folder `first_secret` regression at 1512-1514; `_scan_stream` block/pipe test at 1517-1529 | Preserve no-follow, dangling-link and non-regular behavior; test `urls=True` on link text separately from the token-only default. |
| Historical-name tests, clean packed-store test, unreadable-list and nested-shape tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1240-1265`, 1288-1302, 1445-1509 | Tree parsing must keep exact historical reasons and packed-store acceptance. Extend failing-command handler, not just its parameter list, for `ls-files`; observe the actual new call beside `indexed-objects`. |
| `test_a_link_under_objects_refuses_the_save` and `test_a_link_outside_objects_is_scanned_by_its_text_only`: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1372-1402` | Keep both existing outcomes while adding the secret-name branch. |
| `test_an_edit_next_to_an_existing_token_fixture_is_not_refused`, marker/header tests, binary deletion/token tests, added-URL tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py:1841-1935`, 1994-2020 | Context tokens still pass; added `example.invalid` URLs still refuse. The exemption must be context/removal-only. Preserve deleted-binary name-only behavior and staged-restored scanning. |
| `NESTED_READS`, added-flag rejection and registered-folder tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_runner.py:600-613`, 647-700, 729-745 | Add the exact cached-index shape to nested acceptance and worktree rejection. Do not add generic acceptance or widen other `ls-files` forms. |
| Prune test: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_verbs.py:1146-1165` | Replace kwargs-only capture; retain real removal expectations and add the inert positional-reason control. |
| Shared-rules parity: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/commands/test_worktrees_command.py:164-168` | Append clarification outside the shared block; add the focused guide assertion without rewriting the command mirror. |

The hybrid exemption needs additional negative probes for quote/backslash/parenthesis before a second `@`, plus positive quoted, port, query and fragment examples. Keep regex timing claims limited: B reports probes, not a full worst-case analysis.

## 4. Contested points

| ID | Your final position | Confidence 50-99 | Concrete wording the merged spec should use (25 words or fewer) |
|---|---|---:|---|
| S-003 | Move from C's three mandatory slices to B's ordered, reviewable commits | 94 | Separate behavior-preserving extractions from fixes; keep tests beside each fix and record observed red/green results, restoring every mutation before completion. |
| C-007 | A's shortcut location plus C's link controls | 97 | Fix secret-named links outside objects; retain benign-link acceptance and objects-link refusal. Accept crafted-object residuals explicitly in the existing shortcut comment. |
| C-008 | B's improvement test plus C's residual limit | 98 | Share one reader with a 1024-byte tail; test improvement beyond 256 bytes; explicitly accept unbounded-pattern misses rather than claiming completeness. |
| C-009 | Retain C acceptance, now supported by both other advocates | 96 | Accept quoted staged-binary path refusal because it fails closed; record quoting-parser repair as follow-up, not part of this security change. |
| C-010 | A/C deterministic replies and C spy control | 98 | Inject only the target comparison reply; assert consumption and exact refusal. Bind spy arguments with defaults; prove positional capture using an inert callable. |
| C-011 | A's precise blocking language plus C's guide test | 97 | Archive stops for rules 1-5 and a process inside under --as; idle-floor and pinning never block saving. Preserve the shared rules block. |
| X-006 | Retain C focused guide regression | 97 | Add one focused guide test covering both clarification locations; keep the existing shared-block parity assertion unchanged. |
| A-003 | Reject unconditional equivalence; use B's all-entry/newline correction with parity tests | 96 | Check every entry, directories included; test newline-bearing names and .env descendants against existing history behavior, not an assumed basename equivalence. |
| A-007 | Retain C qualification | 99 | Assert each fixture's hidden-name or payload preconditions; require observed failing-first runs on the baseline and passing runs after fixes. |

No tests, Git experiments or model inventory runs were executed here. Accepted long-token, crafted-object and quoted-path limits remain; fixture feasibility is inspected, not demonstrated.
