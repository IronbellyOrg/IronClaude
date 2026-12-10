---
topic: "Brief 1: the branch identity file (release plan 20261208, briefs/01-identity-file.md)"
domain: architecture
strategy: systematic
depth: standard
status: success
adversarial_status: pass
convergence_score: 1.00
convergence_after_round_1: 0.77
base_variant: "V2 (analyzer lens, model label sonnet)"
created: 2026-12-10T00:40:00+00:00
source_tree: "HEAD 8ba750f63 = origin/integration; origin/master 51f0c9a13"
---

# Merged spec: the branch identity file (adversarial Step 5)

Base: variant 2 (V2). Changes from V1, V3 and the debate as listed in `refactor-plan.md`. Checked in this worktree at HEAD 8ba750f63 (equal to `origin/integration`; `origin/master` is 51f0c9a13), 10 Dec 2026. Tags: [V1] [V2] [V3] [plan #n]. Roles: daily (today `integration`), staging (new), release (today `master`).

## 0. Summary for the design step
1. One tracked file per repo, `.github/branch-roles.conf`, in git-config style, holds four roles: daily, staging, release, remote. Everything else reads it by role word; a rename starts with one edit there.
2. Code reads it at run time through one ~10 line function, resolved when called and never when a module loads. Skills and commands use role words and one read line. Docs use role words; the file is the reference page. Files GitHub reads stay literal and a test fails when they disagree.
3. The safety hooks (small scripts that refuse risky pushes) do NOT read the file. They keep a typed "floor" (a fixed list of names, `main master integration staging`) tagged `identity-floor` and pinned by a test; any hook edit bumps the hook version and re-pins its hash.
4. No file: a step that needs a role stops and says what to add. Two named exceptions: pr-submit's `--base` (falls back to the repo default) and post-release (reads nothing).
5. Staging is not safe to create until five holes close (section 4). Slice 1 (the first block of work) is one issue with three PRs: 1a file, reader, tests; 1b the files GitHub reads (rulesets are GitHub's branch-protection settings) and two scripts; 1c safety floors. A person creates `staging` only after 1c merged and `superclaude install` ran.
6. Census corrected to 92 real files (a 11, a-test 44, b 9, c 23, d 5; 59 name `integration`, 65 name `master`; 4 mirrors, which are tracked copies under `plugins/`; 12 on the promotion path). The brief's 85 and 74 are loose counts.
7. Tests: T1 a name typed again, T2 GitHub-read files and floors disagree, T3 file shape plus rename drill, T4 hooks stay closed with no file. T1 uses a "baseline" (the list of files still allowed to type a name, with counts) that shrinks slice by slice.
8. Owner decides: A-003 (staging ruleset, promotion by pull request), pr-submit's default base (changes today's default here), the Coder 3-line file, the file path and the word "generated", hook bump plus re-install before `staging` exists. "Pieces 2 and 3" below means the release-testing and release skills. [V2 base, plan A1 to A14]

## 1. Where it lives, format, roles, behaviour when absent
**Path.** `.github/branch-roles.conf`, one per repo, tracked, beside the rulesets and workflows it must agree with. All three variants chose `.github/`; the name `branch-roles` matches the word "role" used by the brief and every other piece. Not shipped by `superclaude install`: names belong to the repo being worked on (Coder has only `main`). [V1, V3 name; V2 format; plan #1]

**Format.** Git-config style, so `git config -f` reads it from shell and `configparser` (Python's built-in reader for this style) from Python. Python is `>=3.10` (`pyproject.toml:16`), so no `tomllib`. A sourceable shell file is rejected: a guard would run a file an agent can edit. [V1, V2]

Exact file text (today's values):

```
# Branch roles of this repo. daily = where work lands, staging = the release
# candidate, release = what is tagged, remote = the git remote name.
# Renaming a branch starts with an edit here; see docs/developer-guide/branch-protection.md.
[roles]
	daily = integration
	staging = staging
	release = master
	remote = origin
```

**Roles.** daily, staging, release, remote. Nothing else (no `protected`, no `default`, no `previous`). The GitHub default branch is read with `gh repo view`, as pr-submit already does (`commands/pr-submit.md:51`). A one-branch repo such as Coder writes `daily = main`, `release = main`, `remote = origin` and omits `staging`. [V2, V3]

**HANDOFF: how any piece refers to a branch.** Write role words ("the daily branch", "the staging branch", "the release branch"). Where a command needs the real name, run this one line from the repo root:

`git config -f .github/branch-roles.conf --get roles.<role>`

A remote ref is written `<remote>/<role>` and both parts come from that same line. A piece never types the real names, except where it states today's values. [V1 line; plan #1]

**No file, or a missing key (the exact rule).** "A step that needs a role name reads it with `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root and, if the file or that key is missing, stops and says what to add, never guessing a name; the only exceptions are pr-submit's `--base`, which falls back to the repo default branch when there is no file (a file that exists but has no `daily` key is an error, not a missing file), and post-release, which reads nothing." The new release-testing and release skills open with that one read for the role they need and stop if it fails. [R2-V2 P-F sentence plus V1 parenthesis; plan #2]

pr-submit's `--base` therefore defaults to `roles.daily` when the file exists and to the repo default when it does not. This CHANGES pr-submit's default in this repo, it does not keep it: `refs/remotes/origin/HEAD` points to `master` (checked), so today the default is the release branch, and `CLAUDE.md:67` types the daily branch as `--base` to work around it. That line goes. The text slice owns this (slice 3). Whether code beyond the command text resolves the base: a grep of `scripts/` and `src/superclaude/cli/pr_submit` for `defaultBranchRef` and `--base` found nothing; the slice author greps the rest. [plan #2; R2-V2 P-E]

**Read contract: five cases only.** A missing file is a state; a malformed one is an error. [V3 reduced; plan #10]

| Case | `roles(root)` in Python | the shell read |
|---|---|---|
| file missing | one error naming the path | prints nothing, exit 1 |
| no `[roles]` section | error naming the missing section | prints nothing, exit 1 |
| duplicate key | `configparser` strict raises | `git config` takes the LAST value silently; T3 is what catches it |
| bad value (not a plain branch name) | error naming file and key | returns it as is; T3 catches it |
| no `staging` | error only when `staging` is asked for | exit 1 for that key |

A plain branch name matches `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$`, the pattern the pre-push hook already uses (`launch-level-pre-push.sh:32`). [V3 pattern; plan #10]

**Python reader.** One function `roles(root)` in one package module (`src/superclaude/cli/branch_roles.py`, the name V1 and V3 gave), about 10 lines of `configparser`, no cache, no options. It is resolved when called, never when a module loads: `reflect/config.py:44` is a constant used as a default argument at `:259`, so a read at import time would break every import in a folder without the file; make those defaults `None` and resolve inside. Standalone skill scripts (`vcs_rules.py` imports only the standard library, `:29-32`) do not read the file. [V3 U-1, V2 size; plan #3]

## 2. How each kind gets the real names
One approach per kind. Each is the simplest that works because it adds no second copy of the names that could drift.

**(a) Code (Python and shell): read at run time, except the safety hooks.**
- Reads the file through `roles(root)`: `scripts/apply_org_rulesets.py` (replaces `FIXED_BRANCHES`, `:40`), `scripts/complexity_facts.py` (replaces `_RELEASE_BRANCHES`, `:32`), `src/superclaude/cli/reflect/config.py` (replaces `_DEFAULT_BASE_BRANCH`, `:44`). Why simplest: each name is already a module constant, so the constant becomes a call, resolved when called. Whether `scripts/apply_org_rulesets.py` and `complexity_facts.py` can import the package is UNVERIFIED (four other scripts do, e.g. `scripts/reflect_shadow_exit.py:50`). [V2, V3; plan #3]
- Pinned literal plus a test (the "floor"): the two safety hooks (shell scripts that refuse risky pushes), `vcs_rules.py:36` (`PROTECTED_BRANCHES`), the self-test loop `orca_worktree.py:1508`, `safety.md:7,37`, and `issue_watch/defaults.py:28` (`APPROVERS_BRANCH`). The floor is typed `main master integration staging`, each floor line tagged `identity-floor`, and an old name staying protected after a rename is intended: an extra protected name is harmless, a dropped one is a hole. Test T2 fails when a role value is missing from a floor. [V3 U-2; plan #4]
- `issue_watch` is a daemon outside any repo and passes `APPROVERS_BRANCH` into a GitHub fetch (`generate.py:211`: `"branch": APPROVERS_BRANCH`), so a local file is the wrong source: pinned, and T2 asserts it equals the daily value. [V2]
- Tests: the ones that pin this repo's real names in slice 1 stop pinning the old list (`tests/docs/test_branch_protection_rulesets.py:19-22` takes names from `roles()`; `tests/vcs/test_rules.py:26` changes from `==` to "contains"). Tests that build their own temp repo or quote history stay as written; a rename makes the ones that assert real names fail by themselves. [V2; plan #5]

**Hook exception, with proof lines.** The hooks keep a typed floor and never read the file (a "governed" push is one made by an agent session the hooks supervise):
- `launch-level-guard.sh:506-507`: "agent_id is never read here and there is no cwd fallback", so the guard has no repo to read from.
- `launch-level-pre-push.sh:12-13`: "no file is written and git is never called", and it runs under `bash -p`; `:36-55` (`l2_data`) trusts only an owner-checked data file; `:8-9` says an unknown actor is "refused only for those three refs".
- The agent a hook governs can edit a file in its own worktree, so a protection list read from the repo is one the agent can lower. A hook that also reads the file gains "missing" and "malformed" states in the one script that must be dependable. [V3 K-1, V2; debate K-1]
- Any edit to `launch-level-pre-push.sh` bumps `# launch-level-pre-push-version` (`:2`, now 3) and `L2_VERSION_LINE` (`orca_worktree.py:1022`; the check is at `:1386`, which returns `L2_WHY_NOT_INSTALLED` when the packaged hook lacks the line) and re-pins the sha256 in `tests/cli/test_install_hooks.py:1151-1152`. [V3 U-2; plan #4]

**(b) Skills, commands, core text the model reads: role words, plus the one read line where a real ref is needed.** Evidence: only 8 original files of skill, command and core text type a branch (section 3), and pr-submit and post-release type none. Text says "the daily branch", "never push to a protected branch". Where an example needs a real ref (`auggie-review.md:37,113`, `impact.md:23`) write `<remote>/<daily>` and define it once with the HANDOFF line. Installed skills read the file from the repo in the current folder (`git rev-parse --show-toplevel`), never from `~/.claude/`. Rejected: filling names at install or `make sync-dev` (the copy of `src/` into `.claude/`); `make verify-sync` (the check that the two agree) compares by `diff` (`Makefile:178`), so filled text fails it, and the same install runs in repos with other names. A grep of `install_*.py` for "placeholder" found nothing; the install being a plain copy is otherwise from the census (UNVERIFIED by me). [V2, V1, V3; plan #1]

**(c) Docs: role words; the conf file is the reference page.** No table, no generator, no generated page: a table puts the names in a second place and needs its own test. `branch-protection.md` gets one pointer line and the rename steps without names. This changes the brief's word "generated" on purpose (open question 4). Dated records (`docs/designs`, `docs/memory`) stay as written. [V2, V3; plan #7]

**(d) Files GitHub reads: a test, not a generator.** `.github/rulesets/*.json` (GitHub branch-protection settings applied by hand, `branch-protection.md:37-39`) and the `branches:` lists in three workflows must be committed regardless, so they stay literal. `protect-staging.json` is a copy: the two existing rulesets differ only in `name` and `ref_name.include`, and `render_branch` (`apply_org_rulesets.py:69-77`) writes exactly that. Strictness (T2): workflow lists COVER (each role value must be in each list; an old name may stay until a cleanup PR), ruleset files are EQUAL (one `protect-<value>.json` per role value, byte equal to `render_branch(value)`, no other branch ruleset outside `other-repos/`), hook floors COVER. Reason: a pull request's own CI run is filtered by its base branch, which is still the old name until the remote branch is renamed (GitHub behaviour from memory, UNVERIFIED), so equals would leave a rename PR with no CI; rulesets never trigger CI. [V2, V3; plan #6]

**Installed skills outside the repo.** The file is not shipped with the install. A skill reads the file of the repo in the current folder; no file means the no-file rule in section 1. [V1, V2, V3]

## 3. Inventory
Source: `enrichment/inventory.tsv`, 103 rows: 92 real, 11 noise dropped. Kinds: a = code that runs, a-test = tests, b = text the model reads, c = docs, d = files GitHub reads. A "mirror" is a tracked copy of a `src/` file under `plugins/superclaude/`; it is never hand-edited. [V2, plan #13]

| Kind | Files | Mirrors | Detail |
|---|---|---|---|
| a, code | 11 | 3 | 8 originals: the two hooks, `vcs_rules.py`, `orca_worktree.py`, `apply_org_rulesets.py`, `complexity_facts.py`, `issue_watch/defaults.py`, `reflect/config.py` |
| a-test | 44 | 0 | 11 are recorded JSON or JSONL fixtures; 12 sit in slice 1; the rest assert real names or build their own temp repo |
| b, text | 9 | 1 | 8 originals: `CLAUDE.md`, `auggie-review.md`, `impact.md`, `evals.json`, `merge-gate.md`, `launch-prompt.md`, `worker-brief.txt`, `safety.md` |
| c, docs | 23 | 0 | 9 dated records exempt by path (`docs/designs` 7, `docs/memory` 2) and 14 others, of which 3 more look like history (slice 4) |
| d, GitHub | 5 | 0 | 2 ruleset JSON, 3 workflows |
| **Real total** | **92** | **4** | 59 name `integration`, 65 name `master`, none name `staging` as a branch |

The 4 mirrors: `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `.../launch-level-pre-push.sh`, `.../skills/sc-git-protocol/scripts/vcs_rules.py`, `.../skills/sc-git-protocol/refs/safety.md`. They follow their source; the existing byte tests pin them (`tests/skills/test_git_protocol.py:303-318` compares the whole `sc-git-protocol` folder; `tests/cli/test_install_hooks.py:1142-1160` pins the hooks), so no new mirror test is needed. [V2; debate A-006]

**Corrections to the first census (97 rows to 92).** Dropped as comment-only or noun: `installer_sync_drift.yaml:8`, `tests/core/test_project_claude_md_absolute_rules.py` (`:176` a comment), `tests/skills/test_workflow_archive.py`, `docs/generated/.../contributor-workflow.md:134`; dropped as generic "never work on main" wording: `core/RULES.md` and its plugin copy. Added: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (`:30`, read by `issue_pipeline/brief.py:41`). Dated records marked history, not live: `docs/designs/*`, `docs/memory/*`, `docs/swarm/rollback-procedure.md:42-48`, `docs/reference/review-panel-callers.md:3`. [V2 K-4, U-5]

**The 12 promotion-path files** (they describe the daily-to-release path; the brief's "about 29" is not reproduced): `docs/developer-guide/release-procedure.md`, `branch-protection.md`, `documentation-index.md`, `docs/developer-guide/README.md`, `contributing-code.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `.github/workflows/README.md`, `sc-coordinator-protocol/refs/merge-gate.md` (line 5), `scripts/complexity_facts.py` (`:32`), `tests/docs/test_release_procedure.py`, `tests/docs/test_branch_protection_rulesets.py`. [V2, V1, V3; plan #13]

**The strict method, and why it differs from the brief's 85 and 74.** The brief's figures came from an 8 Dec search with another pattern. A loose word search finds `integration` in 313 files and `master` in 119, mostly the English noun. The census counts explicit branch forms only: `origin/<b>`, `refs/heads/<b>`, `<b> branch`, `branch <b>`, `--base <b>`, `into|against|onto|rebase|checkout <b>`, `branches: [..<b>..]`, arrows, and quoted literals in `.py` or `.sh`. Excluded: `.dev/`, `docs/testing`, `docs/releases`, `CHANGELOG.md`, `.github/rulesets/other-repos/`. It gives 63 and 66 on the raw 97; after the corrections above, 59 and 65. Equality with the brief is not claimed. [V1, V2]

**Rerun.** From inside the repo: `bash .dev/brainstorms/20261210-identity-file/enrichment/census.sh`. It prints one line per file with its names, and also writes `/tmp/ident-code-literals.tsv` (code-literal forms). Raw output sits in `enrichment/inventory-census-raw.tsv`; `inventory.tsv` is the corrected table with the slice column used in section 4. [V3; plan #13]

## 4. The five holes, then the slices
**The five holes that open the day `staging` exists.** Today the typed names agree with each other, so there is no drift to fix. The cause is that one fact is typed in about nine code places in four languages, so five of them go silent the moment `staging` exists, and nothing fails. This list is the acceptance check for 1b and 1c. [V2 section 0, plan #13]

| # | Hole | Where (checked) | Closed by |
|---|---|---|---|
| 1 | Protection: a push to `staging` is not refused | `launch-level-pre-push.sh:19` (`L2_PROTECTED`), `launch-level-guard.sh:873`, `vcs_rules.py:36`, `orca_worktree.py:1508`; hook comment `:8-9` "refused only for those three refs" | 1c |
| 2 | Wrong PR class: a staging-to-release PR is counted as an issue's work | `complexity_facts.py:32` `_RELEASE_BRANCHES`, used at `:180,188` on `headRefName` | 1b |
| 3 | No CI on staging, and nothing blocks a merge | `test.yml:5,7`, `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25` all `[master, integration]`; both branch rulesets hold only the rules `deletion`, `non_fast_forward`, `pull_request` (read with `jq`), no required status checks | 1b |
| 4 | No staging ruleset | `apply_org_rulesets.py:40` `FIXED_BRANCHES`; `branch_set` (`:85-93`) keeps only fixed names that exist plus the repo default, so adding `staging` is safe for other org repos | 1b |
| 5 | Wrong default base | `reflect/config.py:44` is wrong in any repo without that branch (loud failure `base-unresolved` exists, `:107`); pr-submit's default base is the release branch here (section 1) | slice 2 and slice 3 (neither blocks creating `staging`) |

**Slice 1: the file and `staging` itself. One issue, three PRs.** 30 inventory rows plus new files; it is above the brief's "about 20" because of 4 mirrors and 12 tests. Order: 1a, then 1b, then 1c. Both orders of 1b and 1c are safe because `staging` is not created until all three merged. A person creates `staging` only after 1c is merged AND `superclaude install` ran (hooks reach `~/.claude/hooks` only by install). [V3 shape, V2; plan #8]

- **1a, file, reader, T1, T3 (0 inventory rows, all new files, no behaviour change, so pieces 2 and 3 can cite it).** New: `.github/branch-roles.conf`, `src/superclaude/cli/branch_roles.py`, the T1 test with its `baseline.tsv`, the T3 test. Test folder name is for the design (V3 used `tests/identity/`).
- **1b, GitHub files and two scripts (17 rows).** d (5): edited `.github/workflows/test.yml`, `boundary-guard.yml`, `contract3-generator-constraint-lint.yml`; read by T2 but not edited `.github/rulesets/protect-integration.json`, `protect-master.json`. New: `.github/rulesets/protect-staging.json`, T2 (ruleset and workflow parts). c (2): `.github/workflows/README.md`, `docs/developer-guide/branch-protection.md`. a (2): `scripts/apply_org_rulesets.py`, `scripts/complexity_facts.py`. a-test (8): `tests/complexity_facts/test_complexity_facts.py`, `tests/docs/test_branch_protection_rulesets.py`, `tests/org_rulesets/test_apply.py`, `test_checks.py`, `test_cli.py`, `test_page.py`, `test_render.py`, `test_runner.py` (which of the six `org_rulesets` tests need an edit: UNVERIFIED).
- **1c, safety floors, version bump, sha re-pin, mirrors (13 rows).** a (4 source, 3 mirrors): `src/superclaude/hooks/scripts/launch-level-guard.sh`, `launch-level-pre-push.sh`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; mirrors `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`, `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py`. b (1 source, 1 mirror): `src/superclaude/skills/sc-git-protocol/refs/safety.md`, mirror `plugins/superclaude/skills/sc-git-protocol/refs/safety.md`. a-test (4): `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_pre_push.py`, `tests/vcs/test_preflight.py`, `tests/vcs/test_rules.py`. Not in the inventory: the version bump (`launch-level-pre-push.sh:2`, `orca_worktree.py:1022`), the sha re-pin (`test_install_hooks.py:1151-1152`), the T2 floor part, T4. How the plugin copies are refreshed (`make build-plugin` or a plain copy) is UNVERIFIED; the byte tests fail until they match.

Check: 0 + 17 + 13 = 30 rows = the slice column of `inventory.tsv`; mirrors 4, all in 1c; tests 12 (8 in 1b, 4 in 1c). [inventory.tsv, plan #8]

**Slices 2 to 5 (counts are inventory rows; each is its own issue except 5).** T1 scans about 35 rows (8 code, 8 text, 14 live docs, 5 GitHub-read); it does not scan `tests/`, `plugins/` or the 9 dated `docs/designs` and `docs/memory` files. "Deletes" means rows that leave `baseline.tsv`. [R2-V2 P-A, V3; plan #5]

| Slice | Rows | What | Deletes from the T1 baseline |
|---|---|---|---|
| 2 code defaults | 2 | `reflect/config.py` reads `roles.daily` at call time, plus its default test (which test: UNVERIFIED); `issue_watch/defaults.py:28` changes nothing, T2 pins it; `tests/issue_watch/test_generate.py:269` (asserts the daily name today) is the pin check. Optional: `tests/paid/harness.py:46` (`BASE_REF`, an inventory slice 5 row) reads `roles()` | 1 (`reflect/config.py`); `defaults.py` stays as reason `pinned` |
| 3 installed text | 7 | `CLAUDE.md` (the `--base` line at `:67` goes), `commands/auggie-review.md`, `commands/impact.md`, `evals.json` (V1 would exempt it; V2 converts it), `sc-coordinator-protocol/refs/merge-gate.md`, `sc-issue-protocol/templates/launch-prompt.md`, `cli/issue_pipeline/templates/worker-brief.txt`; pr-submit's default-base text. Do `merge-gate.md:5` first: it says "into `integration` or `master`", wrong the day staging exists. Tests that pin this text, e.g. `tests/skills/test_launch_prompt_handoff.py` (UNVERIFIED) | 7 |
| 4 live docs | 21 | 9 dated records never in the baseline; 8 files to convert (`contributing-code.md`, `documentation-index.md`, `developer-guide/README.md`, `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md:35`, `user-guide/commands.md:284`, `user-guide/codegraph.md:92`, `SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1469`); `release-procedure.md` is left to the release piece (it rewrites that procedure; editing it here is two edits to one file), as is `tests/docs/test_release_procedure.py`; 3 look like history (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` UNVERIFIED, `docs/reference/review-panel-callers.md:3`, `docs/swarm/rollback-procedure.md:42-48`): exempt by path or kept with reason `history` | 12 once all done (8 + 1 + 3) |
| 5 tests tail | 32 | tests outside slice 1: 11 recorded fixtures, 21 test files that build their own temp repo or assert real names. Not scheduled, no issue: they are not scanned and a rename fails the real-name ones by itself | 0 |

Baseline after all slices: 11 permanent rows: the 5 floor sites (two hooks, `vcs_rules.py`, `orca_worktree.py`, `safety.md`), the 5 GitHub-read files, and `issue_watch/defaults.py`. Slices 2 to 4 are independent of each other and of pieces 2 and 3; only 1a blocks other pieces, and 1b plus 1c block making `staging` real. [V2, R2-V2 P-D; plan #8, #13]

## 5. Tests T1 to T4 and the rename drill
All plain pytest, no new dependency (`pyyaml` is already one). T1 and T3 land in 1a, T2 in 1b (extended in 1c), T4 in 1c.

**T1, a name typed again (lands in 1a).** Scans tracked files under `src/`, `scripts/`, `.github/`, live `docs/` and root `*.md`; not `tests/`, not `plugins/` (held equal to `src/` by the byte tests in section 3), not `.dev/`, `docs/testing`, `docs/releases`, `CHANGELOG.md`, `docs/designs`, `docs/memory`, `.github/rulesets/other-repos/`. It looks for the census forms (section 3) of each role value (the value of daily, staging or release, not remote; same meaning in T2) plus the old names `main master integration staging`. It compares per-file hit counts with `baseline.tsv` (path, count, one-word reason such as `floor`, `github-read`, `pinned`, `history`, `typed`; built from the corrected 92 rows, about 35 scanned). A line tagged `identity-floor` is exempt. It FAILS when:
- a file not in the baseline has a hit: "path:line names a branch; use a role word, or add this file to the baseline with a reason";
- a baselined file has MORE hits than listed;
- a baselined file has ZERO hits (a stale row: delete it, so each slice shrinks the list).
Limit: it sees explicit forms only. The bare word in prose passes, which is right (`integration` is a noun in 313 files). [V3, V1 stale check, V2 reason; plan #5]

**T2, files that disagree (lands in 1b, floors added in 1c).** It reads the file with `roles()` and FAILS when:
- a role value has no `.github/rulesets/protect-<value>.json`, or its `name` is not `protect-<value>`, or `ref_name.include` is not `["refs/heads/<value>"]`, or the body is not equal to `render_branch(value)`; or a branch ruleset exists for a name that is no role (outside `other-repos/`; the tag ruleset is not a branch ruleset);
- a role value is missing from `on.push.branches` or `on.pull_request.branches` of `test.yml`, `boundary-guard.yml`, `contract3-generator-constraint-lint.yml` (PyYAML parses the key `on` as `True`, so read `doc[True]`);
- a role value is missing from a floor: the `L2_PROTECTED` array, the `case` arm at `launch-level-guard.sh:873`, `vcs_rules.PROTECTED_BRANCHES`, `safety.md`, the `orca_worktree.py:1508` loop; or `APPROVERS_BRANCH` is not the daily value.
A forgotten floor fails with the file and the missing name. `tests/docs/test_branch_protection_rulesets.py:19-22` is rewritten to take names from `roles()`. [V2, V3; plan #4, #6]

**T3, file shape, read contract and the rename drill (lands in 1a).** On this repo's real file: `daily`, `release` and `remote` exist, `staging` exists here, values match the branch-name pattern (section 1), no duplicate key, and `daily` differs from `release` (a one-branch repo such as Coder may share a value; T3 does not run there). Rename drill: copy the real file into a temp repo, set `daily = trunk`, and check that `roles()` and the shell read both return `trunk`. This is the one test that shows "a rename is one edit" for code and that bash and Python cannot disagree. [V2, V1 U-6; plan #10, #11]

**T4, hooks stay closed (lands in 1c).** Extend `tests/hooks/test_launch_level_guard.py` and `test_launch_level_pre_push.py`: in a temp repo with no file, a governed push to `main`, `master`, `integration` and `staging` is still refused. Pins that a missing or broken file cannot weaken a hook. [V3 T4; plan #4]

**What fails when a name is typed again:** T1, with `path:line`. **What fails when GitHub-read files disagree with the file:** T2, naming the ruleset, workflow list or floor and the missing value. **What a rename shows:** edit the file only, and T2 lists every ruleset, workflow list and floor still to touch; the tests that assert real names fail by themselves. Not testable offline: the live GitHub rulesets, the default-branch setting (UNVERIFIED). [V1, V2]

## 6. Rename rollout
No names, so it reads the same for any rename. Old and new names coexist because the tests check "covers" for workflows and floors, so there is no two-phase ordering.
1. PR into the daily branch: edit the file; add the new ruleset file (from `render_branch`) and the new workflow names first; append the new name to every floor; bump the pre-push hook version and re-pin its hash (section 2).
2. A person renames the remote branch by hand (whether GitHub retargets open pull requests on a rename: UNVERIFIED).
3. A person applies the new ruleset and deletes the old one by hand, because `apply_org_rulesets` never edits or deletes a ruleset (docstring, `apply_org_rulesets.py:4-7`). The default-branch setting and required-check names are GitHub settings, not readable from the repo (UNVERIFIED).
4. Run `superclaude install` so `~/.claude/hooks` gets the new floors.
5. Each branch holds its own copy of the file, so the rename reaches the staging and release branches by the normal promotions; each branch's tests pass on its own copy because each compares its own file with its own workflows and rulesets.
6. A later cleanup PR drops the old names from the lists. [V3 rollout; V2 "one edit plus GitHub settings plus safety lists"; plan #9]

## 7. Deliberately left out
Considered and cut, with the reason. Sources: all three variants and plan section C.
- **Hooks reading the file, and V1's union (floor plus file plus the `origin/HEAD` target) in the hooks.** Cannot be built in the guard (no repo, `launch-level-guard.sh:506-507`) or safely in the pre-push hook (`:12-13`, `:36-55`); an agent can edit the file. [V2, V3; plan C]
- **V1's `branch-names-ok:` markers, scan of `tests/`, and its slice 5.** Buys no safety that a rename test failure does not already give; about 35 more baseline rows. [R2 P-A; plan C]
- **V3's role table in `branch-protection.md`, its 10-case read table, its file read in `vcs.py`, its `.ini` extension and its "no default anywhere" absolutism.** A second copy of the names needs its own test; 5 read cases are enough; pr-submit's `--base` is the one named exception to "no default". [plan C]
- **Generating workflows or rulesets from the file, a generated docs page, a schema validator.** Both GitHub-read kinds are hand-applied or GitHub-read and must be committed anyway; the test gives the same safety without a generator. [V1, V2, V3]
- **Fill names at install or `make sync-dev`.** Fails `make verify-sync` (`Makefile:178`) and bakes one repo's names into skills that run in Coder. [V1, V2, V3]
- **Shipping the file with the install.** Wrong in every other repo. [V1, V3]
- **Failing closed in the hooks when the file is missing, or a hard default in hooks.** The floor already does the job and a missing file would block every push in every repo without one. [V1, V3]
- **An environment variable, a file per role, branch patterns, many release lines, a `protected` or `default` key, `previous` or alias keys, a loader library, a settings framework, a cache.** No need traced; the brief bans them. [V1, V2, V3]
- **JSON, YAML, TOML or a sourceable shell file.** Each needs a second parser or runs agent-editable code in a guard. [V1, V3]
- **Renaming ruleset files to role names.** The name is part of the ruleset contract (`render_branch` writes `protect-<branch>`). [V2]
- **Converting the 32 other test rows, and the dated docs.** They assert nothing about this repo's names or record the past. [V1, V2, V3]
- **Dropping the `branches:` filter from the workflows.** Cost on stacked pull requests is UNVERIFIED; adding one name is the smaller edit. [V1, V2, V3]
- **Converting every literal `origin`.** Only places that build a remote ref read `remote`; the guard keeps accepting only `origin` (`launch-level-guard.sh:866`, checked: the push regex names `origin`), so a remote rename makes it refuse pushes (closed, not open). [V1, V3]
- **Reading the file from the release branch inside the hooks.** Needs `git show` on a remote ref that may be stale. [V1]
- **A live check of GitHub rulesets or the default-branch setting.** Not testable offline; applying stays a person's `gh api` call (`branch-protection.md:37-39`). [V1, V2]
- **Rewriting `release-procedure.md` here.** Owned by the release piece. [V2, V3]
- **Roles for GitHub-side names** (default branch setting, merge queue, required checks). Not readable from the repo. [V2]

## 8. Open questions for the owner
Each has my recommendation first, then one line per answer saying what it does.

1. **A-003: is the staging ruleset a copy of the other two, and is promotion into staging a pull request?** All three variants assumed so; nobody confirmed it, so pieces 2 and 3 must. Recommend: yes, copy, promotion by pull request. [debate A-003; plan #14]
   - Yes (copy, pull request): `protect-staging.json` is `render_branch(<staging>)`, T2 stays simple, nothing new to build.
   - Promotion is a direct push or a fast-forward: the copied rules `non_fast_forward` and `pull_request` (both existing rulesets hold these plus `deletion`) block it, so staging needs its own ruleset shape, T2 needs a second expected body, and 1b grows.
   - Promotion by admin bypass: works with the copy, but it then depends on one person's bypass every time.
2. **Does pr-submit's default base change?** Recommend: yes, `roles.daily` when the file exists, repo default when it does not. [plan #2]
   - Yes: the `--base` line at `CLAUDE.md:67` goes and no daily PR needs `--base`; this changes today's default here (it is the release branch, because `origin/HEAD` points to it), and it needs the slice 3 author to grep for code beyond `pr-submit.md:51`.
   - No: pr-submit keeps the repo default (the release branch here), `CLAUDE.md` keeps a typed name, and every daily PR passes `--base` by hand.
3. **The Coder repo's file.** Recommend: yes, a 3-key file (`daily = main`, `release = main`, `remote = origin`, no `staging`) added by a separate small PR in that repo, not by this work. [R2-V2 P-F; plan #14]
   - Yes: the release skills work in Coder.
   - No: they stop there with the "add this key" message; pr-submit still works because it falls back to the repo default.
4. **File path and the word "generated".** Recommend: `.github/branch-roles.conf`, and the conf file itself is the reference page, so the brief's "one generated reference page" is dropped on purpose. [plan #7]
   - Keep that: no generator, no second copy of the names, no drift test for a page.
   - Repo root instead: easier to find, adds a root file in every repo (Coder too) and moves it away from the rulesets.
   - A generated page as the brief says: needs a generator plus a test that the page matches the file, to save readers one `cat` of an 8-line file.
5. **Bump the pre-push hook version and re-install before `staging` exists?** Recommend: yes, 1c bumps it, re-pins the hash, and a person runs `superclaude install` before creating `staging`. [plan #4, #8]
   - Yes: starting a worker on an issue (a "claim") checks the packaged hook for the expected version line (`orca_worktree.py:1386`) and a stale one is refused; the machines in use get the new floor.
   - No: sessions keep the old floor until someone re-installs, and a push to `staging` stays unrefused on that machine.
6. **Keep the `remote` key?** Recommend: yes, the brief names it and `<remote>/<daily>` forms are typed in many files (V2 counted 39 by `git grep -l`, not rerun). [V1, V2, V3]
   - Yes: one line composes remote refs and a remote rename is one edit; the guard still accepts only `origin` (`:866`).
   - No: three keys and `origin` stays typed.
7. **Add `staging` to all three workflow lists?** Recommend: yes, all three. [V1 Q4, V2 Q6]
   - All three: a fix PR into staging passes the same boundary and generator-constraint gates as daily, at the cost of extra CI minutes (cost UNVERIFIED).
   - `test.yml` only: cheaper, but two gates are skipped on exactly the PRs that fix release problems.
8. **Are the three history-looking docs exempt by path?** (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/reference/review-panel-callers.md`, `docs/swarm/rollback-procedure.md`). Recommend: exempt by path. [V2; merge executor, not in the plan]
   - Exempt: slice 4 is 8 files plus the release piece's `release-procedure.md`.
   - Keep with reason `history` in the baseline: 3 rows that never shrink, no path rule to maintain.

## 9. Facts not checked (UNVERIFIED)
- GitHub's filtering of a pull request opened for a rename (a PR run is filtered by its base branch, still the old name until the remote is renamed): from memory, not tested. Same for whether GitHub retargets open PRs on a rename. [V2, V3]
- Whether code beyond `pr-submit.md:51` resolves pr-submit's base: only `scripts/` and `src/superclaude/cli/pr_submit` were grepped (no hit); the rest of the pr-submit skill was not.
- Whether `scripts/apply_org_rulesets.py` and `scripts/complexity_facts.py` can import `superclaude` (four other scripts do).
- How the `plugins/` copies are refreshed (`make build-plugin` or a plain copy); the byte tests fail until they match.
- That `superclaude install` has no placeholder step: a grep for "placeholder" in `install_*.py` found nothing; the files were not read in full. [V2, census]
- Which of the six `tests/org_rulesets/*` tests need an edit; which test pins `reflect/config.py`'s default (V3 named `tests/core/test_default_branch_agreement.py`, not opened); whether `test_project_claude_md_absolute_rules.py` and `test_launch_prompt_handoff.py` read the changed text.
- The per-file split of the 21 test rows of slice 5 between "asserts real names" and "builds its own temp repo" (estimates). Only 2 of 7 design docs were read; whether `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` is history.
- Whether `evals.json` is converted (V2) or exempt (V1); whether `launch-level-guard.sh:60` (text) and `safety.md:37` need the `identity-floor` tag or a baseline count.
- That the live GitHub rulesets are applied as the committed files say (`branch-protection.md:37-39` says by hand), the default-branch setting, merge queue and required-check names.
- Cost of dropping the `branches:` filters or of adding `staging` to them (no data on stacked PRs).
- Lines carried from the variants and re-read here (all matched): the hook lines, `vcs_rules.py:36`, `orca_worktree.py:1022,1386,1508`, `apply_org_rulesets.py:40,69-77,85-93`, `complexity_facts.py:32,180,188`, `reflect/config.py:44,107,259`, `defaults.py:28`, `generate.py:211`, the four workflow lines, `pr-submit.md:51`, `test_install_hooks.py:1151-1152`, `merge-gate.md:5`, `branch-protection.md:37-39`, `tests/vcs/test_rules.py:26`, `tests/docs/test_branch_protection_rulesets.py:19-22`, `safety.md:7,14,37`, `CLAUDE.md:67`, `auggie-review.md:37,113`, `impact.md:23`, `launch-prompt.md:20,53`, `worker-brief.txt:30`, `commands.md:284`, `codegraph.md:92`, `PULL_REQUEST_TEMPLATE.md:35`, `...Developer-Guide...:1469`, `evals.json:19-20`. [V1, V2, V3; plan A13]
