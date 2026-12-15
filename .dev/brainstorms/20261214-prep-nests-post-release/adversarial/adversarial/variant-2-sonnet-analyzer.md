---
variant: 2
persona: analyzer
focus: root-cause analysis and evidence-based reasoning for architecture
topic: release-prep nests post-release, no tag needed (issue 1374)
repo_head: 7543a9b52 (= origin/integration)
claim_tags: "[V] verified by reading the line in this run; [I] inferred from verified lines; [U] unverified"
created: 2026-12-14
---

# Variant 2 (analyzer): release-prep nests the docs sync, the sync stops needing a tag

Reading guide. Every claim carries a tag: [V] I read the cited line in this run, [I] it follows from lines I read, [U] I could not verify it. Paths are relative to the repo root. In skill text the branch roles stay role words (the prep skill test bans the real names, `tests/skills/test_release_prep_protocol.py:98-101`); in this document I use the real names: `integration` (development), `staging`, `master` (release).

## 1. Summary, root cause, thesis

Summary (5 lines):

1. The tagged release is stale because the docs sync uses the tag as its only anchor, so it can only start after the tag, which is after the tested commit is frozen.
2. The new anchor is the prep commit (`chore(release): prepare X.Y.Z`), passed as `--anchor <40-hex sha>`; the tag stays the default anchor of a standalone run.
3. `/sc:release-prep` calls the sync once, after the prep commit and before the pull request, through one parameter (`DOCS_SYNC`, default `/sc:post-release`); the docs land as a second commit of the same prep pull request into `integration`.
4. `scripts/release_prep.py` is not touched (eight legs, `_dirty` unchanged); a second run of `check` after the sync is the guard. The install proof stays with `/sc:release-testing`.
5. The post-release skill goes from 350 to about 120 lines by deleting text its refs already repeat; its command from 85 to about 97.

### Root cause, with evidence

