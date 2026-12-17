# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md
Status: complete
## Findings
none
## Checked
Read refs/links.md in full (11 lines) and compared each sentence with:
- scripts/iterplan.py: `_pairs` (lines 1235-1375), `_no_pairs`, `_check_links` (1385-1429), `_apply_links` (1441-1485), registrations (1488-1490, all wave 4), `_prepare_qa` / `_qa_round` / `_check_qa` (1854-2097), `_worker_args` (`--wave`, `--end-check`, `--root` exist).
- scripts/lib/links.py: slice size comes from `link_slice_size` (24) in data/thresholds.json; slices are whole themes of at most that size; one worker per slice; stub and prompt per slice; `check_pair` rejects any adjustment or recommended answer that decides a gate (`GATE_DECIDES`); `apply_links` writes the five plan files.
- scripts/lib/state.py: `ends_4` (no-pairs means no slice, no review, no ledger), `quiet_status` (labels `changing` and `deadline`), `ends_3`.
- scripts/lib/cards.py `flip_when_quiet` (labels `changing`, `deadline`, `reset`); the driver prints `waiting` and `why` and exits 1 (iterplan.py 1410-1422); `reset` is shown as "a worker flipped the status itself".
- scripts/lib/qa.py line 26: `TARGET_WAVE = {"links": 4, "plan": 9}`, so "worker wave number 4" for the links review is right.
- refs/cards.md has the section "The worker loop" and uses wave number 4 for the links slices; refs/review.md exists and uses the same worker wave number for the `links` target.
- data/vocabulary.json and scripts/lib/selection.py: a `gate` ruling replaces a card's gate, which supports "a gate is only ever lifted by a ruling"; templates/prompts/prompt-links.md line 38 says the same.
- Every verb, flag and ref the file names exists: `pairs`, `check links`, `apply links`, `worker`, `prepare qa`, `--root`, `--wave`, `--end-check`, `--target links`.
I found no other sentence in the file that the code or data contradicts. The file has no other claims: it names no error codes, exit codes other than "exits 1", or file paths.
One point I did not report: a worker that wrote nothing leaves the fill markers in the stub, so `check_slices` fails first with "still a stub" (exit 1, no `waiting` line). The sentence about `why=deadline` is still true if that label appears, so I did not count it as a disagreement.
## Counts
blocking=0 medium=0 note=0
