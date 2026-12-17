# Reflect report (UC-1, pre-execution): plan vs design spec, issue 1168

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.83   # mean of the two blind-calibrated reviewer cards (0.79 and 0.87); the Tier 1 card scored 0.73
citations_total: 247
citations_revalidated: 199
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: sampled
citations_dropped_extrapolated: 0
evidence_validator_ran: true
zero_drop_flag: true   # 0 citations dropped; audit-logged so a meta-review can spot-check
coverage_degraded: parsed-sparse
```

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md` (13 tasks, 5 phases). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md`.
- After this review (workflow Wave 4R, surgical route): the reviewed package was archived as superseded at `.dev/tasks/archive/TASK-WF-designSpec-20261204-170618/`, and the plan with F1 repaired (one sentence and one acceptance bullet in Task 7) is `.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/TASK-WF-designSpec-20261204-175620.md`. The re-review of the repaired plan passed (F1 resolved, no new finding): `.dev/reflect/pre-designSpec-20261204171331/artifacts/rereview-1-card.md`. Line numbers cited below refer to the reviewed (archived) plan; the repaired plan differs only at its line 100 and one added bullet at line 105.
- Run directory: `.dev/reflect/pre-designSpec-20261204171331/`. Audit log: `.dev/reflect/pre-designSpec-20261204171331/audit.log`.

## Verdict

**FAIL: one Blocking finding (F1), three Medium (F2, F3, F4), five Notes (F5 to F9).** `finding_counts: {blocking: 1, label_high: 2, medium: 3, note: 5}`.

The plan covers the design: every one of the 13 delivery slices has its task in the spec's order, and the line anchors listed under "What I checked", plus the further anchors the evidence validator spot-checked (script 2316, 2403-2462, 2600-2608, 3600, 3603; test_archive.py 482-546, 763, 769, 1010, 1521, 1997-2020; test_verbs.py 1146-1165; test_worktrees_command.py 164-168), hold. The one Blocking finding is a missing step in Task 7: if Task 7 is implemented as written (an unconditional call), a save with no changed binary file sends an empty id list to the object reader, which the runner refuses, so a text-only save fails. The fix is one sentence (F1). Nothing else needs to change before implementation; F2 to F9 are recorded and not repaired in this pass.

## Coverage

- Pass 1 (requirement-id regex `R-`/`REQ-`/`SPEC-`/`T-`): 0 parsed requirements. The spec labels its requirements R1.1 to R9.1 (no hyphen) and keeps them in `merged-requirements.md`.
- Pass 2 (quote-pinned inference): 72 inferred rows.
- Match (containment, threshold 0.6, single task): 54 of 72 matched. `coverage_pct: null` (no parsed rows); `coverage_pct_union: 0.75`; `S_dev_density: 0.25`; `S_scope: 13`; `S_domains: 3` (code, tests, docs).
- `coverage_degraded: parsed-sparse` (inferred 72 greater than parsed 0): the Tier 1 stop was forbidden and the run went to Tier 2. Also rule 4 (`S_domains` 3) and rule 5 (`S_dev_density` above 0.20) would have escalated.
- The 18 unmapped rows are adjudicated below: all covered by a task or by the plan's Constraints section, except two partial gaps recorded as F3 (packed-fixture skip clause) and F5 (notes-and-output rule).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | It adds no command, no option, no file kind, no deletion, and one git read shape. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:19 | none (best 0.5 at Task 7; adjudicated, see below) |
| INF-002 | Gap 1 scans every hunk line kind and the hunk-header tail; gap 2 scans file bytes, never the base85 block of a binary patch. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:25 | containment (Task 4, 0.812) |
| INF-003 | Gap 3 parses tree objects out of the `cat-file --batch-all-objects` output already read; only gap 4 (`ls-files`) adds a read. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:26 | containment (Task 3, 0.733) |
| INF-004 | `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE`, `_URL_CREDENTIAL_BYTES_RE` stay byte-for-byte unchanged (R1.7). | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:27 | none (best 0.5 at Task 5; adjudicated, see below) |
| INF-005 | A scan that cannot read its input refuses; every reason names a path, patch, tree-entry part or index part, never matched text. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:28 | containment (Task 2, 0.625) |
| INF-006 | A refactor that moves code lands in its own behaviour-preserving commit. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:29 | none (best 0.286 at Task 3; adjudicated, see below) |
| INF-007 | a URL check on saved `.dev` and `.superclaude` files; reading names kept only in an index's resolve-undo extension; completeness for unbounded token shapes; a parser for git's quoted `diff --git` names. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:31 | none (best 0.318 at Task 9; adjudicated, see below) |
| INF-008 | so no scan may rewrite, trim or normalise what `_read_tracked` returns; this is why stripping hunk-header tails from the saved patch was rejected. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:63 | none (best 0.333 at Task 4; adjudicated, see below) |
| INF-009 | The one walker of a unified patch: yields `(kind, payload)` for every hunk line and header tail | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:73 | containment (Task 4, 0.909) |
| INF-010 | Decides whether the non-added hunk text of one patch holds a URL password outside a documentation host, or a header tail cut inside userinfo | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:74 | containment (Task 5, 0.765) |
| INF-011 | The context-only URL rule (P3), the cut-tail rule and the measured cut length | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:75 | containment (Task 5, 0.75) |
| INF-012 | Reads `index <old>..<new>` lines of a `--full-index` patch: path to blob id for the chosen side | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:76 | containment (Task 2, 0.667) |
| INF-013 | Reads the HEAD blob of every changed binary path in one `cat-file --batch` and applies the context URL rule | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:77 | containment (Task 7, 0.714) |
| INF-014 | Frames the output of `cat-file --batch[-all-objects]` into `(oid, type, start, stop)` records | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:78 | containment (Task 1, 0.909) |
| INF-015 | The one per-part name rule: split on `/` and newline, return the first part `SECRET_NAME_RE` matches | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:79 | containment (Task 2, 1.0) |
| INF-016 | Parses every tree object of a nested store and returns the first secret-named entry part; raises `ValueError` for an unreadable tree | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:80 | containment (Task 2, 0.929) |
| INF-017 | byte-identical output; direct test at `test_archive.py:1863-1865` | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:86 | containment (Task 4, 0.889) |
| INF-018 | the triple `(hit, readable, ids)`, including the partial `ids` on an unreadable list | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:88 | containment (Task 1, 1.0) |
| INF-019 | keyword-only `urls: bool = True`; `urls=False` skips the URL pattern | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:89 | containment (Task 8, 1.0) |
| INF-020 | keyword-only `urls: bool = False`; regular files delegate to `_scan_stream`; link branch kept | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:90 | containment (Task 8, 0.818) |
| INF-021 | three insertions: context scan after each patch's added-line check; `file_has_secret(..., urls=True)` in the unstaged-binary loop; `_old_binary_hit` after the staged-binary check | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:91 | containment (Task 5, 0.647) |
| INF-022 | one new read (`ls-files -z --cached`), the tree check and the index check, in a fixed order | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:92 | containment (Task 3, 0.667) |
| INF-023 | name check on a symlink outside `objects/` | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:93 | containment (Task 3, 0.75) |
| INF-024 | `--root` after `-m` | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:94 | containment (Task 10, 1.0) |
| INF-025 | one entry `("ls-files", ("-z", "--cached"))` | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:95 | containment (Task 3, 0.833) |
| INF-026 | comment only (the accepted residual) | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:96 | containment (Task 5, 0.667) |
| INF-027 | Inside a hunk a line whose first byte is `+`, space or `-` is yielded with that byte removed; every other line (file headers, `index`, mode lines, `GIT binary patch` base85 lines, the `\` no-newline marker) is skipped. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:108 | containment (Task 4, 0.895) |
| INF-028 | Never raises. Linear in `len(patch)`. Does not modify or return the patch itself, so the saved bytes are untouched. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:109 | none (best 0.455 at Task 4; adjudicated, see below) |
| INF-029 | True when `_URL_CONTEXT_BYTES_RE` matches the joined text, or when any header tail, one leading space removed, is at least `_HUNK_TAIL_CUT` bytes long and `_URL_CUT_TAIL_RE` matches it. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:113 | containment (Task 5, 0.938) |
| INF-030 | Added lines (`b"+"`) are never considered: they keep the strict rule in `_scan_tracked` (R1.4). | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:114 | none (best 0.583 at Task 5; adjudicated, see below) |
| INF-031 | Raises `_Refuse` with a path-only reason for: a binary path with no complete old id; output over the cap; an unreadable record list; a missing object; a set of ids read that differs from the set requested. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:121 | containment (Task 7, 0.9) |
| INF-032 | Skips all-zero ids and deduplicates ids; one `git cat-file --batch` call per save (existing worktree shape `_CAT_FILE_TAIL`). | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:122 | containment (Task 7, 0.8) |
| INF-033 | Raises `ValueError` where the old loop returned "not readable". `_git_object_hit` maps `ValueError` back to `(None, False, ids_so_far)`. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:126 | containment (Task 1, 0.917) |
| INF-034 | Entry grammar `mode SP name NUL id`; id width 20 or 32 from the length of the record's own header id (40 or 64 hex); any other length, a bad mode, a missing separator, an empty name, a name holding `/`, a truncated id or trailing bytes make the tree unreadable. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:131 | containment (Task 2, 0.964) |
| INF-035 | Checks every entry, directories (`40000`) and gitlinks (`160000`) included, with `_secret_name_part`. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:132 | containment (Task 2, 1.0) |
| INF-036 | One block reader (1 MiB blocks, 1024-byte tail) serves both. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:135 | containment (Task 8, 0.8) |
| INF-037 | `file_has_secret` still reads a symlink by its link text only and never opens its target | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:136 | containment (Task 8, 0.778) |
| INF-038 | Per patch, right after 2a: context lines, removed lines and header tails, context URL rule and cut-tail rule | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:148 | containment (Task 5, 0.667) |
| INF-039 | HEAD blob of every changed binary path of both patches via one `cat-file --batch`: context URL rule | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:151 | containment (Task 7, 0.846) |
| INF-040 | All git reads of a folder happen first, inside one `try`, so the checks see one consistent snapshot of the outputs; then the checks run in a fixed order. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:166 | none (best 0.467 at Task 2; adjudicated, see below) |
| INF-041 | the existing exact reasons for reachable paths (asserted at `test_archive.py:1250-1252` and `1263-1265`) must keep winning | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:185 | containment (Task 2, 0.714) |
| INF-042 | Adding `--root` makes a root commit list its files even when the user's `log.showRoot` is false. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:189 | none (best 0.583 at Task 10; adjudicated, see below) |
| INF-043 | Every reason names a path, a patch, a folder, a tree-entry part or an index part. None holds matched text. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:203 | containment (Task 2, 0.769) |
| INF-044 | possible secret in a context or removed line of {patch} | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:209 | containment (Task 5, 1.0) |
| INF-045 | possible secret in the HEAD version of {path} | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:210 | containment (Task 7, 1.0) |
| INF-046 | {folder} could not be scanned (a tree object could not be read) | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:215 | containment (Task 2, 1.0) |
| INF-047 | possible secret in {folder}: a secret-named path in its index ({part}) | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:216 | containment (Task 2, 1.0) |
| INF-048 | The documentation-host exemption lives in a **separate compiled pattern** used only for HEAD text (context and removed lines, header tails, old binary blobs) | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:227 | containment (Task 5, 0.667) |
| INF-049 | Old binary blobs through `cat-file --batch` and `_batch_objects` under the **context rule** | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:231 | containment (Task 7, 0.7) |
| INF-050 | `--root` on `_LOCAL_PATHS_TAIL` only | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:232 | containment (Task 10, 1.0) |
| INF-051 | One **per-part** name helper for tree entries and index paths | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:233 | containment (Task 2, 0.625) |
| INF-052 | **Fail closed** on any unreadable tree, id set or object | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:234 | containment (Task 2, 0.714) |
| INF-053 | Saved `.dev` and `.superclaude` files stay **name and token only** (accepted residual) | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:235 | containment (Task 9, 0.667) |
| INF-054 | `ls-files -z --cached` is **registered nested-only** | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:236 | containment (Task 3, 1.0) |
| INF-055 | Tree-parser cases are **no-git unit tests**; one real-git dangling fixture proves the gap | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:237 | containment (Task 2, 0.917) |
| INF-056 | Allowlist follows the constant; pinned lists in `test_runner.py` change in the same commit | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:250 | none (best 0.556 at Task 10; adjudicated, see below) |
| INF-057 | The docs change is two sentences in `docs/user-guide/commands.md` outside the shared rules block. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:254 | containment (Task 13, 0.909) |
| INF-058 | the 24-probe exemption table (and that the strict pattern is unchanged) | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:264 | containment (Task 5, 0.857) |
| INF-059 | gap 1 (four line placements, header tail, cut tail), section 5 (deleted and modified binaries), gap 2 (in-block and across a 1 MiB edge), the root-commit hole | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:265 | none (best 0.476 at Task 9; adjudicated, see below) |
| INF-060 | Gap 3 (commit, tree, packed variant) and gap 4 (two names and a newline name) refuse by the exact reason, and no evidence clone exists | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:266 | containment (Task 2, 0.706) |
| INF-061 | The new shape is accepted only in a registered nested folder; the changed tail follows the constant | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:267 | none (best 0.5 at Task 3; adjudicated, see below) |
| INF-062 | Item 9: each test fails when the guarded line is removed; the prune spy is bound by signature | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:268 | containment (Task 12, 0.909) |
| INF-063 | assert the fixture's precondition inside the test; compare the whole reason string; assert the secret is absent from the reason (and from notes and output for nested cases); pair every red test with a control that saves; observe each red test failing on the parent commit and record the names in the pull request body. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:270 | none (best 0.5 at Task 2; adjudicated, see below) |
| INF-064 | the deletion test's no-read assertion; the shape lists in `test_runner.py` (`WORKTREE_READS`, `NESTED_READS`, the refused list); `test_a_failing_scan_command_refuses_the_save` (new `ls-files` case and handler condition); `test_nested_scans_run_only_through_the_registered_nested_shapes` (one assertion); the prune spy extraction. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:272 | containment (Task 3, 0.64) |
| INF-065 | docs lines 654 and 657, one guide test | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:292 | none (best 0.429 at Task 2; adjudicated, see below) |
| INF-066 | Commit 8 changes behaviour (the tail grows from 256 to 1024 bytes), so it is a fix with its own test, not a refactor. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:294 | none (best 0.583 at Task 8; adjudicated, see below) |
| INF-067 | Dependencies between commits: 2 needs 1 (`_batch_objects`); 3 needs 2 (`_secret_name_part`); 5 needs 4 (`_hunk_lines`); 7 needs 1 and 6 (`_batch_objects`, `_index_blob_ids`); 9 needs 8 (gap 2 calls the new `urls` keyword). | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:294 | none (best 0.364 at Task 2; adjudicated, see below) |
| INF-068 | Name the defaults in a one-line comment at each definition. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:319 | containment (Task 5, 0.667) |
| INF-069 | `--root` must sit in the same position, after `-m`, in the constant, in `WORKTREE_READS`, and in the "registered tail plus one flag" entry of the refused list | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:321 | containment (Task 10, 0.857) |
| INF-070 | Keep 3009 unchanged; do not "unify" it in this change. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:323 | containment (Task 2, 0.6) |
| INF-071 | At implementation time: measure the hunk-header cut length and set `_HUNK_TAIL_CUT`; confirm the orphan-root and packed fixtures run as described (otherwise skip with the recorded reason); record each red run in the pull request body. | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:338 | none (best 0.44 at Task 5; adjudicated, see below) |
| INF-072 | No `--force`, no `git branch -D`, no new file deletion; reasons name a path, patch, entry part or index part only; one new git read shape, registered nested-only, plus one changed tail; nothing outside the save step, its tests and two documentation lines changes | .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:340 | none (best 0.533 at Task 5; adjudicated, see below) |

Postscript: no inferred row was dropped at emission after correction (two rows were first cited one line too low and were re-cited, which is recorded in the audit log).

## Findings (merged card, adversarial debate)

### F1: Task 7 does not say to skip the batch read when no old ids remain
Grade: Blocking (Decision). If an implementer follows the text literally, a save with tracked edits but no changed binary still sends an empty id list to `cat-file --batch`. The runner refuses that, so every such save fails with "git cat-file could not be run". The existing text-only phase-1 tests, such as `test_an_edit_next_to_an_existing_token_fixture_is_not_refused`, fail on the first gate run (the rewritten deletion test does not: its fixture deletes two binaries whose HEAD ids are not zero, so it sends one non-empty read). The sibling `_object_hit` already returns early in this case. The spec's "one call per save" says the same unconditionally, so the plan inherits the gap rather than creating it. Correcting the text changes Task 7's required behaviour, and the plan names the outcome that depends on it: the unchanged-tests gate at plan line 25 and the text-only save test kept at plan line 84. A gate that detects a defect does not lower its grade.
Label: HIGH
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:122 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:100 (plan)
Evidence: spec:122 "Skips all-zero ids and deduplicates ids; one `git cat-file --batch` call per save". Plan:100 "skip all-zero ids and deduplicate, read the ids in one `_read(runner, worktree, ["cat-file", *_CAT_FILE_TAIL], stdin)` call". scripts/worktree_cleanup.py:533-536 `if not stdin: raise RefusedCommand(...)`. Lines 603-606: an empty id list raises "git cat-file input is not object ids". Lines 2897-2898: `except RefusedCommand: raise _Refuse(f"git {args[0]} could not be run")`. Lines 2957-2958: `_object_hit` has `if not ids: return None`. Also: Task 7 says "after the staged-binary check ... call it over the working and staged patches". The runner requires input at scripts/worktree_cleanup.py:533-549: `if not stdin: raise RefusedCommand(...)`, followed by `_check_object_ids(need_input())`. Its validator also rejects an empty id list at lines 603-606. The existing text-only acceptance test requires `isinstance(work, wc.UnsharedWork)` at tests/worktree_cleanup/test_archive.py:1841-1849.
Tag: Grounded
Recommended fix: In the plan, Task 7 paragraph (line 100), add: after the all-zero skip and de-duplication, read nothing and return None when no id remains (as `_object_hit` does at 2957-2958). Key it on the id set left, not on the binary path list. Add a control test "a staged new binary only is saved" (old id all zeros). To verify, `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` must still pass after Task 7.
Source: variant-2 F1 + variant-1 F2 (+ INV-001)

### F2: Task 5's "126 labels before `.test`" probe is a 256-character name, so the stated DNS bound is false
Grade: Medium. The required probe "126 labels before `.test`" is a 256-character name (126 one-character labels, 126 dots, `test`), so the promised comment "names beyond the DNS limit are not exempt" and the phrase "253 characters, 126 labels before the last one" are false. No probe result or required behaviour changes, so it is not Blocking. The largest DNS-valid label counts are 124 before `.test`, 123 before `.example` or `.invalid`, 122 before `.localhost` and 121 before `example.com`. No security effect, because every exempt name ends in a reserved name.
Label: MEDIUM
Location: .dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md:94-98 (normative pattern) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:79 (plan)
Evidence: The plan requires "the `shortcut:` comment above the pattern states that names beyond the DNS limit are not exempt" and, in the same paragraph, "a name of 126 labels before `.test` is not refused". Plan:79 "replace the repeat `{0,8}` by `{0,125}` so any documentation name up to the DNS limit (253 characters, 126 labels before the last one) is exempt". Even using one-character labels, that name is 256 characters: 126 label characters, 126 dots and four suffix characters. The source pattern bounds individual labels with `[a-z0-9-]{1,63}`, but contains no total-host-length check. MR:96-97 `r"|(?:[a-z0-9-]{1,63}\.){0,8}[a-z0-9-]{1,63}\.(?:example\|invalid\|test\|localhost)"` / `r"\|(?:[a-z0-9-]{1,63}\.){0,8}example\.(?:com\|net\|org))"`.
Tag: Grounded
Recommended fix: Correct the phrase and the comment to say the bound is a cap, not an exact DNS check, or choose the repeat count from the DNS limit. Verify by checking each probe's complete host length against its expected exemption result.
Source: variant-1 F1 (+ INV-005)

### F3: Task 2's packed-store fixture and Task 3's index-only fixture have no skip-with-reason fallback
Grade: Medium. The spec's open items allow skipping the packed fixture with a recorded reason if it cannot run as described. Task 2 requires both the loose and packed cases to refuse and gives no fallback. Task 10 carries the same clause for the orphan-root fixture. The merged requirements list the packed behaviour as untested by any run, so an implementer whose packed case fails its precondition has no path the plan permits. Task 3's index-only fixture also depends on unverified git behaviour (`rev-list --indexed-objects` naming) and also has no skip clause. This is a real gap in substance, but nothing downstream rests on it. (The Task 3 half is the reviewers' extension: the spec's open item names only the orphan-root and packed fixtures, and the probe itself calls the Task 3 risk "likely safe".)
Label: LOW
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:338 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:47 (plan)
Evidence: spec:338 "confirm the orphan-root and packed fixtures run as described (otherwise skip with the recorded reason)". Plan:47 "(loose and packed) is refused with the exact reason above". Plan:138 (Task 10 only) "the test is skipped with the recorded reason". merged-requirements.md:505 "That `cat-file --batch-all-objects` lists unreachable trees kept only in a pack (the `commit-packed` fixture checks it)" (under UNVERIFIED). For Task 3: merged-requirements.md:508 "whether `rev-list --indexed-objects` names a cache-tree path after `update-index --add` (preconditions check it)". Task 3's red test depends on `rev-list --objects --all --reflog --indexed-objects` naming the shared blob `a.txt` and not the index-only name. If the git in use names it otherwise, the existing history check refuses first with the "in its history" reason, the precondition assertion fails, and the gate turns red. Likely safe, because `a.txt` sorts first, but the reasoning about git's ordering is from memory.
Tag: Grounded
Recommended fix: Add a Task 2 acceptance bullet mirroring plan:138: if the `commit-packed` precondition fails on the CI git, skip that case with the recorded reason and state it in the pull request description. Add the same skip-with-recorded-reason bullet to Task 3 acceptance.
Source: variant-2 F2 (+ INV-010)

### F4: A staged symlink-to-binary type change is never content-scanned (pre-existing, follow-up)
Grade: Medium (follow-up, not a defect of the plan; an unverified safety claim stays open for verification). It is pre-existing and outside the plan's stated scope: Task 6 keeps `_new_blob_ids` unchanged by design. It is unconfirmed against real git. Both reviewers missed it. Git splits a file-to-symlink or symlink-to-file type change into a deletion section and a creation section with the same path. `_new_blob_ids` keeps the first `index` line per path, which is the deletion, so the new id is all zeros and `_staged_binary_hit` skips it as a "staged deletion". Steps: a tracked symlink, a token-bearing binary file staged in its place, then the working copy put back to the symlink. The unstaged check sees no change, the staged binary blob is never read, and its base85 bytes go into the saved staged patch unscanned.
Label: HIGH
Location: scripts/worktree_cleanup.py:2993-2996 and scripts/worktree_cleanup.py:3010-3013 (code), .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:92 (plan)
Evidence: scripts/worktree_cleanup.py:2993-2996 `elif path is not None and path not in out and line.startswith(b"index "):` / `out[path] = ids[1]...` (first section wins); :3010-3013 `if set(blob) <= { "0" }: # a staged deletion: its name was checked, it is never read` / `continue`; plan :92 "`_new_blob_ids` returns the same dictionary as before for every input". Task 7 (side 0) is not affected: the first section's old id is the HEAD blob. The git split behaviour is from memory of git's `diff.c` (`run_diff`: "a filepair that changes between file and symlink needs to be split into deletion and creation") and is UNVERIFIED by run.
Tag: Grounded (code lines); [INFERRED] (git split behaviour)
Recommended fix: One real-git run to confirm, then a follow-up issue. It belongs in a follow-up issue, not in this plan's fix list, unless the owner widens the scope.
Source: invariant-probe INV-013

