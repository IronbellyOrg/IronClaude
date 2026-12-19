# Follow-up to PR 1079: gap coverage of issue 761, review items left open

## Issue body

## What was tried

Pull request 1079 (the gap coverage document for issue 761, `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`) went through the automatic review. The rule for that pull request was to fix only High, P1 or security findings and to put the rest in one follow-up issue. Nothing High, P1 or security came up, so no fix commit was made and the pull request kept its approved hash `27794da1b0b95ee30ac15df7739e8c195c8b3e0f4d21cdd3625938f5fd80bad6`. These items were left open:

1. Augment review, Medium, thread `PRRT_kwDOPOT5c86-oyx2`: `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/readtime-cover.sh` line 7 sets `PKG=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804`, but the package now sits under `.dev/tasks/done/`, so the script cannot find its artifacts when run from the worktree root as its header says. I checked it: the line is as the reviewer says. The script also reads `.dev/issues/761/gap-coverage-761.draft.md`, which is not committed. It is a one-off check of the plan, not a product script.
2. From the final independent check of the plan (follow-up candidates, none blocking):
   - Task 10 edited gaps 13, 14, 16 and 17 of the document, which earlier tasks owned (recorded in `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/open-findings-t10.md`). The owning tasks' reviewers have not re-read those four sections.
   - 146 issue and pull request numbers named in the document have no register row. The end section lists them, not sorted by kind.
   - Three corrections made after their last independent review (Task 6, Task 7 and Task 11, in the same `open-findings-t*.md` files) were checked by script only.
   - 100 commits landed on `integration` after the document's pin (`6cc2e8291258e25d6fce531a72137ee8a7b0002e`). 40 cited paths changed in them and are listed as UNVERIFIED in the end section. The code of pull requests 1012, 1015, 1016, 1017, 1027, 1029 and 1031 was not read. #816, #949, #790, #590, #857, #921, #468 and Coder#544 were closed after the document read them (P5 line of the end section).

## Relevant files and links

- Pull request: https://github.com/IronbellyOrg/IronClaude/pull/1079
- Issue: #761 (the document is its coverage document; all 18 owner slots S1 to S18 are open)
- `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, end section (change log, not-fully-re-read list, P5 line)
- `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/` (ledger `progress.md`, `artifacts/open-findings-t*.md`, `artifacts/g2-summary.txt`)

## Done when

- The Augment finding is answered: either `readtime-cover.sh` takes its package folder from its own location, or it is marked as archived and not rerunnable.
- A person has re-read the sections of the document that were edited outside their task's scope (gaps 13, 14, 16, 17) and the three corrections that no independent reviewer re-read, and has either confirmed them or fixed them in a new pull request that keeps the frozen lines (verdicts, states, owners, slots) as they are or holds them for the owner.
- The unregistered numbers and the post-pin paths are either read and registered or left listed with a reason.

## Pick-up note

Do not edit the document's verdicts, states, owners or slots in the same change as a wording fix: they are frozen lines of the approved hash, and a change to one needs the owner's word. The follow-up writes to other issues (for example answers to slots) are not part of this issue; they wait for the owner's decisions on S1 to S18.

## Comments

(none)

## Merged pull requests

- #1106 | docs(design): record Clay's answers to owner slots S1 and S3 to S18 of issue 761 | 2026-12-03T00:00:49Z | none
- #1079 | docs(design): gap coverage of issue 761 on a second pin (Refs #761) | 2026-12-02T13:56:47Z | none

## Commits

(none)
