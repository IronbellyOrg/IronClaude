---
variant: 1
persona: architect
focus: maintainability and extension scaffolding
source: .dev/brainstorms/20261214-prep-nests-post-release/seed-brief.md
facts: .dev/brainstorms/20261214-prep-nests-post-release/enrichment/codebase-context.md
repo_head: 7543a9b52 (origin/integration)
written: 2026-12-14, US Central
---

# Variant 1 (architect): release-prep nests the docs sync, post-release stops needing a tag

Evidence tags: VERIFIED (I read the line in this run), INFERRED (follows from verified lines), UNVERIFIED (not checked). Paths are relative to the repo root.

## 1. Summary and thesis

- Prep keeps its five-path commit, then calls the docs sync once (a skill parameter, default `/sc:post-release`), checks again and commits the sync's output as a second commit in the same prep pull request.
- Post-release anchors to the tag when the tag exists, and otherwise to `HEAD`, whose version metadata must equal the version; the manifest records the exact commit.
- `scripts/release_prep.py` does not change: eight legs, `_dirty` and the handoff line stay as they are.
- The release-grade install proof stays with `/sc:release-testing` and `docs/testing/release/e2e-install.sh`; post-release keeps only its own smoke of its own edits.
- `/sc:post-release vX.Y.Z` stays standalone; after the tag it is a short additive run from the prep anchor to the tag that also records the tag in the manifest.

**Thesis:** the docs sync becomes one more parameterised step inside prep's existing commit-then-check rhythm, and the tag becomes an optional anchor, so the docs ride in the prep pull request and the commit that `/sc:release-testing` tests is still the commit that ships.

## 2. Anchor: what replaces the tag

**Decision: the anchor is a commit, named `<anchor>`, resolved in this order.**

1. If tag `<version>` resolves by the existing exact-name lookup (`git check-ref-format refs/tags/<version>`, `git tag --list -- <version>`, `git ls-remote --tags origin refs/tags/<version>`; `SKILL.md:69`, VERIFIED), `<anchor>` is `git rev-parse --verify <version>^{commit}` and the run is a **tagged run**.
2. Otherwise `<anchor>` is `git rev-parse --verify HEAD^{commit}` (a full 40-hex sha) and the run is an **untagged run**. Inside prep, `HEAD` is the prep commit `chore(release): prepare X.Y.Z` on the prep branch cut from `origin/integration` (INFERRED from the order of `SKILL.md:25-26` of prep and the new Wave 2 step in section 4).
3. An untagged run STOPs unless the version metadata at `<anchor>` equals `<version>`. With no tag, the version bump is the only thing that ties the commit to the version, so the existing "tree version disagrees" warning becomes the identity check (section 6). This is the same rule `e2e-install.sh` uses to accept "a commit or a tag" (`resolve()` at `e2e-install.sh:70`, VERIFIED), without the script.

Why not the other two candidates the seed names:

| Candidate | Available inside prep? | Effect |
|---|---|---|
| Prep branch head (chosen) | Yes, right after the prep commit | Docs ride in the prep pull request; the merge commit that `check --pr` prints (`release_prep.py:682-688`, VERIFIED) already holds them, so the commit `/sc:release-testing` tests is the shipped commit (`refs/run.md:74-75` of release-testing, VERIFIED) |
| `integration` tip after the bump (prep merge commit) | No: exists only after the owner merges prep | Docs need a second pull request after the prep merge; the sha prep prints is no longer the full candidate, and the handoff line must change (INFERRED) |
| Release merge commit candidate | No: exists only when the release pull request merges into `master` | Same as the tag in practice; docs land after the tag, which is today's problem (INFERRED) |

No new flag. `/sc:post-release <version>` keeps its one argument and `--output` (`post-release.md:33-36`, VERIFIED). The existing test that the command has no `--base` flag (`tests/skills/test_post_release_base_branch.py:118-120`, VERIFIED) stays true. A future caller that wants another commit checks it out first; I did not add `--anchor` because no caller needs it today (flip in section 12).

**How the manifest and report name an untagged run.** The output folder keeps the version name, `docs/testing/vX.Y.Z/`, because the version is known (prep set it). The manifest gets two fields and keeps `tag`:

| Field | Tagged run | Untagged run |
|---|---|---|
| `version` | `vX.Y.Z` | `vX.Y.Z` |
| `tag` | `vX.Y.Z` | `null` |
| `anchor_commit` (new in the template) | 40-hex of the tag's commit | 40-hex of `HEAD` |
| `anchor_kind` (new in the template) | `tag` | `head` |

The field name `anchor_commit` and the value `"tag": null` are copied from the one earlier untagged run, `docs/testing/master-51f0c9a1/post-release-manifest.json:5,7` (VERIFIED: `"tag": null`, `"anchor_commit": "51f0c9a1..."`). That run used a branch-plus-sha version (`"version": "master-51f0c9a1"`, line 4, VERIFIED) because no version was being prepared; under this design such a folder stays as history and is skipped as a baseline, because its version is not `vN.N.N` (section 6). Its free-text `tag_note` field is not adopted.

The report header line `Version / tag: <version> (<tag>)` (`templates/post-release-report.md:9`, VERIFIED) becomes `Version / anchor: <version> at <anchor_commit> (<tag>, or "untagged: candidate evidence")`, and one new header line `Needs the tag: <list, or none>` names what this run could not prove (section 3).

## 3. What each workstream can prove before the tag

