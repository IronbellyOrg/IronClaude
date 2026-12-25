b22eae5ca00b2b411d9e4ed4285672c3ab718bf1
family: mark-conditions
defect form: a sentence that says when a row gets the retry mark and leaves out the rows that never get it
command: grep -n -e "retry state is" -e "never marked" src/superclaude/commands/sweep.md docs/developer-guide/sweep-engine.md src/superclaude/cli/sweep/report.py
before:
  src/superclaude/commands/sweep.md:18:A row's retry state is `hung` or `helper_hung` when the sweep read a loop of repeated model requests with no reply for 15 minutes or more, in the session's own log
  docs/developer-guide/sweep-engine.md:70:- **The retry state (issue 1264).** Each row publishes `detail.dimensions.retry`: `none`, `hung` or `helper_hung` (`retry_of` in `sweep/classify.py`). A log is 
  src/superclaude/cli/sweep/report.py:701:    f"A loop shorter than {REQUEST_RUN_AGE_S} seconds is never marked.",
  src/superclaude/cli/sweep/report.py:706:    f"A client that retries more than {REQUEST_GAP_MAX_S} seconds apart is never marked.",
  src/superclaude/cli/sweep/report.py:707:    "A session with an open ask is never marked, however old the ask is.",
  src/superclaude/cli/sweep/report.py:708:    "A settled worker that was resumed and hangs is never marked.",
coupled sites: docs/developer-guide/sweep-engine.md and the limits list of src/superclaude/cli/sweep/report.py already say that such rows are never marked; only src/superclaude/commands/sweep.md leaves it out
family: wake-conditions
defect form: a sentence that says when the change watcher wakes for the mark and leaves out a worker row that is still on hold
command: grep -n -e "held row" -e "on hold" src/superclaude/commands/sweep.md docs/developer-guide/sweep-engine.md src/superclaude/cli/sweep/report.py
before:
  docs/developer-guide/sweep-engine.md:70:- **The retry state (issue 1264).** Each row publishes `detail.dimensions.retry`: `none`, `hung` or `helper_hung` (`retry_of` in `sweep/classify.py`). A log is 
  src/superclaude/cli/sweep/report.py:717:    "worker row that joins silently, a held row that is promoted) gets no wake of its own for "
coupled sites: the same no-wake sentence is printed by REQUEST_LOOP_LIMITS in src/superclaude/cli/sweep/report.py (a Task 3 file); it gets the same added clause. tests/sweep/test_api_retry.py reads the limits from the constant and is not edited
after(mark-conditions): src/superclaude/commands/sweep.md:18:A row's retry state is `hung` or `helper_hung` when the sweep read a loop of repeated model requests with no reply for 15 minutes or more, in the session's own log
after(mark-conditions): docs/developer-guide/sweep-engine.md:70:- **The retry state (issue 1264).** Each row publishes `detail.dimensions.retry`: `none`, `hung` or `helper_hung` (`retry_of` in `sweep/classify.py`). A log is 
after(mark-conditions): src/superclaude/cli/sweep/report.py:701:    f"A loop shorter than {REQUEST_RUN_AGE_S} seconds is never marked.",
after(mark-conditions): src/superclaude/cli/sweep/report.py:706:    f"A client that retries more than {REQUEST_GAP_MAX_S} seconds apart is never marked.",
after(mark-conditions): src/superclaude/cli/sweep/report.py:707:    "A session with an open ask is never marked, however old the ask is.",
after(mark-conditions): src/superclaude/cli/sweep/report.py:708:    "A settled worker that was resumed and hangs is never marked.",
after(wake-conditions): docs/developer-guide/sweep-engine.md:70:- **The retry state (issue 1264).** Each row publishes `detail.dimensions.retry`: `none`, `hung` or `helper_hung` (`retry_of` in `sweep/classify.py`). A log is 
after(wake-conditions): src/superclaude/cli/sweep/report.py:717:    "worker row that joins silently, a held row that is promoted) gets no wake of its own for "
after(wake-conditions): src/superclaude/cli/sweep/report.py:718:    "the mark, and neither does a worker row that is still on hold when the mark appears.",
