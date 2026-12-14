Follow-up of issue 1078 (confirmation channels; PR 1318 is merged), ordered by the owner on 2026-12-13: fix the two follow-ups below in this worktree, then open one pull request. (1) Table E in docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (around line 911): its "Lifting" row still requires a matching ledger state before resume and has no "Ruling relayed" state, which contradicts the updated decision row (Augment review thread on PR 1318, low severity). Bring Table E in line with src/superclaude/core/WORKER-CONTRACT.md as it stands on integration; note the owner restored the route that sends the person to run /sc:implement in their own session, so check the "Check (7)" row against the contract before changing it. (2) Governed issue-pipeline work agents (started by the coordinator for a claim, with no Command: brief) get no route for a relayed Ruling; PR 1318 body line 46 lists this as a follow-up. Add that route in the worker contract and wherever the governed launch prompt or the relay rules need it, with pin tests like tests/skills/test_confirmation_channels.py. Read PR 1318 (gh pr view 1318 --repo IronbellyOrg/IronClaude) and issue 1078 first. Plan with /sc:workflow at standard depth, run /sc:implement on the plan, then open the pull request with /sc:pr-submit --monitor 3 against integration, body "Refs #1078". Never pass --repo other than IronbellyOrg/IronClaude, never stage .claude/ paths. If a real decision for the owner comes up, stop and say DECISION NEEDED: with options.

Flags: --depth standard.
Worktree: /home/coder/workspaces/worktrees/IronClaude/issue-1078-fu, branch ironbelly/issue-1078-fu, based on origin/integration.

## Review findings the new plan must fix (regeneration, from the reflect review pre-followUpOfIssue1-20261213045944 of the first plan TASK-WF-followUpOfIssue1-20261213-045342)

The first plan was reviewed by two independent reviewers (a haiku-class and an opus-class one), a debate between advocates and a final evidence check. It failed with five blocking findings. The new plan must fix each; the full review is `.dev/reflect/pre-followUpOfIssue1-20261213045944/REPORT.md` and `.dev/reflect/pre-followUpOfIssue1-20261213045944/adversarial/merged-reviewer-findings.md`.

- R-1 (F-1): the first plan left line 59 of `src/superclaude/core/WORKER-CONTRACT.md` ("A Ruling halt is never asked ... reported blocked whatever the policy line says") and the governed brief head `On a blocked gate: report blocked` (`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:21`) as they are, while telling a governed work agent to ask for a Ruling. The new plan must qualify line 59 inside its existing line so a governed work agent asks once through its own `ask`, keep the pinned words `(a Ruling halt is never asked)` of the Relay limit line, and add an acceptance bullet.
- R-2 (F-2): the first plan told the executor to write phrases that `tests/skills/test_confirmation_channels.py` pins once per line (`never counts` on the Relay limit line, `the exact scope, the date and the relaying coordinator's name` and the `--unattended` sentence on the Recording line); its negative check removes only the first occurrence, so a repeat breaks it. The new plan must list the pinned phrases, forbid repeating them on those lines, and not claim a test passes that its own wording breaks.
- R-3 (F-3): the first plan's launch-prompt paragraph accepted a Ruling only from the coordinator's relay and said typed text never counts, which refuses the person's own chat Ruling in the agent's session (clause (a) of WC-3, `qa.md:248`), and it had no branch for a session with no `ask`. The new plan's paragraph must keep clause (a), count a relay only as the reply to the agent's own `ask`, and add the marker-line branch.
- R-4 (F-4): the first plan required one status body to start with both `ack <message_id> refused` (WC-12, `WORKER-CONTRACT.md:70`, pinned in `tests/skills/test_worker_contract.py`) and `relay record refused:`. The new plan must make the refusal two lines (the WC-12 ack first, then a line that starts `relay record refused:`) and keep the freeze section's exact two uses of `relay record refused:`.
- R-5 (F-5): `tests/skills/test_issue_protocol.py` pins `templates/launch-prompt.md` by a whole-file sha256 (`STAGE_TEXT_PINS`), so any edit of that template changes the digest; the first plan did not let that test change. The new plan must add that test file, re-take the digest after the last template edit (the card-moving text stays unchanged), and widen its file list and acceptance.

## Defects of the first plan the new plan must not repeat (Medium and Note findings that counted toward the route)

- The coordinator's answer-and-ack fallback (`WORKER-CONTRACT.md:181` and `:183`, A1b and A3) types a copy of every reply into an idle terminal; a plan that says the coordinator never types the relay must carve the exception into that fallback.
- A freeze sentence that says the freeze stays after the Ruling is recorded contradicts the freeze definition (`WORKER-CONTRACT.md:343`) and item 2 (`:349`), which lift it on the recorded hand-back.
- A governed state needs a failure path: what the coordinator does when clause (c), the Run binding or condition (5) or (6) fails while the agent waits in `ask`; what the agent does after a refusal; a guard that the ask is still open and the agent is the same live Dispatch; and a reply that names only some of several halted tasks.
- Conditions (2) to (4) of the freeze procedure, the reuse of an eligible Ruling already after the latest `halt`, the malformed or conflicting record rule and the already-`complete` rule (`WORKER-CONTRACT.md:351`) need an owner before the agent appends.
- An acceptance check must be one that can fail for the right reason: `git diff --stat` cannot show which rows of a document changed.
- A pin helper that routes a piece by its string alone cannot scope two uses of one piece; each new pinned piece must occur once in its own line or section.
- The new paragraph is rendered at every level; at level `worktree` the template says the agent runs no implement step itself, so say that the instruction that started `/sc:implement` in the session also covers the resume.

The pull request, the order of the work and the owner's rules in the paragraph above this section are unchanged.

## Revision 1

- Replaces package: TASK-WF-followUpOfIssue1-20261213-054337 (archived under .dev/tasks/archive/TASK-WF-followUpOfIssue1-20261213-054337/)
- Review report: .dev/reflect/pre-followUpOfIssue1b-20261213054625/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-followUpOfIssue1-20261214-130527 (archived under .dev/tasks/archive/TASK-WF-followUpOfIssue1-20261214-130527/)
- Review report: .dev/reflect/re-review-followUpOfIssue1-c1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-followUpOfIssue1-20261214-132205 (archived under .dev/tasks/archive/TASK-WF-followUpOfIssue1-20261214-132205/)
- Review report: .dev/reflect/re-review-followUpOfIssue1-c2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
