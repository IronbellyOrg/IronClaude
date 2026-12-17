8ebeb1e940e5a7ae68ca06b2d918eecdde64a99a
family: docstring-stale
defect form: a docstring or comment says a file or test only reads while the file now holds a write.
command: grep -n 'only reads\|reads GitHub\|nothing .* changes\|read-only' tests/skills/iteration_plan/test_live_smoke.py
coupled sites: the module docstring (lines 1-6); the skip reason of the read test (names only the config variable, true for it).
after (docstring-stale): the module docstring names both tests and says which one writes.
