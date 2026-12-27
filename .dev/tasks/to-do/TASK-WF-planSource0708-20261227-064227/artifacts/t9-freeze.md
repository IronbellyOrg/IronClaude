# Task 9: projection, stage packets and freeze (2026-12-27)

## Projection (written into the section `## Projection` of PLAN.md before the freeze)

- Measured: answering calls 16 to 128 seconds (mean 58); reader-1 49 to 111 seconds; reader-2 123 to 235 seconds; 12 items for 23 findings (0.52).
- Stage 1 (15 packages, 161 findings): 15 answering calls, 6 to 18 reader calls, 0 to 10 check calls, 20 to 35 minutes.
- Stage 2 (15 packages, 169 findings): 15 answering calls, 6 to 18 reader calls, 0 to 10 check calls, 20 to 35 minutes.
- Both stages: about 42 to 86 calls, at most about 100 (not above the 300 the size test uses), about 40 to 70 minutes of helper time.

## Freeze

- `answer_packets 1` and `answer_packets 2`: 30 stage packets (33 answering packets with the 3 trial ones).
- `freeze.json`: 57 frozen files; export list sha256 starts b99e28d9aed35368; freeze commit a4953a948db31cd28b5d04982f83eb11e5483f94, tree without `.dev/` 4852d405b324f4d477ac6f1264bda20d0540b11c.
- Helpers (name, requested model, effort, served model): decide-seat-claude-sonnet-5-6, claude-gw-tier1b, high, claude-sonnet-5-6; decide-seat-gpt-6-1-sol, claude-gw-gpt-6.1-sol, high, gpt-6.1-sol; decide-seat-qwen4-max, claude-gw-qwen4-max, high, qwen4-max.
- `steps.py verify` after the freeze and after the test run: "the freeze holds", exit 0.
- A temporary copy of the folder with one byte added to PLAN.md: "frozen file differs or is missing: PLAN.md", exit 1.
- Neither `local/rows/usage-1.json` nor `local/rows/usage-2.json` exists.

## One void more than the trial needed

The first freeze of this task ran while the projection still said "not measured yet" (the edit of PLAN.md had been refused and the command after it ran anyway). `steps.py void` (`local/void-3/`) set it aside with the trial's rows, replies, drafts and packets; no scored call existed. The projection was then written and the freeze made again. The files the Task 8 record names under `local/` are now under `local/void-3/`.

## Size

Counted total: 2,103 of 2,200.

## Evidence checks on the staged files

- `superclaude evidence check --range origin/integration...HEAD`: exit 0.
- `superclaude evidence check --staged`: exit 0, after the change below.

One file is kept out: `./artifacts/t8-green.md` is refused (`EVIDENCE-H1`, not exactly one final line feed), because a helper script of the worker appended one empty line after the capture. A refused summary is not repaired, so it stays untouched on disk and unstaged. A fresh run is captured in `./artifacts/t8-green-2.md` (383 passed). Asked in message msg_685c35fec7d0; the reply was the automatic one, and the worker chose this.
