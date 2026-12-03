de6dcd5cf5c1feaf47441418100ba8a4c0cc34db
family=docstring-claim
defect: a docstring or comment says a test pins a rule that the test does not check
command: grep -n -F -e "pinned by" -e "tests/" -- src/superclaude/cli/issue_pipeline/route_floor.py
before:
7:It imports nothing from ``superclaude.cli.issue_watch`` (the boundary is pinned by
8:tests/issue_watch/test_module_boundaries.py).
coupled sites: none; the claim is made once, in lines 7-8 of the module docstring
after:
(exit 1: no hit)
