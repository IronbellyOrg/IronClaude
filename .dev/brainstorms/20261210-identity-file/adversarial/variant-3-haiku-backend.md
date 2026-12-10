# Variant 3 (backend lens): branch identity file

Lens: read contract, fail-closed hooks, repos with other names, rename rollout.
Checked against worktree HEAD 8ba750f63. Anything not read is marked UNVERIFIED.

## 1. Where it lives, format, roles, behaviour when absent

**Path:** `.github/branch-roles.ini` in each repo. It sits next to `.github/rulesets/`, which it must agree with. GitHub does not read it.

**Format:** git-config style, so bash can read it with `git config -f` and Python with `configparser` (Python 3.10, no `tomllib`: `pyproject.toml:16`).

```
# Branch roles. One edit here renames a branch; tests tell you what else to touch.
[roles]
	daily = integration
	staging = staging
	release = master
	remote = origin
```

**Roles:** `daily`, `release`, `remote` are required. `staging` is optional. Nothing else: no `previous`, no aliases. Two roles may share a value (Coder: `daily = main`, `release = main`, no `staging`).

**Read contract (one answer, every reader):**
- A value is one plain branch name: `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$` (the pattern the pre-push hook already uses, `launch-level-pre-push.sh:32`), no `..`, no `//`, no `refs/`. This is also the check `render_branch` makes (`apply_org_rulesets.py:72`).
- Each key appears once, `#` comments on their own line, LF line ends, UTF-8 with no BOM.

| State of the file | Python and scripts | Skill or command text (`git config -f ... --get roles.X`) | Protection hooks |
|---|---|---|---|
| Missing | raise one error: "no .github/branch-roles.ini in <root>"; a script exits with its failed code (69 in `apply_org_rulesets.py:28`) | prints nothing, exit 1; the text says stop and tell the person, never guess | not read (see below) |
| Empty, or no `[roles]` | same error, names the missing key | same | not read |
| Duplicate key, bad value, CRLF, BOM | error names file and line (`configparser` strict) | `git config` silently takes the last duplicate; the CI test (section 5) is the guard | not read |
| Role not defined (`staging` in Coder) | error "role staging is not defined in this repo" | exit 1 | skipped |
| Unknown key | ignored at run time, CI test fails | ignored | n/a |

No default value anywhere. A typed default (`integration`, `master`) is the typed name we are removing, and `reflect/config.py:42-44` already says the wrong base "would compute the WRONG base".

**Fail-closed decision for the safety hooks: they do NOT read the file.** Three places protect branches: the L1 guard (`launch-level-guard.sh:873`, text `:60`), the L2 pre-push hook (`launch-level-pre-push.sh:19`) and `vcs_rules.py:36` (with `safety.md:7` and the `orca_worktree.py:1508` self-test). Reasons:
1. The guard is repo-agnostic: its payload parse reads only `session_id` (`launch-level-guard.sh:214`), and `:506-507` says there is no cwd fallback. It has no repo to read from.
2. The pre-push hook trusts nothing in the work tree: its data file is owner-checked and mode-checked (`pre-push.sh:36-55`) and the header says no file is written and git is never called (`:12-13`). A branch list in an agent-writable work-tree file would let an agent edit its own wall.
3. A reader adds failure modes (missing, malformed) to the one script whose job is to be dependable.

So each site keeps a typed, append-only FLOOR of every name the repo has used (`main master integration staging`), each floor line tagged `# identity-floor`. A test (section 5) fails when the file names a branch a floor lacks. Cost: renaming the daily or release role is one file edit plus a test-forced append to at most 5 floor lines. A floor never shrinks, so a stale floor only over-protects.
One exception that reads the file: `vcs.py` already adds the `origin/HEAD` target at run time (`vcs.py:287-295`) and treats a missing one as a notice (`:312-317`). It adds the file's branch roles the same way (floor plus file plus origin/HEAD). A bad file there is a notice and the floor stays, so it is no weaker than today.

**Repos with other names (Coder, `main` only).** The file is 3 lines (`daily = main`, `release = main`, `remote = origin`). The floor already protects `main` (`guard.sh:873`, `pre-push.sh:19`). `pr-submit` and `post-release` keep using the repo default branch (`pr-submit.md:51`, `sc-post-release-protocol/SKILL.md:348`, taken from the context file, not re-read) and read no file, so a repo with none still works for them. Side effect to accept: in any repo a governed session cannot push a branch literally named `staging`, `integration` or `master`.

