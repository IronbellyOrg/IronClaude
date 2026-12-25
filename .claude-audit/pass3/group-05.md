# Group 05: `docs/testing/` release records (Pass 3)

**Status**: Complete
**Files in group**: 135   **Profiled**: 4   **Sampled / directory-assessed**: 53 files read in 7 folders
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Medium

Folder counts (Glob `docs/testing/**`): `master-51f0c9a1` 31, `release` 24, `v5.0.0` 25, `v6.0.0` 6, `v6.4.0` 42, `v6.4.1` 5, `v6.5.0` 2. There is no file directly in `docs/testing/`, so the "loose files" of the group definition are the 2 files of `v6.5.0`. There is no `docs/testing/README*`.

## Directory-level assessments

### What reads these folders (searched `src/`, `tests/`, `scripts/`, `.github/`, `plugins/`, `docs/`, root files; pattern `docs/testing`)

| Reader | What it reads | Evidence |
|---|---|---|
| Baseline finder of `/sc:post-release` | Every `post-release-manifest.json` under `docs/testing/` and `.dev/releases/`, by recursive search; it then picks the highest tag below the version asked for | `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:524-531`, `:451-467` |
| Release test catalogue and its scripts | Only `docs/testing/release/*.md` and `e2e-install.sh` | `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:5-35`, `scripts/common.sh:272,338`, `scripts/run-test.sh:187` |
| Tests | `release/` step files, the two baselines, `e2e-install.sh` | `tests/skills/test_release_testing_coverage.py:36`, `test_release_testing_file_tests.py:908`, `test_release_testing_record.py:1011`, `test_release_testing_baselines.py:5,9`, `test_release_testing_e2e_install.py:1`, `tests/docs/test_post_release_docs.py:226,234`, `tests/skills/test_release_prep_runs_post_release.py:288` |
| One test outside the release test | `docs/testing/v5.0.0/user/D12-reflect.md` (it must not contain `claude-opus-4-8`) | `tests/skills/test_model_alias_policy.py:376-381` |
| Release prep script | Lists `docs/testing/release/` as a protected path | `scripts/release_prep.py:115` |
| User docs, as evidence links | The install transcripts of `v6.0.0`, `master-51f0c9a1`, `v6.4.0`, `v6.4.1` | `docs/getting-started/upgrading.md:41-44,124,241,390,393,414,486`; `docs/getting-started/installation.md:362,657`; `docs/user-guide/commands.md:11` |
| Live step files, by `reuse:` lines | 11 guides of `v5.0.0` | 38 `reuse:` lines in `docs/testing/release/G01,G02,G03,G04,G06,G09,G12,G15,G17` (pattern `^reuse: `; the 39th hit is the example at `release/README.md:87`) |

Negative result: pattern `docs/testing/(v6\.4\.0|master-51f0c9a1)/(user|sysop)/` in `src/`, `tests/`, `scripts/`, `.github/`, `plugins/`, `docs/user-guide`, `docs/reference`, `docs/developer-guide`, `docs/releases`, `docs/getting-started`, `docs/designs`, `docs/testing/release`, root `*.md`, `Makefile`: 0 matches. The 61 hand-test guides of those two folders are named only by each other and by the report and manifest of their own folder.

### Written retention rule

There is none. What exists is one sentence, repeated: "Guide folders written by earlier runs stay as history" (`docs/releases/v6.4.0.md:103`, `docs/releases/v6.3.0.md:101`, `docs/getting-started/upgrading.md:549`, `docs/testing/v6.4.0/README.md:5`) and "The old guides are history and are never edited" (`docs/testing/release/README.md:90`). `docs/developer-guide/release-procedure.md:264` says only where the output goes. Nothing says how long a folder stays, whether it may move to an archive, or which files a later run depends on.

