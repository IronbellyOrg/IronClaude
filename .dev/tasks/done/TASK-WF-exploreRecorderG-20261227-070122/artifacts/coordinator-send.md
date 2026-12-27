# Record of the sends to the coordinator (Task 3, last acceptance criterion)

Transcribed by the worker from the output of the two send commands on 2026-12-27; not captured by the evidence tool. Both were orchestration status messages from `term_5466d9eb-492f-4327-9d9b-68abc483767c` to `term_c4933f4a-86ed-4d42-aae2-bd9709accf25`. No pass rule was frozen before or after.

Both results said the message was queued until the coordinator's session settles at its prompt. That shows it was stored, not that it was read.

## 1. msg_4f5c4f1cee8d (exit code 0), proposed rule and gap per token kind

> 1666 part 02, proposed pass rule, sent before any freeze (nothing frozen, no rule in effect; its review is still running).
> RULE: per session, model and token kind: recorder sum R must equal the sum F of every saved reply id (main and helper files, each once, last line) and must not exceed the client running total T; exact, no tolerance; T minus R is reported and never passes or fails; T=0 means R=0; no running total means not checked.
> GAP (recorder short of client) new input / cached read / cache write / output: A 490ea005: 0/0/0/0. B 33970e3d: 991 (0.38%) / 258,048 (1.43%) / 0 / 45 (0.08%). C 34b1a79e: 62 (1.83%) / 4,086,560 (2.04%) / 13,518 (0.07%) / 11,519 (0.37%). All unexplained.
> Q1 (check per token kind; rule if 1% cannot be met): recommend per kind and this rule, because 1% was not met. It drops any limit on the shortfall. Q2 (freeze order): recommend confirm, freeze only after Q1 is answered.
> Limits: three sessions from one folder; F was not computed separately from R here.
> File: /home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md

## 2. msg_0c5ec3e6ad9f (exit code 0), clarification after review

> 1666 part 02, clarification of the proposed rule in msg_4f5c4f1cee8d (nothing else changes; gaps unchanged): "per model" means the requested model name; R is the main_plus_helpers figure and T the total figure of the recorder totals_check row for the session. Nothing frozen.
