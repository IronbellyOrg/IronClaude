# Acceptance run of issue 1763, part 01 (2026-12-25, 23:09 UTC)

Run from the checkout root, with a new empty temporary folder as HOME and a new output folder under `/tmp/eval-runs/`:

```bash
HOME=/tmp/sc-1763-home.NkXP1e UV_CACHE_DIR=/home/coder/.cache/uv PYTHONDONTWRITEBYTECODE=1 \
  uv run superclaude eval run --suite eval_smoke --json \
  --output-dir /tmp/eval-runs/sc-1763-p01-smoke.FYlMEW \
  > t5-acceptance-stdout.json 2> t5-acceptance-stderr.txt
```

- Exit code: 0.
- `UV_CACHE_DIR` was set, to the value `uv cache dir` prints under the normal HOME (`/home/coder/.cache/uv`). It was set from the start; whether `uv` starts without it under the empty HOME was not tried.
- `PYTHONDONTWRITEBYTECODE=1` was also set, so the run leaves no cache files in the checkout.
- Standard output: `t5-acceptance-stdout.json` (3 rows ES1, ES2, ES3, each SKIPPED with the reason `not run: no executor is connected to eval run; this result is not authoritative`; totals: 0 passed, 3 skipped).
- Standard error: `t5-acceptance-stderr.txt` (the warning, one line).
- Copies of the files the run wrote: `t5-acceptance-summary.json`, `t5-acceptance-summary.md`.
- The run folder was `/tmp/eval-runs/sc-1763-p01-smoke.FYlMEW/.dev/eval-runs/2026-12-25/230959Z-1a6adc48`; its `homes` folder was empty.
- The temporary HOME and the output folder were removed after the copies were taken.

## Baseline exception (coordinator decision 2 of the plan approval)

No failure is accepted under the baseline exception: `final-checks.log` shows 1385 passed, 4 skipped, 0 failed for `uv run pytest tests/cli/eval -q`, and `make lint`, the format check and the ruff check on the four changed Python files all pass. The baseline run (`t0-baseline.log`) had no failure either.
