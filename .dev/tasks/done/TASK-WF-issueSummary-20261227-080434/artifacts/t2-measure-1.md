argv: uv run --no-sync python tests/commands/test_auggie_review_secret_scan.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=7 of=7 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-080434/t2-measure-1-20261227T083646Z-e1a05a72.log sha256=e1a05a72735419dbb48af48581449d16a69e82d3ce0729bd9e30f554eb8abe12 bytes=440 lines=7 redactions=0
@@ raw 1-7 sha256=e1a05a72735419dbb48af48581449d16a69e82d3ce0729bd9e30f554eb8abe12
library 1.7.5
{'label': 'two-on-one-line', 'expected': 2, 'hits': 2, 'missed': 0, 'mistaken': 0}
{'label': 'multiline-key', 'expected': 1, 'hits': 1, 'missed': 0, 'mistaken': 0}
{'label': 'after-non-ascii', 'expected': 1, 'hits': 1, 'missed': 0, 'mistaken': 0}
{'label': 'crlf', 'expected': 1, 'hits': 1, 'missed': 0, 'mistaken': 0}
{'label': 'harmless', 'expected': 0, 'hits': 0, 'missed': 0, 'mistaken': 0}
elapsed 1.17 s, 5 cases passed