The tag adds no file content. The release pull request is a merge commit whose tree must equal the reviewed head (`release-procedure.md:118,121`, VERIFIED), and the tag goes on that merge commit (`release-procedure.md:143,148`, VERIFIED). So everything that depends on file content can be proven at the anchor. What needs the tag is the tag itself: its name, its place on `master`, and what changed between the anchor and the tagged commit (INFERRED).

| Workstream | Can prove at the untagged anchor | Cannot prove before the tag | Left for after the tag |
|---|---|---|---|
| A user docs | Every user-facing capability of `vX.Y.Z` has a current doc, read at `<anchor>` with `git show <anchor>:<path>`; the feature list is seeded from the `[X.Y.Z]` section prep just cut (`workstream-playbook.md:25`, VERIFIED, reads `CHANGELOG.md` for `<version>`) | That no pull request merged into the candidate after the anchor (prep review fixes, staging fix pull requests of release testing) changed a user-facing flag | The additive delta `<anchor>..vX.Y.Z` in the after-tag run (section 7) |
| B technical docs | Every code claim in touched docs checked `[CODE-VERIFIED]` at `<anchor>` (`workstream-playbook.md:60`, VERIFIED) | Same delta as A | Same after-tag delta |
| C install and deploy scripts | Scripts and install docs current at `<anchor>`; C's own smoke: a fresh throwaway install of the working tree (package class, `SKILL.md:131`, VERIFIED) whose `--version` reports `X.Y.Z` (`workstream-playbook.md:95`, VERIFIED) | An install from the published tag URL (`pipx install git+...@vX.Y.Z`, `release-procedure.md:23`, VERIFIED form); the tag-on-mainline ancestry check (`SKILL.md:89`, VERIFIED) | Ancestry check and the "entry point reports `<version>`" re-check of `additive-diff.md:42` (VERIFIED) in the after-tag run; the release-grade proof is not post-release's (section 9) |

The full install matrix (fresh install, upgrade, `update.sh`, four safety cases) is proven before the tag by `/sc:release-testing` rows U1 to U3 and A1 to A4 on the staging head, through `e2e-install.sh --candidate <sha>` (enrichment section 4.2, VERIFIED there; `e2e-install.sh:14-16` usage, VERIFIED). The tested commit holds the docs because they land in the prep pull request (section 8).

Every untagged report must say, in its `Needs the tag:` line, at least: "tag ancestry on the release branch; changes after `<anchor_commit>`". C's transcript is labelled "candidate smoke at `<anchor_commit>` plus this run's uncommitted script edits", never "release install pass" (REQ-1374003 in `.dev/issues/1374/issue-summary.md:71`, VERIFIED).

One fact limits the after-tag install check: when `origin` cannot be read without a credential, `e2e-install.sh` installs from a `git archive` of the commit, not from the GitHub URL (`e2e-install.sh:7-9`, VERIFIED). Whether the fork is readable without a credential is UNVERIFIED. If it is not, "install from the published tag" adds nothing that tree equality does not already prove, which is one more reason the after-tag run is short.

## 4. How prep nests post-release

