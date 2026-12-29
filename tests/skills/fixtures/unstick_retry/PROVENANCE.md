# Retry countdown captures (issue 1264)

What the unstick sender reads of a retry wait in the client's normal screen mode. Captured on 2026-12-29 by the coordinator with `tests/skills/api_retry_hang_harness.py --retry-probe` against its local scripted gateway (dummy credential, no model called), Claude Code 2.1.358.

Commands, from the repository root (`<claude>` is the real client program, not a launcher script):

- first run: `uv run python tests/skills/api_retry_hang_harness.py --retry-probe --out tests/skills/fixtures/unstick_retry --claude <claude>` (cases `error` and `rate_limit`, which orders a 300 s wait);
- second run: the same with `--retry-cases rate_limit-45,rate_limit-90`.

| Case | What the client showed |
|---|---|
| `error` (HTTP 500) | `✻ API error · retrying in 1s · attempt 1/10` |
| `rate_limit-45` (429, `retry-after: 45`) | `retrying in 55s`, then 10.5 s later `retrying in 44s`: the number counts down |
| `rate_limit-90`, `rate_limit` (429, 90 s and 300 s) | no countdown: `API Error: Request rejected (429)` and the turn ended after one request |

Left-over line: once the countdown has ended and the next request is unanswered (`*-after-countdown.json`, read 60 s later), the line reads `✻ API error · retrying… · attempt 1/10`. It holds no `retrying in` and no countdown seconds, so it differs from a live line.

`*.jsonl` are the throwaway session logs (home folder replaced by `~`); each request attempt has its own `api-request` record.
