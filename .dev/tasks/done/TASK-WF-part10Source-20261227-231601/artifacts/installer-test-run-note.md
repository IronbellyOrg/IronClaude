# Installer test run by the coordinator

The worker's launch guard refuses any command that names `tests/cli/test_install_hooks.py`, so the coordinator ran it on the uncommitted tree. The coordinator's message to the worker, 2026-12-27, word for word:

> [coordinator] 1775 part 10: I ran tests/cli/test_install_hooks.py on your uncommitted tree: 54 passed, 1 warning in 1.59s. If it passed, record it, commit and send me the sha; if it failed, fix and ask again. The task is still yours.

This is a record of the message, not captured command output.
