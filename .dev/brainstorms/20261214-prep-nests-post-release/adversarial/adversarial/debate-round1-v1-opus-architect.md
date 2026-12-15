# Round 1: Variant 1 Advocate (opus:architect)

## Position
Variant 1 is the smallest design that meets every success criterion: no new command flag, no script change, one parameter table and three Wave 2 lines in prep, and an anchor rule (the tag if it exists, else `HEAD`, which must hold the version) that reuses field names the repo already wrote once. It has real gaps (a shape-only guard on prep's five files, no rerun shortcut, a weak after-tag run), and below I adopt Variant 2's and Variant 3's fixes for them.

## Steelman of Variant 2
Strongest form: Variant 2 alone proves the bug from git (the 6.0.0 docs commit is not in tag `v6.0.0`, V2 §1, confirmed in the verification log) and fixes exactly that cause. Its explicit `--anchor` leaves a plain `/sc:post-release vX.Y.Z` run as it is today, so the pins at `tests/skills/test_post_release_base_branch.py:123-137` and `tests/skills/test_release_prep_protocol.py:90-95` stay green. `--protect` guards prep's five files by content, and `--install defer` reports honestly instead of installing twice.

What it gets right: the root cause, the untagged lineage check (V2 §2), "nothing required after the tag", naming the `a41d1c2ed` reversal, and the stage-line risk R6.

## Steelman of Variant 3
Strongest form: prep is a long, interruptible run, and a happy-path design fails on the first real release. Variant 3 handles every rerun state (V3 §8 retry table), refuses when `integration` moves (`base_moved`), never lets an install claim rest on an uncommitted script edit, and makes completeness script-checkable.

What it gets right: the rerun problem is real and V1 and V2 ignore it; the skill is "invoked ONLY by" its command (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:30`), a conflict only V3 names; and never relabelling a merged pre-tag manifest's `tag` (V3 §7) is a fair hit on my after-tag run.

## Key strengths claimed
1. **No new flag** (V1 §2). The test file says "the command takes no new flag" (`tests/skills/test_post_release_base_branch.py:119`). V2 adds three flags and V3 one.
2. **The version check stops a wrong branch or a typo** (V1 §2 item 3, §6). With no tag, the version bump is the only link between commit and version. A typed `v6.4.1` on a `6.4.0` branch finds no tag, falls to `HEAD` and stops; today's warning "then continue[s], anchored to the tag" (`SKILL.md:72`) has no tag to fall back on.
3. **Prep passes `--output`** (V1 §4). Otherwise the sync may write to `.dev/releases/current/<version>/` (`SKILL.md:219`), which the stage line excludes, or ask the user (`SKILL.md:221`), which prep forbids (prep `SKILL.md:60`).
4. **No script change** (V1 §5). `_dirty` runs only via `_tree_step` (`scripts/release_prep.py:350-357`) after `_pr_step` finds no PR (`:445-448`); the eight legs stay pinned (`:586-595`, `tests/release_prep/test_check.py:90-91`); `PREP_MERGED` already prints the merge commit that now holds the docs (`:682-688`).
5. **Field names from the repo's own untagged run** (V1 §2): `"tag": null` and `anchor_commit` at `docs/testing/master-51f0c9a1/post-release-manifest.json:5,7`.
6. **A `Needs the tag:` report line** (V1 §2, §3) meets REQ-1374002, "distinguishes candidate evidence from anything that still requires a published tag" (`.dev/issues/1374/issue-summary.md:70`).
7. **C keeps its existing smoke** (V1 §9): the package class installs into a throwaway environment (`SKILL.md:131`) and checks `--version` (`refs/workstream-playbook.md:95`), meeting "a change you didn't re-run to green is not done" (`:102`) with no new value and no second full run.
8. **Both nested skills are parameters** (V1 §4): `PR_OPEN` replaces the fixed `/sc:pr-submit` (prep `SKILL.md:16,27`), as REQ-1374006 asks (`issue-summary.md:74`).
9. **The size plan keeps the eval green** (V1 §6): PRC2 greps only the two literal markers (`src/superclaude/cli/eval/suites/post_release_command_contract.yaml:89`), so the full RUN and RESULT blocks can move to a ref, freeing about 24 lines.

## Weaknesses identified in Variant 2
- **No `--output` in the nested call** (V2 §4). The `.dev/releases/current/` fallback (`SKILL.md:219`) and the output question (`SKILL.md:73,221`) stay live in a run that may not ask (prep `SKILL.md:60`), and `':(exclude).dev'` would drop the report.
- **Three flags change a frozen interface** (`test_post_release_base_branch.py:119`). `--install defer` adds a fifth `c_e2e_result` value (`SKILL.md:269,291`) and lets unrun install-script edits reach review, against `refs/workstream-playbook.md:102`.
- **A fixed `/sc:pr-submit` stays in the Waves** (V2 §4), against REQ-1374006, though repo precedent favours V2 (`sc-release-testing-protocol/SKILL.md:32,46`).
- **Only a warning on a version mismatch** (V2 §2): a wrong `--anchor` sha documents the wrong release.

## Weaknesses identified in Variant 3
- **It breaks "Minimal and surgical" and "a thin command around a read-only script"** (`seed-brief.md:31-32`): two check modes, a ninth leg (breaking `tests/release_prep/test_check.py:90-91`), two routing words, three refusal tokens, `hashlib`, and a wider `_dirty` (`scripts/release_prep.py:306-318`), with no line count for the 80-line cap.
- **It calls the protocol skill directly**, which the skill forbids (`SKILL.md:30,37`); prep already calls commands through the Skill tool (prep `SKILL.md:27`).
- **It runs the install proof twice.** `e2e-install.sh` installs only commits (`e2e-install.sh:70-71`), so each script fix forces a commit and a new anchor, and release testing reruns the same rows.
- **Only `success` passes**, though "A documented gap ... is a **correct** outcome" (`SKILL.md:59`).
- **It also edits release testing** (`--docs-only`, V3 §9), widening issue 1267.

## Concessions
1. **The second `check` does not guard bytes** (A-004). The `notes` leg only looks for template tokens (`scripts/release_prep.py:569-583`), and the changelog legs check structure (`:507-539`), so a sync that rewords the reviewed notes passes. I adopt a caller-side guard: after the sync, run `git diff --quiet HEAD -- <the five paths>`, and on any difference run V2's `git restore -- <the five paths>`. That keeps V2's intent without its `--protect` flag.
2. **V1 has no rerun shortcut** (C-023). If pr-submit ends with no pull request, the next run goes back to Wave 2 (prep `SKILL.md:45`) and V1 would run the whole sync again. I adopt V3's row "Docs commit exists, PR absent" as one prose line: skip `DOCS_SYNC` when `HEAD` is already `docs(release): sync the docs of X.Y.Z`.
3. **The after-tag run is weak** (C-013, C-021, X-004). Step 4 already proves the tag points at the merge commit (`docs/developer-guide/release-procedure.md:150,154`), and my own baseline rule covers the delta in the next release when the run is skipped. Filling `tag` in a merged pre-tag manifest relabels a record of what shipped (V3 §7). I accept V2: nothing is required after the tag, and issue 1269 prints `next: none`. I keep Step 6's two pinned commands (`tests/docs/test_release_procedure.py:41-42`) as the repair path.
4. **V2's lineage check is better than my "not applicable"** for a standalone untagged run (C-002).
5. **V1 reverses commit `a41d1c2ed` without naming it.** The pinned test is literally named `test_tag_resolution_is_exact_and_untagged_route_is_gone` (`test_post_release_base_branch.py:123`); V2 names this as a risk, and I did not.
6. **My version STOP would have blocked the one real untagged run.** That run recorded metadata `6.1.0` against a branch-plus-sha version as "not a blocker" (`master-51f0c9a1/post-release-manifest.json:8`). Without a flag, that ad hoc snapshot use is gone under V1.
7. **`PR_OPEN` costs one test edit** (`test_release_prep_protocol.py:91`), and V2's root-cause section (S-004) is better than my summary.

## Shared-assumption responses
- **A-001 (the nested sync never asks the owner anything): QUALIFY.** Passing `--output` removes the output-directory question (`SKILL.md:73,221`). The sync never commits inside prep, and a package-class install uses a throwaway environment (`SKILL.md:131`), not the "shared/real target" that needs confirmation (`SKILL.md:336,347`). The assumption holds only if prep's `DOCS_SYNC` interface row also says that the prep run is the standing authorization and the sync asks nothing. No variant says this; V1 must add it.
- **A-002 (the Skill tool runs the new, untagged-capable copy): QUALIFY.** It holds only when the installed copy is the new one. An older copy still has the STOP at `SKILL.md:71` and ends without a RESULT block. Prep must treat a missing RESULT block or a missing `status` as `failed`, which stops cleanly as `E-DOCS` rather than hanging. I could not confirm that prep and post-release always install together: `tests/unit/test_cli_install.py:217-222` lists the post-release files, and I found no `sc-release-prep-protocol` entry in that file.
- **A-003 (prep's session can run the sync's fan-out): QUALIFY.** Prep lists no `Task` tool (`sc-release-prep-protocol/SKILL.md:4`), while post-release does (`SKILL.md:4`). Whether a nested skill's tool list applies at run time is UNVERIFIED. If it does not, the sync falls back to a "direct scan, consolidate, write" pass with reduced rigor (`SKILL.md:159,304`), which still works but should be checked once during implementation.
- **A-004 (the second check alone guards the five files): REJECT.** The legs test shape, not content (`scripts/release_prep.py:569-583` for `notes`, `:507-539` for the changelog), so a reworded notes file passes. The fix is concession 1: a byte diff of the five paths plus `git restore`.

## Per-point verdicts
| ID | Superior | One-line evidence |
|---|---|---|
| S-001 | V1 | Per-claim VERIFIED/INFERRED/UNVERIFIED tags (V2 equal); V3 labels whole paragraphs and has no front matter |
| S-002 | V2 | "Root cause" and "risks" in the titles tell the reader where they are |
| S-003 | V2 | H3 subsections in §1 and §6 make the long sections easier to navigate |
| S-004 | V2 | Root cause proven from git (`bc3d796aa` is not in `v6.0.0`); V1 only summarises |
| S-005 | V1 | V1 and V2 cite lines on almost every row; V3's decisions are mostly uncited |
| S-006 | HYBRID V1+V2 | V1's 15 flip rows plus V2's risk list R1 to R7 |
| C-001 | V1 | No new flag, as `test_post_release_base_branch.py:119` requires; tag, else `HEAD` |
| C-002 | V2 | The `origin/<default-branch>`-is-ancestor-of-anchor warning also covers standalone untagged runs |
| C-003 | V1 | With no tag, the version metadata is the only identity link, so a mismatch is a STOP (V3 agrees) |
| C-004 | V1 | `PR_OPEN` plus `DOCS_SYNC` in prep meet REQ-1374006; V3 names protocol skills, against `SKILL.md:30,37` |
| C-005 | HYBRID V1+V2 | V1's version plus `--output` with a `status`-only read, plus V2's intent to protect the five files, done caller-side |
| C-006 | HYBRID V1+V2 | V1's second check plus a byte diff of the five paths and V2's `git restore` |
| C-007 | V2 | Same decision as V1, with option C's race shown from `release-procedure.md:75,104` |
| C-008 | V2 | Same stage line as V1, but V2 names the generated-file risk (R6) |
| C-009 | HYBRID V1+V2 | V2's no-change readiness proof (`promote.sh:205-246`) plus V1's one-line fix to `run.md:74` |
| C-010 | V1 | `_dirty` is reached only through `_tree_step` after `_pr_step` (`release_prep.py:445-448`); V2 equal |
| C-011 | V1 | Zero script lines changed (V2 equal); V3's extension breaks `test_check.py:90-91` |
| C-012 | V1 | The existing package-class smoke (`SKILL.md:131`) proves C's own edits with no new value and no duplicate run |
| C-013 | HYBRID V1+V2 | Release testing owns the install proof; nothing required after the tag (V2); V1's `anchor_commit` baseline makes skipping safe |
| C-014 | V1 | One-line markers satisfy PRC2 (`post_release_command_contract.yaml:89`) and free about 24 lines |
| C-015 | V1 | Exact pin list, including the worker-contract key at `:3742` changing while `:3750` stays verbatim |
| C-016 | V2 | Names the reversal of `a41d1c2ed` as risk R1; V1 reverses it without saying so |
| C-017 | HYBRID V1+V2 | Keep the Step 6 title and pins `test_release_procedure.py:41-42` as the repair path (V1); 1269 prints `next: none` (V2) |
| C-018 | V1 | Folding into item 6 keeps "item 9" (`release-procedure.md:25,73,184`) true (V2 equal) |
| C-019 | HYBRID V1+V2 | V1's key (tag, else a `vN.N.N` version) plus V2's not-an-ancestor-means-ground-up guard |
| C-020 | V1 | Reuses `anchor_commit` and `"tag": null` from `master-51f0c9a1/post-release-manifest.json:5,7` |
| C-021 | HYBRID V1+V2 | V1's unchanged interface plus V2's repair-only role after the tag (V3's no-relabel rule applies) |
| C-022 | V1 | Only `failed` stops; a gap is "a correct outcome" (`SKILL.md:59`) (V2 equal) |
| C-023 | V3 | Only V3 covers reruns; V1 should adopt the "docs commit exists, PR absent" row as one line |
| C-024 | V1 | New stop code `E-DOCS` and about 72 of 80 lines, the most margin; V3 names no code |
| C-025 | V1 | Invokes the command as prep already does for pr-submit (prep `SKILL.md:27`) (V2 equal) |
| X-001 | V1 | No script change, per `seed-brief.md:32` (V2 equal) |
| X-002 | V1 | A smoke of C's own edits; V2 runs nothing, V3 runs the full proof twice |
| X-003 | V1 | Removing the STOP is the issue's ask; the version STOP keeps the safety |
| X-004 | V2 | The after-tag run is optional, so `next: none` is honest; Step 4 already proves the tag (`release-procedure.md:154`) |
| X-005 | V1 | REQ-1374006 rules out fixed nested names; costs one edit at `test_release_prep_protocol.py:91` |
| X-006 | V1 | STOP (V3 agrees); a WARN lets a wrong anchor document the wrong release |
| X-007 | V1 | V1 lists its cuts and meets `seed-brief.md:31-32` (V2 equal); V3 does not address the constraint |
| A-001 | HYBRID V1+V3 | Both pin the output directory; none states that the prep run is the standing authorization |
| A-002 | NONE | No variant handles a stale installed copy; V1 §8 touches only the 6.4.0 transition |
| A-003 | NONE | All leave the `Task` tool question unverified; the fallback at `SKILL.md:304` softens it |
| A-004 | V2 | Only V2 guards beyond the shape-only legs (`release_prep.py:569-583`) |
