---
merged: true
adversarial_status: partial
convergence_score: 1.0
unaddressed_invariants: "INV-004, INV-015, INV-016 (HIGH; fixes merged but not debated; the owner confirms them)"
base: variant 2 (sonnet:analyzer), variant-2-sonnet-analyzer.md
sources: variant 1 (opus:architect), variant 3 (haiku:backend), the Round 2.5 invariant probe (invariant-probe.md), the owner's size correction (14 Dec 2026, 5:50 PM Central)
refactor_plan: adversarial/refactor-plan.md (20 changes)
persona: analyzer
focus: root-cause analysis and evidence-based reasoning for architecture
topic: release-prep nests post-release, no tag needed (issue 1374)
repo_head: 7543a9b52 (= origin/integration)
claim_tags: "[V] verified by reading the line in this run; [I] inferred from verified lines; [U] unverified"
created: 2026-12-14
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (sonnet:analyzer) -->
<!-- Merge date: 2026-12-14T18:20:44-06:00 -->

# Release-prep nests the docs sync, the sync stops needing a tag (merged design)

<!-- Source: Base (original) -->
Reading guide. Every claim carries a tag: [V] I read the cited line in this run, [I] it follows from lines I read, [U] I could not verify it. Paths are relative to the repo root. In skill text the branch roles stay role words (the prep skill test bans the real names, `tests/skills/test_release_prep_protocol.py:98-101`); in this document I use the real names: `integration` (development), `staging`, `master` (release).

## 1. Summary, root cause, thesis

<!-- Source: Base (original, modified) - summary lines 2 to 5 rewritten to follow the merged decisions, Change #20 (summary item 5 line plan removed per Change #1) -->
Summary (5 lines):

1. The tagged release is stale because the docs sync uses the tag as its only anchor, so it can only start after the tag, which is after the tested commit is frozen.
2. The new anchor is the prep commit (`chore(release): prepare X.Y.Z`), found by its subject and passed as `--anchor <40-hex sha>`; a bare `/sc:post-release vX.Y.Z` still needs the tag.
3. `/sc:release-prep` nests the sync through one parameter (`DOCS_SYNC`, default `/sc:post-release`) and opens the pull request through another (`PR_OPEN`, default `/sc:pr-submit --monitor 3`); the sync is guarded by `--protect` and a byte diff of the five prep paths, and the docs land as a second commit of the same prep pull request into `integration`.
4. `scripts/release_prep.py` does not change (eight legs, `_dirty` unchanged); workstream C keeps its own install smoke; `/sc:release-testing` keeps the install proof of record and gains one rule for its fix pull requests.
5. The docs are current at the prep anchor; later merges are named as not covered by the docs sync and are documented by the next release's diff from `anchor_commit`.

<!-- Source: Base (original) -->
### Root cause, with evidence

