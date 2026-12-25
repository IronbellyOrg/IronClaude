Status: complete

<!-- SC:POST-RELEASE:RESULT
status: success
run_mode: additive
install_surface_class: package
report_path: /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/docs/testing/v6.4.1/post-release-report.md
manifest_path: /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/docs/testing/v6.4.1/post-release-manifest.json
workstream_results: {"A":{"updated":9,"created":0,"gaps":8,"verified":true},"B":{"updated":4,"created":0,"gaps":9,"verified":true},"C":{"updated":0,"created":1,"gaps":4,"verified":true}}
c_e2e_result: green (five scenarios, second run: every step as designed, real home unchanged; the first run was RED on one foreign bytecode cache file in the real home; transcripts docs/testing/v6.4.1/c-e2e-transcript.txt and c-e2e-transcript-run1-red.txt)
gap_list: [{"workstream":"A","gap":"CHANGELOG [6.4.1] and docs/releases/v6.4.1.md list only issue 1387","evidence":"CHANGELOG.md:5-12","remedy":"owner corrects changelog and release notes"},{"workstream":"A,B","gap":"version metadata VERSION 3.7, package.json 4.1.7, plugin.json 4.3.0","evidence":"git show v6.4.1:VERSION","remedy":"decide retire or bump"},{"workstream":"A","gap":"docs/releases/v6.4.0.md inaccuracies; v6.3.0.md exists without a tag","evidence":"file unchanged between tags","remedy":"owner decision"},{"workstream":"A,B","gap":"CLAUDE.md:128,135 describe two branches; staging exists on origin","evidence":"git ls-remote --heads origin staging","remedy":"owner updates CLAUDE.md"},{"workstream":"A,B","gap":"design docs status lines stale (sc-closeout, surgical-remediation, spec-panel-review-loop)","evidence":"docs/designs/*","remedy":"mark superseded or leave"},{"workstream":"B","gap":"help.md and sc-recommend say six process levels; reflect.md omits --t2-engine","evidence":"commands/help.md:3,65; sc-recommend/SKILL.md:52","remedy":"source pull request"},{"workstream":"B","gap":"make build-plugin expected to fail (plugins/superclaude/manifest missing)","evidence":"scripts/build_superclaude_plugin.py:18","remedy":"run it and fix"},{"workstream":"B","gap":"carried forward unchecked: supervised-orchestration counts, model-aliases counts, engine and unattended defects, release scripts page","evidence":"v6.4.0 manifest B5 B7 B8","remedy":"re-check next run"},{"workstream":"B","gap":"installed skill copies on the host older than the tag","evidence":"~/.claude/skills vs src","remedy":"superclaude install --force on the host"},{"workstream":"C","gap":"saved copies remain after the documented clean-up (72, 75, 6)","evidence":"c-e2e-transcript.txt final surface blocks","remedy":"document agents, templates, core files clean-up"},{"workstream":"C","gap":"pipx-to-v6.1.0 route not run; seeds use the tag installer from a source copy","evidence":"c-e2e-run.sh seed_release","remedy":"run it where 6.1.0 installs from pipx"},{"workstream":"C","gap":"host's own install (pipx 6.4.0) only read, not tested","evidence":"real-home blocks","remedy":"none for the tag"},{"workstream":"C","gap":"first e2e run RED on one foreign pyc in the real home; repeat GREEN","evidence":"c-e2e-transcript-run1-red.txt","remedy":"none, guard stays"},{"workstream":"A","gap":"UNVERIFIED: coordinator-standing against live Orca and the Coder script; /sc:handoff on a real log","evidence":"pages say so","remedy":"run in the Coder test workspace"}]
duration_sec: 2051
-->

# Post-Release Report: `v6.4.1`

