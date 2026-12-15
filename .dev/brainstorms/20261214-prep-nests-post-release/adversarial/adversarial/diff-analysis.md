# Diff Analysis: spec Comparison

## Metadata
- Generated: 2026-12-14T17:20:00-06:00 (US Central)
- Pipeline: /sc:adversarial Mode B (variants already generated), `--depth standard`, `--convergence 0.75`, not interactive, not blind
- Source: `.dev/brainstorms/20261214-prep-nests-post-release/seed-brief.md` (issue 1374: release-prep nests post-release, no tag needed)
- Variants compared: 3
  - V1 = `variant-1-opus-architect.md` (opus:architect, 344 lines)
  - V2 = `variant-2-sonnet-analyzer.md` (sonnet:analyzer, 325 lines)
  - V3 = `variant-3-haiku-backend.md` (haiku:backend, 339 lines)
- Repo state used for checks: working tree HEAD `7543a9b52`. Note: the local `origin/integration` ref now reads `2ca3f5ced`, four commits ahead of HEAD (all four touch `/sc:implement` and an observe golden, none touch release, prep or post-release files: `git log --oneline 7543a9b52..origin/integration`). Every line cited below was read at HEAD `7543a9b52`.
- Total differences found: 42 debate points (structural 6, content 25, contradictions 7, shared assumptions 4) plus 16 unique contributions
- Categories: structural (6), content (25), contradictions (7), unique (16), shared assumptions (4: UNSTATED 3, CONTRADICTED 1; 9 STATED documented, not promoted)
- Taxonomy levels (AD-5 auto-tagging, highest signal wins): L1 surface 6, L2 structural 16, L3 state mechanics 20. All three levels are covered.
- Similarity check: the variants differ on most decisions (well above the 10% threshold); the debate runs.
- **Size limits struck by owner correction; re-scored without them.** The owner's coordinator correction (14 Dec 2026, 5:50 PM Central) says there is no size limit on skills, commands or scripts: the 127, 100, 80 and 70 line figures were only the line counts of another skill used as a shape example. Re-scored points: C-014 (debate point (f)) severity before Medium, after Low (all three line plans rested on the struck 127-line limit; what remains is "move text only if the change needs it, keep the eval markers and the installed file list"); C-024 before "stop code names and size budgets" (Low), after "stop code names" only (Low); X-007 before cited "keeps prep at 80 lines without a line count" as part of the conflict, after that clause is struck and the conflict rests only on "Minimal and surgical" and the read-only thin-script architecture (impact High before, High after). Debate-point count before 42, after 42; taxonomy counts unchanged. Real technical constraints that are not size limits stay: pinned test wording, the installed file list (`tests/unit/test_cli_install.py:217-222`) and the worker-contract keys. New fact for the merged design: `tests/skills/test_release_prep_protocol.py:56-57` ("at most 80 lines") and `tests/commands/test_release_prep_command.py:66-67` ("at most 70 lines") assert the prep caps today; the change must remove or relax them (a test edit, not a design constraint).

## Structural Differences

All three variants keep the same 12 top-level sections in the same order (summary, anchor, workstreams, nesting, prep changes, post-release changes, standalone future, landing, install proof, tests and cuts, reuse, assumed answers). The structural differences are in depth and presentation.

| # | Area | V1 (opus:architect) | V2 (sonnet:analyzer) | V3 (haiku:backend) | Severity | Level |
|---|------|------|------|------|----------|-------|
| S-001 | Front matter and evidence labels | YAML front matter (`repo_head: 7543a9b52`); per-claim VERIFIED / INFERRED / UNVERIFIED | YAML front matter; per-claim `[V]` / `[I]` / `[U]` | No front matter; one label per paragraph (`[VERIFIED]` / `[INFERRED]`), sources listed at the end of VERIFIED paragraphs only | Low | L1 |
| S-002 | Section titles | Plain topic titles | §1 "Summary, root cause, thesis"; §12 "...and risks" | §4 "Nesting and script contract"; §6 "...and size budget"; §8 "Landing changes and safe retries" | Low | L1 |
| S-003 | Heading depth | H2 only, decisions in tables | H2 plus H3 in §1 (root cause, alternative explanations, thesis) and §6 (behavior changes, line plan) | H2 only, one sentence per line | Low | L1 |
| S-004 | Rationale depth in §1 | 5 bullets and a one-line thesis | Root-cause chain C1 to C3 with git evidence and four tested hypotheses H1 to H4 | Four labelled lines | Medium | L2 |
| S-005 | Citation density in decision text | Line citations on almost every decision row | Line citations on almost every decision row | Most decisions are INFERRED paragraphs with no line citation; citations cluster in the few VERIFIED paragraphs | Medium | L1 |
| S-006 | Shape of §12 | 15 flip rows (question, answer, effect of flipping) | 9 flip rows F1 to F9 plus 7 risks R1 to R7 | 11 flip rows plus an operational-risks paragraph | Low | L1 |

