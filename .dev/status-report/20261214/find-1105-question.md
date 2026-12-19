# Issue 1105: the runbook trigger-label question

Status: complete. Read-only investigation, nothing was changed anywhere except this file.
Date: 2026-12-14.

## 1 The exact question as the agent asked it

The agent never put the question to the owner as a standalone question. It appeared three times, each time as a side note, which is why nobody wrote it down.

1. Session log of the issue 1105 agent, `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1105/998088cf-cdb4-453f-a0de-d464835eb98d.jsonl`, line 1441, 2026-12-11 18:27 UTC (the agent's status note after the three-way design debate): "The adjudicator also recorded one item for you. The runbook currently tells operators to remove the trigger label from claimed issues. Two of the three advocates want that rewritten, and the third wants your ruling first. I'm carrying it as an open owner decision, not applying it."
2. Same log, line 7931, 2026-12-11 21:55 UTC (final message when the pull request was opened): "The runbook lines that tell operators to remove the trigger label are untouched. They still wait for your ruling."
3. Same log, line 7967, 2026-12-12 01:30 UTC (after the merge): "The runbook trigger-label lines, which still wait for your ruling, were left untouched in the merge."

The actual question text exists only in the agent's working files, not in chat. Both copies are the same text, "Open owner decisions", item 1:
- `/home/coder/workspaces/worktrees/IronClaude/issue-1105/.dev/brainstorms/issue-1105-status-counts/merged-requirements.md`, section 9, line 505
- `/home/coder/workspaces/worktrees/IronClaude/issue-1105/.dev/brainstorms/issue-1105-status-counts/adversarial/adversarial/refactor-plan.md`, line 767

Quote: "Today the runbook tells the operator to remove the trigger label from claimed issues in two places (10.1 exit 4 bullet; section 13, risk R3) and shows the command. Decided (6) says 'the trigger label stays on claimed issues'. Question for the owner: does that decision forbid the operator's manual removal, or only removal by the watcher? Options: (a) apply REQ-M-034 as written (two reviewers); (b) leave the remedy text and add only a pointer that `status` now shows the count and the 80 warning (one reviewer, who notes that the rewrite deletes the only exit-4 remedy). Either way the hand-claim rule (risk R14) stays and no new remedy is invented. Until the owner rules, commit 4 does not touch those lines."

The issue, the pull request and the issue folder (`issue-summary.md`, `next-steps.md`, `result.md`) do not carry the question. The pull request 1314 text says only "The trigger label stays on claimed issues and no label code is added." I found no later ruling in the issue 1105 worktree, the issue, or the pull request. I did not find one in the Coordinator logs either (UNVERIFIED, see section 3).

## 2 The decision restated for a non-technical owner

### Background

Issue 1105 (the request that the issue-watcher's `status` command show how many issues it found, and why issues were skipped) is closed, and pull request 1314 is merged (2026-12-11 21:56 UTC, https://github.com/IronbellyOrg/IronClaude/pull/1314).

The issue watcher is the background program that finds issues carrying the label `issue-watch:trigger` (the "trigger label") that are assigned to its login, and starts an agent for each. It reads at most 100 such issues per cycle. When it finds 100 or more, the cycle ends with exit code 4 (called `truncated`) and it launches nothing. That stops all new work.

Once an issue is claimed, the label stays on it, so claimed issues pile up toward 100. The 80 warning that issue 1105 added shows in `status` when 80 or more labelled issues are found. It is an early signal only.

Your earlier ruling (the "S15 answer" on issue 717, https://github.com/IronbellyOrg/IronClaude/issues/717) says: "the label stays on claimed issues, because the watcher finds an issue by it for its next stage. The warning at 80 labelled issues and a count of skip reasons will be shown in `issue-watch status` (a new issue)." Issue 1105 is that new issue.

The conflict: the runbook (the operator's instruction document) still tells a human to remove the label from claimed issues, which looks like it contradicts "the label stays". The agent did not know whether your ruling forbids a person doing that by hand, or only forbids the watcher doing it automatically. So it left the runbook alone and asked.

### Which runbook lines are affected

File: `/home/coder/workspaces/worktrees/IronClaude/issue-1105/docs/designs/issue-watcher-setup.md` (the 1105 branch, which has the merged change). The line numbers differ in the Coordinator checkout, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-setup.md`, because it has not yet received pull request 1314's added lines (there they are 564, 881 and 888).

- Line 566, section 10.1 (what each exit code means), exit 4 bullet: "`truncated` means 100 or more open issues carry the trigger label and are assigned to the watcher's login. Remove the trigger label from issues that are already claimed (section 13). The `discovery_count` warning appears at 80." (the same bullet continues with an unrelated sentence about `discovery_duplicate`).
- Line 905, section 13 (operating rules), risk R3 bullet: "**Remove the trigger label from issues that are claimed** (risk R3). The watcher reads at most 100 open trigger-labelled issues assigned to its login and ends exit 4 (`truncated`) at 100, so claimed issues that keep the label eventually stop all dispatch. The `discovery_count` warning appears at 80. The command is shown below the list."
- Lines 912 to 916, right below that list: "To remove the trigger label from a claimed issue (42 here):" followed by the command `gh issue edit 42 --repo IronbellyOrg/IronClaude --remove-label issue-watch:trigger`.

Not affected, stays as is in every option: line 904, "Never claim by hand an issue that carries the trigger label" (risk R14, which prevents an issue being worked twice). Its last sentence tells a person to remove the label before working the issue themselves. That is also a manual removal, but on an issue that is not yet claimed.

Already added by the merged pull request and consistent with "label stays": line 886, "The discovery warning ... and the skip counts ... never remove the trigger label from an issue."

### The options

Option (a): rewrite the runbook so claimed issues keep the label (two of the three reviewers).
- Line 566 would say the label stays on claimed issues, `status` shows the count with a warning from 80 as the early signal, and that if exit 4 repeats the operator should report it to you.
- Line 905 would say claimed issues keep the label, that they eventually stop all dispatch at 100, to watch the count in `status`, and that any remedy beyond reporting is the owner's decision.
- The example at line 912 would change to "remove the trigger label from an issue before you claim it by hand (risk R14)" and keep the command.
- Consequence: the runbook matches your ruling word for word. But it removes the only fix an operator has today for exit 4. If the count reaches 100, all dispatch stops until you or someone decides a remedy. The reviewers who proposed it added no replacement remedy on purpose.

Option (b): leave the removal instructions as they are, and only add a pointer that `status` now shows the count and the 80 warning (one reviewer).
- Consequence: the operator keeps a working fix for exit 4 and nothing stops dispatch for long. But the runbook says in two places to remove a label that your ruling says should stay, so it can be read as contradicting you. It also means the label stops being "kept" in practice once an operator follows the runbook.

The question that decides between (a) and (b): did your ruling mean "the watcher must not remove the label itself" (software behaviour), or "nobody removes it from claimed issues, including by hand"? The ruling's own reason ("the watcher finds an issue by it for its next stage") describes software behaviour. One advocate (round 2, "advocate B") argued that this wording is about the watcher only and the contradiction is therefore uncertain. The agent saw no evidence either way.

### My recommendation

Ask the owner one question and decide between (a) and (b) with it:

"Your ruling says the trigger label stays on claimed issues. May an operator still remove it by hand from a claimed issue when the watcher stops with exit 4 (100 labelled issues)?
- Yes: runbook lines 566, 905 and 912 stay as they are (option b), and I add one pointer to the new 80 warning.
- No: I rewrite those three lines as in option (a), and exit 4 then has no operator fix except reporting it to you."

My lean is "Yes, keep the manual removal" (option b). Reasons: (1) the ruling's stated reason is about how the watcher finds issues, not about what a person may do; (2) option (a) deletes the only exit-4 remedy and no replacement exists, so reaching 100 would silently halt all new work with nothing for the operator to do; (3) the 80 warning gives the early signal either way. If the owner wants the label to stay no matter what, then choose (a) but also decide what the remedy for exit 4 is, because (a) alone leaves a gap.

Either choice is a small runbook-only change, one follow-up pull request (docs only, no code). Nothing is urgent as far as I can tell: I did not check how close the watcher is to 100 labelled issues (UNVERIFIED).

## 3 What is UNVERIFIED

- Whether you already ruled on this somewhere after 2026-12-12 (chat, dashboard, Coordinator relay). I searched the 1105 session log, the issue and the pull request. In the Coordinator logs I searched only for messages containing "1105" together with "trigger label" or "runbook" and "ruling", "decide" or "owner"; the one hit was a summary at 2026-12-12 21:10 UTC that lists pull request 1314 and issue 1105 as closed, with no mention of this question. I did not read all Coordinator logs end to end.
- The exact line numbers above are from the issue 1105 worktree as read today; that worktree's HEAD (a merge of pull request 1340) may differ from current `integration`. The debate files quote older numbers (564 and 881), which are the pre-change numbers.
- Whether any other open issue (for example 999 or 775, which the issue 1105 decision text mentions) touches these runbook lines. I did not read them.
- How many labelled issues are actually claimed today and how close the watcher is to 100. Not checked.
- I did not read the full adjudicator output. The characterisation "two of three advocates want it rewritten, one wants a ruling" is taken from the agent's own note (line 1441) and the "Open owner decisions" text, plus the advocates' round files under `/home/coder/workspaces/worktrees/IronClaude/issue-1105/.dev/brainstorms/issue-1105-status-counts/adversarial/adversarial/rounds/` (round-1-advocate-A.md line 59, round-2-advocate-B.md line 85, round-2-advocate-C.md line 100). Those round files suggest the three advocates were not a clean 2 to 1 split on the exact question: advocate A said to send both lines to the owner, advocate B qualified it as a visibility-only rewrite plus an owner question, and advocate C wanted a rewrite.
- One git check of the Coordinator checkout was refused by the session guard, so its line numbers come from a plain file search, not git.
