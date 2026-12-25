# Batch 06 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 06

Repository root for every path below: `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`

## Searches used (cited in the profiles by letter)

- **S1**: Grep `master-51f0c9a1` over the whole repo, excluding `.dev/`, `.claude-audit/` and `docs/testing/master-51f0c9a1/` itself. Hits only in `docs/getting-started/upgrading.md:44,414` (the transcript, not a guide) and in `docs/testing/v6.4.0/**`. Zero hits in `src/`, `tests/`, `scripts/`, `plugins/`, `.github/`, `Makefile`, `pyproject.toml`.
- **S2**: Grep `testing/v5\.0\.0` over the whole repo, same exclusions (for `docs/testing/v5.0.0/`). Hits in `CHANGELOG.md:544,645`, `docs/designs/sc-release-testing.md:235,635`, `docs/testing/release/*.md` (`reuse:` lines), later manifests, `tests/skills/test_model_alias_policy.py:378`, `tests/skills/test_release_testing_run_test.py:76,84`, `tests/pr_submit/fixtures/cosmos-pr377-late-comment.json:31,44,55,75`.
- **S3**: Grep `reuse:` in `docs/testing/release/`. 45 lines, all pointing at `docs/testing/v5.0.0/` guides D03, D05, D06, D07, D08, D09, D12, D14, D16, E01, E02. None points at `master-51f0c9a1`, nor at v5.0.0 D04, D10 or D11.
- **S4**: Grep `docs/testing|testing/(v5|v6|master-)` in `Makefile`, `pyproject.toml`, `package.json`, `.pre-commit-config.yaml`, `.github/**`, `tests/**/*.py`, `scripts/**`, `src/**/*.py`, `src/**/*.sh`. Automation names only `docs/testing/release/` (`scripts/release_prep.py:115`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:272,338`, `run-test.sh:187`). No workflow, Makefile target or hook names either audited folder.
- **S5**: Docs-wide test walkers. `tests/docs/test_tavily_doc_alignment.py:45` (`root.rglob("*")`, text suffixes) and `tests/docs/test_retired_docs_absent.py:42` (`(_REPO / "docs").rglob("*.md")`) read every file under `docs/` by content, not by name. `tests/skills/test_review_severity_rule.py:543` exempts the prefix `docs/testing/` as "captured install output of release test runs".
- **S6**: Current code state.
  - `pyproject.toml:7` is `version = "6.5.0"`.
  - `src/superclaude/cli/main.py:570-631` registers `eval, swarm, recommend, init-lite, reflect, issue-watch, issue-pipeline, sweep, contract, asks, coordinator-standing, engine, review, observe, estimate, evidence`. There is no `sprint`, `roadmap`, `tasklist`, `prd`, `cli-portify`, `cleanup-audit`, `coordinator` or `orchestrator`.
  - Glob `src/superclaude/cli/{asks,sweep,sprint,roadmap,tasklist,cleanup_audit,cli_portify,prd}/{commands,__init__}.py` returns only `asks` and `sweep`.
  - Glob `src/superclaude/commands/*.md` returns 46 command files plus `README.md`. There is no `save.md`, `load.md` or `improve.md`.
  - `src/superclaude/core/*.md` is 15 files.
  - `src/superclaude/cli/eval/suites/*.yaml` is 17 files.
  - `src/superclaude/hooks/hooks.json` has 24 `"command":` lines.

Reading depth, stated truthfully:
- Read in full: E09, E10, E12, v5.0.0 `README.md`, `c-e2e-run.sh`, `leandro.md`, `william.md`.
- Read the header block only (first 30 to 70 lines: capability, supersedes, source of truth, preconditions, what is verified): the 13 master user guides and v5.0.0 D04, D10, D11.
- Read the first 30 to 40 lines only: v5.0.0 `post-release-report.md` and `c-e2e-transcript.txt`.

For those files the claims checked are the ones in the part read.

## Profiles

### `docs/testing/master-51f0c9a1/sysop/E09-sweep-asks-contract.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run operator test guide (12 steps) for `superclaude sweep`, `superclaude asks` and `superclaude contract keep`, written against the untagged master commit 51f0c9a1 (version metadata 6.1.0). |
| **Nature** | doc (version-pinned test record) |
| **References** | S1: no live file names this path. Its own folder's manifest lists it (`docs/testing/master-51f0c9a1/post-release-manifest.json:2642`). `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md:229` names the folder's older guide as the one "whose `asks relay` expectations are wrong at 6.4.0". `docs/testing/v6.4.0/sysop/E09-sweep-asks-contract.md:3` says it is "Carried forward from the 51f0c9a1 guide". History only: `.dev/issues/917/ask-format-survey.md:65`. |
| **CI/CD usage** | None. S4 found no workflow, Makefile, pre-commit or script that names it. It is read by the two docs-wide test walkers (S5) by content only. |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E09-sweep-asks-contract.md` (line 3: carried forward with 6.4.0 changes applied). No `_v2` or `_new` variant. |
| **Risk notes** | Removing it breaks nothing that runs. It leaves one dangling manifest entry (manifest :2642) and removes the baseline record that the v6.4.0 run was diffed against (`docs/testing/v6.4.0/README.md:3`). A person who runs this guide against today's build gets false failures. |
| **Recommendation** | KEEP — STALE — an honestly labelled record of one commit, kept on purpose as the v6.4.0 run's baseline; it is out of date against the 6.5.0 code and should not be run as a current test. |
| **Verification notes** | (1) Step 1 expects `SuperClaude, version 6.1.0`: false today (`pyproject.toml:7` is 6.5.0). (2) The three command groups exist: true (`main.py:598,602,606`; `src/superclaude/cli/contract.py`, `cli/asks/commands.py`, `cli/sweep/commands.py` present). (3) "`asks relay` with neither flag: `Error: pass --check or --send`" cited at `asks/commands.py:48-49`: the text still exists but at `asks/commands.py:110`, so the line citation has drifted. (4) Section line numbers of `WORKER-CONTRACT.md` have moved (see E10). (5) The `.dev` survey lead that line 217 cites a moved `probes.py` range was not re-checked by me. Checked S1, S4, S5 and the v6.4.0 successor header. |

### `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run operator test guide (10 steps) for the `/sc:coordinator` session, the worker contract file and `/sc:closeout`, pinned to master commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | S1: no live file names this path. Listed in its folder's manifest (`docs/testing/master-51f0c9a1/post-release-manifest.json:2643`). `docs/testing/v6.4.0/sysop/E10-coordinator-worker-contract-closeout.md:3` says "Carried forward from the 51f0c9a1 guide". |
| **CI/CD usage** | None (S4). Content-scanned by the docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E10-coordinator-worker-contract-closeout.md`. |
| **Risk notes** | Removal leaves one dangling manifest entry and loses the baseline record. Running it today gives wrong expectations (see below). |
| **Recommendation** | KEEP — STALE — pinned record of one commit; several expected results no longer hold on the current code. |
| **Verification notes** | (1) Step 8 tests `/sc:closeout 5 --entry-key "bad key!"`: the flag no longer exists (`src/superclaude/commands/closeout.md:9` is `<PR> [--issue <N>] [--dispatch <id>] [--handback-clear]`). (2) Step 4 expects contract headings at lines 9, 28, 51, 81, 481: today they are at 9, 28, 52, 83, 513 (`src/superclaude/core/WORKER-CONTRACT.md`). (3) Step 1 expects `Commands: 38 available`: the source tree now has 46 command files (S6). (4) Step 3 "`superclaude coordinator --help` prints No such command": still true, only `coordinator-standing` is registered (`main.py:610`). (5) The ten `sc-coordinator-protocol/refs/*.md` names and `scripts/load-guide.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and `settle.sh` all exist. Not checked: whether the eight refs are still placeholders. |

### `docs/testing/master-51f0c9a1/sysop/E12-org-rulesets-script.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run test guide (9 steps) for `scripts/apply_org_rulesets.py`, the script that puts three GitHub rulesets on one repository, pinned to commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/sysop/E12-org-rulesets-script.md:7` ("Supersedes ... That guide stays as a historical rec[ord]"). Own manifest `post-release-manifest.json:2645`. `master-51f0c9a1/post-release-report.md:24` mentions E12. No other live hit (S1). |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E12-org-rulesets-script.md`. |
| **Risk notes** | Removal breaks the "Supersedes" pointer at v6.4.0 E12:7 and one manifest entry. No runtime impact. |
| **Recommendation** | KEEP — STALE — pinned record, explicitly kept as history by its successor; line citations and one expected output have drifted. |
| **Verification notes** | (1) `scripts/apply_org_rulesets.py` exists; `.github/rulesets/protect-master.json`, `protect-integration.json`, `protect-release-tags.json` exist. (2) Step 3 expects the `files` list `['other-repos', 'protect-integration.json', 'protect-master.json', 'protect-release-tags.json']`: stale, `.github/rulesets/protect-staging.json` now exists too. (3) Cited lines `:969-972` for the `--apply`/`--confirm` checks are now `:981,983`; `check_org` cited at `:239-245` is now at `:255`. (4) The relative link `../../../developer-guide/branch-protection-multi-repo.md` resolves (`docs/developer-guide/branch-protection-multi-repo.md` exists). Not checked: whether the two digests in step 3 still match. |

### `docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for install, upgrade and `superclaude doctor` at commit 51f0c9a1, with expected results keyed to line numbers of the saved install transcript in the same folder. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md:7` (Supersedes; says its counts no longer match). Own manifest `post-release-manifest.json:2613`. `master-51f0c9a1/post-release-report.md:9,24,43`. No hit in `src/`, `tests/`, `scripts/` (S1). |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md`. |
| **Risk notes** | Removal breaks the v6.4.0 "Supersedes" pointer and one manifest entry. It depends on `c-e2e-transcript.txt` and `c-e2e-run.sh` of the same folder (lines 8 and 14), so the folder must move or stay as one unit. |
| **Recommendation** | KEEP — STALE — pinned record; counts and version string are those of the anchor, not of today's code. |
| **Verification notes** | (1) "Version 6.1.0": false today (6.5.0). (2) "Slash commands 38": today 46 command files (S6). (3) "Core files 15": still true (15 files in `src/superclaude/core/`). (4) "`MIN_DAYS = 90` at `retention.py:63`": still true (`src/superclaude/skills/ccsession-tag/retention.py:63`). (5) Both sibling files it cites exist in the folder. |

### `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for `superclaude mcp` (list, dry run, register optional MCP helper servers) at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D02-mcp-servers.md:7` (Supersedes, "stays as hist[ory]"). Own manifest :2614. Content-scanned by `tests/docs/test_tavily_doc_alignment.py:45` (the Pass 1 note is right: that walk covers all of `docs/`, it does not name this file). |
| **CI/CD usage** | Not called by automation. One pytest file reads its text during the docs-wide scan (S5), so a stale `mcp.tavily` token written into this file would fail that test. |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D02-mcp-servers.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. No test depends on it existing. |
| **Recommendation** | KEEP — STALE — pinned record kept as history by its successor. |
| **Verification notes** | (1) Server registry "`install_mcp.py:43-116`" with seven servers: still true by name and start line (`src/superclaude/cli/install_mcp.py:43,50,57,66,76,96,107`). (2) Version 6.1.0: false today. (3) "`Commands: 38 available`" cross-check: false today (46). Not checked: the `serena` refusal and the missing `--uninstall` option (my grep of `install_mcp.py` shows only the Serena-retirement helper at :1024-1056; I did not read the `mcp` command body in `main.py`). |

### `docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for the code-graph session-start hook, `/sc:graph` and `/sc:impact` at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md:7` (Supersedes). Own manifest :2615. No other live hit (S1). |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; the codegraph pin it cites is still current, the version string is not. |
| **Verification notes** | (1) "`Pinned codegraph version: 1.6.2` at `core/CODEGRAPH.md:34`": true today. (2) "`install_codegraph.py:26`": true (`VERSION = "1.6.2"`). (3) Version 6.1.0 and `Commands: 38`: false today. (4) `src/superclaude/commands/graph.md` and `impact.md` exist (S6 listing). |

### `docs/testing/master-51f0c9a1/user/D04-routing-help-recommend.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for `/sc:help`, `/sc:recommend`, the routing guide, the core files and issue templates, and the `superclaude recommend` helper commands at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D04-routing-help-recommend.md:7` (Supersedes). Own manifest :2616. `master-51f0c9a1/post-release-report.md:9`. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D04-routing-help-recommend.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record. Side finding for a developer, outside this file: the product defect it records is still open. |
| **Verification notes** | (1) Its "Known defect" section says `src/superclaude/commands/help.md` still says "six process levels" at lines 3, 65, 73, 103: confirmed still true today at exactly those four lines. (2) "15 core files": true. (3) "38 shipped commands": false today (46). (4) `src/superclaude/cli/recommend/commands.py` exists. |

### `docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for `/sc:workflow` then `/sc:implement`, `/sc:troubleshoot --fix`, the brainstorm hand-off refusal and the review cap, at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md:7` (Supersedes, "stays as history"). Own manifest :2617. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. A tester who runs step 1 today gets a false failure. |
| **Recommendation** | KEEP — STALE — pinned record; its central review-cap number is no longer the shipped rule. |
| **Verification notes** | (1) Step 1 greps the installed style for `at most 2 fix cycles (3 reviews)`: false today, `src/superclaude/output-styles/pragmatic.md:357` reads "fix cycles (4 reviews)". (2) `pragmatic-helper.md` and `hooks/scripts/pragmatic-subagent.js` exist. (3) "`sc-brainstorm-protocol/SKILL.md:107`" for the `--handoff task` refusal: the text is still at line 107. (4) `sc-implement-protocol/scripts/archive_workspace.py` exists. |

### `docs/testing/master-51f0c9a1/user/D06-pr-submit.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for `/sc:pr-submit` (open a pull request, watch the reviewers, fix and push) at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D06-pr-submit.md:5` (Supersedes, "stays as history"). Own manifest :2618. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D06-pr-submit.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; the claims I checked still hold, apart from the version string. |
| **Verification notes** | (1) "`--max-rounds` default 4, cap 6": true today (`src/superclaude/commands/pr-submit.md:49`). (2) "`--merge-guard`, `--conflict-max-tier`, `--resume`" exist: true (`pr-submit.md:8`). (3) "the eight scripts in `sc-pr-submit-protocol/scripts/`": true, the glob returns 8. (4) `src/superclaude/pr_submit/fsm.py` exists. (5) Version 6.1.0: false today. |

### `docs/testing/master-51f0c9a1/user/D07-ccsession.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for `ccsession` (named Claude sessions, agent markers, pruning old agent sessions) at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D07-ccsession.md:5` (Supersedes). Own manifest :2619. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D07-ccsession.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; the function citations I checked are still exact. |
| **Verification notes** | (1) `session_keep.py` cites `classify :274`, `plan :598`, `print_prune :962`, `confirm_delete :1050`, `keep_days :1092`, `hint :1103`: all six still start at those lines. (2) "`MIN_DAYS = 90` `:63`": true. (3) Version 6.1.0: false today. Not checked: the line ranges inside the `ccsession` script itself. |

### `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for the hooks that `superclaude install` registers (freshness gate, session-context block, subagent style injection, UV-only gate) at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D08-hooks-freshness-pragmatic.md:5` (Supersedes). Own manifest :2620. `master-51f0c9a1/post-release-report.md:9`. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D08-hooks-freshness-pragmatic.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; its hook count is out of date. |
| **Verification notes** | (1) "`hooks.json` (19 commands)": false today, 24 `"command":` lines. (2) "`FRESH_HORIZON` `:15`" in `freshness-pre-edit.sh`: true (`FRESH_HORIZON=1800` at line 15). (3) `block-bare-python.sh` and `pragmatic-subagent.js` exist. (4) Version 6.1.0: false today. |

### `docs/testing/master-51f0c9a1/user/D09-reflect.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run test guide for `superclaude reflect contract-status`, `reflect run` and `/sc:reflect` (an after-the-fact audit of a finished task file) at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D09-reflect.md:3,70` (Supersedes; "What changed since the master-51f0c9a1 guide"). Own manifest :2621. `master-51f0c9a1/post-release-report.md:9`. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D09-reflect.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; the code anchors I checked are unchanged. |
| **Verification notes** | (1) "`contract_status` `:101-218`" and "`run` `:336-484`" in `cli/reflect/commands.py`: both functions still start at 101 and 336. (2) "`derive_verdict` `:137-330`" in `contract.py`: still starts at 137. (3) "degraded 11": the help text at `commands.py:283` still says exit 11. (4) Version 6.1.0: false today. |

### `docs/testing/master-51f0c9a1/user/D10-swarm.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run test guide for `superclaude swarm` (one review prompt sent to several model workers, answers merged) at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D10-swarm.md:3,70` (Supersedes). Own manifest :2622. Named by sibling `D13-cleanup-audit-swarm-wizard.md:5`. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D10-swarm.md`. |
| **Risk notes** | Removal breaks one pointer, one manifest entry and the mention in sibling D13:5. |
| **Recommendation** | KEEP — STALE — pinned record; line citations are off by one today. |
| **Verification notes** | (1) Cited `validate_cmd :289` and `validate_lenses_cmd :460`: still exact. (2) Cited `status_cmd :3250`, `logs_cmd :3721`, `attach_cmd :3846`, `kill_cmd :4052`, `scaffold_cmd :4243`: each is one line later today (3251, 3722, 3847, 4053, 4244), and `run_cmd` starts at 1611 not 1610. (3) "eight subcommands": eight `*_cmd` functions found. (4) Version 6.1.0: false today. |

### `docs/testing/master-51f0c9a1/user/D11-eval-harness.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run maintainer test guide for `superclaude eval` (list, describe, doctor, run) and `/sc:cli-eval` at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D11-eval-harness.md:3,60` (Supersedes). Own manifest :2623. `master-51f0c9a1/post-release-report.md:9`. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D11-eval-harness.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; its suite count is out of date. |
| **Verification notes** | (1) "`suites/` (15 manifests)": false today, 17 `.yaml` files. (2) `src/superclaude/cli/eval/exit_codes.py` exists. (3) `src/superclaude/commands/cli-eval.md` exists. (4) Version 6.1.0: false today. Not checked: the `commands.py` line ranges. |

### `docs/testing/master-51f0c9a1/user/D12-init-lite-ic.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for `superclaude init-lite` (a read-only audit of a project's context files) and the separate `ic` launcher, at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D12-init-lite-ic.md:3,5` (Supersedes; says the behaviour diff from the anchor to v6.4.0 is empty). Own manifest :2624. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D12-init-lite-ic.md`. By that file's own statement the tested behaviour is unchanged, so the two guides overlap almost fully; I did not diff them. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; one line citation has drifted. |
| **Verification notes** | (1) "`pyproject.toml:70-72` registers `superclaude` and `ic`": the two entries are now at `pyproject.toml:66-67`. (2) `src/superclaude/cli/ic.py`, `src/superclaude/scripts/ic` and `src/superclaude/cli/init_lite.py` exist. (3) "`superclaude ic` fails with No such command": consistent with `main.py`, which registers no `ic`. (4) Version 6.1.0: false today. |

### `docs/testing/master-51f0c9a1/user/D13-cleanup-audit-swarm-wizard.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run user test guide for the `/sc:cleanup-audit` and `/sc:swarm-wizard` slash commands at commit 51f0c9a1. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:3,5,82` (Supersedes). Own manifest :2625. `master-51f0c9a1/post-release-report.md:24`. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md`. |
| **Risk notes** | Removal breaks one pointer and one manifest entry. |
| **Recommendation** | KEEP — STALE — pinned record; the structural claims I checked still hold. |
| **Verification notes** | (1) "No `superclaude cleanup-audit`, `prd` or `cli-portify` command group": true today (S6). (2) The five `agents/audit-{scanner,analyzer,comparator,consolidator,validator}.md` exist. (3) `sc-swarm-wizard-protocol/refs/{cli-contract,interview,run-monitor-summarize}.md` exist. (4) `commands/cleanup-audit.md` and `commands/swarm-wizard.md` exist. (5) Version 6.1.0: false today. |

### `docs/testing/v5.0.0/README.md`

| Field | Value |
|-------|-------|
| **What it does** | Index of the 18 hand-test guides written for the 5.0.0 release: tier layout, cost-tag legend, a table linking D01 to D16 and E01 to E02, the throwaway-HOME safety rule, and pointers to the recorded install run. |
| **Nature** | doc (index of a version-pinned folder) |
| **References** | `docs/testing/v5.0.0/post-release-manifest.json:1267` and `docs/testing/v5.0.0/post-release-report.md:79,149` (own folder). No file outside the folder names the README (S2). The folder it indexes is live: 45 `reuse:` lines in `docs/testing/release/*.md` point at 11 of its guides (S3), and `tests/skills/test_model_alias_policy.py:378` reads `user/D12-reflect.md`. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Later folders have their own index (`docs/testing/master-51f0c9a1/README.md`, `docs/testing/v6.4.0/README.md`), but none replaces this one for the v5.0.0 guides the release catalogue still reuses. |
| **Risk notes** | Low if removed (no outside link). The real risk is in keeping it unmarked: it presents four guides for things that no longer ship as if they were current. |
| **Recommendation** | FLAG — STALE — add a short banner at the top saying the folder is the 5.0.0 record, that D04, D10, D11 and D13 describe commands removed since, and that 11 guides are still reused by `docs/testing/release/` through `reuse:` lines (so the folder must not be moved without updating those 45 lines). Evidence that settles it: the owner's decision on whether old test records stay under `docs/` or move to an archive. |
| **Verification notes** | (1) Row D10 "sprint run ..." and row D11 "roadmap run ...": those CLI groups do not exist today (S6). (2) Row D13 "prd, cli-portify and cleanup-audit pipelines": none is a CLI group today (S6). (3) Row D04 names `/sc:load`: no `load.md` or `save.md` command file exists today (S6). (4) All 18 linked guide files and the two recorded-run files exist in the folder (Glob). (5) `docs/testing/master-51f0c9a1/README.md:12` independently says "four v5.0.0 guides describe removed features". |

### `docs/testing/v5.0.0/c-e2e-run.sh`

| Field | Value |
|-------|-------|
| **What it does** | Bash script that installed tag `v5.0.0` for a brand-new user and as an upgrade from 4.3.5, each in a throwaway HOME under `/tmp`, and checked that the real home did not change. It produced the saved transcript beside it. |
| **Nature** | script (recorded run of one release; one-time artifact kept as evidence) |
| **References** | `docs/testing/v5.0.0/README.md:56,66`; `docs/testing/v5.0.0/impact-validation/william.md:59,62` (tells a person to run it); `docs/testing/v5.0.0/user/D01-install-upgrade-doctor.md:5,119`; `docs/testing/v5.0.0/user/D02-mcp-servers.md:172`; `docs/testing/v5.0.0/post-release-manifest.json:1230`; `docs/testing/v5.0.0/post-release-report.md:69,150`; `docs/designs/sc-release-testing.md:635` ("`c-e2e-run.sh` is the only step file anything runs"). |
| **CI/CD usage** | None. S4: no workflow, Makefile target or hook runs it. The release test runs `docs/testing/release/e2e-install.sh` instead (`run-test.sh:187`). |
| **Superseded by / duplicates** | Canonical successor for current use: `docs/testing/release/e2e-install.sh`. Later per-release copies: `docs/testing/v6.0.0/c-e2e-run.sh`, `master-51f0c9a1/c-e2e-run.sh`, `v6.4.0/c-e2e-run.sh`, `v6.4.1/c-e2e-run.sh`. |
| **Risk notes** | Removing it breaks the line citations in D01:119 and D02:172, and the instruction at william.md:59. It runs only on a Coder workspace as user `coder`: it hardcodes `/home/coder/.local/bin/pipx`, `/home/coder/.claude.json` and `/usr/local/bin/claude` (lines 16-17, 27-28). It still works as a record because it installs the fixed tag `v5.0.0`, where `superclaude sprint --help` (line 51) existed. |
| **Recommendation** | KEEP — STALE — a recorded run script for one tag that other files in its folder cite by line number; it is not the current install test and is tied to one host layout. |
| **Verification notes** | Read all 71 lines. Checked: no CI or Makefile use (S4); the successor exists (`docs/testing/release/e2e-install.sh`); a script living under `docs/` is the standing convention of every release folder, so MISPLACED was not raised. It writes only under a `mktemp` folder and removes it on exit (lines 6-9). |

### `docs/testing/v5.0.0/c-e2e-transcript.txt`

| Field | Value |
|-------|-------|
| **What it does** | Captured output (about 800 lines) of the 5.0.0 install and upgrade run of 2026-11-02; several guides cite its line numbers as their expected results. |
| **Nature** | data (captured run output) |
| **References** | `docs/testing/v5.0.0/user/D01-install-upgrade-doctor.md:5,15`; `user/D05-routing-core-files-issue-templates.md:5,84,138`; `user/D06-plan-implement-review-cap.md:10`; `user/D08-ccsession.md:5,52,53,70`; `impact-validation/leandro.md:60`; `impact-validation/william.md:62`; `post-release-manifest.json:1240`; `post-release-report.md:8,69,150`; `README.md:67`. D05, D06 and D08 are reused by the live release catalogue (`docs/testing/release/G01-routing-help.md:19`, `G02-plan-implement.md:87`, `G17-session-ccsession.md:19`). |
| **CI/CD usage** | None (S4). It is a `.txt` under `docs/`, so `tests/docs/test_tavily_doc_alignment.py:45` scans its text. `tests/skills/test_review_severity_rule.py:543` exempts `docs/testing/` as "captured install output of release test runs", which shows the folder is expected to exist. |
| **Superseded by / duplicates** | Later transcripts exist for other releases (`v6.0.0`, `master-51f0c9a1`, `v6.4.0`, `v6.4.1`), but they record different builds. Nothing replaces this one as the source of the v5.0.0 guides' line citations. |
| **Risk notes** | Moving or deleting it breaks about a dozen `path:line` citations in guides that the current release test still reuses. |
| **Recommendation** | KEEP — VERIFIED OK — evidence file with active line-number citations from guides the current release catalogue reuses. |
| **Verification notes** | Read lines 1-30 only (header and scenario 1 start: tag `v5.0.0`, `SuperClaude, version 5.0.0` at line 20, which matches the citation in D08:52). Checked references by Grep across the repo outside `.dev/`; checked S4 and S5. Not checked: that every cited line range still shows the quoted text. |

### `docs/testing/v5.0.0/impact-validation/leandro.md`

| Field | Value |
|-------|-------|
| **What it does** | One-time work instructions addressed to one person for GitHub issue 354 (checking the impact of the 5.0.0 release): rule on 17 known bugs, measure review loops, check `/sc:pr-submit` history, survey half-upgraded workspaces, with re-runs dated 2026-11-18 and 2026-12-16. |
| **Nature** | one-time artifact (task brief) |
| **References** | None found. Grep `impact-validation` over the whole repo outside `.dev/` and `.claude-audit/`: the only hits for this file are its own lines; the other hits are for `william.md`. Not listed in `docs/testing/v5.0.0/README.md` or in the manifest. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | No superseding file found. Sibling `william.md` is the same kind of brief for another person with a different bug list. |
| **Risk notes** | No runtime, CI or test impact if removed or moved. Its last scheduled re-run date (2026-12-16) has passed. It points a reader at code that no longer exists (see Broken References). |
| **Recommendation** | FLAG — MISPLACED — a dated task brief for one person, not a test guide; once issue 354 is confirmed closed, move it to the issue's record folder (for example `.dev/issues/354/`) or delete it, with no references to update. Evidence that settles it: `gh issue view 354 --repo IronbellyOrg/IronClaude --json state` (I could not run it; I have no shell). |
| **Verification notes** | Read all 151 lines. (1) Line 54 cites `src/superclaude/cli/sprint/tmux.py` and line 55 `src/superclaude/cli/roadmap/convergence.py`: neither folder exists today (S6); the file does say its line numbers are "as of commit `5e513796`". (2) Line 72 states the rule "2 fix cycles (3 reviews)": the shipped rule today is 3 fix cycles and 4 reviews (`pragmatic.md:357`). (3) Relative links `../post-release-report.md` and `../user/D06-plan-implement-review-cap.md` resolve. (4) `tests/skills/test_review_severity_rule.py`, named at line 93, exists. Not DELETE: I have no proof the issue is closed. |

### `docs/testing/v5.0.0/impact-validation/william.md`

| Field | Value |
|-------|-------|
| **What it does** | One-time work instructions addressed to one person for GitHub issue 354: reproduce 16 known bugs and run two codegraph cost measurements (tokens per session, indexing time and memory). |
| **Nature** | one-time artifact (task brief) |
| **References** | `tests/pr_submit/fixtures/cosmos-pr377-late-comment.json:31,44,55,75` holds the path as a data string inside a recorded review comment; the fixture does not open the file. No other hit (Grep `impact-validation`, whole repo outside `.dev/` and `.claude-audit/`). |
| **CI/CD usage** | None (S4). The fixture that mentions its path is test data and does not need the file on disk (not verified by running the test). |
| **Superseded by / duplicates** | No superseding file found. Sibling `leandro.md` is the same kind of brief. |
| **Risk notes** | No runtime or CI impact expected if moved. It instructs the reader to run `docs/testing/v5.0.0/c-e2e-run.sh` (line 59) and cites the transcript (line 62), so it depends on those two files. Several bug locations point at code that no longer exists. |
| **Recommendation** | FLAG — MISPLACED — same as `leandro.md`: a dated task brief, to be moved to the issue's record folder or deleted once issue 354 is confirmed closed; the fixture string is historical data and needs no update. Evidence that settles it: the state of issue 354, and one run of `uv run pytest tests/pr_submit -q` after the move. |
| **Verification notes** | Read all 105 lines. (1) Line 47 `src/superclaude/cli/sprint/logging_.py`, line 48 `src/superclaude/cli/cli_portify/commands.py`, line 55 `src/superclaude/cli/roadmap/executor.py`: those folders do not exist today (S6). (2) Line 52 `src/superclaude/commands/improve.md`: no such command file today (S6). (3) Line 51 `src/superclaude/commands/business-panel.md` exists. (4) The relative link `../post-release-report.md` resolves. Not DELETE: one live path string in a fixture and no proof the issue is closed. |

### `docs/testing/v5.0.0/post-release-report.md`

| Field | Value |
|-------|-------|
| **What it does** | The report of the `/sc:post-release v5.0.0` run of 2026-11-03 (status partial): what docs were updated or created, the install result, and the open gap and bug list (items O1 to O23 and N1 to N12). It opens with a machine-readable result header. |
| **Nature** | doc (version-pinned run record) |
| **References** | `docs/testing/v5.0.0/impact-validation/leandro.md:50` and `william.md:43` (relative links; both briefs use its O and N labels as bug ids). Self-references at its own lines 5, 147. The sibling manifest is cited as prior-run evidence by `docs/testing/master-51f0c9a1/post-release-report.md:17` and `docs/testing/v6.4.0/post-release-report.md:17`. |
| **CI/CD usage** | None (S4). `tests/skills/test_post_release_anchor.py` builds its own fake `docs/testing/v2.0.0/` records and does not read this file. Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | Not superseded as a record. As the baseline for the next run it was replaced by the v6.0.0, master-51f0c9a1, v6.4.0 and v6.4.1 runs (each has its own `post-release-report.md`). |
| **Risk notes** | Removal breaks the two relative links in the impact-validation briefs and loses the only place where the O and N finding labels are defined. Its header holds an absolute path of a worktree that no longer needs to exist (`/home/coder/workspaces/worktrees/IronClaude/post-release-v5.0.0/...`, lines 5-6); that is a recorded value, not a live link. |
| **Recommendation** | KEEP — STALE — a dated run record that two other files link to and whose labels they depend on; it describes the 5.0.0 surface (sprint, roadmap, prd, cli-portify), much of which was later removed. |
| **Verification notes** | Read lines 1-40. (1) Line 33 lists capabilities "Sprint, roadmap, tasklist, ... prd, ... portify, cleanup-audit" as CLI areas: none of those is a CLI group today (S6); true for the tag it records. (2) Lines 8 and 69 name `docs/testing/v5.0.0/c-e2e-transcript.txt`: exists. (3) Line 9 evidence path `docs/testing/v5.0.0/user/D07-pr-submit.md`: exists. Not checked: the `.dev/releases/current/v5.0.0/post-release/CONSOLIDATED-PLAN.md` path it cites (the audit rules say not to search `.dev/`). |

### `docs/testing/v5.0.0/user/D04-session-memory.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run 5.0.0 test guide for project memory files under `.superclaude/memory/`, driven by the slash commands `/sc:save`, `/sc:load` and `/sc:pm`, including a read-only fallback to old `.serena/memories/` files. |
| **Nature** | doc (version-pinned test guide) |
| **References** | `docs/testing/v5.0.0/README.md:38`; `docs/testing/v5.0.0/post-release-manifest.json:935,1254`. Carried as a "historical record" by later manifests: `docs/testing/v6.0.0/post-release-manifest.json:1227`, `docs/testing/master-51f0c9a1/post-release-manifest.json:1966`, `docs/testing/v6.4.0/post-release-manifest.json:2341` (line 2335 there: "v5.0.0 guide kept as a historical record; not updated for 6.0.0"). No `reuse:` line points at it (S3). |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | No superseding guide found: the v6.4.0 manifest marks the memory-files capability's user guide as "missing" at the start of that run (`:2332`) and keeps pointing here. |
| **Risk notes** | Removal leaves four dangling manifest entries and one dead README link. Kept as is, it tells a tester to run two commands that no longer ship, and the newest manifest still lists it as the guide for a capability that does still exist in part. |
| **Recommendation** | FLAG — STALE — this guide describes things that do not exist: mark it at the top as covering removed commands, and decide whether the surviving part (`/sc:pm` reading `.superclaude/memory/`) needs a current guide, since the v6.4.0 manifest shows none. Evidence that settles it: the owner's answer on whether file memory is still a supported feature. |
| **Verification notes** | Read lines 1-45. (1) Source of truth `src/superclaude/commands/save.md` and `src/superclaude/commands/load.md`: neither file exists today (S6), and Grep `sc:save\|sc:load` in `src/superclaude/{commands,core,skills/sc-pm-protocol}` finds nothing. (2) Step 1 expects `commands/sc/pm.md` to hold 2 mentions of `.superclaude/memory`: today 3 (`src/superclaude/commands/pm.md:12,16,47`). (3) Step 1 expects `agents/pm-agent.md` 25 and `skills/sc-pm-protocol/SKILL.md` 15: both still match (Grep counts 25 and 15). (4) `superclaude --version` 5.0.0: false today. |

### `docs/testing/v5.0.0/user/D10-sprint.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run 5.0.0 test guide for the `superclaude sprint` command group (run a task list as headless Claude sessions, resume, checkpoints, attach, kill, status, logs). |
| **Nature** | doc (version-pinned test guide) |
| **References** | `docs/testing/v5.0.0/README.md:44`; `docs/testing/v5.0.0/post-release-manifest.json:697,711,725,1260`. `docs/testing/v6.0.0/audit.log:20` records "v5.0.0 guides D10, D11, D13 describe removed commands". No `reuse:` line (S3), no test, no later manifest. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | No superseding file: the feature was removed, not replaced by a new guide. Neither `master-51f0c9a1/user/` nor `v6.4.0/user/` has a sprint guide. |
| **Risk notes** | Removal leaves one dead README link and four entries in the v5.0.0 manifest. No runtime, CI or test impact. Every step fails on any build after 5.0.0. |
| **Recommendation** | FLAG — STALE — this guide describes a command group that does not exist: either add a "removed in 6.0.0" banner (cheapest, keeps the v5.0.0 record whole) or delete it together with its README row and manifest entries. Evidence that settles it: the owner's rule for removed-feature guides inside a kept release record. |
| **Verification notes** | Read lines 1-30. (1) Source of truth `src/superclaude/cli/sprint/commands.py`, `tmux.py`, `logging_.py`, `config.py`, `models.py`, `executor.py`: the `sprint` package does not exist today (Glob for `cli/sprint/{commands,__init__}.py` returns nothing). (2) `superclaude sprint` is not registered in `main.py:570-631`. (3) Not DELETE because references exist inside its own folder (README:44, manifest:697) and the folder is a deliberately kept record. |

### `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-run 5.0.0 test guide for `superclaude roadmap` (run, validate, accept-spec-change) and `superclaude tasklist validate`. |
| **Nature** | doc (version-pinned test guide) |
| **References** | `docs/testing/v5.0.0/README.md:45`; `docs/testing/v5.0.0/post-release-manifest.json:739,1261`. `docs/testing/v6.0.0/audit.log:20` says it describes removed commands. No `reuse:` line (S3), no test, no later manifest. |
| **CI/CD usage** | None (S4). Content-scanned by docs walkers (S5). |
| **Superseded by / duplicates** | No superseding file: both command groups were removed and have no later guide. |
| **Risk notes** | Same as D10: one dead README link and two manifest entries if removed; no runtime, CI or test impact. Every step fails on any build after 5.0.0. |
| **Recommendation** | FLAG — STALE — this guide describes two command groups that do not exist: same action as D10 (banner or removal together with its README row and manifest entries), and both should be decided together. |
| **Verification notes** | Read lines 1-30. (1) Source of truth `src/superclaude/cli/roadmap/commands.py`, `executor.py`, `validate_executor.py` and `src/superclaude/cli/tasklist/commands.py`: neither package exists today (Glob returns nothing for `cli/roadmap/` and `cli/tasklist/`). (2) Neither `roadmap` nor `tasklist` is registered in `main.py:570-631`. (3) `src/superclaude/cli/pipeline/` paths it also cites were not checked. |

## Broken References Found

All of these are citations of code "as of" an old commit or tag, so they were true when written. They are broken against the current tree. The folder checks are the Glob in S6.

- [ ] `docs/testing/v5.0.0/user/D04-session-memory.md:5` -> `src/superclaude/commands/save.md` — command file no longer exists
- [ ] `docs/testing/v5.0.0/user/D04-session-memory.md:5` -> `src/superclaude/commands/load.md` — command file no longer exists
- [ ] `docs/testing/v5.0.0/user/D10-sprint.md:5` -> `src/superclaude/cli/sprint/` — whole package removed
- [ ] `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md:5` -> `src/superclaude/cli/roadmap/` — whole package removed
- [ ] `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md:5` -> `src/superclaude/cli/tasklist/` — whole package removed
- [ ] `docs/testing/v5.0.0/impact-validation/william.md:47` -> `src/superclaude/cli/sprint/logging_.py` — package removed
- [ ] `docs/testing/v5.0.0/impact-validation/william.md:48` -> `src/superclaude/cli/cli_portify/commands.py` — package removed
- [ ] `docs/testing/v5.0.0/impact-validation/william.md:52` -> `src/superclaude/commands/improve.md` — command file no longer exists
- [ ] `docs/testing/v5.0.0/impact-validation/william.md:55` -> `src/superclaude/cli/roadmap/executor.py` — package removed
- [ ] `docs/testing/v5.0.0/impact-validation/leandro.md:54` -> `src/superclaude/cli/sprint/tmux.py` — package removed
- [ ] `docs/testing/v5.0.0/impact-validation/leandro.md:55` -> `src/superclaude/cli/roadmap/convergence.py` — package removed

Drifted line citations, where the file exists but the line moved, are noted in the profiles (E09, E10, E12, master D10, master D12) and are not counted here.

## Remaining / Not Audited

- (none). Every file was opened. The limits of what was read are stated above under "Reading depth".

## Summary

- KEEP: 19 | MOVE: 0 | DELETE: 0 | FLAG: 6 | Broken references: 11

Notes for the consolidator:
- The 16 `master-51f0c9a1` guides stand or fall together with their folder. They are the baseline of the v6.4.0 run and every one is named by a "Supersedes" or "Carried forward" line in `docs/testing/v6.4.0/`.
- The `docs/testing/v5.0.0/` folder cannot be moved as a whole without editing 45 `reuse:` lines in `docs/testing/release/` and `tests/skills/test_model_alias_policy.py:378`.
- The six FLAG files (v5.0.0 `README.md`, `leandro.md`, `william.md`, D04, D10, D11) are the only ones where a person has something to decide.
- Not checked: the state of issue 354 (no shell), anything under `.dev/`, and the full text of the guides beyond their header blocks.
