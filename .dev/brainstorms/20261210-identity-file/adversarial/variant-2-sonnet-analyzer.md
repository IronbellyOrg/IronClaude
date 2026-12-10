# Variant 2 (analyzer): the branch identity file

Lens: what breaks when `staging` is added, proven from the code, and the least that fixes the cause. Checked in this worktree at HEAD 8ba750f63 (= `origin/integration`), 10 Dec 2026. Roles below: daily (`integration` today), staging (new), release (`master`).

## 0. What actually breaks (the root cause)

Today the typed names agree with each other: the protection lists, `complexity_facts.py` and the ruleset script all say integration, master, main. There is no drift to fix today. The cause is that one fact is typed in about nine code places in four languages (shell, Python, JSON, YAML), so the moment `staging` exists five of them go silent and nothing fails:

1. **Protection holes.** `launch-level-pre-push.sh:19` (`L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration)`), `launch-level-guard.sh:873` (`master | main | integration)`), `vcs_rules.py:36` (`PROTECTED_BRANCHES`), the self-test loop `orca_worktree.py:1508`. An unknown-actor push to `refs/heads/staging` is not refused (pre-push.sh:8-9: "refused only for those three refs").
2. **Wrong PR class.** `complexity_facts.py:32,180,188`: a PR whose head is `integration`, `master` or `main` is a release PR. A `staging` to `master` PR is counted as the work of an issue.
3. **No CI on staging.** `test.yml:5,7`, `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25` list `[master, integration]`. A push or PR to `staging` runs nothing. Both branch rulesets require no status checks (read with `jq`: empty list), so nothing blocks a merge either; the gap is silent.
4. **No staging ruleset.** `apply_org_rulesets.py:40` `FIXED_BRANCHES = ("integration","master")`; `branch_set` (:85-93) never adds `staging`. `branch-protection.md:37-40` applies the two files by hand.
5. **Wrong default.** `reflect/config.py:44` `_DEFAULT_BASE_BRANCH = "integration"` is wrong in any repo without that branch (the loud failure `base-unresolved` already exists at :107).

Everything else (docs, skill text, tests) is wording, not behaviour.

## 1. Where it lives, format, roles, behaviour when absent

- **Path:** `.github/branches.conf`, one per repo, tracked, beside the rulesets and workflows it must agree with. Not shipped by `superclaude install`: names belong to the repo being worked on (Coder has only `main`).
- **Format:** git-config style, no new parser. Tested here: `git config -f .github/branches.conf --get-regexp '^branches\.'` prints the four lines, and `configparser` reads the same file (Python >=3.10, no `tomllib`, `pyproject.toml:16`).

```
# Branch names of this repo. daily = where work lands, staging = release candidate,
# release = what is tagged. Renaming a branch starts with an edit here.
[branches]
	daily = integration
	staging = staging
	release = master
	remote = origin
```
- **Roles:** daily, staging, release, remote. Nothing else. No `protected` key (2a) and no `default` key (the GitHub default is read with `gh repo view`; pr-submit already does, `commands/pr-submit.md:51`). A one-branch repo (Coder) writes `daily = main`, `release = main` and omits `staging`.
- **No file, or a missing key:** fail loudly, no default, for every consumer that needs a role: "no `.github/branches.conf` (or no `branches.staging`) in this repo; this step needs it." A silent default is the bug being removed (`reflect/config.py:42-44`). Two exceptions, by design: the safety hooks keep a fixed list and never read the file (2a); pr-submit and post-release keep using the repo default branch (`sc-post-release-protocol/SKILL.md:348`) and read nothing.
- **Cost of a rename:** one edit to the file, GitHub settings (default branch, rulesets), and the safety lists (2a). The test in section 5 names every file still to touch.

## 2. How each kind gets the real names

