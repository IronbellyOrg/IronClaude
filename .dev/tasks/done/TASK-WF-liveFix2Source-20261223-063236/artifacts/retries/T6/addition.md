
Coordinator additions to this task (authorized without a new plan review; Medium findings of the plan's re-review):
- F-04: the stored `settled` flag is refreshed on a row where no compared field differs, so it does not go stale and cause an extra wake.
- INV-002: a removed worktree must not wake on progress alone: for a cleaned row against a `finished` baseline, `progress` is ignored too (it joins `CLEANUP_FIELDS` in `observation.py`).
- F-06 (a first seed stores a silent worker without announcing it): the finding's own fix is to state both cases in the pull request limits, which Task 8 does. No code change for it in this task.