### F5: The "secret absent from notes and output for nested cases" rule is not carried
Grade: Note. The plan's constraint covers only the reason text. The spec's test rule also asks nested refusals to check notes and captured output. The merged requirements make that conditional on the fixture holding secret-shaped content, and none of the plan's nested fixtures does: gap 3 uses `plain`, gap 4 reuses `hello`, item 5 links to `plain-target`. So no test outcome changes. This is a form-level traceability gap.
Label: LOW
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:270 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:23 (plan)
Evidence: spec:270 "assert the secret is absent from the reason (and from notes and output for nested cases)". Plan:23 "Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text." merged-requirements.md:334 "where the fixture holds secret-shaped content, that it is absent from `case.notes` and captured output".
Tag: Grounded
Recommended fix: Add one sentence to the plan Constraints pointing at MR section 12 (test policy) as binding on every task's tests.
Source: variant-2 F3

### F6: Tasks trace to requirements by MR section, never by requirement id
Grade: Note. The spec ties components to R1.1 to R9.1, while the plan's tasks cite "MR section N". No mechanical requirement-to-task check is possible, but the content is carried.
Label: LOW
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:73 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:20 (plan)
Evidence: spec:73 "`_hunk_lines(patch)` ... | R1.1, R1.8". Plan:20 "MR in the tasks below means `.dev/brainstorms/.../merged-requirements.md`".
Tag: Grounded
Recommended fix: Optionally add the R-ids to each task's opening line.
Source: variant-2 F4

