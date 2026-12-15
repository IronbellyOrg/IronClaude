# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (sonnet:analyzer), file `variant-2-sonnet-analyzer.md` (selected in `base-selection.md` after the owner's size correction; before the correction the tiebreaker had selected V1)
- Incorporating strengths from: Variant 1 (opus:architect), Variant 3 (haiku:backend), the Round 2.5 invariant probe (`invariant-probe.md`), and the owner's size correction (coordinator message, 14 Dec 2026, 5:50 PM Central)
- Planned changes: 20
- Risk level: Medium overall (most changes replace a few lines in place; Changes 2, 6, 9 and 18 rewrite whole paragraphs of the base)
- Output: `<output>/merged-output.md` = `/home/coder/workspaces/worktrees/IronClaude/release-prep-docs-sync/.dev/brainstorms/20261214-prep-nests-post-release/adversarial/merged-output.md`
- Shape rules for the merge: keep the base's 12 numbered H2 sections and their order; section 12 must be titled "12. Assumed answers the owner may flip" and the document must END with that table; every section or significant block carries a provenance comment (`<!-- Source: ... -->`); keep the base's claim tags `[V]`/`[I]`/`[U]`; plain English, no em or en dashes; no line budget anywhere (owner correction).
- Names used in the merged text (fixed here so the executor does not invent new ones): stop code `E-SYNC`; parameters `DOCS_SYNC` and `PR_OPEN` in a prep section named "Shared skill parameters"; manifest fields `anchor_commit`, `anchor_kind` (`commit` or `tag`), `previous_anchor_commit`; docs commit subject `docs(release): sync the docs of X.Y.Z`.

## Planned Changes

### Change 1: Owner size correction: remove every line budget (from the owner)
- **Source**: owner coordinator correction (14 Dec 2026, 5:50 PM Central); diff-analysis C-014 and C-024 re-scored
- **Target**: Base §1 summary item 5, §5 ("Planned size 76", "70, exactly at the cap", the "Lines" column of the prep edit table), §6 subsection "Plan to go from 350 to at most 127 lines (no new file)" and its table, §6 command paragraph ("about 97 lines"), §10 new-test assertion (1) (127 and 100 caps), §10 "What is cut" first bullet (232 lines), §12 risk R5 (restructure + replace)
- **Rationale**: the owner struck all size limits; the 127, 100, 80 and 70 figures were a shape example, not a rule (C-014 re-scored to NONE, C-024 re-scored, transcript Scoring Matrix)
- **Integration point**: replace the §6 line-plan subsection with one paragraph, word for word: "Whether to move text out of the post-release SKILL.md is judged on what the change needs (the tag-free anchor, the warnings, the baseline), not on line counts; keep the installed file list pinned at `tests/unit/test_cli_install.py:217-222` unless a file is really needed." Add after it: the change edits the anchor, warning, baseline, install-anchor and field text in place; any text that does move keeps the literal `<!-- SC:POST-RELEASE:RUN` and `<!-- SC:POST-RELEASE:RESULT` markers in the skill (`post_release_command_contract.yaml:89`). In §5 drop all line counts. In §10 add a row: `tests/skills/test_release_prep_protocol.py:56-57` ("at most 80 lines") and `tests/commands/test_release_prep_command.py:66-67` ("at most 70 lines") are removed (or relaxed, a flip row), because the owner struck the rule; drop assertion (1) of the new test. Delete R5. "Minimal and surgical" stays, judged on what the change needs.
- **Risk**: Medium: touches four sections; nothing else depends on the numbers

### Change 2: `PR_OPEN` next to `DOCS_SYNC` (from Variant 1)
- **Source**: Variant 1, §4 Parameters table and §5 prep table rows for lines 16 and 27
- **Target**: Base §4 parameter table (append a row), §4 "Why this keeps the Waves test green" paragraph (replace), §5 prep edit table (append rows)
- **Rationale**: C-004 (V1, 95%) and X-005 (V1, 97%); REQ-1374006 "Nested skill choices use shared parameters with defaults, not fixed names" (`.dev/issues/1374/issue-summary.md:74`); the V2 advocate conceded in Round 2
- **Integration point**: parameter table row `PR_OPEN` | `/sc:pr-submit --monitor 3` | the command Wave 3 runs to open the prep PR. Prep lines 16 and 27 name `PR_OPEN` instead of `/sc:pr-submit`. Replace the "keeps the Waves test green" paragraph with: the first assertion of `tests/skills/test_release_prep_protocol.py:90-95` (line 91) becomes `set()`, because the Waves name parameters only; the second assertion stays. Add a flip row (only `DOCS_SYNC` becomes a parameter).
- **Risk**: Low: one row, two words in prep, one test assertion

