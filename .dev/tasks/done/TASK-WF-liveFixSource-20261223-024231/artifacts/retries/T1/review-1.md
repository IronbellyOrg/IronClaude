67b2aa2925fad05ce99037dbbffac0dc785b1181 tree=d9111737828fa00ad992b80273b1c5217f8f1b49
T1.AC1 met tests/sweep/fixtures/SOURCES.md:27-29 (one false doc claim, F1.1; the fixtures themselves match the captures)
T1.AC2 met tests/sweep/test_probes_allowlist.py:1152 (read, not run by the reviewer; the parent ran it: .dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md)
T1.AC3 met tests/sweep/test_probes_allowlist.py:1163-1178
T1.AC4 met tests/sweep (ruff check and ruff format --check pass)
F1.1 sev=blocking trigger=B2 ac=T1.AC1 at=tests/sweep/fixtures/SOURCES.md:27 anchor=.dev/issues/1599/live/worker-show-1099-full.json:1-5 chk=amiss:n,false:y,harm:n,constraint:n family=sources-md-claim fix=Replace "the file is re-indented by `jq`" with a statement that only `result.terminal.preview` differs from the capture first=A1 origin=new: false-claim: the SOURCES.md row says the full show fixture "is re-indented by `jq`", but the capture was already indented identically (lines 1-5 of the capture) and the fixture differs from it only in the `preview` value, so the claim is false.
F1.1 resolved