### `docs/testing/release/` (24 files)
- **Purpose**: the live step files of `/sc:release-testing`: 18 group files, the cross-cutting rows, the shared install script, two baselines, a format guide and a rehearsal runbook.
- **Read**: `README.md` (whole), `G07`, `G09`, `G15`, `G17`, `G18`, `XC-cross-cutting.md`, `plugin-drift.md`, `a6-baseline.md`, `rehearsal.md`, `e2e-install.sh` (first 8 to 60 lines each).
- **Health**: good. Every file has a code or test reader, or is named by the README.
- **Cross-folder duplication**: none by copy. It depends on `v5.0.0` through the 38 `reuse:` lines. `e2e-install.sh:3-4` says it is a parametrised copy of `v6.0.0/c-e2e-run.sh`.
- **Verdict**: KEEP. Must stay.

### `docs/testing/v5.0.0/` (25 files)
- **Purpose**: record of the first run, with 18 hand-test guides.
- **Read**: `README.md` (whole), `user/D07`, `D09`, `D10`, `D12`, `sysop/E01`, `impact-validation/leandro.md`, `william.md`, `c-e2e-run.sh`, `post-release-report.md`, `post-release-manifest.json` (heads).
- **Health**: mixed. 11 guides are still used by the live release test and one is read by a test. 4 guides describe removed commands and 2 task briefs are misplaced (both already tracked in Pass 2).
- **Cross-folder duplication**: it is the first of three generations of the same guides (see matrix).
- **Verdict**: KEEP. Must stay while the `reuse:` lines and `test_model_alias_policy.py:378` exist. Not a candidate for an archive tag.

### `docs/testing/v6.0.0/` (6 files)
- **Purpose**: record of the 6.0.0 run, no guides.
- **Read**: `README.md`, `audit.log`, `c-e2e-run.sh`, `post-release-report.md`, `post-release-manifest.json` (5 of 6).
- **Health**: fine as a record.
- **Readers**: `upgrading.md:390` links its transcript; `e2e-install.sh:4` and `docs/designs/sc-release-testing.md:202,223,235` name its script and README; the baseline finder can still pick its manifest for a run of a version below 6.4.0.
- **Verdict**: KEEP. Pure history apart from one doc link; an archive tag could hold it if that link is changed.

### `docs/testing/master-51f0c9a1/` (31 files)
- **Purpose**: record of an untagged run, with 25 hand-test guides.
- **Read**: `README.md`, `audit.log`, `c-e2e-run.sh`, `post-release-report.md`, `sysop/E04`, `E08`, `E11`, `user/D06`, `D08` (9 files), plus the header keys of the manifest by Grep.
- **Health**: pure history. Its manifest has `"tag": null` (`post-release-manifest.json:5`), so the baseline finder skips it on every run (`resolve.py:459-461`; the 6.5.0 run printed `skipped_no_tag=1`, `docs/testing/v6.5.0/post-release-report.md:19`). No code or test reads any file here.
- **Outside references**: `upgrading.md:44,414` (transcript) and `v6.4.0/sysop/E11-worktree-cleanup.md:5`, a 9-line pointer that tells the reader to run this folder's E11 guide.
- **Cross-folder duplication**: 24 of its 25 guides were rewritten in `v6.4.0` at 87% line overlap (see matrix).
- **Verdict**: KEEP under the written "stay as history" sentence. It is the strongest candidate for an archive tag; the two links above must be handled first.

### `docs/testing/v6.4.0/` (42 files)
- **Purpose**: record of the 6.4.0 run with 36 guides, the last set the skill will ever write (`README.md:5`).
- **Read**: `README.md`, `audit.log`, `c-e2e-run.sh`, `post-release-report.md`, `sysop/E04`, `E08`, `E11`, `E13`, `user/D06`, `D08`, `D14` (11 files).
- **Health**: fine as a record; many counts are out of date (already tracked in Pass 2).
- **Readers**: transcript cited by `upgrading.md:41,393,486` and `installation.md:362,657`; manifest reachable by the baseline finder. The 36 guides have no reader outside the folder.
- **Verdict**: KEEP.

