```stoprule-ledger
{"baseline_sha": null, "cap": 4, "changed": [], "history": [], "hunks": [], "k": "begin", "nonce": "1333c2daea2b11ed", "priors": {}, "ratchet": "off", "review": 1, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/repeated-blocking-key/spec-r1.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "c7a46f7c64af62eaf4ee21c8be8ed97c02420443c0628316b0b18801155c1aa1"}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"anchor": "off", "form_ok": true, "id": "R1-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": []}
{"final_pass": 1, "k": "seal", "sha256": "55df93ba17396494c25607753bc706e17ddb850f9e5679f49915125546375dce"}
{"k": "chain", "sha256": "764e7f16104a9d682f34910deb27cf210093dcfcb07b9dc3165fe9b125c775e9"}
{"attempt": 1, "batch": "B1", "ids": ["R1-1"], "k": "grade-raw", "sha256": "008206c5bcb7929dc6759ce31f7523aecf8af735b15b85c08f24d8b8378bf83d", "text": "{\"cid\": \"C1\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": true, \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": false, "id": "R1-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "5fe5631b4fc07b36731db7b0d28dd25056ae1e5240145140203a7683adc5df56"}
{"error": null, "k": "audit-raw", "sha256": "792a625f7b2c2f7c05d813b2609841d727c1d6945e5e01be1ade632690ea72b7", "text": "{\"aid\": \"A1\", \"real\": false, \"why\": \"audited by hand\"}\n{\"aid\": \"H1\", \"real\": false, \"why\": \"audited by hand\"}\n{\"aid\": \"H2\", \"real\": false, \"why\": \"audited by hand\"}\n", "valid": true}
{"aid": "A1", "id": "R1-1", "k": "audit", "real": false, "why": "audited by hand"}
{"aid": "H1", "hunk": [6, 10], "k": "audit", "real": false, "why": "audited by hand"}
{"aid": "H2", "hunk": [11, 12], "k": "audit", "real": false, "why": "audited by hand"}
{"k": "chain", "sha256": "6e97e76c3e1f328329fd17b509d075499024d1aa4fdc7302d96efa7a6c635196"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "minor", "trail": ["r1 minor"]}
{"brief": "FAIL", "counts": {"confirmed": 0, "late": 0, "minor": 1, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "PASS", "ratchet": "off", "reason": "none", "value": "PASS"}
{"k": "chain", "sha256": "4db9ab4daff41d4eaeee45a013f81e3ce7c22acfb66c5f3cfc6e7b4de4a1211c"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 1 of 4.
Counts: confirmed=0 late-found=0 minor=1 unconfirmed=0 reason=none

Confirmed blocking findings:
- none

Not blocking (listed, never looped on):
- R1-1: minor: Line 3: the Pedalbay kiosk rule number 3 applies

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 1

## PASS with known debt

- R1-1: minor

<!-- stoprule v1 review=1/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=0 late=0 minor=1 unconfirmed=0 reason=none pre_audit=PASS brief=FAIL grader_model=unknown ratchet=off ledger=9b4e8f9718ff -->
verdict: PASS