- **Version / tag:** `v6.4.1` (tag `v6.4.1`, commit `34ce1fded507c748852762c852fe1dc342e52276`, the merge commit of prep pull request 1417; the GitHub release is published at https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.4.1)
- **Baseline (last post-released tag):** `v6.4.0`. `resolve.py baseline v6.4.1` answered `FOUND tag=v6.4.0 path=docs/testing/v6.4.0/post-release-manifest.json tag_check=TAG_OK`. No 6.2.0 or 6.3.0 tag exists.
- **Run mode:** **additive**. The delta is `git diff v6.4.0 v6.4.1`: 78 commits and 1,701 files, of which about 100 are product, doc and test-support files. The rest are `.dev/` task, review and iteration records (about 1,500 files) and tests.
- **Install-surface class:** `package` (pipx-installable Python package; `update.sh` for clones). Evidence: `pyproject.toml`, `update.sh`; no Dockerfile, deploy scripts or VM runbook.
- **Date:** 2026-12-16
- **Branch:** `clayphi/post-release-6-4-1` (cut from `origin/integration` at `34ce1fded`; the docs pull request goes into `integration`, because `master` has not been promoted)
- **Skill copy that ran:** the installed `~/.claude/skills/sc-post-release-protocol` (three workstreams, no guides). The src copy at the tag differs in `refs/fan-out-pattern.md` (scanner profile rule); the installed text was followed as written.

## Summary

The user-facing surface was brought from the 6.4.0 wording to the 6.4.1 tag: version pins and counts (42 commands, 21 groups), the new `/sc:handoff` command and the new `superclaude coordinator-standing` group, the removed `asks install-net`, the 3-cycle `/sc:workflow` plan review, the `/sc:release-prep`, `/sc:release` and `/sc:release-testing` result text, and a "From 6.4.0 to 6.4.1" upgrade table. Four technical pages were updated and none created. Workstream C ran five throwaway-home scenarios against the tag: the second run is **GREEN**; the first run was RED on the real-home guard alone (one foreign bytecode cache file).

The honest bottom line: the changelog and release notes of 6.4.1 list only one change (issue 1387) although the tag holds several more user-visible ones, and the tag is on `integration` but **not on `master`**. Both are recorded as gaps below, not edited.

## Release-integrity findings

1. **Lineage: recorded `passed`, but the tag is not on `master`.** `resolve.py lineage v6.4.1` answered `PASSED default_branch=integration source=live` (the live default branch is `integration`; tag commit `34ce1fded` is an ancestor of `origin/integration`). `git merge-base --is-ancestor v6.4.1 origin/master` exits 1: `master` is still at `f06c16c61` (the `v6.4.0` tag). The release PR from `integration` to `master` has not been merged. The manifest carries both facts.
2. **Tree equals tag, apart from this run's edits.** The worktree was cut from `origin/integration` at the tag commit, so every scan read the tag. `git show v6.4.1:pyproject.toml` and `__init__.py` both say 6.4.1.
3. **Version metadata carried forward:** `VERSION` reads `3.7`, `package.json` (npm wrapper) says `4.1.7`, `.claude-plugin/plugin.json` says `4.3.0` (re-checked at the tag).
4. **Changelog and release notes are thin.** `CHANGELOG.md` [6.4.1] and `docs/releases/v6.4.1.md` list only issue 1387. The tag also holds `coordinator-standing` and `/sc:handoff` (new), the `asks install-net` removal, the Ponytail v5.4.0 pin, the 3-cycle plan review and the release-command text changes. Not edited: the tag and the GitHub release body are published.
5. **Host.** The host's pipx holds `superclaude 6.4.0` and the installed `~/.claude` copies predate 6.4.1. Every Workstream C step ran in a throwaway home against the tag; the real home was only read.

## Coverage matrix (headline)

Delta capabilities since `v6.4.0`. The full 113-row matrix, with every earlier row carried forward, is in `post-release-manifest.json`.

