29874800507b1832d5c25f3afcd96c1a0b8a2336

## family=input-open-mode (F3.3; the entry in probe-1-1.md covers another form of this family)

Defect form: a read of standard input that fails is treated as the end of the input, and the empty kept input is then handed to the Python start in place of standard input itself.

Command: `grep -n -F -e 'launch_hook_kept' -e 'read -r -d' src/superclaude/hooks/scripts/launch-job-identity.sh tests/hooks/test_launch_job_identity.py tests/hooks/test_launch_job_identity_stdin.py`

before:
src/superclaude/hooks/scripts/launch-job-identity.sh:69:            if IFS= read -r -d '' -n "$left" piece; then
src/superclaude/hooks/scripts/launch-job-identity.sh:121:    launch_hook_kept=
src/superclaude/hooks/scripts/launch-job-identity.sh:124:        launch_hook_kept=1
src/superclaude/hooks/scripts/launch-job-identity.sh:130:IFS= read -r -d '' launch_identity_code <<'PY'
src/superclaude/hooks/scripts/launch-job-identity.sh:665:if [[ ( $# == 0 || ( $# == 1 && $1 == hook ) ) && -n $launch_hook_kept ]]; then
after: src/superclaude/hooks/scripts/launch-job-identity.sh:69:            if IFS= read -r -d '' -n "$left" piece 2>/dev/null; then
after: src/superclaude/hooks/scripts/launch-job-identity.sh:121:    launch_hook_kept=
after: src/superclaude/hooks/scripts/launch-job-identity.sh:127:            launch_hook_kept=1
after: src/superclaude/hooks/scripts/launch-job-identity.sh:134:IFS= read -r -d '' launch_identity_code <<'PY'
after: src/superclaude/hooks/scripts/launch-job-identity.sh:669:if [[ ( $# == 0 || ( $# == 1 && $1 == hook ) ) && -n $launch_hook_kept ]]; then

Coupled sites: line 124 (where the input is marked as kept: the fix); line 69 (the read whose failure prints bash's own "read error" text on standard error, which the script before part 08 never printed: silenced so the refusal text is byte for byte the old one, and the new test compares it); line 665 (reads the mark, unchanged); line 130 (reads the here-document, not standard input: not affected); `tests/hooks/test_launch_job_identity_stdin.py` (gets the unconnected-socket case and the folder case).
