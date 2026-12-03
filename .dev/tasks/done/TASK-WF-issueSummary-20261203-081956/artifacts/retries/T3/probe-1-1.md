4244c301de410fdac58975a011d144e933ff0f18
family: unchanged-output-assertion
defect form: a pass-through assertion compares after stripping, so it cannot fail on altered output
command: grep -n -F -e rstrip -- tests/skills/test_coordinator_guide_load.py
before: tests/skills/test_coordinator_guide_load.py:90 assert result.stdout.rstrip("\n") == "first line\nsecond line"
coupled sites: none (the other assertions compare exact strings or empty output)
after: (no hits; the assertion compares the exact output, final newline included)
