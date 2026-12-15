# Round 2: Variant 1 Rebuttal (opus:architect)

## Response to criticisms

1. **CONCEDE.** V1 §7 itself says the after-tag docs PR "ships with the next release" and says "open the PR anyway" when nothing changed (`variant-1-opus-architect.md:217,223`). I drop the after-tag run. Step 6 becomes a repair path only (a failed sync, or a release made with the old prep), and its two pinned commands stay as that repair (`tests/docs/test_release_procedure.py:41-42`). Issue 1269 prints `next: none`.

2. **COUNTER, with one concession.** The run is not silent: an untagged run STOPs unless the version metadata at `HEAD` equals `<version>` (V1 §6, new STOP row), and it records `anchor_kind: head` plus a `Needs the tag:` line. A wrong branch holds another version and stops. The goal is that post-release "stop requiring an existing tag" (`seed-brief.md:17`); V2 keeps that requirement for every standalone run. V2's `--anchor` also reopens an untagged route, so the test name `test_tag_resolution_is_exact_and_untagged_route_is_gone` (`tests/skills/test_post_release_base_branch.py:123`) turns false under V2 too: V2 keeps the string, not the decision. Concession: in Round 1 I said this test file forbids a new flag. It only asserts that `--base` is absent (`:120`), and its comment limits itself to "a file the release work never edits" (`:119`). V2's flag does not break it.

3. **COUNTER.** REQ-1374006 says "Nested skill choices use shared parameters with defaults, not fixed names" (`.dev/issues/1374/issue-summary.md:74`); the seed repeats it (`seed-brief.md:26,33`). Prep's `/sc:pr-submit` is a nested skill choice (prep `SKILL.md:16,27`). The default stays `/sc:pr-submit --monitor 3`, which `seed-brief.md:35` requires, so the cost is two lines and the one assertion at `tests/skills/test_release_prep_protocol.py:91`. If the owner reads the issue narrowly, this is a clean flip.

4. **CONCEDE, and the guard changes.** The legs test shape (`scripts/release_prep.py:507-539`) and template tokens (`:575-583`). I replace the second `check` with `git diff --quiet HEAD -- <the five paths>`; on any difference, STOP `E-DOCS` with the tree left as it is. That proves bytes and makes a second `check` redundant, because prep commits exactly the files that passed the first one (prep `SKILL.md:24-26`). I do not adopt an unconditional `git restore`: C's glob includes `pyproject.toml` (post-release `SKILL.md:119`), so a restore could throw away a real C edit while the sync's report still lists it as updated. A stop that leaves the tree for a person matches `E-CHECK` (prep `SKILL.md:42`).

5. **CONCEDE.** With the after-tag run gone, the same-version tie-break goes too.

6. **CONCEDE the stage line.** `CLAUDE.md:35-37` does say `.dev/tasks/` is always staged. A prep run makes no task package, and prep's own stage line names only five paths (prep `SKILL.md:25`), so nothing is lost today. But the `.dev` exclusion has a worse effect V3 did not name: workstream B scans "tech notes under `.dev/`" (post-release `SKILL.md:118`), so a B edit there would be silently left out of the commit. Fix: stage `docs/testing/vX.Y.Z/` plus every path in the result's `workstream_results` `updated` and `created` lists (`SKILL.md:290`). That is V3's exact-path staging, read from the published return contract ("for a calling command/skill", `SKILL.md:281`), with no manifest validator and no script change.

7. **CONCEDE: §6 and §7 disagree.** §6 takes the tag "when the tag now exists, else its `anchor_commit`" (`variant-1-opus-architect.md:166`); §7 says a skipped after-tag run "diffs from its `anchor_commit`" (`:217`). By the next release the tag always exists, so §6 diffs from the tag and never scans what merged between the anchor and the tag, the missed delta that `refs/additive-diff.md:61` forbids. Fix: the base is the manifest's `anchor_commit` when it records one, else its tag.

## Updated assessment of Variants 2 and 3

**Variant 2** still has the best root-cause and landing evidence, and it is right that nothing should run after the tag. Open weaknesses: `--protect` is only a request to the sync; its restore runs only on `CHECK_FAILED` (V2 conceded); its baseline prefers a later tag to the recorded anchor ("tag if it exists, else `anchor`", `diff-analysis.md:54`), my §6 flaw; and its stage line has my `.dev` gap (`diff-analysis.md:43`).

**Variant 3** keeps its script extension out of scope (V3 conceded X-007 against `seed-brief.md:31-32`). But three of its principles now carry the merged design: stage exact paths, diff from the recorded commit, and skip the sync on a rerun when the docs commit exists. Each fits in prep's skill text or post-release's refs with zero script lines.

**The revised V1** is therefore: no after-tag run and no tie-break; baseline from `anchor_commit`; a five-path byte diff with an `E-DOCS` stop in place of the second `check`; exact-path staging from the return contract; one rerun-skip line; and an `E-DOCS` clause in prep's return contract, which today names only Wave 0 and `E-CHECK` stops (prep `SKILL.md:32`).

## New evidence

