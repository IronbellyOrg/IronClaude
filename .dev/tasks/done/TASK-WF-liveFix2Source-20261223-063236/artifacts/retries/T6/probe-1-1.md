77c686446e47e926328a3bc42fd92452e3c66cee

## own-work-docstring
Defect form: text saying a settled session rests as could not determine.
Command: grep -n -E 'already settled|already-settled|replies or rests|rests' src/superclaude/cli/coord_watch/{changes,observation}.py
Before:
before: src/superclaude/cli/coord_watch/changes.py:264:    A session with no Dispatch (the coordinator's own), or one whose Dispatch was already settled,
before: src/superclaude/cli/coord_watch/changes.py:265:    moves between working and could not determine each time it replies or rests; a silent worker
Coupled sites: the pull request limits list (artifacts/t8-pr-limits.md, written by Task 8).

## after the fix pass
after: src/superclaude/cli/coord_watch/changes.py:265:    each time it replies or rests, and a row whose Dispatch was already settled can move the same
after: src/superclaude/cli/coord_watch/changes.py:267:    session that replied again and then rests usually reads live but silent instead, and that does
