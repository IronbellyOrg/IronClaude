```stoprule-ledger
{"baseline_sha": null, "cap": 4, "changed": [], "history": [], "hunks": [], "k": "begin", "nonce": "d95a9c6974777651", "priors": {}, "ratchet": "off", "review": 1, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/repeated-id/spec-r1.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "6a1340c706b7634ea7f5e7e8626efb49aa0e42fcaa9e28cea0c3bfcdba7154d0"}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 7: the Pedalbay kiosk rule number 7 applies", "span": "Line 7: the Pedalbay", "outcome": "A reader may find the wording of this rule slightly hard to follow.", "evidence": [], "prior": null, "sites": []}
{"claimed": "major", "id": "R1-1", "issues": [], "k": "form", "pass": 1, "prior": null}
{"claimed": "major", "id": "R1-1", "issues": ["id-missing-or-duplicate"], "k": "form", "pass": 1, "prior": null}
{"k": "chain", "sha256": "3f854a5825c9e02ff63781f46cd4b9843c38b1625d55404cd88fd1773c0113c9"}
{"anchor": "off", "form_ok": true, "id": "R1-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": []}
{"anchor": "off", "form_ok": false, "id": "R1-1", "issues": ["id-missing-or-duplicate"], "k": "mark", "late": false, "oh": "0c995004537e88e334312fa014b1c97d531043c59dd0b624f7b26d846a5b6e58", "qh": "17874a106b5a31652e91344c6d941c2a1052a86f43ca99e4741b24888559a81c", "quote_lines": [7], "verified": []}
{"final_pass": 2, "k": "seal", "sha256": "55873c7ae49c143773ec993fea1393f2e05028d9c01c5ef0182b5cbec8b5a283"}
{"k": "chain", "sha256": "9e8a2ef3b0777ad259fccb4dfc481d436f19737ea717c93daec93c85122447e3"}
{"attempt": 1, "batch": "B1", "ids": ["R1-1"], "k": "grade-raw", "sha256": "d2fabb0923ba2a0e57d5e54159ae35f05514875b5fae4dc838d25d95a658ab51", "text": "{\"cid\": \"C1\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": true, "id": "R1-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "b291e63737506d81b8d0600154fa9ec6e50790426158892446b15294da71d3db"}
{"error": null, "k": "audit-raw", "sha256": "a1c4e6c1aed8ff1eb7d5578489fd5f6b53487b906eb89efa049e16fdb92c4e8e", "text": "{\"aid\": \"A1\", \"real\": false, \"why\": \"audited by hand\"}\n{\"aid\": \"H1\", \"real\": false, \"why\": \"audited by hand\"}\n", "valid": true}
{"aid": "A1", "id": "R1-1", "k": "audit", "real": false, "why": "audited by hand"}
{"aid": "H1", "hunk": [11, 12], "k": "audit", "real": false, "why": "audited by hand"}
{"k": "chain", "sha256": "1e063016df974fe67502ea61ad9467aa8840c45edb8b64f8dfae31f958ec4f1a"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "minor-form", "trail": ["r1 minor-form"]}
{"first": 1, "id": "R1-1", "k": "final", "oh": "0c995004537e88e334312fa014b1c97d531043c59dd0b624f7b26d846a5b6e58", "outcome": "A reader may find the wording of this rule slightly hard to follow.", "qh": "17874a106b5a31652e91344c6d941c2a1052a86f43ca99e4741b24888559a81c", "quote": "Line 7: the Pedalbay kiosk rule number 7 applies", "sites": [], "status": "minor-form", "trail": ["r1 minor-form"]}
{"brief": "FAIL", "counts": {"confirmed": 0, "late": 0, "minor": 1, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "PASS", "ratchet": "off", "reason": "none", "value": "PASS"}
{"k": "chain", "sha256": "e4a251f0a2073e2a11146cc6dc3b31fb90baedac463591abd46126ee86951c75"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 1 of 4.
Counts: confirmed=0 late-found=0 minor=1 unconfirmed=0 reason=none

Confirmed blocking findings:
- none

Not blocking (listed, never looped on):
- R1-1: minor-form: Line 7: the Pedalbay kiosk rule number 7 applies

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 2

## PASS with known debt

- R1-1: minor-form

<!-- stoprule v1 review=1/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=0 late=0 minor=1 unconfirmed=0 reason=none pre_audit=PASS brief=FAIL grader_model=unknown ratchet=off ledger=4a80eecf94d2 -->
verdict: PASS
