# Task 9: reference search of the clean-up dry run

Command:

    superclaude dev-archive clean --not-a-record .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts --list-out .dev/evidence/dev-archive/clean.list --hits-out .dev/evidence/dev-archive/clean-hits.tsv

The command does the search itself (`src/superclaude/cli/dev_archive/clean.py`, `_reference_search`):

- `git grep -F -I -n` over the tracked files of the working tree, for the full path and the shorter endings of each file
- the same search over the files of `origin/integration`
- `git grep -F -I -n` for the bare file name inside the file's own entry folder
- every text member of each archive listed below

## Archives read

- `.dev/tasks/done-archive/2026-W22.zip`
- `.dev/tasks/done-archive/2026-W23.zip`
- `.dev/tasks/done-archive/2026-W24.zip`
- `.dev/tasks/done-archive/2026-W25.zip`
- `.dev/tasks/done-archive/2026-W26.zip`
- `.dev/tasks/done-archive/2026-W27.zip`
- `.dev/tasks/done-archive/2026-W40.zip`
- `.dev/tasks/done-archive/2026-W44.tgz`
- `.dev/tasks/done-archive/2026-W45.tgz`
- `.dev/tasks/done-archive/2026-W45.zip`
- `.dev/tasks/done-archive/2026-W46.tgz`
- `.dev/tasks/done-archive/2026-W47.tgz`
- `.dev/tasks/done-archive/2026-W47.zip`
- `.dev/tasks/done-archive/2026-W48.tgz`
- `.dev/tasks/done-archive/2026-W48.zip`
- `.dev/tasks/done-archive/2026-W49-2.zip`
- `.dev/tasks/done-archive/2026-W49.tgz`
- `.dev/tasks/done-archive/2026-W49.zip`
- `.dev/tasks/done-archive/2026-W50-2.zip`
- `.dev/tasks/done-archive/2026-W50.tgz`
- `.dev/tasks/done-archive/2026-W50.zip`
- `.dev/tasks/done-archive/2026-W51-2.zip`
- `.dev/tasks/done-archive/2026-W51-3.zip`
- `.dev/tasks/done-archive/2026-W51-4.zip`
- `.dev/tasks/done-archive/2026-W51.zip`

Archive members not searched because they are not text: 60.

## Hits

Hits file: `.dev/evidence/dev-archive/clean-hits.tsv`, sha256 `87957ecb1403d7a9b69c60338994f878c7b9aee4963f6616a73cd82fe819ead6`, 2566 rows below the head line.

| Class | Counted hits | Ignored hits | Files kept by a reference |
|---|---|---|---|
| `jsonl-streams` | 57 | 0 | 6 |
| `run-logs` | 2509 | 0 | 69 |

Hit rows whose file is in neither class listing: 0. Ignored hits under this package's artifacts folder: 0.
So no listed file is kept only because this package's own files name it: hits there are never counted.

## Sample: the largest files kept by a reference, each with one record that names it

### `jsonl-streams`

| Bytes | File | Reason and record |
|---|---|---|
| 46353874 | `.dev/issues/757/worker-brainstorm/startup-trim/scripts/s8-all.jsonl` | a record names it (.dev/issues/1271/candidates.json:1) |
| 38874972 | `.dev/issues/757/worker-brainstorm/startup-trim/scripts/s5-all.jsonl` | a record names it (.dev/issues/1271/candidates.json:1) |
| 3546501 | `.dev/issues/757/worker-brainstorm/token-research/m8-all-sessions.json.perfile.jsonl` | a record names it (.dev/issues/757/worker-brainstorm/token-research/VERDICT-2-all-sessions.md:3) |
| 2778707 | `.dev/issues/757/worker-brainstorm/startup-trim/scripts/s8-recent.jsonl` | a record names it (.dev/issues/757/worker-brainstorm/startup-trim/00-breakdown.md:212) |
| 2272210 | `.dev/issues/757/worker-brainstorm/startup-trim/scripts/s5-sessions.jsonl` | a record names it (.dev/issues/757/worker-brainstorm/startup-trim/scripts/s6_summary.py:1) |
| 1434387 | `.dev/archive/worktree-reports-20261126/obsctx-plan/.dev/launch-level-observations/evidence/ob-ctx-live-842-governed.jsonl` | a record names it (.dev/issues/695/scout.md:100) |

### `run-logs`

| Bytes | File | Reason and record |
|---|---|---|
| 239013 | `.dev/issues/392/full-suite.log` | a record names it (.dev/reflect/pre-TASK-WF-issueSummary-20261225-050709/final-review.md:33) |
| 120330 | `.dev/issues/1385/artifacts/t14-full-suite.log` | a record names it (.dev/issues/1385/progress.md:47) |
| 118536 | `.dev/issues/1385/artifacts/t14-full-suite-2.log` | a record names it (.dev/issues/1385/artifacts/final-review-managed.md:132) |
| 96434 | `.dev/issues/392/full-final.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23729) |
| 14928 | `.dev/issues/392/targeted.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23739) |
| 9876 | `.dev/issues/392/red.log` | a record names it (.dev/issues/392/worker-prompt.md:31) |
| 8095 | `.dev/troubleshoot/bug-issue540-completion-marker-20261123191058/audit.log` | a record names it (.dev/research/issue540-current-file-locations.json:397) |
| 7044 | `.dev/issues/392/verify-sync.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23742) |
| 5349 | `.dev/troubleshoot/bug-swarm-custom-prompt-help-20261123191427/audit.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:65229) |
| 5261 | `.dev/issues/1385/artifacts/t14-focused-tests.log` | a record names it (.dev/issues/1385/progress.md:45) |
| 2815 | `.dev/issues/1385/artifacts/t2-failing-first.log` | a record names it (.dev/issues/1385/findings-ledger.md:12) |
| 2660 | `.dev/issues/1385/artifacts/t6-mutation.log` | a record names it (.dev/estimation/dataset/4af79006e845/dataset.jsonl:3) |
| 2303 | `.dev/issues/1385/artifacts/t9-failing-first.log` | a record names it (.dev/issues/1385/findings-ledger.md:14) |
| 2096 | `.dev/issues/392/tiers-first.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23741) |
| 1912 | `.dev/issues/1385/artifacts/t1-failing-first.log` | a record names it (.dev/issues/1385/findings-ledger.md:16) |
| 1782 | `.dev/issues/392/e2e/tier-proxy.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23723) |
| 1766 | `.dev/issues/392/tiers-final.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23740) |
| 1741 | `.dev/issues/392/e2e/live-stderr.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23704) |
| 1621 | `.dev/issues/392/baseline-terminal.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23673) |
| 1580 | `.dev/issues/392/e2e/live-proxy.log` | a record names it (.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/after-full-preservation-state.json:23693) |

## Other classes seen

Tracked files under `.dev/` outside `.dev/tasks/`, by file-name ending, the ten largest groups. Nothing is deleted and no rule is proposed.

| Ending | Files | Bytes |
|---|---|---|
| `.md` | 15995 | 201319596 |
| `.jsonl` | 333 | 165276060 |
| `.json` | 4580 | 47885986 |
| `.html` | 16 | 31525448 |
| `.txt` | 1920 | 31079137 |
| `.png` | 166 | 22966222 |
| `.tgz` | 2 | 17926384 |
| `.zip` | 1 | 14438526 |
| `.yaml` | 2202 | 7658295 |
| `.tsv` | 116 | 6299847 |
