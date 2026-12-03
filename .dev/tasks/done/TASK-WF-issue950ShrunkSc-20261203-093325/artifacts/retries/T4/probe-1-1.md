3c3ee2a1722322fed691a0ea7def727e2ca0bc04
family: open-statuses-placement
defect form: a constant the task says to keep at the top of the script is defined mid-script.
command: grep -n -e WSG_OPEN_STATUSES -- src/superclaude/hooks/scripts/worker-stop-guard.sh
before:
135:WSG_OPEN_STATUSES="dispatched"
209:            if [[ " $WSG_OPEN_STATUSES " != *" $status "* ]]; then
coupled sites: the comment block of the identity resolver that says "shortcut: an open dispatch is only the status named here" (it must point at the constant's new place); tests/hooks/fixtures/worker_stop/README.md line 24 (names the open value; unchanged).
after:
22:WSG_OPEN_STATUSES="dispatched"
136:#     shortcut: an open dispatch is only the status in WSG_OPEN_STATUSES (top of the
212:            if [[ " $WSG_OPEN_STATUSES " != *" $status "* ]]; then
