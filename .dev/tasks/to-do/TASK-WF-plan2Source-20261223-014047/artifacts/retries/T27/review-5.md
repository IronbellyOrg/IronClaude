# Review 5-1 of Task 27 (fresh subagent)

F4.1 resolved. AC1 to AC5 met.

- F5.1 blocking (secret): the user setting `log.diffMerges` makes the scan skip commits that are still pushed.
- F5.2 blocking (publish): git replace refs are read by `git log` and `git diff` but ignored by `git push`, so both checks can read a stand-in history.
- F5.3 note: `docs/user-guide/commands.md:953` still says eight cleanup rules.

Both F5.1 and F5.2 were reproduced by the session in a throwaway copy (the run ended `ready` and the unchecked commit was on the stand-in GitHub). Not patched: the coordinator's q-bb02c6 ruling says to stop patching, change the publish step and tell them first.
