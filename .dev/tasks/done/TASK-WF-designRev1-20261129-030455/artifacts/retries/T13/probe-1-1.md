b97970042e55f275cf5605b87d3886727a82a78e
# Probe for review r1-1 (Task 13)

## family built-label (F1.1)
defect form: the cover items table shows the state word built for a row that has no merged pull request number, merge SHA and date
command: grep -n -F -e '`built`' .dev/issues/761/gap-coverage-761.draft.md
before (lines 879-957 only):
890:- No rule ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` (S-03, read now): `Grep` for `plan approval|Plan approval|WC-17|report st
897:**coverage**: `fully`, by the default O-2 (no built cover is needed) and on the lenient reading described last. Roll-up (mechanical, FR-3.5): G9.c1 `fully`,
924:| `WORKER-CONTRACT.md` lines 59, 297 and 300 (S-04), `issue-watcher-status-pipelines.md:69` (S-17), R29 and R34 (S-03 lines 55 and 60) | tracked rule text, 
927:**state**: `planned-unscheduled` for #776 (Backlog, no Iteration, no story file, no assignee; the `volatile` plan says "Later"). The behavior the gap descri
943:**conflicts**: K-3 (stage flow, gaps 3, 9 and 10) names gap 9 by link: its sides are #772 question (a) against the chain of #891, and the launch prompt (gap
coupled sites: the roll-up sentence at line 897 ("no built cover is needed") and the state field at line 927 ("built and wired" describes the current code, not a cover item); both stay as written
after:
command: grep -n -F -e '`built`' .dev/issues/761/gap-coverage-761.draft.md (lines 879-957 only)
890:- No rule ruling: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` (S-03, read now): `Grep` for `pla
897:**coverage**: `fully`, by the default O-2 (no built cover is needed) and on the lenient reading described last. Roll
924:| `WORKER-CONTRACT.md` lines 59, 297 and 300 (S-04), `issue-watcher-status-pipelines.md:69` (S-17), R29 and R34 (S-0
927:**state**: `planned-unscheduled` for #776 (Backlog, no Iteration, no story file, no assignee; the `volatile` plan sa
943:**conflicts**: K-3 (stage flow, gaps 3, 9 and 10) names gap 9 by link: its sides are #772 question (a) against the c
(line 924 no longer shows built as a cover state)