### F7: Task 2's "ten cases of MR section 7" omit the name-holding-`/` unreadable condition
Grade: Note. Task 2 says the unreadable-tree unit tests cover "the ten cases of MR section 7", and its acceptance criterion says they cover "every unreadable case". The grammar in the same task, and MR's contract, have an eleventh condition, "a name holding `/`", that none of the ten cases tests. An implementer can leave out the `/` rule and every listed test still passes. Low impact: such a name is still split on `/` by `_secret_name_part`, so a secret part is still found.
Label: LOW
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:44 (plan) and .dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md:236 (MR)
Evidence: Plan :44 "empty name, name with `/`, truncated id or trailing bytes is unreadable" and "unreadable trees (the ten cases of MR section 7)"; plan :49 "the parser unit tests cover both id widths and every unreadable case"; MR :236 "an empty name or a name holding `/`"; MR :247 lists exactly ten inputs (`b"abcde"`, no NUL, `10x644`, empty mode, `1006440`, empty name, 10-byte id, trailing `10`, 64-hex header over 20 bytes, 50-hex header), none with `/` in the name.
Tag: Grounded
Recommended fix: None stated in the probe row; recorded as a Note only.
Source: invariant-probe INV-006

### F8: The claim that the runner accepts `ls-files -z --cached` only in a registered nested folder is wider than the mechanism
Grade: Note. Task 3 states the runner accepts `ls-files -z --cached` "only in a registered nested folder" and refuses it "with an added flag". That holds only for the exact token order and for flags outside the generic table: the generic `ls-files` shape still accepts `--cached -z`, `-z --cached --others` or `-z --cached -- <paths>` in any folder, the worktree included. The existing check uses `--force`, which the generic table rejects, so the planned test passes; the claim is wider than the mechanism. No leak (it is a read), but MR's rationale "with it, `_check_git_save` refuses it outside a registered nested folder" is overstated (merged-requirements.md:312).
Label: LOW
Location: scripts/worktree_cleanup.py:272-278 (generic table) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:61 (plan)
Evidence: scripts/worktree_cleanup.py:272-278 `"ls-files": (` / `frozenset({"-z", "--others", "--ignored", "--exclude-standard", "--cached"}),` / `0,` / `0,` / `True,`; :541 `nested = key in _NESTED_READ_TAILS` (exact tuple match); :490-495 (the generic table decides any other order); tests/worktree_cleanup/test_runner.py:736-737 `r.check_allowed(["git", *tail, "--force"], cwd=str(nested))`; plan :61 "refused in the worktree, in an unregistered folder, with no folder, and with an added flag".
Tag: Grounded
Recommended fix: None stated in the probe row; recorded as a Note only.
Source: invariant-probe INV-004

