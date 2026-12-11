c9d49a383288f8b821f3c4582ef75709a371755e
Review one task for spec compliance.

Task brief: ## Task 4: Apply the non-frozen wording fixes and write the owner hold file

Covers: REQ-1081002

Depends on: Task 2, Task 3

Apply to `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` every item marked `wording fix` in `./artifacts/reread-gaps.md` and `./artifacts/reread-corrections.md`, one edit per fix, each with its exact before text. A fix may fall in a change-log line (the Task 11 re-read can produce such fixes); it is allowed there, because the change-log lines sit after the frozen P5 lines. Add, directly before the heading `### Not fully re-read` of the end section, a new block `#### Follow-up of issue 1081 (2026-12-11)` with the sentence that all edits below are wording or evidence edits and that no frozen line was changed, then one line per edit made here, naming the entry, row or change-log line it changed (a change-log line is named by its first words). Write `./artifacts/owner-hold.md` with: every item marked `held for owner` (the line, the proposed change, the evidence), the list of items that were confirmed, and a field `Owner confirmation:` left empty. When there is no fix and nothing held, the new block still states that, and the file says so.

Acceptance criteria:
- Every `wording fix` of the two finding files is applied or is carried into `./artifacts/owner-hold.md` with a reason; the count applied plus the count held equals the count of fixes in the two files.
- Re-extracting the frozen lines and blocks the way Task 2 did and comparing them with `./artifacts/frozen-lines-before.txt` and `./artifacts/frozen-blocks-before.txt` (`diff`) prints nothing.
- The new block exists once, before `### Not fully re-read`, and no text in the document or in the artifacts says that a person has confirmed the re-read; `Owner confirmation:` in `./artifacts/owner-hold.md` is empty.

AC ids (one per acceptance bullet, in order):
T4.AC1: Every `wording fix` of the two finding files is applied or is carried into `./artifacts/owner-hold.md` with a reason; the count applied plus the count held equals the count of fixes in the two files.
T4.AC2: Re-extracting the frozen lines and blocks the way Task 2 did and comparing them with `./artifacts/frozen-lines-before.txt` and `./artifacts/frozen-blocks-before.txt` (`diff`) prints nothing.
T4.AC3: The new block exists once, before `### Not fully re-read`, and no text in the document or in the artifacts says that a person has confirmed the re-read; `Owner confirmation:` in `./artifacts/owner-hold.md` is empty.
Global constraints: ## Constraints

