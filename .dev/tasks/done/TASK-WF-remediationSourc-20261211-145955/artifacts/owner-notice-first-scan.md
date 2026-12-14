# Notice to the owner before rollout (plan Task 5, finding F12)

On the first complete scans after this change is released and installed, the existing rule in `src/superclaude/cli/asks/store.py` (the complete-scan loop of `observe`, the branch that sets `reply_observed`) closes every unseen, in-scope, pending ask as `reply_observed`. That includes an ask that did not get answered but only scrolled out of the 4 MiB tail that the sweep reads. This change does not alter that rule for sessions that are not excluded; it only adds the `coverage_excluded` closing for sessions the stale rule leaves out.

This notice is part of the implementation's final report to the owner and is cited by Task 5's acceptance criteria (F12).