### `docs/testing/v6.4.1/` (5 files)
- **Read**: `post-release-report.md` (whole), `c-e2e-run.sh` (70 lines), both transcripts (30 lines each); header keys of the manifest by Grep.
- **Health**: fine. Transcript cited by `upgrading.md:42,124,241` and `commands.md:11`. The manifest is the baseline of the 6.5.0 run (`v6.5.0/post-release-manifest.json:14`).
- **Verdict**: KEEP.

### `docs/testing/v6.5.0/` (2 files)
- **Read**: both (report whole, manifest first 40 lines).
- **Health**: current. The manifest is the one the next run will pick. No install script or transcript: this run made none (`post-release-report.md:71-83`), so the `c-e2e-run.sh` family ends at `v6.4.1`.
- **Verdict**: KEEP.

## Profiles

### `docs/testing/master-51f0c9a1/post-release-manifest.json`
| Field | Finding |
|---|---|
| What it does | Machine record of the untagged run at commit `51f0c9a1`: feature list, coverage cells, guide paths. |
| Nature | Generated JSON record, schema 1. |
| References | Found by recursive search at `resolve.py:529`; named by `docs/testing/master-51f0c9a1/README.md:8` and `v6.4.0/post-release-report.md:17`. |
| Similar files | The 5 other manifests. 82% with `v6.4.0`, 74% with `v6.0.0`, 72% with `v6.4.1`, 52% with `v5.0.0` (computed table). |
| Superseded? | Yes, by `v6.4.0/post-release-manifest.json`, which used it as its baseline by hand. |
| Currently used? | No. `"tag": null` at line 5 makes `resolve.py:459-461` return `no_tag`, so it can never be chosen. |
| Recommendation | KEEP as part of the folder; decide at folder level (see FLAG 1). |

### `docs/testing/v6.4.1/post-release-report.md`
| Field | Finding |
|---|---|
| What it does | Report of the 6.4.1 run: what was updated, the install run, 14 open gaps. |
| Nature | Generated Markdown record. |
| References | Record set at `resolve.py:856`; Pass 1 KEEP. |
| Similar files | The 5 other reports; 24% to 31% overlap with each (computed table), so no real duplication. |
| Superseded? | No, each report covers one run. |
| Currently used? | As a record only. |
| Recommendation | KEEP. One broken reference at line 120 (see below). |

### `docs/testing/v6.5.0/post-release-report.md`
| Field | Finding |
|---|---|
| What it does | Report of the 6.5.0 run (docs only, no install run). |
| Nature | Generated Markdown record. |
| References | Record set at `resolve.py:856`; Pass 1 KEEP. |
| Similar files | Other reports; not in the computed table. Same template, different content (estimated by reading). |
| Superseded? | No, it is the newest. |
| Currently used? | As the current record. |
| Recommendation | KEEP. One broken reference at line 103 (see below). |

### `docs/testing/v5.0.0/user/D12-reflect.md`
| Field | Finding |
|---|---|
| What it does | Hand-test guide for `superclaude reflect` at 5.0.0. |
| Nature | Historical test guide. |
| References | `tests/skills/test_model_alias_policy.py:378` opens it; `release/G03-review-reflect.md:19,341,448` reuse its steps. |
| Similar files | `master-51f0c9a1/user/D09-reflect.md` and `v6.4.0/user/D09-reflect.md` are its two later generations (those two overlap 93%; overlap with this file not computed). |
| Superseded? | Yes on paper, twice, but the live release test still points here and not at the newer ones. |
| Currently used? | Yes: one test and three live `reuse:` lines. |
| Recommendation | KEEP. It shows that "history, never edited" is not true for this folder (see FLAG 4). |

## Duplication Matrix