| Capability | User doc (A) | Tech doc (B) | Install (C) |
|---|---|---|---|
| `superclaude coordinator-standing` (new, 21st group) | ✅ created: `cli-groups.md` section and row, `README.md` | ✅ `coordinator-standing-interface.md` (in the delta); index entries added | ✅ listed by `--help`, answers `--help` |
| `/sc:handoff` (new, first version) | ✅ created: `commands.md` row and section | n-a (prompt command) | ✅ 0 before the upgrade from 6.4.0, 1 after |
| `superclaude asks` (`install-net` removed, `retire-net`) | ⚠️→✅ updated: `cli-groups.md`, `upgrading.md` | ✅ `orchestration-cli-internals.md`, `sweep-engine.md` (in the delta) | ✅ |
| `/sc:release-prep` (nine legs, stop codes) | ⚠️→✅ `commands.md` | ✅ `release-pipeline.md` (in the delta) | n-a |
| `/sc:release`, `/sc:release-testing` (status words, `DECISION NEEDED:`) | ⚠️→✅ `commands.md` | ✅ `release-pipeline.md` | n-a |
| `/sc:workflow` plan review, 3 fix cycles | ⚠️→✅ `commands.md`, `flags.md` | ⚠️→✅ `review-severity-rule.md`, `documentation-index.md` | n-a |
| Ponytail pin v5.4.0 | ✅ `installation.md` (in the delta); `upgrading.md` row | n-a | ✅ plugin cache holds `ponytail/5.4.0` after the upgrade |
| `--frozen-head` kept by `--resume` | ✅ `flags.md:229` | ✅ `pr-submit-merge-guard.md:119` | n-a |
| Version pins and counts (6.4.1; 42 commands; 21 groups) | ⚠️→✅ README, quick-start, installation, upgrading, troubleshooting, common-issues, `commands.md`, `cli-groups.md` | ⚠️→✅ `technical-architecture.md` tree diagram | ✅ counts read from the transcript |

✅ present-and-current · ⚠️ present-but-stale (updated this run) · ❌ missing · n-a not applicable

Every product-path entry of the delta was placed (touched a workstream or internal-only): the list is `delta_categories` in the manifest.

---

## Workstream A: User documentation

- **Scanned:** `README.md`; `docs/user-guide/{cli-groups,commands,flags,agents,orchestrator-mode}.md`; `docs/getting-started/{installation,quick-start,upgrading}.md`; `docs/reference/{troubleshooting,common-issues}.md`. One-shot per workstream: the product delta is about 100 files, so no scanner agents were used.
- **Updated:**
  - `README.md`: upgrade pin `@v6.4.1`, release-notes link, the `coordinator-standing` sentence, "6.4.1 follows 6.4.0".
  - `docs/user-guide/cli-groups.md`: 21 groups, new `coordinator-standing` section and table row (from `--help` and the module text), the `asks install-net` removal.
  - `docs/user-guide/commands.md`: 42 commands, `/sc:handoff` row and section, `/sc:release-prep` stop codes and nine legs, `/sc:release` status words and merge-back go, `/sc:release-testing` `DECISION NEEDED:` line, `/sc:workflow` 3 fix cycles.
  - `docs/user-guide/flags.md`: 3 fix cycles.
  - `docs/getting-started/installation.md`: 6.4.1 column in the counts table, badge, version output.
  - `docs/getting-started/quick-start.md`, `docs/reference/troubleshooting.md`, `docs/reference/common-issues.md`: version output.
  - `docs/getting-started/upgrading.md`: newest tag, counts, retire-data tags, `update.sh` needs `uv` and network, a "From 6.4.0 to 6.4.1" table, a record of the upgrade from 6.4.0.
- **Gaps found:** see the gap list (items 1 to 8).
- **Created:** none (new content went into existing pages).
- **Verification:** a read-only reviewer that did not write the edits (`audit-validator`, tools `Read`, `Grep`, `Glob`) re-tested 18 claims of the A and B edits against `src`, the pages and the transcript: 18 CONFIRMED. One claim, that the `v6.4.0` tag still had `asks install-net`, it could not check without git; it rests on `git diff v6.4.0 v6.4.1 -- src/superclaude/cli/asks/commands.py`, which shows the `-@asks_group.command("install-net")` line. The reviewer also found `review-severity-rule.md:3` giving two baselines; fixed. Static doc tests (`tests/docs`, `tests/skills/test_review_severity_rule.py`, `tests/core/test_project_claude_md_absolute_rules.py`): 261 passed, 1 skipped.

## Workstream B: Technical documentation

