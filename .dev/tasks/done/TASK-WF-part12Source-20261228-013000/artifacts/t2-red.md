argv: uv run pytest tests/hooks/test_auggie_projects_example.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261228-013000/t2-red-20261228T022327Z-f90a041d.log sha256=f90a041d422202d2d48504293ba9c8dfb769ec3e2d459ed8e1b7b17a46e05763 bytes=1415 lines=17 redactions=0
@@ raw 2-8 sha256=ce91b842904d0b67c4eb573e28d03fd74a5e56ba702e69f6ee563184f6a3f4ff
=================================== FAILURES ===================================
_________________ test_every_line_of_the_example_is_a_comment __________________
tests/hooks/test_auggie_projects_example.py:14: in test_every_line_of_the_example_is_a_comment
    assert all(line.startswith("#") for line in lines), lines
E   AssertionError: ['/config/workspace/InfraDocs', '/config/workspace/IronClaude']
E   assert False
E    +  where False = all(<generator object test_every_line_of_the_example_is_a_comment.<locals>.<genexpr> at 0x7d3ca8663e60>)
@@ raw 15-17 sha256=df48b49f6725a85d2b65386fb32f010c16a832b7c957bf2e67302ef2025bd8b7
=========================== short test summary info ============================
FAILED tests/hooks/test_auggie_projects_example.py::test_every_line_of_the_example_is_a_comment
1 failed, 1 warning in 0.19s
