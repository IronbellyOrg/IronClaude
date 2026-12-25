0e52c2c0ac627b332077edabcbf56beb40b41b8d
Implementer claims (labelled; not verified by the reviewer):
- facts.py reads every full record in one pass through the EXTRACTORS tuple (11 small functions) and writes facts.json next to frozen.jsonl.
- Every string passes safety.redact_text through Acc.clean, and a final _scrub pass redacts the whole content including keys.
- A1 fix pass (done by the parent): latest_status is now redacted before the 500-character tail cut; x_pending tracks tool calls without a result and extract turns the newest one into the pending item.
- The A1 fix pass cut the tool-call detail to 300 characters before redaction (F5.5), which is what A2 failed on.
- The tests cover each acceptance criterion; 141 handoff tests and ruff pass at the failed tree.
