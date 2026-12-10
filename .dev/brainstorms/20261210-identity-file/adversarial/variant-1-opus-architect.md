# Variant 1 (opus, architect): the branch identity file

Persona: maintainability and extension scaffolding. Facts were rechecked in this worktree (HEAD 8ba750f63 = origin/integration) on 10 Dec 2026. Anything not rechecked is marked UNVERIFIED. Role words: daily (today `integration`), staging (new), release (today `master`).

## 1. Where it lives, format, roles, behaviour when absent

**Path:** `.github/branch-roles.conf`, tracked, one per repo. It sits in `.github/` because that is where the files GitHub reads already live, so the d-kind test (section 5) and the file are neighbours.

**Format:** git-config syntax (INI). Reason: it is the only format that bash, Python 3.10 and git itself all read with no new code. `git config -f <file> --get roles.daily` works from a shell hook; `configparser` (stdlib) works from Python. Python here is `>=3.10` (`pyproject.toml:16`), so `tomllib` is out. JSON or YAML would need `jq` or a Python call inside shell hooks. A sourceable `KEY=value` file is rejected on purpose: a guard hook would execute a file that an agent can edit.

```
# Branch roles for this repo. Everything else reads this file; a rename is one edit here.
[roles]
	daily = integration
	staging = staging
	release = master
	remote = origin
```

**Roles:** `daily`, `staging`, `release`, `remote`. Nothing else. `staging` is optional (a repo like Coder, with only `main`, has `daily = main`, `release = main` and no `staging` line). A test rejects any other key, so the file cannot grow into a settings file (section 5, test 5).

**When the file is absent** (the rule is by who is hurt, in three lines):
- Guards (the pre-push hook, the launch-level guard, `vcs_rules.py`): fail safe. They protect a floor of `main` and `master` plus the target of `refs/remotes/origin/HEAD`, plus whatever the file adds. This is the rule `sc-git-protocol/refs/safety.md:14` already states ("A resolved default only adds a name and never removes a fixed one"); the file becomes one more source that only adds. Editing the file can therefore never reduce protection below the floor.
- Skills and commands (text): the repo is single-branch, so every role is the repo's default branch (`gh repo view --json defaultBranchRef`, as `commands/pr-submit.md:51` already does). A skill needing `staging` stops and says "this repo has no staging role".
- Python tools that need a specific role (`apply_org_rulesets.py`, `reflect/config.py`, `issue_watch`): fail loudly, naming the file path. They run in this repo, where the file exists.

A file that exists but lacks `daily`, `release` or `remote`, or has a bad line, is an error everywhere. No silent default once the repo has opted in.

