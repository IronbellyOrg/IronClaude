dd73882875f4e85c65660662ae5290e09b301706
family: map2-superseded-case-untested
defect form: a paired case the brief names has no fixture (the include ruling "superseded").
command: grep -n "supersedes" tests/skills/iteration_plan/test_map.py
before: lines 620, 979, 1207 and 1256 only set "supersedes" to the empty string; no case uses a non-empty value.
coupled sites: the helper `on_an_older_iteration` (writes the include row R91) and the effective-rulings reading of `selection.load_inputs` (lib/selection.py `read_effective`); the test must go through `rulings.effective`.
after: grep -n supersedes tests/skills/iteration_plan/test_map.py -> 1 line with a non-empty value (the new test)
