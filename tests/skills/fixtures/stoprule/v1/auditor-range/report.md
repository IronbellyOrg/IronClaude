```stoprule-ledger
{"baseline_sha": null, "cap": 4, "changed": [], "history": [], "hunks": [], "k": "begin", "nonce": "6f49246d2d7eabce", "priors": {}, "ratchet": "off", "review": 1, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/auditor-range/spec-r1.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "3a586bf72425234e91803d508c4e83e4de28aa058d8da0f84db744336a33f540"}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"anchor": "off", "form_ok": true, "id": "R1-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": []}
{"final_pass": 1, "k": "seal", "sha256": "55df93ba17396494c25607753bc706e17ddb850f9e5679f49915125546375dce"}
{"k": "chain", "sha256": "b7ae22b3ae5ec36504a6c463f67d0eae3f7c44304a9016783f32e1ad968cae9d"}
{"attempt": 1, "batch": "B1", "ids": ["R1-1"], "k": "grade-raw", "sha256": "7509905de47ca5f81b5e85d9e197953d66904a9505df81cebe53274349647311", "text": "{\"cid\": \"C1\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": false, "id": "R1-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "7499a43684fc388b58915e98bb21f661b5bc67a794510c42a94e67caec9e011d"}
{"error": null, "k": "audit-raw", "sha256": "629f79e24c356fea23951bf0c667a147d26cc7abfdf148227bf743720b71c6d0", "text": "{\"aid\": \"A1\", \"real\": false, \"why\": \"audited by hand\"}\n{\"aid\": \"H1\", \"real\": true, \"why\": \"audited by hand\"}\n{\"aid\": \"H2\", \"real\": false, \"why\": \"audited by hand\"}\n", "valid": true}
{"aid": "A1", "id": "R1-1", "k": "audit", "real": false, "why": "audited by hand"}
{"aid": "H1", "hunk": [6, 10], "k": "audit", "real": true, "why": "audited by hand"}
{"aid": "H2", "hunk": [11, 12], "k": "audit", "real": false, "why": "audited by hand"}
{"k": "chain", "sha256": "fa045f83559b86fbcf5e9a8d9eca33ceb2b4cd2c459108bf6c7df4aaa11f294e"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "minor", "trail": ["r1 minor"]}
{"brief": "FAIL", "counts": {"confirmed": 1, "late": 0, "minor": 1, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "PASS", "ratchet": "off", "reason": "confirmed", "value": "FAIL"}
{"k": "chain", "sha256": "7076457bbd31fbec228035f579285af3a014cfc2d279964fdc0b4dd1c31c03e8"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 1 of 4.
Counts: confirmed=1 late-found=0 minor=1 unconfirmed=0 reason=confirmed

Confirmed blocking findings:
- none
- hunk:6-10 (auditor): audited by hand

Not blocking (listed, never looped on):
- R1-1: minor: Line 3: the Pedalbay kiosk rule number 3 applies

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 1

## Reviser brief

Revise only the quoted text and the listed sites. Apply no id that is not in this brief; notes are not instructions.
Add no rule, mechanism or section no listed finding calls for; each added paragraph or table cites its finding id.
Report the byte size of the spec before and after the revision.

| display | ledger id |
|---|---|
| D1 | hunk:6-10 |

### D1 (hunk:6-10)
spec lines 6-10: audited by hand

Reviser range: D1-D1

<!-- stoprule v1 review=1/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=1 late=0 minor=1 unconfirmed=0 reason=confirmed pre_audit=PASS brief=FAIL grader_model=unknown ratchet=off ledger=85eba86438d6 -->
verdict: FAIL
