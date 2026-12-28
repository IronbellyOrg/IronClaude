argv: uv run python /tmp/p04-norm/t2_timing.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=13 of=13 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t2-timing-2-20261227T124907Z-c195f285.log sha256=c195f2853a3d28dec4641145b6b4636b78d46b093641b957d7dbdff23ee6c0df bytes=649 lines=13 redactions=0
@@ raw 1-13 sha256=c195f2853a3d28dec4641145b6b4636b78d46b093641b957d7dbdff23ee6c0df
load before: 12.4 15.1 16.0
| input | start commit | changed |
|---|---|---|
| echo W | 1.85 s, exit 0 | 0.21 s, exit 0 |
| git log W | 3.64 s, exit 0 | 0.25 s, exit 0 |
| gh pr view W | 3.67 s, exit 0 | 0.23 s, exit 0 |
| git add "W" | 10.32 s, exit 0 | 1.17 s, exit 0 |
| git add open quote | 9.96 s, exit 2 | 1.18 s, exit 2 |
| quoted add + 4 adds + forced | 31.92 s, exit 2 | 1.06 s, exit 2 |
| git -C W add + forced | 27.09 s, exit 2 | 3.06 s, exit 2 (not checked) |
| W git add + forced | 27.09 s, exit 2 | 3.06 s, exit 2 (not checked) |
| 1,000 'git add' + forced | 10.66 s, exit 2 | 3.02 s, exit 2 (not checked) |
load after: 16.2 16.0 16.2
