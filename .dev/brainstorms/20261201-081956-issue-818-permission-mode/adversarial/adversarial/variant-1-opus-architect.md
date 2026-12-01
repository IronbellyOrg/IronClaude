---
variant: 1
persona: architect
focus: maintainability and extension scaffolding (code domain)
issue: 818 (watcher W10, follow-up FU-6)
verified_against: working tree of /home/coder/workspaces/worktrees/IronClaude/issue-818 at 6cc2e8291, 2026-12-01
---

# Spec: permission mode of the launched session, and the second-approver rule (issue 818)

## 1. Summary

- **Mode record:** extend the runbook's existing live-test capture sheet (section 14.1.1) with a fixed five-field "permission mode" block, filled once per session kind (claim session, worker) by the owner and committed in `docs/designs/issue-watcher-live-test.md`. No code reads the mode in this work.
- **Second approver: DROP** the rule as a gate. No block, no flag. Replace the runbook sentence with a residual-risk row tied to #722 and #753, and re-key FU-6 so its trigger is "#722 resolved", not "before a second approver".
- **Runbook:** delete the claim "runs in its default, interactive mode"; replace it with the three routes that decide the mode; keep "Record the mode you saw", pointed at the new block.
- **Code:** none. The 12-element argv pin (threat T10) stays byte-identical, and its tests stay unchanged.

## 2. Verified facts (file:line read on 2026-12-01)

| # | Fact | Evidence |
|---|---|---|
| F1 | `launch_argv` returns 12 elements: `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt <p> --json`, no permission flag | `src/superclaude/cli/issue_watch/launch.py:145-166`; `ORCA_AGENT = "claude"` at `:28` |
| F2 | Ship gate open | `launch.py:49` `GOVERNED_LEVELS_ALLOWED = True` |
| F3 | T10 pins | `tests/issue_watch/test_launch.py:141-158` (literal list), `:168-175` (five flags only, no `--dangerously-skip-permissions`, no `--permission-mode`); `tests/issue_watch/test_security_invariants.py:986-1008` (literal list, no word containing `permission`, `dangerous` or `skip`); also `:331`, `:516`, `:1030` and `tests/issue_watch/test_cli_e2e.py:367` check the length 12 |
| F4 | ccsession adds `--dangerously-skip-permissions --allowedTools=Grep` when `CCSESSION_PERMISSIONS` is unset, only `--allowedTools=Grep` when it is `default`, exits 2 otherwise; `CC_CLAUDE_FLAGS`, when set, replaces both | `src/superclaude/skills/ccsession-tag/ccsession:159-165` |
| F5 | `ccsession-orca` is meant to be Orca's Claude command (Settings > Agents > Claude > Command) and execs ccsession; without it Orca runs bare `claude` | `src/superclaude/skills/ccsession-tag/ccsession-orca:7-12`, `:54`, `:186-263` |
| F6 | A hook already reads the mode inside a session: `freshness-user-prompt.sh` reads `.permission_mode` from the UserPromptSubmit payload, defaulting to `default` when absent, and prints `mode=<value>` in the session-context envelope only when it is not `default` | `src/superclaude/hooks/scripts/freshness-user-prompt.sh:24`, `:117-118` |
| F7 | `check-config` prints one warning, `approver_is_launch_account`; the same predicate is duplicated in the first-run report | `src/superclaude/cli/issue_watch/cli.py:214-224`; `src/superclaude/cli/issue_watch/first_run.py:242-245` |
| F8 | `validate_approvers` needs at least one id, no upper bound | `src/superclaude/cli/issue_watch/cycle.py:323-329` |
| F9 | Built-in approvers are two logins; the generator adds every collaborator with `permission=maintain` and then removes the launch account | `src/superclaude/cli/issue_watch/defaults.py:28`; `src/superclaude/cli/issue_watch/generate.py:233-247` |
| F10 | Runbook 14.2 holds the "default, interactive mode" claim and both rules | `docs/designs/issue-watcher-setup.md:621-629` |
| F11 | FU-6 is keyed "Before a second approver"; FU-9 is keyed "When the approver set grows" | `docs/designs/issue-watcher-setup.md:674`, `:677`; also `docs/designs/issue-watcher.md:865` |
| F12 | R13 and R18 name "the permission mode (section 14)" as a mitigation | `docs/designs/issue-watcher-setup.md:642`, `:647` |
| F13 | The record file does not exist; no test pins the 14.2 sentences | glob of `docs/designs/issue-watcher-live-test.md` empty; grep of `tests/` for "second approver", "default, interactive", "FU-6" empty |