**Parameters.** A new `## Parameters` section in `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, placed after "Repository and GitHub call rules". It is the one place the defaults are declared; the Waves use only the parameter names.

| Parameter | Default | Used in | Interface prep relies on |
|---|---|---|---|
| `DOCS_SYNC` | `/sc:post-release` | Wave 2, after the prep commit | Takes `vX.Y.Z` and `--output <dir>`; edits only the working tree; never commits or pushes; ends with a result whose `status` is `success`, `partial` or `failed` |
| `PR_OPEN` | `/sc:pr-submit --monitor 3` | Wave 3 (today's fixed name at prep `SKILL.md:16,27`, VERIFIED) | Takes `--head`, `--base`, `--title`; opens the pull request on `origin` |

Why both, not only `DOCS_SYNC`: the nesting rule covers every nested skill choice (REQ-1374006, `issue-summary.md:74`, VERIFIED), and `PR_OPEN` sits in the same file. Moving both in one edit keeps the file consistent and changes the one pin `tests/skills/test_release_prep_protocol.py:90-95` once (section 10). The interface column is the whole contract: it is the published surface of the command (`post-release.md:15-18,33-36`, VERIFIED; return field `status` at `SKILL.md:285`, VERIFIED), not its insides. A substitute that honours the same four facts can be swapped in by editing one table cell.

No IronClaude skill does this today (enrichment section 6.2: no `{{...SKILL}}` token and no `--*-skill` flag, VERIFIED there). The nearest precedent is release-testing's `ROLES` value set, declared once and passed to every script (`sc-release-testing-protocol/SKILL.md:11,39`, VERIFIED). I copy that shape: declare once near the top, refer by name below. The parameters are not command flags; the command's options stay `[X.Y.Z]` and `--pr <n>` (`release-prep.md:24-28`, VERIFIED), so the owner's typing does not change.

**Call point.** Wave 2 of prep, after the existing commit line (`SKILL.md:26`, VERIFIED), as three new lines:

1. Run `<DOCS_SYNC> vX.Y.Z --output docs/testing/vX.Y.Z/` through the Skill tool. On `status: failed` STOP `E-DOCS` (new code), working tree left as it is. On `success` or `partial` go on; gaps are recorded by the sync, not judged by prep.
2. Run `check X.Y.Z --base origin/<base>` again. The sync may touch `CHANGELOG.md`, `pyproject.toml` or the notes file (section 5, overlap); the eight legs are the guard of prep's own five paths whoever edited them. On `CHECK_FAILED` repair the leg, at most 2 repairs, then STOP `E-CHECK` (existing code).
3. Stage with `git add -A -- . ':(exclude).dev'` and commit with `git commit -m "docs(release): sync the docs of X.Y.Z"`. Skip the commit when nothing is staged.

`--output` is passed explicitly because post-release may otherwise fall back to `.dev/releases/current/<version>/` when a repo keeps release folders there (`SKILL.md:219`, VERIFIED), and IronClaude does (`release-procedure.md:5`, VERIFIED names `.dev/releases/current/v5.0.0/`); that folder is excluded from the stage line.

**What prep does not describe.** Prep names no workstream, no wave, no manifest field, no install class, no ref file and no file the sync writes. It reads only the `status` value. It does not tell the sync what to skip; the second `check` catches any overlap. It does not ask for a tag or an anchor; the sync resolves its own anchor from `HEAD` (section 2).

**Order matters and is fixed.** The page items run first, because the sync seeds its feature list from the `[X.Y.Z]` changelog section (`workstream-playbook.md:25`, VERIFIED) and because the version bump is what lets the untagged anchor pass its identity check.

## 5. What changes in release-prep

**Skill** `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` (61 lines now, cap 80; VERIFIED count in enrichment 1.1 and by my read ending at line 61).

| Line now (VERIFIED) | Change |
|---|---|
| 3 (description) | Add "runs the docs sync and commits its output" |
| 9 ("edits five files, commits them, opens one pull request") | "edits five files and commits them, runs the docs sync and commits its output, opens one pull request" |
| 15 (five paths) | Unchanged; add "every other change comes only from `DOCS_SYNC` and gets its own commit" |
| 16 (`/sc:pr-submit --monitor 3` only) | Reworded to `PR_OPEN`; the no-frozen-head rule stays |
| new | `## Parameters` section, 6 lines (section 4) |
| 25-26 (stage, commit) | Unchanged, verbatim (they are keys in `tests/skills/test_worker_contract.py:4945-4954`, VERIFIED) |
| new after 26 | The three docs-sync lines of section 4 |
| 27 (Wave 3) | `/sc:pr-submit --monitor 3` becomes `<PR_OPEN>` |
| Error table | One new row: `<DOCS_SYNC>` ends `failed`: STOP `E-DOCS`, tree left as it is |
| 50 (Will Do: "Edit the five paths and nothing else.") | "Edit the five paths by hand; every other change comes from `DOCS_SYNC`." |
| 58 (Will Not: "... or any release testing, release or post-release command.") | "... or any release testing or release command." The post-release ban is the line that blocks nesting today |
| 61 (Will Not: "Edit a file outside the five paths.") | "Edit a file outside the five paths by hand." |

Budget: 61 + 6 (Parameters) + 3 (Wave 2) + 1 (error row) + 1 blank = about 72, under 80 (INFERRED count).

**Command** `src/superclaude/commands/release-prep.md` (69 lines, cap 70 by `tests/commands/test_release_prep_command.py:66-67`, VERIFIED in enrichment). Description (line 4) adds "sync the docs"; Boundaries (lines 43-55, VERIFIED) mirror the three skill bullets above word for word, as the equality test requires; Related Commands row `/sc:release`, `/sc:post-release` (line 68, VERIFIED) splits into `/sc:post-release`: "the default `DOCS_SYNC`; run it alone only after the tag (release page Step 6)" and `/sc:release`: "merges to the release branch and tags". Net about +1 line, so 70: at the cap. If the cap bites, merge the two rows back into one; do not raise the cap.

**Script** `scripts/release_prep.py`: **no change.**

- The eight legs (`LEGS`, `release_prep.py:586-595`, VERIFIED) all stay, in order. None reads a docs path; the post-sync second `check` reuses them as an overlap guard. A ninth leg such as "the docs manifest exists" would make the script know post-release's output (breaking the nesting rule) and break `tests/release_prep/test_check.py:90-91` (VERIFIED in enrichment). Cut: none.
- `_dirty` (`release_prep.py:306-318`, VERIFIED) needs no bounded rule. It runs only inside `propose` through `_tree_step` (`release_prep.py:350-357`, VERIFIED), and `_tree_step` runs only when `_pr_step` found no prep pull request (`release_prep.py:445-448`, VERIFIED). `check` never calls it (`release_prep.py:635-693`, VERIFIED). With the docs commit made right after the sync, the tree is clean at every `propose` call except after an interrupted sync; then the refusal "`<path>` has other changes; commit or stash them, then rerun" (`release_prep.py:353-357`, VERIFIED) is the right answer, because uncommitted docs from a broken run should be looked at by a person.
- The `CHECKED_OK` next text "stage the five prep paths and commit them" (`release_prep.py:691`, VERIFIED) is read by people, not routed on (prep reads only the word, `SKILL.md:13`, VERIFIED). It reads slightly off after the second check; left as it is.
- `PREP_MERGED ... next: /sc:release-testing --commit <sha>` (`release_prep.py:682-688`, VERIFIED) stays: the merge commit now carries the docs.

**Release page** `docs/developer-guide/release-procedure.md`.

