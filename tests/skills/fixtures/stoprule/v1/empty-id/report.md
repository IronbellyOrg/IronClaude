```stoprule-ledger
{"baseline_sha": null, "cap": 4, "changed": [], "history": [], "hunks": [], "k": "begin", "nonce": "4a155b0d67ae9a6d", "priors": {}, "ratchet": "off", "review": 1, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/empty-id/spec-r1.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "6aedf7f150f680e98c354a8fff45c6f9fa1be46c553942214e45d4277e625e9a"}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"k": "claim", "id": "", "claimed": "major", "quote": "Line 7: the Pedalbay kiosk rule number 7 applies", "span": "Line 7: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"claimed": "major", "id": "R1-1", "issues": [], "k": "form", "pass": 1, "prior": null}
{"claimed": "major", "id": "", "issues": ["id-missing-or-duplicate"], "k": "form", "pass": 1, "prior": null}
{"k": "chain", "sha256": "2ac77777f2669d5fbdcf094edad4f3321f9ba32cc08fc05ea6af8f91296be428"}
{"anchor": "off", "form_ok": true, "id": "R1-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": []}
{"anchor": "off", "form_ok": false, "id": "", "issues": ["id-missing-or-duplicate"], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "17874a106b5a31652e91344c6d941c2a1052a86f43ca99e4741b24888559a81c", "quote_lines": [7], "verified": []}
{"final_pass": 2, "k": "seal", "sha256": "934d1b4bce562e51efb1ec708cbd553ddc5230382f2e0c4ff81f43b17aa449c1"}
{"k": "chain", "sha256": "98df83fda625a5b8984f6c7423743a1879e165242aa6e0fdadbb9191d37e4c78"}
{"attempt": 1, "batch": "B1", "ids": ["R1-1"], "k": "grade-raw", "sha256": "03692fd885b3c2520e89e2227c7b494a1d105337094ed4bf6cc0be3485852f0b", "text": "{\"cid\": \"C1\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": true, "id": "R1-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "ca4d1e1a678f24ed53bf0660717ee8ba0da7b2971daff837dc557d25147a8665"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "confirmed", "trail": ["r1 open"]}
{"first": 1, "id": "", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "17874a106b5a31652e91344c6d941c2a1052a86f43ca99e4741b24888559a81c", "quote": "Line 7: the Pedalbay kiosk rule number 7 applies", "sites": [], "status": "minor-form", "trail": ["r1 minor-form"]}
{"brief": "FAIL", "counts": {"confirmed": 1, "late": 0, "minor": 1, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "na", "ratchet": "off", "reason": "confirmed", "value": "FAIL"}
{"k": "chain", "sha256": "6f098686f7a3d9b07ab6d22b545645c2901a1ca50aa540946b347c9ec8a4ee58"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 1 of 4.
Counts: confirmed=1 late-found=0 minor=1 unconfirmed=0 reason=confirmed

Confirmed blocking findings:
- R1-1 (confirmed)
  quote: Line 3: the Pedalbay kiosk rule number 3 applies
  outcome: An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.

Not blocking (listed, never looped on):
- : minor-form: Line 7: the Pedalbay kiosk rule number 7 applies

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 2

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

<!-- stoprule v1 review=1/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=1 late=0 minor=1 unconfirmed=0 reason=confirmed pre_audit=na brief=FAIL grader_model=unknown ratchet=off ledger=a8a1cafbb1b3 -->
verdict: FAIL
