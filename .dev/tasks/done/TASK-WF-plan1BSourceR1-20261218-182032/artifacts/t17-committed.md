# Task 17 fix pass: after the coordinator's local commit of study 2

- Local commit of the study 2 folder: ce295b90d on the feature branch, 2026-12-19T20:54:25Z (made by the coordinator; relayed in chat; nothing pushed). Files: the 9 files of `.dev/decide-eval/studies/owner30-s2/` plus `.dev/tasks`; the three unrelated modified files stay unstaged.
- The coordinator's subject line left out ", supersedes owner30-s1" (the study's own `supersedes` field in study.json says it). Recorded as asked.
- `eval verify --study .dev/decide-eval/studies/owner30-s2 --require-committed`: exit 0, `verify ok root=45cdf3babd18...` (run by the coordinator and again by this session at 2026-12-19T20:54Z; the only reported environment change is the repository head).
- Commit time of `freeze.json`: 2026-12-19T20:54:25Z, earlier than any scored call (none exists; calibration calls are not scored calls).
