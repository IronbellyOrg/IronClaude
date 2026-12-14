# Execution-locus card (derived 2026-12-12T01:27:00Z)

PRINT-SITE: the worker session's refusal message in the issue-1009 worktree on 2026-12-02 (copied from the issue: a worker halted for a Ruling (`E-HALT-QA` / `E-NO-RULING`) refused the owner's approval because "a coordinator's reply or relay of a message" is not acceptance); the transcript itself is in another worktree and was not read.
RUN-SITE: unknown @ the worker's Claude session, which reads `~/.claude/WORKER-CONTRACT.md` (WC-3) and `~/.claude/skills/sc-implement-protocol/refs/{ledger,qa}.md`; no process emits the refusal, the model applies the rule text. The text that produced it (pre-PR-1227 `WORKER-CONTRACT.md` line 60 and `ledger.md` line 68) is not present at HEAD, so no `file:line` producer survives.
SAME-ENV: unknown
OBSERVE-VIA: artifact-file
