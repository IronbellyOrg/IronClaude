# Tie-rule observation (same shell, run 3; repository files untouched)

Command: `PYTHONPATH=. uv run pytest /tmp/ic1120/test_gte.py -p no:cacheprovider -q -s --rootdir=.` from the repository root. The test module copies the whole skill directory to a pytest temporary directory, replaces exactly one occurrence of `[ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]` (settle.sh:387, the reopen guard) with `[ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]` in the copy, points the closeout suite's `SETTLE` at the copy and runs the whole closeout suite plus the equal-second witness. The scan_marker comparison at settle.sh:360 (two occurrences of the shorter pattern exist) is NOT changed.

```text
WITNESS2 code=1 line='ISSUE escalated n=12 links=closing why=reopened note=already_there' writes=[]
FAILED ::test_orca_appears_only_in_settle_sh - AssertionError: settle.sh
1 failed, 304 passed in 147.75s (0:02:27)
```

Reading: with the tie rule the same-second reopen escalates `why=reopened` with no write (before: `how=closed_now`, one `issue close`; tier2-observation-defect2.md). The single failure is an artifact of the temporary copy: that test iterates the repository's scripts directory and compares each path with the patched `SETTLE` path; on the unpatched repository `uv run pytest tests/skills/test_closeout_protocol.py -k orca_appears_only_in_settle_sh` gives `1 passed`. All other closeout tests pass with the tie rule, including the reopen, rerun and marker tests.

Bash syntax check, same shell: `bash -c '[[ "a" >= "b" ]]'` prints `syntax error in conditional expression` (rc=2). A literal `>=` is therefore not valid inside `[[ ]]`: three of the four fix cards wrote `>=`, and applying that text to settle.sh would break the script. The valid forms are `[[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]` (observed above) or `[[ ! "$at" < "$MARK_AT" ]]`.
