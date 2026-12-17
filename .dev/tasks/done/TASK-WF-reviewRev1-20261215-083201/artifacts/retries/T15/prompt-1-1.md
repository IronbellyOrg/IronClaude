9498d4842d565399467e6b80ae889106ce6460a9
Review one task for spec compliance.

Task brief: ## Task 15: Route the identity design's size words to issue 1379

Covers review finding CR-15 (see ./source.md section 7 row CR-15 and section 6 table group A).

The identity design (`git show origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md`) still carries size words near its lines 19, 34, 38, 210, 212 and 323 ("about 12", "about 160", "about 50", "Nothing here comes near that ceiling"). Read issue 1379 with `gh issue view 1379 --repo IronbellyOrg/IronClaude` (it must be open). Post one comment on it with `gh issue comment 1379 --repo IronbellyOrg/IronClaude --body-file <file>`, the file made under a `mktemp -d` folder, quoting those lines and asking the owner whether the identity design text is covered by that issue. Save the comment text and its URL as `./artifacts/cr15-comment.md`.

Acceptance criteria (ids in source order):
T15.AC1: The comment exists on issue 1379 (URL read back with `gh api repos/IronbellyOrg/IronClaude/issues/1379/comments`), names the six places and quotes only design text, no personal data.
T15.AC2: No design file is edited by this task (the design lives on another branch, so the correction is the issue owner's decision).
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: 9498d4842d565399467e6b80ae889106ce6460a9
Diff against the start snapshot: 
--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/cr15-comment.md
# CR-15 comment on issue 1379

- URL: https://github.com/IronbellyOrg/IronClaude/issues/1379#issuecomment-7730107407 (posted 2026-12-15, read back through the comments endpoint)
- No design file was edited. Text posted, unchanged:

> Question for the owner of this issue: does it cover the size words in the branch identity design?
> 
> The design is `.dev/designs/20261210-identity-file/design.md` on the branch `clayphi/release-identity-file`. This issue lists the branch-names file and staging parity as in scope, and the design still states sizes as if they were targets. Six places, quoted from the design (line numbers as of that branch today):
> 
> 1. Line 19: "about 12 lines of `configparser`" (the one reader in `src/superclaude/cli/branch_roles.py`).
> 2. Line 34: "one read-only script, about 160 lines, not a skill and not installed" (`scripts/staging_parity.py`).
> 3. Line 38: "Model skill for style: `sc-closeout-protocol` (127 lines, 13 files, 3 scripts)" and "Nothing here comes near that ceiling."
> 4. Line 210: "(slice 4, `test_staging_parity.py`, about 50 lines)".
> 5. Line 212: "**Size against the ceilings.**" followed by "1 module (about 12 lines of code), 1 script (`scripts/staging_parity.py`, about 160 lines, slice 4), 5 test files counting `__init__.py` (about 230 lines in all)".
> 6. Line 323: "### 13.2 The parity script: `scripts/staging_parity.py` (about 160 lines)".
> 
> The design lives on another branch, so the branch-identity fix for issue 1388 does not edit it. Please say which applies:
> 
> - Covered: this issue's inventory lists the design text and removes the words. Nothing more is needed from issue 1388.
> - Not covered: the design owner edits the six places separately, and this issue's inventory lists the design under "Not edited here".
> 
> Pull request 1381 is the one that removes the limits, so the answer decides whether the design text goes with it.


--- new file (full contents): /tmp/impl-1388/identity-design.md
---
title: "Design: the branch identity file (release plan 20261208, piece 1)"
type: architecture
format: spec
status: draft for owner review (written unattended, no questions asked); updated 10 Dec 3:15 PM Central for the owner order that staging is set up completely (slice 4, section 13)
created: 2026-12-10
source: .dev/brainstorms/20261210-identity-file/merged-requirements.md
tree: HEAD 8ba750f63 = origin/integration (checked 2026-12-10)
---

Grounding: index_state: fresh (checked_at 2026-12-10T14:48:34Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/release-identity-file). Codegraph tool used: codegraph_status only. Every line cited below was re-read from the files with sed or Read in this run; the merged spec's line numbers were re-checked, not copied.

Roles used in this document: development (today the branch `integration`), staging (new, `staging`), release (today `master`). A role is a location, not a branch. The remote is not a role: `origin` is typed, not read (owner decision 10 Dec). Real names appear only where today's values are stated.

## 1. What gets built, and what is a skill

**The design in seven lines.**
1. One tracked file per repo, `.github/branch-roles.conf`, git-config style, three keys: development, staging, release.
2. One reader, `roles(root, *required)` in `src/superclaude/cli/branch_roles.py`, about 12 lines of `configparser`, read when called, never at import.
3. The safety hooks and four other safety lists do NOT read the file. They keep a typed "floor" (`main master integration staging`) on lines tagged `identity-floor`, and one test fails when a role value is missing from a floor.
4. Files GitHub reads (rulesets, three workflow `branches:` lists) stay literal; one test fails when they disagree with the file.
5. Skills, commands and docs use role words. Where a real name is needed they run one `git config -f` line (the HANDOFF block, section 4).
6. Slice 1 (one issue, three pull requests) makes `staging` safe to create. Slice 2 stops names being typed in installed text. Docs cleanup is optional.
7. Slice 4 (one issue, one pull request, then run steps) creates `staging` and sets it up completely, with everything the development and release branches have, CI and the two review bots included: an inventory read from live GitHub, one read-only parity script, and a throwaway proof pull request (section 13). Every pull request of this work is opened with `/sc:pr-submit --monitor 3`.

**Is this a skill? No.** It adds no command, no protocol skill, no `SKILL.md`, no `refs/`, `templates/` or `scripts/` folder inside a skill, no agent and no routing-guide entry. What it is:

| Part | Kind | Where it lives |
|---|---|---|
| `.github/branch-roles.conf` | data file, tracked, not shipped by `superclaude install` | repo |
| `branch_roles.py` | package code (`src/superclaude/cli/`), not an installed primitive, not mirrored under `plugins/` | package |
| `.github/rulesets/protect-staging.json` | copy of `render_branch(<staging>)` | repo |
| T1, T2, T3, T5 | pytest files in a new `tests/identity/` folder | tests |
| `scripts/staging_parity.py` (slice 4) | one read-only script, about 160 lines, not a skill and not installed | repo |
| a "Set up the staging branch" section (slice 4) | text added to the existing `docs/developer-guide/branch-protection.md` | repo |
| edits to hooks, `vcs_rules.py`, `orca_worktree.py`, `safety.md`, and the text of 6 files in slice 2 | existing files | `src/` and 4 mirrors |

The only skill-shaped work is the slice 2 edit of existing primitive text. It follows skill practice: lean text (a typed name is replaced by a role word; the one read line is added only where a real ref is needed), never a `src/superclaude/...` path in an installed primitive (CLAUDE.md rule), installed copy and project `.claude/` copy both work. Model skill for style: `sc-closeout-protocol` (127 lines, 13 files, 3 scripts): small fixed text, scripts only where a step must be exact. Nothing here comes near that ceiling. Pieces 2 and 3 ARE skills; they cite the HANDOFF block and choose their own layout.

**What must be registered** (UNVERIFIED items marked):
- New command, new protocol skill, `HOW-WE-WORK.md`: nothing (no new routing; the only hits for the two names in `HOW-WE-WORK.md` are the word "integration" in test-type lists, lines 169 and 338).
- `make sync-dev` then `make verify-sync` after editing `src/` primitives (slices 1c and 2); `.claude/` copies are never staged.
- Plugin mirrors: 4 tracked copies change in 1c (`plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `launch-level-pre-push.sh`, `skills/sc-git-protocol/scripts/vcs_rules.py`, `skills/sc-git-protocol/refs/safety.md`). No Makefile target writes `plugins/` (`build-plugin` writes `dist/`, `Makefile:65,68-71`), so they are copied by hand; UNVERIFIED that no other script does it. Existing byte tests pin them (`tests/cli/test_install_hooks.py:1140-1160`, `tests/skills/test_git_protocol.py:303-318`); no new mirror test.
- Tests: four new test files (T3, T2, T1, T5) plus the edits listed in section 6.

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
| `scripts/staging_parity.py` | The owner's order is zero gaps for `staging`. The inventory has about 20 items, each compared across three branches; by hand one is skipped. A read-only script prints pass or fail per item, and a pass is the proof nothing was skipped. A bare command list was rejected for that reason. | keep (about 160 lines, run once and again after a rename) |
| T5 (parity script test) | The script's one duty is never to print PASS for something it could not read or that differs. Only an offline fake shows that. | shrunk: one file, three cases |
| the throwaway proof pull request | CI triggers, the check names and the two review bots are only visible on a real pull request into `staging`. Nothing offline shows them. | keep (opened, read, closed without merging) |
| "Set up the staging branch" section in `branch-protection.md` | The commands that need admin rights must be written down exactly, or they live only in a chat. | shrunk: one section in an existing file |
| a permanent CI job that compares live GitHub settings | Would need an admin token in CI and would fail on every unrelated settings change. | cut (the parity run is one-off, and repeated after a rename) |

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
| 3 | no CI on staging; both branch rulesets hold only `deletion`, `non_fast_forward`, `pull_request` (no required checks; re-read live on 2026-12-10, section 13) | `test.yml:5,7` and the lists in `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25` | 1b (lists), shown running by the slice 4 proof |
| 4 | no staging ruleset | `apply_org_rulesets.py:40` | 1b (file), applied and checked by slice 4 |
| 5 | wrong default base in repos without the development branch | `reflect/config.py:44` | slice 2 |

Hole 5 is smaller than the merged spec said: it also listed pr-submit's default base as wrong here. It is not (section 10, item 7).

**How every pull request of this work is opened.** With `/sc:pr-submit --monitor 3`, no exceptions: 1a, 1b, 1c, the slice 4 pull request, and the throwaway proof pull request (section 13). The command opens the pull request on `IronbellyOrg/IronClaude` (never the upstream), waits for the Augment and Codex reviews, fixes confirmed findings of Medium severity or higher and failing checks, pushes, and replies to and resolves the comments it fixed. The base is the development branch for all of them except the proof pull request, whose base is the staging branch. Nothing is merged by the agent: a person merges.

**Slice 1: the file, the GitHub files and the safety floors that make `staging` safe to create. One issue, three pull requests, in this order.** `staging` is created only after 1b and 1c are merged AND `superclaude install` ran (hooks reach `~/.claude/hooks` only by install), and its creation and set-up are slice 4, not a step left open (section 13). Either order of 1b and 1c is safe because `staging` does not exist until both are in.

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

**Slice 4: set up `staging` completely. Own issue, one pull request (4a), then run steps. Detail in section 13.**
- 4a (pull request): `scripts/staging_parity.py`, `tests/identity/test_staging_parity.py` (T5), and the "Set up the staging branch" section of `docs/developer-guide/branch-protection.md` (in role words, with the admin commands).
- Run steps, in the build, after 4a, 1b and 1c are merged and `superclaude install` ran: create `staging` from the development tip, apply its ruleset, enable anything else the inventory names, run the parity script, run the proof pull request. The work is not finished until the parity script prints PASS for every item and the proof shows CI and both bots.

**Order and independence.** 1a blocks 1b, 1c (T2 reads the file) and the pieces that cite the file. 1b, 1c and 4a block creating `staging`. Slice 2 needs only 1a and does not block `staging`. Slice 4's run steps are the last thing in the build.

## 7. Tests

Plain pytest, no new dependency (`pyyaml>=6.0` is already one, `pyproject.toml:38`). Four new files in `tests/identity/` over the work (T3, T2, T1, T5).

**T3, the file and the rename drill (1a, `test_roles_file.py`, about 40 lines).** On this repo's real file: `development`, `staging` and `release` exist and no other key does; every value matches the branch-name pattern; no duplicate key (the strict read passes). Rename drill: copy the real file into a temp folder as `.github/branch-roles.conf`, set `development = trunk`, and assert that `roles()` and `git config -f ... --get roles.development` both return `trunk`, and that they agree on every key of the real file. Also the five read cases of section 3 (each `ValueError` case, and the shell exit 1 cases). It does not run in a repo without `staging` (Coder) because it tests this repo's file.

**T2, files that disagree (1b for rulesets and workflows, extended in 1c for floors; `test_github_files_and_floors.py`, about 90 lines).** Reads the file with `roles()` and fails, naming the file and the missing value, when:
- a role value (development, staging, release) has no `.github/rulesets/protect-<value>.json`, or its `name` is not `protect-<value>`, or its body differs from `render_branch(value)`;
- a role value is missing from `on.push.branches` or `on.pull_request.branches` of `test.yml`, `boundary-guard.yml` or `contract3-generator-constraint-lint.yml` (PyYAML parses the key `on` as `True`: read `doc[True]`);
- a floor file (the two hooks, `vcs_rules.py`, `orca_worktree.py`, `safety.md`) has no line tagged `identity-floor`, or a tagged line lacks a role value as a whole word;
- `issue_watch.defaults.APPROVERS_BRANCH` is not the development value.

**T1, a name typed again (slice 2, `test_no_typed_names.py`, about 50 lines).** Scans tracked files under `src/superclaude/` and `scripts/`. Not `plugins/` (held equal to `src/` by the byte tests), not `tests/`, `docs/`, `.github/` (T2) or `.dev/`. It looks for the explicit branch forms of the census: `origin/<n>`, `refs/heads/<n>`, `--base <n>`, `<n> branch`, `branch <n>`, and quoted `"<n>"` or `'<n>'` in `.py` and `.sh`, where `<n>` is any of `main master integration staging` or a role value. A line tagged `identity-floor` is ignored. A hit in a file that is not on the allowlist fails with `path:line names a branch; use a role word, or add the path to the allowlist with a reason`. The allowlist lives in the test file, one path and one word each: the two hooks, `vcs_rules.py`, `orca_worktree.py`, `safety.md` (`floor`), `issue_watch/defaults.py` (`pinned`), `evals.json` (`fixture`). The bare word in prose passes, which is right ("integration" is a noun in 313 files). Shortcut: the allowlist is by path, so a new typed name inside an allowlisted file is not seen; upgrade to per-file counts only if that ever happens. UNVERIFIED: the quoted `"main"` form may hit unrelated code in `src/`; the slice 2 author rewords or allowlists with a reason.

**Existing tests edited** are listed per slice in section 6. **What fails when:** a name typed again, T1 with `path:line`; GitHub-read files or floors disagree with the file, T2 with the file and the missing value; a rename edited in the file only, T2 lists every ruleset, workflow list and floor still to touch, and the real-name tests fail by themselves. Not testable offline: the live GitHub rulesets, the default-branch setting, required-check names. For `staging` these are read by the parity script of slice 4 (section 13), which is run, not part of the test suite.

**T5, the parity script cannot lie (slice 4, `test_staging_parity.py`, about 50 lines).** Runs the script's compare function with a fake read-only `gh` (no network). Three cases: every item equal across the three branches gives PASS for each item and exit 0; `staging` missing one rule of the master ruleset gives FAIL for that item and a non-zero exit; a read that answers 403 gives NEEDS-ADMIN (never PASS) and a non-zero exit. Without it a script could print green for an item it could not read.

**Size against the ceilings.** No `SKILL.md`, no command file, no agent. New repo files: 1 conf (8 lines), 1 ruleset JSON, 1 module (about 12 lines of code), 1 script (`scripts/staging_parity.py`, about 160 lines, slice 4), 5 test files counting `__init__.py` (about 230 lines in all).

## 8. Rename rollout

No names, so it reads the same for any rename. Old and new names coexist because workflows and floors are checked with "covers", so there is no two-phase ordering.
1. PR into the development branch: edit the conf file; add the new ruleset file (from `render_branch`) and the new workflow names; append the new name to every floor line; bump both hook versions and re-pin the pre-push sha (section 6, 1c).
2. A person renames the remote branch by hand (whether GitHub retargets open pull requests: UNVERIFIED).
3. A person applies the new ruleset and deletes the old one by hand: `apply_org_rulesets` never edits or deletes a ruleset (`scripts/apply_org_rulesets.py:7`). The default-branch setting is a GitHub setting, not held in the repo. After this step run the parity script of slice 4 (section 13) with the new names: it reads the live rulesets, the default branch and the checks, and prints a pass or fail per item.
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
| 9 | Does `staging` get required status checks? | No. Neither the development nor the release branch has one (both rulesets read live on 2026-12-10 hold only `deletion`, `non_fast_forward` and `pull_request`; no classic protection). `staging` matches them. The proof shows the CI checks run; they are not required | A required check on `staging` alone would make it stricter than the release branch it feeds. Required checks on all three: a separate decision, three ruleset edits, and check names that live in GitHub and not in this repo's files |
| 10 | Is the parity check a script, and is it kept? | A script (`scripts/staging_parity.py`), run once at set-up and again after any rename; not in CI | A command list in the runbook only: nothing to review as code, but about 20 items by hand and one is easily skipped. In CI: needs an admin token stored as a secret |
| 11 | Who creates `staging` and applies its ruleset? | A person with admin rights (Clay), with the exact commands of section 13. The agent does every read, the parity run and the proof pull request. The agent's token has the `maintain` role (not admin), and a launched session cannot make GitHub writes (`launch-level-guard.sh:76-78`) | The agent does the writes: Clay hands it an admin token in an ungoverned session. The guard still refuses a push to `staging` and any `gh api` write in a governed session, so this is only possible outside one |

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
11. **Owner order of 10 Dec, 3:15 PM Central applied.** `staging` must be set up completely, with no gap and nothing left for "the owner later": new last slice 4 (section 13) with a live inventory, a parity script (T5 tests it), a proof pull request and an order of run steps; every pull request uses `/sc:pr-submit --monitor 3`; assumed answers 9 to 11 added. The earlier text "a person creates `staging` and applies its ruleset by hand" is replaced by named steps, named commands and a check. The earlier "live check of GitHub rulesets" exclusion is narrowed (section 11).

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
- **Renaming ruleset files to role names, converting every literal `origin`** (the guard accepts only `origin`, `launch-level-guard.sh:866`, so a remote rename makes it refuse pushes: closed, not open), **dropping the `branches:` filter from workflows, a permanent live check of GitHub rulesets (only the one-off parity run of slice 4 reads GitHub, section 13), rewriting `release-procedure.md` here, roles for GitHub-side settings.**

## 12. Not checked (UNVERIFIED)

- GitHub's filtering of a PR run by its base branch, and whether GitHub retargets open PRs on a rename: from memory.
- Whether `apply_org_rulesets.py` and `complexity_facts.py` import `superclaude` outside `uv run`.
- Which of the six `tests/org_rulesets/` tests need an edit; whether a `complexity_facts` test asserts the literal `main`; which test pins `reflect/config.py`'s default; whether `test_launch_prompt_handoff.py` and `test_project_claude_md_absolute_rules.py` read text slice 2 changes.
- Whether any script other than the by-hand copy refreshes `plugins/superclaude/`.
- Whether the quoted-name form in T1 hits unrelated `"main"` strings in `src/`.
- Read live on 2026-12-10 (read-only, token role `maintain`): both branch rulesets hold only `deletion`, `non_fast_forward`, `pull_request`; there is no classic protection (404 on both) and no required status check. This replaces the figure carried from the merged spec.
- Not readable with this token, so read by the parity script under an admin token (section 13): ruleset bypass actors (shown as `null` to a non-admin), the Actions permission settings (403), webhooks, deploy keys, installed apps and org-level settings (need `admin:repo_hook` and `admin:org`).
- Whether the Augment and Codex apps filter by base branch in their own dashboards: nothing in this repo names a branch for them (`refs/review-retrigger.md:4-5` says they review on pull request open or on a comment). Settled only by the proof pull request (section 13).
- Whether the two path-filtered workflows run on a pull request into `staging`: shown by the proof commit touching one matching file each, not by reading.
- Cost of adding the staging value to the three workflow lists (extra CI minutes).
- Read and re-checked in this run: the hook lines, `vcs_rules.py:36`, `orca_worktree.py:1021,1022,1168-1169,1386,1508`, `apply_org_rulesets.py:7,40,69-77,85-93`, `complexity_facts.py:32,180,188`, `reflect/config.py:44,106-107,259,312`, `defaults.py:28`, `test.yml:5,7`, `test_install_hooks.py:1140-1160`, `test_rules.py:26`, `test_branch_protection_rulesets.py:19-22`, `pr-submit.md:51`, `CLAUDE.md:67`, `Makefile:65,68-71,178`, and the `git config` versus `configparser` behaviour (temp folder, 2026-12-10). Carried unchecked from the merged spec: `generate.py:211`, `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25`, `merge-gate.md:5`, `auggie-review.md:37,113`, `impact.md:23`, `launch-prompt.md`, `worker-brief.txt:30`, `commands.md:284`, `codegraph.md:92`, `PULL_REQUEST_TEMPLATE.md:35`.
- The first draft was not reviewed by an independent reader. The changes of 10 Dec 3:15 PM Central (sections 1, 2, 6 to 13) were reviewed by a fresh agent that did not write them; its result is in the follow-up commit message.

## 13. Slice 4: set up `staging` completely

Owner order of 10 Dec, 3:15 PM Central: `staging` gets everything the development and release branches have, CI included, with no gap and no step left for "the owner later". Real names appear only where today's values are stated; everything else says a role.

**What the agent's token can and cannot do (read 2026-12-10).** The login is `clayphi`, scopes `gist, project, read:org, repo, workflow`, repository role `maintain` (`permissions.admin` is false). It can read branches, effective rules, workflow files, check runs, reviews, comments, pull requests, projects and the Coder repo, push a feature branch, and open and close a pull request. It cannot: create a ruleset; see a ruleset's bypass actors (the API shows `null`); read the Actions permission settings (HTTP 403); list webhooks (needs `admin:repo_hook`); list installed apps or org settings (needs `admin:org`). A launched session is further limited: its guard refuses any `gh api` write (`launch-level-guard.sh:76-78`) and, after 1c, any push to the staging branch. So every write to GitHub settings is a printed command that Clay runs in his own shell; the agent runs every read, the parity script and the proof.

### 13.1 Inventory: every branch-related thing, read from live GitHub and the repo

"Verified by" names an item of the parity script (13.2) or a proof evidence (13.3). The development branch is `integration` today, the release branch `master`.

| # | Item | What the development and release branches have today (read) | How `staging` gets it | Who | Verified by |
|---|---|---|---|---|---|
| 1 | Branch rulesets | `protect-integration` (id 28081844) and `protect-master` (28081845), both active: rules `deletion`, `non_fast_forward`, `pull_request` (1 approving review, code-owner review required, stale reviews dismissed on push, merge, squash and rebase allowed). Bypass actors are not visible to a non-admin. | `.github/rulesets/protect-staging.json` (1b), POSTed | Clay, admin (R2) | `ruleset-rules`, `ruleset-file`, `ruleset-bypass` |
| 2 | Tag ruleset | `protect-release-tags` (28081842) on `refs/tags/v*`. Not branch-scoped. | nothing to do | nobody | listed unchanged by `ruleset-rules` |
| 3 | Classic branch protection | none on either (HTTP 404 on both) | none | nobody | `classic-protection` |
| 4 | Required status checks | none on either (not in the rulesets, no classic protection) | none (assumed answer 9) | nobody | `required-checks` |
| 5 | Merge methods, auto-merge, delete-branch-on-merge, update-branch, web sign-off | repository-wide: merge, squash and rebase allowed; auto-merge off; delete-on-merge off; update-branch off; sign-off required | inherited, one value for every branch | nobody | `repo-wide-settings` prints them; the pull request rule's allowed methods are compared in `ruleset-rules` |
| 6 | Default branch | the development branch | unchanged | nobody | `default-branch` |
| 7 | Actions settings and permissions | repository-wide (allowed actions, default token permission, fork approval); 403 for this token | inherited | Clay's token reads | `actions-settings` |
| 8 | Workflows and their triggers | `test.yml` (push, pull request, manual), `boundary-guard.yml` and `contract3-generator-constraint-lint.yml` (pull request, path-filtered). No `schedule:` trigger anywhere, and no other workflow file names a branch. GitHub also lists two scratch workflows (`scratch-361-*`), one marked "never merge"; their files are not on the development tip (`git ls-tree origin/integration .github/workflows/` shows only the three workflows and the README, read 2026-12-10), so `staging` does not get them. | the files come with the branch (cut from the development tip); 1b added the staging value to every list | the branch, and 1b | `workflows`; proof P2 and P3 |
| 9 | CODEOWNERS | `.github/CODEOWNERS` (two lines, owner `@ironbelly`); GitHub reads it from the pull request's base branch | the file comes with the branch | the branch | `codeowners` |
| 10 | Issue watcher | reads `.github/issue-watch-approvers/` from the development branch (`APPROVERS_BRANCH`, `defaults.py:28`); it names no staging branch | nothing to do | nobody | `issue-watcher` and T2 |
| 11 | Webhooks and deploy keys | not readable without admin (`hooks` is HTTP 404 for this token); `branch-protection.md:28-33` expects 0 of each | repository-wide, nothing to copy | Clay's token reads | `hooks-and-keys` |
| 12 | Installed GitHub apps | acting on pull request 1265 into the development branch: `claude`, `augmentcode`, `ironbelly-upstream-monitor`, `github-actions`. The full list needs `admin:org`. | installed per repository, not per branch: nothing to copy | Clay's token reads | `installed-apps`; proof P6 |
| 13 | Review bots | `augmentcode[bot]` and `chatgpt-codex-connector[bot]` reviewed or commented on the last 15 pull requests (46 and 57 items). Per `refs/review-retrigger.md:4-5` they review on pull request open or on a comment (`augment review`). Their settings (Augment: trigger mode, allowlist, quota, `SKILL.md:77`; Codex: the connector's per-repository setting) live in the vendors' dashboards, not in this repo. | nothing in the repo to set; confirmed by the proof. If a bot stays silent on the proof pull request, Clay opens its repository setting and enables the staging pull requests, then the proof is repeated | the agent confirms, Clay fixes if needed | `review-bots`; proof P4 and P5 |
| 14 | Secrets, variables, environments | repository: 0 secrets, 0 variables, 0 dependabot secrets, 0 environments (so none with a branch policy). Org-level needs `admin:org`. | nothing to copy | Clay's token reads org level | `secrets-and-environments` |
| 15 | Labels | repository-wide | inherited | nobody | `repo-wide-settings` prints the count |
| 16 | Project automations | org project 2, "Ironclaude - Development": 7 workflows, all enabled (auto-add and sub-issues, auto-close, item added, item closed, pull request linked, pull request merged). The API shows names and state, not filters. | inherited; the proof shows the pull request into the staging branch landing on the project | the agent | `project-automations`; proof P7 |
| 17 | Dependabot and renovate | none: no `dependabot.yml`, no renovate file on the development branch; the security settings need admin | none | Clay's token reads | `dependency-bots` |
| 18 | Orca | the IronClaude repository record (`orca repo list --json`) has no base-branch field, and its `hookSettings` value holds only run policies and two empty scripts (setup, archive); the worktree base is the `--base-branch` of each call | nothing to set | nobody | one command in the runbook, which R5 requires (a local app setting, not a script item) |
| 19 | The Coder monitor | `IronbellyOrg/Coder` `.github/workflows/ironclaude-upstream-monitor.yml` polls `commits/master` (the release branch) daily and opens bump pull requests in Coder | none: it follows the release branch | nobody | `coder-monitor` |
| 20 | Local safety floors | the five floors of 1c, and the installed hooks in `~/.claude/hooks` | 1c, then `superclaude install` | the person who runs install | `installed-hooks` |
| 21 | Pre-commit | `.pre-commit-config.yaml` has no branch hook (no line naming a branch) | none | nobody | one `grep` in the runbook, which R5 requires |

Not branch-scoped, so not copied: tags, releases, the repository description, the 5 org projects other than project 2.

### 13.2 The parity script: `scripts/staging_parity.py` (about 160 lines)

Usage: `uv run python scripts/staging_parity.py [--cut-from <sha>] [--pr N]`. It reads the three role values with `roles()`, so it types no branch name.
- **Read-only by construction.** One function runs `gh api <path>` for a GET path and the read-only `gh api graphql` query for the project automations; it refuses any other `gh` form (no method, field or input flags). `T5` checks the refusal.
- **One line per item**, `PASS`, `FAIL`, `NEEDS-ADMIN` (the endpoint answered 403, or showed `null` where an admin would see data) or `NEEDS-PR` (item needs `--pr`), followed by the values compared. Last line `PARITY_OK items=<n>` and exit 0 only when every line is `PASS`; otherwise `PARITY_FAIL fail=<a> needs_admin=<b> needs_pr=<c>` and exit 1. A `NEEDS-ADMIN` is never a pass.
- `--cut-from <sha>` adds the creation checks against the development tip that R1 printed: the staging tip equals that sha, and the workflow files and `.github/CODEOWNERS` on the staging branch equal their blobs at that sha. It compares with a fixed sha, not with the moving development tip, so a merge into the development branch during the run cannot make it fail. Without it those two checks are reduced to "the files exist on the staging branch and the workflow lists hold the staging value".
- `--pr N` is the proof pull request: it enables the items `review-bots` and `ci-checks`.

The 21 script items (a different list from the 21 inventory rows: rows 18 and 21 are local commands that R5 requires, and `branch-exists`, `default-branch` and `ci-checks` are checks the rows imply; every name in the "Verified by" column is below): `branch-exists`, `default-branch`, `ruleset-rules` (effective rule types and parameters of the three branches equal, tag ruleset unchanged), `ruleset-file` (the live staging ruleset equals `protect-<staging value>.json` apart from server keys; admin read), `ruleset-bypass` (bypass actors of the three equal; admin read), `classic-protection`, `required-checks`, `repo-wide-settings`, `actions-settings`, `workflows`, `codeowners`, `issue-watcher`, `hooks-and-keys`, `installed-apps`, `secrets-and-environments`, `dependency-bots`, `project-automations`, `coder-monitor`, `installed-hooks` (the guard stamp is 6 and carries the staging value, the pre-push stamp is 4 and its array holds four refs), `review-bots` (needs `--pr`), `ci-checks` (needs `--pr`: the check names on the proof pull request equal those on the latest merged pull request into the development branch, and the three workflows ran). 21 items.

What `PASS` means for the items that are not a plain comparison: `hooks-and-keys` passes when both counts are 0 (the figure `branch-protection.md:33` expects); `installed-apps` passes when the list was read and every app with `contents: write` is one of the four named in row 12, and fails naming any other, which Clay then reviews as `branch-protection.md:33` already asks; `secrets-and-environments` and `dependency-bots` pass when nothing is branch-scoped (no environment with a branch policy, no `dependabot.yml`, no renovate file) and the admin-only parts were read; `actions-settings` and `repo-wide-settings` pass when read, because the value is one for all branches, and print what they read.

### 13.3 The proof: a throwaway pull request into `staging`

Opened and watched with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`, where the body must hold the exact heading line `## Generator-Constraint Considered` followed by one sentence (for example "Proof pull request only: the comment line changes no behaviour"), because the proof commit touches `gates.py` and the Contract workflow fails a body without that heading (`contract3-generator-constraint-lint.yml:43-47`). A red Contract check from a missing heading is a defect of the proof, not a result. The head branch is cut from the staging tip with one trivial commit: one comment line `# staging-setup proof, do not merge` appended to `src/superclaude/cli/swarm/merge.py` (matches the `boundary-guard.yml` path filter) and to `src/superclaude/cli/pipeline/gates.py` (matches `**/gates.py` of the contract workflow). It cannot merge without a code-owner approval or the admin bypass of the copied ruleset (`branch-protection.md:21`); nobody gives or uses either, and the agent never merges.

The proof passes only when all of this is observed and recorded:

| # | Evidence | How it is read |
|---|---|---|
| P1 | the pull request's base is the staging branch | `gh pr view <N> --json baseRefName` |
| P2 | CI runs: the workflow `Tests` ran on the pull request, with the same check names as the latest merged pull request into the development branch (today six: Test Summary, SuperClaude Doctor Check, Swarm imm acceptance lane, Swarm inv acceptance lane, Test on Python 3.10, and "Lint, Plugin, Sync and Dependency Checks"; read on pull request 1265) | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-runs --jq '[.check_runs[].name]'` |
| P3 | the two path-filtered workflows ran (Boundary Guards, Contract) | same read |
| P4 | `augmentcode[bot]` reviewed or commented | `/sc:pr-submit` return contract `reviewers.augment` is `present`, and `gh api repos/IronbellyOrg/IronClaude/pulls/<N>/reviews` |
| P5 | `chatgpt-codex-connector[bot]` reviewed or commented | contract `reviewers.codex` is `present`, same read |
| P6 | the apps with check suites include `github-actions` and `augmentcode`; `claude` and `ironbelly-upstream-monitor` (also seen on pull request 1265) are compared with the same read on the latest two merged pull requests into the development branch, and one that is absent from those too is not required | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-suites --jq '[.check_suites[].app.slug] \| sort'` |
| P7 | the pull request landed on org project 2 | `gh project item-list 2 --owner IronbellyOrg --limit 500 --format json` lists it |
| P8 | a `Tests` run exists on the staging branch itself (the push trigger when the branch was created). If none exists, Clay starts one with `gh workflow run Tests --repo IronbellyOrg/IronClaude --ref <staging value>` (`test.yml` has `workflow_dispatch`) and it must finish green | `gh run list --repo IronbellyOrg/IronClaude --branch <staging value> --workflow Tests --limit 1` |

When P1 to P8 hold, the monitor is stopped, the pull request is closed without merging and its branch is deleted (`gh pr close <N> --repo IronbellyOrg/IronClaude --delete-branch --comment "proof only"`; if the guard refuses that in a governed session, Clay runs the same line), the project item is removed (`gh project item-delete 2 --owner IronbellyOrg --id <item id>`), and `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing. Fixes that `--monitor 3` proposes for a comment line are not wanted: if it would push one, stop the run and record why.

### 13.4 Order inside the build

Preconditions: 1a, 1b, 1c and 4a are merged by a person, and `superclaude install` ran on the machine that runs the agents.

| Step | What | Who | Needs Clay's admin rights |
|---|---|---|---|
| R0 | confirm the preconditions: the development tip holds the conf file, `protect-<staging value>.json`, the workflow lists and the floors; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 6 and its pre-push partner version 4 | agent, read-only | no |
| R1 | create `staging` from the development tip (below) | Clay's shell: no admin needed, but a launched session cannot do it | no, any person with push |
| R2 | apply the ruleset (below) | Clay | **yes** (creating a ruleset) |
| R3 | enable anything else in the inventory: none. Rows 1 to 21 show that everything else is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a bot silent, the fix is the vendor setting of row 13, then R6 again | Clay if needed | the vendor settings need an owner of the app account |
| R4 | sign the GitHub CLI in as Clay's admin account (not `clayphi`, whose role is `maintain`, which no scope can raise) and add the read scopes: `gh auth login -h github.com`, then `gh auth refresh -h github.com -s admin:org -s admin:repo_hook` | Clay | **yes** (an admin login) |
| R5 | as that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`; every item except `review-bots` and `ci-checks` must be `PASS`, and the two local commands of rows 18 and 21 (`orca repo list --json`, no field naming a branch; `grep -n -i branch .pre-commit-config.yaml`, no hit) must give those results | Clay's shell | **yes** (admin reads: bypass actors, Actions settings, hooks, keys, apps, org settings) |
| R6 | the proof of 13.3, then as the same admin account `uv run python scripts/staging_parity.py --cut-from <sha> --pr <N>` must print `PARITY_OK items=21` | agent for the pull request, Clay's shell for the parity run | the parity run: **yes** |
| R7 | close the proof, delete its branch, remove its project item, paste the final parity output into the slice 4 issue | agent (Clay if the guard refuses) | no |
| R8 | take the admin scopes back off the CLI: `gh auth refresh -h github.com -r admin:org -r admin:repo_hook`, and sign in as `clayphi` again | Clay | yes (the admin login) |

The work is not finished until R6 prints `PARITY_OK items=21`, P1 to P8 are recorded and R8 is done. Steps that need Clay's admin rights: R2, R4, R5, the parity run in R6, and R8; R1 and the vendor settings need Clay's hands but not the admin role.

**R1 and R2, exact commands.** Run from a clean checkout of the development tip, in the repo root:
```
git fetch origin
dev=$(git config -f .github/branch-roles.conf --get roles.development)
stg=$(git config -f .github/branch-roles.conf --get roles.staging)
# R1: create the staging branch from the development tip, and keep the sha for R5 and R6
sha=$(git rev-parse "origin/$dev"); echo "cut from: $sha"
gh api --method POST repos/IronbellyOrg/IronClaude/git/refs -f ref="refs/heads/$stg" -f sha="$sha"
# R2: apply its ruleset, then read it back (expect: deletion, non_fast_forward, pull_request)
gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input ".github/rulesets/protect-$stg.json"
gh api "repos/IronbellyOrg/IronClaude/rules/branches/$stg" --jq '.[].type'
```
Roll back: `gh api --method DELETE repos/IronbellyOrg/IronClaude/rulesets/<id>`, and if nothing was built on it `gh api --method DELETE repos/IronbellyOrg/IronClaude/git/refs/heads/$stg`.

**Documented commands for rows 18 and 21** (in the runbook): `orca repo list --json` (the IronClaude record holds no field that names a branch) and `grep -n -i branch .pre-commit-config.yaml` (no hit).

**In scope of 4a:** `scripts/staging_parity.py`, `tests/identity/test_staging_parity.py` (T5), and the section "Set up the staging branch" in `docs/developer-guide/branch-protection.md`, which holds R0 to R7, the two command blocks above and the proof table, in role words.

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: none (a GitHub comment and one artifact; no source or test file changed, so no test run applies: extras test is skipped). The comment was posted with gh issue comment on issue 1379 (open when posted); the read-back through gh api repos/IronbellyOrg/IronClaude/issues/1379/comments printed the URL https://github.com/IronbellyOrg/IronClaude/issues/1379#issuecomment-7730107407 with 1644 characters, so the live comment is not readable by you; the artifact holds the posted text unchanged. A copy of the design file as fetched from `git show origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md` is at /tmp/impl-1388/identity-design.md (read it to check each quote and its line number; the design is not in this checkout). No design file was edited (git diff names no design file).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