Overlap figures come from `.claude-audit/pass3/inputs/docs-testing-cross-version.md` unless marked. `exact-duplicates.md` has no `docs/testing` entry: no two files in the group are byte-identical.

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `master-51f0c9a1/{user,sysop}/` (25 guides, 11,780 lines) | `v6.4.0/{user,sysop}/` same names | 87% over the 25 pairs (3,057 differing of 24,163 lines, summed from the table); single pairs 61% to 98% | Version strings, moved line numbers, a "Supersedes" paragraph; real new steps only in D06 (61%), D05 (77%), E12 (74%), D01 (80%) | KEEP both under the stated policy; FLAG 1 |
| `master-51f0c9a1/sysop/E04-issue-pipeline.md` | `v6.4.0/sysop/E04-issue-pipeline.md` | 98% | Read both heads: only the anchor line, the "Supersedes" paragraph and `WORKER-CONTRACT.md` line numbers (424 to 438) differ; the v6.4.0 file says so itself at line 5 | KEEP both (history) |
| `master-51f0c9a1/sysop/E08-observe.md` | `v6.4.0/sysop/E08-observe.md` | 94% | "Only the version strings changed" (`v6.4.0/sysop/E08-observe.md:3`) | KEEP both (history) |
| `master-51f0c9a1/sysop/E11-worktree-cleanup.md` | `v6.4.0/sysop/E11-worktree-cleanup.md` | 4% | The v6.4.0 file is a 9-line pointer to the master file. This is the only pair that avoided a copy | KEEP; the pointer is why the master folder cannot simply go |
| `v5.0.0/user/D01`, `D02`, `D03`, `sysop/E01`, `E02` | `master-51f0c9a1` same names | 42%, 57%, 59%, 57%, 69% | Rewritten for 6.1.0; expected values changed | KEEP both |
| `v5.0.0/user/D09-hooks-freshness-pragmatic.md` | `master-51f0c9a1/user/D08-...` then `v6.4.0/user/D08-...` | v5 to master not computed (renumbered); master to v6.4.0 88% | Three generations of one guide. The live step file `release/G15-freshness-hooks.md` reuses the oldest one | FLAG 2 |
| `v5.0.0/user/D07-pr-submit.md` | `master-51f0c9a1/user/D06-pr-submit.md` then `v6.4.0/user/D06-pr-submit.md` | master to v6.4.0 61% | Round defaults 2/5 became 4/6; v6.4.0 adds `--frozen-head`, `--worktree`, 4 new steps | KEEP all; `release/G06:64` reuses the oldest |
| `master-51f0c9a1/c-e2e-run.sh` | `v6.4.0/c-e2e-run.sh` | 81% | Tag variable instead of anchor commit | Belongs to Group 02; history |
| `v6.4.0/c-e2e-run.sh` | `v6.4.1/c-e2e-run.sh` | 92% | Read both heads: lines 22 to 70 are the same code; v6.4.1 changes `TAG`, `WANT_VERSION`, the temp folder name and adds scenario 5 | Belongs to Group 02; history, superseded by `release/e2e-install.sh` |
| `v6.0.0/c-e2e-run.sh` | `master-51f0c9a1/c-e2e-run.sh` | 48% | 3 scenarios against 4; fallback install source added | history |
| `v5.0.0/c-e2e-run.sh` | every later `c-e2e-run.sh` | 12% to 19% | A different, 71-line script with hardcoded host paths | history |
| `v6.0.0/c-e2e-run.sh` | `release/e2e-install.sh` | not computed | `e2e-install.sh:3-12` lists what it changed; it is the live fork of the v6.0.0 script, while master, v6.4.0, v6.4.1 are a second line of copies | Group 02 decides; no action here |
| `c-e2e-transcript.txt` of `master-51f0c9a1` | of `v6.4.0` | 82% | Same scenarios, other version and counts | KEEP both: each is cited by `upgrading.md` |
| `c-e2e-transcript.txt` of `v6.4.0` | of `v6.4.1` | 73% | v6.4.1 adds scenario 5 | KEEP both |
| `v6.4.1/c-e2e-transcript.txt` | `v6.4.1/c-e2e-transcript-run1-red.txt` | high (estimated by reading: 28 of the first 30 lines are identical, only the temp folder name and time differ; the report says the red run differs only in the last check, `post-release-report.md:90`) | Final real-home check | Already tracked in Pass 1 (REVIEW) and Pass 2; no new finding |
| `post-release-manifest.json` of `v6.4.0` | of `v6.4.1` | 84% | Carried forward by design: each run copies the earlier rows | KEEP; by design |
| `post-release-manifest.json` of `master-51f0c9a1` | of `v6.4.0` | 82% | same | KEEP |
| `post-release-manifest.json` of `v5.0.0` | of `v6.0.0` | 68% | same | KEEP |
| `post-release-report.md`, any two folders | | 20% to 31% | Same template, different content | KEEP; not duplicates |
| `README.md` of `v6.0.0`, `master-51f0c9a1`, `v6.4.0` | each other | 41% to 55% | Same 5-row file table, different run facts | KEEP |
| `audit.log` of `v6.0.0`, `master-51f0c9a1`, `v6.4.0` | each other | 50% to 64% | Same 22-line header format | KEEP |