## Content Differences

Debate points (a) to (h) of the orchestrator brief map to: (a) C-001, C-002, C-003; (b) C-004, C-005, C-025; (c) C-007, C-008, C-009, C-010; (d) C-006, C-011; (e) C-012, C-013; (f) C-014, C-015; (g) C-016; (h) C-017, C-018.

| # | Topic | V1 approach | V2 approach | V3 approach | Severity | Level |
|---|-------|-------------|-------------|-------------|----------|-------|
| C-001 | (a) Anchor for an untagged run, and whether the command grows a flag | Implicit order: the exact-name tag if it resolves, else `HEAD^{commit}`; no new flag; the command keeps `<version>` and `--output` (V1 §2) | Prep resolves `HEAD^{commit}` after the prep commit and passes it as `--anchor <40-hex>`; with no `--anchor` the standalone run keeps today's tag lookup and tag STOPs (V2 §2, §6) | New `--commit <ref>` flag, default `HEAD`; a tag is "optional information, not a fallback lookup"; an old release needs `--commit refs/tags/vX.Y.Z` (V3 §2, §7) | High | L3 |
| C-002 | (a) Lineage check when there is no tag | Ancestry check skipped and recorded `not-applicable (untagged anchor)`; prep's `not_from_development` already proves the branch contains the development tip (V1 §6) | Inverted check `git merge-base --is-ancestor refs/remotes/origin/<default-branch> <anchor>`, a WARN finding on "no" (V2 §2) | Nested prep checks its saved `base_commit` is in the anchor's ancestry; refusal `base_moved` when `integration` moved before the merge (V3 §6, §8) | Medium | L3 |
| C-003 | (a) Version identity at an untagged anchor | STOP when the version metadata at `<anchor>` is not `<version>` (V1 §2 item 3, §6) | WARN only, reading `git show <anchor>:pyproject.toml` (V2 §2 last paragraph) | STOP on disagreement (V3 §2) | Medium | L3 |
| C-004 | (b) Where the skill parameters are declared, and which | `## Parameters` table in the prep `SKILL.md`: `DOCS_SYNC` = `/sc:post-release`, `PR_OPEN` = `/sc:pr-submit --monitor 3`; Waves use only the names (V1 §4) | "Shared skill parameters" table in the prep `SKILL.md`: `DOCS_SYNC` = `/sc:post-release` and `DOCS_SYNC_ARGS`; `/sc:pr-submit` stays a fixed name in the Waves (V2 §4) | One table on the release page: `DOCS_SYNC_SKILL` = `sc:post-release-protocol`, `PR_SUBMIT_SKILL` = `sc:pr-submit-protocol`; prep skill and command point to it (V3 §4) | High | L2 |
| C-005 | (b) What prep passes to the sync and what it reads back | Passes `vX.Y.Z --output docs/testing/vX.Y.Z/`; reads only `status` (V1 §4) | Passes `v<X.Y.Z> --anchor <anchor> --protect <the five paths> --install defer`; reads `status` and `report_path`; value `none` skips the step (V2 §4) | Passes version, full commit, base commit and output dir; the script then validates the saved manifest, hashes and transcript (V3 §4, §5) | High | L2 |
| C-006 | (d) Guard that the sync leaves prep's five paths alone | A second `release_prep.py check` after the sync; repair at most 2 times, else `E-CHECK` (V1 §4, §5 overlap table) | `--protect` makes the sync never edit the five paths; second `check`, and on failure `git restore -- <the five paths>` then one more check (V2 §4, §5) | Metadata-only check before the first commit; full check including a new `docs_sync` leg before the docs commit; workstream A may reword the release notes but must keep them (V3 §4, §5) | Medium | L3 |
| C-007 | (c) Where the docs land | Same prep PR, second commit `docs(release): sync the docs of X.Y.Z` (V1 §8) | Same prep PR, second commit `docs(release): sync the docs for X.Y.Z`; options B, C, D rejected with evidence (V2 §8) | Same prep PR, "normally" a metadata commit then a docs/evidence commit; an install-script fix adds a third commit and a re-anchor (V3 §8) | Low | L2 |
| C-008 | (c) Scope of the docs-commit stage line | `git add -A -- . ':(exclude).dev'` (V1 §4) | `git add --all -- . ':(exclude).dev'`, with risk R6 that it stages generated mirrors (V2 §4, §12) | Only the exact `write_paths` recorded in the validated manifest; `_dirty` reads `--untracked-files=all` (V3 §5) | Medium | L3 |
| C-009 | (c) Effect on `/sc:release-testing`'s readiness check (`version_not_ready`, `[Unreleased]` empty) | Readiness still holds because the second `check` guards the same facts; one wording change in release-testing `refs/run.md:74` (V1 §9) | No edit to release testing; its readiness reads only the version places, the tag and `[Unreleased]` (`promote.sh:205-246`), none touched by the docs commit (V2 §8 option A, §9) | Adds a docs-evidence check before promotion: `check X.Y.Z --docs-only --commit <sha>` run by release testing at the chosen commit and at each changed staging head (V3 §9) | High | L3 |
| C-010 | (c) The `_dirty` check of `release_prep.py` | No change: `_dirty` runs only inside `propose` through `_tree_step` after `_pr_step` finds no PR; an interrupted sync should be refused (V1 §5) | No change, same reasoning; widening rejected as not minimal (V2 §5, F4) | Changed to accept the manifest's exact `write_paths`, read untracked files one by one, reject traversal, symlinks and unplanned deletions (V3 §5) | High | L3 |
| C-011 | (d) Changes to `scripts/release_prep.py` | None: eight legs, `_dirty`, handoff line unchanged (V1 §5) | None ("zero lines changed"), leg-by-leg reasons (V2 §5) | New `--metadata-only` and `--docs-only` modes, a ninth leg `docs_sync`, routing words `DOCS_REQUIRED` / `DOCS_READY`, tokens `docs_manifest_invalid` / `docs_anchor_changed` / `base_moved`, a `base_commit=` field, SHA-256 hashing via `hashlib` (V3 §4, §5, §8) | High | L2 |
| C-012 | (e) What workstream C does before the tag | Keeps its own smoke: a fresh throwaway install of the working tree, `--version`, `--help`; never calls `e2e-install.sh` (V1 §3, §9) | `--install defer`: C runs nothing and reports a new `c_e2e_result` value `deferred` (V2 §3, §9) | C calls `e2e-install.sh` (fresh, upgrade, update) on the frozen candidate; prep requires a fresh green run; a script fix forces commit, new anchor, rerun (V3 §3, §8, §9) | High | L3 |
| C-013 | (e) The real end-to-end install run and what runs after the tag | Release-grade proof owned by `/sc:release-testing` with `e2e-install.sh` on the staging head; after the tag a short additive post-release run (V1 §7, §9) | Install of record owned by release testing; nothing required after the tag (V2 §7, §9) | Release testing keeps its rows; optional run of the same runner on `refs/tags/vX.Y.Z` after the tag (V3 §7, §9) | Medium | L2 |
| C-014 | (f) What moves out of the post-release `SKILL.md`, and whether moved text respects the installed file list and the eval markers. [Owner correction: the 127-line target is struck; a move is judged only on what the change needs] | Block table, target about 120; RUN/RESULT blocks move to a new "Run records" section of `refs/golden-rule-evidence.md`, the skill keeps one-line summaries holding the literal `<!-- SC:POST-RELEASE:RUN` / `:RESULT` markers (V1 §6) | Block table, target about 122; RUN and RESULT skeletons stay in the skill (24 lines); audit.log prose moves to a comment block in the report template; new "Anchor and lineage" section in the playbook (V2 §6) | Budget by kind (12 + 12 + 54 + 22 + 20 = 120); the report template becomes the one source of full header shapes; marker names stay in the skill (V3 §6) | Low (was Medium before the size correction) | L2 |
| C-015 | (f) Which pinned tests change | Line-by-line list: `_paragraph()` prefix, `:100-104`, `:123-137` renamed and its "No tag ... found" string dropped, `:140-148` reads the ref; worker contract `:3742` key changes, `:3750` kept verbatim; two new never-worker rows (V1 §10) | Line list: locators of `:56-62`, `:81-82`, `:95-97`, `:140-148` move to refs; `:123-137` kept; worker contract `:3739-3754` "changes key or goes" (scope of the test marked unverified) (V2 §10) | Per-file list without line numbers: "replace tag-only assertions", "update exact moved/changed lines" (V3 §10) | Medium | L2 |
| C-016 | (g) Reversing the removal of the pre-tag route (commit `a41d1c2ed`, test `test_post_release_base_branch.py:123-137`) | Removes the tag-required STOP sentence and renames the test, keeps the `not in` checks for "pre-tag" and "whose name contains it"; does not name the commit (V1 §6, §10) | Names the reversal explicitly as risk R1; argues the removed route was a fuzzy, unprompted fallback and the new route is an explicit typed input; keeps every string of the test (V2 §1, §12) | Replaces the tag-only assertions; does not discuss the commit (V3 §10) | High | L3 |
| C-017 | (h) Release page Step 6, and issue 1269 (`/sc:release`) | Keeps the Step 6 title and both pinned commands (`test_release_procedure.py:41-42`), rewrites the body as the short after-tag follow-up; 1269 keeps `next: /sc:post-release vX.Y.Z`; whichever PR lands second rebases (V1 §7, §9) | Renames Step 6 "After the tag", drops `git switch -c ...` and `/sc:post-release vX.Y.Z` from `_REQUIRED_COMMANDS`; 1269 prints `next: none` plus a repair sentence; this page edit lands first (V2 §5, §9, §10) | Step 6 becomes publication verification and optional targeted follow-up; 1269 drops its mandatory next-docs command (V3 §5, §9) | High | L2 |
| C-018 | (h) How release page Step 2 holds the docs sync | Folded into item 6 ("Sync the docs, then open the release-prep PR"); no renumbering, so "item 9" at lines 25, 73, 184 and prep's "items 1 to 6" stay true (V1 §5) | Same fold into item 6 (V2 §5) | "Step 2 adds documentation synchronization between retire data and opening the prep PR"; the page also hosts the parameter table; numbering effects not stated (V3 §4, §5) | Medium | L2 |
| C-019 | Additive baseline when prior manifests may be untagged | Release key = `tag`, else `version` when it is `vN.N.N`; a same-version untagged manifest ranks just below the tagged run; diff base = tag if it now exists, else `anchor_commit` (V1 §6) | Highest `vN.N.N` version below; `<prev_ref>` = tag if it exists, else `anchor`, else `tag`; if not an ancestor, "unverified" and ground-up (V2 §6) | Highest lower version with a successful manifest whose commit is an ancestor; schema 2 uses `anchor_commit`; legacy schema 1 resolves its tag and its report is inspected; uncertain baselines excluded (V3 §6) | Medium | L3 |
| C-020 | Manifest and report fields | Adds `anchor_commit`, `anchor_kind` (`tag`/`head`), `tag: null`; report line `Version / anchor`, new `Needs the tag:` line; RUN header gains `anchor_commit` (V1 §2, §6) | Adds `anchor`, `anchor_kind` (`commit`/`tag`), `previous_anchor`; `schema_version` stays 1 (V2 §2) | Schema version 2 with 14 field rules incl. `anchor_ref`, `anchor_commit`, `base_commit`, `status: in-progress`, `write_paths`, `verified_files` (SHA-256) (V3 §2) | Medium | L3 |
| C-021 | Standalone `/sc:post-release` and its after-tag role | Stays; one command, two anchor kinds; after the tag a recommended (not gating) additive run from the prep anchor that records the tag (V1 §7) | Stays as repair path and as the default engine; nothing runs after the tag (V2 §7) | Stays; works before or after a tag; no mandatory after-tag pass; never fill `tag` in a merged pre-tag manifest (V3 §7) | Medium | L2 |
| C-022 | Prep's reaction to a `partial` sync, or a red install | `partial`: commit and continue; only `failed` stops (`E-DOCS`) (V1 §4, §12) | Same: only `failed` stops (`E-SYNC`) (V2 §4, F9) | Only `success` satisfies prep; an honest RED keeps prep incomplete (V3 §2, §3, §12) | Medium | L3 |
| C-023 | Rerun and interruption behaviour of prep once Wave 2 holds the sync | Relies on `propose`'s `dirty` refusal after an interrupted sync; docs commit skipped when nothing is staged (V1 §4, §5) | Same refusal; risk R2 names the cost (V2 §5, §12) | Full retry table: interrupted states, docs commit present with no PR, force push, `integration` moving before or after the merge (V3 §8) | Medium | L3 |
| C-024 | Stop code names [Owner correction: the size-budget half of this point is struck] | New `E-DOCS` (V1 §5); struck: prep skill about 72 lines, command 70, post-release command about 92 | New `E-SYNC` (V2 §5); struck: prep skill 76, command 70, post-release command about 97 | No new stop code named (V3 §5); struck: prep "kept at 80", command "roughly 100" | Low | L1 |
| C-025 | Which surface prep invokes: the command or the protocol skill | `/sc:post-release` (the command) through the Skill tool (V1 §4) | `/sc:post-release` through the Skill tool (V2 §4) | `sc:post-release-protocol` directly; says the skill's command-only trigger must change (V3 §4) | Medium | L2 |