- **The return contract already names the written paths.** `report_path`, `manifest_path` and `workstream_results` with `{updated, created, gaps, verified}` per workstream (post-release `SKILL.md:288-290`). Exact-path staging needs no manifest parsing and no script change.
- **Lines first used in this round** (detail in items 2, 4 and 6 above): B scans `.dev/` notes (post-release `SKILL.md:118`); C's list holds `pyproject.toml` (`:119`), one of prep's five paths (prep `SKILL.md:15`); the no-flag test checks only `--base` (`test_post_release_base_branch.py:120`).
- **The prep merge is not checked for two parents.** `_merge_commit` takes any `mergeCommit` oid (`scripts/release_prep.py:620-632`) and `check --pr` reads `<commit>^1` (`:655`). So whether a prep anchor stays an ancestor of later `integration` depends on how the owner merges (UNVERIFIED). An "anchor must be an ancestor, else ground-up" guard (V2 and V3 on C-019, `diff-analysis.md:54`) could force a full rerun after a squash merge; my `anchor_commit` base adds no ancestry rule (INFERRED).

## Updated per-point verdicts

| ID | Round 1 verdict | Round 2 verdict | Changed? | One-line reason |
|---|---|---|---|---|
| S-001 | V1 | HYBRID V1+V2 | Yes | V2 also tags every claim |
| S-002 | V2 | V2 | No | Titles name root cause and risks |
| S-003 | V2 | V2 | No | H3 splits long sections |
| S-004 | V2 | V2 | No | Git proof of the cause |
| S-005 | V1 | HYBRID V1+V2 | Yes | Both cite lines per decision |
| S-006 | HYBRID V1+V2 | HYBRID V1+V2 | No | Flip rows plus risk list |
| C-001 | V1 | V1 | No | Issue asks to stop requiring a tag (`seed-brief.md:17`); version STOP covers a wrong branch |
| C-002 | V2 | V2 | No | Default-branch ancestry warning covers standalone untagged runs |
| C-003 | V1 | V1 | No | Version is the only identity link without a tag |
| C-004 | V1 | V1 | No | REQ-1374006 (`issue-summary.md:74`) |
| C-005 | HYBRID V1+V2 | HYBRID V1+V3 | Yes | `--output` plus written paths read from the return contract (`SKILL.md:288-290`) |
| C-006 | HYBRID V1+V2 | HYBRID V1+V3 | Yes | Five-path byte diff against the prep commit, STOP not restore (`SKILL.md:119`) |
| C-007 | V2 | V2 | No | Options B-D rejected with lines |
| C-008 | V2 | V3 | Yes | Exact paths; `.dev` exclusion drops B notes (`SKILL.md:118`) |
| C-009 | HYBRID V1+V2 | HYBRID V1+V2 | No | No readiness change; one wording fix |
| C-010 | V1 | V1 | No | `_dirty` reached only via `propose` |
| C-011 | V1 | V1 | No | Zero script lines |
| C-012 | V1 | V1 | No | C keeps its existing smoke |
| C-013 | HYBRID V1+V2 | V2 | Yes | Nothing after the tag; my after-tag run dropped |
| C-014 | V1 | V1 | No | Markers stay for `yaml:89` |
| C-015 | V1 | V1 | No | Exact pin list |
| C-016 | V2 | V2 | No | Names the `a41d1c2ed` reversal |
| C-017 | HYBRID V1+V2 | HYBRID V1+V2 | No | Step 6 as repair, pins kept; 1269 `next: none` |
| C-018 | V1 | V1 | No | Fold keeps "item 9" true |
| C-019 | HYBRID V1+V2 | HYBRID V1+V3 | Yes | Base is the recorded `anchor_commit` (`additive-diff.md:61`), no ancestry filter |
| C-020 | V1 | V1 | No | Reuses `anchor_commit`, `"tag": null` |
| C-021 | HYBRID V1+V2 | HYBRID V1+V2 | No | Same interface, repair-only after the tag |
| C-022 | V1 | V1 | No | A gap is a correct outcome |
| C-023 | V3 | V3 | No | Rerun skip when the docs commit exists |
| C-024 | V1 | V1 | No | `E-DOCS`, most line margin |
| C-025 | V1 | V1 | No | Call the command, as for pr-submit |
| X-001 | V1 | HYBRID V1+V2 | Yes | Both change zero script lines |
| X-002 | V1 | V1 | No | Smoke of C's own edits |
| X-003 | V1 | V1 | No | Untagged route is the ask; V2 keeps only a string (`:123`) |
| X-004 | V2 | V2 | No | No after-tag run, so `next: none` |
| X-005 | V1 | V1 | No | One assertion edit for REQ-1374006 |
| X-006 | V1 | V1 | No | STOP on mismatch |
| X-007 | V1 | HYBRID V1+V2 | Yes | Both list cuts within `seed-brief.md:31-32` |
| A-001 | HYBRID V1+V3 | HYBRID V1+V3 | No | Pinned output; prep run is the standing authorization |
| A-002 | NONE | NONE | No | Missing `status` must count as `failed` |
| A-003 | NONE | NONE | No | `Task` reach unverified |
| A-004 | V2 | HYBRID V1+V3 | Yes | Byte diff of five paths, STOP; V2's restore ran only on failure |
