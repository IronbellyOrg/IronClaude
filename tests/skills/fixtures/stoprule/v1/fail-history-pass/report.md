```stoprule-ledger
{"baseline_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "cap": 4, "changed": [], "history": [{"review": 1, "spec_bytes": 966, "verdict": "verdict: FAIL"}], "hunks": [], "k": "begin", "nonce": "79a09d6608e1d988", "priors": {"R1-1": {"first": 1, "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "trail": ["r1 open"]}}, "ratchet": "on", "review": 2, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 966, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/fail-history-pass/spec-r2.md", "spec_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "v": 1}
{"k": "chain", "sha256": "3ed2eaf06e89490a9fa3fe51edf247e4973b6064d36fb337244629a2537fc351"}
{"k": "prior", "id": "R1-1", "status": "resolved", "resolved_by": null}
{"final_pass": 1, "k": "seal", "sha256": "5256847ac52d0265689c06b892b56f488bedb7ecf33bbcabb45db3d99aedc392"}
{"k": "chain", "sha256": "c446e3c3a5ab7296f79bf33d62c539db9e25d788f491a88f648b94aed077d640"}
{"error": null, "k": "audit-raw", "sha256": "69ca6a8d115f3063c3ab94ad5f22285dd34386310deebcac62df1b04fca92391", "text": "{\"aid\": \"H1\", \"real\": false, \"why\": \"audited by hand\"}\n{\"aid\": \"H2\", \"real\": false, \"why\": \"audited by hand\"}\n", "valid": true}
{"aid": "H1", "hunk": [11, 12], "k": "audit", "real": false, "why": "audited by hand"}
{"aid": "H2", "hunk": [1, 5], "k": "audit", "real": false, "why": "audited by hand"}
{"k": "chain", "sha256": "8b408af19e0e81c6130c01147b0135e7e7de86337d37f7697886914109353b5a"}
{"first": 1, "id": "R1-1", "k": "final", "oh": "54f33bf8b95a936db78902aab8fa7585131af95c7926703eed4554fde5e96b4b", "outcome": "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider.", "qh": "2e83878d5b57c3f56088c5e800d02076c1bb9ab4fae81c3e08e4048a9557477c", "quote": "Line 3: the Pedalbay kiosk rule number 3 applies", "sites": [], "status": "resolved", "trail": ["r1 open", "r2 resolved"]}
{"brief": "PASS", "counts": {"confirmed": 0, "late": 0, "minor": 0, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "PASS", "ratchet": "on", "reason": "none", "value": "PASS"}
{"k": "chain", "sha256": "2694fdd2b9fed73c53779df63a4a352901d886f914bbedfe5f9bdab27efc24e6"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 2 of 4.
Counts: confirmed=0 late-found=0 minor=0 unconfirmed=0 reason=none

Confirmed blocking findings:
- none
- prior R1-1: resolved

Not blocking (listed, never looped on):
- none

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 0

## PASS with known debt

- no late-found or demoted items

<!-- stoprule v1 review=2/4 spec=b6257d810d63 rubric=dbc4926c7421 confirmed=0 late=0 minor=0 unconfirmed=0 reason=none pre_audit=PASS brief=PASS grader_model=unknown ratchet=on ledger=22069134decd -->
verdict: PASS
