19c08033d1e4b7f1299d837233d9a12e1ee4448a
family negative-test-vacuous: defect form = a negative case in the RP-9 tests that a second rule also rejects, so removing its own rule leaves the test passing
command: grep -n -e 'proof="oracle"' -e 'delta_tokens": True' -e '"equal"' -- tests/review/test_review_telemetry.py
before:
479:    assert check(proof="oracle")
497:        ("reconciliation", {"status": "match", "delta_tokens": True}),
498:        ("reconciliation", {"status": "equal", "delta_tokens": 0}),
coupled sites: test_served_needs_gateway_proof_and_a_model; test_malformed_optional_groups_are_rejected_naming_the_group
after:
480:    assert check(status="unknown", proof="oracle", served_model=None)