## 3. Where the seed brief is wrong or incomplete

1. **Two knobs, not one.** The brief names only `CCSESSION_PERMISSIONS`. `CC_CLAUDE_FLAGS` (F4, `ccsession:165`) replaces the default flags wholesale, so it can add or remove the bypass flag regardless of `CCSESSION_PERMISSIONS`.
2. **A third route needs no flag at all.** Claude Code's settings key `permissions.defaultMode` (user `~/.claude/settings.json`, project `.claude/settings.json`, `.claude/settings.local.json`) can set the mode with an argv that has no permission word. So the T10 pin does not, by itself, fix the mode. This repo's tracked `.claude/settings.json` sets no `defaultMode` (grep empty); the user and local files are machine state, UNVERIFIED.
3. **The question is not "does Orca add default arguments"** (runbook line 628 wording) but "what is Orca's configured Claude command and its environment" (F5). The user's global instructions require that command to be `ccsession-orca`; if it is, F4 means bypass is the default unless the workspace sets `CCSESSION_PERMISSIONS=default`.
4. **The warning lives in two places** (F7), not only `check-config`; any new flag would have to change both or be factored first.
5. **"Before a second approver" has already passed.** Two built-in logins (F9) mean a generated approvers file normally holds two or more ids today. After the generator drops the launch account it can hold one (e.g., launch account `ironbelly`, no other maintainer), so "more than one" is usual, not guaranteed.
6. Minor line drift: `validate_approvers` is at `cycle.py:323` (brief: ~321); `check-config` spans `cli.py:200-224`.

## 4. Decision: second-approver rule = DROP

| Option | Effect | Against #753 (every maintainer and admin may always approve) | Against #722 (owner and AI helpers share one login) | Verdict |
|---|---|---|---|---|
| Block | `validate_approvers` or `check-config` refuses more than one id | Contradicts it directly; refuses every normal generated file (F9) | Does not help: one login, so the extra approver is not the risk | Rejected |
| Flag | New `check-config` + first-run warning when count > 1 | Warns on the state #753 requires, so it fires on almost every config and can never be acted on without breaking #753 | No per-actor check can be built while #722 holds, so the warning has no exit condition | Rejected: permanent noise trains readers to ignore `approver_is_launch_account`, the one warning that is actionable |
| Drop | Remove the gate sentence; record the real risk as a residual-risk row; re-key FU-6 | Consistent | Names #722 as the actual blocker | **Recommended** |