**Rename rollout across the three branches and CI (example: `integration` becomes `develop`).**
1. PR into daily: edit the file; add `protect-develop.json` from `render_branch("develop")` (`apply_org_rulesets.py:69-77`); add `develop` to the 4 `branches:` lines (`test.yml:5,7`, `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25`); append `develop` to the floors; bump `launch-level-pre-push-version` (`pre-push.sh:2`) and `L2_VERSION_LINE` (`orca_worktree.py:1022`) so a claim refuses a stale hook (`:1386`). Old names stay listed: the tests check that every role is covered, not that lists are equal, so old and new triggers coexist and there is no two-phase ordering.
2. A person renames the remote branch, applies the new ruleset (`branch-protection.md:37-39`) and deletes the old ruleset by hand, because `apply_org_rulesets` never edits or deletes (`:3-4`). Whether GitHub retargets open PRs on rename: UNVERIFIED. The default-branch setting and required-check names: UNVERIFIED (not readable from here).
3. The change reaches staging and release by the normal promotions. Until then those branches hold the old file, and each branch's tests pass on its own copy, because each test compares a branch's file with that same branch's workflows and rulesets.
4. Run `superclaude install` so `~/.claude/hooks` gets the new floors. A later cleanup PR drops old names from the lists.
`staging` is created only after slice 1b is in daily, so the new branch inherits the file, the ruleset and the triggers.

## 2. How each kind gets the real names

**(a) Code and tests: read at run time through one function.** `roles(root) -> dict` in `src/superclaude/cli/branch_roles.py` (about 25 lines: `configparser` with `strict=True`, the value check above, one error class). It is a function, not a loader library. Used by `issue_watch/defaults.py:28`, `reflect/config.py:42-44`, `scripts/apply_org_rulesets.py:40`, `scripts/complexity_facts.py:32` and the tests. Why simplest: the names are already module constants, so the change is a constant becoming a call. Two traps that the contract fixes:
- No read at import time. `APPROVERS_BRANCH` and `_DEFAULT_BASE_BRANCH` are read when the module loads (`config.py:259` uses it as a default argument), so a missing file would break every import in any folder. Make them resolved at call time (`None` default, resolve inside).
- Root is `git rev-parse --show-toplevel` of the current folder; scripts that live in the repo use their own `ROOT` (`apply_org_rulesets.py:32`). Whether `issue_watch` always runs inside IronClaude (it reads a file on the daily branch from GitHub, `generate.py:211`): UNVERIFIED, decide in the design. Whether `scripts/` can import `superclaude`: UNVERIFIED (editable install makes it likely).
- `apply_org_rulesets.branch_set` already keeps only branches that exist in the target repo (`:90`), so adding `staging` to `FIXED_BRANCHES` is safe for the other org repos.
Installed skill scripts (`vcs.py`) cannot import the package, so they carry their own 8 inline lines.

**(b) Skills, commands, core text: role words, plus one shell line only where a command needs a name.** Prose says "the daily branch". A command line says `git config -f "$(git rev-parse --show-toplevel)/.github/branch-roles.ini" --get roles.daily`, followed by "if this prints nothing, stop". Why: install and sync-dev only byte-copy, and `make verify-sync` compares by `diff` (`Makefile:178,210,236,262,288`), so filling names at install would fail it. Reading at the first step of every skill adds a step to skills that never need a name (most already use the repo default branch).

**(c) Docs: role words, no generated page.** One table in `branch-protection.md` states today's values; a test compares it with the file (section 5). Every other doc says "the daily branch" and links to that table. Why: a generator is a script plus a test for a 6-row table.

**(d) GitHub-read files: stay literal, a test makes them agree.** GitHub cannot read the file. The branch rulesets are identical but for name and ref, and `render_branch` already makes one from a name, so the test compares each committed ruleset byte for byte with `render_branch(role)`. No generator step, no copy to maintain by hand.

**Installed skills outside the repo:** the file is NOT shipped with the install. A skill reads the file of the repo in the current folder. Branch names belong to the repo being worked on (Coder has `main`), not to the install; a shipped copy would be wrong in every other repo.

## 3. Inventory summary

Source: `enrichment/inventory.tsv` (strict census, rerun with `enrichment/census.sh`; excludes `.dev/`, `docs/testing`, `docs/releases`, `CHANGELOG.md`). I counted the TSV; I did not rerun the census.

