04cc1f9432f1c4a6247abca0577efef78a6a8634
family pr965-scope: defect form: a statement that PR #965 changed WORKER-CONTRACT.md only at :149 (or only the S13 row) while the blame map credits :323 to #965 too
command: grep -n -F -e ':149' -e 'only the S13' -- .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md .dev/issues/761/gap-coverage-761.draft.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md
before: (the reviewer found the rows at evidence-moved.md:2635, :2639, :2644, :2658, the S-248 note at draft :277 and the D2 queue records for gap-12 and gap-11 in change-feed.md)
coupled sites: the S-255 row (PR #965) note; the D2 queue record naming Task 3's gap-12 work; Part 1 blame map evidence-moved.md:586
family readtime-cover: defect form: an edited register row whose read-time column lacks a read time the evidence states for a read its note quotes
command: grep -n -F -e '| S-60 |' -e '| S-125 |' -e '| S-53 |' -e '| S-62 |' -e '| S-247 |' -e '| S-248 |' -e '| S-103 |' -e '| S-58 |' -- .dev/issues/761/gap-coverage-761.draft.md
before: S-60 read-time column ends at 08:48:21Z to 08:48:24Z and lacks 08:34:54Z to 08:34:58Z
coupled sites: the eight extended rows S-60, S-125, S-53, S-62, S-247, S-248, S-103, S-58 and the new rows S-255 to S-265 (each must hold every read time its note states)
family line-basis: defect form: draft line numbers stated as "as it stands now" in text written before the register rows were added
command: grep -n -F -e 'as it stands now' -e '2406 lines' -- .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md
before: evidence-moved.md:2174 (table head) and the D2 queue records at change-feed.md:723 to :744
coupled sites: the table head note; every D2 queue record that gives draft line numbers; the three table part notes before each part inside the table section
--- before-output (run at 2026-12-01T09:34:59Z) ---
family pr965-scope:
A/evidence-moved.md:620:src/superclaude/core/WORKER-CONTRACT.md:149 at pin 2: | S13 hook cap reached | T
A/evidence-moved.md:1072:src/superclaude/skills/sc-issue-protocol/refs/claim.md:149 at pin 2: | `W-ENFOR
A/evidence-moved.md:2635:| L1407 | cover items / #950 (S-248), filed after the baseline | "...#950 (S-24
A/evidence-moved.md:2639:| L1417 | state | "...Two pull requests changed the contract after the baseline
A/evidence-moved.md:2644:| L1426 | remaining | "...whether PR #965, merged on 2026-12-01 after the pin a
A/evidence-moved.md:2658:| L1451 | owner decision | "...the contract change of PR #965 (merged after the
A/evidence-moved.md:2767:- gap-12 L1407 (cover items / #950 (S-248), filed after the baseline): gap-12 c
A/evidence-moved.md:2773:- gap-12 L1426 (remaining): gap-12 remaining, UNVERIFIED bullet: replace the PR
A/evidence-moved.md:2812:| pull request | IronClaude | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892, 
A/evidence-moved.md:3023:| 1980 | remaining | as follow-ups (S-245). No owner issue of this entry names 
A/evidence-moved.md:3068:| 2098 | conflicts, K-1 | - **neighbours, never cover for gap 12:** #901 (OPEN,
.dev/issues/761/gap-coverage-761.draft.md:277:| S-248 | issue | IronClaude | #950 | https://github.com/IronbellyOrg/IronClaude/issues/950 | OPEN | updatedAt 2026-12-01T04
.dev/issues/761/gap-coverage-761.draft.md:284:| S-255 | pull request | IronClaude | #965 | https://github.com/IronbellyOrg/IronClaude/pull/965 | MERGED into `integration`
.dev/issues/761/gap-coverage-761.draft.md:1492:| G13.c3 | yes (by design; not observed) | none; the nearest is #820 W12 (a neighbour) | `none` | `not at all` | #820 would
.dev/issues/761/gap-coverage-761.draft.md:1991:- Lines made out of date after the baseline that none of the seven sentences names: PR #944 (S-243; merge commit `ab94754f3
A/change-feed.md:247:no change | T4 | git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 --
A/change-feed.md:700:change | T14 | git show, git grep -n -F "person's move to Implement" and git blame 
A/change-feed.md:743:queue | D2 | register rows S-255 to S-265 (D2) | for Tasks 3 to 6: the ten pull req
A/change-feed.md:775:change | D2 | gh api repos/IronbellyOrg/IronClaude/issues/950 (GET) and its comment
A/change-feed.md:776:change | D2 | gh api repos/IronbellyOrg/IronClaude/pulls/<n> (GET) and git reads at
family readtime-cover:
82:| S-53 | issue (title, state and one body line) | IronClaude | #772 | https://github.co
87:| S-58 | issue (body and 3 comments) | IronClaude | #774 | https://github.com/Ironbelly
89:| S-60 | issue (body and 2 comments) | IronClaude | #771 | https://github.com/Ironbelly
91:| S-62 | issue (body and 1 comment) | IronClaude | #818 | https://github.com/IronbellyO
132:| S-103 | issue (body and 3 comments) | IronClaude | #755 | https://github.com/Ironbel
154:| S-125 | issue (body and 2 comments) | IronClaude | #816 | https://github.com/Ironbel
276:| S-247 | issue | IronClaude | #949 | https://github.com/IronbellyOrg/IronClaude/issue
277:| S-248 | issue | IronClaude | #950 | https://github.com/IronbellyOrg/IronClaude/issue
family line-basis:
A/evidence-moved.md:2174:- Draft line numbers are those of `.dev/issues/761/gap-coverage-761.draft.md` a
A/evidence-moved.md:2382:draft read: `.dev/issues/761/gap-coverage-761.draft.md` as it stands now, 2406 
A/evidence-moved.md:2832:- Draft line numbers are those of the draft as it stands now (2406 lines: the t
--- after-output (run at 2026-12-01T09:41:49Z, same three commands) ---
family pr965-scope:
after: the probe command still lists the same files because it matches the text ':149' (it also matches claim.md:149, status-pipelines.md:149 and the hunk quote at evidence-moved.md:620, which are not claims about #965); no line of evidence-moved.md, the draft or the feed now says #965 changed WORKER-CONTRACT.md "only at :149" or "only the S13 row". The grep -i for "965 ... only at / only the S13 / S13 row at :149 and its test" over the three files prints nothing. The rows at evidence-moved.md:2635, :2639, :2644, :2658, the tail lines :2767 and :2773, the new-source row :2812, the S-248 note (draft :277), the S-255 note (draft :284) and the feed records 775 and 776 now name :149 (S13 row) and :323 (sweep sentence) of the contract and :223-235 and :1286-1413 of tests/skills/test_worker_contract.py (git blame at 6cc2e8291258e25d6fce531a72137ee8a7b0002e: 26825b5a9 and 483c85eee, both PR #965; merge stat 3 contract lines, 141 test lines), and keep "not the L4 row (:174) or the Never line (:359)" (blame: 6782eee10d and 92337992fb).
family readtime-cover:
after: row S-60 (draft :89) now holds "2026-12-01T08:34:54Z to 08:34:58Z (closeout comment)" in its read-time column, and its note names that read. A script over S-53, S-58, S-60, S-62, S-103, S-125, S-247, S-248 and S-255 to S-265 lists every timestamp of a note that is not in the column: what remains are creation, event and updated_at times of the source (comments, events, updatedAt), not read times. Three older read times of the same defect form were added to their columns: S-53 gets 2026-12-01T00:09:32Z to 00:09:34Z (Task 4) and 2026-12-01T02:07:20Z (Task 7), S-103 gets 2026-11-29T04:28Z (board fields), S-265 gets 2026-12-01T08:24:54Z (fast-forward, Task 1).
family line-basis:
after: the grep now finds the table head (evidence-moved.md:2167), the three part notes (:2174, :2382, :2832) and the D2 queue records (change-feed.md:723 to :741, :744, :746, :749), and each says the line numbers are those of the D1 draft (sha256 begins 687b1e91, 2406 lines) and that in the current draft (2417 lines) every line after the register section is 11 lines later; the rows are not renumbered.
