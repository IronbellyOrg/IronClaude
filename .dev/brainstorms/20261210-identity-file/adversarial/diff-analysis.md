# Diff analysis (Step 1): three variants of the branch identity file

Variants: V1 = `variant-1-opus-architect.md`, V2 = `variant-2-sonnet-analyzer.md`, V3 = `variant-3-haiku-backend.md`. (Model names are labels only: no agent had a model set, per rule 6 of the shared context.) Facts below that I rechecked in the repo are marked CHECKED with file:line; the rest are the variants' own claims.

## 1. Structural differences

| # | Aspect | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-1 | Opening | the five decisions in order | starts with section 0 "what actually breaks" (5 holes) before the decisions | five decisions in order, with a read-contract table and a rename rollout inside section 1 | Low |
| S-2 | Tests | 5 tests in `tests/branch_roles/` | 3 tests in one file | T1 to T4 in `tests/identity/` plus edits | Low |
| S-3 | Slice split | 1a protection, 1b GitHub-read, 2 to 5 | 1a file and tests, 1b staging, 2 to 4 | 1a file, 1b-i GitHub, 1b-ii safety, 1b-iii scripts, 2 to 5 | Medium |

## 2. Content differences, topic by topic (all points tagged with the debate taxonomy level)

| ID | Topic | V1 | V2 | V3 | Level |
|---|---|---|---|---|---|
| X-001 | Do the safety hooks read the file? | Yes: union of fixed floor, file, `origin/HEAD` target | No: pinned literal list plus a test | No: typed floor tagged `identity-floor` plus a test; only `vcs.py` adds file roles | L3 |
| X-002 | No file in a repo | Default: every role is the repo default branch; `staging` stops | Loud failure, no default; pr-submit and post-release read nothing | Loud failure, no default | L3 |
| X-003 | `issue_watch/defaults.py:28` | reads `daily` | pinned literal plus test (daemon, reads GitHub API) | reads at call time, whether it runs in a repo is UNVERIFIED | L3 |
| X-004 | Ratchet for typed names | `pending.txt` path list plus stale-row check | `ALLOWED` dict path to reason, near 40 entries, shrinks | `baseline.tsv` with per-file hit counts, fails on more hits or on zero | L2 |
| X-005 | Does the scan cover `tests/` and `plugins/`? | covers tests with a `branch-names-ok:` marker; excludes plugins | excludes both | baseline covers all 97 rows | L2 |
| X-006 | Workflow and ruleset test strictness | equals the set of role values | equals the set of three role values | covers (all role values present; old names may stay) | L3 |
| X-007 | Reference page for docs | the conf file is the page | the conf file is the page | a role table in `branch-protection.md`, checked by a test | L1 |
| X-008 | Python reader | new `cli/branch_roles.py`, 12 lines, `roles()` | 8-line `branch_names(root)` in one module | 25-line `roles(root)`, strict, value regex, call time not import time | L2 |
| X-009 | Read contract for bad files | error everywhere if keys missing | 3 required keys test | table of 10 bad-file cases, tested through two readers | L2 |
| X-010 | Slice 1 size | 14 originals plus 12 tests plus 3 new | about 25 plus 4 mirrors | 30 rows plus 7 new files plus `vcs.py` | Low |
| X-011 | `release-procedure.md` and its test | convert in the other pieces' PRs | not here; piece 3 rewrites it | hold until piece 3 lands | Low (agree) |
| X-012 | Path and name | `.github/branch-roles.conf` | `.github/branches.conf` | `.github/branch-roles.ini` | Low |
| X-013 | Coder repo | no file needed (default) | give it a small file, separate PR | 3-line file | L2 |
| X-014 | Rename rollout | not described | "one edit plus GitHub settings plus safety lists" | 4-step rollout, old and new names coexist | L2 |

## 3. Contradictions (falsifiable)

