0feb1ec4e8ad4f49e48a9eafa950d269533e889d
family: compare-fixed-list-includes-skipped
defect form: the "failed or errored before, passed now" filter tests the before status with != "passed", which also admits "skipped".
command: grep -nE 'st != "passed"|st == "failed"|"skipped"' .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py
before:
52:        elif "skipped" in kinds:
53:            status = "skipped"
59:        elif prev == "skipped" and status == "skipped":
60:            result[tid] = "skipped"
114:    fixed = sorted(t for t, st in before.items() if st != "passed" and after.get(t) == "passed")
coupled sites: the report title at the show(...) call for the fixed list, and the module docstring sentence listing the four lists (no rule text about the filter outside line 114).
after:
52:        elif "skipped" in kinds:
53:            status = "skipped"
59:        elif prev == "skipped" and status == "skipped":
60:            result[tid] = "skipped"
114:    fixed = sorted(t for t, st in before.items() if st == "failed" and after.get(t) == "passed")
