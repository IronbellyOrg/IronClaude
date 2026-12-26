29874800507b1832d5c25f3afcd96c1a0b8a2336

## family=hook-time-limit (F3.1)

Defect form: a text replacement over the whole kept input (`${launch_hook_last//<word>/}`) whose cost grows much faster than the input when the word is repeated densely.

Command: `grep -n -F -e '${launch_hook_last//' -e '${#rest}' src/superclaude/hooks/scripts/launch-job-identity.sh tests/hooks/test_launch_job_identity.py tests/hooks/test_launch_job_identity_stdin.py`

before:
src/superclaude/hooks/scripts/launch-job-identity.sh:108:        rest=${launch_hook_last//session_id/}
src/superclaude/hooks/scripts/launch-job-identity.sh:109:        (( ${#launch_hook_last} - ${#rest} == 10 )) || return 1
src/superclaude/hooks/scripts/launch-job-identity.sh:110:        rest=${launch_hook_last//\\u/}
src/superclaude/hooks/scripts/launch-job-identity.sh:111:        (( ${#launch_hook_last} == ${#rest} )) || return 1
after: (no hit)

Coupled sites: `src/superclaude/hooks/scripts/launch-job-identity.sh:105` (the `local` line declares `rest`, unused after the fix); the comment at lines 100-103 states the rule (session_id once, no \u escape) and stays true.

## family=input-open-mode (F3.2)

Defect form: the flags check of standard input lets an access mode through that cannot be read.

Command: `grep -n -F -e '8#$flags' -e 'write-only' src/superclaude/hooks/scripts/launch-job-identity.sh tests/hooks/test_launch_job_identity.py tests/hooks/test_launch_job_identity_stdin.py`

before:
src/superclaude/hooks/scripts/launch-job-identity.sh:89:    # can be read and show that it waits and is open for reading (not write-only
src/superclaude/hooks/scripts/launch-job-identity.sh:98:            (( (8#$flags & 04000) == 0 && (8#$flags & 3) != 1 && (8#$flags & 010000000) == 0 ))
after: src/superclaude/hooks/scripts/launch-job-identity.sh:90:    # so not write-only 01 and not mode 03; not path-only 010000000); otherwise nothing is read and the Python
after: src/superclaude/hooks/scripts/launch-job-identity.sh:98:            (( (8#$flags & 04000) == 0 && (8#$flags & 1) == 0 && (8#$flags & 010000000) == 0 ))

Coupled sites: the comment at lines 87-91 names the modes the check rejects and must name mode 03 too; `tests/hooks/test_launch_job_identity_stdin.py` holds the tests for this check and gets the new case.