### Change 3: The call shape, the standing authorization and no plan package (from Variant 1, the debate and the probe)
- **Source**: Variant 1 §4 (`--output`); V2 Round 2 item 1 (standing authorization, post-release `SKILL.md:336`); probe INV-011
- **Target**: Base §4 `DOCS_SYNC_ARGS` row and the callee paragraph (replace)
- **Rationale**: C-005 (HYBRID V1+V2, 85%), A-001 (88%), U-002 (`--output` closes the `.dev/releases/current/` fallback at post-release `SKILL.md:219` and the directory question at `:221`), INV-011 (a `TASK-WF` package made by the sync's writers would make pr-submit's plan gate refuse the PR, pr-submit `SKILL.md:307`)
- **Integration point**: `DOCS_SYNC_ARGS` = `v<X.Y.Z> --anchor <anchor> --output docs/testing/vX.Y.Z/ --protect <the five paths>`. Drop `--install defer` (Change 6). Remove the sentence "The value `none` skips the step" (V2 advocate conceded). The call line says the prep run is the sync's standing authorization and the sync asks nothing. The callee's half, written in the post-release text (not in prep, so prep still describes no internals): on the `--anchor` route the sync writes directly (scan, consolidate, write, post-release `SKILL.md:159`) and creates no task package under `.dev/tasks/`; `--protect` paths are read-only and a needed change there is recorded as a gap. Prep reads back only `status` and `report_path`.
- **Risk**: Medium: changes the interface table both sides read

### Change 4: Anchor found by subject, not by `HEAD` (from the probe)
- **Source**: probe INV-001
- **Target**: Base §2 "How it is resolved" paragraph and the §4 call-point text block (replace the first line)
- **Rationale**: on a rerun (prep `SKILL.md:45` sends a run with no PR back to Wave 2) `HEAD` is the docs commit or a pr-submit fix commit, so "`HEAD` after the prep commit" names the wrong commit (INV-001, MEDIUM)
- **Integration point**: `<anchor>` is the newest first-parent commit whose subject is exactly `chore(release): prepare X.Y.Z`, resolved to its 40-hex sha with `git rev-parse --verify --quiet "<sha>^{commit}"`; in a first run it is `HEAD`. Keep the base's explanation that `--anchor` takes a tag name or a sha.
- **Risk**: Low

### Change 5: STOP when the version at an untagged anchor is wrong (from Variant 1)
- **Source**: Variant 1 §2 item 3 and §6 new STOP row
- **Target**: Base §2 last paragraph ("Both stay WARN, never STOP") and §6 behavior table row "The two warnings" (replace)
- **Rationale**: C-003 (V1, 95%), X-006 (V1, 97%); conceded by the V2 advocate in Round 2 item 4
- **Integration point**: on the `--anchor` route, the version read with `git show <anchor>:pyproject.toml` must equal `<version>`, else STOP ("the anchor holds version A, not `<version>`"); the tagged route keeps today's WARN and its line ending "then continue, anchored to the tag" (`test_post_release_base_branch.py:107-109`). Add a flip row (WARN instead).
- **Risk**: Low

