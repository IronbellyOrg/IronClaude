```stoprule-ledger
{"baseline_sha": null, "cap": 4, "changed": [], "history": [], "hunks": [], "k": "begin", "nonce": "1c8224cad535b70b", "priors": {}, "ratchet": "off", "review": 1, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/confirmed-evidence/spec-r1.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "cfb03a65127ea8289b3607419dc11f48edf3b88c06f999d6625f3835c6d59d6f"}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [{"path": "spec.md", "line": 3, "text": "the Pedalbay kiosk rule number 3"}], "prior": null, "sites": []}
{"anchor": "off", "form_ok": true, "id": "R1-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": [true]}
{"final_pass": 1, "k": "seal", "sha256": "9b93a269493448c8d218fa693626e976490b92b1a7fcc3d2fe751899da786ef3"}
{"k": "chain", "sha256": "4999b7ad74856566e27743e45bdc924e47c355a765df19a8358537bd9d752f3c"}
{"attempt": 1, "batch": "B1", "ids": ["R1-1"], "k": "grade-raw", "sha256": "03692fd885b3c2520e89e2227c7b494a1d105337094ed4bf6cc0be3485852f0b", "text": "{\"cid\": \"C1\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": true, "id": "R1-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "fd81084ad62f593b0a5e2366f66ed9388ecd696ac32762c82fad299eb30145a9"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "confirmed", "trail": ["r1 open"]}
{"brief": "FAIL", "counts": {"confirmed": 1, "late": 0, "minor": 0, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "na", "ratchet": "off", "reason": "confirmed", "value": "FAIL"}
{"k": "chain", "sha256": "3a8c899af1955effc051a871bf23143f75d224a661679c30596ef0a3d074e3ef"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 1 of 4.
Counts: confirmed=1 late-found=0 minor=0 unconfirmed=0 reason=confirmed

Confirmed blocking findings:
- R1-1 (confirmed)
  quote: Line 3: the Pedalbay kiosk rule number 3 applies
  outcome: An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.

Not blocking (listed, never looped on):
- none

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 1

## Reviser brief

Revise only the quoted text and the listed sites. Apply no id that is not in this brief; notes are not instructions.
Add no rule, mechanism or section no listed finding calls for; each added paragraph or table cites its finding id.
Report the byte size of the spec before and after the revision.

| display | ledger id |
|---|---|
| D1 | R1-1 |

### D1 (R1-1)
quote: Line 3: the Pedalbay kiosk rule number 3 applies
outcome: An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.

Reviser range: D1-D1

<!-- stoprule v1 review=1/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=1 late=0 minor=0 unconfirmed=0 reason=confirmed pre_audit=na brief=FAIL grader_model=unknown ratchet=off ledger=4838098ab9cb -->
verdict: FAIL