How much each folder repeats an earlier one, in short: `v6.4.0` repeats `master-51f0c9a1` heavily (guides 87%, transcript 82%, manifest 82%, script 81%); `v6.4.1` repeats `v6.4.0` (script 92%, manifest 84%, transcript 73%); `master-51f0c9a1` repeats `v6.0.0` moderately (manifest 74%, transcript 65%, script 48%); `v6.0.0` repeats `v5.0.0` weakly (manifest 68%, transcript 41%); `release` and `v6.5.0` repeat nothing.

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- **FLAG 1: no retention rule, and two guide generations with no reader.** Paths: `docs/testing/master-51f0c9a1/` (31 files) and the 36 guides under `docs/testing/v6.4.0/{user,sysop}/`. Evidence: 0 outside references to either guide set (search above); 87% overlap between them; the master manifest can never be picked (`"tag": null`, `resolve.py:459-461`). Action: write one retention rule (a short `docs/testing/README.md`, or a paragraph in `docs/developer-guide/release-procedure.md` near line 264) that says which folders are live, which are history, and when a history folder moves to an archive tag. If `master-51f0c9a1` is archived, first repoint `docs/getting-started/upgrading.md:44,414` and replace the pointer `docs/testing/v6.4.0/sysop/E11-worktree-cleanup.md` with the guide text. What settles it: the owner's answer on whether "stay as history" means "in the working tree for good".
- **FLAG 2: the live release test depends on the oldest folder.** 38 `reuse:` lines in 9 files of `docs/testing/release/` point at 11 guides of `docs/testing/v5.0.0/` (`D03`, `D05`, `D06`, `D07`, `D08`, `D09`, `D12`, `D14`, `D16`, `E01`, `E02`), although `master-51f0c9a1` and `v6.4.0` hold newer versions of the same guides. `release/README.md:90` admits every expected value there is stale. Pass 2 recorded the dependency for `v5.0.0/README.md` (it said 45 lines; my anchored count is 38 plus one example). New here: the newer generations are bypassed, so `v5.0.0` is the one history folder that cannot be archived. Action: either copy the reused "Do" blocks into the `release/` step files, which frees `v5.0.0`, or state in the retention rule that `v5.0.0` is a live dependency. What settles it: a decision on whether step files may depend on a release record.
- **FLAG 3: `audit.log` is a required record file that git ignores.** `resolve.py:856` and `src/superclaude/skills/sc-post-release-protocol/SKILL.md:114-126,289-332` treat `audit.log` as part of the record; `.gitignore:86` ignores `*.log`. Result: three folders have it by force-add (`v6.0.0`, `master-51f0c9a1`, `v6.4.0`; `v6.4.0/post-release-report.md:154` says so), three do not (`v5.0.0`, `v6.4.1`, `v6.5.0`). Action: add an exception line for `docs/testing/**/audit.log` to `.gitignore`, or make the skill stop listing the file as a committed artifact. What settles it: whether the next run should commit it.
- **FLAG 4: "history, never edited" is contradicted in `v5.0.0`.** `tests/skills/test_model_alias_policy.py:376-381` fails if `docs/testing/v5.0.0/user/D12-reflect.md` contains `claude-opus-4-8`, and `docs/testing/v5.0.0/user/D07-pr-submit.md:3` carries a later-added banner (issue 1102). Action: reword `release/README.md:90` and the "stay as history" sentences to say what is actually allowed (banners and model-name fixes), or drop the test. Impact: wording only.
- No DELETE, CONSOLIDATE or MOVE. The copies are records kept by a written (if thin) policy; merging them would destroy what they record.
- Already tracked in Pass 1/2, not re-flagged: stale counts and line numbers in the `master-51f0c9a1` and `v6.4.0` guides; `v5.0.0` guides D04, D10, D11, D13 describing removed commands; `v5.0.0/impact-validation/leandro.md` and `william.md` as misplaced task briefs; the banner request for `v5.0.0/README.md`; absolute worktree paths in the `audit.log` and report headers; the red `v6.4.1` transcript.

