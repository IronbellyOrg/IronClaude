R07.11 OK
R07.12 OK
R07.28 OK
R07.29 OK
R07.76 MISMATCH Guide line 452 says test_p2_command_set_is_complete "pins the size of the dict and of three of the lists", but tests/skills/test_worker_contract.py:2863-2881 (_check_p2_set, called at :2885) pins only the dict (25), P2_COMMANDS (10) and POST_P2_COMMANDS (1); the P1 size 13 is pinned in _check_p1_set (:2660-2661) which test_p1_command_set_is_complete (:2766-2767) runs, a different test, and P4 is not pinned.
R07.85 OK
R07.86 OK
R07.87 OK
R07.88 OK
R07.89 OK
UNROWED "Its `allowed-tools` line names read tools and a list of restricted shell commands" 404
UNROWED "When its confidence is below 0.70 it asks the user to confirm the tier" (the 0.70 threshold) 415
UNROWED "Repo test: `tests/skills/test_worker_contract.py` (`test_unattended_sections_match_the_listed_commands`)" 381