### Change 6: Workstream C keeps its own smoke; drop `--install defer` (from Variant 1)
- **Source**: Variant 1 §3 C row and §9 ownership table
- **Target**: Base §3 (the `--install run|defer` paragraph and the C column), §6 install-anchor and "Report and manifest" rows (`deferred` value), §9 first paragraph, §10 new-test assertion (2), §12 F2
- **Rationale**: C-012 (V1, 90%), X-002 (V1, 90%); the package class already installs in a throwaway environment and checks `--version` (post-release `SKILL.md:131`; `refs/workstream-playbook.md:95`), which honours "a change you didn't re-run to green is not done" (`:102`) with no new result value; the V2 advocate called C a hybrid only for classes that need a VM
- **Integration point**: C's smoke covers its own uncommitted edits in the working tree; the release-grade proof stays with `/sc:release-testing` and `e2e-install.sh` on the staging head (base §9 text kept). Remove the `deferred` value and the `--install` flag everywhere. Keep "defer for classes that need a VM" as a flip row.
- **Risk**: Medium: touches §3, §6, §9, §10, §12

### Change 7: Five-path byte guard that STOPs, with `--protect` kept (from Variants 1 and 3, kept base strength, the probe)
- **Source**: V1 Round 2 item 4; V3 Round 2 ("Five protected paths: accept"); V2 Round 2 item 5; probe INV-004 (HIGH)
- **Target**: Base §4 call-point text block, second line (replace), and the "Why a second `check` is the guard" paragraph (replace); §5 overlap table closing sentence
- **Rationale**: C-006 (HYBRID V1+V3, 92%) and A-004 (95%): the legs test shape, not bytes (`release_prep.py:575-583`); INV-004: without an instruction to the sync, a normal A edit of `CHANGELOG.md` (`refs/workstream-playbook.md:33`) or C edit of `pyproject.toml` (`:35`) trips the guard on every run, so the base's `--protect` stays as the prevention and the byte diff is the detector
- **Integration point**: after the sync, prep runs `git diff --quiet HEAD -- <the five paths>`; on any difference STOP `E-SYNC` with the tree left as it is (no `git restore`). The second `check` is removed as redundant (prep commits exactly the files that passed the first one, prep `SKILL.md:24-26`). Keep Wave 4's `check --pr` on the merge commit as today.
- **Risk**: Medium

