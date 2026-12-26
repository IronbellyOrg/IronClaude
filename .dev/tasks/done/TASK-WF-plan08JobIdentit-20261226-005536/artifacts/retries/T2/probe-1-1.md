ccba5a81e2fc932fa40c9007f8ddf827f978a0a9
family: read-timeout
defect form: a bash read builtin added by this task takes hook input from a pipe without clearing an inherited TMOUT, so a read time limit can cut the input short
command: grep -n -E 'read -r|TMOUT' src/superclaude/hooks/scripts/launch-job-identity.sh
before (taken from ./artifacts/t2-diff.patch, the reviewed state; this file was written right after the one-line fix, which is a slip in the order and is said here):
66:            if IFS= read -r -d '' -n "$left" piece; then
86:IFS= read -r -d '' launch_identity_code <<'PY'
coupled sites: line 86 at the reviewed state (the read of the Python text from a here-document) is text of the start commit, is not hook input and is not changed; no other bash read exists in the file
after:
61:    # The empty local TMOUT keeps an inherited read time limit from cutting
64:        local LC_ALL=C TMOUT= piece left=1048577
68:            if IFS= read -r -d '' -n "$left" piece; then
88:IFS= read -r -d '' launch_identity_code <<'PY'