Symptom [V]: the docs sync for 6.0.0 is commit `bc3d796aa` ("docs: post-release sync and install runs for 6.0.0", #649), made 12:31 PM Central on 2026-11-18. Tag `v6.0.0` points at `3f3b34a26`, made 10:30 AM Central the same day. `git merge-base --is-ancestor v6.0.0 bc3d796aa` answers no, and `git tag --contains bc3d796aa` lists `v6.1.0` and two archive tags but not `v6.0.0`. So the docs of 6.0.0 shipped inside 6.1.0.

Three ordering constraints produce that, all in text I read:

| # | Constraint | Where | Kind |
|---|---|---|---|
| C1 | The skill refuses to start without a tag: STOP when no tag is found, and a second STOP when the tag is not local after the fetch | `src/superclaude/skills/sc-post-release-protocol/SKILL.md:71`, `:91` [V] | hard stop |
| C2 | The release page puts the run after the tag and after the merge-back, on a branch cut from `integration` after Step 5 | `docs/developer-guide/release-procedure.md:188-193`, `:201` [V]; the command says the same at `src/superclaude/commands/post-release.md:15` [V] | process order |
| C3 | The tested commit is frozen: `/sc:release-testing` promotes one exact commit that must already be on `integration` (`refs/promote.md:12`, `:14`), and `/sc:release` accepts only the head it tested (`refs/run.md:64-70`, refusal `head_moved`) [V]. Page line 42 says the release pull request "carries nothing new" and line 104 says what merges later "goes under the next `## [Unreleased]`" [V] | structural | the real cost of C1 and C2 |

C1 exists because the skill anchors its whole scan to the tag: `SKILL.md:57` ("derive the surface from the version's tagged commit, not whatever happens to be in the working tree"), `:69-71` (lookup), `:89` (anchor, ancestry, fetch) [V]. C2 follows from C1 (the page cannot ask for a run the skill refuses). C3 is why a late docs pull request cannot be rescued: once testing starts, a docs commit on `integration` is not in the shipped commit.

### Alternative explanations tested against the code

| Hypothesis | Test | Result |
|---|---|---|
| H1: the docs need code that only the tag has | Step 3 requires the merge commit's tree to equal the reviewed head's tree (`release-procedure.md:121`: "the two trees are equal") and Step 2 says the release pull request adds nothing (`:42`) [V]. So the tagged tree equals the tree one can read on `integration` before the tag. | Rejected. The tag carries no code the prep head lacks [I]. |
| H2: the docs must quote tag-only facts (release URL, install from the tag) | The sync reads the tag for three jobs only: a commit to read (`SKILL.md:89`), a diff end (`additive-diff.md:13`, `:14`, `:42`) and a build target (`workstream-playbook.md:93-95`) [V]. All three accept a commit. `e2e-install.sh` already resolves a commit or a tag with `git rev-parse --verify --quiet "$1^{commit}"` (`e2e-install.sh:70`) and installs from a `git archive` when origin lists no ref (`:252-260`) [V]. | Mostly rejected. What is left is the published GitHub release and the GitHub-side tag fetch, which no doc needs as an input (section 3) [I]. |
| H3: release testing, not post-release, blocks an earlier run | `refs/run.md:74-75` says release prep runs on `integration` BEFORE testing so that "the tested commit is the shipped commit" [V]. Prep ends before the freeze (C3). | Rejected as the cause, accepted as a limit: it rules out any option that lands docs after testing starts (section 8). |
| H4: the order is just habit, written in many places | The order is encoded in `SKILL.md:41`, `:53`, `:71`; `post-release.md:15`; `release-procedure.md:188`, `:201`; `HOW-WE-WORK.md:237`, `:305-306`, `:356` and routing case S13 (`tests/core/test_how_we_work_routing_table.py:608-619`) [V]. | True but a symptom: they all repeat C1. Fixing C1 and moving the call point fixes the source; the others are text edits (section 10). |

Verdict [I]: the root cause is one design choice, "the tag is the anchor" (`SKILL.md:57`, `:89`), which forces "run after the tag" (C1, C2), which puts the docs outside the tested commit (C3). The tag adds no information (H1) and every use of it accepts a commit (H2).

A deliberate step I am reversing: commit `a41d1c2ed` (2026-12-14, #1270) removed the older "pre-tag run, confirm and continue" route from the skill and added a test that the text holds neither "pre-tag" nor "whose name contains it" (`tests/skills/test_post_release_base_branch.py:123-137`) [V]. The old route was an unprompted fallback with fuzzy tag matching; the route below is an explicit input (`--anchor`), with no prompt and no fuzzy match. The commit message does not say why it was removed [V]; I read the test name ("untagged route is gone") as a cleanup of fuzzy matching, not a ban on untagged runs [I].

### Thesis

Move the docs sync from after the tag to inside the prep pull request by swapping its anchor from a tag to the prep commit, and change nothing else that does not have to change.

## 2. Anchor: what replaces the tag

Name: the prep commit, meaning the commit `chore(release): prepare X.Y.Z` that prep's Wave 2 creates (`sc-release-prep-protocol/SKILL.md:26`) [V]. It is the `HEAD` of the prep branch at that moment.

How it is resolved: prep runs `git rev-parse --verify --quiet "HEAD^{commit}"` once, right after the prep commit, and passes the 40-hex answer as `--anchor <sha>`. The sync re-resolves the value with the same command and stops if it is not a commit. The form is the one `e2e-install.sh:70` already uses for "a commit or a tag" [V], so a tag name and a sha are both valid values of `--anchor`.

Why this commit and not the two others in the seed:

| Candidate | Verdict | Evidence |
|---|---|---|
| Prep branch head after the prep commit | Chosen | It holds the version bump, the changelog cut and the notes (needed: C's check of `--version`, A's read of `[X.Y.Z]` in `CHANGELOG.md`, `workstream-playbook.md:25`, `additive-diff.md:14` [V]). It contains the `integration` tip it was cut from: `propose` refuses `not_from_development` otherwise (`release_prep.py:358-363`) [V]. |
| `integration` tip after the version bump | Rejected | The bump is not on `integration` until the prep pull request merges (page `:42`, `:75`) [V], and the tip moves with every merge, so it is not a stable name for what was scanned [I]. |
| Merge commit candidate | Rejected | The merge commit does not exist before the merge, and the sync must run before the pull request opens (section 4) [I]. |

Lineage check without a tag (replaces the first warning of `SKILL.md:72` and the ancestry paragraph at `:89`): for a commit anchor the sync asks the opposite question, "does the anchor contain the default branch tip": `git merge-base --is-ancestor refs/remotes/origin/<default-branch> <anchor>`, with the default branch resolved live as today (`git ls-remote --symref origin HEAD`, `SKILL.md:89`) [V]. A "no" is a release-integrity finding ("the anchor is behind `<default-branch>`; docs may miss merged code"), a failed fetch means "unverified", as in `:89`. The second warning (tree version disagrees) reads the anchor's own `pyproject.toml` with `git show <anchor>:pyproject.toml` instead of the working tree. Both stay WARN, never STOP [V for today's wording at `:72`, `:300`; the commit-anchor form is new design].

How the manifest and the report name an untagged run:

| Place | Today | New |
|---|---|---|
| Manifest `version` | `"v6.0.0"` style (`templates/post-release-manifest.json:5`) | `"vX.Y.Z"`, unchanged. Prep knows the version, so there is no need for the branch-plus-sha name the one earlier untagged run had (`docs/testing/master-51f0c9a1/`, manifest `"tag": null`, `"version": "master-51f0c9a1"`) [V] |
| Manifest `tag` | the tag | `null` while untagged; the template and one real manifest already allow `null` [V] |
| Manifest new fields | none | `anchor` (40-hex), `anchor_kind` (`commit` or `tag`), `previous_anchor`; `schema_version` stays 1 because the fields only add and an old manifest without them is read as "anchor = its tag" [I] |
| Report line 9 | `Version / tag: <version> (<tag>)` | `Version / anchor: <version> (<tag>, or "commit <sha12>, untagged")` |
| RUN header | `previous_tag` field (`SKILL.md:248`) | keep `previous_tag`, add `anchor: <sha12 or tag>` |
| Output folder | `docs/testing/<version>/` | unchanged (`post-release.md:36`) |

What the anchor does not promise: the commit that is tested, `X`, is the merge commit of the prep pull request and can be newer than the anchor if `integration` moved before the merge [I]. The manifest keeps the anchor, so the next release's diff `<previous_anchor>..<this_anchor>` still covers every commit between the two; nothing is lost, it is documented one release later (risk R3).

## 3. What each workstream can and cannot prove before a tag

| | A user docs | B technical docs | C install and deploy scripts |
|---|---|---|---|
| Can prove on the prep commit | Every claim about a flag, command or default against the code at the anchor, and each corrected example against the anchor's `--help` (`workstream-playbook.md:50`) [V] | Every architectural claim marked `[CODE-VERIFIED]`, `[CODE-CONTRADICTED]` or `[UNVERIFIED]` against the anchor's source (`:60`) [V] | That the install assets match the code (read) and that the anchor installs: `e2e-install.sh` takes any commit and, when origin lists no ref at it, installs from a `git archive` of it (`e2e-install.sh:7-9`, `:252-260`) [V] |
| Cannot prove | Anything about the published GitHub release or the tag page | Same | An install by tag name from GitHub. Note that even with `--candidate vX.Y.Z` the script installs `git+<url>@<commit>` (`e2e-install.sh:266`) [V], so no existing proof covers the tag name; the tag points at the same tree as the reviewed head (`release-procedure.md:121`) [V], so the gap is GitHub-side only [I] |
| Left for after the tag | Nothing required | Nothing required | Nothing required (optional repair run, section 7) |

The real end-to-end run: a changed install script cannot be re-run by `e2e-install.sh` before it is committed, because the script only accepts commits (`resolve()`, `:70`) [V]. The sync does not commit (`SKILL.md:336`) [V]. So the honest pre-tag position is: the sync reads, fixes and documents the install assets; the install of record runs afterwards on the commit that holds the fixes, which is the staging head tested by `/sc:release-testing` rows U1 to U3 (`XC-cross-cutting.md:76-77`, `:127`) [V]. I add one option for this, `--install run|defer` (default `run`; prep passes `defer`). With `defer` workstream C reports `c_e2e_result: deferred`, never `green`, so the honesty rule of `workstream-playbook.md:106` ("never write validated without a real green transcript") still holds [V].

### Statements of the current skill that break without a tag

| Lines | Statement | What happens with a commit anchor |
|---|---|---|
| `SKILL.md:71` | STOP when `<version>` resolves to no tag | Hard stop. Kept for the case "no `--anchor` and no tag"; the required strings stay (`test_post_release_base_branch.py:123-137`) |
| `SKILL.md:91` | "The tag must be local after the fetch", else STOP | Hard stop. Applies to the tagged route only |
| `SKILL.md:72`, `:89`, `:300` | WARN when the tag is not an ancestor of the mainline | Gives a false finding for a prep commit (it is on no mainline yet); replaced by the "contains the default branch tip" check (section 2) |
| `SKILL.md:74`, `:95`, `:98-99` | Baseline = highest manifest that names a `tag`; manifests with no tag are skipped | An untagged manifest would be skipped, so release X+1 would diff against X-1 and redo X's work. Rewritten in section 6 |
| `additive-diff.md:13`, `:14`, `:42`, `:53` | `<prev_tag>..<this_tag>`, `git show <tag>:CHANGELOG.md`, `previous_tag` | Read `<prev_ref>..<anchor>` and `git show <anchor>:CHANGELOG.md` |
| `workstream-playbook.md:93-95` | "Build the release artifact for the tag" | Build the anchor; with `--install defer`, do not run it |
| `SKILL.md:3`, `:5`, `:41`, `:53`, `:57`, `:315`, `:328`; `post-release.md:3`, `:15`, `:35`, `:44` | Prose that says "after the tag", "tagged commit", "existing release tag" | Text edits |
| `SKILL.md:218`, `:248`; `templates/post-release-manifest.json:6-8`; `templates/post-release-report.md:9-10` | Fields `tag`, `previous_tag`, "last post-released tag" | Add anchor fields; `tag` may be `null` |
| `SKILL.md:70`, `:75`, `:131`, `:187` | No version STOP, artifact lookup, `pipx install .`, run to green | Do not break (no tag word) [V] |

## 4. How prep nests the sync

Nesting rule (from the issue): another skill is named only through a parameter with a default value, and the caller never describes the callee's insides. No IronClaude skill does this today (no `{{...SKILL}}` token and no `--*-skill` flag found; enrichment section 6.2 [V by the context run]); `/sc:brainstorm --handoff none|design` is the nearest. So this is a small new convention, kept to two rows.

Parameters, declared in the prep skill in a new section "Shared skill parameters" placed after "Repository and GitHub call rules" and outside `## Waves`:

| Name | Default | Meaning |
|---|---|---|
| `DOCS_SYNC` | `/sc:post-release` | The command Wave 2 runs through the Skill tool for the docs and install sync. The value `none` skips the step |
| `DOCS_SYNC_ARGS` | `v<X.Y.Z> --anchor <anchor> --protect <the five paths> --install defer` | The call shape. `<anchor>` is the sha of section 2 |

The callee declares its half of the interface in the options table of its own command file: `--anchor <ref>` (default: the tag named by `<version>`), `--protect <path>...` (default: none; files the caller owns, which the sync never edits and where it records a gap instead), `--install run|defer` (default `run`). The shared names are the three flags; the defaults of the callee are what a standalone run gets, so a standalone run is unchanged [I].

Why this keeps the Waves test green: `tests/skills/test_release_prep_protocol.py:90-95` asserts that the only backticked slash command in `## Waves` is `/sc:pr-submit` [V]. The Waves refer to `DOCS_SYNC` by its parameter name; the default value lives in the parameter section, outside Waves [I].

Call point (new lines inside Wave 2 of the prep skill, after the existing commit line `SKILL.md:26`, before Wave 3):

```text
   - Set `<anchor>` to `git rev-parse --verify --quiet "HEAD^{commit}"`. Unless `DOCS_SYNC` is `none`, run `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool. A `status` of `failed` is STOP `E-SYNC`.
   - Run `check X.Y.Z --base origin/<base>` again: the sync must leave the five paths as committed. On `CHECK_FAILED` run `git restore -- <the five paths>` and check again once, else STOP `E-CHECK`.
   - Stage with `git add --all -- . ':(exclude).dev'` and commit with `git commit -m "docs(release): sync the docs for X.Y.Z"`
```

Why a second `check` is the guard and no new leg is needed: without `--pr`, every leg reads the working tree (`release_prep.py:647`, `ctx["get"] = _read`) [V], and the legs cover the three version places, `[Unreleased]`, the version section, kept entries, `SOURCE_TAGS` and the notes file (`:586-595`) [V]. A sync that touched `CHANGELOG.md`, the version files, the notes or the retire data trips one of them [I]. A pass of `check --pr <n>` after the merge (Wave 4, unchanged) runs the same legs on the merge commit, so the docs commit is covered twice (`:648-658`) [V].

What prep reads back from the callee: only the two fields of the callee's published return contract, `status` and `report_path` (`SKILL.md:283-289` of the post-release skill) [V]. What prep never says: the names of the workstreams, the waves, the manifest, the audit log, the tag lookup, the baseline, the install classes. The new test (section 10) greps the prep skill for those words.

## 5. What is removed or changed in release-prep

Prep skill (`SKILL.md`, 61 lines now, cap 80 at `test_release_prep_protocol.py:56-57` [V]). Planned size 76:

| Edit | Lines | Note |
|---|---|---|
| Intro `:7-9`: "edits five files, commits them" becomes "edits five files, has the docs synced, commits both" | 0 | in place |
| `:15` keep; add "the docs commit that follows holds only what `DOCS_SYNC` wrote" | +1 | the five-path stage line test reads the first `git add` line only (`:80-82`) [V] |
| New section "Shared skill parameters" (table of section 4) | +6 | |
| Wave 2: three sub-lines of section 4 | +3 | |
| Error table: row `E-SYNC` | +1 | the test pins the code set (`:64-69`); add `E-SYNC` to it |
| Will Do: "Run `DOCS_SYNC` once, after the prep commit and before the pull request" | +1 | |
| Will Not Do `:58`: drop "or post-release" ("any release testing or release command") | 0 | the nested call goes through the parameter, not by name |
| Will Not Do `:61`: "Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and never touches the five" | +1 | |
| Return contract: the last line is unchanged | 0 | |
| Prep skill folder | 0 | still one file (`:60-61`) |

Prep command (`release-prep.md`, 69 lines, cap 70 at `test_release_prep_command.py:66-67` [V enrichment]): the Boundaries bullets must equal the skill's bullet for bullet (`:92-96`), so the Will Do line adds 1 line (70, exactly at the cap) and the two Will Not lines change in place. The Related Commands row `/sc:release`, `/sc:post-release` ("Merge to the release branch and tag; follow the tag", `:68`) is reworded in place: "Merge and tag; `/sc:post-release` only repairs a release that skipped the sync". No new flag: `argument-hint` stays `[X.Y.Z] [--pr <n>]`. The way to skip the sync is the parameter value `none`, not a flag.

`scripts/release_prep.py`: zero lines changed [I]. Reasons, leg by leg:

| Leg (`:586-595`) | Stays? | Why |
|---|---|---|
| `version_format`, `tag_absent`, `source_tags` | yes | They read tags and version text; a docs sync has no input to them. `tag_absent` is the proof the tag does not exist yet, which is the exact situation the sync now runs in |
| `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `notes` | yes | They are the guard for the second `check` run (section 4): they are what a careless sync would break |
| ninth leg "docs present" | not added | `tests/release_prep/test_check.py:90-91` pins exactly eight legs; the docs are not a release gate, release testing is |

`_dirty` (`:306-318`) stays strict [V]. It is only read by `propose` at the start of a run (`_tree_step`, `:350-357`) [V]. In a normal run the docs are committed before any later `propose`, so the tree is clean. In a run that died between the sync and the docs commit, the refusal `dirty` names the first docs path and says "commit or stash them, then rerun" (`:353-356`) [V]; that is the right answer, because a half-written sync is not something to resume silently. I considered widening the allowed set to the sync's output; it needs the script to know paths that the sync discovers at run time, and it changes `tests/release_prep/test_propose.py:181-199` [V enrichment]. Rejected as not minimal (flip row F4).

Release page `docs/developer-guide/release-procedure.md`:

| Place | Change |
|---|---|
| Step 2, `:42` | "carries the version bump, the changelog cut and the release notes" gains "and the docs sync, as a second commit" |
| Step 2 item 6 (`:67`) | Gains a first paragraph: run the sync after the prep commit and before opening the pull request; the page does not copy the sync's steps. No new item number: items 7 to 9 and the three "item 9" references (`:25`, `:73`, `:184`) [V] stay valid, and the skill's "Step 2 items 1 to 6" (`SKILL.md:14`) stays true |
| Step 6 (`:186-203`) | Renamed "Step 6: After the tag" (the test only needs the heading to start with "Step 6", `test_release_procedure.py` contents test [V]); drops the `git switch -c post-release-vX.Y.Z` block, the false-finding sentence that cites "line 74" (`:195`, wrong: the warning is line 72) and the "human-run test guides" claim (`:201`, stale) [V]; keeps "start the next cycle under `## [Unreleased]`"; names `/sc:post-release vX.Y.Z` as the repair path only |
| Contents list `:17` | Link text follows the heading; the test needs exactly 8 anchors and 9 H2s [V] |

Prep steps that overlap the docs sync (read from the page and the sync's globs):

| Prep step | Overlap with the sync | Rule |
|---|---|---|
| Version places (`pyproject.toml`, `__init__.py`) | C scans `pyproject.toml` and may "fix wrong version pins" (`workstream-playbook.md:35`, `:102`) [V] | protected; the sync reads them |
| Changelog cut | A's glob "top-level `*.md`" includes `CHANGELOG.md` (`:33`) [V]; the sync also reads the `[X.Y.Z]` section to seed its feature list (`:25`) | protected; one-way dependency: the sync must run after the cut, so it cannot run before the prep commit |
| Release notes `docs/releases/vX.Y.Z.md` | A addresses "anything addressed to end users" (`:33`); whether it would pick this file is [U] | protected |
| Retire data `install_retired_data.py` | C scans install assets (`:35`) | protected |

All four are one rule: `--protect` carries the five paths.

## 6. What changes in post-release

### Behavior changes

| Part | Change |
|---|---|
| Wave 0 inputs | `<version>` still required (`:70` kept, the bare-command stop of `G06-pr-git-closeout.md:229-237` stays true [V]). New optional `--anchor <ref>`, `--protect <path>...`, `--install run\|defer`. With `--anchor`: resolve it with `git rev-parse --verify --quiet "<ref>^{commit}"`; no value gives a stop "anchor is not a commit". Without `--anchor`: the exact-name tag lookup of `:69` and both tag STOPs of `:71`, worded as today, with one added clause "or pass `--anchor <commit>` for a release that is not tagged yet" |
| The two warnings (`:72`) | Tagged route: unchanged, and the line keeps its ending "then continue, anchored to the tag" (`test_post_release_base_branch.py:106-109` [V]). Commit route: the two checks of section 2, as a second line |
| Additive baseline (`:74`, `:95`, `:98-99`) | Baseline manifest = the highest by version number, strictly below `<version>`, among manifests whose `version` parses as `vN.N.N`; `<prev_ref>` = the tag of that version if `git tag --list` has it, else the manifest's `anchor`, else its `tag`. If `<prev_ref>` is not an ancestor of the anchor, the baseline is "unverified" and the workstream runs ground-up. The diff is `<prev_ref>..<anchor>`. The rule "never by a manifest's `version` field" (`:74`) goes: its reason is not stated in the repo [U]; the hazard I can see is a non-numeric version such as `master-51f0c9a1` (`docs/testing/master-51f0c9a1/post-release-manifest.json:4`) [V], which "parses as `vN.N.N`" skips. `docs/testing/` holds only `v5.0.0`, `v6.0.0` and `master-51f0c9a1` [V], so the next baseline is `v6.0.0` under the old and the new rule: nothing gets worse |
| Why the tag-name lookup is safe | A tag created later by `/sc:release` is the merge commit of `integration` into `master`; its tree equals the reviewed head (`release-procedure.md:121`) [V], so `git diff <prev_tag>..<anchor>` of the next release sees the same code whether `<prev_ref>` is the old anchor or the tag. A rebase in the prep pull request can leave the stored anchor unreachable [I]; the tag fallback covers that |
| Install anchor | `workstream-playbook.md:93-95` "for the tag" becomes "for the anchor"; with `--install defer` workstream C reports `deferred` and runs nothing |
| Report and manifest | Fields of section 2; RESULT `c_e2e_result` gains the value `deferred` (the contract table at `:291` and the RESULT line at `:269` list four values) [V] |

### Plan to go from 350 to at most 127 lines (no new file)

No test caps the skill at 127 today (`grep` for the number found only exit codes and a regex length [V enrichment]); the new test of section 10 adds the cap. Moves go only into refs and templates that already exist, so the installed file list at `tests/unit/test_cli_install.py:217-222` does not change [V].

| Block of `SKILL.md` | Lines now | Planned | What happens to the text |
|---|---|---|---|
| Front matter and the comment block `:1-24` | 24 | 8 | Comment cut to one line on why Bash is unrestricted |
| Triggers `:28-37` | 10 | 3 | The command file already says it (`post-release.md:60-66`) |
| Purpose and identity `:39-59` | 21 | 9 | Choices 2 and 3 already point at `refs/fan-out-pattern.md` and `refs/golden-rule-evidence.md`; choice 1 is rewritten for the anchor |
| Wave 0 `:63-81` | 19 | 11 | Baseline detection (`:74`) moves to `refs/additive-diff.md` |
| Wave 1 `:85-105` | 21 | 9 | The one-line ancestry paragraph (`:89`) moves to `refs/workstream-playbook.md` as a new section "Anchor and lineage" (about 14 lines); mode detection (`:93-101`) moves to `refs/additive-diff.md` (about 8 lines) |
| Wave 2 `:109-138` | 30 | 5 | Deleted: the surface table (`:115-121`) and the four classes (`:129-132`) repeat `workstream-playbook.md:31-40` and `:80-85` [V] |
| Wave 3 `:142-171` | 30 | 8 | One-shot or decompose and the portability note (`:148-159`) move to `refs/fan-out-pattern.md` (about 8 lines); the team shape repeats `fan-out-pattern.md` already |
| Wave 4 `:175-195` | 21 | 8 | A, B, C summaries repeat `workstream-playbook.md:44-108`; deleted |
| Wave 5 `:199-309` | 111 | 40 | Ref-load table (`:203-212`) becomes one line. The audit.log lifecycle, field sources and emission-failure prose (`:223-231`, `:237-241`, `:277`) move to `templates/post-release-report.md` as a comment block (about 14 lines). The RUN and RESULT skeletons stay (24 lines) because eval case PRC2 greps them in the skill (`post_release_command_contract.yaml:89`) [V]. Return table 13 to 10, error table 12 to 8 |
| Execution overview `:313-320` | 8 | 0 | Deleted; it repeats the waves |
| Boundaries `:324-337` | 14 | 9 | "Will" and "Will Not" shortened; keeps "never commit" |
| Guardrails `:341-350` | 10 | 8 | Keeps the skill-directory-name rule (`:350`) |
| Total | 350 | about 118 plus blank lines, planned 122 | Ref growth: `workstream-playbook.md` 108 to about 123, `additive-diff.md` 62 to about 72, `fan-out-pattern.md` 39 to about 47, report template 80 to about 94 |

Estimate [I]: my per-block numbers are plans, not measurements; the new test is the check, and a miss means trimming the Wave 5 prose, not adding a file.

Command `post-release.md` (85 lines now): Options table +3 rows, Usage +4 lines (one `--anchor` example), Required Input rewritten in place, behavioral summary two sentences edited; about 97 lines, "about 100" [I]. The Boundaries paragraph about the directory name (`:79`) stays.

## 7. Standalone future of `/sc:post-release`

It stays a command, with the same name and the same default behavior: `/sc:post-release vX.Y.Z` on an existing tag runs exactly as today (the defaults of the three new flags are the old behavior) [I]. It is no longer the normal path to the docs; it has three remaining uses:

1. Repair: a release that was prepped without the sync (the prep for 6.4.0 will run on today's prep, so 6.4.0 is the first case), or docs that drifted. Run it on the tag, or with `--anchor <commit>`.
2. A sync of any commit by hand, for example after a large merge, with no tag.
3. The default engine behind `DOCS_SYNC`. A substitute skill needs only the three flags and the two return fields.

What still runs after the tag: nothing is required. The one proof only a tag allows, an install by tag name from GitHub, is not covered by any existing script (section 3) and is not worth a new one, because the tag points at the tree already installed by the staging-head run [I]. The release page's Step 6 says so in two lines. The result block of `/sc:release` stops ending with `next: /sc:post-release vX.Y.Z` (section 9).

The prep for 6.4.0 is not blocked: this design edits no script and keeps every default, so a prep started on today's skill and a `/sc:post-release v6.4.0` run after the tag both still work if the change lands in between [I].

## 8. How the docs changes land

Recommendation: the same prep pull request into `integration`, as a second commit. The anchor forces two commits: the anchor must hold the version bump but not the docs, so the docs cannot share the prep commit (the sync reads `[X.Y.Z]` and checks `--version`, section 2) [I].

| Option | What breaks | Evidence |
|---|---|---|
| A. Same prep pull request, second commit (chosen) | Review has a bigger diff and the monitor (`--monitor 3`) works on both commits. A rebase by the monitor's conflict step can leave the stored anchor sha unreachable; the tag fallback of section 6 covers it. Nothing else breaks | `/sc:release-testing`'s readiness check reads only the three version places, the tag and `[Unreleased]` at the tested commit (`promote.sh:205-246`) [V]; the docs commit touches none of them, and the second `check` proves it (section 4). `_dirty` is only read at the start of a run (`:350-357`), after the commit |
| B. One commit with the prep paths | The anchor cannot exist before the docs, and the stage line is pinned to five paths (`test_release_prep_protocol.py:80-82`) [V] | |
| C. Second pull request into `integration` before the release pull request | (1) After the prep merge, prep prints `--commit <prep merge sha>` (`release_prep.py:682-688`) [V], a commit without the docs; the owner must know to test a later one. (2) Race: the release pull request is opened "once the release-prep PR has merged" (`release-procedure.md:75`), and what merges after it "goes under the next" release (`:104`) [V]; if the docs pull request is still open, or merges after testing starts, it misses the tested commit and ships next release, which is today's bug again. (3) `/sc:release-testing` refuses a commit that is not on `integration` (`not_on_development`, `promote.md:12`) [V], so the docs pull request must merge before the commit is picked, and nothing enforces that order | |
| D. Straight into `staging` after testing started | The record is bound to the tested head: `record.sh check --head` refuses `head_moved` (`run.md:70`) [V]; the fix loop on `staging` is only for Blocking failures and puts its changelog line under `[X.Y.Z]` (`promote.md:45`) [V] | |

The `_dirty` question in one line: it needs no bounded rule for option A, because the nested docs are committed by prep itself before any later `propose`; the only gap is a run that died mid-sync, where the refusal is correct (section 5).

## 9. Install proof ownership and the handoffs

Owner of the install proof: `/sc:release-testing`, through `docs/testing/release/e2e-install.sh`. It already runs rows U1 to U3 and A1 to A4 on `--candidate "$SHA"` of the staging head with no tag (`XC-cross-cutting.md:76-77`, `:104`, `:127`, `:148-191`) [V]. Workstream C does not run a second copy before the tag: prep passes `--install defer` (section 3). The sync still owns the install assets (scripts, config, quickstart) and fixes them; those fixes are in the commit that release testing installs, so the proof of record covers exactly the fixed scripts. An early green run in prep would be at a different commit than the one tested and would be run twice [I]; flip row F2 if the owner wants the early feedback.

`/sc:release-testing` (issue 1267): no edit of the skill, the catalogue or `e2e-install.sh` [I]. What differs is only its input: the candidate now holds the docs commit, so rows U1 to U3 install the synced scripts and the review row R1 sees the docs diff. The G06 step file stays true: the templates folder still lists exactly two templates and the bare `/sc:post-release` still stops for lack of a version (`G06-pr-git-closeout.md:112-119`, `:229-237`) [V]. Add one sentence to issue 1267's out-of-scope line, which today hands "docs and the install run on the tag" to `/sc:post-release` (enrichment 8.3 [V by the context run]): docs now arrive inside the candidate, the install run stays here.

`/sc:release` (issue 1269, no command file yet [V by the context run]): three edits to its design, none to code that exists.

1. Its result block ends `next: none` and one fixed sentence: "docs were synced by release-prep; run `/sc:post-release vX.Y.Z` only to repair". The acceptance line that demands `next: /sc:post-release vX.Y.Z` changes with it.
2. The page and `tests/docs/test_release_procedure.py`: 1269 edits Step 6 and the same test as this change. Land this change's page edit first, so 1269 rewrites the new Step 6 instead of the old one (the earlier packaging design already lands prep before the page: `.dev/designs/20261211-release-packaging/summary.md:58` [V by the context run]).
3. Its `PREP` stop (placeholder text in the notes) is untouched: the notes file stays a prep path.

`/sc:release-prep` (the one handoff that remains): it still prints `/sc:release-testing --commit <sha>` after `check --pr`; the sha is the merge commit of the single pull request that now holds the docs (`release_prep.py:682-688`) [V].

## 10. Test and doc changes, and what is cut

Existing tests that change (all lines read in this run unless marked):

| Test | Change |
|---|---|
| `tests/skills/test_release_prep_protocol.py:64-69` | Stop-code set gains `E-SYNC`. Lines `:56-57`, `:60-61`, `:72-77`, `:80-83`, `:90-95`, `:98-107` stay green if the new text adds no backticked slash command in Waves, no `integration` or `master` word and no new `src/superclaude/` path |
| `tests/commands/test_release_prep_command.py:92-96` | Boundaries must still equal the skill's bullets; edited together. The 70-line cap (`:66-67`) holds at exactly 70 [V enrichment] |
| `tests/skills/test_worker_contract.py:4943-4954` | The prep stage and commit lines are keyed by their full text; the two new git lines (and `git restore`) need entries as "never-worker" (reason as the existing two) [I: I read the two entries, not the loop that consumes them] |
| `tests/skills/test_worker_contract.py:3739-3754` | The post-release entry keyed on the `:89` paragraph changes key or goes when the paragraph moves to the playbook; whether the test scans refs is [U] |
| `tests/skills/test_post_release_base_branch.py` | The paragraph locator (`:56-62`), the string checks (`:81-82`, `:95-97`) and the baseline checks (`:140-148`) must read the moved text in `refs/workstream-playbook.md` and `refs/additive-diff.md`. Kept as they are: the tag-lookup strings and "no pre-tag" (`:123-137`), the warn-line ending (`:106-109`), the no-guide sweep (`:158-176`), the manifest workstream names (`:179-187`) |
| `tests/docs/test_release_procedure.py` | `_REQUIRED_COMMANDS` drops `git switch -c post-release-vX.Y.Z origin/integration` and `/sc:post-release vX.Y.Z` (`:41-42`); the contents and H2 tests (8 anchors, 9 headings, headings start with "Step 6") keep passing with the new Step 6 title |
| `tests/core/test_how_we_work_routing_table.py:608-619` | Case S13 requires the phrases "tagged commit", "supplied output" and others in the routing text; `HOW-WE-WORK.md:237`, `:238`, `:305-306`, `:356` change in the same edit and the plugin copy follows byte for byte |
| `tests/unit/test_cli_install.py:217-222` | No change: no file is added to the skill folder |
| Eval `post_release_command_contract.yaml` PRC1 to PRC5 | No change: the command still activates the skill, the RUN and RESULT skeletons stay in the skill |

The one new test, fails on today's text: `tests/skills/test_release_prep_nests_post_release.py::test_prep_nests_the_sync_by_parameter_and_the_sync_needs_no_tag`. It asserts, in this order: (1) the post-release skill is at most 127 lines and its command at most 100 (today 350, so it fails); (2) the command's options table names `--anchor`, `--protect` and `--install`; (3) the prep skill's parameter table has a row `DOCS_SYNC` whose default is `/sc:post-release`, that string occurs on no other line of the prep skill, and the prep skill holds none of the words `workstream`, `manifest`, `audit.log`, `coverage`, `baseline`; (4) in the prep Waves, `DOCS_SYNC` appears after the commit line and before Wave 3. Prose pins in the existing style (`test_release_prep_protocol.py` is the model) [I].

Docs changed: the release page (section 5), `HOW-WE-WORK.md` rows named above, the post-release command and skill and its three refs and the report template (section 6), the prep skill and command (section 5). Run `make sync-dev` then `make verify-sync` after editing `src/superclaude/` [V: Makefile targets named in the repo guide the session loaded].

What is cut:

- 232 lines of the post-release skill (350 to about 118): duplicated Wave 2, 3 and 4 text, the execution overview, the ref table, prose moved to refs.
- The branch cut and the false-finding workaround in Step 6, the wrong "line 74" citation, the stale "human-run test guides" claim.
- Not built: no ninth check leg, no change to `_dirty`, no change to `release_prep.py`, no new prep flag, no new ref or template file, no second pull request, no duplicate install script, no change to `e2e-install.sh`, no change to `/sc:pr-submit`, no change to the `/sc:release-testing` skill.

## 11. Existing skills and scripts reused, by role

| Role | Reused | Where |
|---|---|---|
| Version bump, changelog cut, notes, retire data | `/sc:release-prep` skill and page items | `sc-release-prep-protocol/SKILL.md:23` |
| State, refusals, guard of the five paths | `scripts/release_prep.py` `propose` and `check` (second run of `check` as guard) | `:410`, `:635-693` |
| Docs sync (A and B) and install assets (C) | `/sc:post-release` skill, behind the `DOCS_SYNC` parameter | `sc-post-release-protocol/` |
| Anchor resolution | The `git rev-parse --verify --quiet "<ref>^{commit}"` form already used by the install script | `e2e-install.sh:70` |
| Default branch lookup | The skill's own live `git ls-remote --symref origin HEAD` | `SKILL.md:89` |
| Baseline and delta | `refs/additive-diff.md`, now reading anchors | `additive-diff.md:9-16` |
| Open the pull request and handle reviews | `/sc:pr-submit --monitor 3` | `SKILL.md:27` |
| Install and upgrade proof of record | `docs/testing/release/e2e-install.sh`, run by `/sc:release-testing` rows U1 to U3, A1 to A4 | `XC-cross-cutting.md:76-191` |
| Readiness gate before testing | `promote.sh check_version_files` | `promote.sh:205-246` |
| Merge, tag, merge-back | The release page now; `/sc:release` when built | `release-procedure.md:141-184` |

## 12. Assumed answers the owner may flip, and risks

| # | Question | My answer | What flipping it changes |
|---|---|---|---|
| F1 | Which anchor? | The prep commit (section 2) | The merge commit candidate means the sync runs after the prep merge and docs need a second pull request (option C of section 8) |
| F2 | Does nested C run the install? | No, `--install defer`; release testing proves it | `run`: prep runs a second install on the anchor through the skill's own C; early feedback, a duplicate run, and a changed script still cannot be re-run before it is committed (`e2e-install.sh:70`) |
| F3 | Where do the docs land? | Same prep pull request, second commit | Second pull request: option C of section 8, with its race and its wrong printed commit |
| F4 | Does `_dirty` get a bounded rule? | No | Yes: the script must learn the sync's paths; `test_propose.py:181-199` and `test_script_rules.py` change; a died run could resume without a manual commit |
| F5 | `/sc:release` result `next` | `none` plus the repair sentence | Keep `next: /sc:post-release vX.Y.Z`: no change to 1269, one no-op additive run after each tag |
| F6 | Stays standalone? | Yes, as repair and as the engine | Remove the command: lose the repair path for 6.4.0; routing case S13 and the install test (`test_cli_install.py:739-809` [V enrichment]) change |
| F7 | Where is the parameter declared? | Prep skill table; callee declares its three flags in its command | A shared core doc: one more file loaded by both skills |
| F8 | Baseline rule | Version number, then tag, then anchor | Keep tag-only: someone must write the tag into the manifest after the tag, a post-tag commit again |
| F9 | A `partial` sync | Proceeds (gaps are honest outcomes); only `failed` stops (`E-SYNC`) | Stop on `partial` too: the owner cannot ship with any open gap |

Risks, with evidence:

- R1. Reverses a one-day-old decision: #1270 removed the untagged route (`a41d1c2ed`, 2026-12-14) and added a test against it [V]. Mitigation: the new route is explicit, typed and has no fuzzy match; the old test strings stay. The owner's reason for #1270 is not in the repo [U].
- R2. A long prep run: the sync fans out scanners and writers (`SKILL.md:142-171`) [V]; a person's session can die between the sync and the docs commit, and the next `propose` refuses `dirty` (`release_prep.py:353-356`) [V]. The cost is a manual commit or discard.
- R3. Drift: the tested commit can be newer than the anchor if `integration` moves; a rebase can orphan the stored anchor sha [I]. Covered by the diff of the next release and the tag fallback.
- R4. Text-pin coupling: about eight existing tests pin the lines this design moves (section 10), and the `test_worker_contract.py` consumers are only partly read [U].
- R5. The 127-line plan is an estimate by block (section 6); no test enforces it today, the new one will [V].
- R6. `git add --all` in the docs commit stages anything the sync wrote that is tracked and not ignored, such as a generated mirror; the page's G5 row (`make verify-sync`, `release-procedure.md:129`) catches a mirror that disagrees [V], but only after the pull request exists [I].
- R7. The nesting convention is new in this repo; the memory note that motivates it is written for another project's components (enrichment 6.1), so whether it binds IronClaude is [U]; the issue binds it by its own words.