### F9: Two residuals of Task 7 and Tasks 2 and 3: unscanned HEAD blob bytes, and control bytes in printed names
Grade: Note. (a) With the repair, the gate `uv run pytest tests/worktree_cleanup tests/commands` stays green after Task 7, with one residual falsifier: `test_a_large_patch_and_a_large_bundle_are_saved_in_parts_that_join_back` modifies `big.dat`, so Task 7 newly reads its HEAD blob `filler(1)` (12,801 bytes) under `_URL_CONTEXT_BYTES_RE`; those bytes were never URL-scanned before (they are shared, not a local commit). They are deterministic, so the test either always passes or always fails; the odds of a URL-password shape are well under 1 in 1,000. UNVERIFIED by run. (b) The Task 2 and Task 3 reasons strip only `\n` from a name part. A tree or index name holding `\r` or an escape byte passes into a reason that is printed to the terminal. This is the same precedent as the existing history reasons, so it is not a new class.
Label: LOW
Location: tests/worktree_cleanup/test_archive.py:1919-1920 (residual a) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:44 (residual b)
Evidence: (a) tests/worktree_cleanup/test_archive.py:1919-1920 `read = [c.argv for c in case.runner.commands if c.argv[1] == "cat-file"]` / `assert read == []` (the only read-list pin, edited by plan :100); tests/worktree_cleanup/test_runner.py:591-592 `WORKTREE_WITH_INPUT = [` / `["cat-file", "--batch"],`; test_archive.py:1631 `"""Deterministic bytes that do not compress and hold no token shape."""` (no URL claim); :1653 `"big.dat": filler(1),`; :2152 `(case.path / "big.dat").write_bytes(filler(3))`. Grep of `tests/worktree_cleanup` for `cat-file` finds no other worktree read-list assertion (:1445, :1505, :1601 are nested-scan tests). (b) Plan :44 "split on `/` and on newline"; MR :226 "R3.4 ... always a single line holding no raw newline"; scripts/worktree_cleanup.py:2688 `return f"possible secret in {name}: a secret-named path in its history ({path})"` (the raw path, the same precedent).
Tag: Grounded (file reads); the bytes claim in (a) is UNVERIFIED by run
Recommended fix: None stated in the probe rows; recorded as a Note only.
Source: invariant-probe INV-002 + INV-009

