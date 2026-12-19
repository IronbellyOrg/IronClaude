# Description given to /sc:issue --create

Asks from Terminals with no Orca Dispatch fail to reach coordinator (mode: bug)

Owner request (2026-12-01, in chat): create an issue with all context from this session, then spawn a sub-agent to run /sc:brainstorm on the best way to make sure asks from these terminals either reach the coordinator or are seen and relayed by the coordinator to the user, together with a test suite that does real paid tests to validate it. When the brainstorm is complete, post its output to the issue itself.

## What happened (coordinator's own account, 2026-12-01)

The coordinator (COORD-IronClaude, Run run_194a4f5c4a71) did not pass on issue 949's ask to the owner. The ask was the last lines of the 949 worker's screen: "My recommendation: keep going as planned. Yes: I commit the merge once the tests finish... No: you tell me to stop before the push and nothing is published." The coordinator read it, summarised the findings, and treated that line as already covered by the owner's pull request grant. It never wrote it to the owner as a question. That was a failure to relay.

The deeper cause: workers the coordinator starts by typing a task into their terminal (after a handoff, or after a plan stage whose Dispatch has ended) have no Orca Dispatch, so their asks cannot reach the coordinator's inbox. The coordinator's inbox monitor and its Orca wait only see Orca messages, so no tool of the coordinator caught an ask that exists only on a screen.

## Observed cases in this session

1. Issue 942 worker (terminal term_6f6e45d3-7b50-4bfe-9fe3-c5335107abf9): its plan approval ask failed. `orca orchestration ask` returned `dispatch_inactive`: it needs an active supervised Dispatch, and the task had arrived as a pasted message, not a Dispatch. The worker did not retry and sent no worker_done. The owner decision (A, B or C on a plan with one open finding) sat on the worker's screen for about 2 hours before the coordinator read the screen.
2. Issue 949 worker (term_8f3a0ca6-20f8-4afb-9d16-75e5eb6ded88): after the owner approved a repair, its `worker_done` and an escalation message both failed with "no active dispatch" (the dispatch ctx_2e4029e31524 was already settled). The implement refusal (E-MANAGED-REVIEW-FAIL) and its three options reached the coordinator only because it read the screen.
3. Issue 949 session, 2026-12-01 05:27: the `/sc:pr-submit` run stopped at an interactive selection prompt (Push merge? 1. Yes, push (Recommended) 2. No, stop here 3. Type something 4. Chat about this). This is a terminal UI selection, not an Orca message, so no inbox or wait could see it. The coordinator relayed it only after the owner asked why an earlier ask was missed.
4. Issue 468 worker: earlier in the session answers the coordinator sent with `orca orchestration reply` were not read, because an idle worker does not read its inbox; the coordinator had to type the answer into the terminal. The worker's `ask` also times out after about 590 seconds and the turn can end with replies unread.
5. Claude Code grey prompt suggestions (issue 942) make a screen read ambiguous: a suggestion, the startup placeholder and typed text all read as plain `❯ <text>`. A screen based fix must not treat that text as an ask or as an answer. Examples seen in this session: "merge the pull request", "(a) clear the FAIL lines and rebind the hash".
6. `orca orchestration worker-start --terminal` reported `start_unknown` for terminal-reuse starts although the workers ran; the adoption rows stayed uncertain and no Dispatch was bound.

## Why it matters

The owner's rule is that every approval, go and ruling is given in chat or by dashboard, and that the coordinator never stops polling. An ask that never reaches the owner stalls a worker for hours (942, 949) or lets the coordinator answer on the owner's behalf by assumption. The WORKER-CONTRACT assumes every worker has an active Dispatch and uses `ask` for questions; workers started by typing a task break that assumption.

## Workaround in use now (not a fix)

A coordinator side screen watcher (/tmp/screen-ask-watch.sh, a Monitor, 30 minute lifetime, 4 hard coded terminals) reads each idle worker terminal every 60 seconds and reports a line when it sees "My recommendation", "RECOMMENDED ACTION" or a "Yes:/No:" choice that it has not shown before. It covers only text asks, not interactive selection prompts, and it repeats nothing. It is a stopgap, not a design.

## What to find out and build

- The best way to make sure asks from terminals with no Orca Dispatch reach the coordinator, or that the coordinator sees them and relays them to the owner. Candidates to weigh, not decide here: always starting workers as Orca Dispatches (so `ask` works), a Dispatch created per typed task, a screen watcher built into the coordinator loop (idle worker plus recommendation or selection prompt), a worker side relay file read by the sweep, and the Stop hook of issue 950 (its cap_reached row and sweep read).
- A test suite with real, paid runs that proves the chosen way: a worker with no Dispatch asks a question, a worker with a selection prompt stops, a worker with a grey suggestion only; the coordinator must show the owner each real ask within a stated time and must not show a suggestion as an ask.
- Related issues: 942 (grey suggestion), 950 (Stop hook for workers), 788 (worker start and records, uncertain outcomes), 793 (coordinator playbook for unsticking workers and answering questions), 409 (dashboard to manage orchestration), 716 (coordinator umbrella), 770 and 772 (watcher hand off), 468 (orchestration check noise).
