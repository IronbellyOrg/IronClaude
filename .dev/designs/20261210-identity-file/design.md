---
title: "Design: the branch identity file (release plan 20261208, piece 1)"
type: architecture
format: spec
status: draft for owner review (written unattended, no questions asked)
created: 2026-12-10
source: .dev/brainstorms/20261210-identity-file/merged-requirements.md
tree: HEAD 8ba750f63 = origin/integration (checked 2026-12-10)
---

Grounding: index_state: fresh (checked_at 2026-12-10T14:48:34Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/release-identity-file). Codegraph tool used: codegraph_status only. Every line cited below was re-read from the files with sed or Read in this run; the merged spec's line numbers were re-checked, not copied.

Roles used in this document: development (today the branch `integration`), staging (new, `staging`), release (today `master`). A role is a location, not a branch. The remote is not a role: `origin` is typed, not read (owner decision 10 Dec). Real names appear only where today's values are stated.

## 1. What gets built, and what is a skill

**The design in six lines.**
1. One tracked file per repo, `.github/branch-roles.conf`, git-config style, three keys: development, staging, release.
2. One reader, `roles(root, *required)` in `src/superclaude/cli/branch_roles.py`, about 12 lines of `configparser`, read when called, never at import.
3. The safety hooks and four other safety lists do NOT read the file. They keep a typed "floor" (`main master integration staging`) on lines tagged `identity-floor`, and one test fails when a role value is missing from a floor.
4. Files GitHub reads (rulesets, three workflow `branches:` lists) stay literal; one test fails when they disagree with the file.
5. Skills, commands and docs use role words. Where a real name is needed they run one `git config -f` line (the HANDOFF block, section 4).
6. Slice 1 (one issue, three pull requests) makes `staging` safe to create. Slice 2 stops names being typed in installed text. Docs cleanup is optional.

**Is this a skill? No.** It adds no command, no protocol skill, no `SKILL.md`, no `refs/`, `templates/` or `scripts/` folder, no agent and no routing-guide entry. What it is:

| Part | Kind | Where it lives |
|---|---|---|
| `.github/branch-roles.conf` | data file, tracked, not shipped by `superclaude install` | repo |
| `branch_roles.py` | package code (`src/superclaude/cli/`), not an installed primitive, not mirrored under `plugins/` | package |
| `.github/rulesets/protect-staging.json` | copy of `render_branch(<staging>)` | repo |
| T1, T2, T3 | pytest files in a new `tests/identity/` folder | tests |
| edits to hooks, `vcs_rules.py`, `orca_worktree.py`, `safety.md`, and the text of 6 files in slice 2 | existing files | `src/` and 4 mirrors |

The only skill-shaped work is the slice 2 edit of existing primitive text. It follows skill practice: lean text (a typed name is replaced by a role word; the one read line is added only where a real ref is needed), never a `src/superclaude/...` path in an installed primitive (CLAUDE.md rule), installed copy and project `.claude/` copy both work. Model skill for style: `sc-closeout-protocol` (127 lines, 13 files, 3 scripts): small fixed text, scripts only where a step must be exact. Nothing here comes near that ceiling. Pieces 2 and 3 ARE skills; they cite the HANDOFF block and choose their own layout.