**What I checked and found correct (Grounded):**
- All script anchors the plan names exist in `scripts/worktree_cleanup.py`: lines 303-306, 341-347, 541-546, 2556-2582, 2625-2696, 2715-2720, 2934-2949, 2973-2997, 3009, 3019-3045, 3149, 3182, 3894-3902 (`reason` is the 8th parameter), 4655-4658, 4826 and 4833-4848.
- The strings Task 13's test asserts are in the script: `in use: the process scan failed` (1990) and `d.rule is not None and d.rule < 6` (4826).
- The docs anchors are now at docs/user-guide/commands.md:661 and :664, which the plan correctly moved from the spec's 654 and 657.
- `RULES_UNDER_AS` ends with the anchor sentence (tests/commands/test_worktrees_command.py:42).
- The test-file anchors match: test_runner.py 566-589, 600-613, 647-695 and 663-675; test_archive.py 1102, 1112, 1446, 1450, 1479, 1501, 1638-1693 and 1910.

Not checked: whether the review-1206 findings the plan says override MR were actually accepted, and the regex timing claim (the plan only records a measurement).

## Coverage adjudication of the unmapped rows
- INF-001: covered by the plan Constraints. Plan:19 "Nothing else changes."; :22 "no new file deletion in production code"; :26 "One new git read shape ... no other git command or shape is added."
- INF-004: covered by Task 5. Plan:79 "Leave `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE` and `_URL_CREDENTIAL_BYTES_RE` (2434-2438) unchanged".
- INF-006: covered by the plan Constraints. Plan:24 "Each task lands as its own commit in task order. An extraction task is behaviour-preserving".
- INF-007: not a requirement on the plan; it is the out-of-scope list. The one residual with a code trace is carried by Task 9 (plan:122 "`# shortcut: saved .dev and .superclaude files get name and token checks only`"), and the follow-ups by plan:27.
- INF-008: covered by Task 4. Plan:68 "never changes or returns the patch bytes".
- INF-028: covered by Task 4. Plan:68 "It never raises, is linear, and never changes or returns the patch bytes."
- INF-030: covered by Task 5. Plan:79 "added lines keep the strict pattern".
- INF-040: covered by Task 3. Plan:56 "inside the existing `try` (2649-2671), add `runner.run([\"git\", \"ls-files\", ...`".
- INF-042: covered by Task 10. Plan:136 "With `log.showRoot=false`, a local orphan root commit that hides `secrets.json` ... is refused".
- INF-056: covered by Task 10 plus the one-commit-per-task rule. Plan:133 "Edit `tests/worktree_cleanup/test_runner.py`: insert `\"--root\"` after `\"-m\"`", with plan:24.
- INF-059: covered by Task 5 (plan:79 "context and removed placement for working and staged patches, the header-tail test, the cut-tail test"), Task 7 (plan:100 "deleted-working, deleted-staged and modified-working"), Task 9 (plan:122 "in-block and across the 1 MiB edge") and Task 10 (plan:133).
- INF-061: covered by Task 3, plan:61 "accepted there, refused in the worktree, in an unregistered folder, with no folder, and with an added flag", and Task 10, plan:137 "The allowlist accepts the new `log` tail".
- INF-063 (the "rules every test follows" row): mostly covered:
  - Preconditions: plan:44, :59 and :82 "each red test asserts its precondition in-test".
  - Red run on the parent commit: plan:24.
  - Reason holds no matched text: plan:23.
  - Controls: plan:60, :104, :126 and :145.
  - The notes-and-output part is a gap, graded Note (F5).