- Step 2 item 6 (lines 67-73, VERIFIED) becomes "**Sync the docs, then open the release-prep PR.**" Its first sentence: after the prep commit, run `/sc:post-release vX.Y.Z --output docs/testing/vX.Y.Z/` on the prep branch and commit its output as `docs(release): sync the docs of X.Y.Z`; then the existing pr-submit line. Folding keeps the item numbers, so "item 9" at lines 25, 73 and 184 (VERIFIED by grep) and "Step 2 items 1 to 6" at prep `SKILL.md:14` (VERIFIED) stay true. Step 2's lead (line 42, VERIFIED) adds "and the docs sync" to what the prep PR carries.
- Step 6 (lines 186-203, VERIFIED) keeps its title and both pinned commands (`tests/docs/test_release_procedure.py:41-42`, VERIFIED) and is rewritten in section 7. The stale "`SKILL.md` line 74" (line 195; the warning is at line 72, VERIFIED) and the stale "human-run test guides" (line 201, VERIFIED) are removed.

**Prep steps that overlap the docs sync** (writes, not reads):

| Prep item | Sync surface that can touch it | Guard |
|---|---|---|
| Version places: `pyproject.toml` | C globs `pyproject.toml` (`workstream-playbook.md:35`, VERIFIED) | Second `check`: `version_files` |
| Changelog cut: `CHANGELOG.md` | A globs top-level `*.md` (`workstream-playbook.md:33`, VERIFIED) | Second `check`: `unreleased_empty`, `section_ok`, `entries_kept` |
| Release notes: `docs/releases/vX.Y.Z.md` | A: "anything addressed to end users" (`SKILL.md:117`, VERIFIED); whether A picks this file is UNVERIFIED | Second `check`: `notes` |
| Retire data: `install_retired_data.py` | None: no C glob names it (`workstream-playbook.md:35`, VERIFIED) | Second `check`: `source_tags` |
| Precondition (item 1) | None | None needed |

No prep step does what the sync does: nothing in prep writes README, `docs/user-guide/`, `docs/reference/`, `docs/developer-guide/` or `docs/testing/` (enrichment 1.10, VERIFIED there). So nothing is removed from prep's items; the only removal is the ban.

## 6. What changes in post-release

**Wave 0 tag lookup and STOPs** (`SKILL.md:69-72`, VERIFIED).

| Today | After |
|---|---|
| Exact-name lookup, local and `ls-remote` (line 69) | Kept word for word; a hit makes a tagged run |
| STOP no `<version>` (line 70) | Kept |
| STOP "No tag `<version>` found locally or on origin ... run this after it" (line 71) | Removed. No tag: `<anchor>` is `HEAD`, untagged run |
| STOP "tag exists only locally" (line 71) | Kept: a local-only tag is an unpushed release, a real hazard |
| STOP "tag not found locally and origin could not be reached" (line 71) | Kept: without origin the run cannot tell tagged from untagged |
| New | STOP for an untagged run whose version metadata at `<anchor>` is not `<version>`: "`HEAD` holds version A, not `<version>`; run on a branch that holds the version bump" |
| STOP "The tag must be local after the fetch" (line 91) | Kept, for tagged runs only |

**Tag-not-ancestor warning** (`SKILL.md:72,89`, VERIFIED). Tagged run: unchanged, still a release-integrity finding, still "then continue, anchored to the tag". Untagged run: skipped and recorded as `ancestry: not-applicable (untagged anchor)`; a prep branch is not on the mainline yet, so the check has nothing to test (INFERRED). Prep already proves the related fact that its branch contains the development tip (`not_from_development`, `release_prep.py:358-363`, VERIFIED); post-release does not repeat it.

**Tree-version-disagrees warning** (same lines). Today no command computes it (enrichment negative evidence, VERIFIED there). After: one stated method, "the version string in the package metadata at `<anchor>`, read with `git show <anchor>:<file>`", with the file found by the existing C discovery of packaging manifests (`SKILL.md:119`, VERIFIED), so no path is hard-coded. Tagged run: a mismatch stays a WARN. Untagged run: a mismatch is the new STOP above. This also kills the false finding Step 6 warns about (`release-procedure.md:195`, VERIFIED), because a stale branch now stops with a plain reason instead of running.

**Additive baseline** (`SKILL.md:74,95-99`, VERIFIED; `refs/additive-diff.md:13`, VERIFIED). New rule, moved into `refs/additive-diff.md` "When this path runs":

- A prior manifest's release key is its `tag`, else its `version` when that is exactly `vN.N.N`; other manifests (such as `master-51f0c9a1`) are skipped, as they are today.
- Compare keys as version numbers. Take the highest key below `<version>`; for an after-tag run, a same-version manifest with `"tag": null` ranks just below the tagged run and is taken first.
- The diff base `<base>` is the tag of that key when the tag now exists, else its `anchor_commit`. The diff becomes `<base>..<anchor>` instead of `<prev_tag>..<this_tag>`; `git show <tag>:CHANGELOG.md` becomes `git show <anchor>:CHANGELOG.md`.
- Older tagged manifests (`docs/testing/v5.0.0/`, `docs/testing/v6.0.0/`, named as prior manifests in `master-51f0c9a1/post-release-manifest.json:13`, VERIFIED) still work unchanged.

**Install anchor** (`workstream-playbook.md:93-95`, VERIFIED: "for the tag", "the tagged source", "from the tag/build", "against the tagged build"). Every "tag" there becomes "`<anchor>`". Package class keeps its fresh throwaway install of the working tree (`SKILL.md:131`, VERIFIED), so C's smoke covers its own uncommitted edits. Nothing in C calls or copies `e2e-install.sh` (section 9).

**Report and manifest fields.** Manifest template (`templates/post-release-manifest.json:4-8`, VERIFIED) adds `anchor_commit` and `anchor_kind` after `tag`; `tag` takes `null` when untagged. Report template line 9 and the new `Needs the tag:` line as in section 2; line 10 "Baseline (last post-released tag): `<prev_tag>`" (VERIFIED) becomes "Baseline: `<base>`". The RUN header (`SKILL.md:246-256`, VERIFIED) gains `anchor_commit:`; the RESULT header and the 8-field return contract do not change, so a caller such as prep keeps reading `status` only.