## Broken References Found

- `docs/testing/v6.4.1/post-release-report.md:120` -> `docs/testing/v6.4.1/audit.log` (missing; Glob `docs/testing/**/audit.log` returns only the `master-51f0c9a1`, `v6.0.0`, `v6.4.0` copies)
- `docs/testing/v6.5.0/post-release-report.md:103` -> `docs/testing/v6.5.0/audit.log` (missing; same Glob)

Not counted: `docs/testing/v5.0.0/post-release-report.md:102,154` names its missing `audit.log` but says it is git-ignored.

## Remaining / Not Audited

- Most files were read only in their first 6 to 70 lines; whole reads: 5 READMEs, the `v6.4.1` and `v6.5.0` reports, the 3 `audit.log` files, `v6.4.0/sysop/E11`.
- Not opened at all: 13 of the 18 `release/G*.md` files beyond their `reuse:` lines, 14 `v5.0.0` files, 21 `master-51f0c9a1` files, 31 `v6.4.0` files, `v6.0.0/c-e2e-transcript.txt`, the bodies of every transcript and manifest.
- `master-51f0c9a1` got 9 sampled files, one short of the 10 asked for.
- Overlap of the v5.0.0 guides with their renumbered successors, of `e2e-install.sh` with the `c-e2e-run.sh` files, and of the two `v6.4.1` transcripts was not computed.
- I could not read the Pass 2 recommendation for `v6.4.1/c-e2e-transcript-run1-red.txt` (`pass2/index.tsv:181`; the search tool cut the line), so I only state that Pass 2 covered it.
- `.dev/` was not searched. Whether the steps a `reuse:` line names still exist in the v5.0.0 guides was not checked step by step; all 11 target files exist.
- Group 02 owns the script comparison; I gave only the computed figures.

## Summary
- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 4 | KEEP: 7 (folders) | Broken references: 2

## Notes
- The headline for the owner: only `release/` (24 files), 11 guides plus one test-read guide in `v5.0.0`, the newest manifests, and the transcripts linked from `docs/getting-started/` have a reader. About 61 guide files in `master-51f0c9a1` and `v6.4.0` are 87% the same text twice and nothing reads them.
- The family stops growing by itself: since 6.4.0 the skill writes no guides, and the 6.5.0 run wrote no install script or transcript, so a new release adds 2 files, not 30 to 40.
- The 87% figure is my sum over the 25 rows of the computed table, not a figure the table states.