- INF-065: covered by Task 13. Plan:162 "the `--as <label>` row ... (currently line 661 ...) and the eight-rules paragraph (currently line 664 ...); find both by their text".
- INF-066: covered by Task 8. Plan:114 "The new test fails on the parent commit for `file_has_secret` ... (`./artifacts/t8-red.log`)".
- INF-067: covered by the Depends-on lines. Plan:42 "Depends on: Task 1", :54 "Depends on: Task 2", :77 "Depends on: Task 4", :98 "Depends on: Task 1, Task 5, Task 6", :120 "Depends on: Task 8".
- INF-071: mostly covered:
  - Cut length: plan:79 "Set `_HUNK_TAIL_CUT` to the length the measuring test observes".
  - Orphan-root skip: plan:138.
  - Red runs into the pull request: plan:27.
  - The packed-fixture skip is a gap, graded Medium (F3).
- INF-072: covered by the plan Constraints. Plan:22 "No `--force`, no `git branch -D`, no new file deletion"; :23 reasons; :26 shapes; :19 scope.
- Variant 1's adjudications of INF-008, INF-028, INF-030, INF-040 and INF-042 agree with the rows above (Task 4, Task 4, Task 5, Task 3, Task 10).

## Review process

| Step | Result |
|---|---|
| Tier 1 card (orchestrator, sonnet) | 3 Note findings; blind calibration C = 0.73, "escalate" (`.dev/reflect/pre-designSpec-20261204171331/artifacts/t1-calibration.yaml`) |
| Tier decision | Tier 2 forced by `coverage_degraded: parsed-sparse` (`.dev/reflect/pre-designSpec-20261204171331/artifacts/tier_decision.yaml`) |
| Reviewers | reviewer 1 analyzer (haiku class, FAIL, 2 Blocking), reviewer 2 qa (opus class, PASS, 2 Medium and 2 Note); the executor class (sonnet) was excluded from the reviewer pool |
| Calibration | independent sonnet calibrators: reviewer 1 C = 0.79, reviewer 2 C = 0.87 (`.dev/reflect/pre-designSpec-20261204171331/artifacts/reviewer-calibration.yaml`); calibrator_diversity: full; executor and calibrator share the sonnet class |
| Evidence validator (final gate) | independent, sonnet class: scope A about 175 of 175 citations re-read, 0 dropped; 24 of 72 inferred rows sampled, 0 dropped; 5 overstated claims corrected in the text |
| Adversarial merge | Mode A, 2 rounds: 9 of 14 points agreed after Round 1, 14 of 14 after Round 2; Round 2.5 invariant probe: 17 checks, 7 UNADDRESSED (1 HIGH, 1 MEDIUM, 5 LOW); base variant 2; artifacts under `.dev/reflect/pre-designSpec-20261204171331/adversarial/` |
| Disagreements resolved | Task 7 grade (Medium at first, Blocking after Round 2, both advocates agree); Task 5 error (Blocking at first, Medium after Round 2, both agree) |
| Degraded components | `t2_model_class_diversity: degraded` (2 reviewers), `t2_vendor_diversity: single`, executor and calibrator class collision |

