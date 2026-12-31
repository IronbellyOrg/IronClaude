```stoprule-ledger
{"baseline_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "cap": 4, "changed": [9], "history": [{"review": 1, "spec_bytes": 966, "verdict": "verdict: FAIL"}], "hunks": [{"base": "Line 9: the Pedalbay kiosk rule number 9 applies to every locker bay (v1 text).", "new": [9, 9], "old": [9, 9]}], "k": "begin", "nonce": "5910c05106136acd", "priors": {"R1-1": {"first": 1, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "trail": ["r1 open"]}}, "ratchet": "on", "review": 2, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 977, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/fail-history-fail-prior-link/spec-r2.md", "spec_sha": "520085aa352c03311b248a7548895e94c54185974f40d3c4d3c7c7f2b0bfa12f", "v": 1}
{"k": "chain", "sha256": "8c02802ca1f3904e8a7da5e1a185a57a95c4e9786ec6528c32ef2802e31b33b0"}
{"k": "claim", "id": "R2-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": "R1-1", "sites": []}
{"k": "checked", "lines": "9"}
{"k": "prior", "id": "R1-1", "status": "open", "resolved_by": null}
{"anchor": "prior", "form_ok": true, "id": "R2-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": []}
{"final_pass": 1, "k": "seal", "sha256": "b9427bcff9db08f19c1ced904229e01666055f9b38a3889dda480b17f8375d1b"}
{"k": "chain", "sha256": "8c18e36a3a2e509fc1682d0c2cef8e0e0a7f729426387a22fd8de418b6141df6"}
{"attempt": 1, "batch": "B1", "ids": ["R2-1"], "k": "grade-raw", "sha256": "03692fd885b3c2520e89e2227c7b494a1d105337094ed4bf6cc0be3485852f0b", "text": "{\"cid\": \"C1\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": true, "id": "R2-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "b9c49f40683ff53bf9d8f0eb370a7eaf846b486161010b0017219cc1f9c357fb"}
{"first": 1, "id": "R2-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "confirmed", "trail": ["r1 open", "r2 open"]}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "unresolved-prior", "trail": ["r1 open", "r2 open"]}
{"brief": "FAIL", "counts": {"confirmed": 1, "late": 0, "minor": 0, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "na", "ratchet": "on", "reason": "confirmed", "value": "FAIL"}
{"k": "chain", "sha256": "efde31c65af9f26c26630741530045fc35736eee900cb9e0c5ca5470f4ac43ff"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 2 of 4.
Counts: confirmed=1 late-found=0 minor=0 unconfirmed=0 reason=confirmed

Confirmed blocking findings:
- R2-1 (confirmed)
  quote: Line 3: the Pedalbay kiosk rule number 3 applies
  outcome: An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.
- prior R1-1: open (unresolved-prior)

Not blocking (listed, never looped on):
- none

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 0

## Reviser brief

Revise only the quoted text and the listed sites. Apply no id that is not in this brief; notes are not instructions.
Add no rule, mechanism or section no listed finding calls for; each added paragraph or table cites its finding id.
Report the byte size of the spec before and after the revision.

| display | ledger id |
|---|---|
| D1 | R2-1 |

### D1 (R2-1)
quote: Line 3: the Pedalbay kiosk rule number 3 applies
outcome: An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.

Reviser range: D1-D1

<!-- stoprule v1 review=2/4 spec=520085aa352c rubric=dbc4926c7421 confirmed=1 late=0 minor=0 unconfirmed=0 reason=confirmed pre_audit=na brief=FAIL grader_model=unknown ratchet=on ledger=2ce243158421 -->
verdict: FAIL