| Kind | Files | Note |
|---|---|---|
| a, code | 12 | 9 originals + 3 mirrors; 5 of the 12 are protection sites or their mirrors (2 hooks, `vcs_rules.py`) |
| a, tests | 46 | 11 recorded JSON fixtures; the rest assert this repo's names or build their own temp repo |
| b, skills and text | 10 | 8 originals + 2 mirrors (`core/RULES.md`, `safety.md`) |
| c, docs | 24 | |
| d, GitHub reads | 5 | 2 ruleset JSON, 3 workflows |
| Total real | 97 | 63 name `integration`, 66 name `master`, 0 name `staging` |
| Noise, dropped | 5 | the English noun in `document.md` and `sc-implement.md` copies, the `staging -> prod` template line |

**Mirrors:** 5 real rows, all under `plugins/superclaude/` (2 hooks, `vcs_rules.py`, `safety.md`, `core/RULES.md`). Never hand-edit them: change `src/` and regenerate. Whether `make build-plugin` refreshes the hook mirrors: UNVERIFIED.

**Promotion path: 12 files.** Slice 1: `.github/workflows/README.md`, `branch-protection.md`, `scripts/complexity_facts.py`, `tests/docs/test_branch_protection_rulesets.py`. Slice 3: `CLAUDE.md`, `sc-coordinator-protocol/refs/merge-gate.md`. Slice 4: `CONTRIBUTING.md`, `developer-guide/README.md`, `contributing-code.md`, `documentation-index.md`, `release-procedure.md`. Slice 5: `tests/docs/test_release_procedure.py`. The brief's "29" is not reproduced; 12 is what the TSV marks.

## 4. Slices (smallest first)

| Slice | What | Files | Own issue? |
|---|---|---|---|
| 1a | The file with today's names, `roles()`, tests T1 to T3 (section 5). No behaviour change. | 1 data file, 1 module, 3 new tests, 1 baseline TSV | yes; lands first |
| 1b-i | `staging` for GitHub: `protect-staging.json` (new), 3 workflow triggers, `workflows/README.md`, role table in `branch-protection.md`, `test_branch_protection_rulesets.py` | 6 existing + 1 new | yes |
| 1b-ii | `staging` for safety: floors in `launch-level-guard.sh`, `launch-level-pre-push.sh`, `vcs_rules.py`, `safety.md`, `orca_worktree.py` (+ version bump), `vcs.py` file read, 4 plugin mirrors, the hook and vcs tests | 5 + `vcs.py` + 4 mirrors + tests | yes; before the first promotion |
| 1b-iii | Scripts: `apply_org_rulesets.py:40`, `complexity_facts.py:32` (a PR from `staging` must count as a release PR), their tests | 2 + tests | can join 1b-i |
| 2 | Package defaults: `issue_watch/defaults.py`, `reflect/config.py`, `installer_sync_drift.yaml`, plus `test_default_branch_agreement.py` and `test_generate.py:269` | 3 + 2 tests | yes |
| 3 | Skill and core text to role words | 8 (1 mirror) | yes |
| 4 | Docs to role words | 22 | yes; hold `release-procedure.md` until the `release` skill work lands (overlap UNVERIFIED) |
| 5 | Tests that assert this repo's real names | 34 | optional; most stay baselined |

Slice 1 is 30 TSV rows (18 non-test, 4 of them mirrors, plus 12 tests), plus 7 new files (6 in 1a, `protect-staging.json` in 1b-i) and `vcs.py`. Slices 1a, 1b-i and 1b-ii are required before the `staging` branch exists. Slices 2 to 5 can run in any order after 1a; each deletes its files from the T1 baseline in the same PR.

## 5. Tests

Three new test files (slice 1a), plus edits to two existing ones. All plain pytest, no new dependency (`pyyaml` is already one, `pyproject.toml:38`).

**T1, a name typed again (`tests/identity/test_no_typed_branch_names.py`).** It scans `git ls-files` with the census patterns (`enrichment/census.sh:7`) for the file's role values plus the old names `main master integration staging`, with the census exclusions and `.github/rulesets/other-repos/`. It compares per-file counts with `tests/identity/baseline.tsv` (built from the 97 inventory rows). It fails when:
- a file not in the baseline has a hit: "path:line names branch X; use the role word or read the file";
- a baselined file has more hits than its baseline count;
- a baselined file has 0 hits (stale row: delete it, so each slice ratchets the list down).
A line tagged `identity-floor` is exempt (the 5 floor sites only). This is the single guard for kinds a to c; it lets slices land one at a time.

