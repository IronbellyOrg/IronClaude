# Size sample and estimate, part 02

## Sample (coordinator run, msg_64668d8ade1b)

- Command: `collect.py` for pull requests 1898, 1900, 1901, 1902, 1904, 1905, 1906, 1908, 1909, 1910.
- Output: `found 10 pull requests, saved 10`, exit 0, 26 seconds, finished 2026-12-27T11:06:21Z.
- Saved: 762,097 bytes (10 files). Requests: not measured.
- Replay with `--sample`: 25 head commits (2.5 per pull request); 13 eligible, 10 dropped, 2 left out (1 not green, 1 not replied before the next push); 0 qualifying. No verdict.

## Estimate for eight weeks (2026-10-30 to 2026-12-25)

- Pull requests: about 705 (local count of changes landed on `integration` in the window; an approximation of GitHub's merged search).
- Time: about 31 minutes at 2.6 seconds each. Size: about 54 MB, all under `raw/`, not in git.
- Split into four date ranges: the search returns at most 1,000, the collector does not resume, and GitHub's hourly limit is not measured.
