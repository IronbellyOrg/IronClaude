# Codebase context for issue 1374 (release-prep nests post-release)

Repo root: /home/coder/workspaces/worktrees/IronClaude/release-prep-docs-sync (HEAD = origin/integration 7543a9b52).
Read-only gathering run. Nothing was edited except this file. Every fact is tagged VERIFIED (I read the lines in this run) or UNVERIFIED.
Paths below are relative to the repo root.

Sections: 1 release-prep, 2 post-release, 3 release-procedure.md, 4 install proof, 5 tests, 6 nesting rule, 7 roles, 8 /sc:release, Negative evidence.


---

## 1. release-prep

### 1.1 Files and sizes (VERIFIED, `wc -l`)

| File | Lines |
|---|---|
| `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` | 61 |
| `src/superclaude/commands/release-prep.md` | 69 |
| `scripts/release_prep.py` | 722 |

The skill folder holds only `SKILL.md` (no `refs/`, no `templates/`) (VERIFIED, `find` listing).

### 1.2 Skill front matter (VERIFIED)

- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:2-4`: name `sc:release-prep-protocol`; `allowed-tools: Read, Write, Edit, Bash, Skill`.
- Command front matter `src/superclaude/commands/release-prep.md:2-9`: name `release-prep`, version 1.0.0, `complexity: standard`, `argument-hint: "[X.Y.Z] [--pr <n>]"`.
- Activation handoff: `release-prep.md:57-62` ("Skill sc:release-prep-protocol", MANDATORY).

### 1.3 Step list of the skill (VERIFIED, `SKILL.md`)

| Wave | Lines | What it does |
|---|---|---|
| Wave 0 intake | 21 | `scripts/release_prep.py` must exist else STOP `E-NO-SCRIPT`; `origin` must resolve and be GitHub else STOP `E-NO-ORIGIN`; `gh auth status` failure is STOP `E-GH-AUTH`. Nothing written. |
| Wave 1 state | 22 | Run `propose` (with version, with `--pr <n>` if typed). With no version: print the last line and stop. With a version: `REFUSED` or `PREP_PR_OPEN` stop; `PROPOSED` or `PREP_IN_PROGRESS` go to Wave 2; `PREP_PR_MERGED` go to Wave 4. |
| Wave 2 edit | 23-26 | Run the page's prep items in order (precondition, version places, changelog cut, release notes from the template, retire data), skipping an item already on disk (`already_final`). Run `check X.Y.Z --base origin/<base>`; on `CHECK_FAILED` repair, at most 2 repairs, then STOP `E-CHECK`. Only after the check passes: stage the five paths (line 25) and commit `chore(release): prepare X.Y.Z` (line 26). |
| Wave 3 pull request | 27 | `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool, then `propose` once more; `PREP_PR_OPEN` is the result. Prep stops: the owner merges in GitHub, then runs the command again. "This skill never runs a later step of the page." |
| Wave 4 after the merge | 28 | `check X.Y.Z --pr <n>`; a pass prints the next command and the merge commit sha. |

Return contract: `SKILL.md:30-32` (one last line; at most three plain sentences above it). Error table: `SKILL.md:34-45`.

### 1.4 The five staged paths (VERIFIED)

- `SKILL.md:15`: "Edit and stage exactly five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`."
- Stage command: `SKILL.md:25`. Commit command: `SKILL.md:26`.
- Count check: `PREP_PATHS` in `scripts/release_prep.py:58-63` holds four fixed paths; the fifth is the notes file matched by `_NOTES_PATH` (`release_prep.py:64`).
- Final script text for the pass: `release_prep.py:689-693` `CHECKED_OK` says "stage the five prep paths and commit them".

### 1.5 Will Do and Will Not Do (VERIFIED)

Identical text in the skill (`SKILL.md:47-61`) and the command (`release-prep.md:42-55`).

Will Do:
- Read the state before any write and print the script's last line.
- Edit the five paths and nothing else.
- Run the check before it stages and commits.
- Open the prep pull request only through pr-submit.
- Stop at the owner's hand merge.

Will Not Do:
- Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
- Run a step of the page after the prep stop, or any release testing, release or post-release command.  (`SKILL.md:58`, `release-prep.md:52`)
- Choose the version by a heading rule, or make a worktree or a checkout.
- Post to GitHub except through pr-submit, or ask the owner a question.
- Edit a file outside the five paths.  (`SKILL.md:61`, `release-prep.md:55`)

Two lines directly collide with nesting post-release: "any release testing, release or post-release command" (a nested `/sc:post-release` is a post-release command) and "Edit a file outside the five paths" (a docs sync writes many more files). Also `SKILL.md:7-9` says the skill "edits five files, commits them, opens one pull request and stops where the owner has to merge it".

### 1.6 What it hands off to, and how it names it (VERIFIED)

Everything is a fixed literal name, not a parameter:
- `/sc:pr-submit --monitor 3 ...` named literally at `SKILL.md:16` and `SKILL.md:27` ("through the Skill tool").
- Script text names `/sc:release-testing --commit <sha>` at `scripts/release_prep.py:685`, and `/sc:release-testing, then /sc:release <version>` at `release_prep.py:345-346`, and `/sc:pr-submit --monitor 3` at `release_prep.py:670`.
- Command file Related Commands table (`release-prep.md:64-69`): `/sc:release-testing` "Starts after the prep merge, with the commit sha this command prints"; `/sc:release`, `/sc:post-release` "Merge to the release branch and tag; follow the tag"; `/sc:release-split` "Plans a split of a release; it is not this command".
- `SKILL.md:14`: the page `docs/developer-guide/release-procedure.md` "owns the prep items it holds (Step 1 and Step 2 items 1 to 6). Run them in the page's order, by title, and copy none of its lines." So the page is referenced by path, items by title.
- No `refs/` file, no variable or parameter holds a skill name (VERIFIED by reading all 61 lines).

### 1.7 `scripts/release_prep.py` (VERIFIED, read all 722 lines)

- Subcommands (`release_prep.py:696-718`): `propose [version] [--pr N]` and `check version [--base REF | --pr N]` (the last two are mutually exclusive, `release_prep.py:712-716`).
- Read-only: docstring `release_prep.py:2-7` says the only write is `git fetch origin`; the gate is `_allowed` (`release_prep.py:69-79`): git verbs limited to `GIT_READS` (`release_prep.py:39-52`), `git config` only with `--get` and `-f`, `git remote` only `get-url`, `git fetch` only `origin`; gh only `pr list` and `pr view` with `--repo` (`GH_READS`, `release_prep.py:53`). `_run` raises `ValueError` otherwise (`release_prep.py:82-87`). It writes no file. VERIFIED read-only.
- Branch names: `ROLE_FILE = ".github/branch-roles.conf"` (`release_prep.py:28`), read by `_role` (`release_prep.py:102-104`) and `_roles` (`release_prep.py:107-109`) for `development`, `staging`, `release`. The script types no branch name.
- Last-line grammar and exit codes: docstring `release_prep.py:13-17`; `emit` `release_prep.py:90-95`; ok words `release_prep.py:30-37`: PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK, PREP_MERGED (exit 0); REFUSED and CHECK_FAILED exit 1; usage error exit 2.
- `propose` (`release_prep.py:410-471`): refusals in order via `_context` (`no_role`, `origin`, `bad_version`, `release_prep.py:139-165`), then `tag_list_failed` (`release_prep.py:419-426`), `not_above`, `tag_exists` (`release_prep.py:427-443`), then `_pr_step` (PR state, `release_prep.py:250-303`), then `_tree_step` (`release_prep.py:321-383`). With no version it prints facts (`_facts`, `release_prep.py:386-407`: current version, newest tag, [Unreleased] headings counts, three candidates patch/minor/major) and the line `PROPOSED ... next: pick one of the candidate versions above and run /sc:release-prep X.Y.Z` (`release_prep.py:466-471`).
- `_tree_step` refusals (`release_prep.py:321-383`): `role_branch` (HEAD is a role branch), `not_merged_back` (release not ancestor of dev), `release_pending` (changelog on dev has a version with no tag; `release_prep.py:341-349`), `dirty`, `not_from_development`, `no_entries`.
  - `release_pending` reads tags (`release_prep.py:341-349`): this is a tag dependency inside prep itself, about the PREVIOUS release. It asks to finish "/sc:release-testing, then /sc:release X" first.
- `_dirty` and allowed paths (`release_prep.py:306-318`): allowed are the four `PREP_PATHS`, a notes file matching `docs/releases/vN.N.N.md`, and untracked files under `.dev/`. "Every other tracked change is dirty, and so is every untracked file outside .dev/." So any docs written by a nested post-release (README, `docs/user-guide/...`, `docs/testing/<version>/...`) would make a later `propose` refuse with `dirty`, unless the allowed set is widened. (Inference from the code, VERIFIED reading; the consequence is an inference.)
- `check` (`release_prep.py:635-693`): runs the eight legs, prints one `CHECK <name> pass|fail <detail>` line per leg (`release_prep.py:663`), then the last line. `--pr N` mode reads every leg from the merge commit (`release_prep.py:648-658`). A pass without `--pr` is `CHECKED_OK` with next text "stage the five prep paths and commit them" (`release_prep.py:689-693`); a pass with `--pr` is `PREP_MERGED` with next `/sc:release-testing --commit <sha>` (`release_prep.py:682-688`).

### 1.8 The eight check legs (VERIFIED, `LEGS` at `release_prep.py:586-595`)

