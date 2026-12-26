# Commands for the live runs, study e (the coordinator runs them)

These replace the commands for study d. Study e is **made, not locked**. Nothing else may use ports 31101 to 31103 while one of these runs. Every command from the same shell:

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1402
export PATH=/home/coder/.cache/eval-claude/bin:$PATH
R=/home/coder/.cache/handoff-eval/handoff-1402-20261224e
```

## Before the lock

1. Qwen route proof: done, 3 of 3 (`qwen-reader.md`).
2. Study folder made (cases, arms, this plan).
3. Page trial: done and passed on 2026-12-24 (8 of 8 readers opened all 6 page files; 375,588 input tokens). The command was:

```bash
uv run superclaude review handoff eval trial --root $R
```

It prints, per model, `passed` (every page file of its part opened), `last_page_read`, `pages_without_an_item`, seconds and tokens. The lock is refused while a reader of the screens has not passed.

4. First lock: done on 2026-12-24, root `e24a2847d64a7f673acad1f6a9cd7a69f73a79cb5a0bb9affe28e92ee0ac900a`. The command was:

```bash
uv run superclaude review handoff eval freeze --kind preliminary --root $R
```

## After the lock

A stage command prints the input tokens used on its first case and the projection, and stops by itself when the projection is over twice the table's figure or above 40 million. A command that was interrupted can be run again: a unit with a valid record is not repeated. A stage that stopped itself runs again only with `--word-millions` covering the figure it stopped at; what it already used counts (`study/spent.json`).

1. Stage 0, then the final lock:

```bash
uv run superclaude review handoff eval probe --root $R
uv run superclaude review handoff eval freeze --kind final --root $R
```

2. A screen, then A on the 2 best readers (arm ids are `A-<model, dots as dashes>`):

```bash
uv run superclaude review handoff eval run --stage A-screen --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval report --stage A-screen --root $R
uv run superclaude review handoff eval run --stage A --arm <A-arm 1> --arm <A-arm 2> --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval run --stage A --arm <A-arm 1> --arm <A-arm 2> --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval report --stage A --root $R
```

If the A-screen report shows a reader with fewer than 2 valid runs, run the A-screen `run`, `score` and `report` again before picking the two: a run without a valid record is asked again.

The second `run --stage A` prints `repeats`, `gap` and `reader`: it runs the second repeat only when the two averages are less than 0.10 apart, and otherwise runs nothing. After a second repeat, run it once more to see the reader the tie rule names.

3. B screen, then B on the 2 best writers:

```bash
uv run superclaude review handoff eval run --stage B-screen --summarizer <A winner> --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval report --stage B-screen --root $R
uv run superclaude review handoff eval run --stage B --summarizer <A winner> --arm <B-arm 1> --arm <B-arm 2> --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval report --stage B --root $R
```

4. C screen (reviewers only; every seat gets the A winner's summaries of the case):

```bash
uv run superclaude review handoff eval run --stage C-screen --summarizer <A winner> --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval report --stage C-screen --root $R
```

5. C and the full-size case, only on the coordinator's word (the command says which `--word-millions` it needs):

```bash
uv run superclaude review handoff eval run --stage C --summarizer <A winner> --assembler <B winner> --arm <id> --arm C1 --word-millions <n> --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval report --stage C --root $R
uv run superclaude review handoff eval run --stage F --summarizer <A winner> --assembler <B winner> --arm <id> --arm C1 --word-millions <n> --root $R
uv run superclaude review handoff eval score --root $R
uv run superclaude review handoff eval report --stage F --root $R
```

Stage P is run by hand after C (`stage-p-rules-draft.md`, the last section).
