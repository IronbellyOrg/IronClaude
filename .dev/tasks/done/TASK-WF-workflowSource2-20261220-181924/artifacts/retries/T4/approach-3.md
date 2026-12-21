Implementer claims (not verified):
- Attempt 3 followed brief 3: it reapplied attempt 2 in full from the start snapshot, changed the set line to set -f -u -o pipefail, and made the test helper run every call from a folder holding the decoy files shells, sources and path-firsts.
- It believed T4.AC1 met by the passing test run (t4-tests.log) and the check marker; the red run without -f failed 5 of 11 live-session tests, the green run passed.
- cmd_close was carried over unchanged from attempt 2: on a failed orca terminal close it reads the screen and refuses only when the read shows status: running, so a read that gets no answer counts as "not running" and the handle is dropped with LIVE closed. That is F3.1.
