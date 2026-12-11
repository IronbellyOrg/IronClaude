# Issue 1081: what you are being asked to confirm, in plain words

This page replaces, for your purposes, the technical file `/home/coder/workspaces/worktrees/IronClaude/issue-1081/.dev/tasks/done/TASK-WF-issueSummary-20261211-031839/artifacts/owner-hold.md`. Nothing here needs any earlier knowledge. **Status: answered.** The owner answered in chat on 2026-12-11: A-1 (all 10 edits approved and confirmed), B-1 (leave the document as dated), and yes to the small follow-up pull request (pull request 1299), with the typo left alone. The questions below are kept as the record of what was asked. The owner's words are recorded in the last paragraph of `owner-hold.md` in this folder.

## 1. The background, from the beginning

**The program.** Your team built a program called the issue watcher. It looks at the GitHub issues assigned to you. When an issue has been approved, it starts an AI worker on it without a person passing the issue along.

**The planning issue.** Issue 761 (closed on 2026-12-03) asked a planner to list 18 weak spots ("gaps") in the watcher plan and to say, for each one, whether any existing or planned work already deals with it.

**The document.** The planner's answer is one long file, 3,645 lines: `/home/coder/workspaces/worktrees/IronClaude/issue-1081/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`. For every gap it records two kinds of words:
- A coverage word: `fully`, `partly` or `not at all`. It says how much of the gap other work already deals with.
- A state word, such as `decided`, `planned-scheduled` or `built`. It says how far that other work has got.

**Frozen lines.** You approved the document on one exact version. The coverage words, the state words, the named owners and the answers to your 18 questions on that version are "frozen". Changing one of them needs your word.

**Why issue 1081 exists.** Pull request 1079 added the document, and its automatic review left a few items open. Issue 1081 collects them. The work on it is merged (pull request 1293). The one thing left is a person reading and confirming some edits. That person is you.

## 2. What you are asked to do

An earlier worker made edits to four of the 18 gaps (13, 14, 16 and 17) outside the job it had been given. The workers who owned those parts never re-read the edits. The issue says a person must confirm them or fix them. An AI agent has already read each edit against its sources and found it supported. It has no authority to confirm for you, which is why your word is needed.

There are two questions, in order.

### Question A: do you confirm the 10 edits to the frozen lines?

The agent found every one of them supported. For each, the question is "do you accept this?".

**Gap 13, "The watcher starts too few workers per day"**
The watcher had a daily limit of 6 launches. Issue 1013 (closed 2026-12-01) raised it to 50. Four edits record that:
1. The overall coverage word for gap 13 was changed from `not at all` to `partly`, because issue 1013 now deals with the daily limit.
2. The row about the daily limit itself was changed from `not at all` to `fully`. Its state word is `decided`: the decision was made but not yet in the code at the document's second snapshot (2026-12-01 08:20 UTC). It was merged into the code later that day (pull request 1015), so this is now true in the code as well.
3. The row about how many launches a busy week needs was changed from `not at all` to `partly`. Issue 1013 raises the limit but sets no measurement and keeps the limit of one launch per cycle.
4. The state line was updated to say the same, dated as of the snapshot the document was written against.

These are the only 3 real changes of a coverage word. The document marks them itself as verdict changes. The agent checked that each follows from the document's own counting rule.

**Gap 14, "Only repositories of the IronbellyOrg organization are watched by default"**
5. A sentence was added saying that issue 816 (the alert after three bad cycles) was later closed as completed, and that no state word is raised because of it.
6. A matching note was added to the state line.

**Gap 16, "A dead coordinator may not be restarted"**
(The coordinator is the program that supervises the workers.)
7. to 9. Three sentences were added saying a clean-up step in the coordinator's written rules closes the terminal tab left over from a worker's claim step only while a live coordinator reads the hand-over note. It does not help when the coordinator is dead. So the document's words (`not at all` for separating those tabs) stand.

**Gap 17, "The shared login can approve its own work"**
10. A sentence was added saying that one open disagreement still caps this gap at `partly`, and that the counting rule gives `partly` either way. No coverage word changed.

Your options:
- **A-1, confirm all 10.** The edits stay as they are, and this part of the issue is done.
- **A-2, confirm some, reverse others.** Tell me which numbers (1 to 10) to reverse, and I make a new pull request that undoes them.
- **A-3, hold.** Nothing changes. The issue stays open.

My recommendation: A-1. The agent read each against its source and found no error. The three verdict changes (edits 1 to 3) are the only ones with real weight, and they match the document's own rule.

### Question B: do you want the document brought up to date with what changed after its snapshot?

The document describes the code and the issues as of 2026-12-02. Since then eight things changed that touch lines you froze. **Nothing has been written into the document for any of them.** The frozen lines are true as dated, but a reader of today's code sees differences:

1. **The daily limit is now 50** in the code. The document quotes 6 as of its snapshot.
2. **The alert after three bad cycles is built.** The document lists it as planned. It sends nothing anywhere yet: the alert only makes the status command report a failure.
3. **The clean-up after a merge is now in the coordinator's written rules, but switched off.** It stays off until an approval called A5 is given. The document quotes the old rule "for a person only".
4. to 6. These are the three pull requests behind items 3, 1 and 2 (pull requests 1012, 1015 and 1031). They moved lines the frozen rows point at and rewrote some quoted text.
7. **Issue 790 is closed.** Pull requests 1017 and 1029 built its launch-prompt work. The frozen rows that cite that file now point at lines that moved.
8. **Pull request 1027 rewrote the setup guide** lines that gaps 17 and 18 name. The agent found nothing in it that contradicts a frozen word.

Your options:
- **B-1, leave the document as dated.** It is a snapshot record, so old facts are not wrong in it. The facts above stay only in the technical file.
- **B-2, update it.** Someone adds a dated "since the snapshot" note to each affected line, without touching any frozen word. That is a new pull request and needs your go.

My recommendation: B-1 for now, because changing a frozen line needs your word anyway and nobody is relying on these lines today.

## 3. What the agent could not check

- Seven clauses about the planning board (columns such as Status and Iteration) were not read. The agent was not allowed to read the board.
- One time stamp in a change-log line (05:40:53Z) cannot be measured again.
- The code behind pull requests 1012, 1015 and 1031 was read only where the document points at it, not line by line.

## 4. Things I should have told you, or have not finished

(Status after the owner's answer: the first two items below are done in pull request 1299; the typo stays.)

- **Facts not added.** Your instruction for this story said to add four later facts to gaps 16 and 17 as plain list lines: the Coder issue 531 was filed, issue 753 was merged, issue 900 is in the code, and issue 1138 was filed. They are not in the document, and I did not say so earlier. I can add them in a small new pull request.
- **An open review comment.** The Augment review left one Medium comment that was never answered: the document counts "Coder pull request 526" in its list of 177 numbers without a row, although a row for it already exists. The comment is still open and the pull request was merged anyway. I can fix the count in the same new pull request.
- **A typo.** "at the pin pin 1" appears in three change-log lines. It was left alone on purpose.

## 5. If you want one answer

Reply in chat with, for example: **A-1, B-1, and yes to the small pull request in section 4.** Then I open it, and when it is merged you can close issue 1081.
- Without the small pull request, the issue can still be closed after A-1, but the open review comment and the four missing facts stay as they are.
