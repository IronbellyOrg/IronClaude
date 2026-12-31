```stoprule-ledger
{"baseline_sha": null, "cap": 4, "changed": [], "history": [], "hunks": [], "k": "begin", "nonce": "2952030fe0cfc806", "priors": {}, "ratchet": "off", "review": 1, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/invalid-audit/spec-r1.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "baf3d3b7a0e023910cc387ff612f48b0e7e6325ca9c1d2f02dad61d427703e20"}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"anchor": "off", "form_ok": true, "id": "R1-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": []}
{"final_pass": 1, "k": "seal", "sha256": "55df93ba17396494c25607753bc706e17ddb850f9e5679f49915125546375dce"}
{"k": "chain", "sha256": "217d10645915c7a6e37d4d93bd088a48a52452647ceeb879ef216d18c1648c08"}
{"attempt": 1, "batch": "B1", "ids": ["R1-1"], "k": "grade-raw", "sha256": "7509905de47ca5f81b5e85d9e197953d66904a9505df81cebe53274349647311", "text": "{\"cid\": \"C1\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": false, "id": "R1-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "40fde1609cb689bcc8b209f034156eff381eb17b86a68d1b8be3b24827f9d265"}
{"error": "not a JSON line: Every item looks acceptable to me.", "k": "audit-raw", "sha256": "d8934d52b6ef931b97a67d2b004d4ed1a8e6ae58ba4979435047ce58c16df1fb", "text": "Every item looks acceptable to me.\n", "valid": false}
{"k": "chain", "sha256": "1b4e29e395ed0e5dd249c0fc40e35322f679998ff66e11428a98a38b0fa39a8d"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "minor", "trail": ["r1 minor"]}
{"brief": "FAIL", "counts": {"confirmed": 0, "late": 0, "minor": 1, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "PASS", "ratchet": "off", "reason": "incomplete", "value": "FAIL"}
{"k": "chain", "sha256": "3a5dbf5c0f305f0ed1cc3916c035137d5d9d438f958830dc83fd0b5ac0f751da"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 1 of 4.
Counts: confirmed=0 late-found=0 minor=1 unconfirmed=0 reason=incomplete

Confirmed blocking findings:
- none

Not blocking (listed, never looped on):
- R1-1: minor: Line 3: the Pedalbay kiosk rule number 3 applies

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 1

## Reviser brief

No confirmed blocking findings: make no spec edit

Reviser range: NONE

<!-- stoprule v1 review=1/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=0 late=0 minor=1 unconfirmed=0 reason=incomplete pre_audit=PASS brief=FAIL grader_model=unknown ratchet=off ledger=b34b6a858fad -->
verdict: FAIL