### Change 8: Stage exactly what the sync changed or created (from Variant 3's principle, by a caller-side rule)
- **Source**: V3 §5 and Round 2 ("review changed and new paths"); probe INV-009 and INV-008; FC-1 (the return contract carries counts, not paths)
- **Target**: Base §4 call-point text block, third line (replace); §12 R6 (rewrite)
- **Rationale**: C-008 (V3 principle, 65%): V1's and V2's `git add --all -- . ':(exclude).dev'` drops `.dev/tasks` (`CLAUDE.md:35-37`) and new B notes under `.dev/` (post-release `SKILL.md:118`), which `_dirty` lets pass silently (`release_prep.py:315-316`). The probe's fix (read the manifest's path arrays) would make prep read the callee's manifest, against the nesting rule that both V1 and V2 used against V3, so a caller-side rule is used instead
- **Integration point**: before the sync, prep records `git status --porcelain --untracked-files=all`; after the guard passes, it stages in one `git add -- <paths>` line every path that the same command lists after the sync and did not list before, then commits with `git commit -m "docs(release): sync the docs of X.Y.Z"`. Because every sync writes its report, manifest and `audit.log`, there is always something to stage (drop the base's "skip the commit when nothing is staged"). One stage line and one commit line, so the worker-contract table gains exactly two rows (INV-008). Flip row: stage the manifest's `updated` and `created` paths instead.
- **Risk**: Medium: a new mechanism no advocate wrote in this form; flagged for the owner

### Change 9: Rerun rule (from Variant 3, with the probe's correction)
- **Source**: V3 §8 retry table rows "Docs commit exists, PR absent" and "Interrupted during docs"; V3 Round 2 qualification; probe INV-001 and INV-003
- **Target**: Base §4 call-point text block (insert a first line) and §5 `_dirty` paragraph (append)
- **Rationale**: C-023 (V3, 90%); the base has no rerun rule (the V2 advocate conceded in Round 1)
- **Integration point**: prep skips `DOCS_SYNC` when a commit with the subject `docs(release): sync the docs of X.Y.Z` already sits on the first-parent chain after the anchor (prep only makes that commit after a non-failed result and a passed guard, so it stands for a completed sync of that anchor). Each `E-SYNC` stop carries its own `next:` sentence: for a failed or missing result, "install the current SuperClaude if the sync is old, discard `docs/testing/vX.Y.Z/` and the listed edits, then rerun"; for the guard, "the sync changed a prep path; look at the diff, discard it or commit it by hand as `docs(release): sync the docs of X.Y.Z`, then rerun". The prep return contract (prep `SKILL.md:32`) names `E-SYNC` next to the Wave 0 stops and `E-CHECK`.
- **Risk**: Low

### Change 10: Baseline from the recorded anchor; manifest chosen by tag or exact version (from Variant 3 and Variant 1, with V2's fallback)
- **Source**: V3 §6 principle; V1 §6 (`variant-1-opus-architect.md:164-165`, manifest key); V2 Round 2 item 8 and the missing-object fallback; probe INV-010
- **Target**: Base §6 "Additive baseline" row and "Why the tag-name lookup is safe" row (replace both); base §2 paragraph on `<previous_anchor>` (keep, renamed field)
- **Rationale**: C-019 (90%): the base's tag-first rule skips what merged between the old anchor and the tag (the missed delta of `refs/additive-diff.md:61`), and its "sees the same code either way" sentence is false (FC-2: `release-procedure.md:85,121`); both V1 and V2 advocates conceded. INV-010: without V1's manifest key, the untagged nested manifests are never chosen.
- **Integration point**: a prior manifest's release key is its `tag`, else its `version` when that is exactly `vN.N.N` (others such as `master-51f0c9a1` are skipped); compare keys as version numbers and take the highest strictly below `<version>`; the diff base is that manifest's `anchor_commit` when it records one, else its tag; when the base object is missing locally, that workstream runs ground-up (post-release `SKILL.md:101`). Delete the "Why the tag-name lookup is safe" row. The pin at `test_post_release_base_branch.py:140-148` ("name a `tag`") changes with `SKILL.md:74`.
- **Risk**: Medium

### Change 11: Manifest and report fields, read-only anchor reads, one lineage check (from Variant 1 and the probe)
- **Source**: V1 §2 (field names, `Needs the tag:` line), V1 §6 report rows; probe INV-013; C-002 merge
- **Target**: Base §2 manifest-and-report table (replace rows), §6 "Report and manifest" row, §2 lineage paragraph (append one sentence), §6 Wave 0 inputs row (append one sentence)
- **Rationale**: C-020 (V1, 92%): `anchor_commit` and `"tag": null` reuse the one earlier untagged manifest (`docs/testing/master-51f0c9a1/post-release-manifest.json:5,7`), conceded by the V2 advocate; U-009 `Needs the tag:` names what an untagged run cannot prove (REQ-1374002); INV-013: prep bans "make a worktree or a checkout" (prep `SKILL.md:59`) and the repo's worktree exception covers only the read-only release-tag checkout of `/sc:post-release`, so an anchor run must not check out; C-002: V2's inverted lineage check passes in a normal nested run (the prep branch contains the development tip, `release_prep.py:358-363`) and only warns when `integration` moved, which is useful, so it runs on every `--anchor` run instead of adding a nested-only skip
- **Integration point**: manifest adds `anchor_commit` (40-hex), `anchor_kind` (`commit` or `tag`), `previous_anchor_commit`; `tag` is `null` when untagged; `schema_version` stays 1 (fields only add). Report line 9 becomes `Version / anchor: <version> at <anchor_commit> (<tag>, or "untagged")`; add `Needs the tag: <what this run could not prove, or none>`. On the `--anchor` route the sync reads only with `git show <anchor>:<path>` and `git ls-tree <anchor>`, never a checkout.
- **Risk**: Low

### Change 12: Release page Step 2 item 6 and prep's page rule describe one step (from the probe)
- **Source**: probe INV-012; V1 §5 and base §5 fold into item 6
- **Target**: Base §5 release page table, row "Step 2 item 6" (replace); §5 prep edit table (add a row for prep `SKILL.md:14`)
- **Rationale**: C-018 (95%) keeps the fold (no renumbering, so "item 9" at `release-procedure.md:25,73,184` stays true); INV-012: prep runs the page's items by title (prep `SKILL.md:14`), so an item 6 that says "run `/sc:post-release`" would make prep run the sync twice and would name a fixed command the parameter cannot change
- **Integration point**: item 6 gains one sentence: the docs sync is part of `/sc:release-prep` (the person runs `/sc:post-release vX.Y.Z --anchor <prep commit> --output docs/testing/vX.Y.Z/` by hand only when prep cannot run). Prep `SKILL.md:14` adds: the docs sync comes from `DOCS_SYNC`, not from the page.
- **Risk**: Low

### Change 13: Step 6 as a repair path that keeps its two pinned commands; the ride-along sentence (from Variant 1's detail and the probe)
- **Source**: V1 Round 2 item 1 (keep `tests/docs/test_release_procedure.py:41-42`); base §5 Step 6 row; probe INV-016 (HIGH)
- **Target**: Base §5 release page table rows "Step 6" and "Contents list" (replace), add a row for Step 2 item 7 and `:104`; base §10 row for `test_release_procedure.py` (replace)
- **Rationale**: C-017 (V2, 85%; the open detail resolved toward fewer test edits); INV-016: the page lets anything merged into `integration` before the release PR ride along (`release-procedure.md:104`), so the tagged tree is not limited to the prep merge the docs were written for
- **Integration point**: Step 6 keeps its title and both pinned commands as the repair path (a release prepped without the sync, or a failed sync), drops the "line 74" sentence (`:195`), the "human-run test guides" claim and "It runs only after the tag exists" (`:201`); `_REQUIRED_COMMANDS` is unchanged. Step 2 item 7 and the sentence at `:104` add: changes merged into `integration` after the prep merge are not covered by the docs sync; they are documented by the next release's diff from `anchor_commit`. Issue 1269 keeps the base's plan (`next: none` plus the repair sentence; land this page edit first).
- **Risk**: Low

### Change 14: Fix pull requests in release testing update the docs they change (from the probe)
- **Source**: probe INV-015 (HIGH)
- **Target**: Base §9 `/sc:release-testing` paragraph (replace "no edit of the skill" with one line), §1 thesis (narrow the claim)
- **Rationale**: release-testing fix PRs land on the staging head after the anchor (release-testing `SKILL.md:46`; `refs/run.md:40-42`), and the release merges that head (`refs/run.md:64-72`); nothing re-runs the sync, so the tag can carry docs that describe pre-fix behaviour
- **Integration point**: one line added to release testing's fix rule next to `refs/run.md:40` (outside the HANDOFF block at `:59-80`, which is kept word for word and must not be edited): "a fix pull request that changes a documented surface (a flag, a command, an install step) updates that doc in the same pull request". The thesis says the docs are current at the prep anchor plus every fix that follows this rule. Flip row: no release-testing edit; narrow the claim only.
- **Risk**: Medium: touches issue 1267's skill (one line)

### Change 15: Prep's Wave 3 and Wave 4 name what the sync did not cover (from the probe)
- **Source**: probe INV-002 and INV-017
- **Target**: Base §4 (after the call-point block, one paragraph); §5 prep edit table (two rows)
- **Rationale**: pr-submit at `--monitor 3` may merge the base tip into the PR head (`refs/conflict-mechanical.md:10`; pr-submit `SKILL.md:362`), so the merged tree can hold code the sync never scanned (INV-002); prep runs no test after the sync and `integration` requires no check (`release-procedure.md:184`), so a red prep PR could merge (INV-017)
- **Integration point**: Wave 3's line says the owner merges only after pr-submit's CI wait ends green. Wave 4, after `check --pr`, lists `git diff --name-only <anchor> <merge sha>` outside the five paths and `docs/testing/vX.Y.Z/` and names any hit in the sentences above the last line as "not covered by the docs sync". Both are read-only and change no script.
- **Risk**: Low

### Change 16: Stale installed copy and nested tools (from the debate and the probe)
- **Source**: A-002 and A-003 (all three advocates: NONE); probe INV-005 and INV-006
- **Target**: Base §4 "What prep reads back" paragraph (append), §12 risks (add)
- **Rationale**: an older installed copy of the sync ignores `--anchor` and STOPs at the tag lookup before writing anything (post-release `SKILL.md:35,71,79`); prep's `allowed-tools` has no `Task` (prep `SKILL.md:4`, pinned at `test_release_prep_protocol.py:41`) and nobody verified how a nested skill's tools combine at run time
- **Integration point**: a missing RESULT block or `status` counts as `failed` (`E-SYNC`, first `next:` sentence of Change 9). The implementation's first step proves the nested chain once in a dry run; if agents cannot be spawned, the sync's direct pass (post-release `SKILL.md:304`) is acceptable only when prep prints the reduced-rigor note from the report. Flip row: add `Task` to prep's tools and change the pin at `:41`.
- **Risk**: Low

### Change 17: The test and pin list (from Variant 1, the probe and the owner)
- **Source**: V1 §10 table; probe INV-008 and INV-014; owner correction; facts re-read by the orchestrator (`test_worker_contract.py:3169-3200,4958-4967` scans every file under the audit roots, refs included)
- **Target**: Base §10 "Existing tests that change" table and the new-test paragraph (replace)
- **Rationale**: C-015 (V1, 80%): V1's list is exact; the base marked the worker-contract scope `[U]`, which the orchestrator resolved (the table keys every git write line by exact text and scans refs too)
- **Integration point**: rows: `test_release_prep_protocol.py:56-57` removed or relaxed (owner); `:64-69` stop-code set adds `E-SYNC`; `:91` becomes `set()`; `:98-107` (no `integration` or `master`, only two source paths) must stay green, so the new prep text uses role words; `test_release_prep_command.py:66-67` removed or relaxed (owner), `:88-89` (no `src/superclaude/`) and `:92-96` (Boundaries equal the skill bullets) stay green by editing both together; `test_post_release_base_branch.py:123` renamed (the body's strings stay, since a bare run keeps the tag STOP), `:137` ("pre-tag" banned) respected, `:140-148` changes with the baseline rule; `test_worker_contract.py`: two new never-worker rows for the docs stage and commit lines, and the post-release anchor paragraph key at `:3742` changes only if that paragraph's text changes; `test_release_procedure.py` unchanged except optional removed-text checks; routing case S13 (`tests/core/test_how_we_work_routing_table.py:608-619`) and the `HOW-WE-WORK.md` lines it reads change with their plugin copy; `test_cli_install.py:217-222` unchanged. New test (fails today): the prep parameter table declares `DOCS_SYNC` and `PR_OPEN` with their defaults, the prep skill names no post-release internals (`workstream`, `manifest`, `audit.log`, `baseline`), the post-release command's options table names `--anchor` and `--protect`, and the docs stage line follows the byte-diff line.
- **Risk**: Medium: many pins, all named

### Change 18: Section 12 restructure and the risks (from Variant 2's risks, the probe and the owner)
- **Source**: base §12; V1 §12 rows; probe HIGH items
- **Target**: Base §12 (restructure)
- **Rationale**: the merged output must end with the table "Assumed answers the owner may flip"; the base ends with a risk list
- **Integration point**: title `## 12. Assumed answers the owner may flip`. First a short "Risks the owner should know" list: R1 (reversal of `a41d1c2ed`, with Change 19's fact), R2 (long prep run and the `E-SYNC` recovery), R3 replaced by the three HIGH probe items in plain words (INV-004 closed by `--protect`, INV-015 by Change 14, INV-016 by Change 13), R4 (text pins, now listed in §10), R6 replaced by Change 8's staging rule, R7 (the nesting convention is new). Then the flip table as the last element of the document, with these rows: anchor (explicit `--anchor` found by subject; flip: V1's implicit tag-else-`HEAD` with no flag); version mismatch at an untagged anchor (STOP; flip WARN); where the docs land (same PR, second commit; flip second PR); workstream C in prep (own smoke; flip defer for VM classes); `_dirty` (no change; flip bounded rule); ninth leg (no; flip yes); standalone command (repair path and engine, bare run keeps the tag STOP; flip fold into prep only); after the tag (nothing required, 1269 `next: none`; flip keep `next: /sc:post-release`); parameters (`DOCS_SYNC` and `PR_OPEN`; flip only `DOCS_SYNC`); `--protect` (kept; flip drop and rely on the byte diff); staging (status difference; flip manifest path arrays); rerun (skip when the docs commit exists after the anchor; flip always rerun); baseline (`anchor_commit`, else tag; manifest key tag or exact `vN.N.N`; flip tag-only); `partial` (proceed; flip stop); Step 6 (repair path keeping its commands; flip drop them); release-testing fix rule (one line; flip narrow the claim only); nested `Task` (verify in a dry run; flip add `Task` to prep); the cap assertions (removed; flip relaxed).
- **Risk**: Medium

### Change 19: Evidence for the reversal of the pre-tag route (from the orchestrator's verification log)
- **Source**: `diff-analysis.md`, verification log: `docs/testing/master-51f0c9a1/post-release-manifest.json:6` (`tag_note`: an untagged run "confirmed by" the owner on 8 December 2026)
- **Target**: Base §1 paragraph "A deliberate step I am reversing" and R1 (append one sentence)
- **Rationale**: C-016 (V2, 97%); the base marks the owner's reason for #1270 as `[U]`; the manifest shows the owner accepted a pre-tag run six days before #1270 removed the route, and the issue now asks for untagged runs again
- **Integration point**: one sentence, tagged `[V]`, naming the person as "the owner"
- **Risk**: Low

### Change 20: Section 1 summary and thesis follow the merged decisions
- **Source**: all changes above
- **Target**: Base §1 "Summary (5 lines)" and "Thesis" (replace the summary lines; keep the root cause and hypothesis table as they are)
- **Rationale**: the base summary names `--install defer`, a second `check` and a line plan, all replaced
- **Integration point**: five lines: (1) the root cause; (2) the anchor is the prep commit, found by subject and passed as `--anchor`, and a bare run still needs the tag; (3) prep nests the sync through `DOCS_SYNC` and opens the PR through `PR_OPEN`, guarded by `--protect` and a five-path byte diff, and the docs land as a second commit of the same prep PR; (4) `scripts/release_prep.py` does not change, workstream C keeps its own smoke, and release testing keeps the install proof plus one fix-PR rule; (5) the docs are current at the prep anchor; later merges are named as not covered and documented by the next release's diff from `anchor_commit`. Thesis: unchanged in meaning, with "current at the prep anchor".
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base (or for rejecting) |
|------------|-------------------|---------------------------|
| C-001, X-003 | V1: implicit tag-else-`HEAD`, no flag; delete the tag STOP | Majority (V2 and V3 advocates) chose the explicit `--anchor` with an unchanged bare run (65%); kept as a flip row |
| C-001 | V3: `--commit <ref>` defaulting to `HEAD` | Changes every standalone run's meaning (`post-release.md:15,35`); V3 advocate withdrew it |
| C-011, X-001, X-007 | V3: script modes, ninth leg `docs_sync`, routing words, refusal tokens, `base_commit=` field, `hashlib` hashes | Against "Minimal and surgical" and the read-only thin-script architecture; breaks `test_check.py:90-91` and `test_script_rules.py:13-27,115`; V3 advocate withdrew it (97-98%) |
| C-010 | V3: `_dirty` widened by the manifest's `write_paths` | The check would trust what it should check; V3 advocate withdrew it (97%) |
| C-025 | V3: call `sc:post-release-protocol` directly | The skill is command-only (post-release `SKILL.md:30,37`); V3 advocate withdrew it (97%) |
| C-009 | V3: `check --docs-only` gate in release testing | Widens issue 1267; V3 advocate withdrew it; release testing's readiness already holds (`promote.sh:204-246`) |
| C-009 | V1: reword release-testing `refs/run.md:74` | That line sits inside the HANDOFF block kept word for word (`refs/run.md:59-80`; `test_release_testing_protocol.py:25-26`); its sentence stays true without the edit (INV-014) |
| C-022 | V3: only `success` admits prep; red blocks | "A documented gap is a correct outcome" (post-release `SKILL.md:59`); V3 advocate withdrew it (95%) |
| C-012, X-002 | V3: full `e2e-install.sh` matrix inside prep | The runner installs only commits (`e2e-install.sh:70`), so it cannot see C's uncommitted edits; V3 advocate withdrew it |
| C-012 | V2 (base): `--install defer` and the `deferred` value | Replaced by C's own smoke (Change 6); kept as a flip row for VM classes |
| C-020 | V3: schema version 2 with `write_paths` and `verified_files` hashes | Heavy for "minimal"; only the anchor identity is needed (V3 advocate kept only that) |
| C-013, C-021, X-004 | V1: a recommended after-tag additive run that fills `tag` | Ships the delta one release late and relabels a merged record (V3 §7); V1 advocate conceded (92-95%) |
| C-006, A-004 | V1: the second `check` as the only guard; V2 (base): `git restore` on `CHECK_FAILED` | The legs test shape, not bytes (`release_prep.py:575-583`); a restore can discard a real C edit (post-release `SKILL.md:119`); replaced by the byte diff STOP (Change 7) |
| C-008 | V1, V2: `git add -A -- . ':(exclude).dev'`; V1 Round 2: paths from the return contract; probe: paths from the manifest arrays | The exclusion drops `.dev/tasks` and new B notes; the return contract carries counts (FC-1); reading the manifest couples prep to the callee's internals; replaced by the status-difference rule (Change 8) |
| C-019 | V2 (base) and V1: tag first once it exists | Skips the anchor-to-tag delta (`refs/additive-diff.md:61`); both advocates conceded (Change 10) |
| C-014, C-024 | V1, V2, V3: line plans to 127 lines, the 80 and 70 budgets, the new cap tests | Struck by the owner's size correction (Change 1) |
| C-005 | V2 (base): `DOCS_SYNC = none` skips the step | Lets prep finish without the work; V2 advocate dropped it |
| C-002 | V1: skip the lineage check in nested runs only | V2's inverted check passes in a normal nested run and warns usefully when `integration` moved; one rule for every `--anchor` run is simpler (Change 11) |
| U-010 | V1: `Needs the tag:` paired with an after-tag run | The line is kept (Change 11); the after-tag run is not |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | A line budget survives in the merged text, against the owner's order | Remove the sentence; restate the owner rule |
| 2 | Low | Waves test assertion left wrong | Revert to the base's fixed `/sc:pr-submit` (flip row) |
| 3 | Medium | Interface table out of step with the callee's options | Revert to the base's `DOCS_SYNC_ARGS` |
| 4 | Low | Anchor names the docs commit on a rerun | Revert to `HEAD` after the prep commit |
| 5 | Low | WARN where the debate chose STOP | Revert the row (flip row) |
| 6 | Medium | `--install` or `deferred` left in one section | Grep the merged text for both and remove |
| 7 | Medium | Guard and `--protect` described inconsistently | Revert to the base's second-check text |
| 8 | Medium | Staging rule unclear or two stage lines | Fall back to the base's stage line plus R6 (flip row) |
| 9 | Low | Rerun rule contradicts the anchor rule | Remove the inserted line |
| 10 | Medium | Baseline text keeps "tag first" somewhere | Replace with the Change 10 wording |
| 11 | Low | Field names mixed (`anchor` and `anchor_commit`) | Grep and rename |
| 12 | Low | Item 6 still tells prep to run the command | Replace the sentence |
| 13 | Low | Step 6 pins broken | Keep both commands verbatim |
| 14 | Medium | Edit lands inside the pinned HANDOFF block | Move the line next to `refs/run.md:40` |
| 15 | Low | Wave 4 or Wave 3 text too long for one line | Split into two lines |
| 16 | Low | Dry-run step reads as optional | State it as the first implementation step |
| 17 | Medium | A pin missing from the list | Add it; the list is the acceptance criteria |
| 18 | Medium | Document does not end with the flip table | Move the risks above the table |
| 19 | Low | Owner named by name | Use "the owner" |
| 20 | Low | Summary contradicts a section | Rewrite the summary from the sections |

## Review Status
- [x] Auto-approved (default; not interactive)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-14T18:07:00-06:00 (US Central)
- Probe-derived changes (4, 7 in part, 8, 9 in part, 11 in part, 12 to 16) were not debated by the advocates; they are marked in the merged output's provenance comments and listed for the owner.
