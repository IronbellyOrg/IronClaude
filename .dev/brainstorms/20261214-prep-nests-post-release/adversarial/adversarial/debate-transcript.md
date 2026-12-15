# Adversarial Debate Transcript

## Metadata
- Depth: standard (Round 1 parallel, Round 2 sequential, Round 2.5 invariant probe, Round 3 skipped)
- Rounds completed: 2 debate rounds plus the Round 2.5 probe
- Convergence achieved: 100% of diff points agreed (42 of 42) by the majority rule; see Convergence Assessment for the invariant gate
- Convergence threshold: 75%
- Focus areas: All, with the eight orchestrator points (a) to (h) mapped in the diff analysis
- Advocate count: 3 (V1 opus:architect on opus, V2 sonnet:analyzer on sonnet, V3 haiku:backend on haiku; all `general-purpose` agents)
- Agent failures: none; no retries
- Owner correction received mid-run (14 Dec 2026, 5:50 PM Central): all size limits struck; affected rows re-scored and marked in the Scoring Matrix. Round 1 and Round 2 statements are kept as written, because they are records of what the advocates argued

## Round 1: Advocate Statements

Executed in parallel (three Agent calls in one message): V1 advocate on opus, V2 advocate on sonnet, V3 advocate on haiku, each `general-purpose`, each given its own variant, the other two, the diff analysis, the seed brief, the enrichment facts and the repo. The full statements, including each advocate's 42-row per-point verdict table, are kept on disk: `debate-round1-v1-opus-architect.md`, `debate-round1-v2-sonnet-analyzer.md`, `debate-round1-v3-haiku-backend.md`. The prose below is copied from those files; the verdict tables are aggregated into the Scoring Matrix.

Omission check (A-001 to A-004): every advocate answered all four. No `[OMISSION]` flags.

