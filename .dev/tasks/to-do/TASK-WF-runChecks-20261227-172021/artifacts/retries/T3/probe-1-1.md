Family test-passes-for-wrong-reason: a test expecting a stop that does not say which stop.
Probe: the read tests in tests/test_proof.py assert only exit 1. Hit: all four stop cases. Fix: assert each case's own message.
Family reader-sees-rewritten-message: reader input built from text rewritten for another use.
Probe: items.py `_shown` inputs: the diff (git output, redacted and cut) and the flag's command and message. Hit: message only.
