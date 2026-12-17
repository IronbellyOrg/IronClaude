# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md
Status: complete
## Findings
- R1 | Note | "It flips the reports only when every report passes and has stayed unchanged for the quiet time." | refs/links.md:7 | scripts/iterplan.py:1405-1409 and scripts/lib/cards.py:425-451 | `check links` first requires every report to pass the judgment (iterplan.py:1396-1404). The quiet-time flip is then done per file: each report that has been quiet is flipped even while another report is still waiting (the call then exits 1 with `waiting`). refs/cards.md:7 words the same rule as "that file has stayed unchanged". Wording only; no action rests on it.
## Checked
Read in full: refs/links.md (12 lines, 5 steps plus the closing sentence). Compared against:
- scripts/lib/links.py (all 441 lines): slice size from `link_slice_size` (24, data/thresholds.json:5) and `make_slices`; `check_slices`; `apply_links` (`dry_run` writes nothing); `check_pair` (rejects an adjustment or recommended-answer that decides a gate); `repeat_safe`.
- scripts/iterplan.py:1223-1490 (`_pairs`, `_check_links`, `_apply_links`, `_no_pairs`, registrations at 1488-1490); `_worker_args` and `_worker` (`--end-check`, `--wave`, `--root`, 790-899); `_prepare_qa` and `_qa_round` (1853-1996).
- scripts/lib/state.py:799-827 (`ends_3`, `ends_4`).
- scripts/lib/qa.py:26 (`TARGET_WAVE = {"links": 4, "plan": 9}`).
- scripts/lib/review.py (the ledger gate).
- scripts/lib/rulings.py (grep only).
- refs/cards.md (the section `The worker loop` exists at line 11 and covers wave 4); refs/review.md exists.
- data/thresholds.json; data/error-codes.json:153 (`check buckets` refuses a theme larger than `link_slice_size`, so "at most the slice size" holds).

Each other sentence agrees with the code:
- `pairs` needs `state.ends_3` (iterplan.py:1246).
- `pairs` writes pairs.tsv, slices.tsv, a stub and a prompt per slice, and registers the workers (1289-1364).
- With no pair it records `no-pairs`, writes an empty pairs.tsv and starts no worker (1265-1274).
- `ends_4` is true for `no-pairs` without slices.tsv, so no review and no ledger is needed (state.py:812-816).
- `pairs --new` returns "not-built" with exit 2 (1237-1244).
- `worker --wave 4 --end-check --root` is valid.
- `apply links` runs the same `check_slices` judgment as `check links`. It also refuses unless each report's first line is `Status: complete`. It writes only plan files, and `--dry-run` exists and writes none.
- `prepare qa --target links --root` is valid, and links maps to worker wave 4.
- Gate sentence: `check_pair` refuses an adjustment that decides a gate, so a link adjustment never decides one. The claim that a ruling lifts a gate is a rulings-wide statement; I found nothing in the code that contradicts it.
## Counts
blocking=0 medium=0 note=1