- **Scanned:** `docs/developer-guide/{coordinator-standing-interface,documentation-index,README,review-severity-rule,technical-architecture,release-pipeline,pr-submit-merge-guard}.md`, and the 17 open gaps of the `v6.4.0` manifest (workstreams A and B), each re-opened and re-checked at the tag or carried forward with that stated.
- **Stale claims reconciled:** `review-severity-rule.md` said the `/sc:workflow` plan review caps blockers at 2 fix cycles ([CODE-CONTRADICTED] by `refs/remediation.md` rule R1 and the "Fix cycles" paragraph, which say 3); `documentation-index.md` repeated it; `technical-architecture.md` said 41 slash commands (42 in the transcript). All three corrected.
- **Updated:** `docs/developer-guide/review-severity-rule.md`, `documentation-index.md`, `README.md`, `technical-architecture.md` (tree diagram line only; the test-pinned fenced blocks were not touched).
- **Gaps found:** see the gap list. Closed this run: the `v6.4.0` baseline gaps B0 (v6.4.0 is now an ancestor of `integration`), B1 (baseline resolves to `v6.4.0`), B10 (frozen-head wording matches `src`), and parts of B6 and B7.
- **Created:** none. `coordinator-standing-interface.md` already existed in the delta; only its index entries were missing.
- **Verification:** the same reviewer confirmed the B edits (claims 11, 16 and 17: the plan review cap reads 3 with no other contradicting line, both index entries exist, `technical-architecture.md` says 42). The re-checked gap items are listed with their evidence in the manifest (`workstreams.B_tech_docs.gaps`).

## Workstream C: Install & deploy (e2e-validated)

