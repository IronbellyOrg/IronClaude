---
issue: 818 (watcher W10, follow-up FU-6)
kind: requirements spec (documentation change only)
base: variant-1-opus-architect.md
merged: 2026-12-01
verified_against: working tree of /home/coder/workspaces/worktrees/IronClaude/issue-818 at 6cc2e8291, 2026-12-01
---

<!-- Merged requirements spec. Base: adversarial/variant-1-opus-architect.md (Variant 1, opus architect). Plan: adversarial/refactor-plan.md (RP-01 to RP-16, auto-approved). Other sources: variant-2-sonnet-refactorer.md, variant-3-haiku-qa.md, invariant-probe.md, round2-advocate-2.md. Merge date: 2026-12-01. Every file:line below was re-read in the working tree on 2026-12-01. No owner approval is recorded in this document. -->

# Spec: permission mode of the launched sessions, and the second-approver rule (issue 818)

## 1. Summary

<!-- Source: Base (original), modified per RP-01, RP-03, RP-04, RP-05, RP-07, RP-13 -->

- **Mode record.** The live-test record `docs/designs/issue-watcher-live-test.md` gets a permission-mode table: one row per session kind (claim, worker, and coordinator when started) and per observation, each with a verdict from a fixed rule (R-1, R-2). The agent that runs the live test writes the rows from what it observed; the owner gives the go and any acceptance in chat and writes no file (R-3). The worker is already observed: `docs/designs/issue-pipeline-fu1.md:151` records `--dangerously-skip-permissions` on its argv on 2026-11-17, so the worker's verdict is `bypass (at launch)`; the claim session's mode is still unread (R-5). A hand-launch row does not answer the poll-launched session the issue names; the poll row stays open until the first real cycle (R-4).
- **Second approver: DROP** the rule as a gate. No block, no flag. Delete the runbook sentence, add a proposed residual-risk row tied to #722 and #753, and re-key FU-6 to "after #722 gives agents their own login" (R-9, R-10, R-14). This is the spec's recommendation from the debate, not an owner approval.
- **Runbook.** Delete the claim "runs in its default, interactive mode, which keeps a human between the session and any write" and replace it with what decides the mode and what has been observed (R-7). Point the acceptance at one home (R-11). Fix singular wording (R-13), R13 and R18 (R-15), and the 15.1 heading (R-14).
- **Automatic-path gap.** The Coder-template path sets `enabled: true` after its first-run check without reading any live-test record (`first_run.py:16-17`, `:157-174`), so any runbook enable condition binds only the hand path (section 8.6). The owner decided on 2026-11-18 that switching on is automatic and that the live-test record stays an owner check before the first real cycle (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:106-107`). This spec documents the gap and leaves it as open owner decision D-3; it neither accepts nor fixes it.
- **Code: none.** `launch_argv` (12 elements) and `retry_argv` (14 elements) stay byte-identical, and every T10 test stays unchanged (R-16).

## 2. Evidence (file:line, re-read on 2026-12-01)

<!-- Source: Base section 2 F-rows merged with Variant 3 E-rows, plus invariant-probe facts, merged per RP-16 and RP-01 -->

| # | Fact | Evidence |
|---|---|---|
| E1 | `launch_argv` returns 12 elements: `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt <p> --json`, no permission flag | `src/superclaude/cli/issue_watch/launch.py:145-166`; `ORCA_AGENT = "claude"` at `:28` |
| E2 | `retry_argv` is `launch_argv` with `--retry-launch <id>` inserted before `--json`: 14 elements | `launch.py:169-182` (insert at `:182`) |
| E3 | Ship gate open | `launch.py:49` `GOVERNED_LEVELS_ALLOWED = True` |
| E4 | T10 pins the argv | `tests/issue_watch/test_launch.py:141-158` (literal list, `len == 12`), `:168-175` (five flags only, no `--dangerously-skip-permissions`, no `--permission-mode`); `tests/issue_watch/test_security_invariants.py:978-1008` (parametrized literal list, no item containing `permission`, `dangerous` or `skip`); length 12 also at `test_security_invariants.py:331`, `:516`, `:1030` and `tests/issue_watch/test_cli_e2e.py:367` |
| E5 | ccsession adds `--dangerously-skip-permissions --allowedTools=Grep` when `CCSESSION_PERMISSIONS` is unset or empty, only `--allowedTools=Grep` when it is `default`, and exits 2 for any other value; a non-empty `CC_CLAUDE_FLAGS` replaces both; flags passed to Claude still apply | `src/superclaude/skills/ccsession-tag/ccsession:159-165`; comments `:123-132`, `:143-149` |
| E6 | The ccsession environment file carries auth tokens | `ccsession:151` ("Env vars (proxy URL, auth tokens) can be set in ~/.claude/ccsession.env") |
| E7 | `ccsession-orca` is meant to be Orca's Claude command (Settings > Agents > Claude > Command) and execs ccsession; without it Orca runs bare `claude` | `src/superclaude/skills/ccsession-tag/ccsession-orca:7-12`, `:54`, `:186-263` |
| E8 | A hook reads the mode inside a session: `freshness-user-prompt.sh` reads `.permission_mode` from the UserPromptSubmit payload with a fallback to `default` when it is absent or unparsable, and prints `mode=<value>` only when it is not `default` | `src/superclaude/hooks/scripts/freshness-user-prompt.sh:24`, `:117-118` (`session_id` at `:21`) |
| E9 | `check-config` prints one warning, `approver_is_launch_account`; the same predicate is duplicated in the first-run report | `src/superclaude/cli/issue_watch/cli.py:200-224` (warning at `:220-224`); `src/superclaude/cli/issue_watch/first_run.py:242-245` |
| E10 | `validate_approvers` needs at least one id, no upper bound | `src/superclaude/cli/issue_watch/cycle.py:323-330` |
| E11 | Built-in approvers are two logins; the generator adds every maintainer, then removes the launch account, and skips an empty result | `src/superclaude/cli/issue_watch/defaults.py:28`; `src/superclaude/cli/issue_watch/generate.py:233-247` |
| E12 | Runbook 14.2: the "default, interactive mode" claim (`:623`), no override (`:625`), acceptance "in the live-test record" (`:626`), the 2026-11-14 acceptance naming the first test session only and recorded in `issue-pipeline-fu1.md` (`:627`), "Record the mode you saw" sending the Orca trace to FU-6 (`:628`), "Do not add a second approver before FU-6" (`:629`) | `docs/designs/issue-watcher-setup.md:621-629` |
| E13 | FU-6 is "Per-actor permission checks in the launched session; trace whether Orca applies default agent arguments", keyed "Before a second approver"; FU-9 is keyed "When the approver set grows"; FU-1 is the live test | `docs/designs/issue-watcher-setup.md:674`, `:677`, `:669`; `docs/designs/issue-watcher.md:865` ("before a second approver"), `:868` ("approver set grows") |
| E14 | R13 and R18 name "the permission mode" as a mitigation; R10 cites FU-9 | `docs/designs/issue-watcher-setup.md:642`, `:647`, `:639` |
| E15 | Section 15.1 is headed "Residual risks R10 to R18" and says "The design accepts these" | `docs/designs/issue-watcher-setup.md:633`, `:635` |
| E16 | Singular or argv-only framing outside 14.2 | `docs/designs/issue-watcher-setup.md:585` ("the permission mode the session ran in"); `docs/designs/issue-watcher.md:33` ("the session's permission mode"), `:673` (T10: "Deployment gate; no permission flag in the argv") |
| E17 | The runbook and the design tell the owner to write the record | `docs/designs/issue-watcher-setup.md:266` ("You write that file"), `:619` ("You commit the record"); `docs/designs/issue-watcher.md:33` ("The owner commits that record") |
| E18 | Precedent for who records: the agent that runs the test writes the `RECORDED:` lines; the owner's go and acceptance are given in chat and the owner never writes a file | `docs/designs/issue-pipeline-fu1.md:149`, `:162` |
| E19 | Worker observed: argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}`, `CCSESSION_PERMISSIONS` and `CC_CLAUDE_FLAGS` unset, Orca 1.4.245, 2026-11-17, throwaway issue 452; the worker is started by `orca orchestration worker-start` | `docs/designs/issue-pipeline-fu1.md:151`, `:10` |
| E20 | Precondition a of the fu1 runbook still reads two variables from `/proc/<pid>/environ` | `docs/designs/issue-pipeline-fu1.md:83` |
| E21 | Automatic path: `first_run` sets `enabled: true` when its six steps pass and reads no live-test record; an enabled config is never re-checked | `src/superclaude/cli/issue_watch/first_run.py:16-17`, `:157-174` (`_enable`), `:22`, `:195-196` |
| E22 | The runbook disagrees with itself on enabling: no `enabled: true` until the live test is recorded, versus "A passing check sets `enabled` to `true`" | `docs/designs/issue-watcher-setup.md:582`, `:707` |
| E23 | Owner decision 2026-11-18: switching on is automatic; only the live-test record stays an owner check, once before the first real cycle | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:106-107` |
| E24 | A coordinator session `COORD-<RepoName>` must run per repository, and since issue 949 the coordinator starts the work agent | `docs/designs/issue-watcher-setup.md:710`, `:716` |
| E25 | The issue summary asks for the mode of "the session its poll launches"; the runbook forbids a real poll during the test | `.dev/issues/818/claim-comment.md:8`; `docs/designs/issue-watcher-setup.md:619` |
| E26 | The acceptance home is `docs/designs/issue-pipeline-fu1.md`, and the fu1 acceptance text covers one test issue | `docs/designs/issue-watcher-setup.md:627`; `docs/designs/issue-pipeline-fu1.md:18` |
| E27 | The id R19 is already used for other items | `docs/designs/issue-watcher-status-pipelines.md:68`, `:70`; `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:45` (R18 also at `:44`) |
| E28 | The premise "no mode was observed" came from the accuracy check, which missed E19 | `.dev/issues/818/accuracy-check.md:17` |
| E29 | The record file never existed; no test pins the 14.2 sentences; the tracked project settings set no `defaultMode` | glob of `docs/designs/issue-watcher-live-test.md` empty; grep of `tests/` for "second approver", "default, interactive", "FU-6" empty; grep of `.claude/settings.json` for `defaultMode` and `bypassPermissions` empty |

## 3. Where the seed brief is wrong or incomplete

<!-- Source: Base (original), item 7 added per RP-01; item 3 adjusted per RP-02 -->

1. **Two knobs, not one.** The brief names only `CCSESSION_PERMISSIONS`. `CC_CLAUDE_FLAGS` (E5, `ccsession:165`) replaces the default flags wholesale, so it can add or remove the bypass flag regardless of `CCSESSION_PERMISSIONS`.
2. **A third route needs no flag at all.** Claude Code's settings key `permissions.defaultMode` (user `~/.claude/settings.json`, project `.claude/settings.json`, `.claude/settings.local.json`) can set the mode with an argv that has no permission word. So the T10 pin does not, by itself, fix the mode. This repo's tracked `.claude/settings.json` sets no `defaultMode` (E29); the user and local files are machine state, UNVERIFIED.
3. **The question is not only "does Orca add default arguments"** (runbook line 628 wording) but "what is Orca's configured Claude command and its environment" (E7). The user's global instructions require that command to be `ccsession-orca`; if it is, E5 means bypass is the default unless the workspace sets `CCSESSION_PERMISSIONS=default`. The trace belongs to FU-1, not FU-6 (R-8).
4. **The warning lives in two places** (E9), not only `check-config`; any new flag would have to change both or be factored first.
5. **"Before a second approver" has already passed.** Two built-in logins (E11) mean a generated approvers file normally holds two or more ids today. After the generator drops the launch account it can hold one (for example launch account `ironbelly`, no other maintainer), so "more than one" is usual, not guaranteed.
6. Minor line drift: `validate_approvers` is at `cycle.py:323` (brief: ~321); `check-config` spans `cli.py:200-224`.
7. **The worker's mode is not unread.** The accuracy check says no mode was observed (E28); the fu1 record already holds the worker's argv with the bypass flag (E19). Only the claim session (started by `orca agent launch --agent claude`) is unread.

## 4. Decision: second-approver rule = DROP

<!-- Source: Base (original), merged per RP-07 (FU-9 note, #722 wording, Variant 3 withdrawal) -->

| Option | Effect | Against #753 (every maintainer and admin may always approve) | Against #722 (owner and AI helpers share one login) | Verdict |
|---|---|---|---|---|
| Block | `validate_approvers` or `check-config` refuses more than one id | Contradicts it directly; refuses every normal generated file (E11) | Does not help: one login, so the extra approver is not the risk | Rejected |
| Flag | New `check-config` and first-run warning when the count is above one | Warns on the state #753 requires, so it fires on almost every config and can never be acted on without breaking #753 | No per-actor check can be built while #722 holds, so the warning has no exit condition | Rejected: permanent noise trains readers to ignore `approver_is_launch_account`, the one warning that is actionable. Variant 3 withdrew its flag in Round 2 |
| Drop | Remove the gate sentence; record the real risk as a proposed residual-risk row; re-key FU-6 | Consistent | Names #722 as the actual blocker | **Recommended** |

Reasoning: the risk FU-6 guards against is "an approval by someone whose session runs unchecked". That risk is about **who acts and in what mode**, not **how many ids are listed**. Count is the wrong axis, so any count-based block or flag is both over-broad (#753) and unfixable (#722). The maintainable move is to state the real risk once, at the place a reader looks (section 15.1), and give FU-6 a trigger that can actually fire. The new trigger does not claim that #722 alone builds actor checks; FU-6 is still the work that builds them.

FU-9 ("When the approver set grows", `setup.md:677`, `issue-watcher.md:868`) has already fired, because there are two built-in logins (E11, `defaults.py:28`), and R10 cites FU-9 (E14). This spec notes that and does not change FU-9.

## 5. Requirements

<!-- Source: Base section 5, restructured and renumbered per RP-01 to RP-13 and RP-16; the base-to-merged mapping is in adversarial/merge-log.md -->

### 5.1 Mode record

<!-- Source: Variant 3 R-2 fields and Base R-1, merged per RP-04, RP-05, RP-03, RP-01, RP-06 -->

- **R-1 Record table.** The runbook's live-test procedure (section 14.1.1 or 14.2) defines a "Permission mode" table for `docs/designs/issue-watcher-live-test.md`. One row per session kind and per observation. Session kinds: `claim` (started by `orca agent launch --agent claude`), `worker` (started by `orca orchestration worker-start`), and `coordinator` (`COORD-<RepoName>`, E24) when one is started. Fields of every row:
  - session kind;
  - session id, or another demonstrated terminal or session association; an unavailable value is written as unavailable, never inferred from timing;
  - timestamp with timezone;
  - launch method, `hand` or `poll`;
  - evidence reference (the argv line, the in-session indicator text or the raw hook value, as seen);
  - acceptance reference (R-11), or "none";
  - verdict (R-2).

  A later observation of the same session kind is a new row; rows are point-in-time facts, not a permanent default.
- **R-2 Verdict rule.** Each row has exactly one verdict:
  - `bypass (at launch)`: the live `claude` process argv (for example `ps -o args= -p <pid>`) holds the exact token `--dangerously-skip-permissions`, or the exact token pair `--permission-mode bypassPermissions`; or an in-session indicator shows bypass.
  - `default`: only an explicit, session-bound in-session observation of default mode, or a raw hook payload holding `permission_mode: "default"`.
  - `other: <mode>`: an explicit other mode read from the argv or the in-session indicator (for example `acceptEdits`, `plan`).
  - `conflict`: two read sources disagree.
  - `unobserved`: no acceptable source was read.

  A verdict is never taken from absent flags, an absent `mode=` item in the session-context envelope, the hook's fallback value (`freshness-user-prompt.sh:24`), environment values, the wrapper source, the launch receipt, or the absence of prompts. Matching is by exact token only: `--allow-dangerously-skip-permissions` is not bypass.
- **R-3 Who writes the record, and where.** The record lives in `docs/designs/issue-watcher-live-test.md`. The agent that runs the live test writes each row from what it observed; the owner gives the go and any acceptance in chat (precedent `issue-pipeline-fu1.md:149`, E18) and does not write a file. Runbook lines `setup.md:266` ("You write that file") and `:619` ("You commit the record"), and design line `issue-watcher.md:33` ("The owner commits that record"), change to say this. This work adds no record file and no record content.
- **R-4 Hand row versus poll row.** A `hand` row answers only the hand launch. The issue asks for the session the poll launches (E25), and `setup.md:619` forbids a real poll during the test. The record therefore keeps a `poll` row open, with verdict `unobserved`, until the first real cycle after enabling, and says so.
- **R-5 Existing worker observation.** The record cites `docs/designs/issue-pipeline-fu1.md:151` as a `worker` row: verdict `bypass (at launch)`, 2026-11-17, Orca 1.4.245, throwaway issue 452, launch method `hand`. The `claim` row starts as `unobserved`.
- **R-6 No environment reads.** No step of the mode record reads `/proc/<pid>/environ` (the environment can carry auth tokens, E6, and both ccsession knobs land on argv, E5). `docs/designs/issue-pipeline-fu1.md:83` (precondition a, E20) is aligned with this, or the runbook says that the two runbooks differ and why.

### 5.2 Runbook section 14 text

<!-- Source: Base R-5 to R-7 and R-9, merged per RP-08, RP-02, RP-07, RP-12, RP-13, RP-11 -->

- **R-7 Rewrite line 623.** Replace "So the session runs in its default, interactive mode, which keeps a human between the session and any write" with: the launch carries no permission flag (T10 pins the argv, not the mode); the mode comes from Orca's Claude command, its environment and Claude Code settings (E5, E7, section 3 item 2); the worker was observed with bypass on 2026-11-17 (E19); the claim session's mode is unread. Remove "keeps a human between the session and any write".
- **R-8 Keep "Record the mode you saw", and move the Orca trace to FU-1.** Line 628 points at the R-1 table and names every session kind. The step "trace whether Orca applies default agent arguments" moves from the FU-6 row into the FU-1 row (`setup.md:669`), and line 628 points at FU-1, so re-keying FU-6 does not postpone it (line 585 needs the mode before enabling).
- **R-9 Delete line 629.** Delete "Do not add a second approver before FU-6. Per-actor permission checks inside the launched session are not built."
- **R-10 Re-key FU-6.** In `docs/designs/issue-watcher-setup.md:674` and `docs/designs/issue-watcher.md:865`: item "Per-actor permission checks in the launched session" (the trace moved to FU-1 by R-8); when "After #722 gives agents their own login". The row does not claim that #722 alone builds actor checks. FU-9 is noted as already fired (section 4) and is not changed.
- **R-11 One acceptance home.** The acceptance home is `docs/designs/issue-pipeline-fu1.md` (as `setup.md:627` already says). Line 626 ("This runbook suggests recording that acceptance in the live-test record") changes to point there; the record's acceptance reference (R-1) points there too. The acceptance of 2026-11-14 covers the first test claim only (line 627): later claims, the worker and production launches each need their own (open decision D-4).
- **R-12 Enable-condition pointer (documentation only).** Section 14.2 gains one pointer sentence: before section 8.6, each session kind needs a row with launch method `hand` whose verdict is `default`, or whose verdict is `bypass (at launch)` or `other: <mode>` with an acceptance that covers that kind; `conflict` and `unobserved` in that row give no mode pass. The `poll` row of the `claim` kind cannot exist before enabling (R-4), so it is not part of this condition. The claim's `hand` row is the only evidence available before enabling: it answers the hand launch only (R-4) and says nothing about the poll launch, so the owner's go to enable is given knowing that the poll-launched mode is still unread. The same paragraph states plainly that the automatic path (`first_run.py:16-17`, `:157-174`) enables without reading the record, that `setup.md:582` and `:707` disagree, and cites the owner's decision of 2026-11-18 (`requirements.md:106-107`: switching on is automatic; the record stays an owner check). It records this as open owner decision D-3, neither accepted nor fixed here.
- **R-13 Plural wording.** `setup.md:585` ("the permission mode the session ran in") and `issue-watcher.md:33` ("the session's permission mode") name every session kind. The T10 row at `issue-watcher.md:673` stops offering the argv pin as the mitigation for the mode: it pins the argv, and the mode is the recorded verdict per session kind.

### 5.3 Residual risks (section 15.1)

<!-- Source: Base R-8 and R-10, merged per RP-09 and RP-10 -->

- **R-14 New residual-risk row.** Add to `setup.md` section 15.1: "An approval is trusted by login only; while the owner and AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753)." Mitigation: the `Approved` field is set by hand (section 13), `approver_is_launch_account`, and the R-2 verdict; **proposed, awaits the owner**. Its id is `R19 (this runbook)` or the next free id after checking, because R19 is already used elsewhere (E27). The heading "Residual risks R10 to R18" (`:633`) and the sentence "The design accepts these" (`:635`) change so that they stay true: the new row is proposed and not accepted.
- **R-15 Rewrite R13 and R18 mitigations.** `setup.md:642` and `:647` cite the permission mode recorded per session kind in the live-test record (section 14.2), and do not equate `default` with "a human before every write": default mode still runs allow-listed tools without a prompt, and ccsession adds `--allowedTools=Grep` even under `CCSESSION_PERMISSIONS=default` (E5).

### 5.4 Code and tests

<!-- Source: Base R-12, merged per RP-16 (retry argv) -->

- **R-16 No code change.** Nothing under `src/superclaude/cli/issue_watch/` or `tests/issue_watch/` changes. `launch_argv` (12 elements), `retry_argv` (14 elements) and every T10 assertion listed in E4 stay byte-identical.

## 6. Acceptance criteria

<!-- Source: Base section 6, rewritten per RP-03 to RP-14 to match the renumbered requirements -->

### 6.1 Greps and file checks (run after the docs edit)

- **AC-1** (R-7) `grep -n "default, interactive mode" docs/designs/issue-watcher-setup.md` prints nothing.
- **AC-2** (R-7) `grep -n "keeps a human between" docs/designs/issue-watcher-setup.md` prints nothing.
- **AC-3** (R-9, R-10) `grep -in "second approver" docs/designs/issue-watcher-setup.md docs/designs/issue-watcher.md` prints nothing.
- **AC-4** (R-8, R-10) `grep -n "^| FU-6 |" docs/designs/issue-watcher-setup.md docs/designs/issue-watcher.md` prints two lines, each containing `#722` and neither containing `default agent arguments`; `grep -n "^| FU-1 |" docs/designs/issue-watcher-setup.md` prints a line containing `default agent arguments`.
- **AC-5** (R-6) `grep -n "/proc/" docs/designs/issue-watcher-setup.md` prints nothing; `grep -n "/proc/<pid>/environ" docs/designs/issue-pipeline-fu1.md` prints nothing, or the runbook holds a sentence saying why the two runbooks differ (file check).
- **AC-6** (R-1, R-2) `docs/designs/issue-watcher-setup.md` contains each of `session id`, `timezone`, `launch method`, `evidence reference`, `acceptance reference`, `bypass (at launch)`, `other: `, `conflict`, `unobserved` and `allow-dangerously-skip-permissions` (one `grep -c` per string, each at least 1), and names the session kinds `claim`, `worker` and `coordinator` in the record table.
- **AC-7** (R-3) `grep -n "You commit the record\|You write that file" docs/designs/issue-watcher-setup.md` prints nothing, and `grep -n "owner commits that record" docs/designs/issue-watcher.md` prints nothing.
- **AC-8** (R-4) The record template states that the `poll` row stays `unobserved` until the first real cycle after enabling (file check of section 14).
- **AC-9** (R-5, R-7) Section 14.2 cites `issue-pipeline-fu1.md` with the date `2026-11-17` for the worker observation (file check).
- **AC-10** (R-11) `grep -n "recording that acceptance in the live-test record" docs/designs/issue-watcher-setup.md` prints nothing.
- **AC-11** (R-12) Section 14.2 holds one paragraph naming section 8.6, `conflict`, `unobserved`, `first_run` and the 2026-11-18 decision in `requirements.md` (file check).
- **AC-12** (R-13) `grep -n "the permission mode the session ran in" docs/designs/issue-watcher-setup.md` and `grep -n "the session's permission mode" docs/designs/issue-watcher.md` print nothing; the T10 row of `issue-watcher.md` no longer gives "no permission flag in the argv" as the whole mitigation (file check).
- **AC-13** (R-14) `grep -n "Residual risks R10 to R18" docs/designs/issue-watcher-setup.md` prints nothing; section 15.1 has the new row citing `#722` and `#753` and marked proposed; the section no longer says that the design accepts a row that is only proposed (file check).
- **AC-14** (R-15) The R13 and R18 rows contain `live-test record`; neither contains `interactive` (file check).
- **AC-15** (R-16) `git diff --stat` lists only `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher.md` and, if R-6 is met there, `docs/designs/issue-pipeline-fu1.md` (plus the `.dev/` brainstorm folder); no path under `src/` or `tests/`.
- **AC-16** (R-16) `uv run pytest tests/issue_watch/` passes with no test file modified.
- **AC-17** (R-3) `docs/designs/issue-watcher-live-test.md` does not exist after this work (the agent that runs the live test creates it).

### 6.2 Manual live-test checks (run during the live test, not automated)

<!-- Source: Variant 3 test matrix T-12 to T-15, merged per RP-14 (T-1 to T-11 removed with the withdrawn warning) -->

| Check | Situation | Required result |
|---|---|---|
| T-12 | Mode read on the identified test claim | Every row of the table has all R-1 fields; unavailable fields are written as unavailable; the acceptance reference is scoped to that session |
| T-13 | Indicator unavailable, raw mode missing, wrong-session evidence (for example worker evidence offered for the claim) or conflicting sources | Verdict `unobserved` or `conflict`; no mode pass and no inferred `default`; worker-only evidence never certifies the claim |
| T-14 | Bypass observed on a worker or a later claim, with only the first-test acceptance of 2026-11-14 | A separate row; no mode pass for that session kind until an acceptance covering it exists |
| T-15 | Hand launch while `enabled` is `false` | The row names launch method `hand` and never states that a poll ran; the `poll` row stays open (R-4) |

Mocked mode values do not satisfy T-12 to T-15.

## 7. Files touched and tests that stay unchanged

<!-- Source: Base section 7, merged per RP-04, RP-06, RP-07, RP-09 to RP-13 and RP-16 -->

| Path | Change |
|---|---|
| `docs/designs/issue-watcher-setup.md` | `:266` and `:619` (R-3); 14.1 `:585` (R-13); 14.1.1 or 14.2 record table and verdict rule (R-1, R-2, R-4, R-5); 14.2 `:623` (R-7), `:626` (R-11), `:628` (R-8), `:629` (R-9), new pointer paragraph (R-12); 15.1 `:633`, `:635`, new row (R-14), `:642`, `:647` (R-15); 15.3 FU-1 `:669` (R-8), FU-6 `:674` (R-10) |
| `docs/designs/issue-watcher.md` | `:33` (R-3 who commits the record, and R-13 plural wording) and T10 row `:673` (R-13); FU-6 row `:865` (R-10) |
| `docs/designs/issue-pipeline-fu1.md` | Only if needed for R-6: precondition a at `:83` |
| `src/superclaude/cli/issue_watch/*`, `tests/issue_watch/*` | None (R-16) |

Tests that must stay unchanged and pass: `tests/issue_watch/test_launch.py`, `tests/issue_watch/test_security_invariants.py`, `tests/issue_watch/test_cli_e2e.py`, `tests/issue_watch/test_cli.py`, `tests/issue_watch/test_first_run.py`, `tests/issue_watch/test_generate.py`, and the whole `tests/issue_watch/` suite (AC-16).

## 8. Extension scaffolding (named seams, not built)

<!-- Source: Base (original), S-1 adjusted to the R-1 fields per RP-04 -->

- **S-1 Record schema as the future input.** The R-1 fields and the R-2 verdicts are fixed names, so a later reader (only after the live test proves how the mode can be read) can parse them. A future `check-config` warning such as `launched_session_mode_unrecorded` would read the verdict; it is not built here.
- **S-2 One warning predicate.** If any second warning is ever added, first move the duplicated `approver_is_launch_account` test (E9: `cli.py:220-224`, `first_run.py:242-245`) into one `cycle` function returning warning codes, so the two outputs cannot drift. Not done now: one warning does not justify the abstraction.
- **S-3 Per-actor check home.** When #722 lands, FU-6 belongs at the approval read (the predicate that accepts the `Approved` field), not at the approvers-file count.

## 9. Assumptions

<!-- Source: Base (original) A-1 to A-5, A-4 adjusted per RP-04; A-6 from Variant 3 per RP-03; A-7 from the invariant probe per RP-05 -->

- **A-1** Claude Code honours `permissions.defaultMode` in settings files (documented behaviour; UNVERIFIED in this workspace).
- **A-2** The UserPromptSubmit payload carries `permission_mode` (E8 reads it; whether every Claude Code version sends it is UNVERIFIED, which is why the hook falls back to `default`).
- **A-3** The launched `claude` is a process whose pid can be found from the Orca terminal (for example `pgrep -af claude` in that pane's process tree); UNVERIFIED for Orca's terminal surface.
- **A-4** The live test still runs, on the owner's go (runbook lines 582, 619).
- **A-5** #753 and #722 stay open through this work (as reported in the enrichment on 2026-12-01; not re-read here, no `gh` calls).
- **A-6** No reliable mode inspection API or UI location has been demonstrated in this workspace; `unobserved` is an allowed outcome and no reader is guessed.
- **A-7** Whether Orca passes the cron caller's environment through to a poll-launched session is UNVERIFIED; the cron environment can differ from the owner's shell.

## 10. Edge cases and invariants

<!-- Source: Base (original) I-1 to I-3 and E-1 to E-7, adjusted per RP-03, RP-06, RP-16; I-4, I-5 and E-8 to E-11 from the invariant probe and Variant 3, merged per RP-03 and RP-05 -->

- **I-1** `launch_argv` returns exactly 12 elements with five flags and `retry_argv` returns 14, before and after this work.
- **I-2** No code path writes, reads or infers the permission mode.
- **I-3** Absence of `mode=` in the envelope is not evidence of `default`: the hook prints nothing both for `default` and for a missing field (E8). Nothing stores the raw payload, so in practice `default` can only be shown by an explicit in-session indicator (UNVERIFIED). This fails safe: a kind ends as bypass with acceptance, or without a mode pass.
- **I-4** Exact-token match: a string that merely contains the bypass word (for example `--allow-dangerously-skip-permissions`, a flag name UNVERIFIED here) is not bypass.
- **I-5** A record is a point-in-time fact. An enabled config is never re-checked (`first_run.py:22`, `:195-196`), so a later change to Orca's Claude command, `ccsession.env` or the settings changes the mode with no step to observe it again.
- **E-1** Sources disagree (for example the argv says one mode and the in-session indicator another): verdict `conflict`, no mode pass.
- **E-2** `CCSESSION_PERMISSIONS` holds any value other than `default`: ccsession exits 2 (E5) and no session starts; the row says so and the launch is a failed launch, not a mode.
- **E-3** `CC_CLAUDE_FLAGS` set to an empty string: ccsession uses `${CC_CLAUDE_FLAGS:-...}`, so empty falls back to the defaults (`ccsession:165`); the argv reading shows the result.
- **E-4** Orca's command is bare `claude`: the ccsession knobs do not apply and the verdict rests on the argv and the in-session indicator.
- **E-5** The claim, the worker and the coordinator are started by different routes, so their modes can differ; one row never covers another kind, and worker evidence never certifies the claim.
- **E-6** A generated approvers file holds one id after the launch account is dropped (section 3 item 5): no behaviour depends on the count, by design of the Drop decision.
- **E-7** A resumed session (`--resume`) keeps the mode it starts with, not the original; the row reads the live process, not the first launch.
- **E-8** An inline `--settings {...}` on the argv (as in E19, content elided) can set `permissions.defaultMode` with no flag word, so an argv without a bypass token is not evidence of `default`.
- **E-9** A hand launch is never recorded as a poll launch; the `poll` row stays open (R-4).
- **E-10** `CCSESSION_PERMISSIONS=default` does not prove the final mode, and unset does not prove bypass when `CC_CLAUDE_FLAGS` or explicit flags override the defaults (E5).
- **E-11** An explicit `acceptEdits` mode writes files without a prompt; it is recorded as `other: acceptEdits` and needs an acceptance like bypass (R-12).

## 11. Risks and mitigation

<!-- Source: Base (original), rows adjusted per RP-06 and RP-13; rows added per RP-01, RP-04, RP-05, RP-07, RP-09 -->

| Risk | Mitigation |
|---|---|
| The verdict is `bypass (at launch)` for production claims, with the ship gate open (E3) | The record makes it visible; the R-12 pointer gives no mode pass without an acceptance for that kind. It binds only the hand path: the automatic path enables without the record (E21), which is open decision D-3 |
| Dropping the rule reads as "the risk is gone" | R-14 states the risk where residual risks are listed, tied to #722, and marks it proposed |
| An environment read leaks secrets into the record | R-6: no environment reads; `issue-pipeline-fu1.md:83` aligned |
| Runbook edits drift from the record table over time | One table (R-1) defines the fields; the runbook points to it rather than restating it |
| #823 rewrites the runbook after the live test and undoes 14.2 | Cross-reference #823 in the change description; the coordinator posts it (no GitHub write from this work) |
| The worker row is read as covering the claim | R-5 and E-5: the claim row starts `unobserved`; T-13 |
| A hand row is read as answering the poll-launched session | R-4 keeps the `poll` row open until the first real cycle; T-15 |
| The new row's id collides with R19 elsewhere (E27) | R-14: "R19 (this runbook)" or the next free id after checking |
| FU-9's trigger has already fired while R10 still cites it (E14) | Noted in section 4; not changed by this work |
| Runbook text keeps telling the owner to write a file | R-3 rewrites `:266` and `:619` |

## 12. Out of scope

<!-- Source: Base (original), adjusted per RP-04 and RP-13 -->

- Any code that reads, records or enforces the permission mode, including a `first_run` check of the live-test record (open decision D-3).
- Any change to `launch_argv`, `retry_argv`, `ORCA_AGENT`, `PROMPT_PATTERN` or the T10 tests.
- Per-actor permission checks (FU-6 proper, blocked by #722); approver role checks (FU-9) and any change to the FU-9 row.
- Writing `docs/designs/issue-watcher-live-test.md`, any observation, or any acceptance on the owner's behalf.
- Changing ccsession's default (`--dangerously-skip-permissions`) or Orca's Claude command.
- Any GitHub write (issue comments, closing #818 into #823).

## 13. Open owner decisions

<!-- Source: refactor-plan.md "Open decisions carried to the owner" items 1 to 4, replacing Base D-1 to D-4 per RP-15, RP-12 and RP-13; Base D-4 resolved by RP-04, Base D-1 kept as the note below -->

None of these is decided here. The DROP recommendation of section 4 also awaits the owner's go on this spec.

- **D-1 Delivery route (C-007).**
  - One docs-only edit under #818 (default recommendation): the false "interactive" claim and the dead prohibition change together; the live observation is tracked under #823 without implying that it happened.
  - Fold everything into #823: no runbook text changes until #823; line 623's claim and line 629's prohibition stay standing until then.
  - Split (Variant 2): the 623, R13, R18 and new-row fixes land under #818 now; the drop, the FU-6 re-key and the record table wait for #823, so line 629 stays standing until then.
- **D-2 Does a settings-only `bypassPermissions` entry prove bypass?**
  - Supporting evidence only (this spec's default): only the live argv or the in-session indicator gives `bypass (at launch)`; a settings entry alone leaves the row `unobserved` unless another source decides it.
  - It proves bypass: R-2 gains a third bypass source, the session's settings files (`permissions.defaultMode: bypassPermissions`), and a row can be `bypass (at launch)` from it alone.
- **D-3 The automatic path enables without the record.**
  - Accept in writing (given in chat, recorded by the agent): the runbook states that the automatic path switches on without the record, as decided on 2026-11-18, and that the record stays an owner check before the first real cycle; `setup.md:582` and `:707` are reconciled in that wording.
  - Separate code issue: a new issue asks `first_run` to check the record before enabling; #818 stays docs-only and the runbook names that issue.
- **D-4 Acceptance for later claims, the worker and production launches.**
  - Give it in chat per session kind: the agent records it in `docs/designs/issue-pipeline-fu1.md`, and rows of that kind with verdict `bypass (at launch)` or `other: <mode>` can get a mode pass.
  - Withhold it: any session kind with verdict `bypass (at launch)` or `other: <mode>` gets no mode pass; the alternative is to set `CCSESSION_PERMISSIONS=default` for those launches, an environment change for a separate issue.
