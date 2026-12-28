## What this adds

The first batch of scored cases for the review experiment: `c01` to `c10`, five with a planted defect and five clean. Two of the planted defects are security or data-loss defects of different kinds. A second reader, a fresh model session started by the coordinator with only the packet as input, confirmed all ten; each ruling line records which model it was. After a final review, `c02` lost two criteria that the change cannot show, and the reader confirmed that one case again. No model under test saw any case.

`review_packet.py` gains a last `--out <file>` option, so each batch's reader gets a file of its own and the saved pilot packet stays as it is.

## Trimming and rejections

- Every removed criterion and constraint, with its reason: `.dev/tasks/done/TASK-WF-part07Batch-20261228-065114/artifacts/t1-trim.md`.
- Two candidates were rejected for the clean slot `c04`, one at a time, before the reader saw any case: one kept a criterion that needs the output of a command the reader does not get, and one had no criterion left. Both are in `draw/rejections.jsonl`.

## Checks

- `check_cases.py cases`: 13 cases passed.
- `uv run pytest .dev/eval-workspaces/exp-find-then-disprove -q`: 1423 passed.
- `make lint` and `ruff check` on the experiment folder: passed.
- `make verify-sync`: fails on this checkout only, on ignored local copies; this change touches nothing under `src/` or `plugins/`.
- The full `make test` is left to the hosted checks.

## Size

Counted: 1048 lines added and 8 deleted (1056 in total). The task records under `.dev/tasks` are not counted.

## Known notes

- The saved `change.diff` files and `ftd/numbered_diff.py` keep the `index` lines that name stored files. The reader's packet drops them. Removing them from model inputs is left to the later part that builds those inputs, and happens before any input reaches a model.
- The five clean cases are confirmed by one reader from the saved text alone; no tests were run on them by the reader.

Refs IronbellyOrg/IronClaude#1671 (part 07)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