- **Surface class:** `package`. Evidence: `pyproject.toml`, `update.sh`, `Makefile` `sync-dev`, `user_settings_defaults.json`, `install_retired_data.py`.
- **E2E target:** a fresh throwaway `HOME` per scenario under `/tmp`, started with `env -i`; a private copy of the `claude` binary; the real `~/.claude`, `~/.local`, `~/.codegraph` and pipx were only read, before and after.
- **Scenarios:** 1 brand-new user (`pipx install git+https://github.com/IronbellyOrg/IronClaude@v6.4.1`, source "git URL"); 2 upgrade from a genuine `v6.1.0`; 3 upgrade from a genuine `v5.0.0`; 4 `./update.sh` from a clone of the tag; 5 (new) upgrade from a genuine `v6.4.0`.
- **Result:** **GREEN** (second run). Every step ended as designed, `REAL_HOME_UNCHANGED`, `RESULT: GREEN`, `script_exit=0`. The **first run was RED** on the real-home guard alone: one file appeared in the real home, `~/.claude/skills/agent-work-report-protocol/scripts/__pycache__/clickup.cpython-310.pyc`, written at 19:33:10Z mid-run, while every install step of that run had ended as designed. The script imports nothing from that skill, and the writer is not identified: UNVERIFIED. The run was repeated unchanged and came out green.
- **What the runs showed:** `superclaude --version` prints `SuperClaude, version 6.4.1`; `install` lays down 15 core files, 42 commands, 45 agents, 33 skills, 21 hooks, 53 templates, 21 rules, 2 output styles; `doctor --verbose` ends healthy; `coordinator-standing` is listed by `--help` and answers `--help`; the upgrade from `6.4.0` retired nothing, laid down `/sc:handoff` and activated Ponytail 5.4.0 (cache folder `ponytail/5.4.0`); `update.sh` needed `uv` and downloaded `pygments`.
- **Transcripts:** `docs/testing/v6.4.1/c-e2e-transcript.txt` (green) and `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt` (red). A scan for tokens, keys and passwords found none.
- **Updated/created scripts:** created `docs/testing/v6.4.1/c-e2e-run.sh` (the `v6.4.0` script with the tag changed and scenario 5 added; the host repo's own approach, not a second one); re-validated by the two runs above. After a review finding on the pull request (Medium, Augment, verified by an independent read-only reviewer), the Ponytail pin line of scenario 5 (`c-e2e-run.sh:259`) was corrected: the old line searched `settings.json`, where the installer never writes the pin, so both committed transcripts print `[]` for it (`c-e2e-transcript.txt:4405`); the pin lives in `ironclaude-marketplace/.claude-plugin/marketplace.json`. The corrected two lines were run against the kept throwaway home of the green run and printed `[{"ref":"v5.4.0","sha":"4b36f09c2754e7663f93afe1ee8b79b684e59356"}]` and the cache folders `5.3.3 5.4.0`; the whole script was **not** re-run for this one-line change, so the committed transcripts still show the old line.

---

## Honest gap list (all workstreams)

| # | Workstream | Gap | Evidence | Proposed remedy |
|---|---|---|---|---|
| 1 | A | `CHANGELOG.md` [6.4.1] and `docs/releases/v6.4.1.md` list only issue 1387 | `CHANGELOG.md:5-12`; the delta list above | The owner corrects the changelog and release notes (published text, not edited) |
| 2 | A, B | Version metadata: `VERSION` 3.7, `package.json` 4.1.7, `plugin.json` 4.3.0 | `git show v6.4.1:VERSION`, `package.json`, `.claude-plugin/plugin.json` | Decide whether to retire or bump these files |
| 3 | A | `docs/releases/v6.4.0.md` says three new groups (four), guard version 2 (6), omits several 6.4.0 changes; `v6.3.0.md` exists without a tag | file unchanged between the tags | Leave as the published record, or correct by the owner |
| 4 | A, B | `CLAUDE.md:128,135` still describe two branches; the `staging` branch now exists on origin | `git ls-remote --heads origin staging` prints one line | Update the project instruction file by the owner |
| 5 | A, B | Design docs: `sc-closeout.md` still "Design only. Nothing is built"; `surgical-remediation.md` and `spec-panel-review-loop.md` still say 2 fix cycles; four more status lines not re-checked | `docs/designs/*` | Dated records; mark superseded or leave |
| 6 | B | `/sc:help` and `sc-recommend/SKILL.md` say "six process levels" (three); `/sc:reflect` text omits `--t2-engine`; wave 1 to 9 refs of `sc-coordinator-protocol` unchecked | `commands/help.md:3,65`; `sc-recommend/SKILL.md:52`; `commands/reflect.md` | Product text fixes in a source pull request |
| 7 | B | `make build-plugin` expected to fail: `build_superclaude_plugin.py:18` opens `plugins/superclaude/manifest`, which does not exist at the tag | static reading only | Run it; fix the path or add the folder |
| 8 | B | Carried forward unchecked: supervised-orchestration reference counts, `model-aliases.md` counts, engine and unattended defects, release scripts and old test folders have no page | v6.4.0 manifest B5, B7, B8 | Re-check in the next run |
| 9 | B | The installed skill copies on the host are older than the tag (the installed pr-submit text says `--frozen-head` is typed again with `--resume`; `src` at the tag and the user docs say the run log records it) | `~/.claude/skills/sc-pr-submit-protocol/SKILL.md` versus `src` | Run `superclaude install --force` on the host |
| 10 | C | After the documented clean-up, an upgrade still leaves saved copies: 72 (from 6.1.0), 75 (from 5.0.0), 6 (from 6.4.0) | transcript `final surface` blocks | Document the clean-up for agents, templates and core files |
| 11 | C | The pipx-to-v6.1.0 route was not run; seeds use the tag's own installer from a source copy | `c-e2e-run.sh` `seed_release` | Run it on a host that can install 6.1.0 from pipx |
| 12 | C | The host's own install (pipx 6.4.0) was not tested, only read | transcript `real-home` blocks | none needed for the tag |
| 13 | C | First e2e run RED on one foreign bytecode cache file in the real home | `c-e2e-transcript-run1-red.txt`, last 15 lines | None: the repeat is green; the guard stays |
| 14 | A | UNVERIFIED: `coordinator-standing` against a live Orca and the Coder script; `/sc:handoff` on a real session log | the pages say so | Run them in the Coder test workspace |

## Artifacts

- Report: `docs/testing/v6.4.1/post-release-report.md`
- Manifest: `docs/testing/v6.4.1/post-release-manifest.json` (schema 2; `lineage` from `finish`)
- Audit log: `docs/testing/v6.4.1/audit.log`
- E2E script: `docs/testing/v6.4.1/c-e2e-run.sh`
- E2E transcripts: `docs/testing/v6.4.1/c-e2e-transcript.txt` (green), `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt` (red)

## Suggested next step

Review the gap list, then merge the docs pull request into `integration` by hand (the owner's merge). `master` has not been promoted, so the lineage stays "tag not on master" until the release pull request merges `integration` into `master`.
