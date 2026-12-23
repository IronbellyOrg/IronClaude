R07.95 OK
R07.96 MISMATCH the sentence holding the command (guide:442, "the tests that check the routing table, the plugin copy and the command files") is false: the three folders leave out tests that check command files, e.g. tests/skills/test_model_alias_policy.py:177 (every command's model: line) and tests/skills/test_worker_contract.py:1503-1509 (every command's Unattended section), which guide:452 itself tells the reader to edit
R12.139 OK
R12.140 MISMATCH the sentence in the same list item (guide:1051, "runs the test folders and files that guard commands, agents and the worker contract") is false: the line leaves out tests/skills/test_mcp_proxy_names.py:12-18,41 (guards command and agent files) and tests/skills/test_primitive_dual_surface_lookup.py (guards lookups in commands and agents), both listed as primitive guards at guide:1079-1080; make test on the next line does run them
R12.141 OK
ROWS 5
