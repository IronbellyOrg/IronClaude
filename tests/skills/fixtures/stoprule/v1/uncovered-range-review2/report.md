```stoprule-ledger
{"baseline_sha": "b6257d810d632a42fd36b18d0067d80514dfe135ea6620e603f7cd3b95302aef", "cap": 4, "changed": [9], "history": [{"review": 1, "spec_bytes": 966, "verdict": "verdict: PASS"}], "hunks": [{"base": "Line 9: the Pedalbay kiosk rule number 9 applies to every locker bay (v1 text).", "new": [9, 9], "old": [9, 9]}], "k": "begin", "nonce": "f392a94f48d02305", "priors": {}, "ratchet": "on", "review": 2, "rubric1": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "rubric_sha": "dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61", "spec_bytes": 977, "spec_lines": 12, "spec_path": "/tmp/stoprule-v1-ufe1l_li/uncovered-range-review2/spec-r2.md", "spec_sha": "520085aa352c03311b248a7548895e94c54185974f40d3c4d3c7c7f2b0bfa12f", "v": 1}
{"k": "chain", "sha256": "ede252ae63402dd09f682e8ca814615b0e96115cc4254e8101b0b0949fc1503c"}
{"hunk": [9, 9], "issues": ["uncovered-hunk"], "k": "form", "pass": 1}
{"k": "chain", "sha256": "2726ab5cdfb8de142ce1ac8b67cb6a73d3f0fdcace53e16523700a79ef92a5c5"}
{"hunk": [9, 9], "k": "uncovered"}
{"final_pass": 2, "k": "seal", "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"}
{"k": "chain", "sha256": "7ce42f2f2d97b7bc1cf939a9e52c4791d5daebda470dc10309f5e61c14f8e566"}
{"error": null, "k": "audit-raw", "sha256": "69ca6a8d115f3063c3ab94ad5f22285dd34386310deebcac62df1b04fca92391", "text": "{\"aid\": \"H1\", \"real\": false, \"why\": \"audited by hand\"}\n{\"aid\": \"H2\", \"real\": false, \"why\": \"audited by hand\"}\n", "valid": true}
{"aid": "H1", "hunk": [9, 9], "k": "audit", "real": false, "why": "audited by hand"}
{"aid": "H2", "hunk": [11, 12], "k": "audit", "real": false, "why": "audited by hand"}
{"k": "chain", "sha256": "06830847deb60f1f173ba2cb2c47ec9aeb58909a8d7c813911a65be8a3baeac5"}
{"brief": "PASS", "counts": {"confirmed": 0, "late": 0, "minor": 0, "unconfirmed": 0}, "grader_model": "unknown", "k": "verdict", "pre_audit": "FAIL", "ratchet": "on", "reason": "incomplete", "value": "FAIL"}
{"k": "chain", "sha256": "a73cd14db936657b66e0d6a5f893b3a943c31ecf24966145aca65c9e1f48f2ff"}
```

## Computed result

Computed by stoprule.py finalize from the sealed ledger; review 2 of 4.
Counts: confirmed=0 late-found=0 minor=0 unconfirmed=0 reason=incomplete

Confirmed blocking findings:
- none

Not blocking (listed, never looped on):
- none
- uncovered hunk 9-9

label-count critical+major (owner measure, includes deferred, demoted and withdrawn): 0

## Reviser brief

No confirmed blocking findings: make no spec edit

Reviser range: NONE

<!-- stoprule v1 review=2/4 spec=520085aa352c rubric=dbc4926c7421 confirmed=0 late=0 minor=0 unconfirmed=0 reason=incomplete pre_audit=FAIL brief=PASS grader_model=unknown ratchet=on ledger=ab1a6bc316ff -->
verdict: FAIL
