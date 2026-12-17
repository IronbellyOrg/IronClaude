# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md
Status: complete
## Findings
- R1 | Note | "A cycle among the dependency lines is `E-ITER-CYCLE`." | refs/themes.md:8 | scripts/lib/themes.py:34-39,177 and data/error-codes.json:143-148 | Only edges of kind hard, partial, completion or planned-order are followed; a loop made with conditional or after-state edges is not E-ITER-CYCLE.
## Checked
Read all 8 lines of refs/themes.md and compared each claim with the code and data:
- Line 3: the worker loop section exists in refs/cards.md (line 11, wave number 2/3/4/9 table). The dependency line form is in templates/prompts/prompt-merge.md (the Dependencies section). Both true.
- Line 5: `_prepare_merge` (iterplan.py:1115-1187) returns failed exit 1 until `state.ends_2` (state.py:792) holds; it writes plan/buckets.md and prompts/merge-01.md and registers one worker (`workers.register_worker`). `--root` is a `prepare merge` argument (`_prepare_args`, iterplan.py:909). `worker --wave 3 --end-check --root` match `_worker_args` (iterplan.py:819-830).
- Line 6: `_check_buckets` (iterplan.py:1190-1216) runs `themes.check_file`, flips only through `cards.flip_when_quiet` (cards.py:425), so it needs a pass and the quiet time. A failure gives `problems` (count) and `first`, and `errors=problems` is the receipt list. The check covers themes, features and dependency lines (themes.py:205-305).
- Line 8: `--rebuild` is added to every verb that has `writes`, and `prepare merge` registers `writes=("plan/buckets.md",)` (iterplan.py:253-258, 1219). `check_overwrite` (state.py:650) refuses without it. E-ITER-THEME-TOO-LARGE is raised at themes.py:224-227 against `link_slice_size` (thresholds.json:5). The `ruling add --kind feature` form exists (iterplan.py:447, 527); `feature` is approver-only (vocabulary.json:27-38) and rulings.py:144-151 validates it. Rulings of kind feature are read in mapcheck.py:585.
Code files read: scripts/iterplan.py (ranges above), scripts/lib/themes.py (all), scripts/lib/state.py (ends_2, ends_3, check_overwrite), scripts/lib/cards.py (flip_when_quiet), scripts/lib/workers.py (reset_wave), scripts/lib/rulings.py (feature branch), data/thresholds.json, data/error-codes.json, data/vocabulary.json (ruling kinds), templates/buckets.md, templates/prompts/prompt-merge.md, refs/cards.md. Every other sentence agrees with the code.
## Counts
blocking=0 medium=0 note=1