**Handoff to the other three pieces (the only thing this piece gives):** write role words; where a command needs the real name, the first step is `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root. A piece never types `integration`, `staging` or `master`.

## 2. How each kind gets the real names

One principle: **one file, one parser (git), read at run time, never copied into another file.** Only the call form differs by kind.

| Kind | Approach | Why it is the simplest that works |
|---|---|---|
| a, code | Read at run time with `git config -f`. Shell hooks call it once at the top. Package Python (`src/superclaude/cli/`, `scripts/`) calls one 12-line function `roles(repo_root)` in a new `src/superclaude/cli/branch_roles.py`, which runs the same git command. Standalone skill scripts (`vcs.py`, `orca_worktree.py`) run the same git command through the git runner they already have. | `vcs_rules.py` imports only the standard library (`vcs_rules.py:29-32`) and is copied to `~/.claude/skills`, so it cannot import the package; but `scripts/*.py` already import `superclaude` (`scripts/reflect_shadow_exit.py:50`), so they can. Using git as the only parser means bash and Python cannot disagree about the format. The function is one function, not a library: no cache, no schema, no env var. |
| a, tests | Tests that assert this repo's real names use a `roles` pytest fixture that calls the same function. Tests that build their own temp repo (`git init -b master`) keep their literals and carry a marker line `# branch-names-ok: own temp repo`. | A test that asserts "push to the release branch is refused" should follow a rename; a test that simulates a repo does not describe this repo and must not. |
| b, skills and commands | Role words only. Where a command must run with a real name, the text says: run `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root first. No placeholders. | Fill-at-install fails `make verify-sync`, which compares `src/superclaude` to `.claude/` with `diff -rq` (`Makefile:178`), and `superclaude install` is a byte copy with no placeholder step (`enrichment/codebase-context.md` section 4; not rechecked by me). It would also bake this repo's names into skills that run in Coder (`main`). Most b files need no name at all: they say "never push to `master` or `main`" (`launch-prompt.md:20,53`) or give an example (`impact.md:23`), and a role word does that job. |
| c, docs | Role words. The conf file (with its two-line header comment) is the reference page; each doc names it on first use. No generated page. Historical records (`docs/designs/`, `docs/memory/`) are exempt from the check, like the brief's other exclusions. | A generated page is a second place for the names plus a generator plus a drift check, to save readers one `cat` of a 6-line file. |
| d, GitHub reads it | Stay as typed. A test derives the expected names from the file and fails when they differ (section 5, tests 3 and 4). For rulesets the test compares each committed JSON to `render_branch(<role value>)` in `scripts/apply_org_rulesets.py`, which already builds a ruleset body from one template by name (`apply_org_rulesets.py:69-77`; docstring at `:70`). | GitHub cannot read the file (`on.push.branches` is static YAML; I ran `yaml.safe_load` on `test.yml` and got `{'push': {'branches': ['master', 'integration']}, 'pull_request': {...}}` under the key `True`, PyYAML's reading of `on`). Generating the workflows would add a generator and a generated-file check; a 15-line test gives the same safety. |
| Installed skills (outside this repo) | Not shipped with the install. They read `.github/branch-roles.conf` from the repo in the current folder. No file means the single-branch rule from section 1. | Branch names belong to the repo being worked on, not to the install. A shipped copy would be a second source that is wrong in every repo but one. |

**Guard security note.** Guards read a file an agent can edit. Because they union the file with the floor (`main`, `master`, origin/HEAD target), an edit can only add protection. Removing `integration` from the file would drop only the hook's own check; the GitHub ruleset `protect-integration` still blocks server side (UNVERIFIED that it is applied live; `branch-protection.md:37-39` says it is applied by hand). The hook is defence in depth, not the wall.

## 3. Inventory summary

Source: `enrichment/inventory.tsv` (103 lines: header, 97 real files, 5 noise rows; I recounted with awk). Strict census of explicit branch forms, excluding `.dev/`, `docs/testing`, `docs/releases`, `CHANGELOG.md` and other repos' rulesets. 63 files name `integration`, 66 name `master`, none name `staging`. The brief's 85 and 74 came from a looser search; I do not claim equality (`codebase-context.md` section 1).

| Kind | Files | Of which mirrors | Note |
|---|---|---|---|
| a, code | 12 | 3 (guard, pre-push, `vcs_rules.py` under `plugins/`) | 9 originals: 2 hooks, `vcs_rules.py`, `orca_worktree.py`, `apply_org_rulesets.py`, `complexity_facts.py`, `defaults.py`, `reflect/config.py`, eval suite yaml |
| a, tests | 46 | 0 | 11 are recorded JSON fixtures (permanent exclusion); 12 test the slice-1 code; 23 others, about half assert this repo's names, half build their own temp repo (split is an estimate, UNVERIFIED per file) |
| b, skills, commands, core text | 10 | 2 (`plugins/.../RULES.md`, `.../safety.md`) | 8 originals |
| c, docs | 24 | 0 | 9 are historical (`docs/designs` 7, `docs/memory` 2) |
| d, GitHub reads | 5 | 0 | 2 ruleset JSON, 3 workflows |
| **Total** | **97** | **5** | plus 5 noise rows dropped (the noun "integration", `staging -> prod`) |

**Mirrors.** The 5 real mirrors are byte copies of `src/` rows under `plugins/superclaude/`. They are never edited by hand: edit `src/`, run `make sync-dev` and `make verify-sync`. The 3 noise mirrors (`commands/sc-*.md`, `plugins/.../document.md`) are false positives.

**Promotion-path files: 12** (they describe the daily-to-release path; the brief guessed about 15 of 29). c, 7: `CONTRIBUTING.md`, `.github/workflows/README.md`, and `docs/developer-guide/{release-procedure,branch-protection,documentation-index,README,contributing-code}.md`. b, 2: `CLAUDE.md`, `sc-coordinator-protocol/refs/merge-gate.md` (line 5, "every pull request into `integration` or `master` needs one approving review"). a, 1: `scripts/complexity_facts.py:32` (`_RELEASE_BRANCHES = ("integration", "master", "main")`: a PR from one of these heads is a release PR). a-test, 2: `tests/docs/test_release_procedure.py`, `tests/docs/test_branch_protection_rulesets.py`. I rechecked the `complexity_facts.py` line and the list count; the other lines rest on `codebase-context.md`.

**Where names decide behaviour (the real risk, kind a, all rechecked):** `launch-level-pre-push.sh:19` (`L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration)`), `launch-level-guard.sh:873` (`master | main | integration) LL_CLASSES+='PROTECTED '`), `vcs_rules.py:36` (`PROTECTED_BRANCHES`), `orca_worktree.py:1508` (self-test over the three refs), `apply_org_rulesets.py:35,40`, `defaults.py:28` (`APPROVERS_BRANCH = "integration"`, used at `generate.py:211`), `reflect/config.py:44` (`_DEFAULT_BASE_BRANCH`). If `staging` is missing from these, a governed agent session can push to it. Everything else is words.

## 4. Slices

The extension scaffold is the ratchet: slice 1 lands a lint test with a **pending list** (`tests/branch_roles/pending.txt`, one path per line, every inventory file not yet converted). The lint fails on a typed name in any file not on the list, and also fails on a listed file that no longer has a name (stale row). From the day slice 1 merges, nothing new can be typed, and each later slice just deletes its rows. When the list is empty the file is deleted.

Counts are inventory rows; mirrors follow their source through `make sync-dev` and are not separate work.

| Slice | What | Files | Own issue? |
|---|---|---|---|
| **1a** protection | New `.github/branch-roles.conf`, `src/superclaude/cli/branch_roles.py`, the lint and pending list. Guards read the file: `launch-level-pre-push.sh:19`, `launch-level-guard.sh:873`, `vcs_rules.py:36` plus `vcs.py:290` (reads the file, passes names in; `vcs.py` is not in the inventory because it holds no literal), `safety.md:7,14,37`, `orca_worktree.py:1508`. `complexity_facts.py:32` (a PR from the staging head to release is a release PR). | 6 inventory originals + `vcs.py`, 3 new files, 4 mirrors, 5 tests (`test_launch_level_guard`, `test_launch_level_pre_push`, `test_complexity_facts`, `tests/vcs/test_preflight`, `test_rules`) | Yes: one issue with 1b. Must merge before anything is pushed to `staging`. |
| **1b** GitHub-read | New `protect-staging.json`; `apply_org_rulesets.py:35,40` takes names from the file; staging added to the three `branches:` lists (`test.yml:5,7`, `boundary-guard.yml:27`, `contract3-...yml:25`); `branch-protection.md` and `.github/workflows/README.md` say staging in role words. | 8 inventory originals (5 d, 2 docs, `apply_org_rulesets.py`), 1 new ruleset, 7 tests (6 in `tests/org_rulesets/`, `test_branch_protection_rulesets.py`) | Same issue as 1a, second PR. |
| **2** code defaults | `issue_watch/defaults.py:28`, `reflect/config.py:44`, `cli/eval/suites/installer_sync_drift.yaml` (what the suite does with names: UNVERIFIED). Read `daily`. | 3 | Yes, separate, small, independent. |
| **3** skills and text | `CLAUDE.md` (fallback command takes `--base "$(git config -f ... --get roles.daily)"`), `merge-gate.md:5` (becomes "a protected branch", which then includes staging), `launch-prompt.md:20,53`, `impact.md:23`, `auggie-review.md`, `core/RULES.md`. `evals.json` stays (exempt). | 7 (6 edited) + 1 mirror | Yes, separate. Do early: `merge-gate.md:5` is wrong the day staging exists. |
| **4** docs | 13 edited, 9 historical exempt. 5 are promotion docs (`release-procedure`, `developer-guide/README`, `contributing-code`, `documentation-index`, `CONTRIBUTING.md`); the release and release-testing pieces rewrite them anyway, so they convert there. The other 8 are a mechanical sweep. `docs/generated/.../contributor-workflow.md` is generated: fix its source (UNVERIFIED which). | 22 rows | The 5 ride in the other pieces' PRs; the 8 are one low-priority issue. |
| **5** tests tail | 23 test files: those asserting this repo's names move to the `roles` fixture; temp-repo ones get the marker. The 11 JSON fixtures stay. | 34 rows | No issue: one mechanical PR, or whoever touches a pending file. |

Why slice 1 is 14 originals and 12 tests, not the brief's "about 20": the 12 tests pin the old lists (`tests/docs/test_branch_protection_rulesets.py:20-21` pins only `protect-master` and `protect-integration`), so they change in the same PR.

## 5. Tests

Five tests in `tests/branch_roles/`, all landing in slice 1. Test 1 and 2 are the ratchet, 3 and 4 are the d-kind check, 5 proves a rename is one edit.

1. **`test_no_typed_names` (what fails when a name is typed again).** It lists tracked files with `git ls-files`, drops the exclusions (the brief's four, `plugins/` and the root `commands/ skills/ agents/` copies, `docs/designs/`, `docs/memory/`, fixture directories and `evals.json`, and two path exemptions for the census false positives `commands/document.md` and `GFxAI_Master_Documentation_Template.md`), then greps for the census's explicit forms (`origin/<b>`, `refs/heads/<b>`, `<b> branch`, `--base <b>`, `branches: [..<b>..]`, quoted literals in `.py`/`.sh`; the regex of `enrichment/census.sh`) with `<b>` taken from every value in `.github/branch-roles.conf`. A hit fails with `path:line: typed branch name 'staging'; say "the staging branch" or read roles.staging`. Two escape hatches, both visible in the diff: a line carrying `branch-floor` (the `main`/`master` floor in guards, about 4 lines) and, in `tests/` only, a file-level `branch-names-ok:` marker. Limit, stated plainly: it catches the explicit forms, not every word "staging" in prose. A new `git push origin staging` in a skill fails; a sentence "staging is where candidates sit" passes, which is correct.
2. **`test_pending_is_current`.** Every path in `pending.txt` must exist and must still contain a typed name; otherwise the test fails and says "delete this row". Without this the list only grows stale.
3. **`test_rulesets_match_roles` (d kind).** For each distinct role value `b`: `.github/rulesets/protect-<b>.json` exists, its `name` is `protect-<b>`, `conditions.ref_name.include` is `["refs/heads/<b>"]`, and the body equals `render_branch(b)`. A branch ruleset for a branch that is no role (outside `other-repos/` and the tag ruleset) also fails. This replaces the hard-coded dict at `tests/docs/test_branch_protection_rulesets.py:20-21`. Fails when: the conf changes and the JSON does not, or a JSON is edited alone. The message prints the fix (`git mv` plus re-render with `apply_org_rulesets.py`; exact subcommand UNVERIFIED).
4. **`test_workflow_branches_match_roles` (d kind).** For `test.yml` (push and pull_request), `boundary-guard.yml`, `contract3-generator-constraint-lint.yml`: the `branches` list equals the set of role values. `yaml.safe_load` returns the `on` key as `True`, so the test reads `doc[True]`. Fails when staging is dropped from a trigger or a rename misses one.
5. **`test_rename_drill` and file shape.** (a) The file has only the four keys; `daily`, `release`, `remote` are required. (b) Copy the real conf to a temp repo, set `daily = trunk`, then: the pre-push hook refuses a governed push to `refs/heads/trunk` and no longer reacts to `integration`; `vcs preflight` on `trunk` says protected; `roles()` returns `trunk`. (c) The shell read and `roles()` return the same dict for the real file. This is the one test that proves "a rename is one edit" for kind a, and that bash and Python cannot drift.

Already existing and kept: `make verify-sync` (mirrors), and `tests/cli/test_install_hooks.py` (plugin hooks equal source). Not tested, and cannot be from here: the live GitHub rulesets and the repository default branch setting (UNVERIFIED, not readable offline).

## Deliberately left out (considered and cut)

- **Fill-at-install placeholders.** Breaks `make verify-sync` (`diff -rq`, `Makefile:178`) and bakes one repo's names into skills that run in another.
- **A generated docs page.** A second copy of the names plus a generator plus a check; the 6-line conf is already the reference.
- **Generating workflows or ruleset JSON from the file.** Needs a generator and a generated-file check. The tests in section 5 give the same safety for about 30 lines, and GitHub reads committed files anyway.
- **Loader library, settings framework, env vars, plugin mechanism, caching.** One 12-line function and one git command do the job; the unknown-key test stops growth.
- **A file per role, branch patterns (`release/*`), many release lines.** Ruled out by the brief; nothing here needs them.
- **JSON, YAML, TOML, or a sourceable shell file.** Each needs a second parser or runs agent-editable code in a guard.
- **A `protected` list or `default` key in the file.** The floor plus the `origin/HEAD` target (`safety.md:14`) already cover it; one more list is one more thing to keep in step.
- **Failing closed in guards when the file is absent.** It would block every push in every repo that has no file. The floor is the safe default.
- **Converting every literal `origin`.** Only places that build a `<remote>/<branch>` ref read `remote`. `CLAUDE.md` says `origin` is the only remote.
- **Rewriting history docs, JSON fixtures, temp-repo tests.** They record the past or simulate another repo.
- **Dropping the `branches:` filters from the workflows** so they need no names. Changes what CI runs on stacked and feature PRs; cost UNVERIFIED. A test is cheaper than a CI behaviour change.
- **Reading the file from the release branch inside guards** (so an agent cannot edit it). Needs `git show` against a remote ref that may be stale; the floor plus the server-side ruleset already bound the damage.
- **A live check of GitHub rulesets or the default-branch setting.** Not testable offline; the apply step stays a person's `gh api` call (`branch-protection.md:37-39`).

## Open questions (each with my recommendation)

1. **Skills in a repo with no identity file: use the default branch, or stop?** Recommend: use the default branch for every role (single-branch repo).
   - Default branch: Coder and any other one-branch repo work with no file; `pr-submit` behaves as today (`pr-submit.md:51`).
   - Stop: a missing file is caught at once, but every other repo needs a 3-line file before any skill runs.
2. **Keep a hard floor of `main` and `master` in guards?** Recommend: yes.
   - Yes: a repo without a file, or a file with a typo, still cannot take a governed push to `main` or `master`; 4 lines carry `branch-floor`.
   - No: guards protect only what the file lists, so a missing file means no protection.
3. **Exempt `docs/designs/` and `docs/memory/` (9 files) from the lint?** Recommend: yes.
   - Yes: they stay as written records; the lint ignores them; slice 4 is 13 files.
   - No: 9 more edits that rewrite what past decisions said, with no gain for readers.
4. **Add `staging` to all three workflow triggers, or only `test.yml`?** Recommend: all three.
   - All three: a fix PR into staging passes the same boundary and generator-constraint gates as daily; extra CI minutes (cost UNVERIFIED).
   - `test.yml` only: cheaper, but two gates are skipped on exactly the PRs that fix release problems.
5. **Keep the `remote` key?** Recommend: keep (the brief lists it).
   - Keep: the few places that build `origin/<daily>` read it; a remote rename is one edit.
   - Cut: the file is three lines, and `origin` stays typed where it is today.