**2a. Code, shell hooks, tests: two groups, two answers.**
- *Reads at run time (4 files):* `apply_org_rulesets.py` (replaces `FIXED_BRANCHES`), `complexity_facts.py` (replaces `_RELEASE_BRANCHES`), `reflect/config.py` (replaces the default), `tests/paid/harness.py:46` (`BASE_REF`). One 8-line function `branch_names(root)` over `configparser`, in one module of the package: not a library, no cache, no options. Simplest that works: this code runs in a checkout that has the file.
- *Pinned literal plus a test (5 files, 4 mirrors):* the two hooks, `vcs_rules.py`, the `orca_worktree.py` self-test, and `issue_watch/defaults.py:28` (`APPROVERS_BRANCH`). Reason from the code: the pre-push hook runs under `bash -p`, writes no file and never calls git (pre-push.sh:12-13), and the agent it governs can edit a file in its own worktree, so a protection list read from the repo is one the agent can lower. `issue_watch` runs as a daemon outside any repo and reads the trusted branch through the GitHub API, so a local file is the wrong source. These keep a literal list, extended to `main, master, integration, staging`, and test T2 fails when it lacks a name in the file. An old name staying protected after a rename is intended: an extra protected name is harmless, a dropped one is a hole.
- *Tests:* 44 files name a branch (corrected). About 9 pin real names and follow the file (section 4, slice 1 and 2). The other 35 build their own temp repo (`tests/skills/test_plan_gate.py:49` `make_repo(default="integration")`; `tests/hooks/test_launch_job_identity.py:1236` `--initial-branch=main`) or quote history (`tests/sweep/test_terminal_ask.py:75`). Leave those alone.

**2b. Skills, commands, core text the model reads: role words, plus one read line where a real ref is needed.** Evidence: only 8 files in installed text type a branch (section 3), and pr-submit and post-release type none. Rewrite to role words ("the daily branch", "never push to a protected branch"). Where an example needs a real ref (`auggie-review.md:37,113`, `impact.md:23`) write `origin/<daily>` and define it once with the single `git config -f` command. The new release-testing and release skills open with that same command and stop if it fails. Installed skills read the file from the repo in the current folder (`git rev-parse --show-toplevel`), never from `~/.claude/`. Rejected, fill at install or `make sync-dev`: `make verify-sync` compares by `diff` (`Makefile:178`), so filled text fails it, and the same install runs in repos with other names. (UNVERIFIED: that `install_*.py` has no placeholder step; I took that from the census.)

**2c. Docs: role words; the file is the reference page.** The file is 8 lines; a generated page would copy it and need its own drift test. Live docs say "the daily branch" and point to `.github/branches.conf`. Dated records (design docs, memory notes, swarm, reference stamps) stay as written.

**2d. GitHub-read files: a test, not a generator.** GitHub cannot read the file, and the rulesets are applied by hand anyway (`branch-protection.md:37-40`), so the committed JSON must exist regardless. Add `protect-staging.json` (a copy: the two existing rulesets differ only in `name` and `ref_name.include`, per the census; `render_branch` at `apply_org_rulesets.py:69-77` does exactly that). Add `staging` to the three `branches:` lists. T2 compares them to the file.

## 3. Inventory

Census (`enrichment/inventory.tsv`): 102 rows incl. 5 noise; 97 real: a 12, a-test 46, b 10, c 24, d 5. I re-derived the file list with my own grep (`origin/<b>`, `refs/heads/<b>`, `<b> branch`, `--base <b>`, `into <b>`, quoted literals) and read about 45 rows. The method holds; these rows are wrong:

| Row | Census | Correction (file:line) |
|---|---|---|
| `cli/eval/suites/installer_sync_drift.yaml` | a | comment only, `:8` "Nightly via CI scheduled job on the integration branch". No action. |
| `tests/core/test_project_claude_md_absolute_rules.py` | a-test | `:176` is a comment. False positive. |
| `tests/skills/test_workflow_archive.py` | a-test | `:609` noun, `:1196` comment. False positive. |
| `docs/generated/.../contributor-workflow.md` | c | `:134` "changed pytest integration" (the arrow pattern hit the marker). False positive. |
| `src/superclaude/core/RULES.md` and its plugin mirror | b | `:176,185,186` generic "never work on main/master", not a repo identity. Drop both rows. |
| `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` | missing | `:30` "never on master or main"; read by `issue_pipeline/brief.py:41`. Add as b. |
| `docs/designs/orchestrator-mode.md:677`, `sc-closeout.md:5`, `docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md:112`, `docs/swarm/rollback-procedure.md:42-48`, `docs/reference/review-panel-callers.md:3` | c | dated records ("merged on master", "from origin/master at 64dfc0e86"). Mark history, not live. |
| 3 files my own broader grep returned (`docs/designs/issue-watcher.md`, `issue-723.json`, `new-from-723.md`) | n/a | no explicit branch form on inspection. Not missed. |