- The document is `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, taken as it stands in this checkout. It already holds Clay's answers to all 18 slots (decision log P4, pull request 1106), so the issue text that calls the slots open is out of date.
- Frozen lines are defined at line level, and Task 2 saves them before any edit. In the 18 gap entries (headings `### Gap 1:` to `### Gap 18:`) a line is frozen when it starts with `**coverage**:`, `**state**:`, `**owner decision**:` or `decided cover:`, or when it is a claim-table row (it starts with `| G` followed by the gap number, `.c` and the claim number, for example `| G14.c1 |`). Also frozen: the header line that starts with `status:`, and the whole block from the heading `### P2: approval record` down to the line before the heading `### Change log` (the P2 approval, the P4 decision log and the P5 lines). A wording fix is never made in the same pull request as a change to a frozen line. A change that would alter a frozen line goes into `./artifacts/owner-hold.md` and not into the document.
- The confirmation by a person is the owner's. This plan prepares the evidence and applies wording fixes; no file written by it may say that a person has confirmed anything, and the `Owner confirmation:` field of `./artifacts/owner-hold.md` stays empty.
- Reads of GitHub use only the read-only commands `gh issue view` (it also reads a pull request by its number), `gh pr view` and `gh pr diff` (the session's launch guard blocks the raw `gh` endpoint form), on the IronbellyOrg repositories IronClaude, Coder, IronOrca and IronFlow, with `--repo IronbellyOrg/<repo>` on every call. The field `stateReason` exists only for `gh issue view --json`; `gh pr view --json` has no such field. Nothing is posted to an issue, a label, a Project field or a pull request, and no owner slot is answered.
- The scripts of the archived package are edited only by adding comment lines; they are never run, because they read a draft that was never committed.
- No product code under `src/` or `tests/` changes. The pins are the commits named in the document header: `44e877319` (baseline), `02076ed80ce47ac078d15bfacec47827b6722953` (pin 1), `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (pin 2) and `0a1a8f8dece935a2d071914b24cad916824b8c7f` (the tip the post-pin counts are made at). All four exist in this checkout.
- Line numbers in the feed (`artifacts/change-feed.md`), the change log and the review records of the revision package are line numbers of the old draft, not of the document (offsets of 12 and 41 were found); every edit named by them is located in the document by its text.
- Reading is bounded by what each task names. An item that is not read is left listed with the reason, and that is an allowed outcome.
Start sha: c9d49a383288f8b821f3c4582ef75709a371755e
Diff against the start snapshot: 
diff --git a/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md b/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md
index 97ba196ae..4e09dc14a 100644
--- a/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md
+++ b/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md
@@ -3544,4 +3544,12 @@ What was compared and how. Task 2 of the first plan's re-check pass (the feed re
 No coverage verdict was changed by a line of this log unless the line names the entry and the claim ID it changed. Checked in the feed by reading the 58 `change` and `fast-forward` records whose entries field contains `coverage` or `claim` (`awk -F' \| '` over `./artifacts/change-feed.md`, substring, case-sensitive, limit none, count 58, total 851, 2026-12-02T05:40:53Z; 55 of them are in feed lines 1 to 1246) and the `queue` records for the summary (feed lines 474, 530, 572, 635, 683, 719, 898, 1005, 1071, 1125 and 1236, which state each gap roll-up as unchanged at the time): up to feed line 1246 no line changes the coverage word of a gap entry. Task 10 changed three coverage words, all in the gap 13 entry and all because #1013 (S-269) is cover for G13.c2 and, for the cap only, G13.c3, and each of these lines says `VERDICT CHANGE` and names the claim: L1291 (the roll-up of gap 13, `not at all` to `partly`), L1292 (G13.c2, `not at all` to `fully`) and L1293 (G13.c3, `not at all` to `partly`); L1257 carries the same change into the summary row of gap 13. Of the three candidates that line 1236 left for Task 10, G13.c2 and G13.c3 are those changes, and G16.c2 keeps `not at all` (L594, L1309; the step H5 of the Handoff duty is rule text and no cover); L1315 (gap 17) keeps `partly`. The records of Task 11 change no coverage word. Two claim-level coverage words changed before that, both from `partly` to `n/a` (premise stale, the claim leaves the roll-up), and both lines name the entry, the claim and the change: L333 (gap 3, G3.c3) and L386 (gap 10, G10.c1). L696 (gap 18, G18.c5) rewrites the note after `fully` and keeps the word.
 
+#### Follow-up of issue 1081 (2026-12-11)
+
+All edits recorded in this block are wording or evidence edits, and no verdict, state, owner or slot (no frozen line) was changed. The re-read of gaps 13, 14, 16 and 17 and of the three corrections that no independent reviewer re-read was made by an agent and is not the confirmation of a person; that confirmation is open and belongs to the owner.
+
+- Re-read of the edits that Task 10 of the first plan made in gaps 13, 14, 16 and 17 (33 edit rows, log lines L1288 to L1320, read as 38 clause-level outcomes): 31 confirmed against their sources, 7 board-field clauses not read (the commands for project fields were not allowed), no wording fix and no item held; 10 of the confirmed edits sit on frozen lines (the verdict words stay the owner's to confirm; they are listed in the owner hold file of the work package).
+- Re-read of the three script-only corrections (the "line 1361 of pin 1" sentence of S-125, the read-time cells of S-125 and S-27, and the 15 rebuilt change-log lines with L433 and the scan sentence): all confirmed, no wording fix. The time 05:40:53Z of the scan sentence and the real read times of 2026-11-29 could not be measured again.
+- Edits made by this block: none to the gap entries or to the change-log lines; this block itself is the only addition of this step.
+
 ### Not fully re-read
 

NEW FILE (untracked, not in the start snapshot): .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031839/artifacts/owner-hold.md
1	# Owner hold file (issue 1081)
2	
3	Written by Task 4. Sections appended by later tasks keep the earlier ones unchanged. Everything here is for the owner; nothing here says a person has confirmed anything.
4	
5	## 1. Items held for the owner (a change to a frozen line)
6	
7	None. The re-read of the Task 10 edits (`./artifacts/reread-gaps.md`) and of the three script-only corrections (`./artifacts/reread-corrections.md`) found no item that needs a change to a frozen line and no wording fix.
8	
9	## 2. Frozen-line edits that were read and found supported (the verdict words stay the owner's to confirm)
10	
11	Ten edits of Task 10 of the archived revision package sit on frozen lines (a coverage, state, owner-decision or decided-cover line, or a claim-table row). Each was read against its source and the source supports the edited sentence, so no change is proposed. They are listed so the owner can confirm or reverse them; the verdict words themselves are the owner's. Details: `./artifacts/reread-gaps.md`.
12	
13	- Gap 13: items 13.4, 13.5, 13.6, 13.9 (among them the coverage words changed by the lines L1291, L1292 and L1293 of the document's change log, each marked `VERDICT CHANGE`: the roll-up of gap 13 `not at all` to `partly`, G13.c2 `not at all` to `fully`, G13.c3 `not at all` to `partly`, all because #1013 is cover for the cap).
14	- Gap 14: items 14.1, 14.5.
15	- Gap 16: items 16.2, 16.3, 16.5.
16	- Gap 17: item 17.1.
17	
18	## 3. Items confirmed (no change needed)
19	
20	- Gaps 13, 14, 16 and 17: 31 clause-level outcomes confirmed (14, 4, 8 and 5), in `./artifacts/reread-gaps.md`.
21	- The three script-only corrections: the "line 1361 of pin 1" sentence of S-125 (19 `@@` headers, the last `@@ -1199,0 +1359,3 @@`), the read-time cells of S-125 and S-27, and the 15 rebuilt change-log lines with L433 and the scan sentence, all confirmed in `./artifacts/reread-corrections.md`.
22	
23	## 4. Items not read
24	
25	- 7 board-field clauses (Status, Iteration, Pipeline) of gaps 13, 14, 16 and 17: reading project fields was not an allowed command (13.8b, 14.1b, 14.3, 14.4b, 14.5b, 17.2, 17.3b of `./artifacts/reread-gaps.md`).
26	- The time 05:40:53Z of the scan sentence and the "starts at the changed words" rule rest on `open-findings-t11.md` alone; the real read times of 2026-11-29 cannot be measured again.
27	- Later events after the document's last read: #818 closed 2026-12-03 and #753 closed 2026-12-08; the document's sentences are dated "at pin 2" and stay true as dated.
28	
29	## 5. A typo noticed, not changed
30	
31	The words "at the pin pin 1" occur in the change-log lines L363, L433 and L533. They are not frozen lines and no finding file marks them as a wording fix, so this plan leaves them; a later pass may change them to "at pin 1".
32	
33	Owner confirmation:

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
