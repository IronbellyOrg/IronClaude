argv: uv run python /tmp/p04-norm/t2_timing.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=13 of=13 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t2-timing-20261227T123907Z-2eecd525.log sha256=2eecd525790bc1d627853a5e3979bab70abd6b676edf7e903d5e2707913c764a bytes=657 lines=13 redactions=0
@@ raw 1-13 sha256=2eecd525790bc1d627853a5e3979bab70abd6b676edf7e903d5e2707913c764a
load before: 12.9 15.8 16.5
| input | start commit | changed |
|---|---|---|
| echo W | 1.85 s, exit 0 | 0.21 s, exit 0 |
| git log W | 3.56 s, exit 0 | 0.25 s, exit 0 |
| gh pr view W | 3.58 s, exit 0 | 0.26 s, exit 0 |
| git add "W" (60,000) | 9.33 s, exit 0 | 1.07 s, exit 0 |
| git add open quote | 8.63 s, exit 2 | 1.10 s, exit 2 |
| quoted add + 4 adds + forced | 30.51 s, exit 2 | 1.07 s, exit 2 |
| git -C W add + forced | 26.71 s, exit 2 | 3.06 s, exit 2 (not checked) |
| W git add + forced | 26.83 s, exit 2 | 3.06 s, exit 2 (not checked) |
| 1,000 'git add' + forced | 11.00 s, exit 2 | 3.02 s, exit 2 (not checked) |
load after: 18.3 16.8 16.7
