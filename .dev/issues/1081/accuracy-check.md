## Accuracy check for #1081

**Verdict:** out_of_date

Checked against `origin/integration` at 0f8726e9bee5cc708e1b2d723127817a08355fe7, and the pull requests merged since the issue was opened (148, list truncated: no).

The open work (the stale script path, the unreviewed sections and the unregistered numbers) is still real. The part that is out of date is the slot status: the issue says all 18 owner slots S1 to S18 are open, and the document on integration now holds Clay's answers to all 18.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`readtime-cover.sh` line 7 sets `PKG=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804`, but the package now sits under `.dev/tasks/done/`" | still true | `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/readtime-cover.sh:7` reads `PKG=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804`. The package exists only under `.dev/tasks/done/`; `.dev/tasks/to-do/` holds only `TASK-WF-revisionRequest2-20261130-223045`. |
| 2 | "The script also reads `.dev/issues/761/gap-coverage-761.draft.md`, which is not committed." | still true | `readtime-cover.sh:9` sets `D=.dev/issues/761/gap-coverage-761.draft.md`. `.dev/issues/761/` has no tracked file on integration; the document header (line 6) says the draft was "never committed". |
| 3 | (not in the issue) other scripts of the same package carry the same stale paths | new finding | `artifacts/credit-lint.sh:9-10` sets `A=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts` and the same draft path. `census-tools/final-gate.sh:13` and `census-tools/mk_review.py:28` also use the uncommitted draft path. The "Done when" answer should cover these files or mark the whole package as archived. |
| 4 | "It is a one-off check of the plan, not a product script." | still true | The script sits under the archived package's `artifacts/`; no file outside `.dev/tasks/` and `.dev/releases/` refers to it (not searched beyond the package). |
| 5 | "Task 10 edited gaps 13, 14, 16 and 17 of the document ... (recorded in `.../artifacts/open-findings-t10.md`)" | still true (file exists; its content was not re-read) | `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/open-findings-t10.md` is tracked. The P2 block of the document says Tasks 2, 6, 7, 9, 10 and 11 were accepted with named open findings. No commit on integration since 2026-12-02T13:48:27Z touched the package. |
| 6 | "Three corrections made after their last independent review (Task 6, Task 7 and Task 11 ...) were checked by script only." | still true (files exist; content not re-read) | `open-findings-t6.md`, `open-findings-t7.md` and `open-findings-t11.md` are tracked in the same package; P2 lists them. |
| 7 | "146 issue and pull request numbers named in the document have no register row. The end section lists them" | could not confirm | The text "146" in the document is unrelated (line 255 is a register count of IronClaude issues; the others are line numbers). The exact count of unregistered numbers and the list were not found by search. Treat the number as unverified until a person reads the end section. |
| 8 | "100 commits landed on `integration` after the document's pin (`6cc2e8291258e25d6fce531a72137ee8a7b0002e`). 40 cited paths changed in them and are listed as UNVERIFIED" | partly confirmed | The document states "100 commits" after pin 2 (lines 11 and 310). `UNVERIFIED` appears 280 times in the file; the count of 40 paths was not recounted. The 100 commits are now older: integration has moved on again (148 PRs merged since the issue opened). |
| 9 | "#816, #949, #790, #590, #857, #921, #468 and Coder#544 were closed after the document read them (P5 line of the end section)" | still true in part | P5-1 says eight rows read closed where the register says OPEN, naming #816 (S-125) and #949 (S-247) first. The other six names were not re-read here. |
| 10 | "the document is its coverage document; all 18 owner slots S1 to S18 are open" | changed | PR #1106 (merged 2026-12-03T00:00:49Z) and commits 69057b607, 43b1bf794 and 6ee6da3d6 recorded Clay's answers to all 18 slots. Header line 5 now says "Clay answered all 18 slots on 2026-12-02"; P4 (decision log) has one row per slot, S1 to S18 (rows at lines 2640 to 2657). The P2 block still says "slots S1 to S18 (all open)", as a record of the moment of the go. |
| 11 | "Do not edit the document's verdicts, states, owners or slots ... they are frozen lines of the approved hash" | changed | The file is no longer the approved bytes: three commits after the approved hash 27794da1b0b95ee30ac15df7739e8c195c8b3e0f4d21cdd3625938f5fd80bad6 added the P4 decision log and the P5-2 line. A wording-fix PR now starts from that later text, and the slot rows carry owner answers that must not be altered either. |
| 12 | "The follow-up writes to other issues ... wait for the owner's decisions on S1 to S18." | changed | The decisions are given. P4 lists allowed writes (the comments and the one new issue of S15) and states the carrying comments are already posted (follow-up URLs in the table; P5-2). That work is outside #1081 as the issue says, but it no longer waits for the owner. |
| 13 | "Done when ... The Augment finding is answered ... A person has re-read the sections edited outside their task's scope (gaps 13, 14, 16, 17) ... The unregistered numbers and the post-pin paths are either read and registered or left listed with a reason." | still open | No merged PR changes `readtime-cover.sh`, gaps 13, 14, 16 or 17 on their own, or the register; PR #1106 only added the answers. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1106 | docs(design): record Clay's answers to owner slots S1 and S3 to S18 of issue 761 | `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` | Slots are no longer open; the issue's slot sentence, the frozen-line note and the "wait for the owner" note are out of date. Together with commits 69057b607, 43b1bf794 (S2, all 18 answered) and 6ee6da3d6 (time of the S2 answer) it moved the document off the approved hash. |
| #1079 | docs(design): gap coverage of issue 761 on a second pin (Refs #761) | `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` | The pull request the issue follows up; merged 2026-12-02T13:56:47Z. Its review items are the issue's content and remain open. |

Not searched: the code of PRs 1012, 1015, 1016, 1017, 1027, 1029 and 1031 (named in the issue as unread). Codegraph and auggie were not used; the check used `git show` and `git grep` on `origin/integration` and `gh`.

<!-- sc:issue:accuracy-check -->