### Variant 1 Advocate (opus:architect)
**Position**: Variant 1 is the smallest design that meets every success criterion: no new command flag, no script change, one parameter table and three Wave 2 lines in prep, and an anchor rule (the tag if it exists, else `HEAD`, which must hold the version) that reuses field names the repo already wrote once. It has real gaps (a shape-only guard on prep's five files, no rerun shortcut, a weak after-tag run), and it adopts Variant 2's and Variant 3's fixes for them.

**Steelman of Variant 2**: Variant 2 alone proves the bug from git (the 6.0.0 docs commit is not in tag `v6.0.0`) and fixes exactly that cause. Its explicit `--anchor` leaves a plain `/sc:post-release vX.Y.Z` run as it is today, so the pins at `tests/skills/test_post_release_base_branch.py:123-137` and `tests/skills/test_release_prep_protocol.py:90-95` stay green. `--protect` guards prep's five files by content, and `--install defer` reports honestly instead of installing twice. What it gets right: the root cause, the untagged lineage check, "nothing required after the tag", naming the `a41d1c2ed` reversal, and the stage-line risk R6.

**Steelman of Variant 3**: prep is a long, interruptible run, and a design that only works on the happy path will fail on the first real release. Variant 3 treats every rerun state as a case (retry table), refuses when `integration` moves under the prep branch (`base_moved`), never lets an install claim rest on an uncommitted script edit, and makes completeness something a script can check. What it gets right: the rerun problem is real and Variants 1 and 2 are silent on it; the post-release skill does say it is invoked only by the command (`SKILL.md:30,37`), a conflict V3 alone names; and its warning never to relabel a merged pre-tag manifest's `tag` is a fair hit on V1's after-tag run.

**Key strengths claimed**:
1. The command gets no new flag (V1 §2); the post-release test file states "the command takes no new flag" (`tests/skills/test_post_release_base_branch.py:119`). V2 adds three flags and V3 adds `--commit`.
2. The version check catches the wrong branch and a typo (V1 §2 item 3, §6): with no tag, the version bump is the only link between a commit and a version, so a mismatch stops the run; today's text is a warning that continues "anchored to the tag" (`SKILL.md:72`).
3. Prep passes `--output` explicitly (V1 §4): without it the sync may fall back to `.dev/releases/current/<version>/` (`SKILL.md:219`), excluded by the stage line, and may ask about the directory (`SKILL.md:221`), which prep forbids (prep `SKILL.md:60`).
4. `scripts/release_prep.py` does not change (V1 §5): `_dirty` runs only through `_tree_step` (`:350-357`) after `_pr_step` (`:445-448`); legs pinned (`:586-595`; `test_check.py:90-91`); `PREP_MERGED` prints the merge commit (`:682-688`).
5. Field names come from the repo's own untagged run: `"tag": null` and `anchor_commit` (`docs/testing/master-51f0c9a1/post-release-manifest.json:5,7`).
6. The report says what still needs the tag: `Needs the tag:` meets REQ-1374002 (`.dev/issues/1374/issue-summary.md:70`).
7. Workstream C keeps the install it already has: the package class installs in a throwaway environment (`SKILL.md:131`) and checks `--version` (`refs/workstream-playbook.md:95`), satisfying "re-run to green" (`:102`).
8. The nesting rule covers both nested skills: `PR_OPEN` replaces the fixed `/sc:pr-submit` (prep `SKILL.md:16,27`), per REQ-1374006 (`issue-summary.md:74`).
9. The size plan keeps the eval passing: PRC2 greps only the two literal markers (`post_release_command_contract.yaml:89`), so the full RUN/RESULT blocks can move to a ref, freeing about 24 lines.

**Weaknesses identified in Variant 2**:
- The nested call has no `--output`, leaving the `.dev/releases/current/` fallback (`SKILL.md:219`) and the output-directory question (`SKILL.md:73,221`) live inside a prep run that may not ask questions (prep `SKILL.md:60`).
- Three new flags change a frozen interface (`test_post_release_base_branch.py:119`); `--install defer` adds a fifth `c_e2e_result` value (`SKILL.md:269,291`) and lets install-script edits reach the prep PR un-run, against `refs/workstream-playbook.md:102`.
- It keeps a fixed skill name in the Waves (`/sc:pr-submit`), which REQ-1374006 rules out; repo precedent (release testing names `/sc:pr-submit` directly, `sc-release-testing-protocol/SKILL.md:32,46`) favours V2, so this is a requirement point, not a style point.
- It only warns on a version mismatch; a wrong `--anchor` sha documents the wrong release with only a warning.

**Weaknesses identified in Variant 3**:
- It breaks "Minimal and surgical" and "a thin command around a read-only script" (`seed-brief.md:31-32`): two modes, a ninth leg (breaks `test_check.py:90-91`), two words, three tokens, a new field, `hashlib`, a wider `_dirty` (`release_prep.py:306-318`); claims 80 lines without counting.
- It calls the protocol skill directly, which the skill forbids (`SKILL.md:30,37`).
- It runs the full install proof twice; the script installs only commits (`e2e-install.sh:70-71`), so every script fix forces an extra commit and anchor.
- It only passes a `success` result, but "A documented gap ... is a correct outcome" (`SKILL.md:59`).
- It edits release testing as well (`--docs-only`), widening issue 1267; most decisions carry no line citation.

**Concessions**:
1. The second `check` does not guard bytes (A-004): `notes` only looks for template tokens (`release_prep.py:569-583`), the changelog legs check structure (`:507-539`). Adopts a caller-side guard: after the sync, `git diff --quiet HEAD -- <the five paths>`, and on a difference V2's `git restore -- <the five paths>`.
2. No rerun shortcut (C-023): adopts V3's "Docs commit exists, PR absent" as one line: skip `DOCS_SYNC` when `HEAD` is already `docs(release): sync the docs of X.Y.Z`.
3. The after-tag run is weak (C-013, C-021, X-004): Step 4 already proves the tag points at the merge commit (`release-procedure.md:150,154`); filling `tag` in a merged pre-tag manifest relabels a record (V3 §7). Accepts V2: nothing required after the tag, 1269 prints `next: none`; keeps Step 6's two pinned commands (`test_release_procedure.py:41-42`) as the repair path.
4. V2's lineage check is better than "not applicable" for a standalone untagged run (C-002).
5. V1 reverses `a41d1c2ed` without naming it (the test is named `test_tag_resolution_is_exact_and_untagged_route_is_gone`, `test_post_release_base_branch.py:123`).
6. The version STOP would have blocked the one real untagged run (metadata `6.1.0` recorded as "not a blocker", `master-51f0c9a1/post-release-manifest.json:8`).
7. `PR_OPEN` costs one test edit (`test_release_prep_protocol.py:91`); V2's root-cause section is better.

**Shared-assumption responses**:
- A-001: QUALIFY. `--output` removes the directory question (`SKILL.md:73,221`); the sync never commits inside prep, and a package-class install uses a throwaway environment (`SKILL.md:131`), not a "shared/real target" (`SKILL.md:336,347`). Holds only if the `DOCS_SYNC` row also says the prep run is the standing authorization and the sync asks nothing.
- A-002: QUALIFY. Holds only when the installed copy is the new one; an older copy still STOPs at `SKILL.md:71` with no RESULT block. Prep must treat a missing RESULT or `status` as `failed` (`E-DOCS`).
- A-003: QUALIFY. Prep lists no `Task` (prep `SKILL.md:4`); post-release does (`SKILL.md:4`); runtime effect UNVERIFIED; fallback is a direct pass with reduced rigor (`SKILL.md:159,304`).
- A-004: REJECT. The legs test shape, not content (`release_prep.py:569-583`, `:507-539`); fix is concession 1.

### Variant 2 Advocate (sonnet:analyzer)
**Position**: Variant 2 is the best-evidenced design and the safest on the existing tests: it proves the root cause from git, changes zero lines of `scripts/release_prep.py`, keeps the Waves test green, and gives the sync an explicit anchor. It is not the smallest everywhere, so the merged design should take V2 as the base and add V1's explicit `--output` and `anchor_commit` field name, an unconditional restore of the five paths, and V3's one-line rule for a rerun after the docs commit exists.

**Steelman of Variant 1**: V1's strongest case is interface size: no flag; tag if one exists, else `HEAD`; the command keeps `<version>` and `--output` only. It keeps C's existing smoke, so no `--install` flag and no new `c_e2e_result` value. It declares both `DOCS_SYNC` and `PR_OPEN`, matching the seed rule of no fixed skill names. It passes `--output docs/testing/vX.Y.Z/`, closing the `.dev/releases/current/<version>/` fallback hole (`SKILL.md:219`). It reads the eval correctly: PRC2 greps only the opening markers (`post_release_command_contract.yaml:89`). V1 and V2 agree on the rest: no script change, `_dirty` untouched (`release_prep.py:350-357`), a second commit in the same prep PR.

**Steelman of Variant 3**: V3 treats the nested run as an operations problem: a chat "success" must not admit prep, so it saves a manifest with hashes and lets the script check it. It has the only retry table and a re-anchor rule when C fixes an install script, honoring "a change you didn't re-run to green is not done" (`refs/workstream-playbook.md:102`). It spots the true conflict that the skill is "invoked ONLY by" its command (`SKILL.md:30,37`). Its install proof is real, not deferred.

**Key strengths claimed**:
1. Root cause from data (U-001), re-run: `v6.0.0` is `3f3b34a26`, `merge-base --is-ancestor v6.0.0 bc3d796aa` exits 1, `git tag --contains bc3d796aa` lists `v6.1.0`. The cause is the tag-only anchor at post-release `SKILL.md:57,71,89`.
2. Zero script change with a leg-by-leg reason: legs at `release_prep.py:586-595`, pinned by `test_check.py:90-91`; `test_script_rules.py:115` pins the script's imports.
3. The Waves test stays green unchanged (`test_release_prep_protocol.py:90-95`); the first-`git add` pin (`:80-82`) and check-before-commit (`:72-77`) also hold.
4. Landing options B to D are rejected with lines: option C races `release-procedure.md:104` and `:75`; option D hits `head_moved` (`run.md:70`); readiness reads only version places, tag and `[Unreleased]` (`promote.sh:205-246`).
5. Standalone behavior unchanged by default: with no `--anchor`, the tag lookup and pinned strings (`test_post_release_base_branch.py:123-137`, `:132`) stay.
6. It names the reversal of #1270 as risk R1 and keeps the "pre-tag" and "whose name contains it" absence checks (`:136-137`).
7. Step 6 loses the false "line 74" citation (`release-procedure.md:195`) and the stale guides (`:201`), and no after-tag docs PR is left to ship a release late.

**Weaknesses identified in Variant 1**:
- The after-tag run is a docs PR after the tag that "ships with the next release": the issue's bug in smaller size, plus a Step 6 branch even when "nothing changed"; optional, so dead weight under a "minimal" brief.
- Implicit tag-else-`HEAD` means a standalone run on the wrong branch silently becomes untagged; V1 needs a new STOP and deletes the sentence pinned at `test_post_release_base_branch.py:132`.
- Moving `/sc:pr-submit` into `PR_OPEN` edits prep lines 16 and 27 and flips `test_release_prep_protocol.py:91` to `set()`; the issue asks to nest post-release, not to re-plumb pr-submit.
- The second `check` is V1's only guard; `notes` only looks for template tokens (`release_prep.py:575-583`) (A-004).
- Its "same-version untagged ranks below tagged" tie-break exists only because of the after-tag run.

**Weaknesses identified in Variant 3**:
- Breaks the seed's limits (`seed-brief.md:31-32`); pins that must change: word set and `SHAPE` regex (`test_script_rules.py:13-27`), import whitelist (`:115`, no `hashlib`), eight-leg pin (`test_check.py:90-91`).
- Its `_dirty` rewrite (`release_prep.py:306-318`) lets a manifest written by the sync decide which paths count as clean: the check trusts the thing it should check.
- Calling `sc:post-release-protocol` directly needs a trigger edit (`SKILL.md:30,37`); defaulting `--commit` to `HEAD` changes standalone behavior for every old-release run.
- A fresh green install inside prep cannot be done before commit (`e2e-install.sh:70`), so a normal prep needs three commits.
- Low citation density (S-005).

**Concessions**:
- V2 does not pass `--output` (`SKILL.md:219,221`); V1's explicit `--output` is right and V2 should add it to `DOCS_SYNC_ARGS`.
- V2's `git restore` runs only on `CHECK_FAILED`; a reworded note passes the legs, so the restore must be unconditional.
- V2 adds three flags, a `deferred` value (`SKILL.md:269,291`) and `E-SYNC`; V1's keep-C's-smoke route adds none of the first two, so on C (C-012, X-002) V1 is the smaller change. The prep return contract (`SKILL.md:32`) names only Wave 0 and `E-CHECK` stops; a new code needs a clause there.
- V2 over-reads PRC2: only the opening markers must stay (`yaml:89`).
- The field should be `anchor_commit` (V1's name, from the earlier untagged manifest), not `anchor`.
- No rerun rule: Wave 2 skips finished page items (`already_final`) but would rerun the sync over an existing docs commit; V3 is right on this.
- `docs/testing/` also holds `release/`; the three-manifest baseline claim stands.
- V2 reverses a one-day-old decision (#1270); the owner's reason is not in the repo.

**Shared-assumption responses**:
- A-001: QUALIFY. With `--anchor` the tag lookup at `:69` is skipped, the sync never commits (`:336`), and `--install defer` runs no install; holds only if `--output docs/testing/vX.Y.Z/` is also passed.
- A-002: QUALIFY. The Skill tool reads the installed copy first and the project `.claude/` copy second; an old copy still STOPs at `SKILL.md:71`. Holds if the new post-release is installed before prep is, and prep treats a missing `status` as `failed`.
- A-003: QUALIFY. Prep allows no `Task` (`SKILL.md:4`, pinned by `test_release_prep_protocol.py:41`); not verified at run time; the fallback (`SKILL.md:304`) is acceptable only if prep prints the reduced-rigor note.
- A-004: REJECT. `notes` only looks for template tokens (`release_prep.py:575-583`); `--protect` is a request, and a restore after a failed check does not run when the check passes; make the restore unconditional before staging.

### Variant 3 Advocate (haiku:backend)
**Position**: Variant 3 contributes the strongest rules for preserving evidence and retrying safely, but its full script extension is too large for this request. It favors Variant 1's small integration, Variant 2's explicit commit input, and Variant 3's rule that evidence must keep the identity of the code actually checked.

**Steelman of Variant 1**: moving the call before the pull request solves the timing defect without building a new release gate. It gets the separation of jobs right: prep already commits before opening its pull request, and its merged check hands the merge commit to testing (prep `SKILL.md:23-28`; `release_prep.py:682-688`). Its own install smoke respects the requirement to rerun changed scripts (`refs/workstream-playbook.md:102`). The smallest complete proposal should start here.

**Steelman of Variant 2**: an explicit commit input removes ambiguity while keeping the old standalone command usable. It gets install ownership right: release testing requires a record for the exact head being merged (`sc-release-testing-protocol/refs/run.md:64-75`). Deferral is honest if recorded as deferral. Its weakness is adding three options and a skip value to obtain it.

**Key strengths claimed**:
1. V3 §8 preserves the distinction between completed evidence and an interrupted attempt; the protocol already records aborted runs and forbids inventing a completion block (`SKILL.md:230-241`). Keep the retry table, not necessarily its new routing states.
2. V3 §2 and §9 name the commit actually installed and require checking its reported version; the runner prints the version but has no equality assertion (`e2e-install.sh:262-272`).
3. V3 §5 stages only planned output; the consolidated plan already gates writers (`SKILL.md:165-171`). This benefit does not require hashes.
4. V3 §6 keeps a recorded commit as the next baseline instead of silently substituting a later tag; the additive rules require accounting for every changed entry (`refs/additive-diff.md:61-62`).

**Weaknesses identified in Variant 1**: §4 overstates its second check: `notes` only rejects template tokens and the changelog check keeps baseline lines rather than comparing files (`release_prep.py:522-539,569-583`). §4's broad staging excludes every task package under `.dev`, contrary to the staging rule (`CLAUDE.md:35-37`). §6 can substitute a later tag for the last scanned commit when choosing a baseline, hiding changes between the scan and the tag if the optional follow-up was skipped (`refs/additive-diff.md:61`).

**Weaknesses identified in Variant 2**: §4's automatic restore can discard useful edits and does not run when a wrong edit still passes the structural checks (`release_prep.py:569-583`); a direct comparison with the metadata commit is the missing verification. The same broad staging excludes task packages (`CLAUDE.md:35-37`). The skip value `none` permits completing prep without the work. §6's preference for a later tag over the recorded scan has V1's missed-change problem (`refs/additive-diff.md:61-62`).

**Concessions**: the minimal-scope objection is correct (X-007): V3 §4, §5 and §9 turn today's two-subcommand interface (`release_prep.py:700-718`) into a documentation-evidence validator, against the seed's narrow scope and substitutable-skill rule (`seed-brief.md:31-34`); reading one skill's manifest, hashes and transcripts couples prep to its internals. Drop the modes, words, tokens and hashes from this change. The fresh-green requirement overrides the permission to carry forward an unchanged install result (`refs/additive-diff.md:42`); V1's smoke plus release testing's final proof is smaller. The default `HEAD` changes today's tagged standalone meaning (`post-release.md:15,35`); V2's explicit override preserves it. The size budget is not measured; the error-code mapping is unfinished. A justified documentation gap should not become a new release blocker (`SKILL.md:285-292`). No tests, builds or installs were run; runtime skill resolution and nested tool permissions remain unverified.

**Shared-assumption responses**:
- A-001: QUALIFY. Requires an explicit output path and only actions already authorized by the person (prep `SKILL.md:60`; post-release `SKILL.md:221,347`); otherwise stop with the missing authorization, not an invented yes.
- A-002: QUALIFY. The resolved installed copy must be checked for commit-input support before nesting; source change and local copies are separate (`CLAUDE.md:112-120`); today's source still stops without a tag (`SKILL.md:71`).
- A-003: QUALIFY. Prep lists no agent-spawning tool, post-release lists `Task` (both `SKILL.md:4`); require a runtime check or an approved direct pass.
- A-004: REJECT. The second check does not prove byte preservation (`release_prep.py:569-583`); compare protected paths with the metadata commit, review intentional wording changes separately.

## Round 2: Rebuttals

Executed sequentially in input order (V1, then V2, then V3). Each advocate received all Round 1 statements, every earlier Round 2 rebuttal, and the list of criticisms raised against its own variant. Full rebuttals with the updated 42-row verdict tables are on disk: `debate-round2-v1-opus-architect.md`, `debate-round2-v2-sonnet-analyzer.md`, `debate-round2-v3-haiku-backend.md`.

**Orchestrator fact-check notes** (neutral; the same list was given to every later Round 2 advocate; each was re-read by the orchestrator at HEAD `7543a9b52`):
- FC-1: post-release `SKILL.md:268` writes `workstream_results` as `{"A":{"updated":N,"created":N,"gaps":N,"verified":bool},...}` and `:290` describes `{updated, created, gaps, verified}`. These are counts, not path lists; the return contract (`:283-292`) names only `report_path` and `manifest_path` as paths. The V1 Round 2 claim that exact-path staging can read "every path in the result's `workstream_results` `updated` and `created` lists" is not supported by the cited line.
- FC-2: `release-procedure.md:85` defines `<reviewed-head-sha>` as the release PR's `headRefOid`; `:121` requires the release merge tree to equal that head's tree. It says nothing about the prep anchor's tree.
- FC-3: `CLAUDE.md:35-37` is the ".dev/tasks/ is always staged" rule; post-release `SKILL.md:118` lists "tech notes under `.dev/`" in B's surface and `:119` lists `pyproject.toml` in C's. (V1's Round 2 citations of `:118` and `:119` are correct.)
- Also confirmed for V1 Round 2: `scripts/release_prep.py:620-632` (`_merge_commit` takes any `mergeCommit` oid) and `:655` (`check --pr` reads `<commit>^1`).

### Variant 1 Rebuttal (opus:architect)
**Response to criticisms**:
1. CONCEDE. V1 §7 itself says the after-tag docs PR "ships with the next release" and says "open the PR anyway" when nothing changed (`variant-1-opus-architect.md:217,223`). The after-tag run is dropped. Step 6 becomes a repair path only (a failed sync, or a release made with the old prep), and its two pinned commands stay as that repair (`tests/docs/test_release_procedure.py:41-42`). Issue 1269 prints `next: none`.
2. COUNTER, with one concession. The run is not silent: an untagged run STOPs unless the version metadata at `HEAD` equals `<version>` (V1 §6), and it records `anchor_kind: head` plus a `Needs the tag:` line. The goal is that post-release "stop requiring an existing tag" (`seed-brief.md:17`); V2 keeps that requirement for every standalone run. V2's `--anchor` also reopens an untagged route, so the test name `test_tag_resolution_is_exact_and_untagged_route_is_gone` (`test_post_release_base_branch.py:123`) turns false under V2 too: V2 keeps the string, not the decision. Concession: in Round 1 V1 said this test file forbids a new flag; it only asserts that `--base` is absent (`:120`), and its comment limits itself to "a file the release work never edits" (`:119`). V2's flag does not break it.
3. COUNTER. REQ-1374006 says "Nested skill choices use shared parameters with defaults, not fixed names" (`.dev/issues/1374/issue-summary.md:74`); the seed repeats it (`seed-brief.md:26,33`). Prep's `/sc:pr-submit` is a nested skill choice (prep `SKILL.md:16,27`). The default stays `/sc:pr-submit --monitor 3` (`seed-brief.md:35`), so the cost is two lines and the one assertion at `test_release_prep_protocol.py:91`. If the owner reads the issue narrowly, this is a clean flip.
4. CONCEDE, and the guard changes. The legs test shape (`release_prep.py:507-539`) and template tokens (`:575-583`). V1 replaces the second `check` with `git diff --quiet HEAD -- <the five paths>`; on any difference, STOP `E-DOCS` with the tree left as it is. That proves bytes and makes a second `check` redundant, because prep commits exactly the files that passed the first one (prep `SKILL.md:24-26`). No unconditional `git restore`: C's glob includes `pyproject.toml` (post-release `SKILL.md:119`), so a restore could throw away a real C edit while the sync's report still lists it as updated. A stop that leaves the tree for a person matches `E-CHECK` (prep `SKILL.md:42`).
5. CONCEDE. With the after-tag run gone, the same-version tie-break goes too.
6. CONCEDE the stage line. `CLAUDE.md:35-37` says `.dev/tasks/` is always staged. A prep run makes no task package, and prep's own stage line names only five paths (prep `SKILL.md:25`), so nothing is lost today. But the `.dev` exclusion drops B's "tech notes under `.dev/`" (post-release `SKILL.md:118`). Proposed fix: stage `docs/testing/vX.Y.Z/` plus every path in the result's `workstream_results` `updated` and `created` lists (`SKILL.md:290`), read from the published return contract (`SKILL.md:281`). [Orchestrator note: see FC-1; those fields are counts, so this fix needs another source of the written paths.]
7. CONCEDE: §6 and §7 disagree. §6 takes the tag "when the tag now exists, else its `anchor_commit`" (`variant-1-opus-architect.md:166`); §7 says a skipped after-tag run "diffs from its `anchor_commit`" (`:217`). By the next release the tag always exists, so §6 never scans what merged between the anchor and the tag, the missed delta that `refs/additive-diff.md:61` forbids. Fix: the base is the manifest's `anchor_commit` when it records one, else its tag.

**Updated assessment**: V2 still has the best root-cause and landing evidence and is right that nothing should run after the tag; its open weaknesses are `--protect` as a mere request, a restore that runs only on `CHECK_FAILED`, the same tag-first baseline flaw, and the same `.dev` gap in its stage line; `--install defer` is not needed once C keeps its smoke. V3 keeps its script extension out of scope (conceded X-007), but three of its principles now carry the merged design: stage exact paths, diff from the recorded commit, skip the sync on a rerun when the docs commit exists. The revised V1: no after-tag run and no tie-break; baseline from `anchor_commit`; a five-path byte diff with an `E-DOCS` stop in place of the second `check`; exact-path staging; one rerun-skip line; and an `E-DOCS` clause in prep's return contract (prep `SKILL.md:32`).

**New evidence**: the return contract names `report_path`, `manifest_path` and `workstream_results` (`SKILL.md:288-290`) [see FC-1]; B scans `.dev/` notes (`:118`); C's list holds `pyproject.toml` (`:119`), one of prep's five paths (prep `SKILL.md:15`); the no-flag test checks only `--base` (`test_post_release_base_branch.py:120`). The prep merge is not checked for two parents: `_merge_commit` takes any `mergeCommit` oid (`release_prep.py:620-632`) and `check --pr` reads `<commit>^1` (`:655`), so whether a prep anchor stays an ancestor of later `integration` depends on how the owner merges (UNVERIFIED); an "anchor must be an ancestor, else ground-up" guard could force a full rerun after a squash merge.

**Verdict changes (Round 1 to Round 2)**: S-001 V1 to HYBRID V1+V2; S-005 V1 to HYBRID V1+V2; C-005 HYBRID V1+V2 to HYBRID V1+V3; C-006 HYBRID V1+V2 to HYBRID V1+V3 (byte diff, STOP not restore); C-008 V2 to V3 (exact paths); C-013 HYBRID V1+V2 to V2; C-019 HYBRID V1+V2 to HYBRID V1+V3 (base is the recorded `anchor_commit`, no ancestry filter); X-001 and X-007 V1 to HYBRID V1+V2; A-004 V2 to HYBRID V1+V3. All other verdicts unchanged.

### Variant 2 Rebuttal (sonnet:analyzer)
**Response to criticisms**:
1. CONCEDE, with a fix. `DOCS_SYNC_ARGS` gains `--output docs/testing/vX.Y.Z/`. The command already takes `--output` (post-release `SKILL.md:65`), so this is no new flag; the `.dev/releases/current/` fallback (`:219`) and the directory question (`:221`) are not reached. The boundary text allows a commit or install on "standing authorization" (`:336`), so the prep call line also says the prep run is that authorization. Nothing else in the nested run needs a question: `--anchor` skips the tag lookup, and `--install defer` runs no install.
2. COUNTER on `--anchor` and `--protect`, CONCEDE the cost of `--install defer`. `--anchor` is the owner's "chosen code anchor" (`issue-summary.md:70`, REQ-1374002) made explicit; the only flag test checks that `--base` is absent (`test_post_release_base_branch.py:120`). `--protect` stays because, without it, C's own surface (`pyproject.toml`, `SKILL.md:119`) means a legitimate C edit would stop every prep run. `deferred` is a real cost; the edit is not unrun forever, because release testing installs the staging head that holds it. V1's smoke (`refs/workstream-playbook.md:95`) is the smaller route for the package class; for `vm-e2e` (`:93`) it needs a VM the sync may not provision without confirmation (`SKILL.md:336`). C is now a HYBRID and stays a flip row.
3. CONCEDE. REQ-1374006 (`issue-summary.md:74`); prep names `/sc:pr-submit` at `SKILL.md:16,27`. Add a `PR_OPEN` row, default `/sc:pr-submit --monitor 3`; cost one line (prep skill 77 of 80) and the assertion at `test_release_prep_protocol.py:91`, which becomes `set()`.
4. CONCEDE. On the `--anchor` route, a version read from `git show <anchor>:pyproject.toml` that is not `<version>` is a STOP; the tagged route keeps its WARN (`SKILL.md:72`). This closes the ad hoc snapshot use of the earlier untagged run (`master-51f0c9a1/post-release-manifest.json:4,8`), which never needed a nested prep run.
5. CONCEDE the restore. The caller runs `git diff --quiet HEAD -- <the five paths>` after every sync and STOPs `E-SYNC` on any difference, leaving the tree for a person. `--protect` is the prevention, the diff the detection; the second `check` is dropped as redundant. That settles A-004.
6. CONCEDE the stage line, but V1's replacement does not work (FC-1): `workstream_results` holds counts (`SKILL.md:268,290`); exact paths would mean parsing the manifest, which V1 faulted in V3. Fix: the tree is clean at the prep commit, so `git add --update` takes every tracked edit, including B's tracked notes under `.dev/` (`:118`); then `git add --all -- . ':(exclude).dev'` takes new files; then `git add .dev/tasks` per `CLAUDE.md:35-37`.
7. CONCEDE. `DOCS_SYNC = none` is dropped: a parameter swaps the skill, it does not switch the step off. A stale installed copy (A-002) gives a missing `status`, which counts as `failed`.
8. CONCEDE: §2 and §6 disagree, and §6 is wrong. FC-2: the reviewed head is the `integration` head at release time (`release-procedure.md:85`), whose tree the merge commit equals (`:121`), and it can be later than the anchor (V2's own R3). So `<tag>..<new anchor>` skips what merged between the old anchor and the tag (`refs/additive-diff.md:61`); §6's "sees the same code either way" is false. New rule: `<prev_ref>` is the manifest's `anchor_commit` when it records one, else its tag (V1's field name, `master-51f0c9a1/post-release-manifest.json:7`).
9. CONCEDE the test name, COUNTER on the seed. `--anchor` reopens an untagged route, so the test name (`:123`) is false under V2; its body (`:126-137`) stays true, and the test is renamed. The seed's "stop requiring an existing tag" (`seed-brief.md:17`) is met: a run with `--anchor` needs no tag. Only a bare `/sc:post-release vX.Y.Z` keeps the tag STOP, as the message "run this after the release step" for a person who forgot the flag; V1's silent fallback to `HEAD` turns that typing error into an untagged run that only the version STOP catches.

**Response to the Variant 1 rebuttal**: exact-path staging from the return contract: REJECT (`SKILL.md:268` writes counts, FC-1). Five-path byte diff that STOPs: ACCEPT; V2 keeps `--protect` so the stop is rare. "V2 keeps only a string": ACCEPT for the test name, REJECT for the design: both open an untagged route; V2's is typed, V1's is a silent fallback; REQ-1374002 says "the chosen code anchor" (`issue-summary.md:70`). Base from the recorded `anchor_commit`: ACCEPT, plus one point: V1's squash-merge worry (`release_prep.py:620-632`) breaks the "not an ancestor, so ground-up" guard, not the base; a two-dot diff compares two trees and does not need ancestry, so the guard becomes "if the old anchor object is missing locally, run that workstream ground-up", which `SKILL.md:101` already prefers when in doubt. `PR_OPEN` as a clean flip: ACCEPT.

**Updated assessment**: V1 has the smaller interface and the cleaner reading of REQ-1374006, and now agrees with V2 on no after-tag run, zero script lines and a five-path byte diff. Its remaining weak points: the version STOP is its only commit-to-version link (safe but not self-explaining for a mistyped version); its stage rule cannot be run (FC-1); its implicit `HEAD` fallback drops the tag-missing message for standalone runs. V3 stays out of scope for its script changes (`seed-brief.md:31-32`); its principles survive in prose with no script change (recorded commit as the next base, rerun skip, a stop that carries the reason); its manifest and hash validator remains the part to cut.

**New evidence**: the "no new flag" comment (`test_post_release_base_branch.py:119`) covers a file "the release work never edits" and the assertion (`:120`) only checks `--base`. The baseline needs the old anchor object, not its ancestry. Right after the prep commit, tracked files equal `HEAD` by construction (and `propose` refuses any other tracked change before edits start, `release_prep.py:350-357`), so `git add --update` sees only the sync's edits. The nested boundary text already allows "standing authorization" (`SKILL.md:336`), the hook for A-001.

**Verdict changes (Round 1 to Round 2)**: C-004 V2 to HYBRID V1+V2 (add `PR_OPEN`); C-006 V2 to HYBRID V1+V2 (`--protect` plus byte-diff STOP, no restore); C-008 V2 to HYBRID V2+V3; C-012 V1 to HYBRID V1+V2 (smoke for package class, defer for classes needing a VM); C-019 V2 to HYBRID V1+V3 (recorded `anchor_commit`); X-002 V1 to HYBRID V1+V2; X-003 V2 to HYBRID V1+V2; X-005 V2 to V1; A-004 V2 to HYBRID V1+V2. All other verdicts unchanged.

### Variant 3 Rebuttal (haiku:backend)
**Response to criticisms**:
1. CONCEDE. Withdraws both check modes, the ninth leg, routing words, refusal tokens, the saved-base field, hashes, manifest-based cleanliness and the release-testing gate; read-only was not small enough for `seed-brief.md:31-34`. Keeps frozen evidence identity, exact-path staging, recorded-baseline selection and explicit retries as protocol text, not script features.
2. CONCEDE. The extension breaks the eight-check pin (`tests/release_prep/test_check.py:90-91`), the fixed word set and last-line grammar (`tests/release_prep/test_script_rules.py:13-27`) and the import whitelist, which excludes `hashlib` (`:115`). Those test changes are withdrawn rather than weakening their boundaries.
3. CONCEDE. The unrelated-change detector uses a fixed allowance (`release_prep.py:306-318`); letting the writer's manifest enlarge it makes permission depend on writer output. Keep it unchanged; an interrupted run needs explicit recovery, not self-issued permission.
4. CONCEDE. The command-only restriction is explicit (post-release `SKILL.md:30,37`). Call the command through a parameter, as prep already calls submission through Skill (prep `SKILL.md:27`).
5. CONCEDE. Today's standalone input means an existing tag (`post-release.md:15,35`). Withdraws default `HEAD`; prefers V2's explicit commit override while preserving the tagged default.
6. CONCEDE. The runner resolves committed objects (`e2e-install.sh:70-73`). Withdraws the fresh full matrix inside prep; prefers C's existing throwaway smoke (post-release `SKILL.md:131`), with final proof owned by release testing.
7. CONCEDE. A documented gap is correct (`SKILL.md:59`). Withdraws success-only admission; keeps honest failure reporting without calling a red install complete (`:191,302`).
8. CONCEDE. Withdraws the documentation-only gate in testing (`variant-3-haiku-backend.md:249-253`), beyond the seed's surgical move.
9. CONCEDE. Its contract decisions lack nearby sources (`variant-3-haiku-backend.md:93-111,123-136`).

**Response to the Variant 1 and Variant 2 rebuttals**: Steelman: V1's revised byte comparison stops rather than discards edits; V2 preserves standalone selection and drops its skip option; both retain V3's baseline and rerun principles without script expansion. Baseline: accept, with a limit: use the saved scan commit, not the later tag; the release page equates the shipped tree with the release PR's reviewed head, not the prep anchor (`release-procedure.md:85,121`); this preserves later discovery of intervening changes but does not prove they were documented before this release; missing-baseline recovery should be explicit. Reruns: qualify: a docs commit's existence is not sufficient proof of reusable evidence; require a completed result for the same version and saved anchor, and review later source changes before skipping; the protocol forbids inventing RESULT after an abort (`SKILL.md:241`). Five protected paths: accept: stop on differences, never restore automatically (`release_prep.py:575-583` tests placeholders, not equality). Staging: neither replacement is complete: V1 mistakes counts for path lists (`SKILL.md:268,288-290`); V2's tracked-update step includes existing technical notes, but its exclusion still omits newly created technical notes under `.dev/` outside tasks (`:118`), and prep does not prove a clean tree: it permits untracked `.dev/` files (`release_prep.py:315-316`). Prefer reviewing changed and new paths against the approved plan (`SKILL.md:166-167`), staging explicit approved paths and task packages separately.

**Updated assessment**: prefer V2's explicit anchor with V1's smaller package-smoke approach and local parameter table; keep V3's preservation and retry principles, not its validator. The prose-only versions preserve the intended workflow, not machine-enforced evidence validation (today's script runs only its eight checks, `release_prep.py:586-595`); that tradeoff meets the scope. A completion message or a matching commit title does not prove source coverage (`SKILL.md:57`).

**New evidence**: prep accepts a merged commit ID without checking parent count (`release_prep.py:620-632`); accept V2's missing-object fallback rather than an ancestry requirement; if unavailable or uncertain, prefer a full scan (`SKILL.md:101`); this does not authorize reusing an old install pass. Actual file arrays live in the manifest template, not the return counts (`templates/post-release-manifest.json:30-47`); they can inform review without becoming cleanliness permissions. Nested tool permissions remain unverified (prep `SKILL.md:4` omits `Task`; post-release `SKILL.md:4` lists it).

**Verdict changes (Round 1 to Round 2)**: C-006 NONE to HYBRID V1+V3 (byte comparison); C-007 HYBRID V1+V3 to HYBRID V1+V2 (separate docs commit, no forced re-anchor); C-019 V3 to HYBRID V2+V3 (saved baseline tree, not an ancestry requirement); C-022 HYBRID V1+V3 to HYBRID V1+V2 (withdraw success-only gate); C-025 V3 to HYBRID V1+V2 (invoke the command); A-001 NONE to HYBRID V1+V2; A-004 NONE to HYBRID V1+V3. All other verdicts unchanged.

### Taxonomy coverage after Round 2
L1 (surface): S-001, S-002, S-003, S-005, S-006, C-024 all received verdicts from all three advocates. L2 (structural): 16 points, all addressed. L3 (state mechanics): 20 points, all addressed. No level has zero coverage, so no forced round was triggered.

## Round 2.5: Invariant Probe (summary)

One independent fault-finder (`general-purpose`, not an advocate) probed the emerging consensus with the six-category checklist, including the sufficiency challenge on "the docs ship in the tagged release". Full results: `invariant-probe.md` (assembled table) and `debate-round2.5-fault-finder.md` (raw findings and the 20-row gate table). 17 findings: 3 ADDRESSED, 14 UNADDRESSED (HIGH 3, MEDIUM 8, LOW 3).

The three HIGH items, in plain words:
- INV-004: the agreed five-path byte guard has no matching instruction to the sync, so a normal run in which workstream A edits `CHANGELOG.md` or workstream C edits `pyproject.toml` stops prep, and a rerun stops again. (Only V2 kept `--protect`; the majority had dropped it.)
- INV-015: release-testing fix pull requests change code after the docs were written, and nothing updates the docs for them, so the tag can carry docs that describe pre-fix behaviour.
- INV-016: the release page still opens the release PR from `integration` and lets later merges ride along, so the tagged tree is not limited to the prep merge commit the docs were written for.

Sufficiency verdict: the weak claim ("the docs commit reaches the tag") holds only if four gates the consensus did not show pass (agent fan-out inside prep, the byte guard, full staging, pr-submit's plan gate); the strong claim ("the shipped docs are current for the tagged code") is false as stated.

## Round 3: Final Arguments
Round 3 skipped: depth=standard.

## Scoring Matrix

Agreement rule (skill, convergence detection): a point is agreed when at least 2 of the 3 advocates name the same resolution. A HYBRID verdict counts toward each variant whose part it names for that point's core decision. Positions are listed as V1 advocate / V2 advocate / V3 advocate. Confidence follows the skill's calibration (unanimous 90-100, majority 60-89, +10 when the losing advocate conceded; never 100 unless every advocate conceded). Debate credit for the tiebreaker: a single winner gets 1 point, a two-variant hybrid 0.5 to each, NONE gets 0.

| Diff Point | Level | Round 1 positions | Round 2 positions | Winner | Confidence | Evidence Summary |
|------------|-------|-------------------|-------------------|--------|------------|-----------------|
| S-001 | L1 | V1 / HYB V1+V2 / V1 | HYB V1+V2 / HYB V1+V2 / V1 | HYBRID V1+V2 | 90% | Per-claim evidence labels in V1 and V2; V3 labels whole paragraphs |
| S-002 | L1 | V2 / V2 / V3 | V2 / V2 / V3 | V2 | 70% | Titles name root cause and risks; V3 advocate prefers its retry heading |
| S-003 | L1 | V2 / V2 / V2 | V2 / V2 / V2 | V2 | 92% | H3 subsections split the long evidence sections |
| S-004 | L2 | V2 / V2 / V2 | V2 / V2 / V2 | V2 | 95% | Root cause proven from git; re-run by the V2 advocate and the orchestrator |
| S-005 | L1 | V1 / HYB V1+V2 / V1 | HYB V1+V2 / HYB V1+V2 / V1 | HYBRID V1+V2 | 90% | 96 and 104 cited lines against V3's 6 |
| S-006 | L1 | HYB V1+V2 / HYB V1+V2 / HYB V1+V3 | same | HYBRID V1+V2 | 75% | V1's flip rows plus V2's risk list; V3 advocate adds recovery risks |
| C-001 | L3 | V1 / V2 / HYB V2+V3 | V1 / V2 / HYB V2+V3 | V2 | 65% | Explicit `--anchor <sha>` from prep, bare run keeps the tag lookup; V1 dissents on reading `seed-brief.md:17` as "no tag needed in any run" |
| C-002 | L3 | V2 / HYB V1+V2 / V1 | V2 / HYB V1+V2 / V1 | HYBRID V1+V2 | 80% | Nested run skips ancestry (`release_prep.py:358-363` already proves the base); standalone untagged run gets V2's inverted WARN |
| C-003 | L3 | V1 / V1 / HYB V1+V3 | V1 / V1 / HYB V1+V3 | V1 | 95% | STOP on version mismatch at an untagged anchor; V2 conceded in Round 2 |
| C-004 | L2 | V1 / V2 / V1 | V1 / HYB V1+V2 / V1 | V1 | 95% | `DOCS_SYNC` and `PR_OPEN` in a prep `## Parameters` table per REQ-1374006 (`issue-summary.md:74`); V2 conceded |
| C-005 | L2 | HYB V1+V2 / HYB V1+V2 / HYB V1+V2 | HYB V1+V3 / HYB V1+V2 / HYB V1+V2 | HYBRID V1+V2 | 85% | Version, `--anchor`, `--output docs/testing/vX.Y.Z/`; read `status` only. V1's Round 2 V3 part (paths from the return contract) is unsupported (FC-1) |
| C-006 | L3 | HYB V1+V2 / V2 / NONE | HYB V1+V3 / HYB V1+V2 / HYB V1+V3 | HYBRID V1+V3 | 92% | `git diff --quiet HEAD -- <five paths>` then STOP, no restore; all three agree; only V2 keeps `--protect` |
| C-007 | L2 | V2 / V2 / HYB V1+V3 | V2 / V2 / HYB V1+V2 | V2 | 92% | Same PR, second commit; options B to D rejected with lines (`release-procedure.md:75,104`; `run.md:70`) |
| C-008 | L3 | V2 / V2 / V3 | V3 / HYB V2+V3 / V3 | V3 | 65% | All three moved to staging exact reviewed paths; no runnable mechanism agreed (FC-1 voids V1's; V2's misses new untracked `.dev/` notes, `SKILL.md:118`, `release_prep.py:315-316`) |
| C-009 | L3 | HYB V1+V2 / V2 / V1 | HYB V1+V2 / V2 / V1 | HYBRID V1+V2 | 90% | No readiness-gate change (`promote.sh:204-246`); one wording line at release-testing `refs/run.md:74` |
| C-010 | L3 | V1 / HYB V1+V2 / V1 | V1 / HYB V1+V2 / V1 | HYBRID V1+V2 | 97% | `_dirty` unchanged; reached only through `propose` (`release_prep.py:350-357,445-448`); V3 conceded |
| C-011 | L2 | V1 / HYB V1+V2 / V1 | V1 / HYB V1+V2 / V1 | HYBRID V1+V2 | 97% | Zero script lines; V3 conceded the pins (`test_check.py:90-91`, `test_script_rules.py:13-27,115`) |
| C-012 | L3 | V1 / V1 / V1 | V1 / HYB V1+V2 / V1 | V1 | 90% | C keeps its throwaway smoke (`SKILL.md:131`, `workstream-playbook.md:95`); V2 keeps "defer for VM classes" as a flip row |
| C-013 | L2 | HYB V1+V2 / V2 / HYB V2+V3 | V2 / V2 / HYB V2+V3 | V2 | 92% | Release testing owns the proof; nothing required after the tag; V1 conceded |
| C-014 | L2 | V1 / HYB V1+V2 / V1 | V1 / HYB V1+V2 / V1 | NONE (re-scored; was V1 92%) | 90% | Size limits struck by owner correction: all three line plans served the struck 127-line target. What the advocates agreed on survives as the rule: move text only when the change needs it; any move keeps the PRC2 markers in the skill (`post_release_command_contract.yaml:89`) and the installed file list (`test_cli_install.py:217-222`) |
| C-015 | L2 | V1 / HYB V1+V2 / V1 | V1 / HYB V1+V2 / V1 | V1 | 80% (was 88%) | Exact pin list; the worker-contract table keys every git write line by text and scans refs too (`test_worker_contract.py:3169-3190,4958-4967`). After the size correction, V1's proposed new cap test (127 and 100 lines) is struck, and the existing cap assertions (`test_release_prep_protocol.py:56-57`, `test_release_prep_command.py:66-67`) must be removed or relaxed, which no variant says |
| C-016 | L3 | V2 / V2 / V2 | V2 / V2 / V2 | V2 | 97% | Names the `a41d1c2ed` reversal; V1 conceded it did not |
| C-017 | L2 | HYB V1+V2 / V2 / HYB V2+V3 | HYB V1+V2 / V2 / HYB V2+V3 | V2 | 85% | Step 6 repair-only, stale text removed, 1269 `next: none`; detail open: keep the two pinned commands (`test_release_procedure.py:41-42`) as the repair path (V1) |
| C-018 | L2 | V1 / HYB V1+V2 / V1 | V1 / HYB V1+V2 / V1 | HYBRID V1+V2 | 95% | Fold into item 6; "item 9" refs at `release-procedure.md:25,73,184` stay true |
| C-019 | L3 | HYB V1+V2 / V2 / V3 | HYB V1+V3 / HYB V1+V3 / HYB V2+V3 | HYBRID V2+V3 | 90% | The only Round 1 split. Base = recorded `anchor_commit`, else tag (V3 principle; V1 and V2 conceded their tag-first rules); missing anchor object means ground-up (V2) |
| C-020 | L3 | V1 / HYB V1+V2 / HYB V1+V3 | V1 / HYB V1+V2 / HYB V1+V3 | V1 | 92% | `anchor_commit`, `anchor_kind`, `"tag": null` reuse `master-51f0c9a1/post-release-manifest.json:5,7`; V2 conceded the name |
| C-021 | L2 | HYB V1+V2 / V2 / HYB V2+V3 | HYB V1+V2 / V2 / HYB V2+V3 | V2 | 90% | Standalone command = repair path and default engine |
| C-022 | L3 | V1 / HYB V1+V2 / HYB V1+V3 | V1 / HYB V1+V2 / HYB V1+V2 | HYBRID V1+V2 | 95% | Only `failed` stops; "a documented gap is a correct outcome" (`SKILL.md:59`); V3 conceded |
| C-023 | L3 | V3 / HYB V2+V3 / V3 | V3 / HYB V2+V3 / V3 | V3 | 90% | Rerun rules; skip the sync only when the docs commit exists with a completed result for the same version and anchor |
| C-024 | L1 | V1 / V1 / V1 | V1 / V1 / V1 | HYBRID V1+V2 (re-scored; was V1 92%) | 85% | Size limits struck by owner correction: the "widest line margin" reason is removed. Both V1 (`E-DOCS`) and V2 (`E-SYNC`) name a stop code, V3 names none; the V2 advocate called the two names equal |
| C-025 | L2 | V1 / HYB V1+V2 / V3 | V1 / HYB V1+V2 / HYB V1+V2 | HYBRID V1+V2 | 97% | Call the command; the skill is command-only (`SKILL.md:30,37`); V3 conceded |
| X-001 | L2 | V1 / HYB V1+V2 / V1 | HYB V1+V2 / HYB V1+V2 / V1 | HYBRID V1+V2 | 97% | No script change; V3 conceded |
| X-002 | L3 | V1 / V1 / V1 | V1 / HYB V1+V2 / V1 | V1 | 90% | Smoke of C's own edits; `e2e-install.sh:70` installs only commits |
| X-003 | L3 | V1 / V2 / V2 | V1 / HYB V1+V2 / V2 | V2 | 65% | Bare `/sc:post-release vX.Y.Z` keeps the tag STOP; the test is renamed because `--anchor` reopens an untagged route; V1 dissents |
| X-004 | L2 | V2 / V2 / HYB V2+V3 | V2 / V2 / HYB V2+V3 | V2 | 95% | `next: none`; V1 conceded |
| X-005 | L2 | V1 / V2 / V1 | V1 / V1 / V1 | V1 | 97% | `PR_OPEN`; the assertion at `test_release_prep_protocol.py:91` becomes `set()`; V2 conceded |
| X-006 | L3 | V1 / V1 / HYB V1+V3 | V1 / V1 / HYB V1+V3 | V1 | 97% | STOP on mismatch; V2 conceded |
| X-007 | L2 | V1 / HYB V1+V2 / HYB V1+V2 | HYB V1+V2 / HYB V1+V2 / HYB V1+V2 | HYBRID V1+V2 | 98% | V3 explicitly withdrew its script extension |
| A-001 | L3 | HYB V1+V3 / HYB V1+V2 / NONE | HYB V1+V3 / HYB V1+V2 / HYB V1+V2 | HYBRID V1+V2 | 88% | `--output` plus a call line stating the prep run is the "standing authorization" (`SKILL.md:336`) |
| A-002 | L3 | NONE / NONE / NONE | NONE / NONE / NONE | NONE | 90% | No variant handles a stale installed copy; all add "a missing RESULT or `status` counts as `failed`" |
| A-003 | L3 | NONE / NONE / NONE | NONE / NONE / NONE | NONE | 90% | Nested `Task` reach unverified by anyone; fallback at `SKILL.md:304` with a reduced-rigor note |
| A-004 | L3 | V2 / V2 / NONE | HYB V1+V3 / HYB V1+V2 / HYB V1+V3 | HYBRID V1+V3 | 95% | Assumption rejected by all three; byte diff plus STOP replaces the second `check` |

**Size limits struck by owner correction; re-scored without them.** The owner's coordinator correction (14 Dec 2026, 5:50 PM Central) removed every size limit. Re-scored rows: C-014 V1 (92%) to NONE (90%); C-024 V1 (92%) to HYBRID V1+V2 (85%); C-015 stays V1, confidence 88% to 80%. Debate credit (tiebreaker level 1) before: V1 18.0, V2 18.5, V3 3.5, NONE 2.0; after: V1 16.5, V2 19.0, V3 3.5, NONE 3.0 (total 42 both times). Agreed points before 42 of 42, after 42 of 42 (C-014 stays agreed: all three advocates agreed that any move keeps the eval markers and the installed file list; only the size-driven reason for moving is struck).

Debate credit (tiebreaker level 1), after the size correction: V1 16.5, V2 19.0, V3 3.5, NONE 3.0 (total 42).

## Convergence Assessment
- Points resolved: 42 of 42 (Round 1: 41 of 42, only C-019 split; Round 2: 42 of 42)
- Alignment: 100% (majority rule; 39 points unanimous or compatible across all three advocates, 3 points 2-to-1: S-002, C-001 and X-003)
- Threshold: 75%
- Taxonomy coverage: L1 6, L2 16, L3 20 points, all addressed; no forced round
- Invariant gate: 3 HIGH-severity UNADDRESSED invariants (INV-004, INV-015, INV-016)
- Status: BLOCKED_BY_INVARIANTS (agreement is above the threshold and every taxonomy level is covered, but HIGH-severity unaddressed invariants exist; `--depth standard` allows no Round 3)
- Unresolved points: none among the 42 diff points. Open sub-details carried into the refactor plan: the staging mechanism (C-008), whether Step 6 keeps its two pinned commands as the repair path (C-017), and `--protect` (C-006, re-opened by INV-004)
- Size correction: points resolved before 42 of 42, after 42 of 42; alignment before 100%, after 100%