Checked and correct: `auggie-review.md:37,113`, `impact.md:23`, `evals.json:19-20`, `merge-gate.md:5`, `launch-prompt.md:20,53`, `safety.md:7,37`, `orca_worktree.py:1508`, `CLAUDE.md` (7 lines), `tests/paid/harness.py:46`, `tests/vcs/test_rules.py:26`, `tests/org_rulesets/test_render.py:19-20,47`, `user-guide/commands.md:284`, `user-guide/codegraph.md:92`, `PULL_REQUEST_TEMPLATE.md:35`, the noise rows `commands/sc-document.md`, `commands/sc-implement.md`, `src/.../document.md`. Mirrors: the 5 mirror rows are byte-identical to source (`cmp`). `plugins/` holds 144 tracked files and has no copy of the other text files. UNVERIFIED: the other rows beyond the lines I read, and which of `issue-closeout-coordinator-route.md`, `issue-watcher-live-test.md`, `issue-watcher-setup.md`, `sc-issue-claim-pipeline-flag.md`, `sc-issue-launch-level-hook.md`, `docs/architecture/...` are history (I read 2 of the 7 design docs).

**Corrected counts (92 rows):** a 11 (8 files + 3 mirrors: the two hooks, vcs_rules, orca_worktree, apply_org_rulesets, complexity_facts, issue_watch/defaults, reflect/config); a-test 44; b 9 (CLAUDE.md, auggie-review, impact, evals.json, merge-gate, launch-prompt, worker-brief, safety.md + 1 mirror); c 23 (11 live, 12 probably dated records); d 5 (2 ruleset JSON, 3 workflows). Real mirrors: 4 (two hooks, vcs_rules, safety.md). The brief's 85 and 74 are loose counts; the census strict count is 63 and 66.

