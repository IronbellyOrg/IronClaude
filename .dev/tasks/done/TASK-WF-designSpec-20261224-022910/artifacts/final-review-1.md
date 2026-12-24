# Final review 1 of issue 1728: issues (2026-12-24)

One fresh reviewer, whole package, state `f19a5c835f23d9cf5c3262b54dfce3c177a1f4d9ea583fd7d9c96309785f3c4d`. Every acceptance criterion of Tasks 1 to 7 was found met (877 tests rerun by the reviewer). `code` is `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`.

## Blocking (both wording that was not true)

1. `code:8-9`: the note on how to remove the trial leaves out the list entry in `tests/skills/test_decide_pipeline_suite.py`, so following it would leave the tests failing. (false claim)
2. `code:66-71`: the comment says the counting rule is changed in that block only. Counting checks that stopped before their rulings were joined also needs the step in `refs/create.md` changed, and the report sentence sits elsewhere. (false claim; the coordinator's "one place" instruction)

## Repair

Wording only, surgical, under the owner's standing order (2026-12-14, chat: "surgical remediation is always approved there's no need to ever ask me unless the remediation has serious downstream consequences"). A fresh final review follows.

## Not blocking, recorded and left as they are

- `code:881-891`: `report` has no error guard.
- `code:1056-1079`: running the second `arm` while the trial is paused (settings file renamed) switches it back on and rewrites the stored readings.
- `code:537`, `code:745`: the score limit saved in the settings is not read back.
- `code:729-734`: a partly failed filing counts as "known" in the token and cost totals.
- `code:221`: a secret cut at the 500-character end of an index line could be too short to detect.
- `code:336-339`, `code:914-915`: two filings could get the same position number in a very unlikely case.
- `code:966-972`: a counted filing can print `skipped`.
- `code:937-939`: today's figures are lost if the lock is busy.
- `code:1085`: an empty `--draft` value is treated as the second call.
- `code:38-39`: the comment on the missing file lock (Windows) is wrong for `arm`, which prints `refused: locked`.

## Not checked by the reviewer

Real Jev replies, whether the background sender survives the session, and speed: 22 requests sent one at a time must average under about 13 seconds each to fit the 300-second limit.