**Getting `SKILL.md` from 350 lines to at most 127.** Content moves only into existing files, so the installed file list pinned at `tests/unit/test_cli_install.py:217-222` (VERIFIED) does not change. Line ranges VERIFIED by my read; "after" counts are INFERRED targets.

| Part (lines now) | Now | After | Where the rest goes |
|---|---|---|---|
| Front matter (1-6) | 6 | 6 | Description drops "freshly tagged"; argument-hint becomes `<version> (e.g. v1.4.1): its tag if one exists, else HEAD holding that version. Optional: --output <dir>` |
| Metadata comment (8-13) | 6 | 0 | Deleted: it repeats the command front matter (`post-release.md:4-8`, VERIFIED) |
| Bash note comment (15-24) | 10 | 0 | `refs/workstream-playbook.md`, top of Workstream C (it is about C's install runs) |
| Title, Triggers (26-37) | 12 | 3 | One line: invoked only through `/sc:post-release`, flags pass through |
| Purpose, three choices (39-59) | 21 | 6 | Choice 2 is already `refs/fan-out-pattern.md:37-39` (VERIFIED); choice 3 is already `refs/golden-rule-evidence.md:3-9` (VERIFIED); choice 1 stays as one Wave 1 line |
| Wave 0 (63-81) | 19 | 13 | Previous-tag rule to `refs/additive-diff.md` |
| Wave 1 (85-105) | 21 | 9 | Mode detection (93-101) to `refs/additive-diff.md:5-7` (VERIFIED as the "When this path runs" home); the long anchor paragraph stays one line |
| Wave 2 (109-138) | 30 | 5 | Table (113-121) and class list (127-132) already in `refs/workstream-playbook.md:29-40,76-87` (VERIFIED) |
| Wave 3 (142-171) | 30 | 5 | Controller one-shot or decompose (146-159) to a new section of `refs/fan-out-pattern.md`; team shape (161-167) already at `fan-out-pattern.md:5-29` (VERIFIED) |
| Wave 4 (175-195) | 21 | 6 | Summaries (179-187) already in `refs/workstream-playbook.md:44-108` (VERIFIED) |
| Wave 5 ref table, outputs (199-221) | 23 | 12 | Kept, shortened |
| audit.log, header field sources, emission failure (223-243, 275-277) | 25 | 0 | New section "Run records" in `refs/golden-rule-evidence.md`: the run's evidence trail |
| RUN and RESULT blocks (245-273) | 29 | 4 | Two one-line summaries that keep the literal `<!-- SC:POST-RELEASE:RUN` and `<!-- SC:POST-RELEASE:RESULT` the eval greps for (`post_release_command_contract.yaml:89`, VERIFIED); full blocks to "Run records" |
| Return contract (279-292) | 14 | 12 | Kept: it is the caller interface |
| Error table, output, exit (294-309) | 16 | 0 | Each row already appears as a STOP or WARN in a wave, in `fan-out-pattern.md` or in Guardrails |
| Execution overview (313-320) | 8 | 0 | Deleted: a recap of the waves |
| Boundaries (324-337) | 14 | 9 | "Scan the real code at the release tag" becomes "at the anchor" |
| Guardrails (341-350) | 10 | 7 | The directory-name bullet stays only in the command (`post-release.md:79`, VERIFIED); the "Never stage machine-generated" bullet is kept verbatim (key at `test_worker_contract.py:3750`, VERIFIED) |
| Blank lines and headings | about 37 | about 23 | |

Target about 120 lines, a 7-line margin under 127. The command's boundary sentence "those live only in the protocol skill" (`post-release.md:77`, VERIFIED) becomes "in the protocol skill folder", since the full header blocks move to a ref in that folder.

**Command** `src/superclaude/commands/post-release.md` (85 lines, VERIFIED). Required Input (line 15) and the options row (line 35): "A release `<version>`; its tag when one exists, else `HEAD`, which must hold that version." Description (line 3) drops "Runs AFTER the release step tags a version". Behavioral Summary (line 44) says "anchors every scan to the tag, or to `HEAD` before the tag". One example added: "Before the tag, from the prep branch: `/sc:post-release v1.4.1 --output docs/testing/v1.4.1/`". Related Commands adds `/sc:release-prep`: "calls this command as its default docs sync". About 92 lines.

## 7. Standalone future of /sc:post-release and the after-tag run

**Decision: `/sc:post-release` stays a standalone command with the same name, argument and flag.** One command, two anchor kinds, no mode flag:

| Run | When | Anchor | What it does |
|---|---|---|---|
| Untagged (the main run) | Inside prep, Wave 2, through `DOCS_SYNC` | Prep commit (`HEAD`) | Full or additive sync of A, B and C; writes `docs/testing/vX.Y.Z/` with `"tag": null` |
| Tagged (the after-tag run) | After the tag and the merge-back into `integration`, release page Step 6 | The tag's commit | Additive from the untagged manifest of the same version: delta `<anchor_commit>..vX.Y.Z`; ancestry check; fills `tag` in the manifest |
| Tagged, no prior untagged run | A release made without the new prep (for example the 6.4.0 run with today's prep) | The tag's commit | Today's behaviour, unchanged |

What still runs after the tag, and why it is worth keeping:

- The delta between the prep anchor and the tagged commit is real: prep review fixes and staging fix pull requests from release testing land after the anchor (`sc-release-testing-protocol/SKILL.md:46`, VERIFIED: fix pull requests go into staging). Usually small; the additive procedure already skips untouched docs and carries C forward when the install surface did not change (`additive-diff.md:42`, VERIFIED).
- The ancestry check of the tag on the mainline only has meaning once a tag exists (`SKILL.md:89`, VERIFIED).
- Writing the tag into the manifest makes the next release's baseline a tagged manifest again, the case every older rule already handles (INFERRED).

The after-tag run is recommended, not a gate. If it is skipped, nothing breaks: the next release's baseline rule takes the untagged manifest and diffs from its `anchor_commit` (section 6). Its docs pull request, when it has changes, lands on `integration` and ships with the next release, which is today's flow limited to the small delta.

**Release page Step 6, new body** (title and both pinned commands kept):

> The docs of X.Y.Z shipped in the release: the prep PR carried them (Step 2 item 6). After the tag exists and `master` is merged back, run the short follow-up. It documents what merged after the prep anchor and records the tag:
> `git fetch origin` / `git switch -c post-release-vX.Y.Z origin/integration` / `/sc:post-release vX.Y.Z`
> It writes to `docs/testing/vX.Y.Z/` next to the prep run's files. If its report says nothing changed since the anchor, its only change is the manifest; open the PR anyway, so the next release diffs from a tagged manifest.

**What is no longer said:** "It runs only after the tag exists" (`release-procedure.md:201`, VERIFIED), the false-finding warning about branches cut before the prep merge (line 195), and the guides.

## 8. How the docs changes land

**Decision: same prep pull request, as a second commit `docs(release): sync the docs of X.Y.Z` after `chore(release): prepare X.Y.Z`.** The person who merges the prep pull request into `integration` merges both.

Why, from the release mechanics:

1. **The tested commit stays the shipped commit.** After the prep merge, prep prints `PREP_MERGED ... next: /sc:release-testing --commit <sha>` with the prep merge commit (`release_prep.py:682-688`, VERIFIED). Release testing promotes exactly that commit onto `staging` and says "the tested commit is the shipped commit" (`refs/run.md:74-75`, VERIFIED). If docs came in a later pull request, either the tested commit would lack them or prep's handoff would have to print a different commit (INFERRED).
2. **The release pull request is a merge commit from `integration` to `master`** that "carries nothing new" (`release-procedure.md:42`, VERIFIED), and anything merged into `integration` before it opens rides along (line 104, VERIFIED). A second pull request would also ride along, but only if it merges before release testing promotes, which adds an ordering rule nobody enforces (INFERRED).
3. **One review cycle, not two.** Each pull request into `integration` needs one approving review, and a push voids an earlier approval (`release-procedure.md:25`, VERIFIED). A second docs pull request doubles that for the person.
4. **A second commit, not one commit.** The five-path stage and commit lines stay verbatim (pinned by `tests/skills/test_release_prep_protocol.py:80-83`, VERIFIED, and the worker-contract keys `test_worker_contract.py:4945-4954`, VERIFIED), and a reviewer can read the version bump apart from the docs.

Cost, stated plainly: the prep pull request is bigger and stays open longer, and pr-submit's review loop now also reviews docs, so it may raise more findings (INFERRED). A prep run now lasts as long as a docs sync; prep already runs in a person's own session (prep `SKILL.md:9`, VERIFIED), so no worker timeout applies.

**The 6.4.0 run is not blocked.** Nothing is built in this run. The 6.4.0 prep runs with today's files; its docs follow today's Step 6 after the tag. If the new post-release is installed by the time 6.4.0 is tagged, that run is the "no prior untagged run" row of section 7 and behaves as today (INFERRED).

## 9. Install proof ownership and handoffs

**Ownership, one owner per proof:**

| Proof | Owner | Tool | On which commit |
|---|---|---|---|
| Release-grade install: fresh, upgrade, `update.sh`, four safety cases (U1 to U3, A1 to A4) | `/sc:release-testing` | `docs/testing/release/e2e-install.sh` (unchanged) | The staging head, which starts as the prep merge commit (enrichment 4.2, VERIFIED there) |
| "My script edits still install" smoke | Post-release Workstream C | Its existing fresh throwaway install (`SKILL.md:131`, `workstream-playbook.md:95`, VERIFIED) | The working tree at `<anchor>` plus C's uncommitted edits |
| Tag points at the tested tree | Release page Step 3 tree check, later `/sc:release` | `git rev-parse <merge-sha>^{tree} <reviewed-head-sha>^{tree}` (`release-procedure.md:118`, VERIFIED) | The release merge commit |

Why C does not call `e2e-install.sh`: the script installs a commit (`resolve()`, `e2e-install.sh:70`, VERIFIED), and C must prove its edits before prep commits them, so the script cannot see them (INFERRED). Running the full matrix twice for the same candidate would also be duplicate work. C's smoke is three commands (install, `--version`, `--help` plus one smoke), not a copy of the script's seven scenarios. Its result value stays one of `green`, `red`, `carried-forward`, `not-applicable` (`SKILL.md:291`, VERIFIED); no new value.

Why C keeps a smoke at all: the golden rule says a script change not re-run to green is not done (`workstream-playbook.md:102`, VERIFIED), and a red smoke inside prep stops a broken install doc before review, hours before release testing would find it (INFERRED). Flip in section 12.

**Handoff changes for `/sc:release-testing` (issue 1267).** No script or skill change. `promote.sh`'s readiness refusal (`[Unreleased]` must be empty, tag must not exist, three version places agree; enrichment 4.2, VERIFIED there) still holds, because the second prep `check` guards the same three facts after the sync. One wording change: `refs/run.md:74` (VERIFIED) "Release-prep (`/sc:release-prep`: version, changelog, release notes)" adds "and the docs sync". Issue 1267's out-of-scope line "docs and the install run on the tag (`/sc:post-release`, #1270)" (enrichment 8.3) gets a comment: docs now run before testing, inside prep. Catalogue row G06's steps stay true: `/sc:post-release` with no argument still stops (`docs/testing/release/G06-pr-git-closeout.md:229-237`, enrichment, VERIFIED there), and the templates folder still holds exactly two files (`:116,119`).

**Handoff changes for `/sc:release` (issue 1269).** Its result block can keep `next: /sc:post-release vX.Y.Z` (issue 1269 acceptance, enrichment 8.2): that command is now the short after-tag run of section 7. Two text changes for 1269: its out-of-scope line "docs and the install run (#1270)" now points at prep, and its Step 6 edit of the release page must keep this design's Step 6 body. Both issues edit Step 6 and `tests/docs/test_release_procedure.py`; whichever pull request lands second rebases onto the first. This design adds one row to `_REQUIRED_COMMANDS` and removes none, so 1269's rows do not collide (INFERRED from `test_release_procedure.py:19-50`, VERIFIED).

## 10. Test and doc changes, and what is cut

**Existing tests that change** (all lines VERIFIED in this run unless marked):

| Test | Change |
|---|---|
| `tests/skills/test_post_release_base_branch.py:61-62` `_paragraph()` | Prefix becomes `**Anchor the scan to the anchor commit.**`; the six required strings of `:70-82` stay, inside the paragraph's tagged-run part |
| same file `:100-104` | Prefixes become `**Output:** resolved anchor` and `**Exit criteria:** anchor resolved` |
| same file `:107-109` | Unchanged: the tagged WARN line still ends "then continue, anchored to the tag" |
| same file `:123-137` | Renamed `test_tag_resolution_is_exact`; drops the required "No tag `<version>` found locally or on origin"; keeps the other six strings and both `not in` lines ("pre-tag", "whose name contains it") |
| same file `:140-148` | Reads the baseline rule from `refs/additive-diff.md`; requires "`anchor_commit`", "version numbers", "ground-up"; `git show <tag>:CHANGELOG.md` becomes `git show <anchor>:CHANGELOG.md` |
| `tests/skills/test_worker_contract.py:3742` | Key text updated to the new anchor paragraph; `:3750` unchanged (bullet kept verbatim) |
| same file, near `:4943-4954` | Two new `never-worker` entries for prep's docs stage and commit lines (INFERRED that the table must list every git-writing line; its existing entries show the pattern) |
| `tests/skills/test_release_prep_protocol.py:90-95` | Backticked slash commands in Waves: `set()`; any `/sc:` in Waves still at most `/sc:release-prep` |
| same file `:64-69` | Stop codes add `E-DOCS` |
| `tests/commands/test_release_prep_command.py:92-96,99-102` (enrichment, VERIFIED there) | No code change; passes once command and skill bullets are edited together |
| `tests/docs/test_release_procedure.py:19-50` | Add `"/sc:post-release vX.Y.Z --output docs/testing/vX.Y.Z/"`; add "`SKILL.md` line 74" and "human-run test guides" to the removed-text list at `:178-183` |
| `tests/core/test_how_we_work_routing_table.py:608-619` (enrichment, VERIFIED there) | Case S13 stops requiring "`<existing release tag>`" and "tagged commit"; the routing guide lines it reads (`src/superclaude/core/HOW-WE-WORK.md:237,356`, enrichment) and the guide's plugin copy change with it |
| `tests/release_prep/*`, `tests/unit/test_cli_install.py`, eval `post_release_command_contract.yaml`, `G06-pr-git-closeout.md` | No change |

**New tests.**

1. The one that fails on today's behaviour, in `tests/skills/test_post_release_base_branch.py`:

```python
def test_untagged_version_anchors_to_head():
    text = _SKILL.read_text(encoding="utf-8")
    assert "No tag `<version>` found locally or on origin" not in text
    assert "HEAD^{commit}" in text and "anchor_kind" in text
    manifest = (_SKILL.parent / "templates" / "post-release-manifest.json").read_text()
    assert '"anchor_commit"' in manifest
```

Today `SKILL.md:71` holds the STOP sentence and the template has no `anchor_commit` (VERIFIED), so it fails.

2. Size caps, same file: `SKILL.md` at most 127 lines and `post-release.md` at most 100. Fails today (350). No test enforces 127 now (enrichment negative evidence, VERIFIED there).
3. Prep, `tests/skills/test_release_prep_protocol.py`: the `Parameters` section declares exactly `DOCS_SYNC` = `/sc:post-release` and `PR_OPEN` = `/sc:pr-submit --monitor 3`, and the docs stage line comes after a second `release_prep.py check` line. Fails today (no section).

**Doc changes:** release page Step 2 item 6 and Step 6 (sections 5 and 7); the two command files; the moved content in three post-release refs; the two templates; `refs/run.md:74` of release-testing; the two routing-guide lines.

**What is cut:**

- Post-release: the tag-required STOP; the metadata comment; the execution overview; the error table; the copies of ref content in Waves 2 to 4.
- Prep: the ban on running post-release; the "nothing else" in "Edit the five paths and nothing else".
- Release page: "It runs only after the tag exists", the stale line-74 citation, the guides wording.
- Not built, on purpose: no `--anchor` flag, no ninth check leg, no `_dirty` change, no new script, no new ref or template file, no change to `e2e-install.sh` or to any release-testing script, no new `c_e2e_result` value, no mode flag on post-release.

## 11. Reuse per role

| Role | Reused as is | Where (VERIFIED) | New code |
|---|---|---|---|
| Choose version, read prep state | `scripts/release_prep.py propose` | `release_prep.py:410-471` | None |
| Version places, changelog cut, notes, retire data | Release page Step 2 items 1 to 5, run by title; `scripts/gen_retired_install_data.py` | `release-procedure.md:44-66` | None |
| Early check and overlap guard | `release_prep.py check`, eight legs, run twice | `release_prep.py:586-595,635-693` | None (one more call) |
| Docs sync A, B, C | `/sc:post-release` through `DOCS_SYNC` | `post-release.md:13-36` | Anchor rule, baseline rule (text only) |
| Commit prep paths and docs | Prep skill's own stage and commit lines | prep `SKILL.md:25-26` | Two more lines of the same kind |
| Open the prep pull request | `/sc:pr-submit --monitor 3` through `PR_OPEN` | prep `SKILL.md:27` | None |
| Candidate install proof | `/sc:release-testing` rows U1 to U3, A1 to A4 with `e2e-install.sh` | `e2e-install.sh:14-16`, `refs/run.md:74-75` | None |
| C's smoke of its own edits | Post-release package-class install | `SKILL.md:131`, `workstream-playbook.md:95` | None |
| Tree equality of tag and tested head | Release page Step 3 | `release-procedure.md:118,121` | None |
| Tag, publish, merge back | Release page Steps 4 and 5, later `/sc:release` (issue 1269) | `release-procedure.md:141-184` | None |
| After-tag delta and tag record | `/sc:post-release vX.Y.Z`, additive | `refs/additive-diff.md:9-55` | Baseline rule text |
| Parameter declaration shape | Release-testing's `ROLES`: declared once, used by name | `sc-release-testing-protocol/SKILL.md:11,39` | A 6-line table in prep |

## 12. Assumed answers the owner may flip

No person answered questions in this run (seed brief line 13, VERIFIED). Each answer below is mine.

| Question | My answer | What flipping it changes |
|---|---|---|
| Which anchor replaces the tag? | Prep branch `HEAD` after the prep commit; tag when one exists | Prep merge commit: docs need a second pull request after the prep merge, and `PREP_MERGED` must print a later commit for release testing (script and `test_check.py:139-157` change). Release merge commit: docs land after the tag again |
| How is the anchor chosen? | Implicit: tag, else `HEAD`; no flag | Add `--anchor <ref>` (default `HEAD`): one options row, one new test, and `test_post_release_command_has_no_base_flag` stays; callers can scan a commit they have not checked out |
| Untagged run with wrong version metadata? | STOP | WARN and continue: matches today's tone, but a stale branch then runs against the wrong release |
| Where do the docs land? | Same prep pull request, second commit | Second pull request before the release pull request: one more review, a merge-order rule before promotion, and prep's handoff commit changes. One commit: the five-path pins at `test_release_prep_protocol.py:80-83` and the worker-contract keys change |
| Does `_dirty` get a bounded rule? | No; ordering keeps the tree clean, and an interrupted sync should refuse | Allow tracked changes when `HEAD` is the prep commit: an interrupted sync resumes without stashing; `_dirty`, `test_propose.py:181-199` and a new case change |
| Does a ninth check leg guard the docs? | No | A "docs manifest present" leg: the script learns post-release's output path, breaking the nesting rule; `test_check.py:90-91` changes |
| Does `/sc:post-release` stay standalone? | Yes, same interface | Fold it into prep only: Step 6 goes, `test_release_procedure.py:41-42` and 1269's `next:` line change, and an after-tag delta is never documented |
| Is the after-tag run kept? | Yes, recommended, not a gate | Drop it: Step 6 says "nothing after the tag", 1269 prints a different `next:`, and every later baseline is an untagged manifest |
| Who owns the install proof before the tag? | `/sc:release-testing` with `e2e-install.sh`; C keeps its own smoke | C skips its smoke in an untagged run and records `not-applicable` with "install proof owned by release testing": a faster prep, but a broken install doc is found hours later |
| Which skill choices become parameters? | `DOCS_SYNC` and `PR_OPEN` | Only `DOCS_SYNC`: `test_release_prep_protocol.py:90-95` keeps `{"/sc:pr-submit"}`, and the file mixes both styles |
| Where are the parameters declared? | A `## Parameters` table in prep's `SKILL.md` | A shared file read by several skills (none exists today): one more installed file and a test of its list |
| Does prep pass `--output`? | Yes, `docs/testing/vX.Y.Z/` | Rely on the default: the sync may pick `.dev/releases/current/vX.Y.Z/`, which the stage line excludes, so the report would not ship |
| Where does moved skill content go? | Only existing refs and templates | A new `refs/anchor.md`: a cleaner home for the anchor paragraph, but `test_cli_install.py:217-222` changes |
| How does Step 2 hold the docs sync? | Folded into item 6, no renumbering | A new item 6: items 6 to 9 become 7 to 10, and "item 9" (lines 25, 73, 184) and prep's "items 1 to 6" change |
| On `partial` from the sync, does prep stop? | No: commit and continue; gaps are in the report | Stop on `partial` too: fewer gaps reach review, but a release can stall on an honest gap |