## Contradictions

| # | Point of Conflict | V1 position | V2 position | V3 position | Impact | Level |
|---|-------------------|-------------|-------------|-------------|--------|-------|
| X-001 | Is `scripts/release_prep.py` edited? | "Script `scripts/release_prep.py`: **no change.**" (V1 §5) | "`scripts/release_prep.py`: zero lines changed" (V2 §5) | "Extend the existing read-only script ... Append `docs_sync` ... Change `_dirty`" (V3 §4, §5) | High | L2 |
| X-002 | Does workstream C run an install inside prep, before the tag? | Yes, its own smoke of the working tree; never `e2e-install.sh` (V1 §9) | No: `--install defer`, C runs nothing (V2 §3) | Yes, the full `e2e-install.sh` scenarios, and prep needs a fresh green run (V3 §3, §9) | High | L3 |
| X-003 | Does the sentence "No tag `<version>` found locally or on origin" (post-release `SKILL.md:71`, pinned at `test_post_release_base_branch.py:132`) stay? | Removed; the new test asserts it is absent (V1 §6, §10) | Kept for a run with no `--anchor` and no tag (V2 §3 table, §6) | Removed: missing-commit and version-mismatch stops replace it (V3 §6) | High | L3 |
| X-004 | Does `/sc:release` (issue 1269) still end with `next: /sc:post-release vX.Y.Z`? | Yes, it is now the short after-tag run (V1 §9) | No: `next: none` plus a repair sentence (V2 §9) | No: completion and publication status instead (V3 §9) | Medium | L2 |
| X-005 | What happens to `test_the_only_slash_commands_in_the_waves_are_pr_submit_and_release_prep` (`tests/skills/test_release_prep_protocol.py:90-95`)? | Its first assertion becomes `set()` because `PR_OPEN` replaces the backticked `/sc:pr-submit` in the Waves (V1 §10) | It stays green unchanged: the Waves name `DOCS_SYNC` by parameter and keep the backticked `/sc:pr-submit` (V2 §4) | "Replace fixed nested-call prohibition with shared-parameter invocation" (V3 §10) | Medium | L2 |
| X-006 | Version metadata at the untagged anchor disagrees with `<version>` | STOP (V1 §6 table, new STOP row) | WARN and continue (V2 §2: "Both stay WARN, never STOP") | STOP (V3 §2) | Medium | L3 |
| X-007 | Requirement-constraint conflict inside V3: the seed's constraints "Minimal and surgical" and "Prep stays a thin command around a read-only script" (`seed-brief.md:31-32`) versus V3's two new check modes, a ninth leg, two new routing words, three new refusal tokens, a new last-line field and content hashing (V3 §4, §5, §8) | n/a (V1 states its cuts: "no ninth check leg, no `_dirty` change, no new script", §10) | n/a (V2 §10 "Not built" list matches V1) | V3 claims the extension keeps the script "read-only" (true: hashing reads) but does not address "minimal and surgical" (struck by the owner's size correction: the former clause about keeping prep "at 80 lines" without a count) | High | L2 |

Intra-variant checks: no opposing claims were found inside V1 or V2. Inside V3, §8 says "normally with a metadata commit followed by a docs/evidence commit" and also that an install-script fix adds a committed source fix and a new anchored pass; the word "normally" reconciles them, so it is not counted.

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V2 | Root-cause proof from git: the 6.0.0 docs commit `bc3d796aa` is not a descendant of tag `v6.0.0` (`3f3b34a26`) and `git tag --contains bc3d796aa` lists `v6.1.0` (orchestrator re-ran both commands: confirmed). Grounds the problem statement in data, not in the issue text | High |
| U-002 | V1 | Passing `--output docs/testing/vX.Y.Z/` explicitly, because post-release otherwise may fall back to `.dev/releases/current/<version>/` (post-release `SKILL.md:219`, confirmed) which the stage line excludes, so the report would not ship | High |
| U-003 | V3 | A retry and interruption table for prep with the sync (interrupted docs, docs commit with no PR, force push, `integration` moving before or after the merge) | High |
| U-004 | V2 | `--protect <path>...`: the caller names files the sync must not edit and the sync records a gap instead | Medium |
| U-005 | V2 | `--install run\|defer` with an honest `deferred` result value so C never claims `green` it did not run | Medium |
| U-006 | V2 | Evidence-based rejection of a second docs PR (race with the release PR rule at `release-procedure.md:75,104`, wrong commit printed by `PREP_MERGED`, `not_on_development` refusal) and of landing on `staging` (`head_moved`) | Medium |
| U-007 | V2 | Risk R6: a broad `git add --all` stages generated mirrors; `make verify-sync` (G5) catches it only after the PR exists | Medium |
| U-008 | V1 | Reusing the field name `anchor_commit` and the value `"tag": null` from the one earlier untagged run (`docs/testing/master-51f0c9a1/post-release-manifest.json:5,7`, confirmed) | Medium |
| U-009 | V1 | A `Needs the tag:` report header line naming what an untagged run could not prove | Medium |
| U-010 | V1 | A short after-tag additive run that records the tag, so later baselines are tagged manifests again (optional, not a gate) | Medium |
| U-011 | V1 | `PR_OPEN` parameter so the nesting rule also covers `/sc:pr-submit` in the same file | Medium |
| U-012 | V3 | Re-anchor rule: if C changes an install script, commit the fix, take a new anchor and rerun C before success, so no install claim rests on an uncommitted change | Medium |
| U-013 | V3 | Recording `base_commit` and refusing `base_moved` when `integration` moves before the prep merge | Medium |
| U-014 | V3 | Pointing out that the post-release skill's "invoked ONLY by the command" trigger (`SKILL.md:30`, confirmed) conflicts with a skill-to-skill call | Low |
| U-015 | V3 | Manifest `write_paths` and `verified_files` with SHA-256 hashes checked by the script | Low (heavy for the "minimal" constraint) |
| U-016 | V3 | Never relabel a merged pre-tag manifest's `tag` after the fact; a later docs PR "did not ship in the immutable tag" | Low |

## Shared Assumptions

### Agreement points (all three variants converge)

| # | Agreement point |
|---|-----------------|
| G1 | The pre-tag anchor is the prep branch `HEAD` right after the prep commit `chore(release): prepare X.Y.Z` |
| G2 | The docs land in the same prep pull request into `integration`, as a commit after the prep commit |
| G3 | `/sc:post-release` stays a standalone command |
| G4 | Moved post-release text goes only into existing refs and templates, so the installed file list (`tests/unit/test_cli_install.py:217-222`) does not change |
| G5 | `/sc:release-testing` keeps `e2e-install.sh` and its install rows on the staging head |
| G6 | Prep invokes the sync through the Skill tool inside the person's own prep session |
| G7 | Because the prep merge commit holds the docs and is the commit release testing promotes, the docs ship in the tagged release |

### Preconditions enumerated and classified

| Precondition | Agreement | Classification | Where stated (or evidence) |
|---|---|---|---|
| The sync reads `[X.Y.Z]` of `CHANGELOG.md`, so it must run after the changelog cut | G1 | STATED | V1 §4, V2 §5, V3 §5 |
| Merges after the anchor (prep review fixes, staging fix PRs) can change the surface the docs describe | G7 | STATED | V1 §3, §7; V2 R3; V3 §8 |
| A rerun of prep Wave 2 re-invokes the sync and must be safe | G2, G6 | STATED (V3 only) | V3 §8 retry table; V1 and V2 silent |
| The anchor commit is unpushed while the sync runs | G1 | STATED | V3 §3 (archive fallback); `e2e-install.sh:7-9` |
| A long sync can die between edit and commit | G6 | STATED | V2 R2; V1 §5 `_dirty` reasoning |
| A broad stage line may pick up generated files | G2 | STATED | V2 R6; V3 §5 exact `write_paths` |
| The release PR head contains the prep merge commit | G7 | STATED | V1 §8 items 1-2; V3 §9 notes the page's `integration`-to-`master` text vs. release testing's `staging` flow |
| The sync's return contract (`status`) is readable by a caller skill | G6 | STATED | post-release `SKILL.md:239` names a parent-skill caller; `:281` "for a calling command/skill" |
| `/sc:release-testing` refuses a candidate whose `[Unreleased]` holds entries | G7 | STATED | V2 §8; `promote.sh:237-244` |
| The nested sync never needs to ask the owner anything | G6 | **UNSTATED** | promoted as A-001 |
| The Skill tool runs the new, untagged-capable copy of the sync during prep | G6 | **UNSTATED** | promoted as A-002 |
| Prep's session can host the sync's fan-out of scanner and writer agents | G6 | **UNSTATED** | promoted as A-003 |
| The second `check` alone proves the sync left the five prep paths as committed | G2 (V1 relies on it fully, V2 partly) | **CONTRADICTED** | flagged as A-004 |

### Promoted shared-assumption points

| A-NNN | Assumption | Source agreement | Impact | Status | Level |
|-------|------------|------------------|--------|--------|-------|
| A-001 | [SHARED-ASSUMPTION] The nested sync finishes without a question to the owner. Prep's Will Not Do bans "ask the owner a question" (prep `SKILL.md:60`), while post-release says "Confirm the exact output directory with the user if the repo's convention is ambiguous" (`SKILL.md:221`), "Confirm outward-facing / hard-to-reverse actions ... running install scripts against a real target, committing, and opening a PR all get confirmed first unless the user pre-authorized them this session" (`SKILL.md:347`), and lists-then-STOPs on partial tag names (`SKILL.md:69`). No variant says which confirmations the nested call pre-authorizes or suppresses | G6 | High: a nested question either violates prep's rule or stalls the run | UNSTATED | L3 |
| A-002 | [SHARED-ASSUMPTION] The copy of the sync that the Skill tool resolves inside the prep session is the new, untagged-capable one. Installed primitives run from `~/.claude/` (or the project `.claude/` copy made by `make sync-dev`, which is git-ignored, so a fresh prep worktree has none until it is run). A machine whose installed copy predates the change still holds the STOP of `SKILL.md:71`; V1 §8 touches this only for the 6.4.0 transition | G6 | High: the nested call STOPs "No tag found" and prep cannot finish | UNSTATED | L3 |
| A-003 | [SHARED-ASSUMPTION] Prep's session can run the sync's fan-out. Prep's front matter is `allowed-tools: Read, Write, Edit, Bash, Skill` (prep `SKILL.md:4`, no `Task`), while post-release lists `Task` (`SKILL.md:4`) for scanners, consolidator and writers. Whether a nested skill's `allowed-tools` widens or narrows the session's tools at run time was not verified by the orchestrator (UNVERIFIED runtime behaviour) | G6 | Medium: if the fan-out cannot spawn agents, post-release falls back to "direct scan, consolidate, write" (`SKILL.md:304`) with reduced rigor | UNSTATED | L3 |
| A-004 | [SHARED-ASSUMPTION, CONTRADICTED] The second `release_prep.py check` is a sufficient guard that the sync left prep's five paths as committed. The legs test shape, not bytes: `notes` only looks for template tokens (`release_prep.py:583`), `unreleased_empty`, `section_ok` and `entries_kept` check changelog structure (defined at `:507`, `:515`, `:522`), `version_files` checks the three version places. A sync that rewords the release notes or the `[X.Y.Z]` entries passes every leg. V1 relies on the check alone; V2 adds `--protect` and `git restore`; V3 allows workstream A to reword the notes | G2 | Medium: the reviewed release notes or changelog section could change silently inside the docs commit | CONTRADICTED (flagged for debate) | L3 |

## Orchestrator verification log

Facts the orchestrator read at HEAD `7543a9b52` before the debate, so advocates and scorers can be held to them. Anything not in this list must be checked by the advocate who cites it.

| Fact | Evidence read |
|---|---|
| Line counts: post-release `SKILL.md` 350, prep `SKILL.md` 61, `post-release.md` 85, `release-prep.md` 69, `release_prep.py` 722, refs 62 / 39 / 35 / 108, templates 58 / 80, release page 220 | `wc -l` |
| Prep bans post-release and other paths | prep `SKILL.md:58` ("any release testing, release or post-release command"), `:61` ("Edit a file outside the five paths"), `:60` ("or ask the owner a question") |
| Waves test pins exactly `{"/sc:pr-submit"}` backticked | `tests/skills/test_release_prep_protocol.py:90-95` |
| Stop-code set pinned | `test_release_prep_protocol.py:64-69` (`E-NO-SCRIPT`, `E-NO-ORIGIN`, `E-GH-AUTH`, `E-CHECK`) |
| Eight legs pinned | `release_prep.py:586-595`; `tests/release_prep/test_check.py:90-91` |
| `_dirty` only reached through `propose` | `release_prep.py:306-318` (`_dirty`), `:350-357` (`_tree_step`), `:445-448` (`_pr_step` first); `cmd_check` `:635-693` never calls it |
| `PREP_MERGED` prints the merge commit for release testing | `release_prep.py:682-688` |
| `notes` leg checks template tokens only | `release_prep.py:583` |
| Tag-only STOP and pins | post-release `SKILL.md:71`; `tests/skills/test_post_release_base_branch.py:123-137` (also `not in` "pre-tag" and "whose name contains it") |
| The command takes no new flag (comment) and has no `--base` (assert) | `test_post_release_base_branch.py:118-120` |
| Commit `a41d1c2ed` (2026-12-14, #1270) message: "drop the human test guides and update the post-release skill"; it does not state why the pre-tag route went; it added 101 lines to `test_post_release_base_branch.py` | `git log -1`, `git show --stat` |
| The earlier untagged run was confirmed by the owner as a pre-tag run on 2026-12-08 | `docs/testing/master-51f0c9a1/post-release-manifest.json:6` (`tag_note`) |
| Root cause of stale 6.0.0 docs | `git rev-parse v6.0.0^{commit}` = `3f3b34a26`; `git merge-base --is-ancestor v6.0.0 bc3d796aa` exits 1; `git tag --contains bc3d796aa` = `v6.1.0` plus two archive tags |
| Default output fallback | post-release `SKILL.md:219` |
| Skill trigger is command-only; caller field allows a parent skill | post-release `SKILL.md:30,37`; `:239` |
| Confirmation guardrail | post-release `SKILL.md:221`, `:347` |
| Return contract and `c_e2e_result` values | post-release `SKILL.md:283-292`, `:269` |
| Eval greps the RUN/RESULT markers in the skill | `src/superclaude/cli/eval/suites/post_release_command_contract.yaml:89` |
| Installed file list of the post-release skill | `tests/unit/test_cli_install.py:217-222` |
| Worker-contract keys | `tests/skills/test_worker_contract.py:3739-3754` (post-release paragraph and the "Never stage" bullet), `:4943-4954` (prep stage and commit lines) |
| Release page | `docs/developer-guide/release-procedure.md:42` ("carries nothing new"), `:67-73` (item 6), `:75` (item 7 after prep merges), `:104` (rides along), `:121` (trees equal), `:186-203` (Step 6, stale "line 74" at `:195`, guides at `:201`) |
| Pinned Step 6 commands | `tests/docs/test_release_procedure.py:41-42` |
| Release-testing readiness | `promote.sh:204-246` (`version_not_ready`: version files, tag exists, `[Unreleased]` holds entries); `refs/promote.md:12,14,45`; `refs/run.md:74-75` ("the tested commit is the shipped commit") |
| `e2e-install.sh` takes a commit or tag, archive fallback | `docs/testing/release/e2e-install.sh:6-16` |
| No `/sc:release` command file | `ls src/superclaude/commands/release.md`: no such file |
| Release-testing passes `ROLES` by name and names `/sc:pr-submit` as a fixed name | `sc-release-testing-protocol/SKILL.md:41-46` |

## Summary
- Total structural differences: 6 (S-001 to S-006)
- Total content differences: 25 (C-001 to C-025)
- Total contradictions: 7 (X-001 to X-007)
- Total unique contributions: 16 (U-001 to U-016)
- Total shared assumptions surfaced: 13 (UNSTATED: 3, STATED: 9, CONTRADICTED: 1); promoted to debate points: A-001 to A-004
- Debate denominator (S + C + X + A): 6 + 25 + 7 + 4 = 42
- Highest-severity items: C-001, C-004, C-005, C-009, C-010, C-011, C-012, C-016, C-017, X-001, X-002, X-003, X-007, A-001, A-002
- Shape of the disagreement: V1 and V2 agree on most mechanics (no script change, `_dirty` unchanged, same-PR second commit, second `check` as guard) and split on the anchor flag, workstream C, the tag STOP and the after-tag run. V3 differs from both on the script (a large extension) and on C (full install proof inside prep).