**Promotion path: 12, agree with the census** (not 29): `release-procedure.md`, `branch-protection.md`, `documentation-index.md`, `developer-guide/README.md`, `contributing-code.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `.github/workflows/README.md`, `merge-gate.md:5`, `complexity_facts.py:32`, `tests/docs/test_release_procedure.py`, `tests/docs/test_branch_protection_rulesets.py`.

## 4. Slices (smallest first)

**Slice 1: the file and `staging` itself (about 25 files, one issue).** Two commits so briefs 2 and 3 can cite the file early. **1a** (3 new files): `.github/branches.conf`, `tests/docs/test_branch_names.py` (T1, T3). **1b:** `protect-staging.json` (new); the 3 workflow lists; the 5 pinned literals (pre-push.sh, guard.sh, vcs_rules.py, safety.md, orca_worktree.py:1508) and their 4 plugin mirrors; `apply_org_rulesets.py` and `complexity_facts.py` read the file; `branch-protection.md` and `.github/workflows/README.md` describe the staging ruleset; tests updated: `test_branch_protection_rulesets.py:19-22`, `tests/vcs/test_rules.py:26` (from `==` to "contains"), `test_launch_level_guard.py`, `test_launch_level_pre_push.py`, `test_complexity_facts.py`, `test_render.py`; T2 added. Closes holes 1 to 4 of section 0. It is above the brief's 20 because of 4 mirrors and 3 new files.

**Slice 2: code reads the file (about 4 files, separate issue).** `reflect/config.py` and its default test (UNVERIFIED which test), `tests/paid/harness.py:46`, `tests/issue_watch/test_generate.py:269` (assert the pin against the file).

**Slice 3: installed text to role words (about 9 files, separate issue).** `auggie-review.md`, `impact.md`, `evals.json`, `merge-gate.md`, `launch-prompt.md`, `worker-brief.txt`, `CLAUDE.md`, plus `tests/skills/test_launch_prompt_handoff.py` and any test that pins them (UNVERIFIED: whether `test_project_claude_md_absolute_rules.py` reads the changed sections).

**Slice 4: live docs (about 8 files, separate issue).** `contributing-code.md`, `documentation-index.md`, `developer-guide/README.md`, `CONTRIBUTING.md`, `PULL_REQUEST_TEMPLATE.md:35`, `user-guide/commands.md:284`, `user-guide/codegraph.md:92`, `SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1469`. Not `release-procedure.md` or `test_release_procedure.py`: brief 3 rewrites that procedure, and editing it here means two edits to one file.

Slices 2 to 4 are independent of each other and of briefs 2 and 3. Only 1a blocks the other pieces; 1b blocks making `staging` real.

## 5. Tests (one new file, `tests/docs/test_branch_names.py`)

- **T1, a name typed again.** Takes the values in `.github/branches.conf` plus the known names `integration` and `master`. Scans tracked files under `src/`, `scripts/`, `.github/`, live `docs/` and root `*.md` for the explicit forms the census uses (`origin/<n>`, `refs/heads/<n>`, `--base <n>`, "`<n>` branch", `branches: [..<n>..]`, a quoted literal in `.py` or `.sh`). Fails with `file:line` and "use a role word, or add this file to ALLOWED with a reason". Not scanned: `.dev/`, `docs/testing`, `docs/releases`, `CHANGELOG.md`, dated-record docs, `plugins/` (held equal to source by `tests/cli/test_install_hooks.py:1142,1160`) and `tests/`. `ALLOWED` is a dict of path to reason: the pinned files ("pinned, see T2"), the file itself, and every not-yet-converted file tagged "slice N". It starts near 40 entries and shrinks as slices land; it is the progress meter. It cannot see the bare word `integration` in prose (a noun in 313 files), which is why it checks explicit forms only.
- **T2, files that disagree.** (i) For each of daily, staging, release: `.github/rulesets/protect-<name>.json` exists, its `name` is `protect-<name>`, `ref_name.include` is `["refs/heads/<name>"]`, and the body equals `render_branch(<name>)`; no other branch ruleset sits outside `other-repos/`. (ii) For `test.yml`, `boundary-guard.yml`, `contract3-generator-constraint-lint.yml`: `on.push.branches` and `on.pull_request.branches` (PyYAML parses the key `on` as `True`) equal the set of the three role values. (iii) Pinned literals: regex-parse `L2_PROTECTED` and the `case` arm at guard.sh:873, import `vcs_rules.PROTECTED_BRANCHES`, read `APPROVERS_BRANCH`; each must contain every file value, and `APPROVERS_BRANCH` must equal daily.
- **T3, file shape.** Keys daily, staging, release, remote exist (staging may be absent only where the test is told the repo has none); values are valid branch names; daily differs from release.
- A forgotten pinned literal fails T2(iii) with the file and the missing name. A forgotten workflow list fails T2(ii). A ruleset that disagrees fails T2(i).

## Deliberately left out

- **Generated reference page** (brief option): the file is the page; a generator needs its own drift test.
- **Hooks reading the file:** widens a hardened hook (`bash -p`, no git, issue 441 rules) and lets a governed agent lower its own protection.
- **Fill at install or sync-dev:** fails `verify-sync` and the other-repo case (2b).
- **Generating rulesets or workflow triggers from the file:** both are hand-applied or GitHub-read and must be committed anyway; the test gives the same safety without a generator.
- **A `protected` or `default` key, one file per role, branch patterns, old release lines:** no need traced.
- **Renaming ruleset files to role names:** the name is part of the ruleset contract (`render_branch` writes `protect-<branch>`).
- **Converting the 35 own-repo and history tests and the 12 dated docs:** they assert nothing about this repo's names.
- **Dropping the `branches:` filter on workflows:** cost on stacked PRs UNVERIFIED; adding one name is the smaller edit.
- **Rewriting `release-procedure.md`:** owned by brief 3.
- **GitHub-side names** (default branch setting, merge queue, required checks): not readable from the repo (UNVERIFIED).

## Open questions

1. **Do the safety lists read the file?** Recommend no (pinned literal plus T2(iii)). Yes: a rename is truly one edit, at the price of changing the hardened hooks, 4 mirrors and the issue 441 tests. No: a rename is the file plus a red test that lists the 5 literals to extend.
2. **Path.** Recommend `.github/branches.conf`. Repo root instead: easier to find, adds a root file and moves it away from the rulesets.
3. **Keep the `remote` key?** Recommend yes: the brief names it, and `origin/<daily>` forms are typed in 39 files (my `git grep -l` count, all kinds, excluding the same folders). Yes: one line that composes refs. No: text says `origin`, which `CLAUDE.md` already fixes as the only remote.
4. **Give the Coder repo a file?** Recommend yes, a separate small PR there (`daily = main`, `release = main`, no staging). Yes: the release skills work in Coder. No: they stop with the loud message there.
5. **Should T1 also scan `tests/`?** Recommend no. No: the 35 own-repo and history tests stay quiet. Yes: about 35 allow-list entries and no safety gained.
6. **Add `staging` to the three workflow lists?** Recommend yes. Yes: CI runs on staging at the cost of one more branch. Drop the filter instead: every PR runs CI (cost UNVERIFIED).
