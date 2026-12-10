# Refactor plan (Step 4): apply to the base variant V2 to produce `merged-requirements.md`

Base: `variant-2-sonnet-analyzer.md`. Auto-approved (not `--interactive`). Source for each change is named; rationale cites the debate files in `debate/`. Facts rechecked by the orchestrator are marked CHECKED.

## A. Changes to V2 (improvements taken from V1 and V3, and agreed corrections)

| # | Change | Source | Rationale (debate) | Risk |
|---|---|---|---|---|
| 1 | File is `.github/branch-roles.conf`, section `[roles]`, keys `daily`, `staging`, `release`, `remote` (V2 had `branches.conf`, section `[branches]`). Read: `git config -f .github/branch-roles.conf --get roles.<role>` | V1, V3 name; V2 format | the brief and every other piece say "role"; R1 all three chose `.github/` | Low |
| 2 | No-file rule is the exact sentence of R2-V2 P-F plus V1's parenthesis (file without a `daily` key is an error). pr-submit's `--base` defaults to `roles.daily` when the file exists and to the repo default when not; owned by the text slice; CLAUDE.md `--base integration` line goes. State plainly: `origin/HEAD` points to `master` (CHECKED), so this changes pr-submit's default in this repo, it does not keep it | R2 P-E, P-F | all three accepted | Medium (whether code beyond `pr-submit.md:51` resolves the base is UNVERIFIED; the slice author greps `scripts/`) |
| 3 | Python reader: one function `roles(root)` in one package module, about 10 lines of `configparser`, resolved at call time and never at import time (`reflect/config.py:259` uses a constant as a default argument). Standalone skill scripts (`vcs.py`) do not read the file | V3 U-1, V2 size | R2-V3 must-survive item 1 | Low |
| 4 | Hooks: typed floor `main master integration staging`, each floor line tagged `identity-floor`; test T2 fails when a role value is missing from a floor; test T4 proves a temp repo with no file still refuses a governed push to those four names. Any edit to `launch-level-pre-push.sh` bumps `# launch-level-pre-push-version` (`:2`) and `L2_VERSION_LINE` (`orca_worktree.py:1022`, check at `:1386`) and re-pins the sha in `test_install_hooks.py:1151-1152` (CHECKED lines 2, 1022, 1386) | V3 U-2, T4; V1 R1 | R1 K-1, R2 P-D | Medium |
| 5 | Typed-names test (T1): per-file hit counts plus stale-row check (a listed file with zero hits fails; more hits than listed fails), a one-word reason per row, baseline built from the corrected 92 rows; scan `src/`, `scripts/`, `.github/`, live `docs/`, root `*.md`; not `tests/`, not `plugins/`; about 35 rows | V3 + V1 + V2 | R2 P-A, all accept | Low |
| 6 | Workflow lists: covers (each of the three role values is in each `branches:` list; old names may stay until a named cleanup PR). Ruleset files: equals (one `protect-<value>.json` per role value, byte equal to `render_branch(value)`; no other branch ruleset outside `other-repos/`). Hook floors: covers | V2 | R2 P-B, all accept; rename-PR CI claim is UNVERIFIED | Medium |
| 7 | Reference page: the conf file with its header comment; no table, no generator; `branch-protection.md` gets one pointer line and the rename steps without names. Say in the spec that this changes the brief's word "generated" on purpose | V2, V3 | R2 P-C | Low |
| 8 | Slice 1 becomes one issue with three PRs: 1a file, reader, T1, T3 (no behaviour change, so pieces 2 and 3 can cite it); 1b GitHub files plus `apply_org_rulesets.py` and `complexity_facts.py`; 1c safety floors, version bump, sha re-pin, mirrors. A person creates `staging` only after 1c merged and `superclaude install` ran | V3 shape, R2 P-D | all accept | Low |
| 9 | Add a rename rollout section (prose, no names): edit the file; add the new ruleset and workflow names first; append floors; rename the remote branch by hand; apply the new ruleset and delete the old one by hand (`apply_org_rulesets` never edits or deletes); run `superclaude install`; cleanup PR drops old names. Each branch holds its own copy of the file, so a rename reaches staging and release by the normal promotions | V3 | R1 U-3 | Low |
| 10 | Read contract: five cases only (missing file, no `[roles]` section, duplicate key, bad value, no `staging`); a missing file is a state, a malformed one is an error; `git config` takes the last duplicate silently, so T3 (shape test) is what catches it | V3 reduced | R2-V3 | Low |
| 11 | Add the rename drill to T3: copy the real file into a temp repo, set `daily = trunk`, check `roles()` and the shell read return `trunk` | V1 U-6 | R1 V1 held it | Low |
| 12 | In the text slice, do `merge-gate.md:5` early (it says "into `integration` or `master`", wrong the day staging exists) | V1 U-7 | R1 V1 | Low |
| 13 | Keep V2 section 0 (the five holes) as the acceptance check for 1b and 1c; keep V2's census corrections (92 files: a 11, a-test 44, b 9, c 23, d 5; 59 name `integration`, 65 name `master`; mirrors 4; promotion path 12) | V2 | CHECKED against `enrichment/inventory.tsv` | Low |
| 14 | Staging ruleset: copy, assumption A-003 stated for pieces 2 and 3 (if promotion into staging is a direct push or a fast-forward, `non_fast_forward` plus `pull_request` blocks it). Coder gets a 3-line file by a separate small PR in that repo, not by this work | R1, R2 | | Medium |

## B. Weaknesses of the base with the better variant

| Base weakness | Better variant | Fix |
|---|---|---|
| no version bump or sha re-pin | V3 | change 4 |
| path-only `ALLOWED` list | V3 counts, V1 stale check | change 5 |
| no stale-row check, no rename rollout | V1, V3 | changes 5, 9 |
| scans `tests/` through the baseline | V1, V3 | change 5 |
| one big slice 1b (22 files plus 4 mirrors) | V3 | change 8 |

## C. Changes NOT made (differences where the base was superior)

- V1's union (floor plus file plus `origin/HEAD`) in the hooks: cannot be built (K-1).
- V1's `branch-names-ok:` markers, `tests/` scan and its slice 5: dropped (R2 P-A).
- V3's role table in `branch-protection.md`, its 10-case read table, its `vcs.py` file read, its `.ini` extension and its "no default anywhere" absolutism (pr-submit's `--base` is the one named exception): dropped.
- Generating workflows or rulesets from the file; a generated docs page; env var, per-role file, patterns, many release lines: left out, as in all three variants.