**What must be registered** (UNVERIFIED items marked):
- New command, new protocol skill, `HOW-WE-WORK.md`: nothing (no new routing; the only hits for the two names in `HOW-WE-WORK.md` are the word "integration" in test-type lists, lines 169 and 338).
- `make sync-dev` then `make verify-sync` after editing `src/` primitives (slices 1c and 2); `.claude/` copies are never staged.
- Plugin mirrors: 4 tracked copies change in 1c (`plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `launch-level-pre-push.sh`, `skills/sc-git-protocol/scripts/vcs_rules.py`, `skills/sc-git-protocol/refs/safety.md`). No Makefile target writes `plugins/` (`build-plugin` writes `dist/`, `Makefile:65,68-71`), so they are copied by hand; UNVERIFIED that no other script does it. Existing byte tests pin them (`tests/cli/test_install_hooks.py:1140-1160`, `tests/skills/test_git_protocol.py:303-318`); no new mirror test.
- Tests: three new files plus edits listed in section 6.

## 2. Necessity check: what each part prevents that nothing cheaper prevents

Rule 1 of this run. Verdict `keep`, `shrunk` (kept smaller than the merged spec) or `cut`.

| Part | Failure it prevents; why nothing cheaper does | Verdict |
|---|---|---|
| `branch-roles.conf` | The names are typed in about 9 code places in 4 languages; five of them go silent when `staging` exists. A rename needs one place to start. Nothing else is one place. | keep |
| `branch_roles.py` (one function) | Three scripts and two tests would each need their own parser and their own "missing file" message. `git config` through `subprocess` in each is more code than one function. | keep |
| `protect-staging.json` | Hole 4: no ruleset on `staging`. A copy of what `render_branch` writes (`scripts/apply_org_rulesets.py:69-77`). | keep |
| `identity-floor` tag | One test mechanism for 5 floor files in 5 syntaxes (bash array, bash `case` arm, Python tuple, Python loop, Markdown). Cheaper than parsing each. | keep |
| T2 (GitHub-read files and floors vs the file) | Silent holes 1 to 4 on any rename. GitHub and the hooks cannot read the file, so only a test can compare. | keep |
| T3 (file shape, bash and Python read the same, rename drill) | A bad edit of the file: a duplicate key (`git config` silently takes the last, `configparser` raises; checked here) or a bad value; and the only offline proof that "a rename is one edit". | shrunk: no "development differs from release" check (nothing breaks if they match) |
| T1 (a name typed again) | A new skill, command or script typing a branch name. Pieces 2 and 3 are being written now. Nothing cheaper stops a new typed name. | shrunk: path allowlist, no counts, no `baseline.tsv`, no stale-row check, no docs scan; lands with slice 2 |
| `baseline.tsv` (path, count, reason, shrinking) | Only "more hits in an already listed file" and "a stale row". Floor files are guarded by T2; a stale row is a harmless leftover. About 35 rows to maintain across 4 slices. | cut |
| T4 (hooks refuse four names with no file) | A hook weakened when the file is missing. The hooks never read the file, and the existing hook tests already run in temp repos with no such file. Adding `staging` to their existing ref lists proves hole 1 is closed. | cut (folded into the 1c test edits) |
| Version bump of the pre-push hook and the guard, sha re-pin | A machine keeps an old installed hook that passes the claim check (`orca_worktree.py:1169,1386`) but lacks `staging`. | keep (guard bump is NEW, see section 10) |
| 1a, 1b, 1c as three PRs of one issue | 1a gives pieces 2 and 3 a stable reference with no behaviour change; 1b (GitHub files) and 1c (safety code) need different reviewers. One PR would be about 30 files. | keep |
| Slice 2 (installed text and two code defaults) | Wrong text the day `staging` exists (`merge-gate.md:5` says "into `integration` or `master`", today's values). Merges the spec's slices 2 and 3. | keep, merged |
| Docs slice (spec slice 4) | Stale prose only; no test, no safety effect. `branch-protection.md` is already in 1b; `release-procedure.md` belongs to piece 3. | cut to optional, no issue now |
| Tests tail (spec slice 5, 32 test rows) | A rename fails the real-name tests by itself. | cut |
| New mirror test | Existing byte tests already pin the 4 mirrors. | cut |
| `remote` key | Nothing read it; the guard accepts only `origin` (`launch-level-guard.sh:866`). Dropped on the owner's answer (10 Dec): `origin` is typed, not read. | cut |

## 3. The file, the reader, the read contract

**Path and format.** `.github/branch-roles.conf`, one per repo, tracked, beside the rulesets and workflows it must agree with. Git-config style: `git config -f` reads it from shell, `configparser` from Python (`requires-python >=3.10`, `pyproject.toml:16`, so no `tomllib`). A sourceable shell file is rejected: a guard would execute a file an agent can edit. Not shipped by `superclaude install`: names belong to the repo being worked on (Coder has only `main`).

Exact text for this repo (today's values). Checked in a temp folder on 2026-12-10: tab-indented keys parse with `git config -f` and with strict `configparser` on Python 3.10.

```
# Branch roles of this repo. development = where work lands, staging = the release
# candidate, release = what is tagged. The remote is not a role: origin is typed.
# Read one role: git config -f .github/branch-roles.conf --get roles.<role>
# Renaming a branch starts with an edit here; see docs/developer-guide/branch-protection.md.
[roles]
	development = integration
	staging = staging
	release = master
```

**Roles.** development, staging, release. A role is a location, not a branch; today the branch in the development place is `integration`. No `protected`, `default` or `previous` key, and no `remote` key (dropped on the owner's answer: a remote ref is written `origin/<role>` with `origin` typed, not read). The GitHub default branch is not a role: read it with `gh repo view` where needed. A one-branch repo such as Coder writes `development = main` and `release = main` (no staging, no remote).

**Reader.** `roles(root, *required) -> dict[str, str]` in `src/superclaude/cli/branch_roles.py`. It reads `<root>/.github/branch-roles.conf` with strict `configparser`, validates each value against `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$` (the pattern the pre-push hook already uses, `launch-level-pre-push.sh:32`), and returns the keys present. It raises one `ValueError` whose message names the file and what to add. No cache, no options, no environment variable. It is called inside functions, never at module load: `reflect/config.py:44` is a module constant used as a default argument at `:259`, so a read at import would break every import in a folder without the file.

| Case | `roles(root, *required)` | shell `git config -f ... --get roles.<k>` |
|---|---|---|
| file missing | `ValueError` naming the path | prints nothing, exit 1 |
| no `[roles]` section | `ValueError` naming the section | prints nothing, exit 1 |
| duplicate key | `ValueError` (strict parser raises; checked: `DuplicateOptionError`) | silently returns the LAST value (checked); T3 catches it |
| value is not a plain branch name | `ValueError` naming file and key | returns it as is; T3 catches it |
| a `required` key absent (for example `staging` in Coder) | `ValueError` only then | exit 1 for that key |

**Who calls it (the code that reads at run time).**
- `scripts/apply_org_rulesets.py`: `FIXED_BRANCHES` (`:40`) becomes the values of development, staging (when present), release, in that write order. `branch_set` (`:85-93`) is unchanged: it keeps fixed names that exist plus the repo default, so adding `staging` is safe for the other org repos.
- `scripts/complexity_facts.py`: `_RELEASE_BRANCHES` (`:32`, used at `:180,188` on `headRefName`) becomes the values of development, staging, release. The literal `main` goes (this repo has no branch of that name; whether a test asserts it: UNVERIFIED, slice 1b checks).
- `src/superclaude/cli/reflect/config.py`: `_DEFAULT_BASE_BRANCH` (`:44`) and the default argument at `:259` become `None`, resolved from development when called. With no file the reader's `ValueError` (the type `_resolve_base` already raises at `:106`) says what to add, and `--base <ref>` still overrides. The root is the folder the code already uses for git (`git_cwd`, `:312`).
- T2 and T3.

Whether `apply_org_rulesets.py` and `complexity_facts.py` can import the package: four other scripts do (`scripts/reflect_shadow_exit.py` and three more), and the scripts run under `uv run` with the editable install; UNVERIFIED for any run outside `uv`.

## 4. HANDOFF: how any piece refers to a branch (cite this block: pieces 2, 3 and 4)

This block is the owner's wording of 10 Dec and the only place that states the rule. Cite it; do not paraphrase it.

```
1. Write role words: the development branch, the staging branch, the release branch. Never type a real branch name, except where you state today values.
2. Where a command needs the real name, run from the repo root: git config -f .github/branch-roles.conf --get roles.<role>  (<role> is development, staging or release). A remote ref is written origin/<role>; the name origin is typed, not read.
3. No file, or a missing key: stop and say what to add, never guess a name; the only exceptions are pr-submit --base (falls back to the repo default branch when there is no file) and post-release (reads nothing).
4. The release-testing and release skills open with that one read for the role they need and stop if it fails.
```

Notes for the citing pieces (outside the block):
- "From the repo root" for an installed skill means `git rev-parse --show-toplevel` of the folder the session is in. The file is never read from `~/.claude/`; it is not installed there.
- The Python reader is for package code and scripts of this repo. A skill that runs in other repos uses the shell line only (`vcs_rules.py` imports only the standard library, `:29-32`, and stays that way).
- Under assumed answer 2, pr-submit's `--base` is `roles.development` when the file exists and the repo default when it does not. A file that exists but has no `development` key is an error, not a missing file (this design's reading of item 3; the block does not say it).
- There is no `remote` role, so no `--remote` argument and no remote part in the reader: `origin` is typed where a remote ref is built.

## 5. How each kind of file gets the real names

One approach per kind, each the simplest that works because none adds a second copy of the names.

| Kind | Approach | Why this one |
|---|---|---|
| a, code that is not a safety floor (3 files, section 3) | `roles()` at run time | each name is already a module constant; it becomes a call |
| a, safety floors (5 files) | typed list `main master integration staging` on lines tagged `identity-floor`; T2 fails when a role value is missing | see "hook exception" below |
| b, text the model reads | role words; one `git config -f` line (HANDOFF) where a real ref is needed, for example `origin/<development>` in `auggie-review.md:37,113` and `impact.md:23` | pr-submit and post-release type no name today; only 5 original text files plus `CLAUDE.md`, `evals.json` and `safety.md` do |
| c, docs | role words; the conf file is the reference page; dated records (`docs/designs`, `docs/memory`) stay as written | a generated table is a second copy of the names and needs its own test |
| d, files GitHub reads | stay literal; T2 compares | they must be committed anyway; a generator buys nothing the test does not |
| installed skills outside the repo | read the file of the repo in the current folder | the file is not installed; no file means the HANDOFF no-file rule |

**Rejected for kind b: filling names at install or `make sync-dev`.** `make verify-sync` compares by `diff -rq` (`Makefile:178`), so filled text fails it, and the same install runs in repos with other names (Coder has `main`).

**Hook exception, with proof lines.** The hooks never read the file:
- `launch-level-guard.sh:506-507`: "agent_id is never read here and there is no cwd fallback", so the guard has no repo to read from.
- `launch-level-pre-push.sh` (`#!/bin/bash -p`, `:1`): its header says "no file is written and git is never called", and `:8-9` says an unknown actor is "refused only for those three refs".
- The agent a hook governs can edit a file in its own worktree, so a protection list read from the repo is one the agent can lower. A hook that also reads the file gains "missing" and "malformed" states in the one script that must be dependable.

An old name staying protected after a rename is intended: an extra protected name is harmless, a dropped one is a hole. `issue_watch/defaults.py:28` (`APPROVERS_BRANCH`) is pinned too: the daemon runs outside any repo and passes it into a GitHub fetch (`generate.py:211`); T2 asserts it equals the development value.

**Files GitHub reads: how strict T2 is.** Workflow lists COVER (each role value must be in each list; an old name may stay until a cleanup PR), ruleset files are EQUAL for each role value (`protect-<value>.json` byte-equal to `render_branch(value)`), floors COVER. Workflows cover rather than equal because a pull request's own CI run is filtered by its base branch, still the old name until the remote branch is renamed (GitHub behaviour from memory, UNVERIFIED).

## 6. The five holes, then the slices

**The five holes that open the day `staging` exists** (this list is the acceptance check for 1b and 1c):

| # | Hole | Where (re-read) | Closed by |
|---|---|---|---|
| 1 | a push to `staging` is not refused | `launch-level-pre-push.sh:19` (`L2_PROTECTED`), `launch-level-guard.sh:873`, `vcs_rules.py:36`, `orca_worktree.py:1508` | 1c |
| 2 | a staging-to-release PR is counted as an issue's work | `complexity_facts.py:32,180,188` | 1b |
| 3 | no CI on staging; both branch rulesets hold only `deletion`, `non_fast_forward`, `pull_request` (no required checks, per the merged spec's `jq` read) | `test.yml:5,7` and the lists in `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25` | 1b |
| 4 | no staging ruleset | `apply_org_rulesets.py:40` | 1b |
| 5 | wrong default base in repos without the development branch | `reflect/config.py:44` | slice 2 |

Hole 5 is smaller than the merged spec said: it also listed pr-submit's default base as wrong here. It is not (section 10, item 7).

**Slice 1: the file and `staging` itself. One issue, three pull requests, in this order.** A person creates `staging` only after 1b and 1c are merged AND `superclaude install` ran (hooks reach `~/.claude/hooks` only by install). Either order of 1b and 1c is safe because `staging` does not exist until both are in.

- **1a, file, reader, T3. No behaviour change.** New: `.github/branch-roles.conf`, `src/superclaude/cli/branch_roles.py`, `tests/identity/__init__.py`, `tests/identity/test_roles_file.py` (T3). Pieces 2 and 3 can cite it once merged; they can write against the HANDOFF block before that.
- **1b, GitHub files and two scripts.**
  - New: `.github/rulesets/protect-staging.json`, `tests/identity/test_github_files_and_floors.py` (T2 ruleset and workflow parts).
  - Edit: `.github/workflows/test.yml`, `boundary-guard.yml`, `contract3-generator-constraint-lint.yml` (add the staging value to both lists of each; assumed answer 7), `.github/workflows/README.md`, `docs/developer-guide/branch-protection.md` (a pointer to the conf file and the rename steps in role words), `scripts/apply_org_rulesets.py`, `scripts/complexity_facts.py`.
  - Test edits: `tests/docs/test_branch_protection_rulesets.py:19-22` takes its names from `roles()`; `tests/complexity_facts/test_complexity_facts.py`; the six `tests/org_rulesets/` files only where a run shows they assert the old fixed pair (which of them: UNVERIFIED).
- **1c, safety floors, version bumps, mirrors.**
  - Edit, each floor line gets `staging` and the tag `identity-floor`: `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (`:19`, and the comment at `:8-9` says "four refs"), `launch-level-guard.sh` (`:873`), `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py` (`:36`), `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (`:1508`), `src/superclaude/skills/sc-git-protocol/refs/safety.md` (`:7` and the notice text at `:37`, which is documentation, no code prints it). Copy the 4 changed files that have a mirror (list in section 1) to `plugins/superclaude/`.
  - Version bumps: pre-push `# launch-level-pre-push-version: 3` to 4 (`:2`), `L2_VERSION_LINE` (`orca_worktree.py:1022`), and in `tests/cli/test_install_hooks.py:1151-1152` the version line and the sha256. Guard `# launch-level-guard-version: 5` to 6 (`launch-level-guard.sh:10`), `GUARD_VERSION_LINE` (`orca_worktree.py:1021`, checked at `:1168-1169`), and the pins in `tests/hooks/test_launch_level_guard.py:267,4928` and `tests/skills/test_issue_orca_worktree.py:1459,2282,2288`.
  - Test edits: add the staging value to the existing protected-ref lists in `tests/hooks/test_launch_level_pre_push.py` (`:49`) and `tests/hooks/test_launch_level_guard.py` (the `REG-prot-*` cases, about `:4335`); `tests/vcs/test_rules.py:26` changes from `==` to "contains"; `tests/vcs/test_preflight.py` as a run shows. Extend T2 with the floor part.

**Slice 2: stop typing names in installed text and two code defaults. Own issue, independent of 1b and 1c, after 1a.**
- Code: `reflect/config.py` as in section 3, plus the test that pins its default (probably `tests/core/test_default_branch_agreement.py`, which exists but was not opened: UNVERIFIED).
- Text: `src/superclaude/commands/auggie-review.md`, `commands/impact.md`, `skills/sc-coordinator-protocol/refs/merge-gate.md` (do `:5` first: it says "into `integration` or `master`", wrong the day `staging` exists), `skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, the default-base row of `commands/pr-submit.md` (assumed answer 2), and `CLAUDE.md` (its fallback `gh pr create ... --base integration` at `:67` becomes the role word; the "Branch structure" line may state today's values once). Tests that pin this text (for example `tests/skills/test_launch_prompt_handoff.py`): UNVERIFIED, edit where they fail.
- New: `tests/identity/test_no_typed_names.py` (T1), landing in this slice because only now does the scanned tree pass without a "to convert" list.
- No change: `issue_watch/defaults.py` (T2 pins it), `evals.json` (a prompt fixture, allowlisted).

**Slice 3: docs (optional, no issue now).** `contributing-code.md`, `documentation-index.md`, `developer-guide/README.md`, `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md:35`, `user-guide/commands.md:284`, `user-guide/codegraph.md:92`, `SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1469`. Done by whoever next edits each file. `release-procedure.md` and `tests/docs/test_release_procedure.py` are piece 3's. Dated records stay.

**Order and independence.** 1a blocks 1b, 1c (T2 reads the file) and the pieces that cite the file. 1b and 1c block creating `staging`. Slice 2 needs only 1a and does not block `staging`.

## 7. Tests

Plain pytest, no new dependency (`pyyaml>=6.0` is already one, `pyproject.toml:38`). Three new files in `tests/identity/`.

**T3, the file and the rename drill (1a, `test_roles_file.py`, about 40 lines).** On this repo's real file: `development`, `staging` and `release` exist and no other key does; every value matches the branch-name pattern; no duplicate key (the strict read passes). Rename drill: copy the real file into a temp folder as `.github/branch-roles.conf`, set `development = trunk`, and assert that `roles()` and `git config -f ... --get roles.development` both return `trunk`, and that they agree on every key of the real file. Also the five read cases of section 3 (each `ValueError` case, and the shell exit 1 cases). It does not run in a repo without `staging` (Coder) because it tests this repo's file.

**T2, files that disagree (1b for rulesets and workflows, extended in 1c for floors; `test_github_files_and_floors.py`, about 90 lines).** Reads the file with `roles()` and fails, naming the file and the missing value, when:
- a role value (development, staging, release) has no `.github/rulesets/protect-<value>.json`, or its `name` is not `protect-<value>`, or its body differs from `render_branch(value)`;
- a role value is missing from `on.push.branches` or `on.pull_request.branches` of `test.yml`, `boundary-guard.yml` or `contract3-generator-constraint-lint.yml` (PyYAML parses the key `on` as `True`: read `doc[True]`);
- a floor file (the two hooks, `vcs_rules.py`, `orca_worktree.py`, `safety.md`) has no line tagged `identity-floor`, or a tagged line lacks a role value as a whole word;
- `issue_watch.defaults.APPROVERS_BRANCH` is not the development value.

**T1, a name typed again (slice 2, `test_no_typed_names.py`, about 50 lines).** Scans tracked files under `src/superclaude/` and `scripts/`. Not `plugins/` (held equal to `src/` by the byte tests), not `tests/`, `docs/`, `.github/` (T2) or `.dev/`. It looks for the explicit branch forms of the census: `origin/<n>`, `refs/heads/<n>`, `--base <n>`, `<n> branch`, `branch <n>`, and quoted `"<n>"` or `'<n>'` in `.py` and `.sh`, where `<n>` is any of `main master integration staging` or a role value. A line tagged `identity-floor` is ignored. A hit in a file that is not on the allowlist fails with `path:line names a branch; use a role word, or add the path to the allowlist with a reason`. The allowlist lives in the test file, one path and one word each: the two hooks, `vcs_rules.py`, `orca_worktree.py`, `safety.md` (`floor`), `issue_watch/defaults.py` (`pinned`), `evals.json` (`fixture`). The bare word in prose passes, which is right ("integration" is a noun in 313 files). Shortcut: the allowlist is by path, so a new typed name inside an allowlisted file is not seen; upgrade to per-file counts only if that ever happens. UNVERIFIED: the quoted `"main"` form may hit unrelated code in `src/`; the slice 2 author rewords or allowlists with a reason.

**Existing tests edited** are listed per slice in section 6. **What fails when:** a name typed again, T1 with `path:line`; GitHub-read files or floors disagree with the file, T2 with the file and the missing value; a rename edited in the file only, T2 lists every ruleset, workflow list and floor still to touch, and the real-name tests fail by themselves. Not testable offline: the live GitHub rulesets, the default-branch setting, required-check names (UNVERIFIED; `branch-protection.md:37-39` says rulesets are applied by hand).

**Size against the ceilings.** No `SKILL.md`, no command file, no script added. New repo files: 1 conf (8 lines), 1 ruleset JSON, 1 module (about 12 lines of code), 4 test files counting `__init__.py` (about 180 lines in all).

## 8. Rename rollout

No names, so it reads the same for any rename. Old and new names coexist because workflows and floors are checked with "covers", so there is no two-phase ordering.
1. PR into the development branch: edit the conf file; add the new ruleset file (from `render_branch`) and the new workflow names; append the new name to every floor line; bump both hook versions and re-pin the pre-push sha (section 6, 1c).
2. A person renames the remote branch by hand (whether GitHub retargets open pull requests: UNVERIFIED).
3. A person applies the new ruleset and deletes the old one by hand: `apply_org_rulesets` never edits or deletes a ruleset (`scripts/apply_org_rulesets.py:7`). The default-branch setting and required-check names are GitHub settings, not readable from the repo (UNVERIFIED).
4. Run `superclaude install` so `~/.claude/hooks` gets the new floors.
5. Each branch holds its own copy of the file, so the rename reaches staging and release by the normal promotions; each branch's tests pass on its own copy.
6. A later cleanup PR drops the old names from the lists.

The rename steps go into `docs/developer-guide/branch-protection.md` in role words (slice 1b).

## 9. Assumed answers (owner may flip)

The brief said not to ask. Each open question of the merged spec (section 8) takes its recommendation as the working answer.

| # | Question | Assumed answer | If the owner flips it |
|---|---|---|---|
| 1 | Is the staging ruleset a copy of the other two, and is promotion into staging a pull request? (A-003) | Yes: `protect-staging.json` is `render_branch(<staging>)`, promotion by pull request | Promotion by direct push or fast-forward: the copied rules `non_fast_forward` and `pull_request` block it, staging needs its own ruleset shape, T2 needs a second expected body, 1b grows by one JSON and one test branch. Admin bypass: the copy works but every promotion depends on one person's bypass |
| 2 | Does pr-submit's default base change? | Yes: `roles.development` when the file exists, repo default when it does not | pr-submit text stays untouched and stops reading the file; the pr-submit exception in the HANDOFF block drops out. Corrected effect: in this repo nothing changes today, because the GitHub default branch IS `integration` already (`gh repo view IronbellyOrg/IronClaude --json defaultBranchRef`, 2026-12-10); the merged spec claimed the default is the release branch from the local `refs/remotes/origin/HEAD`, which is a stale local cache. The assumed yes only matters if someone later changes the GitHub default |
| 3 | The Coder repo's file | Yes: a 2-key file (`development = main`, `release = main`; no staging, no remote), added by a separate small PR in that repo, not by this work | The release skills stop in Coder with "add this key"; pr-submit still works (repo default) |
| 4 | File path and the word "generated" | `.github/branch-roles.conf`; the conf file is the reference page; no generated page | Repo root: change the path in the HANDOFF line, the reader, T2, T3 and the header comment, and a root file appears in every repo. Generated page: a generator plus a test that the page equals the file, to save readers one `cat` of a 9-line file |
| 5 | Bump the hook versions and re-install before `staging` exists? | Yes: 1c bumps both, re-pins the sha, and a person runs `superclaude install` before creating `staging` | Sessions keep the old floor until someone re-installs; a push to `staging` stays unrefused on that machine, and the claim check still passes with the stale hook |
| 6 | Keep the `remote` key? | Dropped on the owner's answer (10 Dec): the file has three keys and `origin` is typed, not read | Not open. Reinstating it would add a key, a reader part and a T3 check |
| 7 | Add the staging value to all three workflow lists? | Yes, all three | `test.yml` only: cheaper, but the boundary and generator-constraint gates skip the PRs that fix release problems |
| 8 | Are the three history-looking docs exempt by path? | Exempt | No effect now: T1 no longer scans `docs/`, so the question is moot unless a docs scan is added later |

## 10. Changes from the merged spec

1. **T1 shrunk and moved.** No `baseline.tsv`, no counts, no stale-row check, no scan of docs or root files; a path allowlist of 6 entries; lands in slice 2 instead of 1a.
2. **T4 cut.** The `staging` case goes into the existing hook tests.
3. **T3** loses the "development differs from release" check. **T2** loses the "no other branch ruleset" check and checks floors by one tag instead of five parsers.
4. **Slices.** Spec slices 2 and 3 merge into slice 2; the docs slice becomes optional with no issue; the tests-tail slice is dropped.
5. **Guard version bump added.** The merged spec bumped only the pre-push hook. The guard also has a version line that the claim checks (`orca_worktree.py:1021,1168-1169`) and tests pin (`test_launch_level_guard.py:267,4928`). A guard edit without a bump leaves a stale installed guard passing the check with no `staging` in its protected arm.
6. **`roles(root, *required)`** instead of a bare `roles(root)`, so a missing `staging` in a one-branch repo errors only where asked and says what to add.
7. **Fact corrected: pr-submit's default base.** The merged spec (sections 1 and 4, hole 5, question 2) says the default today is the release branch because `refs/remotes/origin/HEAD` points to it. Re-checked: that local ref is `refs/remotes/origin/master` but GitHub's default branch is `integration`, and pr-submit reads GitHub (`pr-submit.md:51`). So hole 5 is only `reflect/config.py`, and `CLAUDE.md:67` is just the fallback `gh pr create` form, not a workaround.
8. **`evals.json` is allowlisted, not converted** (a prompt fixture). `CLAUDE.md` is edited in slice 2 but not scanned.
9. **Mirrors are copied by hand** (no Makefile target writes `plugins/`), and `orca_worktree.py` has no mirror (0 tracked copies).
10. **Owner decision of 10 Dec applied.** The role word "daily" is now "development" (a role is a location, not a branch). The `remote` role is dropped: three keys, `origin` typed not read, no `--remote` argument, no remote part in the reader or T3. The Coder file has two keys. Section 4 is the owner's HANDOFF text word for word, so the block no longer says that a file with no `development` key is an error; section 4 keeps that reading as a note.

## 11. Deliberately left out

Considered and cut, with the reason.
- **Hooks reading the file, and a union of floor plus file plus the local `origin/HEAD` target.** Cannot be built in the guard (no repo, `launch-level-guard.sh:506-507`) or safely in the pre-push hook; an agent can edit the file.
- **`baseline.tsv`, per-file hit counts, stale-row checks, a `branch-names-ok:` marker, scans of `tests/`, `docs/` and root files.** Section 2 explains each.
- **T4, a new mirror test, a docs slice as a scheduled issue, the tests-tail slice.**
- **A role table or generated page in docs, a generator for workflows or rulesets, a schema validator.** Both GitHub-read kinds must be committed anyway; the test gives the same safety.
- **Filling names at install or `make sync-dev`; shipping the file with the install.** The first fails `make verify-sync` (`Makefile:178`) and bakes one repo's names into skills that run in Coder; the second is wrong in every other repo.
- **Failing closed in the hooks when the file is missing, or a hard default in hooks.** The floor already does the job, and a missing file would block every push in every repo without one.
- **An environment variable, a file per role, branch patterns, many release lines, a `protected` or `default` key, `previous` or alias keys, a loader library, a settings framework, a cache.** No need traced; the brief bans them.
- **JSON, YAML, TOML or a sourceable shell file.** Each needs a second parser or runs agent-editable code in a guard.
- **A new command or skill for the file** (for example a "show branch roles" command). `cat` of an 8-line file does it.
- **Renaming ruleset files to role names, converting every literal `origin`** (the guard accepts only `origin`, `launch-level-guard.sh:866`, so a remote rename makes it refuse pushes: closed, not open), **dropping the `branches:` filter from workflows, a live check of GitHub rulesets, rewriting `release-procedure.md` here, roles for GitHub-side settings.**

## 12. Not checked (UNVERIFIED)

- GitHub's filtering of a PR run by its base branch, and whether GitHub retargets open PRs on a rename: from memory.
- Whether `apply_org_rulesets.py` and `complexity_facts.py` import `superclaude` outside `uv run`.
- Which of the six `tests/org_rulesets/` tests need an edit; whether a `complexity_facts` test asserts the literal `main`; which test pins `reflect/config.py`'s default; whether `test_launch_prompt_handoff.py` and `test_project_claude_md_absolute_rules.py` read text slice 2 changes.
- Whether any script other than the by-hand copy refreshes `plugins/superclaude/`.
- Whether the quoted-name form in T1 hits unrelated `"main"` strings in `src/`.
- That the live GitHub rulesets match the committed files, the merge queue, and required-check names.
- The `jq` read that both branch rulesets hold only `deletion`, `non_fast_forward`, `pull_request` (carried from the merged spec, not rerun).
- Cost of adding the staging value to the three workflow lists (extra CI minutes).
- Read and re-checked in this run: the hook lines, `vcs_rules.py:36`, `orca_worktree.py:1021,1022,1168-1169,1386,1508`, `apply_org_rulesets.py:7,40,69-77,85-93`, `complexity_facts.py:32,180,188`, `reflect/config.py:44,106-107,259,312`, `defaults.py:28`, `test.yml:5,7`, `test_install_hooks.py:1140-1160`, `test_rules.py:26`, `test_branch_protection_rulesets.py:19-22`, `pr-submit.md:51`, `CLAUDE.md:67`, `Makefile:65,68-71,178`, and the `git config` versus `configparser` behaviour (temp folder, 2026-12-10). Carried unchecked from the merged spec: `generate.py:211`, `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25`, `merge-gate.md:5`, `auggie-review.md:37,113`, `impact.md:23`, `launch-prompt.md`, `worker-brief.txt:30`, `commands.md:284`, `codegraph.md:92`, `PULL_REQUEST_TEMPLATE.md:35`.
- The design was not reviewed by an independent reader.
