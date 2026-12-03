2ba8d5b764535a5610f87b0cff07c113276aa47e
family=runset-equality
defect: the last-good Run-set comparison is subset membership instead of equality
command: grep -n -F -e scope_runs -- src/superclaude/cli/observe/view.py
before-output: 519:    observer shows (a known ``run_id`` of a merged row) is in its ``scope_runs`` (set;530:    if not all(isinstance(run, str) and run in last.scope_runs for run in shown):;
coupled sites: the docstring of _last_good_usable, test_last_good_is_dropped_when_a_shown_run_is_not_in_its_scope_runs
after: 519:    observer shows (the ``run_id`` of each merged row) equals its recorded ``scope_runs`` as a;530:    if shown != set(last.scope_runs):;