## Corrections after the evidence check

The evidence validator (sonnet class, independent) re-read about 175 citations of the findings, adjudication, checked-anchor list and recommendations, and 24 of 72 inferred rows (every third), and dropped none. It flagged wording that went beyond the evidence; these are corrected in the text above:

1. F1 said the rewritten deletion test fails on the first gate run. It does not (non-zero HEAD ids, one non-empty read); the text-only phase-1 tests are the ones that fail.
2. "Every text-only save would fail" holds only if Task 7's call is unconditional. Task 7 says to call after the staged-binary check, which sits under `if binary_s:` (script:3042); the empty-list refusal is real (script:534-535, 603-606). The Blocking grade stands because the plan does not say to guard it (the debate's shared assumption A-001), and the repair is one sentence.
3. The Task 3 half of F3 is an extension of the spec's open item, not a plan-versus-spec gap.
4. The Verdict sentence on line anchors was broader than the evidence listed; it now names what was checked.
5. F4 rests on a git behaviour that was not run; its recommendation is verification only.
Form-only slips fixed: `filler(1)` is 12,801 bytes, and the MR rationale quoted in F8 is at merged-requirements.md:312.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 247` = 0.00 (1 / 247 = 0.004)

## Recommendations

### Recommendation R-001: Add the empty-id-set rule and its control test to Task 7
- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md (the Task 7 paragraph, line 100)
- **Change:** After the all-zero skip and de-duplication, read nothing and return None when no id remains (as `_object_hit` does at `scripts/worktree_cleanup.py:2957-2958`); key it on the id set left, not on the binary path list; add the control test "a staged new binary only is saved" (old id all zeros) to Task 7's tests and acceptance.
- **Verifier:** the Task 7 paragraph contains the rule and the control; at implementation, `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` and the new control pass after Task 7.
- **Linked finding(s):** F1
- **Priority:** P0

### Recommendation R-002: Correct the Task 5 length statement and comment
- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md (Task 5 paragraph, line 79)
- **Change:** Replace "253 characters, 126 labels before the last one" and the promised comment "names beyond the DNS limit are not exempt" with a statement that the repeat bound is a cap, or choose the repeat count from the DNS limit.
- **Verifier:** each probe's complete host length matches its stated exemption result.
- **Linked finding(s):** F2
- **Priority:** P1

### Recommendation R-003: Add skip-with-recorded-reason bullets to Task 2 and Task 3
- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md (Task 2 acceptance near line 47, Task 3 acceptance near line 59)
- **Change:** Mirror the Task 10 bullet at line 138 for the `commit-packed` fixture and the index-only fixture.
- **Verifier:** both acceptance lists carry the skip clause.
- **Linked finding(s):** F3
- **Priority:** P1

### Recommendation R-004: Verify the symlink-to-binary gap with real git, then file a follow-up
- **File:** `scripts/worktree_cleanup.py` (`_new_blob_ids` 2973-2997, `_staged_binary_hit` 3000-3016)
- **Change:** none in this plan (verification only: the finding rests on a git behaviour that was not run). Run one real-git check of a tracked symlink replaced by a staged token-bearing binary; if confirmed, open a follow-up issue.
- **Verifier:** the real-git run shows whether the staged binary blob is read.
- **Linked finding(s):** F4
- **Priority:** P1

### Recommendation R-005: Optional wording and note fixes
- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md (Constraints and Tasks 2 and 3)
- **Change:** Point the Constraints at MR section 12 for the notes-and-output rule (F5), optionally add requirement ids to the task lines (F6), add the name-holding-slash case to Task 2's unreadable cases (F7), narrow the `ls-files` nested-only claim (F8).
- **Verifier:** re-read of the named lines.
- **Linked finding(s):** F5, F6, F7, F8, F9
- **Priority:** P2

## Follow-up candidates (Medium findings, for the coordinator)

F2, F3 and F4 are Medium. A Medium finding never fails a review and is not repaired here. F4 is outside this plan and needs a real-git check first.
