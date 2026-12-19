7e3b13e2a900bb14755a54b4ad33b704197e7fd0
F1.1 note: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py:37 the code-key check matches snake_case keys only; a camelCase key such as approvalCode would pass.
F1.2 medium (follow-up, consumer-unknown): approvals.py:133-136 a machine file holding a JSON lone surrogate passes check_machine and then raises a plain UnicodeEncodeError at the digest instead of a closed code.
F1.3 note: approvals.py:38-40 a story title holding the words "approved ap-" would make preview.json refuse; this is the strict reading of design 10.2 (no approval line in a machine file).
