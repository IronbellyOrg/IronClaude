# Owner answers for issue 1347 (relayed by the coordinator)

Source: orchestration message msg_ab560ef99e43, from the coordinator terminal term_8b3ae757-375e-4bff-8a55-40fcfb1033da, received 2026-12-21 during the brainstorm (Round 2 of the debate). The coordinator's text says the owner typed these in the coordinator's chat on 2026-12-21. Quoted words below are as relayed. This is planning input, not a Ruling and not an approval of any plan.

## Quoted owner words (as relayed)

- "Decision 1: yes, everything belongs in this issue"
- "D2: Yes, include it, issue 725 on Coder should be done as soon as possible"
- "D3: Yes, retire it"
- Follow-up list: "5. yes, join the issue", "6. yes", "7. Yes retire it"

## Meaning given by the coordinator

1. Decision (a) is YES. Everything in the coordinator's 2026-12-21 comment on issue 1347 belongs in this issue: watching open questions, the inbox and open pull requests; a liveness file; a written no-change printing rule; a quiet chat.
2. Decision (b) is YES. The change watcher IS switched on. Coordinator facts, done on 2026-12-21 (as reported, not checked by this agent):
   - The watcher stayed `not_seeded` since 2026-12-15 because its first scan never completed: 14 old finished workers' rows counted as unread, so the baseline was never written.
   - A hand tick with the installed 6.5.0 build seeded it and delivered the first real wake (inbox message msg_a18fd77f4b1d, "[SWEEP-CHANGE] 554d909ba82baca3", 100+ new_row lines "could not determine").
   - The coordinator installed a stage-two crontab line: `engine tick --root /home/coder/workspaces/IronClaude`, every minute, log `/home/coder/.aidev/logs/engine-tick-ironclaude.log`; backup and diff in `/home/coder/.local/state/superclaude/engine/stage2-20261221/`.
   - Design the fix for the seeding block into the plan (old finished workers must not block the first baseline) and add a test.
   - Coder issue 725 (workspace cron line) is done by another worker, not by this plan.
3. Decision (c) is YES. The coordinator's in-chat recurring prompt (its cron 7fb6a11c) is already retired by the coordinator. The plan covers the written contract text, the cutover and the LC4 and LC8 runbook rows.
4. Still plan only: no commit, push or pull request until a plan passes review and `/sc:implement` is sent.

## Effect on the brainstorm

- Requirements that were CONDITIONAL-ON-DECISION-A are now CORE.
- The seed-rule question (X-001, C-004, REQ-A02 / REQ-B01) is no longer "diagnose first and wait for a ruling": a fix is wanted, with a test.
- Live steps (b) and (c) are recorded as done by the coordinator; LC4 and LC8 runbook rows still have to be written from real evidence.
- Facts above that come from the coordinator are UNVERIFIED by this agent until read from disk or the host.
