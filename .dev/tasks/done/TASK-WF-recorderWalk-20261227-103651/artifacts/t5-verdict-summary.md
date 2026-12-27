argv: uv run --no-project python /tmp/verdict-sum.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=12 of=12 truncated=no
raw: .dev/evidence/TASK-WF-recorderWalk-20261227-103651/t5-verdict-summary-20261227T130354Z-3f423e94.log sha256=3f423e94e76ff90e4cedd9f9ac53fd079250ea9a01bb87bc10cfb77a17b97e25 bytes=884 lines=12 redactions=0
@@ raw 1-12 sha256=3f423e94e76ff90e4cedd9f9ac53fd079250ea9a01bb87bc10cfb77a17b97e25
sessions 12 {'fail': 12}
model rows 59 where F != R: 0 where R > T: 0
New input rows over 3%: 23 sessions: 8 largest shortfall tokens: 4114
Cached read rows over 3%: 2 sessions: 2 largest shortfall tokens: 3127583
Cache write rows over 3%: 0 sessions: 0 largest shortfall tokens: 0
Output rows over 3%: 11 sessions: 10 largest shortfall tokens: 213491
sessions with any row over 3%: 12
whole-session New input shortfall percent min/max: 0.00 3.74 sessions over 3: 3
whole-session Cached read shortfall percent min/max: 0.00 2.68 sessions over 3: 0
whole-session Cache write shortfall percent min/max: 0.05 1.34 sessions over 3: 0
whole-session Output shortfall percent min/max: 0.14 14.67 sessions over 3: 10
over-3% rows by model: {'claude-fable-5-2': 15, 'claude-gw-tier1a[1m]': 2, 'claude-gw-tier1b': 7, 'claude-gw-tier1b[1m]': 5, 'claude-gw-tier2[1m]': 3, 'claude-sonnet-5-6': 4}
