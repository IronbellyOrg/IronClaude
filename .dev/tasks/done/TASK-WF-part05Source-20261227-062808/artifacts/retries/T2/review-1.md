a9326f79617f098d8a54a2f03b159eb0f01cee60 tree=c938d64c7253c3998676d4329dd39f71bee62baa

T2.AC1 met: `X/sides.py:409`, `X/sides.py:690`, `X/tests/test_repair.py:30`
T2.AC2 met: `X/sides.py:695`, `X/tests/test_repair.py:32` (no repair step exists yet), `X/tests/test_sides.py:685`
T2.AC3 met: `X/sides.py:697`, `X/tests/test_repair.py:74`
T2.AC4 met: `X/sides.py:688`, `X/prompts/review.md:1`, `X/tests/test_repair.py:39`
T2.AC5 met: `X/tests/test_sides.py:45` (reads `sides.seats`; the reviewer and judge ids are on line 47)
T2.AC6 met: `X/sides.py:455`, `X/tests/test_repair.py:46`
T2.AC7 met: `X/tests/test_repair.py:51`, `X/tests/test_repair.py:68`, `P/artifacts/t2-red.md:112`
T2.AC8 met: `P/artifacts/t2-red.md:3`, `P/artifacts/t2-green.md:8`

F1.1 sev=blocking trigger=B2 ac=scope at=`P/artifacts/test-edits.md:7` anchor=`X/tests/test_sides.py:151` chk=n,y,n,n family=test-edits-record fix=Replace the new form with the real line, `["adviser.md", "brief.md", "executor.md", "helper.md", "review.md", *PASSAGES]` first=A1 origin=new: the record says the assertion became `[..., "helper.md", *PASSAGES[:0], *sorted([*PASSAGES, `, but the live line holds no such text.
F1.2 sev=blocking trigger=B4 ac=scope at=`P/artifacts/test-edits.md:27` anchor="write to `./artifacts/test-edits.md` every old assertion that failed, its old and new form" chk=n,n,n,y family=test-edits-record fix=Give the line number, the old list and the new list for the saved-files assertion (`X/tests/test_sides.py:876`) first=A1 origin=new: the entry says only "`review-3.md` added", with neither form.
