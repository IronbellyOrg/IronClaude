Implementer claims (attempts 1 and 2 of Task 2), not verified by a reviewer:
- Built pure functions in collect.py: parse_time, fmt_time, cutoff_of, _event/_events (one reader of timeline events), is_claim_comment, first_claims, is_pull_request, _open_at, claim_state, open_blockers_at_t.
- Attempt 1 tracked code blocks with one on/off switch flipped by any line that starts with three backticks or tildes, after stripping the line.
- Attempt 2 (the one fix pass) replaced the switch with the opening fence text: a block closes only on a bare fence line of the same character and at least the same length; a backtick fence whose info text holds a backtick is not a fence; a fence may follow list markers.
- Both attempts strip every line first, so indentation is lost; attempt 2 keeps a block opened in a list item open until a closing fence or the end of the comment.
- I believed T2.AC5 was met because every example the AC names, and every case the first review listed, has a passing test (test_collect.py, the parametrized body test).
