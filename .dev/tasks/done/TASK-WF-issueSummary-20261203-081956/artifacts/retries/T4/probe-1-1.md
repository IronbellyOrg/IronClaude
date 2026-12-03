8ef03820507c2d9ba6ee1404e8e040f288149cf4
family: startup-order-check
defect form: the Wave 0 check tests substring presence in the first bash block, not that the first command is the loader
command: grep -n -F -e load-guide.sh -- tests/skills/test_coordinator_startup_contract.py
before: tests/skills/test_coordinator_startup_contract.py (check_ordering): `"load-guide.sh" not in fence.group(1)`
coupled sites: the mutation cases of check_ordering
family: precedence-check
defect form: the precedence check accepts any substring and never checks the approved plan
command: grep -n -F -e override -e "WC-13" -- tests/skills/test_coordinator_startup_contract.py
before: tests/skills/test_coordinator_startup_contract.py (check_precedence): `label not in contract_text`; `"override" not in ref`
coupled sites: the precedence mutation case
family: mutation-arrangement
defect form: a mutation case passes the real skill directory instead of a copy
command: grep -n -F -e check_no_vendored_guide -- tests/skills/test_coordinator_startup_contract.py
before: tests/skills/test_coordinator_startup_contract.py: test_a_guide_role_heading_in_a_test_file_fails_the_no_vendored_check passes SKILL_DIR
coupled sites: none
after: families startup-order-check, precedence-check and mutation-arrangement were fixed in check_ordering, check_precedence and the test-file mutation case; three mutation cases were added.