- **K-1 (X-001).** V1 says the pre-push hook and the launch-level guard "fail safe" by reading the file plus a floor. V2 and V3 say the hooks cannot or should not read a repo file. CHECKED, V2 and V3 are right about the code: `launch-level-guard.sh:506-507` ("agent_id is never read here and there is no cwd fallback"), so the guard has no repo to read; `launch-level-pre-push.sh:12-13` ("no file is written and git is never called") and `:36-55` trusts only an owner-checked data file. V1's claim cannot be implemented in those two hooks without new design. It holds for `vcs.py` (already adds `origin/HEAD` at run time, per V3).
- **K-2 (X-002).** V1: a default is safe and already how pr-submit and post-release behave. V3: a default "brings the typed names back". CHECKED against `commands/pr-submit.md:51` and `sc-post-release-protocol/SKILL.md:348`: both resolve the repo default branch and type no name, so a default of "repo default branch" types nothing. V3's premise is wrong for that default; V3's point stands for any default that is a typed name.
- **K-3 (X-003).** V3 treats `issue_watch` as reading a local file; V2 says it reads GitHub. CHECKED: `generate.py:211` passes `APPROVERS_BRANCH` into a GitHub source fetch (`tests/issue_watch/test_generate.py:30`, `github.argv_approvers_source(github.REPO, defaults.APPROVERS_BRANCH, path)`), so V2 is right: a local file is not the source.
- **K-4.** Counts of the census. V2 corrects six rows (3 comment-only, 1 noun, 2 generic `RULES.md`) and adds `worker-brief.txt`. I applied all of them: 97 to 92 files (59 `integration`, 65 `master`), mirrors 5 to 4. V1 and V3 use 97.

## 4. Unique contributions

| ID | Variant | Idea | Value |
|---|---|---|---|
| U-1 | V3 | Resolve the names at call time, not import time (`config.py:259` uses the constant as a default argument, so a read at import would break every import) | High |
| U-2 | V3 | Bump the pre-push hook version line when its list changes (`launch-level-pre-push.sh:2`, `orca_worktree.py:1022,1386`; CHECKED) so a stale installed hook is refused | High |
| U-3 | V3 | "Covers, not equals" test: a rename adds the new name first, old names may stay until a cleanup PR | High |
| U-4 | V2 | Name the five concrete holes that open the day `staging` exists (protection, release-PR class, CI, ruleset, default base) | High (shapes slice 1) |
| U-5 | V2 | Census corrections with file:line | High (accuracy) |
| U-6 | V1 | Rename drill test: copy the file to a temp repo, set `daily = trunk`, check readers follow | Medium |
| U-7 | V1 | `merge-gate.md:5` is wrong the day staging exists; do it in the early text slice | Medium |
| U-8 | V1 | A stale-row check (a listed file with no name fails) | Medium |
| U-9 | V3 | Read-contract table of bad files | Low (heavy for a 4-line file) |
| U-10 | V2 | pr-submit and post-release read nothing; new skills open with the one read command | Medium |

## 5. Shared assumptions (all three agree; classification STATED / UNSTATED / CONTRADICTED)

| ID | Assumption | Class | Note |
|---|---|---|---|
| A-001 | git-config syntax read by `git config -f` and `configparser` is enough for all readers | STATED | CHECKED here earlier |
| A-002 | Installed skills read the file of the repo in the current folder; nothing ships with the install | STATED | |
| A-003 | The staging ruleset is a copy of the daily and release one (1 approving review, code-owner review, no direct push) | UNSTATED | If promotion into staging is a direct push or a merge without a PR, the `pull_request` rule blocks it. This is for pieces 2 and 3 to confirm. [SHARED-ASSUMPTION], L3 |
| A-004 | The file on each branch is the one in force on that branch; a rename reaches staging and release by the normal promotions | STATED (V3), UNSTATED (V1, V2) | L3 |
| A-005 | `main` and `master` stay as a typed floor in the hooks (generic names, not this repo's roles) | STATED (V1, V3), implicit (V2) | L3 |
| A-006 | Mirrors under `plugins/` equal their source | STATED | CHECKED gap: no test found that pins `vcs_rules.py` or `safety.md` mirrors (`git grep` in `tests/cli`, `tests/vcs` found none); only hook mirrors are pinned (`test_install_hooks.py`) |
| A-007 | Python `>=3.10`, so no `tomllib` | STATED | `pyproject.toml:16` |
| A-008 | Tests that build their own temp repo are left alone | STATED | L2 |

## 6. Debate points sent to Step 2

K-1 and X-001 (hooks), X-002 (no-file rule), X-004 and X-005 (ratchet and scan scope), X-006 (equals vs covers), X-007 (reference page vs brief), X-010/S-3 (slice split), A-003 (staging ruleset), A-006 (mirror parity). Settled by checking, not debated: K-3 (V2 right), K-4 (apply corrections), X-003 (pin), X-012 (path `.github/`, name left to the merge), X-011 (agree).