| Leg | Lines | One line |
|---|---|---|
| `version_format` | 474-487 | Version is N.N.N and above every tag other than its own. |
| `version_files` | 490-504 | `pyproject.toml`, `__init__.py` `__version__` and the newest changelog heading all equal the version. |
| `unreleased_empty` | 507-512 | `[Unreleased]` in CHANGELOG.md holds no text lines. |
| `section_ok` | 515-519 | Exactly one `## [X.Y.Z]` heading with text under it. |
| `entries_kept` | 522-539 | Every non-blank `[Unreleased]` line of the base (plus the base's own release section) still appears in the version section (lines naming `docs/releases/` excepted). |
| `tag_absent` | 542-550 | Tag `vX.Y.Z` is not in the origin tag list. |
| `source_tags` | 553-566 | The newest existing tag appears in `SOURCE_TAGS` of `src/superclaude/cli/install_retired_data.py`. |
| `notes` | 569-583 | `docs/releases/vX.Y.Z.md` exists and holds no template token (`X.Y.Z`, `YYYY-MM-DD`, capitalised bracket placeholder). |

### 1.9 What propose and check print (VERIFIED)

- Last line: `RELEASE_PREP <WORD> [version=] [base=] [pr=] [commit=] [token=|leg=] next: <text>` (`release_prep.py:13-15`, `emit` `release_prep.py:90-95`).
- Before the last line: `propose` with no version prints "current version", "newest release tag", "[Unreleased] headings" and a candidates line (`release_prep.py:398-407`); `check` prints eight `CHECK ...` lines and up to 10 `  <path>:<line>: <text>` lines from the notes leg (`release_prep.py:581-582`).

### 1.10 Prep steps that already do something docs-like (VERIFIED, from `release-procedure.md:52-66` and the script legs)

- Version places (`release-procedure.md:52-55`): `pyproject.toml`, `src/superclaude/__init__.py` (metadata, not docs; gate `version_files`).
- Changelog cut (`release-procedure.md:56`): moves `[Unreleased]` entries into `## [X.Y.Z] - YYYY-MM-DD` in `CHANGELOG.md`. Post-release READS the changelog (`SKILL.md:75`, `refs/workstream-playbook.md:25`, `refs/additive-diff.md:14`) to seed the feature list, so changelog and docs sync must run in the order prep, then docs. No overlap in writing.
- Release notes (`release-procedure.md:57`): `docs/releases/vX.Y.Z.md`, the body of the GitHub release; tracked. This is a user-facing doc that prep writes. Post-release workstream A scans "anything addressed to end users" (`SKILL.md:117`, `refs/workstream-playbook.md:33`) so it could also touch it. Whether A would touch `docs/releases/` is UNVERIFIED (no glob names it).
- Retire data (`release-procedure.md:58-66`): generated `src/superclaude/cli/install_retired_data.py`, run from the previous tag with `scripts/gen_retired_install_data.py`. Install-related but not docs; post-release workstream C scans install assets (`SKILL.md:119`) and could overlap by reading it, not by writing it. Overlap on writing: none found.
- Nothing in prep writes README, `docs/user-guide/`, `docs/reference/`, `docs/developer-guide/` or `docs/testing/`.

---

## 2. post-release

### 2.1 Sizes (VERIFIED, `wc -l`)

| File | Lines |
|---|---|
| `src/superclaude/skills/sc-post-release-protocol/SKILL.md` | 350 |
| `src/superclaude/commands/post-release.md` | 85 |
| `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md` | 108 |
| `.../refs/additive-diff.md` | 62 |
| `.../refs/fan-out-pattern.md` | 39 |
| `.../refs/golden-rule-evidence.md` | 35 |
| `.../templates/post-release-report.md` | 80 |
| `.../templates/post-release-manifest.json` | 58 |

SKILL.md `allowed-tools: Read, Glob, Grep, Edit, Write, Bash, Task, TodoWrite, Skill` (`SKILL.md:4`). It says it is invoked ONLY by the `/sc:post-release` command (`SKILL.md:30`, `SKILL.md:37`: "Do NOT invoke this skill directly").

### 2.2 Waves of SKILL.md with line ranges (VERIFIED)

| Part | Lines | One-line purpose |
|---|---|---|
| Front matter and comments | 1-24 | Name, description, argument-hint `<version> an existing release tag`, note on unrestricted Bash. |
| Triggers | 28-37 | Invoked only by the command; flags pass through. |
| Purpose and Identity (A, B, C; why it works) | 39-59 | Three workstreams; scan from the tagged commit, fan out then consolidate, evidence and honesty. |
| Wave 0: Prerequisites and Inputs | 63-81 | Resolve `<version>` to a tag by exact name; STOPs and WARN; detect previous tag; locate release artifacts; open `audit.log`. |
| Wave 1: Tag / branch / release-artifact resolution plus run mode | 85-105 | Anchor reads to the tag; resolve default branch live; ancestry check; tag must be local; ground-up vs additive from prior manifests. |
| Wave 2: Surface discovery plus install-surface classification | 109-138 | Generic globs for A, B, C surfaces; classify install surface into `vm-e2e`, `local-deploy`, `package`, `no-install-surface`. |
| Wave 3: Per-workstream planning, scanner fan-out, coverage matrix | 142-171 | One-shot or decompose per workstream; read-only scanners; consolidator makes the gate. |
| Wave 4: Artifact updates and creation, Workstream C e2e | 175-195 | Summaries of A, B, C; run the install path to green on the classified target, capture transcript. |
| Wave 5: Validation, report, manifest, return contract | 199-309 | Ref load table (203-212), outputs (214-221), audit.log (223-231), RUN and RESULT headers (233-277), return contract (279-292), error table (294-305). |
| Execution overview | 313-320 | Six-line recap. |
| Boundaries (Will, Will Not) | 324-337 | Will: scan at the release tag, run install to green. Will Not: commit, push, open a PR, provision a VM without confirmation. |
| Guardrails | 341-350 | Branch discipline, PR target, do not stage generated dirs, no secrets, confirm outward actions, additive path, skill directory name. |

### 2.3 Every place the tag is used in SKILL.md (VERIFIED: `grep -n -i tag` over the file, then each hit read)

Lines of false hits ("stage", "target"): 337, 345, 349 ("stage"/"staged"), and "retarget" in 344.

**Front matter and framing**
- `SKILL.md:3` description: "so a freshly tagged release is fully documented and installable".
- `SKILL.md:5` `argument-hint: "<version> an existing release tag (e.g. v1.4.1)"`.
- `SKILL.md:41`: "The release step tags the version and merges the release back into the default branch. This protocol is the follow-through".
- `SKILL.md:53`: "A release is not done when the tag lands."
- `SKILL.md:57`: "derive the surface from the version's tagged commit, not whatever happens to be in the working tree ... When the tree and tag diverge, that divergence is itself a finding."

**Wave 0 lookup and STOPs**
- `SKILL.md:69`: resolve the tag by exact name only: `git check-ref-format refs/tags/<version>`, then `git tag --list -- <version>` and `git ls-remote --tags origin refs/tags/<version>`; a hit of either counts; partial names never count; "Do not fetch in this wave."
- `SKILL.md:70`: STOP if no `<version>` argument.
- `SKILL.md:71`: STOP if no tag locally or on origin: message "No tag `<version>` found locally or on origin ... The release step creates the tag and merges it back; run this after it." Also STOP "tag exists only locally" and STOP "tag not found locally and origin could not be reached".
- `SKILL.md:75`: release dirs may be tag-fuzzy (`v1.3` for `v1.3.0`).
- `SKILL.md:79`: Wave 0 output "version, tag, previous-tag-or-none".
- `SKILL.md:81`: exit criteria "`<version>`/tag validated".

**The "tag is not an ancestor" warning**
- `SKILL.md:72` (Wave 0): "WARN (and record as a release-integrity finding) if the resolved tag is not an ancestor of the mainline, or the working tree's version metadata disagrees with the tag, then continue, anchored to the tag." This one line holds BOTH warnings (ancestor, and tree version disagrees).
- `SKILL.md:89` (Wave 1): the full ancestry procedure: resolve `<default-branch>` live with `git ls-remote --symref origin HEAD` (fallback `git symbolic-ref refs/remotes/origin/HEAD`), `git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags`, `git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>`; if fetch fails or the value came from the fallback, the check is "unverified". If the tag is not an ancestor, or the tree's version metadata disagrees with the tag, it is a release-integrity finding; then `git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'`, `git branch -r --contains <tag>` (at most 10), say "the release branch may not yet have been merged back into the default branch and should be merged back by pull request".
- `SKILL.md:300` error table: "Tag not an ancestor of mainline / tree version disagrees | WARN, record as a release-integrity finding, continue anchored to the tag".

**The "tree version disagrees with the tag" warning**
- Same lines as above: `SKILL.md:72`, `SKILL.md:89`, `SKILL.md:300`. There is no separate check command for the tree version; the comparison method is not spelled out in the skill (VERIFIED by reading).
- Stale citation: `docs/developer-guide/release-procedure.md:195` says "`SKILL.md` line 74 of `sc-post-release-protocol` then raises a false release-integrity finding". Line 74 of the skill is "Detect previous release tag". The warning is at line 72. (VERIFIED by reading both.)

**Tag must be local**
- `SKILL.md:91`: "If `<version>` is not in `git tag --list` after the fetch above, STOP."

**Additive baseline (last post-released tag)**
- `SKILL.md:74`: "Detect previous release tag (for additive mode): among prior manifests that name a `tag`, take the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field). Read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_tag>..<this_tag>`. If none exists, there is no baseline and the run is ground-up."
- `SKILL.md:95`: manifest search locations (`.dev/releases/**/post-release-manifest.json`, `docs/testing/**/post-release-manifest.json`, any under the release dir); "rank manifests by their tag, highest first, and skip any manifest that names no tag".
- `SKILL.md:98-99`: ground-up if no prior manifest names a tag below `<version>`; additive otherwise; delta between baseline tag and this one.
- `refs/additive-diff.md:13`: `git diff <prev_tag>..<this_tag>`; `:14` `git show <tag>:CHANGELOG.md`; `:42` re-run e2e only if the install surface changed in `<prev_tag>..<this_tag>`; `:53` set `previous_version`/`previous_tag`.
- `templates/post-release-report.md:10`: "Baseline (last post-released tag): `<prev_tag>`".
- Note: the baseline is "last post-released tag", not "last release tag"; it comes from manifests, not from `git tag`.

**Install proof anchor**
- `SKILL.md:89` first sentence: "Anchor the scan to the tagged commit. Once the tag is resolved, read the release's code surface at that tag, e.g. `git show <tag>:<path>`, `git ls-tree <tag>`, or a `git worktree add` / `git archive` checkout of the tag ... made in a temporary directory and removed with `git worktree remove` after the scan."
- `SKILL.md:187` (Workstream C summary) has no tag word; it says "run to green on a real target" with transcript.
- `refs/workstream-playbook.md:93` (VM/e2e): "Build the release artifact for the tag"; `:94` (local-deploy): "`docker build` ... the tagged source"; `:95` (package): "Install the package the way a new user would for `<version>` (from the tag/build ...) ... `--version` (must report `<version>`) ... Validate against the tagged build in an environment that does not inherit the dev install."
- `SKILL.md:131` (package class): "`pipx install .`" among the examples, in a fresh throwaway environment.

**Wave 2, Wave 5 and report and manifest fields**
- `SKILL.md:111`: Wave 2 entry "resolved tag, default branch, and run-mode from Wave 1". `SKILL.md:121`: Release surface row lists "the version tag".
- `SKILL.md:103`, `:105`: Wave 1 output and exit criteria name the resolved tag.
- `SKILL.md:218`: manifest holds "version, tag, previous tag, run mode, install-surface class, ...".
- `SKILL.md:248`: RUN header field `previous_tag`. The RESULT header (`SKILL.md:262-272`) has no tag field. Return contract table (`SKILL.md:283-292`) has no tag field.
- `templates/post-release-manifest.json:4-8`: `"version"`, `"tag"`, `"previous_version"`, `"previous_tag"`. `templates/post-release-report.md:9`: "Version / tag: `<version>` (`<tag>`)".
- `SKILL.md:299`: error table "`<version>` not tagged | STOP (no tag locally or on origin); run it after the release step".
- `SKILL.md:315` execution overview: "validate `<version>`/tag". `SKILL.md:328` Will: "Scan the real code at the release tag".

### 2.4 Files under `refs/` and `templates/`, and room to absorb lines from SKILL.md (VERIFIED, read all)

| File | Lines | What it holds | Could absorb from SKILL.md? |
|---|---|---|---|
| `refs/workstream-playbook.md` | 108 | Shared spine (15-25), discovery globs (29-40), A (44-54), B (58-68), C install classification and run to green (72-108). | Yes, strongly: SKILL.md Wave 2 table (113-123) and the four-class list (127-132) repeat `workstream-playbook.md:31-40` and `:76-87`; Wave 4 summaries (179-191) repeat `:44-108`. |
| `refs/additive-diff.md` | 62 | Additive procedure, five steps, drift guards. | Yes: SKILL.md `:74` baseline detection and `:95-99` mode detection could move here and leave a pointer (they overlap `additive-diff.md:5-14`). |
| `refs/fan-out-pattern.md` | 39 | Scanner, consolidator, writer roles. | Yes: SKILL.md Wave 3 `:161-167` repeats `fan-out-pattern.md:5-29`. |
| `refs/golden-rule-evidence.md` | 35 | Honesty rules and self-check. | Little: SKILL.md `:59` and `:77` already only point to it. |
| `templates/post-release-report.md` | 80 | Report skeleton. | Header and RESULT fields are in SKILL.md only (`:233-277`). |
| `templates/post-release-manifest.json` | 58 | Manifest skeleton, schema_version 1. | The manifest field list at SKILL.md `:218` duplicates it. |

Big long lines in SKILL.md (candidates to move out to a ref): line 89 (Wave 1 ancestry procedure, one very long line), line 69 (tag lookup), lines 223-231 (audit.log) and 233-277 (headers).

### 2.5 The three workstreams: reads, writes, tag need (VERIFIED from `SKILL.md:179-191`, `refs/workstream-playbook.md:44-108`)

| | A user docs | B technical docs | C install and deploy scripts |
|---|---|---|---|
| Reads | `README*`, top-level `*.md`, `docs/user-guide/**`, `docs/getting-started/**`, `docs/guides/**`, quickstarts (`workstream-playbook.md:33`); release PRD/TDD, `CHANGELOG.md` for `<version>`, the `<prev_tag>..<this_tag>` diff (`workstream-playbook.md:25`) | `docs/decisions`, `docs/adr`, `docs/runbooks`, `docs/developer-guide`, `docs/reference`, `docs/architecture`, `KNOWLEDGE.md`, API/contract files (`workstream-playbook.md:34`); source to check each claim `[CODE-VERIFIED]`, `[CODE-CONTRADICTED]`, `[UNVERIFIED]` (`:60`) | `deploy/**`, `install*.sh`, `setup*.sh`, `Dockerfile*`, `pyproject.toml`, `Makefile`, `update.sh`, workflows, migrations (`workstream-playbook.md:35`); e2e runbooks (`:36`) |
| Writes | Corrected stale docs, missing docs (quickstart, feature guide) (`:50-52`) | Reconciled docs, new ADRs, runbooks, architecture notes (`:64-66`) | Fixed install scripts and config; guided-setup doc; the e2e transcript; every changed script re-run (`:100-102`) |
| Done when | Each `<version>` capability has a `present-and-current` cell or a justified deferral (`:54`) | No `[CODE-CONTRADICTED]` claim left in touched docs (`:68`) | Green install of `<version>` with saved transcript, or an honest RED, or no-install-surface with a proposed quickstart (`:108`) |
| Needs from the tag | Reads at the tag (`SKILL.md:89`); `<prev_tag>..<this_tag>` diff in additive mode (`additive-diff.md:13`) | Same: code claims verified at the tag (`SKILL.md:89`) | Build/install "for the tag" (`workstream-playbook.md:93-95`); `--version` must print `<version>`; additive skip test uses `<prev_tag>..<this_tag>` (`additive-diff.md:42`) |

What cannot be proven before a tag exists (VERIFIED from text where cited; the rest is inference and is marked):
- Wave 0 STOP at `SKILL.md:71` and `:91` refuse to run at all: the skill, as written, cannot start without a tag. (VERIFIED)
- Ancestor-of-mainline check (`SKILL.md:89`) has nothing to test: a prep branch commit is not on the release or default branch. (VERIFIED the check; the "nothing to test" consequence is inference.)
- Reading code `at that tag` (`SKILL.md:89`), the `<prev_tag>..<this_tag>` diff (`additive-diff.md:13`) and C's "build at the tag" (`workstream-playbook.md:93`) all need a ref for `<this_tag>`; a commit sha of the prep branch tip could stand in. (inference; UNVERIFIED that the skill accepts a sha)
- An install of the tag itself from GitHub (`pipx install git+https://github.com/IronbellyOrg/IronClaude@vX.Y.Z`, see `release-procedure.md:23`) cannot be run before the tag. A local install of the checked-out tree (`./update.sh`, `pipx install .`) can. (`release-procedure.md:23` VERIFIED; the rest is inference.)
- The manifest `tag` and RUN `previous_tag` fields (`SKILL.md:218`, `:248`; `post-release-manifest.json:6-8`) would be empty or hold a sha until a tag exists. (inference)
- CI on the exact merge commit (G2, `release-procedure.md:126`) is a release gate, not a post-release input. (VERIFIED)

### 2.6 `src/superclaude/commands/post-release.md` (85 lines, VERIFIED)

- Front matter `post-release.md:1-9`: `allowed-tools: Read, Glob, Grep, Skill`; `complexity: high`.
- Required input `post-release.md:13-19`: "A release `<version>` that has an existing tag (e.g. `v1.4.1`). This command runs **after** the release step tags the version." Usage `/sc:post-release <version> [options]`.
- Flags `post-release.md:33-36`: `<version>` required (an existing release tag), `--output` default `docs/testing/<version>/`. Only one flag.
- Examples `post-release.md:23-29` and `:50-57`: `/sc:post-release v1.4.1`, `/sc:post-release v1.4.1 --output docs/testing/v1.4.1/`, `/sc:post-release v1.0.0`.
- Behavioral summary `post-release.md:40-44`: auto-detects mode, "anchors every scan to the tagged commit (not the working tree)".
- Activation `post-release.md:60-66`: `Skill sc:post-release-protocol`.
- Boundaries `post-release.md:68-79`: the command holds the interface only; the protocol body and headers live only in the skill; the skill directory must keep the name `sc-post-release-protocol` (`:79`).
- Related Commands `post-release.md:81-85`: only `Skill sc:post-release-protocol`. No mention of `/sc:release-prep`.

---

## 3. docs/developer-guide/release-procedure.md

File has 220 lines (VERIFIED, wc -l).

### 3.1 Heading list with line numbers (VERIFIED, `grep -n "^#"`)

~~~~text
1:# Release Procedure
9:## Contents
20:## What a release is here
28:## Step 1: Choose the version
40:## Step 2: Open the release PR
106:## Step 3: Run the go/no-go gate (G1-G9)
141:## Step 4: Tag and publish
169:## Step 5: Merge master back into integration
186:## Step 6: Post-release follow-through
205:## Sources
~~~~

### 3.2 Step 2, full text, lines 40-104 (VERIFIED, printed by line number; the number before the colon is the file line)

~~~~text
40: ## Step 2: Open the release PR
41: 
42: A release takes two PRs. The release-prep PR goes into `integration` and carries the version bump, the changelog cut and the release notes. The release PR goes from `integration` to `master` and carries nothing new: it only promotes what `integration` already holds. Items 2 to 5 are done on a branch cut from `origin/integration`.
43: 
44: 1. **Precondition: the previous release is merged back.** `master` must already be an ancestor of `integration`:
45: 
46:    ```bash
47:    git fetch origin master integration --tags
48:    git merge-base --is-ancestor origin/master origin/integration
49:    ```
50: 
51:    Exit code 0 means go on. Exit code 1 means the previous release was not merged back into `integration`: do Step 5 first, with this check as its proof.
52: 2. **Version.** Set the same version in three places that must agree (gate check G3):
53:    - `version = "X.Y.Z"` in `pyproject.toml`
54:    - `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py`
55:    - `uv run superclaude --version` then prints `SuperClaude, version X.Y.Z`
56: 3. **Changelog cut.** In `CHANGELOG.md`, move every entry under `## [Unreleased]` into a new `## [X.Y.Z] - YYYY-MM-DD` section directly below it, and leave `## [Unreleased]` empty above it (gate check G4). Add a link to the release notes in the new section, as the 5.0.0 section does.
57: 4. **Release notes.** Write `docs/releases/vX.Y.Z.md`, starting from the template `~/.claude/templates/workflow/changelog_template.md` (in a dev checkout also `.claude/templates/workflow/changelog_template.md` after `make sync-dev`). The file is tracked and is the body of the GitHub release (decision 7.3). Do not save release notes under `.claude/`: that folder is git-ignored. A detailed notes file is required for every major or minor version, for breaking changes and for 10 or more changed files (`changelog_maintenance.md:88-96`).
58: 5. **Retire data.** `superclaude install` and `superclaude update` remove the commands, skills and agents an earlier release shipped and this one does not, but only files whose SHA-256 matches the shipped file. The list is generated, not edited by hand. Regenerate it from the previous release's tag and commit the result:
59: 
60:    ```bash
61:    git fetch --tags
62:    uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS   # add --tag for every older release still worth retiring from
63:    uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS --check
64:    ```
65: 
66:    The script writes `src/superclaude/cli/install_retired_data.py` (`scripts/gen_retired_install_data.py:1-23`). It reads names and file hashes with `git ls-tree` and `git cat-file` against each tag and compares them with the working tree. A workspace that skips a release only keeps retiring older names if every older tag is passed too.
67: 6. **Open the release-prep PR** with `/sc:pr-submit --monitor 3 --head <branch> --base integration --title "chore(release): prepare X.Y.Z"` in Claude Code. Fallback when that command cannot run:
68: 
69:    ```bash
70:    gh pr create --repo IronbellyOrg/IronClaude --base integration --head <branch> --title "chore(release): prepare X.Y.Z" --body-file <body-file>
71:    ```
72: 
73:    The release-prep PR needs one approving review like any other (a second reviewer approves; the release owner may use the admin bypass of item 9). It is merged by the person, not by the monitor.
74: 
75: 7. **Open the release PR** once the release-prep PR has merged:
76: 
77:    ```bash
78:    git fetch origin master integration --tags
79:    gh pr create --repo IronbellyOrg/IronClaude --base master --head integration --title "chore(release): X.Y.Z" --body-file <body-file>
80:    gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid
81:    git rev-parse origin/master
82:    gh pr checks <n> --repo IronbellyOrg/IronClaude --watch
83:    ```
84: 
85:    The two recorded values are `<reviewed-head-sha>` (the PR's `headRefOid`) and `<master-tip>` (`origin/master`). If `integration` moves, record both again and repeat from the `gh pr checks` line; a push to `integration` also voids an earlier approval (`dismiss_stale_reviews_on_push`), so the approval must be given on the head that is recorded and merged. Run right after the PR is opened, `gh pr checks` can print `no checks reported` and exit 1 before GitHub has registered the checks. The release PR into `master` always runs the `Tests` workflow (`.github/workflows/test.yml:3-7`), so repeat the command until it lists at least one check, and do not apply the no-checks rule of Step 5 here. A freeze notice on `integration` helps, but the head pin of the merge command is the guard. Do not use `/sc:pr-submit --monitor 3` for this PR: its fix loop pushes "to the PR head branch only, never the default or a protected branch" (`src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:192-195`), and `integration` is both.
86: 8. **Run the Step 3 rows marked before merge on a detached checkout of the reviewed head, in a clean checkout (not a new worktree).**
87: 
88:    ```bash
89:    git switch --detach <reviewed-head-sha>
90:    make sync-dev
91:    ```
92: 
93:    `make sync-dev` is required before G5, because a fresh checkout has no `.claude/` copies and `make verify-sync` reports them missing.
94: 9. **Read the merge setting and the review state, then merge.**
95: 
96:    ```bash
97:    gh api repos/IronbellyOrg/IronClaude --jq '{merge: .allow_merge_commit, squash: .allow_squash_merge, rebase: .allow_rebase_merge, auto: .allow_auto_merge}'
98:    gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
99:    gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>
100:    ```
101: 
102:    `merge` must be `true`, or the run stops. `reviewDecision` must be `APPROVED` (a second reviewer approved the recorded head); `REVIEW_REQUIRED` means get that approval first, and `mergeStateStatus` must not be `BLOCKED`. Never use `--squash`, `--rebase`, `--delete-branch` or `--auto`. A blocked merge is a stop. The one bypass is `--admin` by the release owner, added to the merge line only after every gate of Step 3 that runs before the merge has passed and the review is the only thing missing (the release owner is the author and cannot approve). Comment on the tracking issue with who, when and why, as `branch-protection.md` asks for each use of the admin bypass.
103: 
104: Anything that merges before the release PR is opened rides along in the release. Anything that merges later goes under the next `## [Unreleased]`.
~~~~

### 3.3 Step 6, full text, lines 186-203 (VERIFIED)

~~~~text
186: ## Step 6: Post-release follow-through
187: 
188: Once the tag exists and `master` is merged back, cut a branch from `origin/integration`:
189: 
190: ```bash
191: git fetch origin
192: git switch -c post-release-vX.Y.Z origin/integration
193: ```
194: 
195: A branch cut before the release-prep PR merged carries the old version metadata, and `SKILL.md` line 74 of `sc-post-release-protocol` then raises a false release-integrity finding. Then run in Claude Code:
196: 
197: ```text
198: /sc:post-release vX.Y.Z
199: ```
200: 
201: The command takes an existing release tag (for example `v5.0.0`) and brings the release's external surface up to date: user docs, technical docs, install and deploy scripts checked by real end-to-end runs, and human-run test guides. By default it writes its report, manifest and guides to `docs/testing/vX.Y.Z/` (`src/superclaude/commands/post-release.md:15,35-36`). It runs only after the tag exists.
202: 
203: Then start the next cycle: keep adding changes under `## [Unreleased]` in `CHANGELOG.md`.
~~~~

### 3.4 Which step creates the tag, which merges master back (VERIFIED, from the lines printed above)

- Step 4 "Tag and publish" (`release-procedure.md:141-167`) creates the tag: `git tag -a vX.Y.Z <merge-sha> ...` at `release-procedure.md:148`, then `gh release create vX.Y.Z --verify-tag ... --notes-file docs/releases/vX.Y.Z.md` at `:151`.
- Step 5 "Merge master back into integration" (`release-procedure.md:169-184`) merges master back (PR from `master` into `integration`, title "chore(release): merge master into integration after X.Y.Z", `:176`).
- Step 6 (`release-procedure.md:186-203`) runs only "Once the tag exists and `master` is merged back" (`:188`) and says "It runs only after the tag exists" (`:201`).
- Step 2 items 1 to 6 are the prep items (`:44-73`); items 7 to 9 are the release PR (`:75-102`). `release_prep.py` and the skill own Step 1 and Step 2 items 1 to 6 (`SKILL.md:14`).

### 3.5 Facts about the page that matter to the change (VERIFIED)

- The page describes a two-branch flow: release PR from `integration` to `master` (`release-procedure.md:24`, `:42`, `:79`). It never names the staging branch. But the role file defines a staging role (`.github/branch-roles.conf`, lines 5-9: `development = integration`, `staging = staging`, `release = master`) and `/sc:release-testing` promotes a development commit onto staging through a pinned PR (`src/superclaude/commands/release-testing.md:4`, `:16`). So the page and the release commands describe different shapes. (Both read in this run; which one is current is for the design to settle.)
- Step 6 line 195 cites "`SKILL.md` line 74 of `sc-post-release-protocol`" for a false release-integrity finding from stale version metadata. The warning is at `SKILL.md:72`; line 74 is the previous-tag step. Stale citation (VERIFIED, both files read).
- Step 6 line 201 says the command brings up "human-run test guides" and writes "its report, manifest and guides to `docs/testing/vX.Y.Z/`". The skill and command now have three workstreams and no guide workstream (`SKILL.md:43-47`; `refs/additive-diff.md:52`; `docs/testing/release/G06-pr-git-closeout.md:119` "the two hand-test guide templates were removed"). So Step 6 text is stale on guides (VERIFIED).
- Step 6 line 201 cites `post-release.md:15,35-36`; those lines exist and match (`post-release.md:15`, `:35-36`), VERIFIED.
- The page sentence at `release-procedure.md:23` says a release is "followed by `/sc:post-release`".
- The page tells the maintainer to cut the post-release branch from `origin/integration` after the merge-back (`release-procedure.md:188-193`), which is why the post-release PR currently lands after the tag.

---

## 4. Install proof

### 4.1 `docs/testing/release/e2e-install.sh` (534 lines, VERIFIED, read in full)

- Usage block `e2e-install.sh:14-16`: `bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4> --candidate <head> [--baseline <baseline>] [--dry-run]`, run from the root of a clone that holds the candidate (and the baseline where one is named).
- Args (`e2e-install.sh:47-61`): `--scenario` (one of seven), `--candidate` (a commit or a tag; refused if it starts with a dash), `--baseline` (a commit or a tag; required for U2, A1, A2, `:61`), `--dry-run`. `resolve()` (`:70`) turns each into a commit with `git rev-parse --verify --quiet "$1^{commit}"`, so "a commit or a tag" both work (comment at `:6`).
- No version is typed in the script (`:6`: "no version is typed here"; `docs/testing/release/README.md:110`: "types no version tag").
- What it proves (`e2e-install.sh:2-3`, scenarios `:326-474`):
  - U1 (`:326`): fresh install of exactly the candidate; `install --list` counts asserted equal to the counts of the candidate's own tree (`counts_ok`, `:193-202`); `superclaude doctor --verbose`; codegraph registered; second run changes nothing.
  - U2 (`:337`): baseline upgraded to the candidate; hooks kept.
  - U3 (`:349`): `update.sh` from an export of the candidate, run twice, second changes nothing.
  - A1 (`:389`): edited retired command and edited core file survive the upgrade.
  - A2 (`:412`): foreign hook survives; malformed `settings.json` refused and left alone.
  - A3 (`:444`): read-only `~/.claude`, and `~/.claude/commands` as a symlink.
  - A4 (`:465`): no secret leak, with two fake values.
- Safety (`:18-27`): every command under `env -i` with a throwaway HOME; real HOME is read only and hashed before and after; never publishes, never moves a tag or branch, writes to no repository; refuses to run as root; removes only its own `/tmp/rt-install.XXXXXXXX` root after a GREEN run.
- Output lines (`:29-30`): `ROOT=`, `pinned claude:`, `SOURCE:`, `REAL_HOME_UNCHANGED` or `REAL_HOME_CHANGED`, `HOOK before/after`, `A4: injected ...`, `RESULT: GREEN` or `RESULT: RED:<checks>`.
- How it handles an unpublished commit (VERIFIED):
  - `e2e-install.sh:7-9`: package from the git URL of `origin` when origin lists the commit with no credential, "and otherwise from a `git archive` of the commit made in the throwaway root (a private origin, or a commit that was never pushed); a `SOURCE:` line says which."
  - `decide_source` (`:244-261`): runs `git ls-remote <https origin>` under `env -i`; if it fails, `SOURCE_KIND=local-archive` with reason "origin cannot be read without a credential" (`:254`); if origin lists no ref at the commit, `local-archive` with reason "origin lists no ref at commit <sha12>" (`:257`).
  - `install_from` (`:262-273`): `pkg="git+$HTTPS@$2"` or, for local-archive, `export_commit` (`git archive "$1" | tar -x -C "$2"`, `:226`) into the throwaway root, then `pipx install [--force] <pkg>` and `superclaude --version`.
  - Consequence: it works on a prep-branch commit that was pushed or not, with no tag. (VERIFIED by reading; the claim "works with no tag" follows from `resolve()` taking any commit-ish and from `README.md:122`: "a commit no ref points at, such as one never pushed ... takes the archive path".)
  - It does not itself check `superclaude --version` equals any version: `install_from` runs `superclaude --version` (`:272`) and tracks only its exit code. (VERIFIED by reading; the version value is not asserted.)
- Its automated tests: `tests/skills/test_release_testing_e2e_install.py` uses stand-in programs (see section 5; per `.dev/issues/1374/draft-notes.md:12` and the file header).
- Docs of the script: `docs/testing/release/README.md:102-129` ("The shared install script") and rows U1 to U3, A1 to A4 in `docs/testing/release/XC-cross-cutting.md` (calls at lines 76-77, 104, 127, 148, 169, 191, 217).

### 4.2 `/sc:release-testing` and its skill (VERIFIED)

- Command `src/superclaude/commands/release-testing.md` (89 lines; read in full). Skill `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (105 lines), with `refs/promote.md` (45), `refs/run.md` (80), five templates, and three scripts (`scripts/promote.sh` 687, `file-tests.sh` 1283, `record.sh` 1146). The skill has `allowed-tools: Read, Write, Edit, Bash, Skill` (`SKILL.md:4`).
- What it owns (`release-testing.md:14-19`): promotes one development commit onto the staging branch through a pinned pull request; files one candidate parent issue and one issue per catalogue test and posts results; turns each Blocking failure into a bug issue plus a fix PR into staging (at most 2 fix cycles); builds the Release Candidate Record and asks the owner go or no-go, then runs the one check `/sc:release` runs (`record.sh check`).
- What it writes (`release-testing.md:54`, `SKILL.md:14-21`): GitHub issues and comments (parent issue is the only lock and state), a promotion PR, a Release Candidate Record comment, a result block; working files in a private temporary directory outside the checkout. It writes no file in the repository by itself (a fix is a separate PR).
- Before or after prep: AFTER the prep merge and BEFORE tagging. `release-testing.md:87` (Related Commands): "`/sc:release-prep` ... Prepares the version, changelog and release notes on the development branch before this command runs". `refs/run.md:74-75`: "Release-prep ... runs on development BEFORE testing, so the tested commit is the shipped commit." `release_prep.py:685` hands off with `/sc:release-testing --commit <sha>`.
- Prep readiness gate on its side: `promote.sh check_version_files` (`promote.sh:205-246`, cited by `refs/promote.md:14` as refusal `version_not_ready`): at the commit X, `pyproject.toml`, `__init__.py` and the newest `CHANGELOG.md` heading must agree; the tag must NOT exist; `## [Unreleased]` must hold no entries. Docs changes in a nested sync that touched `CHANGELOG.md` `[Unreleased]` would trip this refusal. Fix PRs add changelog lines under the candidate's `[X.Y.Z]` section, "never under `## [Unreleased]`" (`refs/promote.md:45`).
- Where the install proof runs: catalogue rows U1 to U3 and A1 to A4 (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, rows "U1 Fresh install of exactly the candidate" ... "A4 No secret leaks", all pointing at `docs/testing/release/XC-cross-cutting.md`), which calls `e2e-install.sh` with `--candidate "$SHA"`. So the install proof already runs per candidate on the staging head, with no tag (U1 `XC-cross-cutting.md:76-77`).
- Catalogue row G06 covers `cmd:release-prep`, `cmd:post-release`, `skill:sc-release-prep-protocol`, `skill:sc-post-release-protocol` (`catalogue.md` row G06; step file `docs/testing/release/G06-pr-git-closeout.md:3`). Its step for `/sc:post-release` with no argument expects "stops because no `<version>` is given" (`G06-pr-git-closeout.md:229-237`), and for bare `/sc:release-prep` expects a read-only proposal (`:217-225`). Its skill entry expects the post-release `templates` folder to list exactly the two templates (`G06-pr-git-closeout.md:116,119`). A change to the post-release arguments or templates would change these step files (VERIFIED, lines read).
- Handoff to `/sc:release` (`refs/run.md:59-80`, verbatim block): `record.sh check --staging <staging> --repo <R> --head <40-hex>`, output `RECORD ok commit=<sha> version=X.Y.Z parent=<n>`; item 5 (`:74-79`) says prep runs on development before testing.
- Prior art for a run with no tag (VERIFIED, files read): `docs/testing/master-51f0c9a1/post-release-manifest.json:4-5,9-10,12` holds `"version": "master-51f0c9a1"`, `"tag": null`, `"previous_version": "v6.0.0"`, `"previous_tag": "v6.1.0"`, `"run_mode": "additive"`; its report `docs/testing/master-51f0c9a1/post-release-report.md:10-12` says "There is no tag. This run is anchored to IronClaude `master` commit `51f0c9a1...` ... Pre-tag run confirmed by Clay on 8 December 2026." So an untagged run happened once, anchored to a commit and named by branch plus short sha. The current skill later removed that route: `tests/skills/test_post_release_base_branch.py:123-137` asserts `"pre-tag" not in text` and `"whose name contains it" not in text`.

---

## 5. Tests that pin current behaviour

All lines below were read in this run. "Touched" means the test would fail or need an edit if the change goes the way issue 1374 describes (nest post-release in prep, drop the tag need).

### 5.1 Tests of release-prep

| File (lines) | What it pins that the change would touch | Assertion lines |
|---|---|---|
| `tests/skills/test_release_prep_protocol.py` (149) | Prep skill at most 80 lines; folder holds exactly one file (no `refs/` may be added); the stage line names exactly the five paths and the commit line the fixed title; check line before stage before commit; only slash commands in Waves are `/sc:pr-submit` (and `/sc:release-prep`); no `integration` or `master` word and no `src/superclaude/` path except the two install paths; stop codes in the table equal `E-NO-SCRIPT`, `E-NO-ORIGIN`, `E-GH-AUTH`, `E-CHECK` and nothing else; Will Not holds "Push, merge, tag, approve or use `--admin`" and "Post to GitHub except through pr-submit"; no `git push/merge/tag` or `gh pr/api` text; waves route by six words; Wave 1 no-version stop sentence; Wave 4 prefers the owner's `--pr` number. | `:56-57` (`<= 80`), `:60-61` (`== ["SKILL.md"]`), `:68-69` (stop codes), `:72-77` (order), `:80-83` (five paths, commit title), `:90-95` (`{"/sc:pr-submit"}` is the set of backticked slash commands in Waves; any `/sc:` in Waves must be in `{pr-submit, release-prep}`), `:98-107` (no branch name, only two `src/superclaude/` paths), `:114-118` (never pushes), `:136-149` (Wave 1 and Wave 4 sentences). Exact 5-path constants: `:12-18`. |
| `tests/commands/test_release_prep_command.py` (106) | Command at most 70 lines; options table lists exactly `[X.Y.Z]` and `--pr <n>`; STOP rules cases; Activation names the skill and both copies; no `src/superclaude/` in the command; Boundaries bullets equal the skill's Will Do and Will Not Do bullet for bullet; Related Commands names `/sc:release-testing`, `/sc:post-release`, and "not this command" for `/sc:release-split`; frontmatter fields. | `:66-67` (`<= 70`), `:48-50` (options), `:88-89` (no source path), `:92-96` (boundaries equal skill), `:99-102` (related), `:35-41` (frontmatter, `argument-hint == '"[X.Y.Z] [--pr <n>]"'`). |
| `tests/release_prep/test_check.py` (274) | Eight legs in fixed order; a prepared tree passes all eight; `CHECKED_OK` and `PREP_MERGED` last lines including `next: /sc:release-testing --commit <sha>`; `--pr` mode reads only the merge commit; fix-PR text on a failed `--pr` check; the three release-testing "line 4" conditions (three versions equal, `[Unreleased]` empty); `entries_kept` behaviours. | `:90-91` (`tuple(BREAKS) == LEGS`), `:94-100`, `:103-114` (each leg can fail first), `:139-157` (exact `PREP_MERGED` line), `:167-173`, `:196-223` (line 4), `:231-253`. Adding a ninth leg or changing a leg breaks `:90-91`. |
| `tests/release_prep/test_propose.py` (269) | Fourteen refusal tokens; `dirty` rules: untracked under `.dev/` is not dirty, an untracked file outside `.dev/` is dirty, a staged task file is dirty, the four prep paths and a `docs/releases/v6.2.0.md` notes file are not dirty; `release_pending` reads the development branch tip not the working tree; tag-list failure is a stop. | `:89-94` (fourteen tokens), `:181-199` (dirty rules), `:202-209` (release_pending), `:219-222` (tag list failure). Any docs written by a nested sync outside the allowed set trip `dirty` at `:187-194` logic (`release_prep.py:306-318`); widening the allowed set needs these tests to change. |
| `tests/release_prep/test_script_rules.py` (235) | Script is read-only: only `GIT_READS` and `gh pr list/view` with `--repo`; imports limited to `argparse, json, re, subprocess, sys, __future__`; no `integration` or `master` word; runs git and gh in exactly one place; writes no file; fixed last-line shape and exit code per word. | `:84-96` (last line and exit code), `:103-115` (imports), `:118-121` (no branch name), `:135-181` (read verbs), `:198-212` (one place), `:230-235` (writes no file). |
| `tests/release_prep/conftest.py` (127) | Fake world: roles `dev-branch`, `stg-branch`, `rel-branch`; tags `v6.1.0`, `v6.0.0`, `v3.9`; the changelog fixture. Shared by the three files above. | `conftest.py:23-55`. |
| `tests/docs/test_release_procedure.py` (210) | The page's command list: includes `"git switch -c post-release-vX.Y.Z origin/integration"` and `"/sc:post-release vX.Y.Z"` (Step 6), `"/sc:pr-submit --monitor 3 --head <branch> --base integration"` (Step 2 item 6), tag commands (Step 4). Contents table has exactly 8 anchors and the H2 headings are exactly Contents, What a release is here, Step 1 to Step 6, Sources (9 H2s). Every fenced `gh` line names the fork; banned merge options; Step 2 and Step 5 read review state before merge; `--verify-tag`. | `:19-50` (`_REQUIRED_COMMANDS`; Step 6 commands at `:41-42`), `:103-105` (each command must be on the page), `:189-210` (`len(anchors) == 8`, `len(headings) == len(expected)`, headings by prefix). Dropping Step 6 or renumbering steps fails `:189-210`; removing `git switch -c post-release-vX.Y.Z origin/integration` or `/sc:post-release vX.Y.Z` fails `:41-42` via `:103-105`. |

### 5.2 Tests of post-release

There is no `tests/commands/test_post_release*.py` (VERIFIED, `ls tests/commands | grep -E 'post|release'` printed only `test_release_prep_command.py` and `test_release_testing_command.py`).

| File (lines) | What it pins that the change would touch | Assertion lines |
|---|---|---|
| `tests/skills/test_post_release_base_branch.py` (187) | The tag lookup text and the tag-is-required STOP, the ancestry paragraph, the warn line, the baseline rule, no leftover guide workstreams, manifest template shape. | `:81-82` (paragraph holds `git ls-remote --symref origin HEAD`, the `git fetch origin '+refs/heads/<default-branch>:...' --tags`, `git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>`, `unverified`, the prune fetch, `git branch -r --contains <tag>`; paragraph is the one line starting `**Anchor the scan to the tagged commit.**`, `:56-62`); `:95-97` (that paragraph names no `main`, `master`, `integration`); `:100-104` (the lines starting `**Output:** resolved tag` and `**Exit criteria:** tag anchored` must exist and contain fixed phrases); `:107-109` (exactly one line contains "then continue, anchored to the tag", and it ends with it: this is SKILL.md line 72); `:118-120` (the command has no `--base`); `:123-137` (SKILL.md must contain `git check-ref-format refs/tags/<version>`, `git tag --list -- <version>`, `git ls-remote --tags origin refs/tags/<version>`, "tag exists only locally", "origin could not be reached", "No tag `<version>` found locally or on origin", "The tag must be local after the fetch."; must NOT contain "whose name contains it" or "pre-tag"); `:140-148` (line starting `- **Detect previous release tag**` holds "name a `tag`", "version numbers", "ground-up"; `refs/additive-diff.md` holds `git show <tag>:CHANGELOG.md`); `:158-176` (no guide-workstream words anywhere in the skill folder or the command, the sweep covers every file of the skill folder); `:179-187` (manifest template workstreams are exactly `A_user_docs`, `B_tech_docs`, `C_install_deploy`). Making the tag optional means rewriting the text these assertions require (`:123-137` demands the STOP wording). |
| `tests/skills/test_worker_contract.py` (post-release) | Two exact SKILL.md lines of post-release are recorded as `deferred:P4` git-writing mentions, keyed on the full text of the line: the "Anchor the scan to the tagged commit" paragraph (line 89) and the "Never stage machine-generated / sync-output dirs" bullet. Any edit of those lines changes the key and the test fails until the table is updated. | `:3739-3754` (both entries; the key text at `:3742` is line 89 verbatim and `:3750` is the Guardrails bullet). |
| `tests/skills/test_worker_contract.py` (release-prep) | The prep skill's stage line and commit line are recorded verbatim as `never-worker`. | `:4943-4954` (`:4948` is SKILL.md line 25 verbatim; `:4954` is line 26 verbatim); `:3211-3213` `_RELEASE_PREP_SKILL`/reason; `:89` and `:1045` list `/sc:release-prep` among never-as-worker commands. |
| `tests/unit/test_cli_install.py` | The installed file list of the post-release skill folder: `SKILL.md`, four refs (`additive-diff.md`, `fan-out-pattern.md`, `golden-rule-evidence.md`, `workstream-playbook.md`) and two templates; the command is discoverable; the skill is installed standalone; `_has_corresponding_command("sc-post-release-protocol") is False`; skill frontmatter name. Adding or removing a ref or template file in the post-release folder changes this list. | `:217-222` (file list inside the dict `_PACKAGE_RESOURCES` that starts at `:52`), `:739-809` (post-release contract tests, `:801-802` mapping, `:809` name). |
| `tests/core/test_how_we_work_routing_table.py` | Routing case S13 for post-release requires "`<existing release tag>`", "supplied output", and the phrases "tagged commit", "consolidated-plan gate", "separate outward-action approval", "never fabricated success" in the HOW-WE-WORK routing text; `sc:post-release` must not be in one other-commands list; `sc:release-prep` is a listed command. | `:608-619` (case S13), `:293-299`, `:34`, `:89`. The matching text is in `src/superclaude/core/HOW-WE-WORK.md:237` (`/sc:post-release <existing-tag>`), `:238` and `:305-306` (order "prep, then release testing, then release, then `/sc:post-release`"), `:356` (post-release route row: "keep exact tag and `/sc:post-release --output <dir>`; anchor evidence to tagged commit; prerequisite tag and consolidated-plan gate remain"). |
| `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` (140 lines, not a test file but a CI eval) | Wiring only: the command and skill files exist (PRC1), the command contains `Skill sc:post-release-protocol` and the skill contains `<!-- SC:POST-RELEASE:RUN` and `<!-- SC:POST-RELEASE:RESULT` (PRC2), the install mapping (PRC4), no `/post-release-update` advice (PRC5). It does not mention the tag. | `post_release_command_contract.yaml:64`, `:89`, `:113`, `:134`. |
| `docs/testing/release/G06-pr-git-closeout.md` (step file of release-testing row G06, not a pytest) | `/sc:post-release` with no argument must stop because no `<version>` is given; the post-release `templates` folder must list exactly the two templates; bare `/sc:release-prep` must be a read-only proposal that changes no file. | `G06-pr-git-closeout.md:217-225`, `:229-237`, `:112-119`. |

### 5.3 Tests that touch the release-testing side (the handoff from prep)

| File (lines) | What it pins | Assertion lines |
|---|---|---|
| `tests/skills/test_release_testing_promote.py` | Exact text of the `version_not_ready` refusal lines, which name `/sc:release-prep <v>`: `[Unreleased]` still holds entries, tag exists, three version files disagree. | `:80-86` (texts), `:177`, `:190`, `:228`. |
| `tests/skills/test_release_testing_protocol.py` | Every `version_not_ready` refusal line in `promote.sh` names `/sc:release-prep`. | `:576-589`. |
| `tests/skills/test_release_testing_e2e_install.py` | Dry run makes no network call; stand-in `pipx`, `superclaude` and `claude` programs; seven scenarios. Not proof of a real install. | `:1-10` (header), `:36` (`SCENARIOS`), `:22-24` (`SCRIPT` path). |

---

## 6. Nesting rule examples

### 6.1 The memory note (VERIFIED, file read)

- The path named in the task, `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/feedback_skill_references_are_parameters.md`, does NOT exist. That folder holds only `MEMORY.md`, `feedback_e2_no_stop_rule.md`, `feedback_no_askuserquestion_tool.md` and `reference_generator_constraint_check.md` (`ls -la`).
- The same note exists in another project's memory: `/home/coder/.claude/projects/-home-coder-workspaces-IronFlow/memory/feedback_skill_references_are_parameters.md` (indexed in that project's `MEMORY.md:25`). Full text (read in this run):

~~~~text
---
name: skill-references-are-parameters
description: "Every IronFlow component names other skills only through skill parameters (e.g. {{TASK_BUILDER_SKILL}}), never fixed names, and never describes another skill's internals."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 302ce9a9-f415-44bd-a167-0ffe67de9aa3
  modified: 2026-11-17T00:05:34.399Z
---

Every component references any other skill (its command, name, done signal or behavior) through a skill parameter with one shared default, never a fixed name; a shared component never describes how another skill works inside (one consumer's own branch lives in that consumer's values). A skill naming itself is fine. Later-component mentions get logged as hand-ons to change when built.

**Why:** the user, 2026-11-16/17: "every component we build needs to use parameters for any reference of another skill of any kind ... so these skills are not tied to one another like this and we can substitute. Thats the point here of modularity." Recorded as protocol 3.1.0 rule 1.9 item 8.

**How to apply:** when building or reviewing a component, scan its text for other skills' names and commands (task-builder, /task, sc:reflect, downstream skills) and Task-Builder-only branches; parameterize or move them. Related: [[shared-section-components-are-exact-single-blocks]].
~~~~

- Scope caveat: that note is written for IronFlow components ("Every IronFlow component"), with the `{{TASK_BUILDER_SKILL}}` token style. Whether it binds IronClaude skills is UNVERIFIED; issue 1374 applies it to IronClaude by its own words (`.dev/issues/1374/description.md`, Constraints: "Nesting rule: skills name other skills only through shared skill parameters with default values, never fixed names, and never describe another skill's internals"; also `.dev/issues/1374/criteria.md:8`, REQ-1374006).

### 6.2 In-repo examples of one skill naming another (VERIFIED by grep of `src/superclaude/skills/*/SKILL.md` and `src/superclaude/commands/*.md`)

No IronClaude skill takes another skill's name through a parameter with a default value. A search for `{{...SKILL}}` tokens in `src docs scripts tests` printed nothing, and a search for `--*-skill` flags in `src/superclaude/skills` and `src/superclaude/commands` printed nothing.

What exists instead, nearest first:
- Fixed literal names (the common pattern): `> Skill sc:impact-protocol` at `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:141`, `sc-implement-protocol/SKILL.md:143,156`, `sc-task-protocol/SKILL.md:96`, `sc-reflect-protocol/SKILL.md:288`, `sc-pr-submit-protocol/SKILL.md:334`; `Skill sc:adversarial-protocol` at `sc-cli-eval-protocol/SKILL.md:91`; `> Skill sc:troubleshoot-protocol` at `sc-pr-submit-protocol/SKILL.md:82,318`; `Skill sc-recommend` at `sc-issue-protocol/SKILL.md:108`; `/sc:pr-submit --monitor 3 ... through the Skill tool` at `sc-release-prep-protocol/SKILL.md:27`; `/sc:pr-submit --monitor 3` and `/sc:issue --create` and `/sc:closeout` at `sc-release-testing-protocol/SKILL.md` (Wave 3 line, read in section 4).
- A choice flag that maps to a target by name in a ref (closest to a parameter): `/sc:brainstorm --handoff none|design` (`src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:5` argument-hint and `:107` "`--handoff` takes `none` or `design`"; routing in `refs/handoff-routing.md`, referenced at `SKILL.md:176,265`). The default is the flag's own default, not a skill-name parameter. (The `refs/handoff-routing.md` body was not read; UNVERIFIED how it names the target skill.)
- A reflect `--remediate` default route: "By default (plan route) `sc:workflow` produces the tasklist package" (`src/superclaude/commands/reflect.md:107,302,312`). The default skill is named in the flag text.
- A shared parameter set passed to scripts: `ROLES` = the three role values read in Wave 0 and passed to every script as `--development <v> --staging <v> --release <v>` (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md:12`, `:39` Wave 0). This is the nearest "shared parameter" idea, but it carries branch names, not skill names.
- `<resolved-skill>` and `<skill-dir>` placeholders for locating a skill's own scripts: `sc-adversarial-protocol/refs/scoring-protocol.md:243,257`, `sc-git-protocol/SKILL.md:54`, `sc-implement-protocol/refs/commit-step.md:7` (names `~/.claude/skills/sc-git-protocol`, else the project copy). Locates a skill, does not make it substitutable.
- Dual-surface lookup rule for installed primitives: `CLAUDE.md` of the repo (project instructions, section "Never Hardcode `src/superclaude/` Paths in Installed Primitives") and `tests/skills/test_primitive_dual_surface_lookup.py` (named there; not read in this run, UNVERIFIED content).
- The release-testing skill's own wording about running other commands: all fixed names (`SKILL.md` Wave 3: `/sc:issue --create --mode bug`, `/sc:pr-submit --monitor 3 --base <staging>`, `/sc:closeout <fix PR> --issue <n>`).
- The prep skill's existing test pins the fixed name: `tests/skills/test_release_prep_protocol.py:90-95` asserts the only slash commands in Waves are `/sc:pr-submit` (and `/sc:release-prep`). A parameter with a default for the nested skill would have to keep that assertion true or change it.

### 6.3 Prior design decision on nesting (VERIFIED, read)

- `.dev/designs/20261211-release-packaging/design.md:9`: "TEST, RELEASE and POST-RELEASE stay three separate commands, with no pipeline command, no modes of one skill and no nesting of release-testing in another skill". `summary.md:11-16` gives the reasons: the owner acts at every boundary; a pipeline reads four kinds of state; release-testing runs 7 to 15 hours; one skill with modes breaks the size limits (127 lines for a skill file, about 100 for a command). Those reasons were written about nesting release-testing, not about nesting a docs sync in prep. Issue 1374's nesting is a different pair (prep contains post-release's docs work).
- `.dev/designs/20261211-release-packaging/summary.md:42-44`: the designed order ends with `/sc:release` printing `next: /sc:post-release v6.2.0`, then "OWNER or an agent, in a worktree cut from development: `/sc:post-release v6.2.0`. It writes the report and opens a docs PR", then the owner merges the docs PR by hand. This is the flow issue 1374 wants to move before the release.
- The size caps of 127 lines (skill) and about 100 lines (command) are design limits for NEW skills in those designs (`summary.md:16`, `:21-22`). In this checkout the post-release skill is 350 lines and its command 85 lines (section 2.1), and no test enforces 127 (`grep -n '\b127\b' tests/**/*.py` found no cap; see Negative evidence). Issue 1374 says "Size limits stay: the post-release skill file at most 127 lines, its command about 100, the prep skill at most 80 lines" (`.dev/issues/1374/description.md`, Constraints). Only the prep caps (80 and 70 lines) are enforced by tests today (`tests/skills/test_release_prep_protocol.py:56-57`, `tests/commands/test_release_prep_command.py:66-67`). Cutting post-release from 350 to 127 lines would be a 223-line cut (350 - 127).

### 6.4 Where `.github/branch-roles.conf` is read (VERIFIED by grep of the repo, excluding `.dev`, `.claude`, `.git`)

File content (`.github/branch-roles.conf:5-9`): `[roles]`, `development = integration`, `staging = staging`, `release = master`. Read one role with `git config -f .github/branch-roles.conf --get roles.<role>` (`.github/branch-roles.conf:3`).

| Reader | Where | How |
|---|---|---|
| Prep script | `scripts/release_prep.py:28,102-109` | `git config -f ... --get roles.<name>` for `development`, `staging`, `release`; refuses with token `no_role` if any is missing (`release_prep.py:141-148`). |
| Release-testing skill | `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` Wave 0 | Runs the same `git config -f` line for three roles; missing key is STOP `E-NO-ROLE`; passes `ROLES` to `promote.sh`, `file-tests.sh`, `record.sh`. Test pin: `tests/skills/test_release_testing_protocol.py:391`. |
| Python helper | `src/superclaude/cli/branch_roles.py:1-45` | `roles(root, *required)` reads `<root>/.github/branch-roles.conf` with `configparser`, validates branch-name shape. |
| Staging parity script | `scripts/staging_parity.py:6` | Names come from the file; types no branch name. |
| Ruleset applier | `scripts/apply_org_rulesets.py:43` | Reads development and release for the repo default branch rule. |
| Complexity facts script | `scripts/complexity_facts.py:13` | A PR whose head is a role branch is a release PR. |
| Docs | `docs/developer-guide/branch-protection.md:5,73,84,106-107`; `.github/workflows/README.md:5`; `docs/designs/sc-release-testing.md:107` | Describe the file and how to rename a role. |
| Post-release skill | not a reader | It resolves the default branch live with `git ls-remote --symref origin HEAD` (`SKILL.md:89`), never from the roles file (VERIFIED: the string `branch-roles` does not occur in `sc-post-release-protocol`; `grep` over the skill folder printed nothing). |

---

## 7. Existing skills and scripts that could fill each role

Descriptions below are the `description:` front matter of each command file under `src/superclaude/commands/` (VERIFIED, printed by `grep -m1 '^description:'`), plus the script docstrings (VERIFIED, first lines read).

### 7.1 Commands (sc) relevant to the roles

| Role | Command (file) | What its description says |
|---|---|---|
| Docs sync | `/sc:post-release` (`post-release.md`) | "synchronize and create a shipped version's entire external surface: user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version." (3 workstreams A, B, C) |
| Docs sync (small) | `/sc:document` (`document.md`, `category: utility`, `complexity: basic`) | "Generate focused documentation for components, functions, APIs, and features"; `--type inline|external|api|guide`, `--output <path>` (`document.md:22-26`). Per target, not per release, and has no release or tag notion (read lines 1-45). |
| Docs sync (explain) | `/sc:explain` | "Provide clear explanations of code, concepts, and system behavior" (not a writer of repo docs; description only). |
| Install proof | `/sc:release-testing` (`release-testing.md`) | Runs the install and upgrade rows U1 to U3, A1 to A4 through `docs/testing/release/e2e-install.sh` on the staging head (section 4). |
| Version bump, changelog cut, release notes, retire data | `/sc:release-prep` (`release-prep.md`) | "choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data, run an early check and open the prep pull request." The bump itself is model edits following the release page; no script bumps a version (section 1.7: `release_prep.py` has no write verb). |
| PR open | `/sc:pr-submit` (`pr-submit.md`) | "Open a PR on the fork and arm an in-session PR-review auto-remediation monitor"; flags include `--base`, `--head`, `--title`, `--body`, `--monitor {0,1,2,3}`, `--frozen-head` (`pr-submit.md:8`). |
| Local git | `/sc:git` (`git.md`) | "Local git operations for a person: status, add, commit, branch and submodule ... (never push, pull, merge or open a pull request)". |
| Settle after merge | `/sc:closeout` (`closeout.md`) | "Settle a merged pull request on the origin repo: check that it really merged, decide whether its issue is done and close it ..." |
| Release branch merge, tag, GitHub release, merge-back | none yet | `/sc:release` has no command file (section 8). Today the page does it by hand (`release-procedure.md` Steps 2 items 7 to 9, 4, 5). |
| Plan a release split | `/sc:release-split` (`release-split.md`) | "Neutral two-phase release split analysis with adversarial validation and fidelity verification". Plans only. The release design summary says it "writes no git or GitHub change" (`git show origin/clayphi/release-skill:.dev/designs/20261210-release/summary.md`, line 57); the description confirms analysis only. |
| Plan and execute work | `/sc:workflow` (`workflow.md`), `/sc:implement` (`implement.md`), `/sc:task` (`task.md`) | "Generate a phased implementation plan"; "Middleweight spec executor"; "Unified task execution". Used by the page's level-3 flow for building this change, not by the release run. |
| Tests | `/sc:test` (`test.md`) | "Execute tests with coverage analysis and automated quality reporting". |
| Cleanup | `/sc:cleanup` (`cleanup.md`), `/sc:cleanup-audit` (`cleanup-audit.md`) | Dead code and structure cleanup; read-only repo audit. |
| Review | `/sc:reflect`, `/sc:auggie-review`, `/sc:analyze` | Audits and reviews (descriptions only). |
| Routing | `/sc:recommend` (`recommend.md`), `/sc:help` | Pick a command. |

### 7.2 Scripts and files under `scripts/` and the repo root

| Role | Script | What its docstring says |
|---|---|---|
| State and check for prep | `scripts/release_prep.py` (722 lines) | Read-only; `propose` and `check`; eight legs (section 1). |
| Retire data | `scripts/gen_retired_install_data.py` (238 lines) | "Generate `src/superclaude/cli/install_retired_data.py` from release tags"; run at release preparation with the previous release's tag, with `--tag` and `--check` (`gen_retired_install_data.py:1-14`). |
| Staging parity | `scripts/staging_parity.py` (720 lines) | Read-only comparison of staging with development and release; ends `PARITY_OK items=<n>` or `PARITY_FAIL ...`. |
| Complexity facts | `scripts/complexity_facts.py` (292 lines) | Read-only facts about closed issues and their PRs. |
| Org rulesets | `scripts/apply_org_rulesets.py` (1037 lines) | Applies the rulesets of `.github/rulesets/` to one repo. |
| Merged PR digest | `scripts/merged_pr_log.py` (689 lines) | Daily merged-PR log published to a ClickUp page. |
| Dependency check | `scripts/verify_deps.py` (103 lines) | Verifies installed deps against an allow-list (gate G5 `make verify-deps`). |
| Upgrade proof, local | `update.sh` (repo root) | `pipx install --force ./`, `superclaude install --force`, `make sync-dev`, `superclaude doctor` (`update.sh:7-10`; the page's G7 uses it). |
| Install proof, shared | `docs/testing/release/e2e-install.sh` (534 lines) | Section 4. |
| Makefile gates | `Makefile` targets `install`, `test`, `doctor`, `verify`, `lint`, `format`, `build-plugin`, `sync-dev`, `verify-sync`, `verify-deps`, `lint-architecture` | Used by page gate G5 (`release-procedure.md:129`). |
| Release notes template | `src/superclaude/templates/workflow/changelog_template.md` | The template the page names for release notes (`release-procedure.md:57`); the file exists (VERIFIED, `ls`). |
| Changelog rules | `src/superclaude/rules/core/changelog_maintenance.md` | Referenced by the page (`release-procedure.md:5,57`); exists (VERIFIED, `ls`). |

No script bumps a version, writes release notes, opens a PR, merges to the release branch or tags (VERIFIED for `scripts/`: names above are the whole directory listing; `release_prep.py` and `staging_parity.py` are read-only by their docstrings; the page's Step 4 commands are typed by hand).

---

## 8. `/sc:release` (issue 1269) and issue 1267

### 8.1 No command file (VERIFIED)

- `ls src/superclaude/commands/release.md` printed "No such file or directory". `ls src/superclaude/skills/sc-release-protocol` printed "No such file or directory". `git ls-files | grep -E '(^|/)release\.md$|sc-release-protocol|release\.sh$'` printed nothing. `plugins/superclaude/commands` has no release file (`ls ... | grep -i release` printed nothing).
- `src/superclaude/core/HOW-WE-WORK.md:305-306` already says "Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here" (for the release row), consistent with `/sc:release` not existing yet.
- Local branches for it exist: `clayphi/issue-1269`, `clayphi/issue-1269-page`, `clayphi/release-skill` (`git branch -a`), and the closed design lives on `origin/clayphi/release-skill` at `.dev/designs/20261210-release/` (design.md, summary.md, prep-facts.md, review*.md; listed with `git ls-tree`, summary read with `git show`). Not in this checkout.

### 8.2 Issue 1269 (read with `gh issue view 1269 --repo IronbellyOrg/IronClaude`; state OPEN)

Title: "[FEATURE] /sc:release skill: merge the tested staging commit, tag it and merge back (design done, build waits for pieces 1 and 2)". What it says it will own:
- A new command `/sc:release <X.Y.Z>` that "merges the tested staging commit into the release branch as a merge commit, tags it, publishes the GitHub release, closes the candidate's tracking issue and merges the release branch back into the development branch." Three skill files and one script `release.sh` with five subcommands (`state`, `open`, `before`, `merge`, `tag`), 8 stop codes, 5 state words, modelled on `sc-closeout-protocol`. It asks `record.sh check` of `/sc:release-testing` for a go on exactly the commit on staging. The release PR and the merge-back PR go through `/sc:pr-submit --monitor 3 --frozen-head`; the owner merges both by hand.
- Acceptance: "The result block ends with `next: /sc:post-release vX.Y.Z`, and the procedure page and its pinning test (`tests/docs/test_release_procedure.py`) match the new flow." Stop `PREP` also stops on placeholder text in the release-notes file and names `/sc:release-prep X.Y.Z`.
- Out of scope (verbatim): "Testing the candidate (#1267), docs and the install run (#1270), and any change to repository rulesets" and "Writing a version bump or changelog: those land on the development branch before promotion as an ordinary pull request (by `/sc:release-prep`...)".
- Components affected: new `src/superclaude/skills/sc-release-protocol/` (3 files), `src/superclaude/commands/release.md`, two test files; edited: `docs/developer-guide/release-procedure.md` "including Step 6 and lines 79, 85 and 176", `tests/docs/test_release_procedure.py`, the routing guide and its plugin copy, `WORKER-CONTRACT.md` and its test. So 1269 and 1374 both edit the page's Step 6 and the same pinning test.
- Size limits stated in 1269: command-size test at most 100 lines; skill folder at most 3 files and 127 lines (from the design, `.dev/designs/20261211-release-packaging/summary.md:21-22`).
- Order of landing noted: the prep PR ("PR D") lands before the page PR ("PR A") (`.dev/designs/20261211-release-packaging/summary.md:58`).

### 8.3 Issue 1267 (read with `gh issue view 1267 --repo IronbellyOrg/IronClaude`; state OPEN)

Title: "[FEATURE] Build /sc:release-testing and the release-testing skill (piece 2 of the release plan)". What it says it will own:
- `/sc:release-testing` "promotes one tested commit from the development branch into the staging branch, files one GitHub issue per regression test, gets the tests run, grades them, asks the owner for go or no-go, and records the answer in a form `/sc:release` checks before it merges anything." 11 files, 3 scripts (`promote.sh`, `file-tests.sh`, `record.sh`); a catalogue of 18 surface groups plus 13 cross-cutting rows (CI green, build, fresh install, upgrade, `update.sh`, six safety checks, plugin copy, review of the promotion PR) becoming up to 49 test issues; fix loop capped at 2 cycles.
- Acceptance: `record.sh check` prints `RECORD ok commit=... version=... parent=...` or `RECORD refuse why=<none|head_moved|not_go|unreadable>`; the `version_not_ready` refusal text names `/sc:release-prep V` and `--commit <sha>`.
- Out of scope (verbatim): "Version bump, changelog, notes and retire data (`/sc:release-prep`, new issue); tag and publish (`/sc:release`, #1269); docs and the install run on the tag (`/sc:post-release`, #1270)."
- Note (VERIFIED by reading the repo): the issue body says "nothing is built yet", but the command, the skill and its scripts exist in this checkout (section 4.2), so the issue text is older than the code; its state on GitHub is still OPEN.
- Issue 1270 (read with `gh issue view 1270 --json number,title,state`): "[FEATURE] Update /sc:post-release for the three-branch release model", state CLOSED. Both 1267 and 1269 name 1270 as the owner of "docs and the install run on the tag".

---

## Negative evidence (paths and patterns looked for and not found)

All VERIFIED by `ls`, `git ls-files` or `grep` in this run.

- `src/superclaude/commands/release.md` and `src/superclaude/skills/sc-release-protocol/`: absent (`ls`: no such file or directory; `git ls-files | grep -E '(^|/)release\.md$|sc-release-protocol|release\.sh$'` printed nothing). `plugins/superclaude/commands` holds no release file.
- `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/feedback_skill_references_are_parameters.md`: absent. The same note exists only under the IronFlow project memory (section 6.1).
- `tests/commands/test_post_release*.py`: absent. The only post-release tests are `tests/skills/test_post_release_base_branch.py`, the post-release block of `tests/unit/test_cli_install.py:730-809`, the routing case S13 in `tests/core/test_how_we_work_routing_table.py:608-619`, two entries of `tests/skills/test_worker_contract.py:3739-3754`, and the eval suite `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`. No `tests/skills/test_post_release*.py` other than `test_post_release_base_branch.py`.
- A test that enforces the 127-line cap of the post-release skill or the 100-line cap of its command: absent (`grep -rn '\b127\b' tests --include=*.py` found only unrelated hits such as exit code 127 and a regex length). The post-release skill is 350 lines and passes today. Only the prep caps (80 lines skill, 70 lines command) are tested.
- Any IronClaude skill that names another skill through a parameter with a default value: absent. No `{{...SKILL}}` token in `src docs scripts tests`; no `--*-skill` flag in `src/superclaude/skills` or `src/superclaude/commands`. Nearest are the `--handoff none|design` flag of `/sc:brainstorm` and the `ROLES` values passed to release-testing scripts (section 6.2).
- `branch-roles` text in the post-release skill folder or command: absent (`grep -rn 'branch-roles' src/superclaude/skills/sc-post-release-protocol src/superclaude/commands/post-release.md` printed nothing). Post-release resolves the default branch live from the remote (`SKILL.md:89`).
- A script that bumps a version, writes release notes, opens a PR, merges to the release branch or tags: absent from `scripts/` (listing in section 7.2) and from the Makefile targets (`grep -n -E '^[a-z-]+:' Makefile`).
- `src/superclaude/skills/sc-release-testing-protocol/scripts/e2e-install.sh`: absent (the scripts folder holds `file-tests.sh`, `promote.sh`, `record.sh`). The install runner is `docs/testing/release/e2e-install.sh` only.
- `.dev/designs/20261210-release/` (the closed `/sc:release` design): absent from this checkout; it exists only on `origin/clayphi/release-skill`.
- A separate check that `superclaude --version` equals the release version inside `e2e-install.sh`: absent. It runs `superclaude --version` (`e2e-install.sh:272`) and tracks only the exit code.
- A staging step in `docs/developer-guide/release-procedure.md`: absent. The page never mentions the staging branch although `.github/branch-roles.conf:7` defines it and `/sc:release-testing` promotes onto it (section 3.5).
- A "tree version disagrees with the tag" comparison command in the post-release skill: absent. Lines 72, 89 and 300 name the warning but no command computes it.
- Any mention of `/sc:release-prep` in the post-release command or skill: absent (`post-release.md:81-85` lists only `Skill sc:post-release-protocol`). The prep command names `/sc:post-release` only in its Related Commands table (`release-prep.md:68`) and in the Will Not list (`release-prep.md:52`).
- Mention of the issue's untracked work folder: `git status` at session start shows `?? .dev/issues/1374/` (issue description, criteria, summary, accuracy check, estimate). It was read for constraints (`description.md`, `criteria.md:8`) and left untouched.
