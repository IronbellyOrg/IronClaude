0ab185b70c03b9a84da94b016e944f7207d6759a
family: hash-recompute-scope
defect form: the example test recomputes a hash for one event kind only, so a wrong well-formed hash on the other event kinds is accepted
command: grep -n -E "payload_hash" tests/asks/test_spec_examples.py
before-output (reviewed tree 54f06bf0e83dedcb847a00fa8d12e73fab84be15):
4:``validate_line``, and has its ``payload_hash``, ``code`` and ``event_id`` recomputed. A line
24:from superclaude.cli.asks.store import payload_hash
65:            ref = ev["refused"]["payload_hash"]
106:        if ev["payload_hash"] != payload_hash(body):
108:                f"{label}: payload_hash is not the hash of kind, question, options"
184:    event["payload_hash"] = "0" * 64
186:    assert any("payload_hash" in reason for reason in wrong)
191:    event["payload_hash"] = "H"
192:    assert check_line(json.dumps(event)) == ["validate_line: bad_field:payload_hash"]
199:    assert any("payload_hash" in reason for reason in wrong)
coupled sites: tests/asks/test_spec_examples.py:100-108 (the asked-only recompute), docs/reference/decision-ledger.md:97-102 (the table of asks and hashes), the refused body check at check_line
