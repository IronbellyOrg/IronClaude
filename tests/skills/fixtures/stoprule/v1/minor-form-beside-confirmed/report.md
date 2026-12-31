```stoprule-ledger
{"baseline_sha": null, "cap": 4, "changed": [], "history": [], "hunks": [], "k": "begin", "nonce": "e314262c9030de14", "priors": {}, "ratchet": "off", "review": 1, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/minor-form-beside-confirmed/spec-r1.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "00471920259afdf046c578bd54d6d114c72d2f13610bd8ef703650e01445a4ca"}
{"k": "claim", "id": "R1-1", "claimed": "major", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "span": "Line 3: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"k": "claim", "id": "R1-2", "claimed": "major", "quote": "Line 7: the Pedalbay kiosk rule number seven", "span": "Line 7: the Pedalbay", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "evidence": [], "prior": null, "sites": []}
{"claimed": "major", "id": "R1-1", "issues": [], "k": "form", "pass": 1, "prior": null}
{"claimed": "major", "id": "R1-2", "issues": ["quote-not-found"], "k": "form", "pass": 1, "prior": null}
{"k": "chain", "sha256": "e3b6fa8394b14821ad29ef1aa8252cf1cbd0a84f9954e336c05af9df381b1d12"}
{"anchor": "off", "form_ok": true, "id": "R1-1", "issues": [], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote_lines": [3], "verified": []}
{"anchor": "off", "form_ok": false, "id": "R1-2", "issues": ["quote-not-found"], "k": "mark", "late": false, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "qh": "26de3c8cda33c894f58446d775df289e98cd8e123731f2084d2139fd524691f2", "quote_lines": [], "verified": []}
{"final_pass": 2, "k": "seal", "sha256": "4d8cae97c1c1b279308b8bbfa485d1ea69fa954da6ded5ac9eb8234a34ede926"}
{"k": "chain", "sha256": "cc15280eb5315981ed339c4df4fd4733be3bc0cdf9da1fe3c01bc58fe04cab39"}
{"attempt": 1, "batch": "B1", "ids": ["R1-1"], "k": "grade-raw", "sha256": "d2fabb0923ba2a0e57d5e54159ae35f05514875b5fae4dc838d25d95a658ab51", "text": "{\"cid\": \"C1\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C2\", \"blocking\": true, \"q2\": \"na\", \"why\": \"graded by hand\"}\n{\"cid\": \"C3\", \"blocking\": false, \"q2\": \"na\", \"why\": \"graded by hand\"}\n"}
{"batch": "B1", "blocking": true, "id": "R1-1", "k": "grade", "late": false, "q2": "na", "why": "graded by hand"}
{"k": "chain", "sha256": "4658da03f4e7799d60f4e7942f66a251c7495ad7c68226e21ff1cddff76774e3"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "confirmed", "trail": ["r1 open"]}
{"first": 1, "id": "R1-2", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "26de3c8cda33c894f58446d775df289e98cd8e123731f2084d2139fd524691f2", "quote": "Line 7: the Pedalbay kiosk rule number seven", "sites": [], "status": "minor-form", "trail": ["r1 minor-form"]}
{"brief": "FAIL", "counts": {"confirmed": 1, "late": 0, "minor": 1, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "na", "ratchet": "off", "reason": "confirmed", "value": "FAIL"}
{"k": "chain", "sha256": "d46947937616653a5e6c440686abdc3440b01de278097361f9a52d815c3afbcd"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 1 of 4.
Counts: confirmed=1 late-found=0 minor=1 unconfirmed=0 reason=confirmed

Confirmed blocking findings:
- R1-1 (confirmed)
  quote: Line 3: the Pedalbay kiosk rule number 3 applies
  outcome: An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.

Not blocking (listed, never looped on):
- R1-2: minor-form: Line 7: the Pedalbay kiosk rule number seven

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

<!-- stoprule v1 review=1/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=1 late=0 minor=1 unconfirmed=0 reason=confirmed pre_audit=na brief=FAIL grader_model=unknown ratchet=off ledger=b927a1efeca0 -->
verdict: FAIL
