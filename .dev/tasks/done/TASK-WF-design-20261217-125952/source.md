# Design: release-prep runs post-release itself (the spec)

## 0. Status, inputs and how to read this spec

Status: the spec for the build. Nothing is built yet. Written 16 Dec 2026 (US Central), after the owner approved the pipeline at about 9:56 PM. Repo head read: `origin/integration` at acc38359b (the head of this worktree). Every `path:line` below was read in this run at that head; a later line number must be re-read before it is relied on.

The issue: [Release-prep should nest post-release so the release docs are updated before the merge, with no tag needed](https://github.com/IronbellyOrg/IronClaude/issues/1374).

**The owner's decision (16 Dec 2026), which overrides everything else read:** post-release does the documentation update; release-prep runs it itself and calls the skill; post-release has modes that run portions in prep, in release testing, or after a tag as a repair. "It WILL be nested as part of release prep. PERIOD." No skill ever prints a command for a person to run post-release.

**Rejected and never designed here:** a step where a skill prints a command for a person to run post-release (the brainstorm's "A-prime"); a separate docs pull request after the prep merge; post-release running inside `/sc:release`; a docs pass on the staging branch after the go decision.

**What this spec reuses (all verified against the real files at the head above):** the facts of the brainstorm's merged spec (`brainstorm-1374-docs-placement/.dev/brainstorms/20261216-where-post-release-runs/merged-requirements.md`, sections 3 to 7 and the per-skill change lists of section 9, but not its recommendation or its fallback); the 14 Dec design (`release-prep-docs-sync/.dev/designs/20261214-prep-nests-post-release/design.md`) for the nesting parameter and the anchor choice; and the earlier worker's review findings, where they fit. The rejected "a-prime" folder is not a source of any decision.

**Words used.** "Prep" is `/sc:release-prep`. "The sync" is the docs update that `/sc:post-release` does (user docs, technical docs, install and deploy scripts). "The anchor" is the one commit the sync reads. "The prep commit" is the commit titled `chore(release): prepare X.Y.Z`. "The docs commit" is the second commit, titled `docs(release): sync the docs of X.Y.Z`. "Development", "staging" and "release" are the branch roles of `.github/branch-roles.conf` (today `integration`, `staging`, `master`); an installed skill text never types a real branch name, and this spec follows that rule when it describes skill text.

**How to read the paths.** `PREP` is `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`. `PR-SKILL` is `src/superclaude/skills/sc-post-release-protocol/SKILL.md`. `RESOLVE` is `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`. `RT` is `src/superclaude/skills/sc-release-testing-protocol/`. `REL` is `src/superclaude/skills/sc-release-protocol/`. `RP` is `scripts/release_prep.py`. All edits go to `src/superclaude/` (never to the `.claude/` copies), then `make sync-dev` and `make verify-sync`.

## 1. The decision on one page

Thesis: the docs update moves from after the tag to inside the prep run. Prep makes its commit, then calls post-release itself through a setting, then commits what post-release wrote as a second commit, then opens one pull request that holds both. Release testing tests that commit, so the docs and install scripts are tested and ship in the tag. Nothing prints a command for a person.

| # | Decision | In short |
|---|---|---|
| 1 | Who starts the sync | Prep, from inside its own run, through the Skill tool. A setting `DOCS_SYNC` names the command; its default is `/sc:post-release`. Prep never names post-release anywhere else in its steps. |
| 2 | Where and when | In the same prep folder, after the prep commit and before the pull request. |
| 3 | The anchor | The prep commit, an explicit 40-character commit id passed as `--anchor`. No tag is needed. |
| 4 | What is handed over | The version, the anchor, the report folder (`--output docs/testing/vX.Y.Z/`) and the paths prep owns (`--protect`): its five files and the folders of product code. |
| 5 | What prep reads back | Only two values of post-release's published result block: `status` (did it finish) and `report_path` (where the report is). |
| 6 | If it did not finish | Prep stops with a named stop code that points at the report. Nothing is pushed. A rerun resumes. |
| 7 | After it finished | Prep checks its five files are byte for byte unchanged and that no changelog line carried from `[Unreleased]` was reworded (the script's check legs), then makes the second commit, then opens ONE pull request through `/sc:pr-submit --monitor 3` and stops for the hand merge, as today. |
| 8 | Install proof | Post-release runs no install on this route. Release testing's install rows (U1 to U3, A1 to A4) run on this same commit and are the proof of record. No second install script. |
| 9 | A fix found by release testing | The fix agent edits the doc it affects inside its own fix pull request into staging (one rule in `RT/refs/fix.md`). No second docs run and no extra test round. |
| 10 | The go decision | Release testing runs post-release's read-only `drift` mode itself and shows the files changed since the docs update. It is a prompt for the owner, not a gate. |
| 11 | Release | No docs step. Its result ends `next: none`, never `next: /sc:post-release`. |
| 12 | The plain after-tag run | Stays only as a repair command, and keeps an anchor it finds in an existing manifest. |
| 13 | Next release's starting point | The stored anchor in the previous manifest, not the previous tag. When no anchor is stored (an older manifest), the previous tag. |

What the owner gets: the tagged release carries current user docs, technical docs and install and deploy scripts as of the prep commit, plus every release-testing fix that follows the one new rule (decision 9). What this does not promise: docs for code merged into development after the prep commit and before the candidate is cut, and docs for a fix whose agent missed the rule. The drift list (decision 10) shows both to the owner at the go decision, and the next release's sync repairs them because it starts from the stored anchor.

## 2. The pipeline, step by step, with who does what

| Step | Who runs it | What happens | What it leaves |
|---|---|---|---|
| 1 | A person | Starts `/sc:release-prep X.Y.Z` in a fresh folder cut from the development tip. | A prep run. |
| 2 | Prep (Waves 0 to 2, unchanged) | Reads state, runs the page's prep items (version, changelog cut, release notes, retire list), runs its check, stages its five files, checks again, makes ONE commit `chore(release): prepare X.Y.Z`. | The prep commit. |
| 3 | Prep (new, still Wave 2) | Reads state again. On `state=committed` it starts the docs update (steps 4 to 8); on `state=synced` (the docs commit already exists) it skips them. | The anchor is the commit HEAD holds when the sync starts: the prep commit (or, after a hand merge of development into the branch, the merge commit above it; post-release checks the version at that commit either way). |
| 4 | Prep, through `DOCS_SYNC` | Runs `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool: the version, `--anchor <prep commit>`, `--output docs/testing/vX.Y.Z/`, `--protect <the protect value of the script>`. | Post-release runs inside prep's own session. |
| 5 | Post-release, anchor mode | Resolves the anchor commit; checks the version at the anchor; finds the previous release's stored anchor (else the previous tag); computes what changed since; starts its helper agents (user docs, technical docs, install and deploy scripts); edits the files; writes its report and manifest into `docs/testing/vX.Y.Z/`. It runs no install. It makes no commit, no push, no pull request. | Edited files in the folder, a finished report, a finished manifest. |
| 6 | Prep | Reads back `status` and `report_path` only. `failed` or no result block: STOP `E-SYNC` (names the report path) and nothing is pushed. | Nothing pushed. |
| 7 | Prep | `git diff --quiet HEAD -- <the five paths>` must pass (byte for byte unchanged); any difference: STOP `E-PROTECT`. | |
| 8 | Prep | Stages the paths the sync wrote, runs `check X.Y.Z --base origin/<development> --docs` (all nine legs; with `--docs` the script itself reads the changelog of the branch point, the merge-base of `origin/<development>` and HEAD, as the base, so a changelog line that development gained during the sync is never owed by this branch; the scope leg reads the staged docs paths; the `entries_kept` leg proves no carried changelog line was reworded); a failed leg is STOP `E-PROTECT` naming the leg and the report. Then makes the second commit `docs(release): sync the docs of X.Y.Z` with only those paths (a refused commit is STOP `E-DOCS-COMMIT`). | The docs commit. |
| 9 | Prep (Wave 3, unchanged) | Opens ONE pull request into development through `/sc:pr-submit --monitor 3`, with both commits. Stops for the person's hand merge. | One open pull request. |
| 10 | A person | Merges the prep pull request. | |
| 11 | Prep (Wave 4) | On the person's rerun, `check X.Y.Z --pr <n>` reads the merge commit. Its scope leg accepts the paths the docs commit changed. It prints `/sc:release-testing --commit <sha>`. | The tested commit holds the docs. |
| 12 | Release testing | Promotes that commit to staging and tests it. The docs and scripts are inside the commit, so rows U1 to U3 and A1 to A4 install the synced scripts. | The record. |
| 13 | Release testing fix agent | A failure becomes a fix pull request into staging. The fix edits the doc it affects in the same pull request. No second sync. | Docs current for the fix. |
| 14 | Release testing, at the go decision | Runs `DOCS_DRIFT` (default: post-release `drift`, read only) and shows the changed files since the docs update, grouped by kind, in the go message. The owner decides. | The owner's go or no-go. |
| 15 | Release | Merges the tested commit into the release branch, tags it, merges back. No docs step; the result ends `next: none`. | The tag, with the docs inside. |
| 16 | Anyone, later, only to repair | `/sc:post-release vX.Y.Z` after the tag: the old tagged run, kept for a release prepped without the sync or docs that drifted. It keeps the stored anchor. | A repair branch. |

## 3. The contract between prep and post-release

### 3.1 The setting (shared skill parameters)

The issue requires that another skill is named only through a parameter with a default, and that the caller never describes the callee's insides. The prep skill gets one new section, "Shared skill parameters", placed after "Repository and GitHub call rules" and outside `## Waves`:

| Name | Default | Meaning |
|---|---|---|
| `DOCS_SYNC` | `/sc:post-release` | The command Wave 2 runs through the Skill tool for the docs update. It is the only place the default name appears in the prep skill. |
| `DOCS_SYNC_ARGS` | `vX.Y.Z --anchor <anchor> --output docs/testing/vX.Y.Z/ --protect <protect>` | The call shape. `<anchor>` is the full commit id of the prep commit. `<protect>` is the value of the `protect:` line that `propose` prints above its last line when it says `state=committed` (the script owns the list, so the skill never types a path list of its own). |

The Waves name only `DOCS_SYNC` and `DOCS_SYNC_ARGS` (the existing test that allows only `/sc:pr-submit` as a backticked slash command in the Waves stays true). The existing fixed name `/sc:pr-submit --monitor 3` stays as it is: converting it is not needed and would change that test for no gain. A substitute skill needs only the three flags (`--anchor`, `--output`, `--protect`) and the two return fields (`status`, `report_path`). The release-testing skill gets the same kind of section with one parameter, `DOCS_DRIFT` (section 5.3).

### 3.2 What prep hands over, and what it reads back

Handed over (the four things of the owner's brief): the version (`vX.Y.Z`); the prep commit as the anchor; the report folder; and prep's own files to leave alone. Prep's call carries nothing else: no workstream, wave, manifest field or install class.

Read back, and nothing else: the RESULT block of post-release is its published return contract (`PR-SKILL:325-338`; the block is the last chat message). Prep reads `status` and `report_path`.

- Finished: `status` is `success` or `partial`. `partial` is a finished run that recorded honest gaps; it is not a failure. (The brainstorm's rule: gaps are correct outcomes.)
- Not finished: `status` is `failed`, or no RESULT block was printed (an interrupted or refused run). Prep treats a missing result as `failed`.

### 3.3 Stop codes of prep (three new ones)

Every new stop prints `RELEASE_PREP STOPPED code=<code> next: <one sentence>`, pushes nothing, and leaves the tree as it is. Each `next:` points at the report when one exists.

| Code | When | The `next:` sentence says |
|---|---|---|
| `E-SYNC` | `DOCS_SYNC` did not finish (`failed` or no result block), or it could not start | "the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left" |
| `E-PROTECT` | A file prep owns changed (the byte diff of the five paths is not empty), or the check after the docs update fails a leg (for example `entries_kept` for a reworded changelog line, or `scope` for a path in a product-code folder) | "the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>`; discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again" |
| `E-DOCS-COMMIT` | The docs commit exits with an error or a hook changed files | "the prep commit stands and the docs are staged; fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again" |

The existing `E-COMMIT` row ("no commit exists, so a rerun starts at Wave 2") stays true for the prep commit only; its text says so.

### 3.4 Resume

Prep keeps no state file; the script reads the tree. After a stop, a rerun of `/sc:release-prep X.Y.Z` in the same folder resumes:

- No docs commit yet: the script says `state=committed` and prep runs the docs update again (post-release is additive and replaces an incomplete report and manifest; the stub of an interrupted run is "never a baseline", `PR-SKILL:359`). Files an earlier attempt left behind are accepted by the script's dirty rule only when they are docs-scope paths and HEAD already holds the prep commit (section 5.2, script change 3). A leftover path in a protected folder, or a changed prep file, is refused as dirty, as today.
- The docs commit exists: `state=synced`; prep runs the check and goes straight to Wave 3 (no second sync, no second docs commit).
- Development moved while the sync ran (likely: the sync takes long). Today a rerun with HEAD behind the development tip is refused `not_from_development` with the remedy "make the prep branch from the development tip", which would throw away a finished sync. New rule (section 5.2, script change 6): once HEAD holds the prep commit, the refusal applies only when `CHANGELOG.md` changed on development since the branch point (a new line would sit under `[Unreleased]` after the merge and fail `unreleased_empty`). Then the `next:` sentence says: merge development into the prep branch by hand (a merge, never a rebase: a rebase orphans the commit the report names), fix the changelog conflict, and run prep again. Otherwise prep goes on. Prep runs `propose` once more after the docs commit and before the pull request (Wave 2, last bullet), so a changelog line that arrived during the sync is seen before anything is pushed. A development change that conflicts in some other file is, as today, only reported by `/sc:pr-submit --monitor 3` at its default conflict tier (detect and report); the person merges it by hand.

### 3.5 Authorization of the nested run

Post-release's Will Not list says it commits, pushes or opens a pull request only with confirmation, and that "the supported caller is a person's own session, directly or through a command that person ran" (`PR-SKILL:392-394`). A person ran prep, so the nested call is a supported caller. Prep's call is the standing authorization to edit files. It is not an authorization to commit, push, open a pull request or run an install, and post-release never does any of them on the anchor route (prep commits). The sync asks no question on this route: the output folder is passed, no ambiguity remains (`PR-SKILL:103`), and any other decision is recorded as a gap, not asked.

## 4. Post-release: modes, inputs and outputs

Post-release is a portable skill: it discovers surfaces at run time and hardcodes no paths (`PR-SKILL:148`). So its modes are named by their input, never by the caller; a mode called "prep" would make the callee know the pipeline, which the issue forbids. The caller picks a mode only by what it passes.

### 4.1 The modes

| Mode | Selected by | Input | Does | Output |
|---|---|---|---|---|
| Before-tag run | `--anchor <commit>` | `<version>`; the commit; optional `--output` (default `docs/testing/<version>/`), `--since <commit>`, `--protect <paths>` | Reads the code at the anchor (`git show <anchor>:<path>`, `git ls-tree <anchor>`, never a checkout), finds the delta, starts its helper agents, edits docs and install and deploy scripts in the working tree, writes the report and manifest. Runs no install. Makes no commit, no push, no pull request. | Edited files; `post-release-report.md`, `post-release-manifest.json`, `audit.log` in the output folder; the RESULT block (the 8 return-contract fields, unchanged) |
| Starting-commit option | `--since <commit>` on either run | A commit | Sets where the delta starts: it replaces the baseline's stored anchor (or tag) as the diff base. Without it the base is the baseline manifest's stored anchor, else its tag. Recorded in the manifest as `since`. | Nothing of its own: it is an input, not a mode |
| Protect option | `--protect <paths>` | One comma-separated value. A path is a file; a value ending in `/` is a folder and covers every path under it. | The listed paths are read-only for every agent of the run. A change one of them needs is recorded as a gap in the report and manifest, never made. | A gap entry per needed change |
| Drift, read only | `drift` as the first word | `--manifest <path>` and `--head <ref>`, both required | Runs only `resolve.py drift` and prints its lines. No wave, no agent, no write, no `audit.log`. | The summary and path lines of section 4.3, then one plain sentence: "a prompt for the owner, not a gate" |
| After-tag repair run | No new flag: `<version>` of an existing tag | Exactly as today | Exactly as today, its install run included. When a same-version manifest with a stored anchor already exists, it keeps that anchor (section 6). | Edits on a repair branch, as today |

The tagged run's text stays word for word where tests pin it (`test_warn_line_still_ends_with_the_tag`, the `TAG_*` table, the guardrails); the new routes are added beside it.

### 4.2 The helper script `RESOLVE`: one new subcommand per question, existing ones extended

It keeps its rule: one line per call, `RESOLVE <subcommand> <WORD> key=value ...`, exit 0 for any decided outcome, git called with an argument list and no prompts. The run acts on the word and never re-derives it.

**`anchor <version> --commit <ref>`** (new, read-only except the one fetch `lineage` already does). It answers three things in order and prints one line:

1. Resolve `<ref>` with `git rev-parse --verify --quiet "<ref>^{commit}"` (the form `docs/testing/release/e2e-install.sh:70` uses). Not a commit: `ANCHOR_BAD_REF`.
2. Read the version of the package metadata at that commit: `pyproject.toml` (`version = "..."`), `package.json` (`"version"`), `Cargo.toml` (`version = "..."`), by `git show <commit>:<file>`; compare with `<version>` minus the leading `v`. A found version that differs: `ANCHOR_WRONG_VERSION` with `found=<v>`. None of the three files holds a version: `ANCHOR_VERSION_UNKNOWN` (the run goes on and records a release-integrity finding that the commit is tied to the release by nothing but the caller).
3. Lineage: read the default branch live with `git ls-remote --symref origin HEAD` (fallback as `_default_branch()` does), fetch it into `refs/remotes/origin/<branch>` with the explicit mapping `lineage` uses, and test `git merge-base --is-ancestor refs/remotes/origin/<branch> <commit>` ("the anchor contains the default branch tip", which in this fork is the release branch: the last release is in the commit's history; post-release is portable and has no development role). Contains it: `lineage=passed`; does not: `lineage=failed` (a release-integrity WARN: the commit was cut from history that lacks the default branch tip, for example the previous release was never merged back); the fetch failed, the answer came from the offline fallback, or no default branch: `lineage=unverified` with `reason=`.

Output: `RESOLVE anchor ANCHOR_OK commit=<40-hex> version=<found> lineage=<passed|failed|unverified> default_branch=<b> source=<live|fallback|none> [reason=<r>]`. `ANCHOR_BAD_REF`, `ANCHOR_WRONG_VERSION` and `ANCHOR_VERSION_UNKNOWN` carry the same keys they can fill. The first two stop the run before any write.

**`baseline <version> ...`** (extended). Its choice of manifest is unchanged (the highest tag strictly below `<version>` among complete manifests, so a manifest's `tag` field stays the ordering key and stays `vX.Y.Z` on the anchor route). On a `FOUND` it adds, when the chosen manifest has one, `anchor_commit=<sha>` and `anchor_check=OBJECT_OK|OBJECT_MISSING` (`git cat-file -e <sha>^{commit}`). The diff base of the run is then, in order: `--since` when given; else `anchor_commit` when it is present and `anchor_check=OBJECT_OK`; else the baseline tag when the tag is usable (`tag_check` as today); else ground-up. A stored anchor whose object is missing locally (a hand rebase or a squash can orphan one) makes that workstream ground-up, never a diff from the tag: the tag's tree already holds every release-testing fix, so a diff from it would skip what merged between the old anchor and the tag.

**`stub <version> --dir ... --templates ... [--anchor <sha> --since <sha>]`** (extended). With `--anchor` it writes `anchor_kind: commit`, `anchor_commit: <sha>` and `since`; `tag` stays `<version>` (the stub already writes it without checking that a tag exists, `RESOLVE:572`). Without `--anchor` it writes `anchor_kind: tag`. On the tag route, when it finds a complete same-version manifest in `--dir` (it then writes the `.new` pair, `RESOLVE:561-567`), it copies that manifest's `anchor_commit` into the new pair (the carry rule, section 6).

**`finish <version> --dir ... --lineage ...`** (extended). Keeps every refusal it has. New refusal `manifest-anchor-dropped`: the pair being finished is a tag-route `.new` pair, a complete manifest with an `anchor_commit` stands beside it, and the new manifest lacks that `anchor_commit`. On the anchor route, `anchor_commit` must be 40 hex characters or the refusal is `manifest-anchor-invalid`.

### 4.3 The drift line

`drift --manifest <path> --head <ref>` prints one summary line, then one line per changed path, and writes nothing:

The base of the list is the docs commit, not the anchor: the sync's own edits are children of the anchor, so a list from the anchor would show the owner the docs update's own output. The script finds the docs commit as the newest non-merge commit that added the manifest path at `<head>` (`git log --no-merges --diff-filter=A --format=%H -1 <head> -- <manifest path>`), and lists `git diff --name-status -M <docs commit> <head>`. The manifest's `anchor_commit` is printed for the owner's information only. What the list shows is everything that reached the candidate after the docs update: release-testing fixes, and development changes merged between the prep commit and the cut that the update never scanned.

- `RESOLVE drift DRIFT_OK manifest=<present|changed> anchor=<sha> docs_commit=<sha> head=<sha> changed=<n> renamed=<n> deleted=<n> code=<n> install=<n> workflows=<n> docs=<n> record=<n>`
- `RESOLVE drift DRIFT_UNKNOWN manifest=<missing|invalid> reason=<manifest-missing|manifest-invalid|no-anchor|no-docs-commit|head-unreadable|unrelated-history>` when it could not compute the paths. This is different from "zero changed paths", which is `DRIFT_OK ... changed=0`.
- `RESOLVE drift PATH <A|M|D|R> <group> <path>` for every changed path (a rename prints `R <group> <old> <new>`), never truncated.

Rules: always computed, never skipped because there were no fixes (the anchor and the staging head differ even with zero fixes). `manifest=` starts the line: `present` when the manifest file at `<head>` exists and holds this anchor; `missing` when it is absent at `<head>` (a fix removed it); `changed` when it exists at `<head>` but differs from the copy in the commit that added it. Groups, tested in this order so an executable under `docs/` is never hidden: `record` (the report, the manifest and `audit.log` of the output folder), `workflows` (`.github/workflows/`), `install` (any `*.sh`, `update.sh`, `install*`, `setup*`, `Dockerfile*`, `docker-compose*`, `Makefile`, the packaging manifests, `deploy/`, `migrations/`), `docs` (`*.md` and `docs/`), `code` (everything else). The group list follows the playbook's discovery globs, so it is a classification, not a limit. The run prints a plain sentence after the lines: the list is a prompt for the owner, not a gate; it cannot name exactly which documented surface a changed path touches, and it lists a fix that carried its doc edit exactly like one that did not.

## 5. Every changed file and the exact change

### 5.1 Post-release

Rule for every row below: tagged-route text stays word for word where a test pins it; new text is added beside it. No new file is added to the skill folder, so the installed-file list pinned in `tests/unit/test_cli_install.py` stays as it is. The installed skill names no literal branch (`test_skill_text_names_no_literal_branch`).

**`src/superclaude/commands/post-release.md`** (the interface)

| Place | Change |
|---|---|
| `:3` description | "Runs AFTER the release step tags a version" becomes "Runs before a version is tagged, anchored on a commit (`/sc:release-prep` starts it itself), or after it is tagged as a repair." |
| `:13-15` Required Input | A release `<version>` and either an existing tag (the repair run) or `--anchor <commit>` (the before-tag run). The sentence "This command runs **after** the release step tags the version" goes. |
| `:23-29` Usage | Two more examples: a before-tag run (`/sc:post-release v1.4.1 --anchor <commit> --output docs/testing/v1.4.1/ --protect CHANGELOG.md,pyproject.toml`) and a drift call (`/sc:post-release drift --manifest docs/testing/v1.4.1/post-release-manifest.json --head <sha>`). |
| `:33-36` Options table | `<version>` row: "A release version (for example `v1.4.1`): an existing tag, unless `--anchor` is given". New rows: `--anchor <commit>`, `--since <commit>`, `--protect <paths>` (one comma-separated value; a path ending in `/` is a folder), `drift` (first word, read only), `--manifest <path>` and `--head <ref>` (both required with `drift`). No `--base` flag is added (`test_post_release_command_has_no_base_flag`). |
| `:44` Behavioral Summary | "anchors every scan to the tagged commit" becomes "anchors every scan to the tagged commit, or to the `--anchor` commit before the tag". Add one sentence: with `--anchor` it runs no install and commits nothing; install proof is release testing's. |
| `:46-48` STOP rules | Also stop, printing usage with no write, for: `drift` without both `--manifest` and `--head`; `--manifest` or `--head` without `drift`; `--anchor`, `--since`, `--protect` or `--output` together with `drift`; an `--anchor` value that is empty. |
| Examples | Add "Before-tag run" and "Drift". |
| `:72-86` Boundaries | Will Not gains: "Print a command for a person to run it: its callers start it themselves." |
| `:88-93` Related Commands | `/sc:release` row: "Has no docs step. Run this only as a repair after the tag". New rows: `/sc:release-prep` ("Runs this command itself, with `--anchor`, before its pull request opens"), `/sc:release-testing` ("Runs the read-only `drift` route at the go decision"). The `Skill sc:post-release-protocol` row stays (`docs/testing/release/G06-pr-git-closeout.md:115` counts that string at least twice in the command). |

**`PR-SKILL`** (`src/superclaude/skills/sc-post-release-protocol/SKILL.md`)

| Place | Change |
|---|---|
| Frontmatter `:5` | `argument-hint` names the new flags and the drift form. `allowed-tools` unchanged (it already has `Task`). |
| `:30-37` Triggers; `:41`, `:57` Purpose | "The release step tags the version ..." becomes "Release prep runs this before the tag, anchored on a commit; after the tag it is the repair run." Reason 1 ("derive the surface from the version's tagged commit") says: from the version's anchor, its tag or the `--anchor` commit. |
| `:69` Files table | The `scripts/resolve.py` row lists `anchor` and `drift` too. |
| Wave 0 (`:79-111`) | New paragraph "Which route": the first word `drift` is the Drift route (below, no waves); `--anchor <commit>` is the anchor route; neither is the tag route. Tag route text is unchanged except the `TAG_MISSING` row (`:93`) and the error row `:346`: both drop "run this after it" and say "A tag run needs the tag. A release that is not tagged yet is started by release prep, which passes `--anchor`." (`test_post_release_contract.py` pins to re-read before editing.) Anchor route: instead of `tag <version>`, call `resolve.py anchor <version> --commit <anchor>` and act on its word: `ANCHOR_OK` continue; `ANCHOR_BAD_REF` STOP (the value is not a commit); `ANCHOR_WRONG_VERSION` STOP (the commit holds another version, give `found=`); `ANCHOR_VERSION_UNKNOWN` continue and record a release-integrity finding. The `:102` WARN bullet keeps its tagged ending ("then continue, anchored to the tag", pinned by `test_warn_line_still_ends_with_the_tag`); a new bullet says that on the anchor route a `failed` lineage or an unknown version is the same kind of WARN, "then continue, anchored to the commit". `:104` baseline call: the diff uses `<prev_base>..<this_ref>`; `FOUND` also carries `anchor_commit=` and `anchor_check=`. |
| Wave 1 (`:115-140`) | Anchor route: step 1 is the `lineage=` of the `anchor` line (no `lineage` call: nothing is fetched by tag); step 2 does not apply; step 3 reads "at the anchor commit, never in the working tree: `git show <anchor>:<path>`, `git ls-tree <anchor>`; no checkout of any kind on this route"; step 4 is already done by `anchor`. Additive mode: the diff base rule of section 4.2 (stored anchor, else tag, else ground-up; `--since` overrides; a missing anchor object means ground-up for that workstream, never a diff from the tag; the baseline manifest's own `updated` and `created` paths and its output folder are left out of the delta, so the previous sync's own edits are not new delta every release). The sentence "never by a manifest's `version` field" (`:104`) stays: the ordering key is still the `tag` field, which the anchor route writes as `<version>`. |
| Wave 2 (`:144-177`) | The `stub` call gets `--anchor <anchor>` and, when given, `--since <commit>` on the anchor route. The RUN header (`:292-302`) gains `anchor_kind:`, `anchor_commit:` and `since:` (`none` when absent); `previous_tag` stays. |
| Wave 3 and 4 (`:181-234`) | New bullet in Wave 3: the `--protect` paths are given to every scanner and writer as read-only: a change one of them needs is a gap entry (workstream, path, why, remedy), never an edit. Wave 4, workstream C on the anchor route: runs no install and no VM; edits install assets and quickstart text that the delta or the scan shows wrong, outside the protected paths (so never the shared install runner or the release-test step files, which sit in a protected folder: a change they need is a gap); reports "install proof owned by release testing, rows U1 to U3 and A1 to A4, which run on the commit that holds these edits" in the report and the manifest note; `c_e2e_result` is `not-applicable` (the four values are unchanged) and the manifest `e2e` block says `ran: false` with that note, so it is never presented as a pass and never a silent `not-applicable`. The playbook's "a change you didn't re-run to green is not done" gets the matching exception. |
| Wave 5 (`:238-256`) | `finish` text: the two new refusals (`manifest-anchor-dropped`, `manifest-anchor-invalid`) join the list at `:252`. Report: the header line and the `Needs the tag:` line of section 6. |
| New section "Drift route" (after Wave 5, before Outputs) | Entry: the first word is `drift`. Run only `resolve.py drift --manifest <path> --head <ref>`, print its lines and the one plain sentence of section 4.3. No wave, no agent, no write, no `audit.log`, no RUN or RESULT block. A `DRIFT_UNKNOWN` line is printed as it is; the route never stops a caller. |
| `:262-267` Outputs | Mentions the anchor route's folder default and that the report names the exact commit scanned. |
| `:340-365` Error table | New rows: `ANCHOR_BAD_REF`, `ANCHOR_WRONG_VERSION` (STOP, nothing written); `ANCHOR_VERSION_UNKNOWN`, lineage `failed` on the anchor (WARN, continue); `anchor_check=OBJECT_MISSING` (that workstream runs ground-up); a protected path needs a change (gap, never an edit); `DRIFT_UNKNOWN` (printed, never stops); `finish` refusals. |
| `:380-406` Boundaries, Guardrails | Will: "Scan the real code at the release tag or, before the tag, at the `--anchor` commit". Will Not: add "Print a command for a person to run it" and "commit, push or open a pull request on the anchor route: the caller's own commit and pull request carry the edits". Branch discipline guardrail: on the anchor route the edits stay in the caller's working tree on the caller's branch. |

**`refs/additive-diff.md`** (68 lines): `:17-18` `<prev_tag>..<this_tag>` becomes `<prev_base>..<this_ref>` and `git show <this_ref>:CHANGELOG.md`; new short section "Diff base" (the order of section 4.2 and the subtraction of the baseline's own outputs); `:46` the install condition reads "in the diff"; `:58-59` reconcile adds `anchor_kind`, `anchor_commit` (the anchor route stores the commit scanned; the tag route carries a stored one) and `since`.

**`refs/workstream-playbook.md`** (108 lines): `:25` "(additive mode) the `<prev_tag>..<this_tag>` code diff" becomes "the diff from the diff base to the scanned ref"; `:95` "from the tag/build" gets "on the anchor route there is no run: see SKILL.md Wave 4"; `:102` "a change you didn't re-run to green is not done" gets "on the anchor route the change is handed to release testing's install rows, and the report says so". `golden-rule-evidence.md` and `fan-out-pattern.md` need no change (read both; recheck at build).

**`templates/post-release-manifest.json` and `templates/post-release-report.md`**: section 6.

**`scripts/resolve.py`**: the subcommands of section 4.2 and 4.3 and these implementation facts: new `cmd_anchor`, `cmd_drift`; `cmd_baseline` adds the two fields from the chosen manifest (`data.get("anchor_commit")`, a 40-hex check, then `git cat-file -e`); `cmd_stub` takes the optional flags `--anchor` and `--since` (the strict `_parse` helper requires every listed flag once, so the optional ones are parsed by a small second loop; unknown flags still exit 2); `cmd_finish` reads the carried anchor from the manifest beside the `.new` pair; the docstring says every call prints one line "except `drift`, which prints a summary line and one line per path"; `COMMANDS` gains `anchor` and `drift`. Python 3.10, standard library only, read-only git verbs, as today.

**`src/superclaude/cli/eval/suites/post_release_command_contract.yaml`**: re-read its cases PRC1, PRC2, PRC4, PRC5 at build time; change a case only if it asserts tag-only text. The literal `<!-- SC:POST-RELEASE:RUN` and `<!-- SC:POST-RELEASE:RESULT` markers stay in the skill.

### 5.2 Release-prep and its script

**`PREP`** (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, 99 lines)

| Place | Change |
|---|---|
| Frontmatter `:4` | `allowed-tools` stays `Read, Write, Edit, Bash, Skill` unless the first build task (section 8) proves prep cannot start post-release's helper agents; then it becomes `Read, Write, Edit, Bash, Skill, Task` and the pin at `tests/skills/test_release_prep_protocol.py:37` follows. If the dry run proves it cannot at all, the build reports BLOCKED and waits; it never falls back to a printed command. |
| `:15` intro | "It edits five files, commits them, runs the docs update through `DOCS_SYNC`, commits what that wrote as a second commit, opens one pull request and stops where the owner has to merge it." |
| `:27-34` call rules | `:32` "Edit and stage only these five paths" gains "The one other edit is the docs update of Wave 2, which leaves these five untouched". `:33` (pr-submit only, `--monitor 3`) unchanged. |
| New section after `:34` | "Shared skill parameters": the table of section 3.1. Outside `## Waves`. |
| Wave 1 (`:42`) | `PREP_IN_PROGRESS` with `state=committed`: run the check of Wave 2 first; a failed leg is STOP `E-CHECK`; a pass goes to the docs update of Wave 2 (no second prep commit). With `state=synced`: run the same check and go to Wave 3. |
| Wave 2 (`:46-54`) | After the commit bullets, six new bullets, written exactly as in section 3 and without naming post-release or a branch: (1) run `propose` again with the Wave 1 arguments; its last line is `PREP_IN_PROGRESS` with `state=committed`, and the `protect:` line above it holds the protect value (a `state=synced` line means skip the rest); (2) set `<anchor>` to the output of `git rev-parse HEAD` and run `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool, which is the sync's standing authorization to edit files, with nothing printed for a person; read back only `status` and `report_path`; `failed` or no result is STOP `E-SYNC`; (3) run `git diff --quiet HEAD -- <the five paths>`; a nonzero exit is STOP `E-PROTECT`, tree left as it is, no restore; (4) stage with `git add -- <paths>` (the paths `git status --porcelain --untracked-files=all` lists except those under `.dev/`), run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base> --docs`; `CHECK_FAILED` is STOP `E-PROTECT` naming the leg and the report path, with no repair; (5) commit with `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`; an error, or a hook that changed files, is STOP `E-DOCS-COMMIT`; (6) run `propose` again with the Wave 1 arguments: a `REFUSED` line (the moved-changelog refusal of script change 6, or any other) is printed as the result and nothing is pushed; `state=synced` goes on to Wave 3. Exit: HEAD holds the prep commit and the docs commit. |
| Wave 3 (`:55-56`), Wave 4 (`:57-58`) | Unchanged. The pull request carries both commits; its title stays `chore(release): prepare X.Y.Z`. |
| `:60-62` Return contract | Unchanged. |
| `:66-82` Error table | New rows for `E-SYNC`, `E-PROTECT`, `E-DOCS-COMMIT`; `PREP_IN_PROGRESS` with `state=synced` ("not a stop: run the check, go to Wave 3"); the `E-COMMIT` row says "no prep commit exists"; the `E-SUBMIT` row's "the commit stays" becomes "both commits stay". |
| `:84-99` Will Do, Will Not Do | Will Do: "Run the docs update once, through `DOCS_SYNC`, after the prep commit and before the pull request, and commit what it wrote as a second commit." Will Not Do: `:95` becomes "Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run in place of `DOCS_SYNC`." `:98` becomes "Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and leaves the five untouched." |

The text keeps the pins it can keep: no `integration` or `master` word; only the two source paths `src/superclaude/__init__.py` and `src/superclaude/cli/install_retired_data.py`; no em or en dash; no `git push|merge|tag`; check before stage before commit; the first stage line is the five-path line; the first commit line is the prep commit.

**`refs/prep-items.md`** (69 lines): the `scope` paragraph (`:67-69`) gains the two new readings (the staged paths of the `--docs` check, and the docs commit's paths after the merge); "Not repairable by an edit" stays true. A new sentence under Part 2: with `--docs`, a failing leg is never repaired by prep; it stops with `E-PROTECT`. The nine-leg count stays nine.

**`src/superclaude/commands/release-prep.md`** (80 lines): `:14` and the Outputs paragraph mention the docs update and the second commit; `:40-50` the Outputs paragraph says the `state` field of the `PREP_IN_PROGRESS` line is `committed` or `synced`, and the code list gains the three new codes with one line each; `:53-66` Boundaries equal the skill's bullets, bullet for bullet (`test_boundaries_match_the_skill_will_do_and_will_not_do`); `:75-80` Related Commands: `/sc:release` ("Merges to the release branch and tags. It has no docs step") and `/sc:post-release` ("The docs update this command runs itself before its pull request; alone it is only the repair after the tag") become two rows. No new flag: `argument-hint` stays `[X.Y.Z] [--pr <n>]`. There is no switch to skip the sync (a parameter swaps the skill; it does not turn the step off).

**`scripts/release_prep.py`** (999 lines; stays read-only: the same git read verbs, the one fetch, the two `gh` reads, the generator with `--check`). Seven changes, each with a test (section 7):

1. **Constants.** `DOCS_TITLE_PREFIX = "docs(release): sync the docs of "`; `PROTECTED_DIRS = ("src/", "tests/", ".github/", "plugins/", "scripts/", "docs/testing/release/", ".dev/")` (the last-but-one holds the shared install runner `e2e-install.sh` and the release-testing step files: the sync must not edit the proof runner in the commit the proof runs from; a change the runner needs is a gap); a helper `_docs_ok(path)` is true when the path starts with none of `PROTECTED_DIRS`. A `docs(release)` commit title for another version never matches.
2. **State `synced` and the `protect:` line.** After `_committed` is true, `propose` reads `git log --first-parent --format=%s origin/<base>..HEAD` (verb `log`, already allowed). A subject equal to `DOCS_TITLE_PREFIX + version` means the docs commit exists: the line is `PREP_IN_PROGRESS version=... base=... state=synced`. Bound to this branch because it reads only the commits not on the development tip: a manifest left by a dropped candidate cannot make it true. Otherwise `state=committed`. With `state=committed` the script also prints, on a line ABOVE the last line (lines above it are evidence; the last-line shape and `test_state_committed_after_the_first_prep_commit`, which asserts the line begins `RELEASE_PREP PREP_IN_PROGRESS version=6.2.0 base=<DEV> state=committed next: `, stay as they are), the line `protect: <comma list>` = the four `PREP_PATHS`, the notes page of the version, then `PROTECTED_DIRS`. The next text of the `committed` line says the docs update comes next; of the `synced` line, that the pull request comes next. A failed log read is `git_failed`.
3. **A bounded dirty rule for a resume.** `_dirty(status, version, resume=False)`: with `resume` true a path passes when `_docs_ok(path)` holds, in addition to today's allowed set. `resume` is true only when HEAD holds the prep (the three reads of `_committed` against HEAD: the version in `pyproject.toml`, the `## [X.Y.Z]` heading, the notes page) and the docs commit does not exist yet. So a leftover of an interrupted sync is accepted exactly when it is a docs-scope path in an unfinished docs update; a prep path is still checked by `_committed` (it turns `state` back to uncommitted), and a path in a protected folder is still `dirty`. Once the docs commit exists the rule is today's.
4. **`check X.Y.Z --base REF --docs`.** New flag, refused with `--pr` (usage error, exit 2) and with no version. It changes two things (the `--base` the skill passes is ignored for the `entries_kept` leg when `--docs` is given; a failed `merge-base` read fails that leg with "the branch point could not be read", never a fallback to the moving tip). First, the base of the `entries_kept` leg: the changelog is read at the branch point, `git merge-base origin/<base> HEAD` (verb `merge-base`, already allowed), not at the moving development tip, so a line that development gained during a long sync is never owed by this branch (without this, a normal release with one new changelog line on development would fail the check with a code that names a protected-file change that did not happen). Second, the scope leg: the staged paths must each be a task path or pass `_docs_ok`, and none may be a prep path or the notes page ("the docs commit must not change it"). The other eight legs read the working tree as they do today; `entries_kept` is the proof that no carried changelog line was reworded.
5. **The `--pr` scope leg accepts the docs commit's paths.** In `--pr` mode the script reads the commits of the pull request, `git log --no-merges --format=%H%x09%s <merge>^1..<merge>^2`, takes those whose subject is `DOCS_TITLE_PREFIX + version`, and reads each one's paths with `git diff --name-only --no-renames <sha>^ <sha>`. A path passes when it is a prep path, the notes page, a task path, or a path some docs commit changed and `_docs_ok` holds, whoever else changed it too (a review fix on a file the sync wrote must not fail a check that prep cannot repair after the merge). Any other path fails as today; a path the docs commit changed inside a protected folder fails and says so. The detail line says how many docs paths passed. A failed read of the commit list is a failed leg ("could not be read"), never a pass. `test_a_merge_that_touched_a_sixth_path_fails_the_scope_leg_on_pr` stays true: with no docs commit the allowance is empty.
6. **Resume when development moved.** In `_tree_step`, the `not_from_development` refusal (`RP:510-518`) is kept as it is when HEAD does not hold the prep. When HEAD holds the prep (`state` committed or synced), the refusal applies only if `git diff --name-only $(merge-base) origin/<development> -- CHANGELOG.md` lists the file; its `next:` sentence is the one of section 3.4 (merge development into the prep branch by hand, never a rebase). Any other development change no longer blocks a rerun.
7. **Texts.** The module docstring (`:1-20`), the `_leg_scope` docstring (`:806-807`), the `check` help (`:986`) and the `PREP_IN_PROGRESS` shape in the docstring (`:16-17`) say what the new field, state and flag mean. The last-line shape test (`SHAPE`) gains `state=committed|synced`; the `protect:` line is above the last line, so the shape has no new field for it.

What stays unchanged in the script: the eight other legs, `_tree_step` order, the refusal tokens, `PREP_MERGED`'s `next: /sc:release-testing --commit <sha>` (the merge commit now carries the docs), and the read-only rule (`_allowed`, `GIT_READS`).

### 5.3 Release-testing

Release testing changes in two places. The catalogue, `record.sh`, `promote.sh`, `file-tests.sh` and the HANDOFF block (`RT/refs/run.md:64-85`) do not change. `promote.sh` is not touched: the optional promotion refusal of the brainstorm (a candidate with no finished sync) is not built, because a docs commit is part of the prep pull request now and the owner's go sees the drift list.

| File | Change |
|---|---|
| `RT/refs/fix.md` `:14` and `:16-20` | One new bullet under "What the fix agent does", next to the changelog-line bullet: "When the fix changes a documented surface (a flag, a command, a default, an install or update step), it searches the related references and edits every user or technical doc and install doc that states it, inside the same pull request. When the fix has no doc effect, it says so in the pull request. It never runs the docs update command (`WORKER-CONTRACT.md:24`)." The fix brief line (`:14`, "names the three rules below in plain words") becomes "names the four rules below in plain words". |
| `RT/refs/run.md` `:39` | "with its changelog line placed as `refs/fix.md` says" becomes "with its changelog line and its doc edit placed as `refs/fix.md` says". |
| `RT/SKILL.md` new section after `:49` | "Shared skill parameters", one row: `DOCS_DRIFT`, default `/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>`, meaning "the read-only command Wave 4 runs through the Skill tool before the go question". Outside `## Waves`. `<40-hex>` and `X.Y.Z` come from the `head=` and `version=` of the `BUILD` line of `record.sh build`. |
| `RT/SKILL.md` Wave 4 `:73` and the `VERDICT` reaction `:96` | After `record.sh build` and before the go question, run `DOCS_DRIFT` once through the Skill tool (after `git fetch --no-tags origin` of the staging branch, which `record.sh build` already does). Show its lines in the go message under the heading "Files changed since the docs update", grouped as the command printed them, with the plain sentence "this is a prompt for you, not a gate". It never stops the run, never changes the verdict (the verdict comes from the rows only, `RT/refs/record.md:42`), and is run again only after an `ESCALATE`. When the command is missing, prints `DRIFT_UNKNOWN`, or the head is not local, say so in one line and ask the go as usual. |
| `RT/SKILL.md` error table, Will Do, Will Not Do | One row: "`DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the go is asked as usual | No". Will Do: "Run `DOCS_DRIFT` once before go or no-go and show its list". Will Not Do: "Run a docs update, or print a command for a person to run one". |
| `RT/SKILL.md` Waves table row 4 (`:61`) | The Commands cell adds `DOCS_DRIFT` before `record.sh post`. The test that pins the slash commands of the Waves (read `test_release_testing_protocol.py` before editing) keeps them to the parameter names. |
| `src/superclaude/commands/release-testing.md` | `:19` Records bullet: "...asks the owner for go or no-go (with the read-only list of files changed since the docs update), posts it...". Related Commands gains a `/sc:post-release` row: "Runs its read-only `drift` route at the go decision". |

What a fix triggers (the table of the brainstorm, kept): a fix that changes code with no documented surface records "no doc effect" in its pull request; a fix that changes a documented surface edits the doc inside its pull request; a fix that changes an install or deploy script edits the install doc in the same pull request, and rows U1 to U3, A1 to A4 (the `**` rows) and G18 rerun on the new head anyway. No extra pass, no extra approval. Known limit, stated in the fix rule's own test and in the drift sentence: nothing checks that a fix agent followed the rule, and the drift list cannot tell a fix that carried its doc from one that did not.

### 5.4 Release

`scripts/release.sh` does not change. The skill, command and template stop naming the post-release command in the result block.

| File | Change |
|---|---|
| `REL/templates/result.md` `:30` | `next: /sc:post-release vX.Y.Z` becomes `next: none` on `complete`. Re-read the template's header comment (`:1`) for any sentence naming the post-release line. |
| `REL/SKILL.md` `:137` | "because the hand-off to post-release reads it" is reworded to the reason that stays true (the merge commit is the identity of what was released), since there is no hand-off any more. |
| `REL/SKILL.md` `:54`, `:119`, `:124` | `:54` ("its `next` is `/sc:post-release vX.Y.Z` only when the status is `complete`") and `:119` (`complete` ... `next: /sc:post-release vX.Y.Z`) say `next: none` for `complete`; `:124` ("`next` is the post-release line only when the status is `complete`") says "`next` says what is left or why the run ended; on `complete` it is `none`". `:54` ends "This skill does not run post-release." and Will Not `:184` (run the post-release command) stay, so a docs step can never appear in release. |
| `src/superclaude/commands/release.md` `:20`, `:59`, `:90` | The same three sentences, and the Related Commands row (`:90`) becomes "`/sc:post-release` | Has no part in a release; it only repairs the docs after a tag". `:73` ("Run `/sc:post-release`, or touch the Coder bump pull request") stays. |
| `docs/user-guide/commands.md` `:521`, `:525`, `:534` | `:521` ("a finished run ends with `next: /sc:post-release vX.Y.Z`. From 6.4.1 `next` is the post-release line only when the status is `complete`") says a finished run ends with `next: none`; the 6.4.1 sentence is history and is reworded as "before this change". `:525` and `:534` keep their statements (release never runs it). Re-read the section before editing. |

No sentence says "the docs were synced before the cut; run the post-release command only to repair": a result that names the command for a person to run would be the printed command the owner rejected, even as a repair. The repair path lives in the release page (Step 6) and in the post-release command's own page, not in a result block.

### 5.5 The release page, the other pages and the routing guide

**`docs/developer-guide/release-procedure.md`** (279 lines; `tests/docs/test_release_procedure.py` pins the contents list, the nine H2 sections, and the Step 6 commands `git switch -c post-release-vX.Y.Z origin/<development>` and `/sc:post-release vX.Y.Z`, `:69-71` of the test)

| Place | Change |
|---|---|
| `:3` and `:23` | "and the post-release follow-through", "followed by `/sc:post-release`" become "and the docs update that release prep runs before the pull request opens; `/sc:post-release` stays only as the repair after the tag". |
| `:42` Step 2 lead | The prep pull request "carries the version bump, the changelog cut, the release notes and the docs update, as a second commit". |
| `:67` Step 2 item 6 | "nine legs" stays nine. The `scope` sentence gains: before the docs commit the check runs with `--docs` and the scope leg reads the staged docs paths; after the merge it also accepts the paths the docs commit changed; paths in a product-code folder never pass. |
| New text inside item 6, after the commit lines (`:81`) | A short paragraph "The docs update": the skill runs it itself through the `DOCS_SYNC` setting after the prep commit, then checks its five files are byte for byte unchanged, stages the docs, runs `check ... --docs`, and makes the second commit `docs(release): sync the docs of X.Y.Z`. The page gives no by-hand line for the docs update itself: it is the skill's step, and a release prepped without it is the case Step 6 repairs after the tag. No new item number, so the skill's "Step 2 items 1 to 6" (`PREP:31`) stays valid. |
| `:97` | "Prep stops here" gains: the pull request carries both commits; changes merged into development after the prep merge are not in the docs update, and the next release's update, which starts from the stored anchor, covers them. |
| `:245-262` Step 6 | Keeps its title and both pinned commands. Becomes "the repair path": for a release prepped without the docs update, or docs that drifted. Drops "It runs only after the tag exists" and keeps the sentence that names "the WARN bullet of Wave 0" and the folder `docs/testing/vX.Y.Z/` (`test_step6_names_the_command_output_and_not_the_guides` requires both and forbids the word "guides"; the "line 74" wording is already pinned gone by `test_removed_text_is_gone`), and says: "a repair run keeps the anchor an earlier run stored". Adds one example of the before-tag form, labelled as what prep runs for you. |
| `:278` Sources row | Cites the new options of the command. |

**Other pages:** `docs/developer-guide/release-pipeline.md` `:3`, `:79-80` (the chain drawing now ends at `/sc:release` with `-> next: none`, and a box "docs update, run by release prep before its pull request; drift list at the go decision") and any row in its table of "where a change must be made in several places at once" that names the post-release scan; `docs/developer-guide/documentation-index.md` `:34`, `:120`; `docs/developer-guide/README.md` `:59`; `README.md` `:100` ("followed by `/sc:post-release`"); `docs/user-guide/commands.md` `:89` (the table row: "Sync docs and install surface; run by release prep, or as an after-tag repair"), the `/sc:release-prep` section (`:463-494`: five files and one commit becomes five files, a docs update, two commits), the `/sc:post-release` section (`:607` on: usage, options table, "needs an existing release tag") and the `/sc:release-testing` section (`:777`); `docs/testing/release/G06-pr-git-closeout.md` `:106-119` and `:258-263` (row G06 covers the post-release command and grades a difference between its documented and real command as a Blocking Decision finding, `RT/refs/run.md:16`; it changes in the same pull request as the command, and still counts the `Skill sc:post-release-protocol` string). Not changed: `docs/getting-started/upgrading.md` (its lines describe 6.4.0 and 6.4.1 as shipped), the `docs/testing/v*` records, `docs/designs/sc-release-testing.md` (a dated design), `docs/swarm/post-release-metrics.md`, the release notes of earlier versions.

**Routing guide:** `src/superclaude/core/HOW-WE-WORK.md` `:238`, `:239`, `:306-308`, `:358` (lines that say post-release is "tagged-release follow-through", "runs before `/sc:post-release`" or an existing tag), then the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, then the level-table copy rule of the project `CLAUDE.md` ("Key Documentation Files": copy the guide byte for byte, re-run the level-table copy into `src/superclaude/core/CLAUDE.md`, tests check both). Keep the six case S13 phrases that `tests/core/test_how_we_work_routing_table.py:608-619` and `tests/recommend/test_routing_refresh.py:224-238` pin (read both before editing). Left as they are, `/sc:recommend` and every result block would keep sending people to a post-tag run.

**Changelog:** one `### Changed` entry under `## [Unreleased]` in `CHANGELOG.md` naming `/sc:release-prep`, `/sc:post-release`, `--anchor`, `--protect` and the `drift` route. The release-prep check's `entries_kept` leg reads that section, so the entry is written once, in its final wording, and the existing test that pins the post-release changelog entry (`tests/docs/test_post_release_docs.py:25`) is re-read first.

## 6. Manifest and report changes

**Manifest** (`templates/post-release-manifest.json`; `schema_version` stays 2, the new keys only add, and a manifest without them, such as the 6.4.0 and 6.4.1 ones, is read as "no stored anchor: the diff base is its tag"):

| Key | Anchor run | Tag run (first or repair) |
|---|---|---|
| `tag` | `vX.Y.Z`, as `stub` writes it today (the identity key `baseline` orders by and `finish` checks) | `vX.Y.Z` |
| `anchor_kind` (new) | `commit` | `tag` |
| `anchor_commit` (new) | the 40-hex commit scanned (the prep commit); this is the next run's diff base | the carried `anchor_commit` of a same-version complete manifest if one exists, else `null` |
| `since` (new) | the `--since` commit or `null` | the `--since` commit or `null` |
| `workstreams.C_install_deploy.e2e.note` (new) | "install proof owned by release testing, rows U1 to U3 and A1 to A4, on the commit that holds these edits"; `ran` is `false`, `result` is `not-applicable` | `null` |
| `_comment` | gains one sentence on these keys | |

The carry rule, so a repair run never destroys the anchor: when a tag-route run finds a complete manifest of the same version with an `anchor_commit` (the stub then writes the `.new` pair beside it), `stub` copies that `anchor_commit` into the new pair, and `finish` refuses (`manifest-anchor-dropped`) to replace the old pair with one that lacks it. Without this rule the first repair run after a tag would make the next release diff from the tag, whose tree already holds every release-testing fix, and a doc a fix missed would never heal.

**Report** (`templates/post-release-report.md`; the first line stays the run status):

| Line | Change |
|---|---|
| `:12` `Version / tag` | `Version / anchor: <version> at <anchor_commit> (tag: <tag or "untagged">)`. The `stub` call fills the version, the anchor and the tag word (it fills `<version>` and `<tag>` today). |
| `:13` Baseline | "(last post-released tag)" becomes "(diff base: the stored anchor, `--since`, or the tag)". |
| New line after `:14` | `Needs the tag: <what this run could not prove before a tag exists, or none>`. On the anchor route it names the install by tag name from GitHub, the tag's place on the release branch and the GitHub release page. |
| Workstream C `Result` (`:54`) | Gains the option "n-a: proof owned by release testing (anchor route)". |
| `:81-83` Suggested next step | On the anchor route: "Nothing to run: the caller commits these edits". |

The RUN header gains `anchor_kind`, `anchor_commit`, `since` (values `none` when absent). The RESULT header and the return contract do not change, so a caller still reads only `status` and `report_path`. The report always records the exact commit scanned and separates what this commit proves from what needs a published tag, as the issue's second acceptance item asks.

## 7. Tests: every one to add or change, each failing first

Rules for every test below: a test of new behavior fails first on today's code (the build runs it before the change and records the failure); a guard that must keep passing (for example "the script still refuses every write verb", "every earlier `finish` refusal still holds", the `log` and `diff` forms of `_allowed`) is a regression guard, is labelled as one in the pull request, and is not recorded as failing first; it reads only files tracked in the pull request (never `.dev/`); it adds no size or file-count limit; a test that pins old wording changes deliberately with the new contract, and the change is named in the pull request. The text tests are pins on what a reader of the skill is told; the behavior tests run the real scripts against real temporary git repositories (the existing style of `tests/skills/test_post_release_resolve.py`) or the fake world of `tests/release_prep/conftest.py`.

### 7.1 New test files and cases

**`tests/skills/test_release_prep_runs_post_release.py`** (text contract across the four skills; each case fails today)

1. The prep skill has a "Shared skill parameters" section with `DOCS_SYNC` default `/sc:post-release` and `DOCS_SYNC_ARGS`; the section is outside `## Waves`. (Today: no section.)
2. The Waves name `DOCS_SYNC` and `DOCS_SYNC_ARGS` and never name post-release, `--anchor` or any workstream, manifest field, audit log, baseline or install class. (Passes only after the build adds the lines; guards the nesting rule.)
3. In the Waves, the order is: the prep commit line, then `DOCS_SYNC`, then the byte-diff line, then the docs stage line, then the `--docs` check, then the docs commit line, then Wave 3's pull request. (Today: none of them exists.)
4. The prep skill and command list `E-SYNC`, `E-PROTECT`, `E-DOCS-COMMIT` with the same sentences, and each stop's `next:` names the report path or "no report was written".
5. Will Not Do of prep no longer bans post-release and forbids printing a command for a person; Will Do names the docs update. (Today: the opposite.)
6. No installed skill or command text prints a post-release command for a person: the result template of release no longer holds `next: /sc:post-release`; the prep skill, the release-testing skill and the release skill hold the string `/sc:post-release` only inside their parameter section or in a Will Not line, never as a `next:` value. (Today: release's template has it.)
7. The post-release command's options table names `--anchor`, `--since`, `--protect`, `drift`, `--manifest`, `--head`, and has no `--base`.
8. The release-testing skill has `DOCS_DRIFT` with its default, outside `## Waves`, and Wave 4 runs it before the go question and says "prompt for you, not a gate"; `refs/fix.md` holds the doc-edit rule and says "four rules".
9. Parity: every folder in `PROTECTED_DIRS` of the script is a folder the script prints on its `protect:` line (a test of the script's own output, section 7.2), and the post-release command text says a path ending in `/` is a folder. (The skill holds no path list of its own.)

**`tests/release_prep/test_docs_sync.py`** (script behavior, fake world)

1. `propose X.Y.Z` with HEAD holding the prep and no docs commit prints `state=committed` and, above the last line, a `protect:` line equal to the four prep paths, the notes page, then the seven folders. (Today: no `protect:` line.)
2. With a first-parent commit `docs(release): sync the docs of X.Y.Z` between `origin/<development>` and HEAD the line is `state=synced` and there is no `protect:` line; a docs commit of another version does not count; a docs commit that is only on `origin/<development>` does not count.
3. A failed `git log` read is the refusal `git_failed`, not a clean result.
4. Resume rule: after the prep commit, a modified tracked file `docs/user-guide/x.md` and an untracked `docs/testing/vX.Y.Z/post-release-report.md` are not `dirty` while no docs commit exists; the same files are `dirty` once the docs commit exists; a modified `src/superclaude/cli/x.py` is `dirty` in both cases; a modified prep path turns `state` back to uncommitted as today.
5. `check X.Y.Z --base REF --docs`: staged paths under `docs/` pass the scope leg; a staged `src/...`, `tests/...`, `.github/...`, `plugins/...`, `scripts/...` or `.dev/...` (not `.dev/tasks/`) path fails and is named; a staged prep path fails with "the docs commit must not change it"; staged task files pass. `--docs` with `--pr`, or with no version, exits 2.
6. `check --pr N` with a docs commit among the pull request's commits: its docs paths pass; a path changed by both the docs commit and a later review-fix commit passes (the overlap rule); a path changed by another commit and not by the docs commit fails; a docs commit path inside a protected folder fails and says so; with no docs commit the old failure holds; an unreadable commit list fails the leg.
7. The after-sync check reads a stable base: with the prep commit made and `origin/<development>` gaining a commit that adds a line under `[Unreleased]` afterwards, `check X.Y.Z --base origin/<development> --docs` passes `entries_kept` (it reads the branch point's changelog); a prep branch that really lost or reworded a carried line still fails it. (Today: no `--docs`; the same check against the moving tip fails.)
8. Resume when development moved: with the prep committed and development ahead by a commit that does not touch `CHANGELOG.md`, `propose` does not refuse `not_from_development`; when that commit touches `CHANGELOG.md` it refuses with the merge-by-hand sentence; with no prep commit it refuses as today.
9. The late refusal: with the docs commit made (`state=synced`) and development having changed `CHANGELOG.md` afterwards, `propose` refuses `not_from_development`, which is what Wave 2's last bullet prints before anything is pushed.
10. The module stays read-only (regression guard): `_allowed` accepts the new `log` and `diff` forms and still rejects every write verb (`tests/release_prep/test_script_rules.py` covers the whole script).

**`tests/skills/test_post_release_anchor.py`** (the helper script on real repositories)

1. `anchor` on an untagged commit whose `pyproject.toml` holds the version: `ANCHOR_OK`, `lineage=passed` when the commit contains the remote tip, `failed` when the commit's history lacks the default branch tip, `unverified` when the fetch fails or the answer is the offline fallback. (Today: no `anchor` subcommand, exit 2.)
2. A ref that is not a commit: `ANCHOR_BAD_REF`; a commit holding another version: `ANCHOR_WRONG_VERSION found=<v>`; a commit with no package metadata: `ANCHOR_VERSION_UNKNOWN`; the same for `package.json` and `Cargo.toml`.
3. `baseline`: a complete manifest with a valid `anchor_commit` prints `anchor_commit=` and `anchor_check=OBJECT_OK`; one whose object is missing prints `OBJECT_MISSING`; a manifest without the key prints neither and the tag fallback of today is unchanged (so the 6.4.0 and 6.4.1 manifests still work).
4. `stub --anchor <sha> --since <sha>` writes `anchor_kind: commit`, `anchor_commit`, `since`, `tag: <version>` before any tag exists; `stub` without `--anchor` writes `anchor_kind: tag`; the tag-route stub beside a complete same-version manifest with an anchor copies it.
5. `finish`: refuses `manifest-anchor-dropped` when a tag-route `.new` pair lacks the anchor of the pair beside it; refuses `manifest-anchor-invalid` for an anchor that is not 40 hex; every earlier refusal still holds; an anchor-route manifest with `tag == version` finishes `DONE`.
6. `drift`: the list is the diff from the docs commit (the commit that added the manifest) to the head, so the docs commit's own edits are not in it while a later fix's edit is; zero changed paths is `DRIFT_OK changed=0`; `no-docs-commit` when no commit added the manifest; a missing, invalid or anchor-less manifest and an unrelated history are `DRIFT_UNKNOWN` with the reason; a path list that keeps renames and deletions and is never truncated (a list of many paths prints every one); the group order puts an executable under `docs/` in `install`, not `docs`; `manifest=missing` when a later commit removed the file and `changed` when a later commit edited it; the command writes nothing (the working tree and the refs are the same before and after).

### 7.2 Existing tests that change (read each before editing)

| Test file | What changes, and why |
|---|---|
| `tests/skills/test_release_prep_protocol.py` | Stop-code set gains the three codes (`:56-70`); `:37` allowed-tools (only if the dry run adds `Task`); the Waves-slash-command test stays true; the stage/commit pins (`:73-95`) stay true because the new git lines come after the prep lines; the "no other source path" test stays true because the skill types no path list. |
| `tests/skills/test_release_prep_recovery.py` | `pinned_lines()` expects exactly three pins (`["git add", "git commit", "git commit"]`): it learns the docs stage and docs commit pins (five); the Wave 1 routing pins (`:280-307`) now say `state=committed` goes to the docs update and `state=synced` to Wave 3; the `E-COMMIT` row pin changes with the text. |
| `tests/commands/test_release_prep_command.py` | The code list, the Will Do and Will Not bullets (must equal the skill's), the related-commands row. |
| `tests/skills/test_worker_contract.py` | New `never-worker` rows keyed by the exact text of the two new typed git lines of the prep skill (`git add`, `git commit`); the post-release rows keyed by exact lines (`git worktree add+git worktree remove` at the Wave 1 anchor paragraph and the `git add` guardrail) are kept true by leaving those two lines word for word and putting every new sentence on new lines, so no key changes. |
| `tests/release_prep/test_script_rules.py` | `SHAPE` allows `state=committed|synced`; the table of states adds `synced`. |
| `tests/release_prep/test_propose.py` | The `state=committed` pins stay; the `protect:` line is above the last line, so the `startswith` pin at `:303-305` stays; read first. |
| `tests/release_prep/test_check.py` | `test_a_merge_that_touched_a_sixth_path_fails_the_scope_leg_on_pr` stays; the nine-leg pin stays. |
| `tests/release_prep/test_parity.py` | Reads the role-name copy only; no change expected, read to be sure. |
| `tests/skills/test_post_release_base_branch.py` | `test_warn_line_still_ends_with_the_tag`, the no-literal-branch test and the no-`--base` test stay true. The comment of `test_post_release_command_has_no_base_flag` ("takes no new flag") is reworded. |
| `tests/skills/test_post_release_contract.py` | Pins on the tag route stay; add pins for the anchor route text, the Drift route section, the protect rule, the C-route sentence, the new refusals, the RUN header fields. The `TAG_MISSING` row pin changes deliberately with its new sentence. |
| `tests/skills/test_post_release_resolve.py`, `test_post_release_manifest.py`, `post_release_fixtures.py` | Template keys (the new ones), `stub` and `finish` behavior above; the fixture template gains the keys. |
| `tests/commands/test_post_release_command.py` | Options table, Related Commands rows, description, STOP rules. |
| `tests/skills/test_release_protocol.py` (`:3843`, `:3884`, `:4103-4133`), `tests/commands/test_release_command.py` (`:126-132`) | `next` on `complete` is `none`; the `does not run post-release` pin stays. |
| `tests/skills/test_release_testing_protocol.py` | The `refs/fix.md` checks (`:1444-1453`) gain the rule; the Wave 4 pins gain the drift step; the Waves slash-command pin keeps the parameter names only; its "no cap" guards (`:296-360`) are respected: no size argument either way. |
| `tests/docs/test_release_procedure.py` | Keeps the Step 6 commands; adds: Step 2 says the prep pull request carries the docs update; the page no longer says a release is "followed by `/sc:post-release`". |
| `tests/docs/test_post_release_docs.py` | The user-guide section and the changelog entry pins (`:25`, `:31`, `:83-84`) are re-read; the section describes the new options. |
| `tests/core/test_how_we_work_routing_table.py:608-619`, `tests/recommend/test_routing_refresh.py:224-238` | The six case S13 phrases stay present in the reworded routing text. |
| `tests/unit/test_cli_install.py` | No change (no file added). |

### 7.3 Gates at the end of the build

`uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v` and the new files; `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` (skips reported, never called a real install proof); `make test`; `make lint`; `make sync-dev` then `make verify-sync` (never stage `.claude/`); `make verify-deps`; `make lint-architecture`; `git diff --check`. Any full-suite failure is compared with a clean checkout of `origin/integration` made with `git worktree add` under a `mktemp -d` folder.

## 8. The dry run and the proof plan

### 8.1 Task 1 of the build: the dry run (before any file is edited)

Question: can release-prep start post-release's helper agents (scanners, a consolidator, writers) when it calls post-release from inside its own run? Today prep's `allowed-tools` has no `Task` (`PREP:4`), and post-release's own line has it (`PR-SKILL:4`).

Method, run by the top-level build session, which can start agents, in a scratch clone (`git clone --local` of this worktree into a `mktemp -d` folder; nothing is pushed; no real release data is touched):

1. Load the prep skill through the Skill tool (so its `allowed-tools` line is the one in force), then load the post-release skill through the Skill tool from inside that run, the way the nested call will.
2. From inside that run start, in one message, two read-only scanner agents (one `audit-scanner`, one `general-purpose` told to read only) that each read one named file of the scratch clone and return one fact from it, and one writer agent (`general-purpose`) that edits one named scratch file in the clone.
3. Read the two facts and the edited file back from disk.

Verdict, written to `.dev/issues/1374/progress.md` with the evidence (the agents' returned lines, the edited file's diff):

- PASS: all three agents started and returned, and the edit is on disk. Prep's `allowed-tools` stays.
- FAIL then PASS: the agents did not start; add `Task` to prep's `allowed-tools` (and the pin that reads it), repeat the dry run, and it passes. The change goes into the prep skill task of the plan.
- FAIL after adding `Task`: write the exact error and the evidence to `progress.md`, print `BLOCKED: <evidence>` on screen, and wait for the coordinator. Never fall back to a printed command.
- VOID: the session itself cannot start agents for a reason unrelated to prep (record it; it is not a pass).

The dry run proves that agents can start from inside prep. It does not prove the whole nested chain: that is the model run of stage 6 (section 8.2).

### 8.2 What is not proven yet and how the build proves it

| Claim | Proof in the build | Proof after the merge |
|---|---|---|
| Prep can start post-release's helper agents from inside its own run | Task 1 above | The scratch run below |
| The anchor route accepts an untagged commit, reports the exact commit, stops on a wrong version or a non-commit | Real-repository tests of `resolve.py anchor`, `stub`, `finish` (section 7.1) | |
| Prep stops with a named code and pushes nothing when the sync fails; a rerun resumes; a protected-file change is caught; the docs commit is made once | Fake-world tests of the script (7.1), text pins of the skill (7.1), and a scripted dry exercise in a scratch clone of the byte diff, the `--docs` check and the pathspec commit | |
| The docs reach the pull request and release testing tests them | | The model-run `/sc:release-prep` on a scratch repository with an untagged test version: the nested docs update completes before the prep stop, the report names the commit scanned, and the prep pull request holds both commits |
| Real install proof | Not claimed. `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` runs the existing stand-in tests (skips reported). `bash docs/testing/release/e2e-install.sh --scenario U1 --candidate <sha> --dry-run` may be shown, and a dry run is never called install evidence. | Release testing's own rows U1 to U3 and A1 to A4, on the real candidate, are the proof of record |
| How long a nested run takes, and whether a normal permission mode prompts during the nested edits | Unknown; recorded as a risk | The scratch run records the time and any prompt |

The scratch run is stage 6 of the brief: a model-run `/sc:release-prep` on a scratch repository with an untagged test version, after the pull request merges. Its record goes to `.dev/issues/1374/progress.md` and a comment on the issue.

## 9. Rollback

Revert the feature pull request through a pull request into development. That restores, together: the prep skill, command and script (no `DOCS_SYNC`, no `state=synced`, no `--docs`, the old scope leg); the post-release command, skill, helper script, refs and templates (tag route only); release's `next: /sc:post-release vX.Y.Z`; release testing's skill and fix ref; the page and the routing guide; and the tests that pin them.

What the revert leaves alone, on purpose: existing tags and historical release evidence; the manifests and docs commits of any release already prepped with the new flow (the new manifest keys only add, and an older reader ignores them, so a manifest with an anchor is still a valid baseline for the old code, which uses its tag); and any prep pull request already open (it keeps its two commits; the old scope leg would then refuse it at the check after the merge, so a prep opened under the new flow is finished or closed before the revert merges). No data migration is needed.

## 10. Acceptance mapping and decisions taken

### 10.1 Acceptance criteria of the issue, and where each is answered

| Acceptance criterion (shortened) | Answered in |
|---|---|
| Prep invokes the update work before the release pull request is merged; the docs reach development in time | Sections 1, 2 (steps 3 to 9), 5.2 |
| A version with no tag is accepted with the chosen anchor; the report records the exact commit and separates what needs a tag | Sections 4.1, 4.2 (`anchor`), 6 (`Needs the tag:`) |
| User docs, technical docs and install and deploy scripts are covered; real install evidence only when it proves the candidate; a dry run is never an install pass | Sections 4.1 (no install on the anchor route), 5.1 (workstream C text), 6 (`e2e.note`), 8.2 |
| What stays, changes or is cut in prep including its script checks; the standalone command's future; remaining after-tag work; how the docs land | Sections 5.2 (the six script changes; the eight other legs stay), 1 (decision 12), 2 (step 16) |
| Step 2 and Step 6 and the handoffs to release and release testing, with no copy of `docs/testing/release/e2e-install.sh` | Sections 5.3, 5.4, 5.5 |
| Nested skill choices go through shared parameters with defaults | Sections 3.1 (`DOCS_SYNC`, `DOCS_SYNC_ARGS`), 5.3 (`DOCS_DRIFT`) |
| No skill prints a command for a person to run post-release | Sections 1, 3, 5.4 (`next: none`); the text test of 7.1 item 6 |
| Post-release has the before-tag anchored mode, the starting-commit option and the read-only drift mode; release testing runs drift itself; a fix carries its doc edit; release's result no longer ends with the post-release line | Sections 4, 5.3, 5.4 |
| The focused tests and regression gates pass, including a test that fails on today's tag-only behavior | Section 7 (every case fails first) |

### 10.2 Decisions taken without asking (each can be flipped; the right column says what flipping it changes)

| # | Decision | If flipped |
|---|---|---|
| D1 | The manifest `tag` stays `vX.Y.Z` on the anchor route (ordering key and `finish` check unchanged). | `tag: null` would make `_classify` skip the manifest (`no_tag`) and change the baseline code. |
| D2 | `partial` counts as finished; only `failed` or no result stops prep. | Stopping on `partial` would block a release on any honest gap. |
| D3 | The install result on the anchor route is `not-applicable` plus a note (`e2e.note`, report line); the four `c_e2e_result` values and the return contract do not change. | A fifth value changes the contract and its tests. |
| D4 | `--protect` carries prep's five files and seven folders (product code, tests, CI workflows, the plugin copy, scripts, the shared install runner and release-test step files, the work folder), and the list comes from the script's `protect:` line, so the skill holds no path list. | Five files only: a sync that edits product code then fails the `--docs` scope check with `E-PROTECT` instead of recording a gap. |
| D5 | A bounded resume rule in `_dirty` (docs-scope paths while HEAD holds the prep and no docs commit exists). | Strict `_dirty`: after a failed sync the person must discard the sync's files by hand before a rerun. |
| D6 | No hardening of `promote.sh` against a candidate with no finished sync. | A refusal in `promote.sh check` needs the same anchor binding and a way to find the prep commit from a merge on development, which is unproven. |
| D7 | `/sc:release` ends `next: none` on `complete`, with no sentence naming post-release. | A repair sentence would name the command for a person, which the owner rejected. |
| D8 | Drift is a subcommand of the helper script reached through the post-release command's `drift` route and the `DOCS_DRIFT` parameter. | Calling the script from release testing directly would name post-release's internals in release testing. |
| D9 | `--protect` is one comma-separated value; a trailing `/` marks a folder. | A repeated flag is refused by the command's STOP rules today. |
| D10 | No new file in the post-release skill folder and none in the prep folder. | A new file changes the installed-file pin in `tests/unit/test_cli_install.py`. |
| D11 | The docs commit stages the paths `git status --porcelain --untracked-files=all` lists (outside `.dev/`), not the manifest's `updated` and `created` lists. | Reading the manifest would make prep read the callee's insides. |
| D12 | The anchor is `git rev-parse HEAD` at the moment the sync starts: the prep commit in a normal run (the docs update starts only from `state=committed`), or the merge commit above it after a hand merge of development. Post-release itself proves the commit holds the version. | Finding the commit by its subject adds a search with no extra proof. |

## 11. Not proven yet, and risks

Not proven today (the build says so in its report, and none of these is called done):

- **Nested helper agents.** Whether post-release's agents start from inside prep: Task 1 (section 8.1) and the scratch run (8.2). The earlier worker's cheap probe (the Agent tool accepted a read-only start after the prep skill was loaded) is evidence, not proof.
- **Run time and prompts.** How long a nested run takes (the 6.4.0 run took 9028 seconds with the old five-workstream skill; the current three-workstream skill's time is unknown), and whether a normal permission mode asks the person to approve each nested edit. The standing authorization is a skill rule; the harness's permission prompts are not under this change's control.
- **The install of a tag by name.** Nothing proves an install by tag name from GitHub (`e2e-install.sh:266` installs by commit); accepted as a known gap; the report's `Needs the tag:` line says so.
- **Real install evidence for the candidate.** Comes only from release testing's own rows on the real candidate.

Risks and their mitigations:

- **A fix that changed a documented surface without its doc edit** reaches the tag with every gate green: nothing checks the new fix rule. The drift list shows it to the owner at the go decision, the next release's sync starts from the stored anchor and heals it. Nothing in this pipeline sends a docs pull request into staging; if the owner wants a missed doc in this tag, that is the owner's own manual act outside this design, and no skill names it.
- **Code merged into development between the prep commit and the candidate cut** is outside the docs update. The page says so (section 5.5); the next release's sync covers it.
- **A repair run destroying the anchor.** Closed by the carry rule and the `manifest-anchor-dropped` refusal (sections 4.2, 6), with failing-first tests.
- **A rebase or a squash orphaning a stored anchor.** `anchor_check=OBJECT_MISSING` makes that workstream ground-up, which is safe: "a full pass is safe; a skipped delta is a silent gap" (`PR-SKILL:136`).
- **Text-pin coupling.** Many tests pin the lines edited here (section 7.2). The worker-contract table keys every typed git write line by exact text, so every new typed git line of the prep skill needs a row, and every old pinned line is left word for word.
- **Reversal of a one-day-old decision.** A recent change removed the untagged route of post-release and added a test against it (`tests/skills/test_post_release_base_branch.py`). This design adds an explicit, typed `--anchor` input with no prompt and no fuzzy tag match, keeps the old strings, and does not use the word "pre-tag". The owner's reason for the earlier removal is not in the repository (UNVERIFIED); the owner's decision of 16 Dec 2026 supersedes it.
- **A person-run command inside a skill's turn.** Post-release is on the never-as-worker list. The nested call stays inside a person's own session (a person ran prep), which `PR-SKILL:394` names as a supported caller. A governed worker never runs prep or the sync, and the new text says nothing that lets one.

## Revision 1: findings of the first plan review that the new plan must fix

The first plan was reviewed by a three-reviewer panel (blind calibration, adversarial merge, report in the reflect run folder `pre-design-20261217043322`). Four findings were blocking and the rest are listed below. This section is read together with sections 0 to 11 above and where it differs it wins; where the real file differs from a line number above, the real file wins. The new plan fixes the blocking findings in the task they name and does not repeat the other defects.

Blocking findings (each fixed in the task it names):

- B-1 (Task 1). The dry run's verdict and evidence go to `.dev/issues/1374/progress.md` for every outcome (PASS, FAIL-THEN-PASS, FAIL and VOID), as section 8.1 says, and Task 1 may write that one file outside the scratch clone and its artifacts folder; the plan says which single record Task 9 reads. The retry after a FAIL cannot edit "the scratch clone's copy" of the prep skill: the Skill tool loads the installed copy under the user's `~/.claude/skills/` (a worktree has no project `.claude/skills/` copy until `make sync-dev` makes one, and `.claude/*` is gitignored). The dry run therefore first records which copy was in force (a marker line the loaded text holds). It never edits a file under `~/.claude/`. If the loaded copy is the project copy it may add `Task` to that gitignored file for one retry and restore it with `make sync-dev`; if the loaded copy is the installed one and the first run FAILs, the verdict is FAIL, `BLOCKED: <evidence>` is printed and the build waits for the coordinator (no printed-command fallback). Whether `allowed-tools` restricts agent starts at all is UNVERIFIED; the dry run records what it observed.
- B-2 (a new task right after the prep skill task). Section 8.2 requires a scripted dry exercise, in a scratch clone, of the byte diff, the `--docs` check and the pathspec docs commit. The plan has one task for it: in a `git clone --local` clone under `mktemp -d` (origin read only, nothing pushed) make a prep commit, run the byte-diff line, stage one docs edit, run `check X.Y.Z --base origin/<base> --docs`, make the pathspec docs commit, then run `propose` and see `state=synced`; the transcript is saved to `./artifacts/`. The fake-world tests of the script tasks also stub `git log` and `git diff`, not only `merge-base`.
- B-3 (the prep skill task). Wave 1's `state=committed` route runs the plain check, whose scope leg fails any staged path that is not a prep path, the notes page or a task path (`scripts/release_prep.py:813-815` and `:916-917`). After `E-DOCS-COMMIT`, and after `E-PROTECT` from a failed `--docs` check, the docs are still staged, so the rerun the stop sentences promise would stop at `E-CHECK`. Fix: Wave 1's `state=committed` route runs `check X.Y.Z --base origin/<base> --docs` when `git diff --cached --name-only` lists a path other than the five prep paths and `.dev/tasks/` files, and the plain check otherwise. A cross-skill case pins it, and the Wave 1 routing pins of `tests/skills/test_release_prep_recovery.py` change with it. The byte-diff `E-PROTECT` and `E-SYNC` stops leave nothing staged.
- Count check: the merged review counted 4 blocking findings: the progress-file contradiction and the retry on a copy the Skill tool never loads (both in B-1), the missing scratch exercise (B-2), and the rerun that ends at `E-CHECK` (B-3).

Medium and note findings (the new plan fixes each in passing, no extra task):

- The no-dash rule applies to new or edited lines only: untouched lines of the post-release command, skill, refs and templates keep their dashes, and the staging guardrail line (`tests/skills/test_worker_contract.py:3869-3871`) is a worker-contract key kept word for word.
- Task for `scripts/release_prep.py` state and resume: compute the three HEAD reads of `_committed` and the docs-commit state once, before the `_dirty` call at `:503`, and use them for the `resume` argument and for the `:510` refusal, keeping the refusal order. State this in the task body; the `state table` named for `test_script_rules.py` does not exist (only `SHAPE` and `SCENARIOS` change).
- Release testing task: add `DOCS_DRIFT` and `DRIFT_UNKNOWN` to `NOT_OUTPUT` in `tests/skills/test_release_testing_protocol.py` (they are a parameter name and a line of the post-release helper, not of that skill's scripts), and copy the new Will Do and Will Not Do bullets word for word into the Boundaries of `src/superclaude/commands/release-testing.md`. No "Waves slash-command pin" exists in the release-testing tests; case 6 of the cross-skill test file is the real guard.
- A VOID verdict (or a FAIL before `Task` is added) is recorded in progress.md, prints `BLOCKED: <reason>` and the build waits; the prep skill task and every task after it wait for a rerun that returns PASS or FAIL-THEN-PASS.
- Four spec items get an owner and one assertion each: the before-tag example of the release page's Step 6 (or a recorded reason for dropping it); the `next:` wording of the `committed` and `synced` lines of `propose`; the second half of cross-skill case 9 (the post-release command text says a path ending in `/` is a folder); the recheck of `refs/golden-rule-evidence.md` and `refs/fan-out-pattern.md` (the latter at `:36` tells writers to prefer a git worktree per writer, against the rule that edits stay in the caller's working tree).
- The cases `check --docs` with `--pr` and with no version already exit 2 on the unchanged script (argparse rejects the unknown flag and requires the version), so they are labelled regression guards, or assert the new refusal text; the same for the sub-cases that pass on today's code (a modified file under `src/` is dirty in both states; with no prep commit the refusal is as today; with no docs commit `check --pr` behaves as before).
- The final report and the pull request body list what is not proven (nested helper agents beyond the dry run, run time and permission prompts, install by tag name, real install evidence) and record the after-merge model run as a handoff in progress.md, not an action of this build.
- Dependencies: Task 7 depends on Task 1 (nothing is edited before the dry run); the release task depends on the task that creates the cross-skill test file; the cross-skill case 6 needs the prep and release-testing text written first.
- Citation corrections: the `allowed-tools` assert is at `tests/skills/test_release_prep_protocol.py:41`; the three-pin check is `pin_problems` at `tests/skills/test_release_prep_recovery.py:153` (counts also fixed at `:155`, `:187` and `:319`); the release result test asserts a further line at `tests/skills/test_release_protocol.py:4139`; `resolve.py` `emit` prints key=value only, so the drift task prints its `PATH` lines directly, adds a multi-line runner to `tests/skills/post_release_fixtures.py` and lists `anchor` and the new stub flags in the module docstring. In `tests/skills/test_post_release_contract.py` extend the existing "`finish` is refused" error row instead of adding one, write no `|` inside an error-table cell, and keep exactly one line starting `**Output:** resolved tag` and one starting `**Exit criteria:** tag anchored`; the `TAG_MISSING` row pin needs only a new pin that "run this after it" is gone.

Known gaps of the design itself, not of the plan (recorded for the owner, not built): a sync that edits `tests/` is refused while tests pin doc text, and a CI fix under `tests/` fails the Wave 4 scope leg; a hand docs commit with another title makes `state=committed` again.

## Revision 2

- Replaces package: TASK-WF-design-20261217-055724 (archived under .dev/tasks/archive/TASK-WF-design-20261217-055724/)
- Review report: .dev/reflect/rereview-1-20261217/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-design-20261217-060556 (archived under .dev/tasks/archive/TASK-WF-design-20261217-060556/)
- Review report: .dev/reflect/rereview-2-20261217/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-design-20261217-125847 (archived under .dev/tasks/archive/TASK-WF-design-20261217-125847/)
- Review report: .dev/reflect/rereview-1-20261217/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
