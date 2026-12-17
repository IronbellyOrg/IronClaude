Closed on the owner's instruction (chat, 2026-12-03). The owner overrides the live-evidence requirement of this issue.

What is verified without live evidence: the one retry through Orca's operation id is built and tested with fakes (PR 1069). The operation id path was corrected with captured fixtures (PR 1092). A Part B live run with a simulated lost reply passed on a disposable issue, recorded in PR 1097 (cycle 1 launch unknown, cycle 2 one retry, the session count unchanged, cycle 3 already dispatched).

What stays unobserved and is not required for this close: the live tests U5, U9 and U11, which need the Orca restart planned for the end of all work (docs/designs/issue-watcher-live-test.md records them as NOT RUN), a real lost reply (U3 and U10), and the entry reaching claimed or failed after the retry.

What closing does not change: the automatic retry stays switched off. `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False, and a test refuses a flip until the live-test record shows PASS for U1, U2 and U9 (only U1 has one). Flipping it is a separate owner decision after those live runs.

A comment with the evidence gathered for this close follows.
