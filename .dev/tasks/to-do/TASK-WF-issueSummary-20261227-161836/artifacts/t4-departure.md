# Departure from the retry ladder for Task 4

The second review of Task 4 (A2) failed on F1.1 (search output cut short), F1.3 (no saved lint and sync result) and F1.4 (outcome line naming a test that does not prove the removal). The implement protocol then calls for the retry ladder: revert Task 4 and redo it from adviser briefs.

The ladder was not run. Its revert script uses version-control commands built from variables, which the launch guard of this session refuses. The worker asked the coordinator (question msg_e73d39731ee7); the reply (msg_9518b598f185) was "Decide it yourself and say what you chose when you report". The worker chose one more in-place fix with one fresh review. This is not a Ruling: no unmet criterion is accepted.

The answer to the question then arrived (msg_5884d1e48639, run:run_194a4f5c4a71): "[coordinator] YES. Fix Task 4 in place instead of the retry ladder", citing the owner's chat words of 2026-12-14: "yes , once validated, and always validate, surgical remediation is always approved there's no need to ever ask me unless the remediation has serious downstream consequences". As it asked, the removal test was shown failing with the template restored (`t4-red-1.md`, 1 failed) and passing with it removed (`t4-green-1.md`, 87 passed).
