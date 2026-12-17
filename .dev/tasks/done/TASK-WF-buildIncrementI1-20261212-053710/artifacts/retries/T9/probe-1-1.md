e954fc0bd340f2a1d9706f318f74ac703ce4ea4d
## review r1-1 (A1): blocking family typed-branch-strings (F1.1)
defect form: a branch name typed into a test fixture instead of built from the fixture config's pattern or a config branch value
command: grep -n -E '"(anything-12|wk12|topic|base|the-base)"|head="|base="' tests/skills/iteration_plan/test_ongoing_live.py tests/skills/iteration_plan/test_pull_and_refresh.py tests/skills/iteration_plan/snapworld.py
before-output:
test_ongoing_live.py:55:    world.branches["sample-org/web"] = ["anything-12", "wk12"]
test_pull_and_refresh.py:30:    w.pulls["sample-org/web"] = [pr(40, "Work on #12", "Closes #12", merged=True, base="the-base")]
snapworld.py:25:def pr(number, title="", body="", head="topic", base=None, merged=False, state_="open"):
snapworld.py:26:            "merged_at": ..., "head": {"ref": head}, "base": {"ref": base or "base"}}
coupled sites: pr() in snapworld.py, the merged_branch assertion in test_pull_and_refresh.py, the no-pattern test
after:
tests/skills/iteration_plan/snapworld.py:31:            "merged_at": "2026-12-05T10:00:00Z" if merged else None, "head": {"ref": head}, "base": {"ref": base}}
