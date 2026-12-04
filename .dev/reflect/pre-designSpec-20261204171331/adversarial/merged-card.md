<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer 2, qa, opus class) -->
persona: merged (analyzer + qa)
model_class: haiku + opus
merged_from: reviewer-1 (haiku, analyzer, C 0.79), reviewer-2 (opus, qa, C 0.87); judge class sonnet

## Verdict
FAIL. One Blocking finding (F1): Task 7 has no "no id left, no read" step.

## Findings

### F1: Task 7 does not say to skip the batch read when no old ids remain
Grade: Blocking (Decision). If an implementer follows the text literally, a save with tracked edits but no changed binary still sends an empty id list to `cat-file --batch`. The runner refuses that, so every such save fails with "git cat-file could not be run". The existing phase-1 tests and the rewritten deletion test (`read == [["git","cat-file","--batch"]]`) fail on the first gate run. The sibling `_object_hit` already returns early in this case. The spec's "one call per save" says the same unconditionally, so the plan inherits the gap rather than creating it. Correcting the text changes Task 7's required behaviour, and the plan names the outcome that depends on it: the unchanged-tests gate at plan line 25 and the text-only save test kept at plan line 84. A gate that detects a defect does not lower its grade.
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
Grade: Medium. The spec's open items allow skipping the packed fixture with a recorded reason if it cannot run as described. Task 2 requires both the loose and packed cases to refuse and gives no fallback. Task 10 carries the same clause for the orphan-root fixture. The merged requirements list the packed behaviour as untested by any run, so an implementer whose packed case fails its precondition has no path the plan permits. Task 3's index-only fixture also depends on unverified git behaviour (`rev-list --indexed-objects` naming) and also has no skip clause. This is a real gap in substance, but nothing downstream rests on it.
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
Grade: Note. Task 3 states the runner accepts `ls-files -z --cached` "only in a registered nested folder" and refuses it "with an added flag". That holds only for the exact token order and for flags outside the generic table: the generic `ls-files` shape still accepts `--cached -z`, `-z --cached --others` or `-z --cached -- <paths>` in any folder, the worktree included. The existing check uses `--force`, which the generic table rejects, so the planned test passes; the claim is wider than the mechanism. No leak (it is a read), but MR's rationale "with it, `_check_git_save` refuses it outside a registered nested folder" is overstated.
Label: LOW
Location: scripts/worktree_cleanup.py:272-278 (generic table) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:61 (plan)
Evidence: scripts/worktree_cleanup.py:272-278 `"ls-files": (` / `frozenset({"-z", "--others", "--ignored", "--exclude-standard", "--cached"}),` / `0,` / `0,` / `True,`; :541 `nested = key in _NESTED_READ_TAILS` (exact tuple match); :490-495 (the generic table decides any other order); tests/worktree_cleanup/test_runner.py:736-737 `r.check_allowed(["git", *tail, "--force"], cwd=str(nested))`; plan :61 "refused in the worktree, in an unregistered folder, with no folder, and with an added flag".
Tag: Grounded
Recommended fix: None stated in the probe row; recorded as a Note only.
Source: invariant-probe INV-004

### F9: Two residuals of Task 7 and Tasks 2 and 3: unscanned HEAD blob bytes, and control bytes in printed names
Grade: Note. (a) With the repair, the gate `uv run pytest tests/worktree_cleanup tests/commands` stays green after Task 7, with one residual falsifier: `test_a_large_patch_and_a_large_bundle_are_saved_in_parts_that_join_back` modifies `big.dat`, so Task 7 newly reads its HEAD blob `filler(1)` (12,800 hashed bytes) under `_URL_CONTEXT_BYTES_RE`; those bytes were never URL-scanned before (they are shared, not a local commit). They are deterministic, so the test either always passes or always fails; the odds of a URL-password shape are well under 1 in 1,000. UNVERIFIED by run. (b) The Task 2 and Task 3 reasons strip only `\n` from a name part. A tree or index name holding `\r` or an escape byte passes into a reason that is printed to the terminal. This is the same precedent as the existing history reasons, so it is not a new class.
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

## Coverage adjudication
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