Symptom [V]: the docs sync for 6.0.0 is commit `bc3d796aa` ("docs: post-release sync and install runs for 6.0.0", #649), made 12:31 PM Central on 2026-11-18. Tag `v6.0.0` points at `3f3b34a26`, made 10:30 AM Central the same day. `git merge-base --is-ancestor v6.0.0 bc3d796aa` answers no, and `git tag --contains bc3d796aa` lists `v6.1.0` and two archive tags but not `v6.0.0`. So the docs of 6.0.0 shipped inside 6.1.0.

Three ordering constraints produce that, all in text I read:

| # | Constraint | Where | Kind |
|---|---|---|---|
| C1 | The skill refuses to start without a tag: STOP when no tag is found, and a second STOP when the tag is not local after the fetch | `src/superclaude/skills/sc-post-release-protocol/SKILL.md:71`, `:91` [V] | hard stop |
| C2 | The release page puts the run after the tag and after the merge-back, on a branch cut from `integration` after Step 5 | `docs/developer-guide/release-procedure.md:188-193`, `:201` [V]; the command says the same at `src/superclaude/commands/post-release.md:15` [V] | process order |
| C3 | The tested commit is frozen: `/sc:release-testing` promotes one exact commit that must already be on `integration` (`refs/promote.md:12`, `:14`), and `/sc:release` accepts only the head it tested (`refs/run.md:64-70`, refusal `head_moved`) [V]. Page line 42 says the release pull request "carries nothing new" and line 104 says what merges later "goes under the next `## [Unreleased]`" [V] | structural | the real cost of C1 and C2 |

C1 exists because the skill anchors its whole scan to the tag: `SKILL.md:57` ("derive the surface from the version's tagged commit, not whatever happens to be in the working tree"), `:69-71` (lookup), `:89` (anchor, ancestry, fetch) [V]. C2 follows from C1 (the page cannot ask for a run the skill refuses). C3 is why a late docs pull request cannot be rescued: once testing starts, a docs commit on `integration` is not in the shipped commit.

<!-- Source: Base (original) -->
### Alternative explanations tested against the code

| Hypothesis | Test | Result |
|---|---|---|
| H1: the docs need code that only the tag has | Step 3 requires the merge commit's tree to equal the reviewed head's tree (`release-procedure.md:121`: "the two trees are equal") and Step 2 says the release pull request adds nothing (`:42`) [V]. So the tagged tree equals the tree one can read on `integration` before the tag. | Rejected. The tag carries no code the prep head lacks [I]. |
| H2: the docs must quote tag-only facts (release URL, install from the tag) | The sync reads the tag for three jobs only: a commit to read (`SKILL.md:89`), a diff end (`additive-diff.md:13`, `:14`, `:42`) and a build target (`workstream-playbook.md:93-95`) [V]. All three accept a commit. `e2e-install.sh` already resolves a commit or a tag with `git rev-parse --verify --quiet "$1^{commit}"` (`e2e-install.sh:70`) and installs from a `git archive` when origin lists no ref (`:252-260`) [V]. | Mostly rejected. What is left is the published GitHub release and the GitHub-side tag fetch, which no doc needs as an input (section 3) [I]. |
| H3: release testing, not post-release, blocks an earlier run | `refs/run.md:74-75` says release prep runs on `integration` BEFORE testing so that "the tested commit is the shipped commit" [V]. Prep ends before the freeze (C3). | Rejected as the cause, accepted as a limit: it rules out any option that lands docs after testing starts (section 8). |
| H4: the order is just habit, written in many places | The order is encoded in `SKILL.md:41`, `:53`, `:71`; `post-release.md:15`; `release-procedure.md:188`, `:201`; `HOW-WE-WORK.md:237`, `:305-306`, `:356` and routing case S13 (`tests/core/test_how_we_work_routing_table.py:608-619`) [V]. | True but a symptom: they all repeat C1. Fixing C1 and moving the call point fixes the source; the others are text edits (section 10). |

Verdict [I]: the root cause is one design choice, "the tag is the anchor" (`SKILL.md:57`, `:89`), which forces "run after the tag" (C1, C2), which puts the docs outside the tested commit (C3). The tag adds no information (H1) and every use of it accepts a commit (H2).

<!-- Source: Base (original, modified) - one [V] sentence appended with the manifest evidence from the orchestrator's verification log, Change #19 -->
A deliberate step I am reversing: commit `a41d1c2ed` (2026-12-14, #1270) removed the older "pre-tag run, confirm and continue" route from the skill and added a test that the text holds neither "pre-tag" nor "whose name contains it" (`tests/skills/test_post_release_base_branch.py:123-137`) [V]. The old route was an unprompted fallback with fuzzy tag matching; the route below is an explicit input (`--anchor`), with no prompt and no fuzzy match. The commit message does not say why it was removed [V]; I read the test name ("untagged route is gone") as a cleanup of fuzzy matching, not a ban on untagged runs [I]. Six days before #1270, the owner accepted an untagged run: the manifest of the one earlier untagged run records it as a pre-tag run confirmed by the owner on 8 December 2026 (`docs/testing/master-51f0c9a1/post-release-manifest.json:6`, field `tag_note`) [V], and issue 1374 now asks for untagged runs again.

<!-- Source: Base (original, modified) - thesis narrowed to "current at the prep anchor" plus the release-testing fix rule, Change #20 and Change #14 -->
### Thesis

Move the docs sync from after the tag to inside the prep pull request by swapping its anchor from a tag to the prep commit, so that the shipped docs are current at the prep anchor plus every release-testing fix that follows the fix rule of section 9, and change nothing else that does not have to change.

## 2. Anchor: what replaces the tag

<!-- Source: Base (original) -->
Name: the prep commit, meaning the commit `chore(release): prepare X.Y.Z` that prep's Wave 2 creates (`sc-release-prep-protocol/SKILL.md:26`) [V]. It is the `HEAD` of the prep branch at that moment.

<!-- Source: Invariant probe INV-001 - merged per Change #4 (not debated); base explanation of the `--anchor` value kept -->
How it is resolved: `<anchor>` is the newest first-parent commit whose subject is exactly `chore(release): prepare X.Y.Z`, resolved to its 40-hex sha with `git rev-parse --verify --quiet "<sha>^{commit}"`; in a first run it is `HEAD`, right after the prep commit. Prep passes the 40-hex answer as `--anchor <sha>`. The subject names the anchor, not `HEAD`, because a run that ends with no pull request goes back to Wave 2 (prep `SKILL.md:45`) [V], and by then `HEAD` can be the docs commit or a pr-submit fix commit [I]. The sync re-resolves the value with the same command and stops if it is not a commit. The form is the one `e2e-install.sh:70` already uses for "a commit or a tag" [V], so a tag name and a sha are both valid values of `--anchor`.

<!-- Source: Base (original) -->
Why this commit and not the two others in the seed:

| Candidate | Verdict | Evidence |
|---|---|---|
| Prep branch head after the prep commit | Chosen | It holds the version bump, the changelog cut and the notes (needed: C's check of `--version`, A's read of `[X.Y.Z]` in `CHANGELOG.md`, `workstream-playbook.md:25`, `additive-diff.md:14` [V]). It contains the `integration` tip it was cut from: `propose` refuses `not_from_development` otherwise (`release_prep.py:358-363`) [V]. |
| `integration` tip after the version bump | Rejected | The bump is not on `integration` until the prep pull request merges (page `:42`, `:75`) [V], and the tip moves with every merge, so it is not a stable name for what was scanned [I]. |
| Merge commit candidate | Rejected | The merge commit does not exist before the merge, and the sync must run before the pull request opens (section 4) [I]. |

<!-- Source: Base (original, modified) - version check on the anchor route turned from WARN into STOP, Change #5 (Variant 1, Section 2 item 3); one sentence appended on running the lineage check on every anchor run, Change #11 (C-002 merge) -->
Lineage check without a tag (replaces the first warning of `SKILL.md:72` and the ancestry paragraph at `:89`): for a commit anchor the sync asks the opposite question, "does the anchor contain the default branch tip": `git merge-base --is-ancestor refs/remotes/origin/<default-branch> <anchor>`, with the default branch resolved live as today (`git ls-remote --symref origin HEAD`, `SKILL.md:89`) [V]. A "no" is a release-integrity finding ("the anchor is behind `<default-branch>`; docs may miss merged code"), a failed fetch means "unverified", as in `:89`. This lineage check stays a WARN. The second warning (tree version disagrees) becomes a stop on the `--anchor` route: the version read with `git show <anchor>:pyproject.toml` must equal `<version>`, else STOP ("the anchor holds version A, not `<version>`"); with no tag, the version bump is the only thing that ties the commit to the version. The tagged route keeps today's WARN and its line ending "then continue, anchored to the tag" (`test_post_release_base_branch.py:107-109`) [V for today's wording at `:72`, `:300` and the test; the commit-anchor form is new design]. The one lineage check runs on every `--anchor` run, nested or standalone, with no nested-only skip: in a normal nested run it passes, because the prep branch contains the development tip (`release_prep.py:358-363`) [V], and it warns when `integration` moved after prep cut its branch [I].

<!-- Source: Base (original, modified) - manifest and report rows replaced with Variant 1 field names, the `Needs the tag:` line and the `anchor_commit:` RUN field, Change #11 (Variant 1, Sections 2 and 6) -->
How the manifest and the report name an untagged run:

| Place | Today | New |
|---|---|---|
| Manifest `version` | `"v6.0.0"` style (`templates/post-release-manifest.json:5`) | `"vX.Y.Z"`, unchanged. Prep knows the version, so there is no need for the branch-plus-sha name the one earlier untagged run had (`docs/testing/master-51f0c9a1/`, manifest `"tag": null`, `"version": "master-51f0c9a1"`) [V] |
| Manifest `tag` | the tag | `null` while untagged; the template and one real manifest already allow `null` [V] |
| Manifest new fields | none | `anchor_commit` (40-hex), `anchor_kind` (`commit` or `tag`), `previous_anchor_commit`. The names `anchor_commit` and `"tag": null` reuse the one earlier untagged manifest (`docs/testing/master-51f0c9a1/post-release-manifest.json:5,7`) [V]. `schema_version` stays 1 because the fields only add and an old manifest without them is read as "anchor = its tag" [I] |
| Report line 9 | `Version / tag: <version> (<tag>)` | `Version / anchor: <version> at <anchor_commit> (<tag>, or "untagged")` |
| Report new line | none | `Needs the tag: <what this run could not prove, or none>`, so an untagged run names what only the tag can prove (REQ-1374002, `.dev/issues/1374/issue-summary.md:70`) |
| RUN header | `previous_tag` field (`SKILL.md:248`) | keep `previous_tag`, add `anchor_commit:` |
| Output folder | `docs/testing/<version>/` | unchanged (`post-release.md:36`) |

<!-- Source: Base (original, modified) - next-release diff named by the new field names `anchor_commit` and `previous_anchor_commit`, Change #10 -->
What the anchor does not promise: the commit that is tested, `X`, is the merge commit of the prep pull request and can be newer than the anchor if `integration` moved before the merge [I]. The manifest keeps the anchor as `anchor_commit`, so the next release's diff, from this release's `anchor_commit` (recorded there as `previous_anchor_commit`) to its own anchor, still covers every commit between the two; nothing is lost, it is documented one release later (risk R3).

## 3. What each workstream can and cannot prove before a tag

<!-- Source: Base (original, modified) - workstream C "can prove" cell names C's own throwaway smoke, Change #6 (Variant 1, Sections 3 and 9) -->
| | A user docs | B technical docs | C install and deploy scripts |
|---|---|---|---|
| Can prove on the prep commit | Every claim about a flag, command or default against the code at the anchor, and each corrected example against the anchor's `--help` (`workstream-playbook.md:50`) [V] | Every architectural claim marked `[CODE-VERIFIED]`, `[CODE-CONTRADICTED]` or `[UNVERIFIED]` against the anchor's source (`:60`) [V] | That the install assets match the code (read), and that C's own edits still install: the package class installs the working tree in a fresh throwaway environment and checks that `--version` reports the version (post-release `SKILL.md:131`; `workstream-playbook.md:95`) [V]. The anchor itself is installable by release testing's runner: `e2e-install.sh` takes any commit and, when origin lists no ref at it, installs from a `git archive` of it (`e2e-install.sh:7-9`, `:252-260`) [V] |
| Cannot prove | Anything about the published GitHub release or the tag page | Same | An install by tag name from GitHub. Note that even with `--candidate vX.Y.Z` the script installs `git+<url>@<commit>` (`e2e-install.sh:266`) [V], so no existing proof covers the tag name; the tag points at the same tree as the reviewed head (`release-procedure.md:121`) [V], so the gap is GitHub-side only [I] |
| Left for after the tag | Nothing required | Nothing required | Nothing required (optional repair run, section 7) |

<!-- Source: Base (original, modified) - the install-deferral option and its extra result value removed; C keeps its own smoke, Change #6 (Variant 1, Sections 3 and 9) -->
The real end-to-end run: a changed install script cannot be re-run by `e2e-install.sh` before it is committed, because the script only accepts commits (`resolve()`, `:70`) [V]. The sync does not commit (`SKILL.md:336`) [V]. So the honest pre-tag position is: the sync reads, fixes and documents the install assets; the install of record runs afterwards on the commit that holds the fixes, which is the staging head tested by `/sc:release-testing` rows U1 to U3 (`XC-cross-cutting.md:76-77`, `:127`) [V]. Before that, workstream C keeps the smoke it already has: a fresh throwaway install of the working tree, then `--version`, `--help` and one smoke command (post-release `SKILL.md:131`; `workstream-playbook.md:95`) [V]. That smoke covers C's own uncommitted edits, so the rule "a change you didn't re-run to green is not done" (`workstream-playbook.md:102`) and the honesty rule of `workstream-playbook.md:106` ("never write validated without a real green transcript") both hold [V], and `c_e2e_result` keeps its four values `green`, `red`, `carried-forward`, `not-applicable` (`SKILL.md:291`) [V]: no new value and no new flag.

<!-- Source: Base (original, modified) - install-anchor row no longer names a deferral flag, Change #6 -->
### Statements of the current skill that break without a tag

| Lines | Statement | What happens with a commit anchor |
|---|---|---|
| `SKILL.md:71` | STOP when `<version>` resolves to no tag | Hard stop. Kept for the case "no `--anchor` and no tag"; the required strings stay (`test_post_release_base_branch.py:123-137`) |
| `SKILL.md:91` | "The tag must be local after the fetch", else STOP | Hard stop. Applies to the tagged route only |
| `SKILL.md:72`, `:89`, `:300` | WARN when the tag is not an ancestor of the mainline | Gives a false finding for a prep commit (it is on no mainline yet); replaced by the "contains the default branch tip" check (section 2) |
| `SKILL.md:74`, `:95`, `:98-99` | Baseline = highest manifest that names a `tag`; manifests with no tag are skipped | An untagged manifest would be skipped, so release X+1 would diff against X-1 and redo X's work. Rewritten in section 6 |
| `additive-diff.md:13`, `:14`, `:42`, `:53` | `<prev_tag>..<this_tag>`, `git show <tag>:CHANGELOG.md`, `previous_tag` | Read `<prev_ref>..<anchor>` and `git show <anchor>:CHANGELOG.md` |
| `workstream-playbook.md:93-95` | "Build the release artifact for the tag" | Build the anchor; C's package-class smoke installs the working tree |
| `SKILL.md:3`, `:5`, `:41`, `:53`, `:57`, `:315`, `:328`; `post-release.md:3`, `:15`, `:35`, `:44` | Prose that says "after the tag", "tagged commit", "existing release tag" | Text edits |
| `SKILL.md:218`, `:248`; `templates/post-release-manifest.json:6-8`; `templates/post-release-report.md:9-10` | Fields `tag`, `previous_tag`, "last post-released tag" | Add anchor fields; `tag` may be `null` |
| `SKILL.md:70`, `:75`, `:131`, `:187` | No version STOP, artifact lookup, `pipx install .`, run to green | Do not break (no tag word) [V] |

## 4. How prep nests the sync

<!-- Source: Base (original, modified) - "kept to two rows" now three rows after the `PR_OPEN` row, Change #2 -->
Nesting rule (from the issue): another skill is named only through a parameter with a default value, and the caller never describes the callee's insides. No IronClaude skill does this today (no `{{...SKILL}}` token and no `--*-skill` flag found; enrichment section 6.2 [V by the context run]); `/sc:brainstorm --handoff none|design` is the nearest. So this is a small new convention, kept to one table of three rows.

<!-- Source: Base (original, modified) - `DOCS_SYNC_ARGS` takes `--output` and drops the install-deferral flag, the skip value is removed, Change #3 and Change #6; `PR_OPEN` row from Variant 1, Section 4, merged per Change #2 -->
Parameters, declared in the prep skill in a new section "Shared skill parameters" placed after "Repository and GitHub call rules" and outside `## Waves`:

| Name | Default | Meaning |
|---|---|---|
| `DOCS_SYNC` | `/sc:post-release` | The command Wave 2 runs through the Skill tool for the docs and install sync |
| `DOCS_SYNC_ARGS` | `v<X.Y.Z> --anchor <anchor> --output docs/testing/vX.Y.Z/ --protect <the five paths>` | The call shape. `<anchor>` is the sha of section 2 |
| `PR_OPEN` | `/sc:pr-submit --monitor 3` | The command Wave 3 runs to open the prep pull request (today's fixed name at prep `SKILL.md:16`, `:27`) [V] |

<!-- Source: Base (original, modified) - callee half rewritten: `--output` passed, no install-deferral flag, direct write with no task package, `--protect` paths read-only, Change #3 (Variant 1, Section 4; debate A-001; invariant probe INV-011, not debated) -->
The callee declares its half of the interface in the options table of its own command file: `--anchor <ref>` (default: the tag named by `<version>`) and `--protect <path>...` (default: none; files the caller owns, which the sync treats as read-only, recording a needed change there as a gap instead). `--output <dir>` is not new: the command already takes it (`post-release.md:33-36`), and passing it closes the fallback to `.dev/releases/current/<version>/` (post-release `SKILL.md:219`) and the question about the output directory (`:221`) [V], which a prep run may not ask (prep `SKILL.md:60`) [V]. The rest of the callee's half is written in the post-release text, not in prep, so prep still describes no internals: on the `--anchor` route the sync writes directly (scan, consolidate, write, post-release `SKILL.md:159`) [V] and creates no task package under `.dev/tasks/`, because a task package made by the sync's writers would make pr-submit's plan gate refuse the prep pull request (pr-submit `SKILL.md:307`; invariant probe INV-011) [I]. The shared names are the three flags; the defaults of the callee are what a standalone run gets, so a standalone run is unchanged [I].

<!-- Source: Variant 1, Section 4 and Section 10 (`PR_OPEN`, assertion becomes `set()`) - merged per Change #2; replaces the base paragraph "Why this keeps the Waves test green" -->
What this does to the Waves test: `tests/skills/test_release_prep_protocol.py:90-95` asserts that the only backticked slash command in `## Waves` is `/sc:pr-submit` [V]. The Waves now name parameters only (`DOCS_SYNC`, `PR_OPEN`); the defaults live in the parameter section, outside Waves [I]. So the first assertion of that test (line 91) becomes `set()`; the second assertion stays.

<!-- Source: Base (original, modified) - Wave 2 call-point lines: rerun skip line inserted first (Variant 3, Section 8, with invariant probe INV-001 and INV-003, Change #9); anchor found by subject (invariant probe INV-001, Change #4); standing authorization and no `none` value (Change #3); five-path byte diff that stops (Variants 1 and 3 Round 2, invariant probe INV-004, Change #7); status-difference stage line and commit subject "of" (Change #8, a caller-side rule not debated in this form) -->
Call point (new lines inside Wave 2 of the prep skill, after the existing commit line `SKILL.md:26`, before Wave 3):

```text
   - Unless a commit with the subject `docs(release): sync the docs of X.Y.Z` already sits on the first-parent chain after the prep commit, run the lines below; otherwise skip them and go to Wave 3.
   - Set `<anchor>` to the newest first-parent commit whose subject is exactly `chore(release): prepare X.Y.Z`, resolved with `git rev-parse --verify --quiet "<sha>^{commit}"`, and record the output of `git status --porcelain --untracked-files=all`. Run `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool; this prep run is the sync's standing authorization, and the sync asks nothing. A `status` of `failed` is STOP `E-SYNC`.
   - Run `git diff --quiet HEAD -- <the five paths>`. On any difference STOP `E-SYNC` and leave the tree as it is.
   - Only after the diff passes, stage with `git add -- <paths>`, where `<paths>` is every path that `git status --porcelain --untracked-files=all` lists now and did not list before the sync
   - and commit with `git commit -m "docs(release): sync the docs of X.Y.Z"`
```

<!-- Source: Invariant probe INV-002 and INV-017 - merged per Change #15 (not debated) -->
After the docs commit, two read-only lines that change no script: Wave 3's line says the owner merges only after pr-submit's CI wait ends green, because prep runs no test after the sync and `integration`'s ruleset requires no check (`release-procedure.md:184`) [V], so a red prep pull request could otherwise merge (invariant probe INV-017). Wave 4, after `check --pr`, lists `git diff --name-only <anchor> <merge sha>` outside the five paths and `docs/testing/vX.Y.Z/`, and names any hit, in the sentences above the last line, as "not covered by the docs sync": at `--monitor 3` pr-submit may merge the base tip into the prep pull request head (`refs/conflict-mechanical.md:10`; pr-submit `SKILL.md:362`), so the merged tree can hold code the sync never scanned (invariant probe INV-002) [I].

<!-- Source: Base (original, modified) - the base paragraph that made a repeat run of the check the guard is replaced by the byte diff with `--protect` kept as prevention, Change #7 (Variant 1 Round 2 item 4, Variant 3 Round 2, Variant 2 Round 2 item 5; invariant probe INV-004, not debated) -->
Why a byte diff is the guard and no new leg is needed: without `--pr`, every leg reads the working tree (`release_prep.py:647`, `ctx["get"] = _read`) [V], and the legs cover the three version places, `[Unreleased]`, the version section, kept entries, `SOURCE_TAGS` and the notes file (`:586-595`) [V]. But the legs test shape, not bytes: `notes` only looks for template tokens and the changelog legs check structure (`release_prep.py:575-583`), so a sync that rewords the release notes or the `[X.Y.Z]` entries passes every leg [I]. So after the sync prep compares bytes with `git diff --quiet HEAD -- <the five paths>` and on any difference STOPs `E-SYNC` with the tree left as it is. It never runs `git restore`: C's surface includes `pyproject.toml` (post-release `SKILL.md:119`) [V], so a restore could throw away a real C edit that the sync's report still lists as updated. `--protect` is the prevention and the byte diff is the detector: without `--protect`, a normal A edit of `CHANGELOG.md` (`refs/workstream-playbook.md:33`) or C edit of `pyproject.toml` (`:35`) would trip the guard on every run (invariant probe INV-004). Prep does not run `check` a second time: it commits exactly the files that passed the first run (prep `SKILL.md:24-26`) [V], so a second run would add nothing the byte diff does not already prove. A pass of `check --pr <n>` after the merge (Wave 4, unchanged) runs the same legs on the merge commit (`:648-658`) [V].

<!-- Source: Base (original, modified) - appended: a missing result counts as failed, and the nested agent tools are proved once in a dry run, Change #16 (debate A-002 and A-003; invariant probe INV-005 and INV-006, not debated) -->
What prep reads back from the callee: only the two fields of the callee's published return contract, `status` and `report_path` (`SKILL.md:283-289` of the post-release skill) [V]. What prep never says: the names of the workstreams, the waves, the manifest, the audit log, the tag lookup, the baseline, the install classes. The new test (section 10) greps the prep skill for those words. A missing RESULT block or `status` counts as `failed`, which is STOP `E-SYNC` with the first `next:` sentence of section 5: an older installed copy of the sync ignores `--anchor` (flags pass through, post-release `SKILL.md:35`) and STOPs at the tag lookup (`:71`) before it opens `audit.log` (`:79`), so it writes nothing [V]. How a nested skill's tools combine at run time is not verified: prep's `allowed-tools` has no `Task` (prep `SKILL.md:4`, pinned at `test_release_prep_protocol.py:41`) [V for `SKILL.md:4`] [U for the runtime effect]. So the implementation's first step proves the nested chain once in a dry run; if agents cannot be spawned, the sync's direct pass (post-release `SKILL.md:304`) is acceptable only when prep prints the reduced-rigor note from the report.

## 5. What is removed or changed in release-prep

<!-- Source: Base (original, modified) - line counts, cap and planned size removed, Change #1 (owner correction 2026-12-14); rows added for prep `SKILL.md:14` (invariant probe INV-012, Change #12), `:16` and Wave 3 `:27` (Variant 1, Section 5, Change #2), Wave 3 and Wave 4 coverage lines (invariant probe INV-002 and INV-017, Change #15) and the return contract (Change #9) -->
Prep skill (`SKILL.md`); its cap assertion at `test_release_prep_protocol.py:56-57` is removed (section 10):

| Edit | Note |
|---|---|
| Intro `:7-9`: "edits five files, commits them" becomes "edits five files, has the docs synced, commits both" | in place |
| `:14` keep; add "the docs sync comes from `DOCS_SYNC`, not from the page" | prep runs the page's items by title (`SKILL.md:14`) [V], so a page item that ran the sync would run it twice and name a fixed command (invariant probe INV-012) |
| `:15` keep; add "the docs commit that follows holds only what `DOCS_SYNC` wrote" | the five-path stage line test reads the first `git add` line only (`:80-82`) [V] |
| `:16`: `/sc:pr-submit --monitor 3` becomes `PR_OPEN` | the no-frozen-head rule stays |
| New section "Shared skill parameters" (table of section 4) | |
| Wave 2: the call-point lines of section 4 | |
| Wave 3 `:27`: `/sc:pr-submit --monitor 3` becomes `PR_OPEN`; add "the owner merges only after pr-submit's CI wait ends green" | section 4 |
| Wave 4 `:28`: after `check --pr`, list `git diff --name-only <anchor> <merge sha>` outside the five paths and `docs/testing/vX.Y.Z/`, and name any hit as "not covered by the docs sync" | read-only, section 4 |
| Error table: row `E-SYNC` | the test pins the code set (`:64-69`); add `E-SYNC` to it |
| Will Do: "Run `DOCS_SYNC` once, after the prep commit and before the pull request" | |
| Will Not Do `:58`: drop "or post-release" ("any release testing or release command") | the nested call goes through the parameter, not by name |
| Will Not Do `:61`: "Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and never touches the five" | |
| Return contract `:32`: names `E-SYNC` next to the Wave 0 stops and `E-CHECK` | each `E-SYNC` stop carries its own `next:` sentence (below) |
| Prep skill folder | still one file (`:60-61`) |

<!-- Source: Base (original, modified) - line counts and the cap removed, Change #1; the `none` skip value removed, Change #3 (wording from Variant 2's Round 2 item 7) -->
Prep command (`release-prep.md`): the Boundaries bullets must equal the skill's bullet for bullet (`:92-96`), so the Will Do line is added and the two Will Not lines change in place; its cap assertion at `test_release_prep_command.py:66-67` is removed (section 10). The Related Commands row `/sc:release`, `/sc:post-release` ("Merge to the release branch and tag; follow the tag", `:68`) is reworded in place: "Merge and tag; `/sc:post-release` only repairs a release that skipped the sync". No new flag: `argument-hint` stays `[X.Y.Z] [--pr <n>]`. There is no way to skip the sync: a parameter swaps the skill, it does not switch the step off.

<!-- Source: Base (original, modified) - leg table: the shape legs are no longer described as a post-sync guard, Change #7 -->
`scripts/release_prep.py`: zero lines changed [I]. Reasons, leg by leg:

| Leg (`:586-595`) | Stays? | Why |
|---|---|---|
| `version_format`, `tag_absent`, `source_tags` | yes | They read tags and version text; a docs sync has no input to them. `tag_absent` is the proof the tag does not exist yet, which is the exact situation the sync now runs in |
| `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `notes` | yes | They are the check before the prep commit and, through `check --pr`, on the merge commit. They test shape, not bytes, so after the sync the byte diff of section 4 guards their files |
| ninth leg "docs present" | not added | `tests/release_prep/test_check.py:90-91` pins exactly eight legs; the docs are not a release gate, release testing is |

<!-- Source: Base (original, modified) - flip ID renumbered (F5); rerun meaning, the two `next:` sentences and the return-contract clause appended from Variant 3, Section 8 and invariant probe INV-003 and INV-007, merged per Change #9 -->
`_dirty` (`:306-318`) stays strict [V]. It is only read by `propose` at the start of a run (`_tree_step`, `:350-357`) [V]. In a normal run the docs are committed before any later `propose`, so the tree is clean. In a run that died between the sync and the docs commit, the refusal `dirty` names the first docs path and says "commit or stash them, then rerun" (`:353-356`) [V]; that is the right answer, because a half-written sync is not something to resume silently. I considered widening the allowed set to the sync's output; it needs the script to know paths that the sync discovers at run time, and it changes `tests/release_prep/test_propose.py:181-199` [V enrichment]. Rejected as not minimal (flip row F5). The rerun rule of section 4 skips the sync only when the docs commit already exists, and prep makes that commit only after a result that is not `failed` and a passed byte diff, so the commit stands for a completed sync of that anchor [I]. Each `E-SYNC` stop carries its own `next:` sentence. For a failed or missing result: "install the current SuperClaude if the sync is old, discard `docs/testing/vX.Y.Z/` and the listed edits, then rerun". For the byte diff: "the sync changed a prep path; look at the diff, discard it or commit it by hand as `docs(release): sync the docs of X.Y.Z`, then rerun". The prep return contract (prep `SKILL.md:32`) names `E-SYNC` next to the Wave 0 stops and `E-CHECK` [V for today's text].

<!-- Source: Base (original, modified) - item 6 sentence says prep holds the sync (invariant probe INV-012, Change #12); row added for Step 2 item 7 and `:104` (invariant probe INV-016, Change #13); Step 6 kept as a repair path with its two pinned commands (Variant 1 Round 2 item 1, Change #13); contents row follows -->
Release page `docs/developer-guide/release-procedure.md`:

| Place | Change |
|---|---|
| Step 2, `:42` | "carries the version bump, the changelog cut and the release notes" gains "and the docs sync, as a second commit" |
| Step 2 item 6 (`:67`) | Gains one sentence: the docs sync is part of `/sc:release-prep`; the person runs `/sc:post-release vX.Y.Z --anchor <prep commit> --output docs/testing/vX.Y.Z/` by hand only when prep cannot run. The page does not copy the sync's steps and gives prep no command to run, because prep runs the page's items by title (prep `SKILL.md:14`) [V]. No new item number: items 7 to 9 and the three "item 9" references (`:25`, `:73`, `:184`) [V] stay valid, and the skill's "Step 2 items 1 to 6" (`SKILL.md:14`) stays true |
| Step 2 item 7 (`:75`) and the sentence at `:104` | Add: changes merged into `integration` after the prep merge are not covered by the docs sync; they are documented by the next release's diff from `anchor_commit`. Today the page lets anything that merges before the release pull request opens ride along (`:104`) [V], so the tagged tree is not limited to the prep merge the docs were written for (invariant probe INV-016) |
| Step 6 (`:186-203`) | Keeps its title and both pinned commands (`git switch -c post-release-vX.Y.Z origin/integration` and `/sc:post-release vX.Y.Z`, `tests/docs/test_release_procedure.py:41-42`) as the repair path, for a release prepped without the sync or after a failed sync; drops the false-finding sentence that cites "line 74" (`:195`, wrong: the warning is line 72), the "human-run test guides" claim and "It runs only after the tag exists" (`:201`, stale) [V]; keeps "start the next cycle under `## [Unreleased]`"; `_REQUIRED_COMMANDS` is unchanged |
| Contents list `:17` | Unchanged: Step 6 keeps its title, so its link text stays and the test's 8 anchors and 9 H2s hold [V] |

<!-- Source: Base (original) -->
Prep steps that overlap the docs sync (read from the page and the sync's globs):

| Prep step | Overlap with the sync | Rule |
|---|---|---|
| Version places (`pyproject.toml`, `__init__.py`) | C scans `pyproject.toml` and may "fix wrong version pins" (`workstream-playbook.md:35`, `:102`) [V] | protected; the sync reads them |
| Changelog cut | A's glob "top-level `*.md`" includes `CHANGELOG.md` (`:33`) [V]; the sync also reads the `[X.Y.Z]` section to seed its feature list (`:25`) | protected; one-way dependency: the sync must run after the cut, so it cannot run before the prep commit |
| Release notes `docs/releases/vX.Y.Z.md` | A addresses "anything addressed to end users" (`:33`); whether it would pick this file is [U] | protected |
| Retire data `install_retired_data.py` | C scans install assets (`:35`) | protected |

<!-- Source: Base (original, modified) - closing sentence names the byte diff next to `--protect`, Change #7 -->
All four are one rule: `--protect` carries the five paths so the sync does not edit them, and the byte diff of section 4 stops prep if one of them changed anyway.

## 6. What changes in post-release

<!-- Source: Base (original, modified) - Wave 0 inputs without the install-deferral flag and with read-only anchor reads (Change #6; invariant probe INV-013, Change #11); warnings row with the anchor-route STOP (Variant 1, Section 6, Change #5); baseline row replaced and the "Why the tag-name lookup is safe" row deleted (Variant 3, Section 6 and Variant 1, Section 6, with Variant 2's Round 2 fallback; invariant probe INV-010, Change #10); install-anchor and report rows without the deferral value (Variant 1, Sections 6 and 9, Change #6 and Change #11) -->
### Behavior changes

| Part | Change |
|---|---|
| Wave 0 inputs | `<version>` still required (`:70` kept, the bare-command stop of `G06-pr-git-closeout.md:229-237` stays true [V]). New optional `--anchor <ref>` and `--protect <path>...`; `--output <dir>` already exists. With `--anchor`: resolve it with `git rev-parse --verify --quiet "<ref>^{commit}"`; no value gives a stop "anchor is not a commit". Without `--anchor`: the exact-name tag lookup of `:69` and both tag STOPs of `:71`, worded as today, with one added clause "or pass `--anchor <commit>` for a release that is not tagged yet". On the `--anchor` route the sync reads only with `git show <anchor>:<path>` and `git ls-tree <anchor>`, never with a checkout: prep bans "make a worktree or a checkout" (prep `SKILL.md:59`) [V], and the repo's worktree exception covers only the read-only release-tag checkout of `/sc:post-release` (invariant probe INV-013) |
| The two warnings (`:72`) | Tagged route: unchanged, and the line keeps its ending "then continue, anchored to the tag" (`test_post_release_base_branch.py:106-109` [V]). `--anchor` route: the lineage check of section 2 stays a WARN; a version at the anchor that is not `<version>` is a STOP ("the anchor holds version A, not `<version>`") |
| Additive baseline (`:74`, `:95`, `:98-99`) | A prior manifest's release key is its `tag`, else its `version` when that is exactly `vN.N.N`; others, such as `master-51f0c9a1` (`docs/testing/master-51f0c9a1/post-release-manifest.json:4`) [V], are skipped. Compare keys as version numbers and take the highest strictly below `<version>`. The diff base `<prev_ref>` is that manifest's `anchor_commit` when it records one, else its tag, and the diff is `<prev_ref>..<anchor>`. When the base object is missing locally, that workstream runs ground-up, as `SKILL.md:101` already prefers when in doubt [V]. Diffing from the tag instead would skip what merged between the old anchor and the tag, the missed delta that `refs/additive-diff.md:61` forbids. The rule "never by a manifest's `version` field" (`:74`) goes: its reason is not stated in the repo [U]. `docs/testing/` holds only `v5.0.0`, `v6.0.0` and `master-51f0c9a1` [V], so the next baseline is `v6.0.0` under the old and the new rule: nothing gets worse. The pin at `test_post_release_base_branch.py:140-148` ("name a `tag`") changes with `SKILL.md:74` |
| Install anchor | `workstream-playbook.md:93-95` "for the tag" becomes "for the anchor"; C's package-class smoke installs the working tree in a fresh throwaway environment (`SKILL.md:131`) [V], so it covers C's own uncommitted edits |
| Report and manifest | Fields of section 2 (`anchor_commit`, `anchor_kind`, `previous_anchor_commit`, `"tag": null`, the `Needs the tag:` line); RESULT `c_e2e_result` keeps its four values (the contract table at `:291` and the RESULT line at `:269` list them) [V]; the RESULT header and the return contract do not change, so prep keeps reading `status` and `report_path` only |

<!-- Source: Owner correction 2026-12-14 - merged per Change #1; replaces the base subsection that planned a line budget for the post-release skill, its block table and its estimate paragraph -->
### Text moves and the command

Whether to move text out of the post-release SKILL.md is judged on what the change needs (the tag-free anchor, the warnings, the baseline), not on line counts; keep the installed file list pinned at `tests/unit/test_cli_install.py:217-222` unless a file is really needed.

The change edits the anchor, warning, baseline, install-anchor and field text in place. Any text that does move keeps the literal `<!-- SC:POST-RELEASE:RUN` and `<!-- SC:POST-RELEASE:RESULT` markers in the skill (`post_release_command_contract.yaml:89`).

<!-- Source: Base (original, modified) - line count removed (Change #1); two option rows instead of three because the install-deferral flag is gone (Change #6) -->
Command `post-release.md`: the Options table gains two rows (`--anchor`, `--protect`), Usage gains one `--anchor` example, Required Input is rewritten in place, and two sentences of the behavioral summary are edited. The Boundaries paragraph about the directory name (`:79`) stays.

## 7. Standalone future of `/sc:post-release`

<!-- Source: Base (original, modified) - "three new flags" becomes the two new flags `--anchor` and `--protect` (Change #6); the substitute's interface names the three flags of `DOCS_SYNC_ARGS` (Change #3) -->
It stays a command, with the same name and the same default behavior: `/sc:post-release vX.Y.Z` on an existing tag runs exactly as today (the defaults of the two new flags, `--anchor` and `--protect`, are the old behavior) [I]. It is no longer the normal path to the docs; it has three remaining uses:

1. Repair: a release that was prepped without the sync (the prep for 6.4.0 will run on today's prep, so 6.4.0 is the first case), or docs that drifted. Run it on the tag, or with `--anchor <commit>`.
2. A sync of any commit by hand, for example after a large merge, with no tag.
3. The default engine behind `DOCS_SYNC`. A substitute skill needs only the three flags of `DOCS_SYNC_ARGS` (`--anchor`, `--output`, `--protect`) and the two return fields.

<!-- Source: Base (original, modified) - Step 6 sentence follows the repair path that keeps its two pinned commands, Change #13 -->
What still runs after the tag: nothing is required. The one proof only a tag allows, an install by tag name from GitHub, is not covered by any existing script (section 3) and is not worth a new one, because the tag points at the tree already installed by the staging-head run [I]. The release page's Step 6 says so and keeps its two pinned commands as the repair path (section 5). The result block of `/sc:release` stops ending with `next: /sc:post-release vX.Y.Z` (section 9).

<!-- Source: Base (original) -->
The prep for 6.4.0 is not blocked: this design edits no script and keeps every default, so a prep started on today's skill and a `/sc:post-release v6.4.0` run after the tag both still work if the change lands in between [I].

## 8. How the docs changes land

<!-- Source: Base (original) -->
Recommendation: the same prep pull request into `integration`, as a second commit. The anchor forces two commits: the anchor must hold the version bump but not the docs, so the docs cannot share the prep commit (the sync reads `[X.Y.Z]` and checks `--version`, section 2) [I].

<!-- Source: Base (original, modified) - option A row: the orphaned-anchor case points at the missing-object rule (Change #10) and the proof points at the byte diff (Change #7) -->
| Option | What breaks | Evidence |
|---|---|---|
| A. Same prep pull request, second commit (chosen) | Review has a bigger diff and the monitor (`--monitor 3`) works on both commits. A rebase by the monitor's conflict step can leave the stored anchor sha unreachable; the missing-object rule of section 6 covers it (that workstream of the next release runs ground-up). Nothing else breaks | `/sc:release-testing`'s readiness check reads only the three version places, the tag and `[Unreleased]` at the tested commit (`promote.sh:205-246`) [V]; the docs commit touches none of them, and the byte diff of section 4 proves it. `_dirty` is only read at the start of a run (`:350-357`), after the commit |
| B. One commit with the prep paths | The anchor cannot exist before the docs, and the stage line is pinned to five paths (`test_release_prep_protocol.py:80-82`) [V] | |
| C. Second pull request into `integration` before the release pull request | (1) After the prep merge, prep prints `--commit <prep merge sha>` (`release_prep.py:682-688`) [V], a commit without the docs; the owner must know to test a later one. (2) Race: the release pull request is opened "once the release-prep PR has merged" (`release-procedure.md:75`), and what merges after it "goes under the next" release (`:104`) [V]; if the docs pull request is still open, or merges after testing starts, it misses the tested commit and ships next release, which is today's bug again. (3) `/sc:release-testing` refuses a commit that is not on `integration` (`not_on_development`, `promote.md:12`) [V], so the docs pull request must merge before the commit is picked, and nothing enforces that order | |
| D. Straight into `staging` after testing started | The record is bound to the tested head: `record.sh check --head` refuses `head_moved` (`run.md:70`) [V]; the fix loop on `staging` is only for Blocking failures and puts its changelog line under `[X.Y.Z]` (`promote.md:45`) [V] | |

<!-- Source: Base (original) -->
The `_dirty` question in one line: it needs no bounded rule for option A, because the nested docs are committed by prep itself before any later `propose`; the only gap is a run that died mid-sync, where the refusal is correct (section 5).

## 9. Install proof ownership and the handoffs

<!-- Source: Base (original, modified) - workstream C keeps its own smoke instead of deferring; smoke description from Variant 1, Section 9; flip reference renumbered (F4), Change #6 -->
Owner of the install proof: `/sc:release-testing`, through `docs/testing/release/e2e-install.sh`. It already runs rows U1 to U3 and A1 to A4 on `--candidate "$SHA"` of the staging head with no tag (`XC-cross-cutting.md:76-77`, `:104`, `:127`, `:148-191`) [V]. Workstream C does not run a second copy of that matrix before the tag. It keeps its own smoke: a fresh throwaway install of the working tree (post-release `SKILL.md:131`) whose `--version` must report the version (`workstream-playbook.md:95`) [V], so it covers C's own uncommitted edits (section 3). C's smoke is three commands (install, `--version`, `--help` plus one smoke), not a copy of the script's seven scenarios, and C never calls `e2e-install.sh`, which installs only commits (`e2e-install.sh:70`) [V]. The sync still owns the install assets (scripts, config, quickstart) and fixes them; those fixes are in the commit that release testing installs, so the proof of record covers exactly the fixed scripts. Flip row F4 if the owner wants C to defer for classes that need a VM.

<!-- Source: Base (original, modified) - "no edit of the skill" replaced by one fix-rule line outside the HANDOFF block, Change #14 (invariant probe INV-015, not debated) -->
`/sc:release-testing` (issue 1267): one line is added to its fix rule, next to `refs/run.md:40` and outside the HANDOFF block at `:59-80`, which is kept word for word and is not edited: "a fix pull request that changes a documented surface (a flag, a command, an install step) updates that doc in the same pull request". The reason: release-testing fix pull requests land on the staging head after the anchor (release-testing `SKILL.md:46`; `refs/run.md:40-42`) [V], the release merges that head (`refs/run.md:64-72`), and nothing re-runs the sync, so without the rule the tag can carry docs that describe pre-fix behaviour (invariant probe INV-015). No edit of the catalogue or `e2e-install.sh` [I]. Otherwise only its input differs: the candidate now holds the docs commit, so rows U1 to U3 install the synced scripts and the review row R1 sees the docs diff. The G06 step file stays true: the templates folder still lists exactly two templates and the bare `/sc:post-release` still stops for lack of a version (`G06-pr-git-closeout.md:112-119`, `:229-237`) [V]. Add one sentence to issue 1267's out-of-scope line, which today hands "docs and the install run on the tag" to `/sc:post-release` (enrichment 8.3 [V by the context run]): docs now arrive inside the candidate, the install run stays here.

<!-- Source: Base (original) -->
`/sc:release` (issue 1269, no command file yet [V by the context run]): three edits to its design, none to code that exists.

1. Its result block ends `next: none` and one fixed sentence: "docs were synced by release-prep; run `/sc:post-release vX.Y.Z` only to repair". The acceptance line that demands `next: /sc:post-release vX.Y.Z` changes with it.
2. The page and `tests/docs/test_release_procedure.py`: 1269 edits Step 6 and the same test as this change. Land this change's page edit first, so 1269 rewrites the new Step 6 instead of the old one (the earlier packaging design already lands prep before the page: `.dev/designs/20261211-release-packaging/summary.md:58` [V by the context run]).
3. Its `PREP` stop (placeholder text in the notes) is untouched: the notes file stays a prep path.

`/sc:release-prep` (the one handoff that remains): it still prints `/sc:release-testing --commit <sha>` after `check --pr`; the sha is the merge commit of the single pull request that now holds the docs (`release_prep.py:682-688`) [V].

## 10. Test and doc changes, and what is cut

<!-- Source: Variant 1, Section 10 (pin list), invariant probe INV-008 and INV-014, the owner correction and the orchestrator's re-read of `test_worker_contract.py` - merged per Change #17; cap rows per Change #1; `test_release_procedure.py` row per Change #13; base rows kept for the routing case, the install list and the eval -->
Existing tests that change (all lines read in this run unless marked):

| Test | Change |
|---|---|
| `tests/skills/test_release_prep_protocol.py:56-57` ("at most 80 lines") | Removed, or relaxed (flip row F18), because the owner struck the size rule |
| same file `:64-69` | Stop-code set gains `E-SYNC` |
| same file `:90-95` | The first assertion (`:91`) becomes `set()`, because the Waves name parameters only; the second assertion stays |
| same file `:98-107` | Must stay green (no `integration` or `master` word and only two source paths in the prep skill), so the new prep text uses role words |
| same file `:41`, `:60-61`, `:72-77`, `:80-83` | Stay green: `allowed-tools` is unchanged (unless flip row F17), the skill folder still holds one file, the check still comes before the first stage and commit, and the first `git add` line is still the five-path line |
| `tests/commands/test_release_prep_command.py:66-67` ("at most 70 lines") | Removed, or relaxed (flip row F18), because the owner struck the size rule. `:88-89` (no `src/superclaude/` in the command) and `:92-96` (Boundaries equal the skill bullets) stay green by editing the command and the skill together |
| `tests/skills/test_post_release_base_branch.py` | `:123` (`test_tag_resolution_is_exact_and_untagged_route_is_gone`) is renamed, because `--anchor` reopens an untagged route; the body's strings stay, since a bare run keeps the tag STOP. `:137` ("pre-tag" banned) is respected: the new skill text never uses that word. `:140-148` changes with the baseline rule (`SKILL.md:74`). The paragraph locator (`:56-62`) and the string checks (`:81-82`, `:95-97`) read the `:89` paragraph and change only if its text changes [I]. Kept as they are: the warn-line ending (`:106-109`), the no-guide sweep (`:158-176`), the manifest workstream names (`:179-187`) |
| `tests/skills/test_worker_contract.py` | Two new never-worker rows, for the docs stage line and the docs commit line (the two existing prep rows are at `:4943-4954`). The table keys every git write line by exact text and scans every file under the audit roots, refs included (`:3169-3200`, `:4958-4967`; read by the orchestrator). The post-release anchor paragraph key at `:3742` (entry `:3739-3754`) changes only if that paragraph's text changes |
| `tests/docs/test_release_procedure.py` | Unchanged, except optional removed-text checks for the dropped Step 6 sentences ("`SKILL.md` line 74", "human-run test guides"). `_REQUIRED_COMMANDS` keeps both pinned commands (`:41-42`), and the contents and H2 tests (8 anchors, 9 headings) keep passing because Step 6 keeps its title |
| `tests/core/test_how_we_work_routing_table.py:608-619` | Case S13 requires the phrases "tagged commit", "supplied output" and others in the routing text; `HOW-WE-WORK.md:237`, `:238`, `:305-306`, `:356` change in the same edit and the plugin copy follows byte for byte |
| `tests/unit/test_cli_install.py:217-222` | No change: no file is added to the skill folder |
| Eval `post_release_command_contract.yaml` PRC1 to PRC5 | No change: the command still activates the skill, and the RUN and RESULT markers stay in the skill (`:89`) |

<!-- Source: Variant 1, Section 10 item 3 and invariant probe INV-014 - merged per Change #17; base test name kept; the size assertion removed per Change #1 and the install-deferral flag dropped from the options assertion per Change #6 -->
The one new test, fails on today's text: `tests/skills/test_release_prep_nests_post_release.py::test_prep_nests_the_sync_by_parameter_and_the_sync_needs_no_tag`. It asserts: (1) the prep skill's parameter table declares `DOCS_SYNC` with the default `/sc:post-release` and `PR_OPEN` with the default `/sc:pr-submit --monitor 3`; (2) the prep skill names no post-release internals (`workstream`, `manifest`, `audit.log`, `baseline`); (3) the post-release command's options table names `--anchor` and `--protect`; (4) in the prep Waves, the docs stage line follows the byte-diff line. It fails today because the prep skill has no parameter table [I]. Prose pins in the existing style (`test_release_prep_protocol.py` is the model) [I].

<!-- Source: Base (original, modified) - edited files follow the in-place edits (Change #1) and the release-testing line (Change #14) -->
Docs changed: the release page (section 5), `HOW-WE-WORK.md` rows named above, the post-release command and skill, the two refs it edits in place (`refs/additive-diff.md`, `refs/workstream-playbook.md`) and the manifest and report templates (section 6), the prep skill and command (section 5), and the one fix-rule line of release testing (section 9). Run `make sync-dev` then `make verify-sync` after editing `src/superclaude/` [V: Makefile targets named in the repo guide the session loaded].

<!-- Source: Base (original, modified) - first bullet replaced (Change #1); Step 6 bullet keeps the branch cut (Change #13); "Not built" list follows Changes #6 and #14 -->
What is cut:

- The two prep cap assertions (`test_release_prep_protocol.py:56-57`, `test_release_prep_command.py:66-67`), struck with the owner's size rule.
- In Step 6: the false-finding sentence with the wrong "line 74" citation, the stale "human-run test guides" claim and "It runs only after the tag exists".
- Not built: no ninth check leg, no change to `_dirty`, no change to `release_prep.py`, no new prep flag, no install-deferral option and no new `c_e2e_result` value, no new ref or template file, no second pull request, no duplicate install script, no change to `e2e-install.sh`, no change to `/sc:pr-submit`, and no change to the `/sc:release-testing` skill beyond its one fix-rule line.

## 11. Existing skills and scripts reused, by role

<!-- Source: Base (original, modified) - the script row no longer names a repeat run of the check as the guard (Change #7); the pull request row goes through `PR_OPEN` (Change #2) -->
| Role | Reused | Where |
|---|---|---|
| Version bump, changelog cut, notes, retire data | `/sc:release-prep` skill and page items | `sc-release-prep-protocol/SKILL.md:23` |
| State, refusals, the check before the prep commit | `scripts/release_prep.py` `propose` and `check` (one run of `check`; after the sync the five paths are guarded by `git diff --quiet HEAD -- <the five paths>`) | `:410`, `:635-693` |
| Docs sync (A and B) and install assets (C) | `/sc:post-release` skill, behind the `DOCS_SYNC` parameter | `sc-post-release-protocol/` |
| Anchor resolution | The `git rev-parse --verify --quiet "<ref>^{commit}"` form already used by the install script | `e2e-install.sh:70` |
| Default branch lookup | The skill's own live `git ls-remote --symref origin HEAD` | `SKILL.md:89` |
| Baseline and delta | `refs/additive-diff.md`, now reading anchors | `additive-diff.md:9-16` |
| Open the pull request and handle reviews | `/sc:pr-submit --monitor 3`, behind the `PR_OPEN` parameter | `SKILL.md:27` |
| Install and upgrade proof of record | `docs/testing/release/e2e-install.sh`, run by `/sc:release-testing` rows U1 to U3, A1 to A4 | `XC-cross-cutting.md:76-191` |
| Readiness gate before testing | `promote.sh check_version_files` | `promote.sh:205-246` |
| Merge, tag, merge-back | The release page now; `/sc:release` when built | `release-procedure.md:141-184` |

## 12. Assumed answers the owner may flip

<!-- Source: Base (original, modified) - section retitled and the risks moved above the flip table, Change #18; R1 gains the manifest evidence (Change #19); R2 names the `E-SYNC` recovery; R3 replaced by the three HIGH invariant-probe items (INV-004, INV-015, INV-016, not debated); R4 points at the pin list of section 10; R5 deleted with the line budget (Change #1); R6 replaced by the status-difference staging rule (Change #8); R7 kept -->
Risks the owner should know, with evidence:

- R1. Reverses a one-day-old decision: #1270 removed the untagged route (`a41d1c2ed`, 2026-12-14) and added a test against it [V]. Mitigation: the new route is explicit, typed and has no fuzzy match; the old test strings stay. The owner's reason for #1270 is not in the repo [U]. Six days before #1270, the owner confirmed an untagged pre-tag run, as the `tag_note` of `docs/testing/master-51f0c9a1/post-release-manifest.json:6` records [V].
- R2. A long prep run: the sync fans out scanners and writers (`SKILL.md:142-171`) [V]; a person's session can die between the sync and the docs commit, and the next `propose` refuses `dirty` (`release_prep.py:353-356`) [V]. The cost is a manual commit or discard, which the `E-SYNC` stops name in their `next:` sentences (section 5); a rerun after the docs commit exists skips the sync (section 4).
- R3. Three gaps that the invariant probe found after the debate, each rated HIGH and each closed by a rule the advocates did not debate:
  - (a) A normal run in which workstream A edits `CHANGELOG.md` or C edits `pyproject.toml` would trip the byte diff on every run; `--protect` keeps the sync off the five paths (section 4) (INV-004).
  - (b) Release-testing fix pull requests change code after the docs were written, and nothing re-runs the sync; the fix-rule line of section 9 makes such a fix update its own doc (INV-015).
  - (c) The release page lets anything merged into `integration` before the release pull request opens ride along (`release-procedure.md:104`) [V], so the tagged tree is not limited to the prep merge; Step 2 item 7 and that sentence now say such changes are not covered by the docs sync and are documented by the next release's diff from `anchor_commit` (section 5) (INV-016).
- R4. Text-pin coupling: the existing tests that pin the lines this design edits are listed in section 10. The worker-contract table keys every git write line by exact text and scans refs too (`test_worker_contract.py:3169-3200`, `:4958-4967`), so the two new prep git lines need two rows.
- R6. The docs commit stages every path that `git status --porcelain --untracked-files=all` lists after the sync and did not list before (section 4). This caller-side rule is new: no advocate wrote it in this form. It takes `.dev/tasks` packages (`CLAUDE.md:35-37`) and new B notes under `.dev/` (post-release `SKILL.md:118`) [V], which a `.dev` exclusion would drop and `_dirty` would let pass silently (`release_prep.py:315-316`). Because every sync writes its report, manifest and `audit.log` (post-release `SKILL.md:216-219`, `:227-229`) [V], there is always something to stage. It also stages anything else the sync wrote that is not ignored, such as a generated mirror; the page's G5 row (`make verify-sync`, `release-procedure.md:129`) catches a mirror that disagrees [V], but only after the pull request exists [I]. Flip row F11 stages the manifest's `updated` and `created` paths instead.
- R7. The nesting convention is new in this repo; the memory note that motivates it is written for another project's components (enrichment 6.1), so whether it binds IronClaude is [U]; the issue binds it by its own words.

<!-- Source: Base (original, modified) - flip table rebuilt with the rows listed in Change #18: base rows F1 to F9 kept where the decision stands (new rows F3, F5, F7, F8, F9, F13 and F14 carry base wording; base F7 on where the parameters are declared is folded into new F9); Variant 1, Section 12 rows for the anchor flag, the version STOP, the ninth leg and the parameters; Change #6 (C), Change #7 (`--protect`), Change #8 (staging), Change #9 (rerun), Change #13 (Step 6), Change #14 (fix rule), Change #16 (nested `Task`) and Change #1 (cap assertions, owner correction) -->
| # | Question | Answer | What flipping it changes |
|---|---|---|---|
| F1 | Which anchor, and how is it chosen? | The prep commit, found by its subject and passed as an explicit `--anchor` (section 2); a bare `/sc:post-release vX.Y.Z` keeps the tag STOP | Variant 1's implicit rule (the tag if one exists, else `HEAD`, no flag): the tag-required STOP sentence goes, the pins at `test_post_release_base_branch.py:123-137` change, and a standalone run on the wrong branch becomes an untagged run that only the version STOP catches. The merge commit candidate instead: the sync runs after the prep merge and docs need a second pull request (option C of section 8) |
| F2 | What if the version at an untagged anchor is not `<version>`? | STOP on the `--anchor` route; the tagged route keeps its WARN | WARN and continue: matches today's tone, but a stale branch then runs against the wrong release |
| F3 | Where do the docs land? | Same prep pull request, second commit | Second pull request: option C of section 8, with its race and its wrong printed commit |
| F4 | Does workstream C run an install inside prep? | Yes, its own throwaway smoke of the working tree; release testing keeps the proof of record (section 9) | Defer C's install for classes that need a VM (`vm-e2e`, `workstream-playbook.md:93`): C runs nothing for them and needs a new result value, and the edit is first installed by release testing on the staging head |
| F5 | Does `_dirty` get a bounded rule? | No | Yes: the script must learn the sync's paths; `test_propose.py:181-199` and `test_script_rules.py` change; a died run could resume without a manual commit |
| F6 | Does a ninth check leg guard the docs? | No | A "docs present" leg: the script learns post-release's output path, against the nesting rule, and `test_check.py:90-91` changes |
| F7 | Does `/sc:post-release` stay standalone? | Yes, as the repair path and the default engine; a bare run keeps the tag STOP | Fold it into prep only: the repair path for 6.4.0 is lost; Step 6 and its pinned commands (`test_release_procedure.py:41-42`), routing case S13 and the install test (`test_cli_install.py:739-809` [V enrichment]) change |
| F8 | What runs after the tag? | Nothing is required; `/sc:release` (issue 1269) ends `next: none` plus the repair sentence | Keep `next: /sc:post-release vX.Y.Z`: no change to 1269, one no-op additive run after each tag |
| F9 | Which skill choices become parameters, and where are they declared? | `DOCS_SYNC` and `PR_OPEN`, in the prep skill's "Shared skill parameters" table | Only `DOCS_SYNC`: `test_release_prep_protocol.py:90-95` keeps `{"/sc:pr-submit"}` and the file mixes both styles. A shared core doc instead of the prep table: one more file loaded by both skills |
| F10 | Does the sync get `--protect`? | Yes, the five paths; the byte diff is the detector | Drop it and rely on the byte diff alone: a normal A edit of `CHANGELOG.md` or C edit of `pyproject.toml` stops every prep run (invariant probe INV-004) |
| F11 | How does the docs commit choose what to stage? | Every path the status listing shows after the sync and not before (section 4) | Stage the manifest's `updated` and `created` paths (`templates/post-release-manifest.json:30-47`): prep then reads the callee's manifest, against the nesting rule |
| F12 | What does a rerun do? | Skip the sync when the docs commit already sits after the anchor | Always rerun: every sync writes its report, manifest and `audit.log` (post-release `SKILL.md:216-219`, `:227-229`) [V], so each rerun repeats the whole sync and adds another docs commit [I] |
| F13 | Baseline rule | The prior manifest's `anchor_commit`, else its tag; the manifest key is its tag or an exact `vN.N.N` version (section 6) | Tag-only: someone must write the tag into the manifest after the tag, a post-tag commit again, and the diff skips what merged between the old anchor and the tag (`refs/additive-diff.md:61`) |
| F14 | A `partial` sync | Proceeds (gaps are honest outcomes); only `failed` or a missing result stops (`E-SYNC`) | Stop on `partial` too: the owner cannot ship with any open gap |
| F15 | Release page Step 6 | A repair path that keeps its title and its two pinned commands (section 5) | Drop the two commands: `_REQUIRED_COMMANDS` loses `git switch -c post-release-vX.Y.Z origin/integration` and `/sc:post-release vX.Y.Z` (`test_release_procedure.py:41-42`) |
| F16 | Does release testing get the fix rule? | Yes, one line next to `refs/run.md:40` (section 9) | No release-testing edit: narrow the claim only, to "docs current at the prep anchor" |
| F17 | Can the nested sync spawn its agents? | Prove the nested chain once in a dry run; the direct pass is acceptable only with the reduced-rigor note (section 4) | Add `Task` to prep's `allowed-tools` and change the pin at `test_release_prep_protocol.py:41` |
| F18 | The two prep cap assertions | Removed, because the owner struck the size rule | Relaxed instead: the two tests stay, with a limit the new text fits |
