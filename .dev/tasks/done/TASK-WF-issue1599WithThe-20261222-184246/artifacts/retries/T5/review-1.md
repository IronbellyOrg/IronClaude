3c4fddfbac592898c1ecf87b187afc2e94052aa0 tree=9da43700cf7cf68ded5c976abcfa0c0b1b0a32a8
review r1-1 (reflect-reviewer, sonnet), reviewer output verbatim below

AC marks:
- T5.AC1 met. `FINGERPRINT_FIELDS` ends with `"progress"` at observation.py:108, and `Row.fields()` has `"progress"` at observation.py:156. The test pin at tests/coord_watch/test_observation.py:880 matches.
- T5.AC2 unmet (F1.1). `quiet` and a missing key both work (observation.py:203-205 and 227). The task's own rule that `unknown`, `None` and odd types read as `advancing` is not met. A missing `progress` key does give `advancing` at observation.py:205, and `observe` passes `progress=` at observation.py:467.
- T5.AC3 partly met. A record with no `progress` key against an `advancing` row gives `[]`, and against a `quiet` row gives `["progress"]` (observation.py:499 and 503-506). The goal that an old baseline produces no change for a row that is not quiet fails for `unknown` rows (F1.1).
- T5.AC4 met. The diff touches only observation.py and test_observation.py. `changes.py`, `pending.py`, `state.py` and `module.py` are not in the diff.
- T5.AC5 met. The diff does not touch `module.py` or the launch path.

Findings:
F1.1 sev=blocking trigger=B4 ac=T5.AC2 at=src/superclaude/cli/coord_watch/observation.py:205 anchor="store `PROGRESS_QUIET` only when the value is exactly `quiet` and `PROGRESS_ADVANCING` for anything else (absent, `unknown`, `advancing`, `None`, odd types)" chk=amiss=y,false=n,harm=n,constraint=y family=progress-normalisation fix=make `_progress_of` return `PROGRESS_QUIET` only when `value == PROGRESS_QUIET`, otherwise `PROGRESS_ADVANCING`, and import `PROGRESS_QUIET` in the `superclaude.cli.sweep.models` import block covers="a baseline file written before this change produces no change for a row that is not quiet" first=A1 origin=new: `_progress_of` returned any non-empty string unchanged, so a row with `unknown` got `Row.progress == "unknown"`, and an old baseline read as `advancing` differed from it, so a `class_changed` wake for every non-running row; `PROGRESS_QUIET` was not imported although the task text says to import it.