Reasoning: the risk FU-6 guards against is "an approval by someone whose session runs unchecked". That risk is about **who acts and in what mode**, not **how many ids are listed**. Count is the wrong axis, so any count-based block or flag is both over-broad (#753) and unfixable (#722). The maintainable move is to state the real risk once, at the place a reader looks (section 15.1), and give FU-6 a trigger that can actually fire.

## 5. Requirements

Mode record

- **R-1** Runbook section 14.1.1 gains a "Permission mode" capture block with five fields, filled separately for (a) the claim session the test launch starts and (b) the worker the coordinator starts:
  - **M1** Orca's Claude command setting (Settings > Agents > Claude > Command): the path shown, or "unset (bare claude)".
  - **M2** The launched `claude` process argv, read with `ps -o args= -p <pid>`: present or absent for `--dangerously-skip-permissions` and `--permission-mode <value>`.
  - **M3** Only the two variables `CCSESSION_PERMISSIONS` and `CC_CLAUDE_FLAGS` from that process's environment, read with `tr '\0' '\n' < /proc/<pid>/environ | grep -E '^(CCSESSION_PERMISSIONS|CC_CLAUDE_FLAGS)='`; "unset" when absent.
  - **M4** `permissions.defaultMode` from the user, project and local settings files of that worktree (`jq -r '.permissions.defaultMode // "unset"' <file>` per file).
  - **M5** One in-session observation: the `mode=` item of the session-context envelope (F6) or Claude Code's own mode indicator, quoted as seen.
- **R-2** The block ends with a **verdict**: `bypassPermissions` if M2 shows the bypass flag or M4 says `bypassPermissions`; otherwise the value of M2's `--permission-mode` or M4; `default` only when M2, M3 and M4 show no override AND M5 agrees; `unknown` when any field could not be read or two fields disagree.
- **R-3** The record lives in `docs/designs/issue-watcher-live-test.md` (owner-committed, as runbook line 619 already requires). This work adds no record file and no record content.
- **R-4** The capture block states that M3 must never print the full environment (tokens live there).

Runbook text (section 14.2)

- **R-5** Delete "So the session runs in its default, interactive mode, which keeps a human between the session and any write." Replace with: the launch carries no permission flag (T10), but the mode is set by Orca's Claude command and its environment (F4, F5) and by Claude Code settings (section 3 item 2); the mode is the R-2 verdict in the live-test record and nothing else.
- **R-6** Keep "Record the mode you saw", reworded to point at the R-1 block and to name both sessions (claim and worker).
- **R-7** Delete "Do not add a second approver before FU-6."
- **R-8** Add residual-risk row R19 to section 15.1: "An approval is trusted by login only; while the owner and AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753)". Mitigation: the Approved field is set by hand (section 13), `approver_is_launch_account`, and the R-2 verdict; accepted until #722.
- **R-9** Re-key FU-6 in `docs/designs/issue-watcher-setup.md:674` and `docs/designs/issue-watcher.md:865`: item "Per-actor permission checks in the launched session"; when "After #722 gives agents their own login". Move "trace whether Orca applies default agent arguments" into FU-1 (it is answered by R-1).
- **R-10** Rewrite R13 and R18 mitigations (F12) to say "the permission mode recorded in the live-test record (section 14.2)", so they do not imply the mode is interactive.

Gate

- **R-11** Runbook 14.2 states: `enabled` changes to `true` (section 8.6) only when, for both session kinds, the R-2 verdict is `default`, or the verdict is a bypass mode and the owner's written acceptance covers production launches of that session kind (the 2026-11-14 acceptance covers the first test session only, line 627).

Code and tests

- **R-12** No change to `src/superclaude/cli/issue_watch/` or `tests/issue_watch/`. `launch_argv` and every T10 assertion listed in F3 stay byte-identical.

## 6. Acceptance criteria

- **AC-1** `grep -n "default, interactive mode" docs/designs/issue-watcher-setup.md` prints nothing.
- **AC-2** `grep -n "second approver" docs/designs/issue-watcher-setup.md docs/designs/issue-watcher.md` prints nothing (FU-6 keyed on #722 instead).
- **AC-3** Section 14.1.1 has a block naming M1 to M5, the R-2 verdict rule with the four outcomes, and both session kinds.
- **AC-4** Section 15.1 has row R19 citing #722 and #753; R13 and R18 cite the live-test record.
- **AC-5** `git diff --stat` touches only the two design docs (plus this brainstorm folder); `src/` and `tests/` are unchanged.
- **AC-6** `uv run pytest tests/issue_watch/test_launch.py tests/issue_watch/test_security_invariants.py tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py` passes unchanged.
- **AC-7** `docs/designs/issue-watcher-live-test.md` does not exist after this work (the owner creates it).

## 7. Files and tests touched

| Path | Change |
|---|---|
| `docs/designs/issue-watcher-setup.md` | 14.1 (FU-1 trace), 14.1.1 (R-1 to R-4), 14.2 (R-5 to R-7, R-11), 15.1 (R-8, R-10), 15.3 (R-9) |
| `docs/designs/issue-watcher.md` | FU-6 row at line 865 (R-9) |
| `src/superclaude/cli/issue_watch/*`, `tests/issue_watch/*` | None; T10 pin kept (R-12) |

## 8. Extension scaffolding (named seams, not built)

- **S-1 Record schema as the future input.** M1 to M5 and the verdict are fixed names so a later reader (only after the live test proves how the mode can be read, constraint 3 of the brief) can parse them. A future `check-config` warning such as `launched_session_mode_unrecorded` would read the verdict; it is not built here.
- **S-2 One warning predicate.** If any second warning is ever added, first move the duplicated `approver_is_launch_account` test (F7: `cli.py:220-224`, `first_run.py:242-245`) into one `cycle` function returning warning codes, so the two outputs cannot drift. Not done now: one warning does not justify the abstraction.
- **S-3 Per-actor check home.** When #722 lands, FU-6 belongs at the approval read (the predicate that accepts the Approved field), not at the approvers-file count.

## 9. Assumptions

- **A-1** Claude Code honours `permissions.defaultMode` in settings files (Claude Code documented behaviour; UNVERIFIED in this workspace).
- **A-2** The UserPromptSubmit payload carries `permission_mode` (F6 reads it; whether every Claude Code version sends it is UNVERIFIED, which is why F6 defaults to `default`).
- **A-3** The launched `claude` is a process whose pid the owner can find from the Orca terminal (e.g., `pgrep -af claude` in that pane's process tree); UNVERIFIED for Orca's terminal surface.
- **A-4** The live test still runs, and is owner-run (runbook line 582, 619).
- **A-5** #753 and #722 stay open through this work (as reported in the enrichment on 2026-12-01; not re-read here, no gh calls).

## 10. Edge cases and invariants

- **I-1** The argv returned by `launch_argv` is exactly 12 elements with five flags, before and after this work.
- **I-2** No code path writes, reads or infers the permission mode.
- **I-3** Absence of `mode=` in the envelope is not evidence of `default` (F6 prints nothing both for `default` and for a missing field); R-2 therefore needs M2 to M4 too.
- **E-1** M2 and M4 disagree (argv `--permission-mode default`, settings `bypassPermissions`): verdict `unknown`, gate R-11 stays closed.
- **E-2** `CCSESSION_PERMISSIONS` holds any value other than `default`: ccsession exits 2 (F4) and no session starts; the record says so and the launch is a failed launch, not a mode.
- **E-3** `CC_CLAUDE_FLAGS` set to an empty string: ccsession uses `${CC_CLAUDE_FLAGS:-...}`, so empty falls back to the defaults (F4 line 165); M3 records "set, empty".
- **E-4** Orca command is bare `claude`: M3 is "unset" by construction and the verdict rests on M2, M4, M5.
- **E-5** The worker is started by a different route than the claim (coordinator, not the watcher), so its M1 to M4 can differ; R-1 requires both.
- **E-6** Generated approvers file holds one id after the launch account is dropped (section 3 item 5): no behaviour depends on the count, by design of the Drop decision.
- **E-7** A resumed session (`--resume`) keeps the mode it starts with, not the original; R-1 reads the live process, not the first launch.

## 11. Risks and mitigation

| Risk | Mitigation |
|---|---|
| The verdict turns out `bypassPermissions` for production claims, with the ship gate open (F2) | R-11 keeps `enabled` false until acceptance covers that session kind; the record makes it visible |
| Dropping the rule reads as "the risk is gone" | R-8 states the risk where residual risks are listed, tied to #722 |
| M3 leaks secrets into the record | R-4: two named variables only, never the whole environment |
| Runbook edits drift from the record template over time | One block (R-1) defines the fields; the runbook points to it rather than restating it |
| #823 rewrites the runbook after the live test and undoes 14.2 | Cross-reference #823 in the change description; the coordinator posts it (no GitHub write from this work) |

## 12. Out of scope

- Any code that reads, records or enforces the permission mode.
- Any change to `launch_argv`, `ORCA_AGENT`, `PROMPT_PATTERN` or the T10 tests.
- Per-actor permission checks (FU-6 proper, blocked by #722); approver role checks (FU-9).
- Writing `docs/designs/issue-watcher-live-test.md` or any acceptance on the owner's behalf.
- Changing ccsession's default (`--dangerously-skip-permissions`) or Orca's Claude command.
- Any GitHub write (issue comments, closing #818 into #823).

## 13. Open owner decisions

- **D-1** Confirm DROP (section 4), or choose Flag/Block knowing the #753 conflict.
- **D-2** Does the 2026-11-14 acceptance extend to production claim sessions and workers if the verdict is bypass, or must the workspace set `CCSESSION_PERMISSIONS=default` before `enabled: true` (R-11)?
- **D-3** Land these doc changes now under #818, or fold them into #823 (precedent: #813 closed that way).
- **D-4** May the agent transcribe the owner's chat-reported M1 to M5 into the record, or must the owner commit it by hand (runbook line 619 says the owner commits it)?
