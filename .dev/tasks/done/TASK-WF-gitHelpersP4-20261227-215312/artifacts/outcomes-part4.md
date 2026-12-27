# Outcomes, Part 4

- C-0853: fixed for `sc-git-protocol/scripts/vcs.py` (any unexpected exception exits 69 and names its type; tests in `tests/vcs/test_contract.py`). Known note: the split's bad-encoding fix for `archive_workspace.py` is dropped, because a test holds that file unchanged; a ledger or plan that is not UTF-8 still ends in a traceback and nothing is moved. `parse_session_log.py` is unchanged: a path it cannot open (a folder, no permission) still ends in a traceback. The `models.py` part was fixed by pull request 1928.
- C-0793: fixed. `vcs_plan.py` takes the `q0-head` text as the parent only when it is a 40-character commit id; test in `tests/vcs/test_resolution.py`.
- C-0791: fixed. In `vcs_plan.py` the calls that read the whole tree get 120 seconds when the caller sets no limit, and a timed out call says so; tests in `tests/vcs/test_helper_readonly.py`.
- C-0792: fixed. `private_index` in `vcs_plan.py` refuses a temporary folder inside the work tree and removes it; test in `tests/vcs/test_hook_refusal.py`.
- C-0794: fixed. `vcs_submodules.py` reads a renamed submodule's state before skipping the old path; test in `tests/vcs/test_submodules.py`.
- C-0855: fixed for the description: `sc-implement-protocol/refs/ledger.md` states how the three ledger readers differ, pointed to from `vcs_plan.py` and `unattended_report.py`; the pattern parity test in `tests/vcs/test_eligibility.py` stays. Known note: `archive_workspace.py` has no pointer, because a test holds it unchanged, and the patterns stay written more than once.
