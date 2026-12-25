# Area 11: The same small helper written many times (safe file writer, timestamps, hashes, git runners)

Part of the consolidated report `.dev/audits/fable-consolidated/CONSOLIDATED.md` (written 2026-12-25). This file holds 9 statements of the three audits about 6 files or subjects: audit 1 (cleanup audit of 2026-12-23) 0, audit 2 (code review of 2026-12-25) 0, audit 3 (three-pass cleanup audit of 2026-12-25) 9. Each statement appears here and nowhere else in the report.

Sub-issue: see CONSOLIDATED.md (Medium, feature). Issue text: `.dev/audits/fable-consolidated/issues/11-shared-helpers.md`.

Tags: VERIFIED = this report read the file and line again on 2026-12-25 and the claim holds. UNVERIFIED = the claim is a high finding or a delete, move or merge recommendation that this report could not confirm. NOT RE-READ = taken from the audit as written. Statements are sorted by grade inside each file.

### `src/superclaude/cli/engine/clock.py`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1601** · audit 3 (Pass 3, Group 11: Smaller CLI packages and the non-CLI Python packages) · note · `_now` · **FLAG (low) `_now` copies**: four one-line copies of `engine/clock.utc_now`. *[NOT RE-READ by this report]*

### `src/superclaude/cli/issue_watch/launch.py`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1600** · audit 3 (Pass 3, Group 11: Smaller CLI packages and the non-CLI Python packages) · note · `asks/relay.py:307` · **FLAG (low) origin read**: `asks/relay.py:307`, `coord_watch/target.py:45`, `asks/decision_store.py:657`. *[NOT RE-READ by this report]*

### `src/superclaude/cli/review/`
Audits: 3 · statements: 2 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1250** · audit 3 (Pass 3, Group 10: Large CLI packages) · note · `review/` · FLAG timestamp format: one string defined 8 times across `review/` and `swarm/`; `_now` x3 in `review/decide/pipeline/`. *[NOT RE-READ by this report]*
- **C-1251** · audit 3 (Pass 3, Group 10: Large CLI packages) · note · `review/` · FLAG hash helpers: 11 one-line copies in `review/`. *[NOT RE-READ by this report]*

### `src/superclaude/cli/review/decide/invoke/shadow.py`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1252** · audit 3 (Pass 3, Group 10: Large CLI packages) · note · `git` · FLAG `git` runners in `review/decide/`: two near-identical wrappers, and `invoke/shadow.py:53` bypasses the guard in `_proc.py`. *[NOT RE-READ by this report]*

### `src/superclaude/cli/swarm/atomic.py`
Audits: 3 · statements: 3 · strongest grade: note · Agreement: only audit 3 names this file.
Re-read for this report (UNVERIFIED): 36 files under `src/superclaude/cli/` rename or replace a temporary file. Of the five writers the audit calls unsafe, four show a rename with no flush to disk in the cited lines (`review/manifest.py:150-162`, `review/decide/eval/cases.py:796-806`, `calls.py:283-291`, `report.py:463-471`); the cited lines of `score.py` hold no rename, so that line number is unconfirmed.
- **C-1248** · audit 3 (Pass 3, Group 10: Large CLI packages) · note · `path:line` · FLAG file-writer family (20 copies in this group; `path:line` in the matrix): move `swarm/atomic.py` to a neutral module and use it. Unsafe variants: `review/manifest.py:156`, `review/decide/eval/cases.py:800`, `calls.py:287`, `score.py:147`, `report.py:467` do not flush to disk before the rename; `cases.py:802` uses a fixed temp name. *[NOT RE-READ by this report]*
- **C-1596** · audit 3 (Pass 3, Group 11: Smaller CLI packages and the non-CLI Python packages) · note · `cli/contract.py:45` · **FLAG atomic-write family**: nine copies in this group (listed in the matrix), eight more outside it found by grep (`cli/contract.py:45`, `cli/init_lite.py:221`, `cli/install_hooks.py:516`, `cli/observe/export.py:276`, `cli/review/decide/contract.py:604`, `cli/review/decide/eval/runner_env.py:159`, `cli/swarm/normalize.py:264`, `cli/swarm/reduce.py:333`). Action: one text/bytes helper beside `engine/state.write_atomic`. Smallest first step: `pr_submit/contract_setup/writer.py:184-190`, the only one with no cleanup. *[NOT RE-READ by this report]*
- **C-1597** · audit 3 (Pass 3, Group 11: Smaller CLI packages and the non-CLI Python packages) · note · `_fsync_dir` · **FLAG `_fsync_dir`**: five copies, two of them in `cli/issue_watch` itself. *[NOT RE-READ by this report]*

### `src/superclaude/cli/swarm/recipes/_primitives.py`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1249** · audit 3 (Pass 3, Group 10: Large CLI packages) · note · `iso_now` · FLAG swarm recipe helpers: `iso_now` x4 and truncate x3 identical; `recipes/_primitives.py` is the home. *[NOT RE-READ by this report]*