**T2, GitHub-read files disagree (`tests/identity/test_files_agree.py`).** Reads the file with `roles()` and fails when:
- a role value has no ruleset `protect-<value>.json`, or that ruleset is not byte-equal to `render_branch(value)` (name, ref, and every rule);
- a role value is missing from any of the 4 `branches:` lines in `test.yml`, `boundary-guard.yml`, `contract3-generator-constraint-lint.yml` (read with `yaml.safe_load`; the check is "covers", not "equals", so a rename can add the new name first);
- a floor site (`guard.sh`, `pre-push.sh`, `vcs_rules.py`, `safety.md`, `orca_worktree.py` self-test) lacks a role value: this is the fail-closed pin;
- the role table in `branch-protection.md` differs from the file;
- the file has an unknown key, a missing required key, or a value that breaks the contract.
`tests/docs/test_branch_protection_rulesets.py:19-22` (its `_BRANCH_FILES` literal) and `tests/core/test_default_branch_agreement.py:17-29` (it greps `^L2_PROTECTED=\((.*)\)$`, so keep that line shape) are rewritten to take the names from `roles()`.

**T3, the read contract (`tests/identity/test_roles_contract.py`).** A table of fixture files (missing, empty, no section, duplicate key, `refs/heads/x`, `a..b`, CRLF, BOM, unknown key, no `staging`, comments, tab or space indent) run through `roles()` and through the inline reader in `vcs.py`. Expected: good files give the same dict; bad files give an error that names path and key (`roles()`) or a notice with the floor unchanged (`vcs.py`).

**T4, hooks stay closed (extend `tests/hooks/test_launch_level_*.py`).** In a temp repo with no identity file, a governed push to `staging`, `main`, `master` and `integration` is refused (L1 `LL-PROTECTED`, L2 `L2-PROTECTED`). This pins that removing or breaking the file cannot weaken a hook.

## Deliberately left out

- **Hooks reading the file at run time.** Considered because the brief says shell hooks read it. Cut: no repo in the guard, an agent-writable file in the pre-push hook, new failure modes in a safety script (section 1).
- **A default when the file is missing.** Cut: it re-types the names; the one safe fallback (`origin/HEAD`) already exists where it is wanted.
- **Fill-at-install placeholders.** Cut: `make verify-sync` diffs byte for byte (`Makefile:178-288`).
- **Shipping the file with the install.** Cut: wrong in every other repo.
- **A generated docs page, a schema validator, JSON or YAML format.** Cut: a 4-line file and one table check do the job; bash cannot parse JSON or YAML without `jq` or an interpreter.
- **A `previous` or `alias` key for renames.** Cut: the "covers, not equals" test already lets old and new names coexist.
- **Environment-variable override, a file per role, branch patterns, many release lines.** Banned by the brief.
- **Converting the 34 test files.** Cut from the required path: 11 are recorded fixtures, about 20 build their own temp repo. They stay in the T1 baseline.
- **Changing the guard's `origin` regex (`launch-level-guard.sh:866`).** The `remote` role is read by docs and scripts; the guard only accepts `origin`, so a remote rename makes it refuse pushes (closed, not open).
- **Making workflow triggers drop their `branches:` filter** to avoid a literal list: CI cost UNVERIFIED.

## Open questions (my recommendation first)

1. **Do the safety hooks read the file?** Recommend NO (floor plus test).
   - No: rename is one file edit plus test-forced appends to 5 floor lines; hooks have no new failure mode.
   - Yes: a true one-edit rename, but the hooks gain missing and malformed states and trust a work-tree file, and the L1 guard needs a new payload field.
2. **No file in a repo: fail loudly or default?** Recommend loud, no default, except the existing `origin/HEAD` handling in `vcs.py`.
   - Loud: a skill that needs `daily` or `staging` stops with one line saying what to add.
   - Default: skills run unmodified in old repos, but the typed names come back and can be wrong (Coder has only `main`).
3. **Keep the `remote` role?** Recommend yes, required (the brief lists it, and `origin/<branch>` is typed in many files).
   - Yes: 4 keys; docs and scripts read it; the guard's `origin` stays typed.
   - No: 3 keys; `origin` stays typed everywhere.
4. **Path: `.github/branch-roles.ini` or the repo root?** Recommend `.github/`.
   - `.github/`: beside the rulesets it must match; not at the root.
   - Root: easier to find; one more root file in every repo, Coder included.
5. **Workflow and ruleset tests: "covers" or "equals"?** Recommend covers.
   - Covers: a rename needs no two-phase order and stale old names are harmless, at the cost of leftovers until a cleanup PR.
   - Equals: the lists stay exact, but a rename must land in one step across GitHub and the PR, which cannot be done atomically.
6. **Convert the 34 test files (slice 5)?** Recommend no; leave them baselined.
   - No: they keep asserting what they assert, and the baseline stops new typing.
   - Yes: fewer typed names in the repo, about 34 files of churn for no behaviour change.

