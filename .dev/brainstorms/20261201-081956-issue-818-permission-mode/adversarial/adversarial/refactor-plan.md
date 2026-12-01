# Refactoring Plan (base: Variant 1, opus architect)

## Overview

- Base variant: `variant-1-opus-architect.md`
- Incorporated from: V2 (delivery default, acceptance home, line-627 reading, retry argv), V3 (record fields, per-session rows, never-prove-default rule, manual checks), invariant probe (INV-001 to INV-018 that need text)
- Planned changes: 16 (RP-01 to RP-16). Rejected changes: 6.
- Overall risk: Low (documentation only; no `src/` or `tests/` change)
- Review status: auto-approved (no `--interactive`)

## Planned Changes

| ID | Change | Source | Target in base | Approach | Rationale (debate or probe evidence) | Risk |
|---|---|---|---|---|---|---|
| RP-01 | Add a verified fact: the worker started by `orca ... worker-start` ran with `--dangerously-skip-permissions`, `CCSESSION_PERMISSIONS` and `CC_CLAUDE_FLAGS` unset (`docs/designs/issue-pipeline-fu1.md:151`, 2026-11-17). So the mode is read for the worker, not for the claim session launched by `orca agent launch --agent claude`. Replace "mode unread" by "worker: bypass at launch (recorded); claim: unread". | INV-001 (HIGH, verified) | Section 2 facts, R-5 | insert | Confirmed against `fu1.md:151`; premise in `accuracy-check.md:17` missed it | Low |
| RP-02 | Keep the Orca-defaults trace out of FU-6: move "trace whether Orca applies default agent arguments" into FU-1 and point `setup.md:628` at FU-1, so re-keying FU-6 to #722 does not postpone it. | INV-002 (HIGH, verified), V1 R-9 | R-9 | restructure | `setup.md:585` needs the mode before enabling; `:628` and `:674` send it to FU-6 | Low |
| RP-03 | Verdict rule: bypass at launch is proven by an exact token `--dangerously-skip-permissions` or `--permission-mode bypassPermissions` on the live `claude` argv, or an in-session indicator; `default` only by an explicit session-bound in-session observation or raw hook `permission_mode: "default"`; never from absent flags, absent `mode=`, hook fallback (`freshness-user-prompt.sh:24`), env, wrapper source, receipt, no prompts. Verdicts: `default`, `bypass (at launch)`, `other: <mode>` (for example acceptEdits, plan), `conflict`, `unobserved`. Exact-token match only (`--allow-dangerously-skip-permissions` is not bypass). | X-001, C-003, INV-009, INV-015, INV-016 | R-1, R-2 | replace | Merge positions of all three advocates | Low |
| RP-04 | Record format: one row per session kind and observation, with session id, timestamp with timezone, launch method (`hand` or `poll`), evidence reference, acceptance reference, verdict. Session kinds: claim, worker, and coordinator when started. The record is written by the agent that runs the live test from what it observed, and the owner gives the go and any acceptance in chat (precedent `fu1.md:149`); the owner does not write a file. Update runbook lines `:266` and `:619` ("You commit the record") to match. | C-004, V3 R-2, INV-003, INV-011 | R-1, R-3 | replace | V1 D-4 was never resolved; MEMORY rule: approvals in chat, never ask the owner to write a file | Medium |
| RP-05 | A `hand` row answers only the hand launch. The issue asks for the poll-launched session, so the record keeps a `poll` row open until the first real cycle after enabling, and says so. | INV-012, INV-013 | R-1 | append | Issue wording: "the session its poll launches"; `setup.md:619` forbids a real poll in the test | Medium |
| RP-06 | No environment reads. Drop M3 and R-4. Align `issue-pipeline-fu1.md:83` precondition a (which still tells the reader to read `/proc/<pid>/environ`) with that, or say the two runbooks differ and why. | V1 Round 2 concession, INV-004 | R-1 M3, R-4 | delete | `ccsession:151` says the environment carries auth tokens; both knobs land on argv | Low |
| RP-07 | Drop the second-approver sentence (`setup.md:629`) and re-key FU-6 in `setup.md:674` and `issue-watcher.md:865` to "after #722 gives agents their own login", without claiming that #722 alone builds actor checks. Note that FU-9 ("when the approver set grows", `:677`, `:868`) has already fired (two built-in logins, `defaults.py:28`). | C-001, X-003, INV-017 | R-7, R-9 | replace | V3 withdrew the flag in Round 2 | Low |
| RP-08 | Rewrite `setup.md:623` ("default, interactive mode") to: the launch carries no permission flag (T10 pins the argv, not the mode); the mode comes from Orca's Claude command, its environment and Claude Code settings; the worker was observed with bypass; the claim is unread. Remove "keeps a human between the session and any write". | R-5, INV-001, INV-010 | R-5 | replace | Contradicted by `fu1.md:151` and `ccsession:159-165` | Low |
| RP-09 | New residual-risk row, id `R19` in `setup.md` section 15.1 (the id also exists in `docs/designs/issue-watcher-status-pipelines.md:68-70` as a different item; say "R19 (this runbook)" or pick the next free id after checking). Fix the heading "R10 to R18" and the sentence "The design accepts these" (`:633`, `:635`): the new row is proposed and awaits the owner. | V1 R-8, INV-005, INV-006 | R-8 | insert | Heading and acceptance claim would otherwise be false | Low |
| RP-10 | Rewrite R13 and R18 mitigations (`setup.md:642`, `:647`) to cite the recorded mode and not to equate `default` with "a human before every write" (default still auto-runs allow-listed tools; `ccsession` adds `--allowedTools=Grep`). | V1 R-10, INV-010 | R-10 | replace | | Low |
| RP-11 | Singular wording to plural: `setup.md:585`, `issue-watcher.md:33` ("the session's permission mode"), and `issue-watcher.md:673` (T10 offered as the mitigation). | INV-018 | R-5 | replace | | Low |
| RP-12 | One acceptance home: `docs/designs/issue-pipeline-fu1.md` (`setup.md:627`). Change `setup.md:626` ("record the acceptance in the live-test record") to point there. The acceptance of 2026-11-14 covers the first test claim only (line 627): later claims, the worker and production launches need their own. | X-002, V2, INV-008 | R-11 | replace | | Low |
| RP-13 | Enable condition (documentation only, no code): a pointer sentence in 14.2 stating that before section 8.6, each session kind needs verdict `default`, or bypass or other mode with acceptance for that kind; `conflict` and `unobserved` give no mode pass. State plainly that the automatic path (`first_run.py:16-17`, `:158-166`) enables without reading the record and that `setup.md:582` and `:707` disagree. Cite the owner's 2026-11-18 decision (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:106-107`: switching on is automatic; the record stays an owner check). Record this as an open owner decision, neither accepted nor fixed here. | C-006, N1, INV-014 | R-11, section 13 | replace | R-11 as a requirement was withdrawn | Medium |
| RP-14 | Manual live-test checks T-12 to T-15 from V3 (all rows of the table, hand launch labelled hand, worker-only evidence never certifies the claim, bypass with first-test-only acceptance is a no-go for later sessions). Remove T-1 to T-11 (they tested the withdrawn warning). | V3 | section 6 | replace | | Low |
| RP-15 | Delivery route stays an owner decision (C-007). Default recommendation: one coherent docs-only edit under #818 so the false "interactive" claim and the dead prohibition go together (V3, and V2's own exception for 623, R13, R18 and R19); tracking of the live observation under #823 must not imply it happened. | C-007, INV-024 | D-3 | replace | V2 split would leave `:629` standing | Low |
| RP-16 | Evidence table: merge V1 F-rows with V3 E-rows, each with file:line, plus the corrected facts: `retry_argv` is 14 elements (`launch.py:169-182`); `GOVERNED_LEVELS_ALLOWED` at `launch.py:49`; the record file never existed; the comment `check-config` warning also lives in `first_run.py:242-245`. | S-001, V2, V3 | section 2 | restructure | | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Reason rejected |
|---|---|---|
| C-001 / C-002 | V3: `warning: multiple_approvers_before_fu6` in `check-config` plus a `test_cli.py` change | V3 withdrew it in Round 2 (fires on normal multi-id config, never reaches the automatic path, dead deadline) |
| C-006 | V1 R-11: runbook gate on `enabled: true` as a requirement | Withdrawn by V1: it binds only the hand path (`first_run.py` enables without it) |
| C-003 | V1 M3: read `/proc/<pid>/environ` | Secrets in the environment; both knobs land on argv |
| C-003 | V2: process args and env as the primary proof | Cannot prove `default` (settings, `--settings` file) |
| C-003 | V3 R-1: in-session indicator only, as the sole evidence | Too narrow: a positively identified bypass flag on live argv is sufficient bypass-at-launch evidence |
| C-007 | V2 split route (some edits now, some in #823) | Would leave the dead prohibition standing; kept as an option for the owner |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| RP-04, RP-05, RP-13 | Medium | Wording of owner-process rules; touches a decision of 2026-11-18 | Revert the paragraph |
| all others | Low | Documentation text only | `git revert` of the doc edit |

## Open decisions carried to the owner (not decided by this plan)

1. Delivery route: one edit under #818, or fold into #823 (C-007, RP-15).
2. Does a settings-only `bypassPermissions` entry prove bypass, or only support it (C-003 sub-point)? Default in this plan: supporting evidence only; the live argv or the in-session indicator decides.
3. The automatic path enables without the record: accept in writing, or a separate code issue (RP-13).
4. Acceptance for later claims, the worker and production launches (RP-12).

## Review Status

auto-approved (non-interactive run)
