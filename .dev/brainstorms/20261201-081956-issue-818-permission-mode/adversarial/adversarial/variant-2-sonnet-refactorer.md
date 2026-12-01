# Spec variant 2 (refactorer): issue 818, W10 permission mode and second approver

Persona: refactorer. Goal: smallest change that is still correct, remove debt instead of adding it.

## 1. Summary and recommendation

- **Recommended choice for the second-approver rule: DROP it.** Delete the sentence "Do not add a second approver before FU-6" from the runbook and fold the rewrite into #823 (W15). Add no code check and no `check-config` flag.
- **Permission mode: record it by observation, in a document, written by the owner in the live test. No code reads or enforces the mode.**
- **Net code change: none.** The 12-element argv and its tests stay untouched. This is a docs-and-decision change.

## 2. Seed brief check (what I verified, and where it is wrong or thin)

| Seed claim | Verified | Result |
|---|---|---|
| `launch_argv` at `launch.py:145`, 12 elements, no permission flag | `launch.py:145-166` returns orca, agent, launch, --agent, ORCA_AGENT, --worktree, path:..., --surface, terminal, --prompt, prompt, --json = 12 | Correct |
| `GOVERNED_LEVELS_ALLOWED = True` | `launch.py:49`; used as the gate at `cycle.py:1172` | Correct |
| Pin in `test_launch.py` and `test_security_invariants.py` T10 | `test_launch.py:141-158` (literal 12, `len(argv) == 12` at :158), `:168-175` (five flags only, no `--dangerously-skip-permissions`, no `--permission-mode`); T10 at `test_security_invariants.py:16` and `:974` | Correct |
| Runbook 14.2 at lines 621-629 | The "default, interactive mode" sentence is line 623; "Record the mode you saw" is 628; "Do not add a second approver before FU-6" is 629; the owner-acceptance bullet is 627 | Correct, but the seed never cites 627 (see section 4) |
| ccsession adds the bypass flag unless `CCSESSION_PERMISSIONS=default` | `ccsession:143-144` (comment), `:159-165` (case statement); any other value exits 2 | Correct. Note also `CC_CLAUDE_FLAGS` in the env replaces the whole default flag string (`:165`), a second way the mode changes |
| `check-config` warns once, at `cli.py:~201-224` | `cli.py:200-224`, the warning is at :224 | Correct, **but the seed misses the twin**: `first_run.py:242-245` emits the same `approver_is_launch_account` line. Any new warning would need two sites, which is itself debt. |
| `validate_approvers` accepts any count | `cycle.py:323-385`; `:385` rejects only an empty file | Correct |
| `BUILTIN_APPROVER_LOGINS = ("ironbelly", "clayphi")` | `defaults.py:28` | Correct. `generate.py:10-13` adds repo maintainers, so a generated file holds 2+ ids by design |
| Live-test record does not exist | `docs/designs/issue-watcher-live-test.md` is absent (checked). Runbook 8.5 (line 264-266) still says the owner writes it. | Correct, but the seed says the record "no longer exists (superseded plan)". It never existed in this tree; the runbook still requires it. Do not describe it as removed. |
| (not in seed) acceptance record location | Runbook line 627 says acceptance is recorded in `docs/designs/issue-pipeline-fu1.md`; that file exists | Seed omits this. It is the existing home for the acceptance. |

The seed's open questions (does Orca go through ccsession; does the 2026-11-14 acceptance cover the claim session and worker) are **not answerable from the repo**. Line 627 says the acceptance "names the first test session only" and is "not assumed to cover" the worker. The spec treats both as owner decisions, not facts.

## 3. Requirement (1): how and where to record the permission mode

Technical-debt view: any code that "reads the mode of the launched session" has no tested way to do it today (no fixture, no captured reply, and the runbook itself says "do not assume it"). Writing that code before the live test is speculative and breaks the constraint "no code may claim to read the mode". So the record is a human observation.

- **What is read (observable, falsifiable):** for each of the claim session and, separately, the worker session, in the live test the owner reads (a) the running claude process arguments, for example `ps -o args= -p <pid>` or the terminal's process list, looking for `--dangerously-skip-permissions`, and (b) the value of `CCSESSION_PERMISSIONS` and `CC_CLAUDE_FLAGS` in that session's environment, and (c) which executable started (`ccsession` or bare `claude`). The Claude Code `/status` or `/permissions` screen is a cross-check, not the primary source.
- **Where it is recorded:** one short section "Permission mode observed" in `docs/designs/issue-watcher-live-test.md` (the file runbook 8.5 already requires, written by the owner, not by this work). Fields: session (claim or worker), launcher seen (ccsession or claude), mode (default prompts or bypass), how read, date. The owner's acceptance for the bypass mode stays in `docs/designs/issue-pipeline-fu1.md` per line 627. No new file.
- **Who:** the owner, in the owner-run live test. This work writes no observation.

## 4. Requirement (2): second-approver rule, block vs flag vs drop

| Option | Against #753 | Against #722 | Debt cost | Verdict |
|---|---|---|---|---|
| Block (refuse a second approver) | Contradicts it: #753 says every maintainer and admin must always be allowed to approve | Not helped | Would reject the generated file (`generate.py:10-13`) and `BUILTIN_APPROVER_LOGINS` (two ids) on day one | Reject |
| Flag (warn in `check-config`) | Compatible | A count-based flag fires for every default config, so it carries no signal; a per-actor flag cannot work because owner and AI helpers share one login (#722), so a person cannot be told from an agent | Two duplicate warning sites (`cli.py:224`, `first_run.py:245`), two test sets (`test_cli.py:387-407`, `test_first_run.py:307-322`) | Reject |
| Drop (remove the runbook rule) | Compatible, nothing is refused | Not affected | Removes a rule that is already violated by default; one doc edit | **Recommend** |

Reasoning: the rule "no second approver before FU-6" is already false in practice (the built-in list has two). Enforcing it breaks #753; announcing it is noise; the per-actor check it waits for is blocked by #722. A rule nothing can satisfy or measure is debt. The real risk it tried to cover (the launched session obeying text written by an approver or commenter, runbook 623) is covered by the mode record and the written bypass acceptance, which stay.
FU-6's first half (per-actor permission checks) stays an open follow-up in the table at runbook line 674 but loses its trigger "Before a second approver"; its new trigger is "when #722 is resolved". FU-9 (line 677, approver role check) is unchanged.

## 5. Requirement (3): runbook sentences

- Line 623, "So the session runs in its default, interactive mode, which keeps a human between the session and any write": **unverified, and the repo contradicts it** whenever the launched claude runs through ccsession without `CCSESSION_PERMISSIONS=default` (`ccsession:159-165`). Rewrite to: the launch command carries no permission flag; the mode is whatever the launched `claude` starts with, and it has not been read yet.
- Line 628, "Record the mode you saw": keep, but point at the record section named in section 3 and add "for the claim session and the worker separately".
- Line 629, "Do not add a second approver before FU-6": delete (decision section 4).
- Line 627 (acceptance): keep unchanged; add nothing the owner has not said.
- Line 674 (FU-6 row): change the trigger as in section 4.
- The edit is delivered as part of #823 (W15, runbook update after the live test) per the #813 precedent. If the owner wants it earlier, it is the same four-line edit and is not blocked on the live test, except the rewrite of 623, which should state "not yet read" until the owner's observation exists.

## 6. Numbered requirements

- **R-1.** `launch_argv` and `retry_argv` are unchanged. The argv remains exactly 12 elements (13 for retry is out of scope and unchanged).
- **R-2.** `GOVERNED_LEVELS_ALLOWED` stays `True`; `cycle.py:1172` unchanged.
- **R-3.** No new code, config key, flag, audit field or `check-config` warning is added for permission mode or approver count.
- **R-4.** The runbook sentence at line 623 no longer asserts "default, interactive mode" as fact.
- **R-5.** The runbook sentence at line 629 is removed; the FU-6 row (line 674) no longer says "Before a second approver".
- **R-6.** The runbook sentence at line 628 names the record section and requires one entry per session (claim, worker).
- **R-7.** The live-test record template (runbook 8.5 or 14.1.1) gets a "Permission mode observed" table with the fields in section 3. The record itself is written only by the owner.
- **R-8.** The decision "drop" and its reason (#753, #722) is recorded once, in the design document that carries the runbook change, not in code comments.

## 7. Acceptance criteria

- AC-1. `uv run pytest tests/issue_watch/test_launch.py tests/issue_watch/test_security_invariants.py -q` passes with no test file modified.
- AC-2. `git diff --stat` for the change lists only `docs/designs/issue-watcher-setup.md` (and, if the owner asks for it, the record template location); no path under `src/` or `tests/`.
- AC-3. `grep -n "default, interactive mode" docs/designs/issue-watcher-setup.md` prints nothing as an assertion of fact (a quoted "not yet read" sentence is allowed).
- AC-4. `grep -n "second approver" docs/designs/issue-watcher-setup.md` prints no line that forbids adding one.
- AC-5. The runbook still contains the sentence "Do not add a permission flag or a default argument to the launch" (line 625).
- AC-6. `grep -rn "docs/designs/issue-watcher-setup.md" tests/` is checked first; any test that pins the removed sentences is updated in the same change (see risk RK-3).
- AC-7. Making a diff that adds `--dangerously-skip-permissions` or `--permission-mode` to the argv fails `test_ac8_launch_argv_has_no_extra_flag__fr013_t10`.

## 8. Files and tests touched

| File | Change |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-setup.md` | Lines 623, 628, 629, 674; record template in 8.5/14.1.1 |
| `src/superclaude/cli/issue_watch/launch.py`, `cli.py`, `cycle.py`, `first_run.py`, `defaults.py`, `generate.py` | Not touched |
| `tests/issue_watch/test_launch.py:141-175`, `test_security_invariants.py` T10 | Not touched; they are the argv pin |
| `tests/issue_watch/test_cli.py:387-407`, `test_first_run.py:307-322` | Not touched (no new warning) |
| `docs/designs/issue-watcher-live-test.md` | Does not exist; owner writes it; not created here |
| `docs/designs/issue-pipeline-fu1.md` | Owner acceptance only, recorded by the agent after the owner says it in chat |

## 9. Assumptions

- A1. The live test is still planned and owner-run; the record file is still wanted (runbook 8.5).
- A2. #753 and #722 are still open and read as in the seed (I did not re-fetch them; the seed says it did on 2026-12-01).
- A3. Whether `orca agent launch --agent claude` starts claude through ccsession is unknown; the spec does not depend on the answer.
- A4. No existing test pins the runbook text (not verified; AC-6 makes the check a step).
- A5. #823 is the right owner for the runbook edit, following the #813 precedent.

## 10. Edge cases and invariants

- I-1. The mode can differ per session: the claim session and the worker may start differently (one through ccsession, one not). One observation does not cover the other.
- I-2. The mode can change without any repo change: `CCSESSION_PERMISSIONS`, `CC_CLAUDE_FLAGS` or `~/.claude/ccsession.env` edits move it. A record is a dated observation, not a guarantee; it must carry its date.
- I-3. `CCSESSION_PERMISSIONS` set to any value except `default` aborts ccsession with exit 2 (`ccsession:163`), so a launch that "fails to start" can be a mode typo, not an Orca fault.
- I-4. With the gate open, `cycle.py:1172` lets governed levels launch; the bypass acceptance (line 627) must be re-read before the first governed launch.
- I-5. The argv invariant: 12 elements, five flags, no permission flag. It holds before and after.
- I-6. Dropping the rule does not change who can approve; `validate_approvers` still needs at least one id (`cycle.py:385`).
- I-7. The launch account's id in the approvers file still produces `approver_is_launch_account` at both `cli.py:224` and `first_run.py:245`; unchanged.

## 11. Risks and mitigation

- RK-1. Dropping the rule removes a written guard while the mode is unknown. Mitigation: line 625 (no override) and 626-627 (written acceptance for bypass) remain; R-4 stops the false comfort claim.
- RK-2. The mode record is never produced because the live test slips. Mitigation: the runbook says "unread" in the meantime; no code depends on it.
- RK-3. A docs test pins the old sentences. Mitigation: AC-6 grep before editing.
- RK-4. Owner reads "drop" as "approvers are safe". Mitigation: R-8 states the reason is that the rule is unenforceable (#753, #722), not that the risk is gone.
- RK-5. A later person re-adds a flag or block. Mitigation: R-8 plus #722 reference; T10 does not cover approver count, deliberately.

## 12. Out of scope

- Per-actor permission checks inside the launched session (FU-6 first half); blocked by #722.
- Any code that reads, sets or enforces the session mode, including a launch-time env check.
- Changing the argv, ccsession defaults or Orca configuration.
- Writing the live-test record or the owner's acceptance.
- Any GitHub write (comments, closing, linking); the coordinator does those.
- Role checks for approvers (FU-9) and #753's own implementation.

## 13. Open owner decisions

- D-1. Accept "drop" for the second-approver rule (recommended) or choose flag or block.
- D-2. Does the 2026-11-14 acceptance ("first test session runs with permission checks off") extend to the claim session and the worker? Line 627 says it does not by default; the owner answers in chat.
- D-3. Deliver the runbook edit now, or hold it for #823 (recommended, per #813).
- D-4. If the live test shows a bypass mode: keep it (written acceptance) or set `CCSESSION_PERMISSIONS=default` for watcher launches? That is an environment change, not an argv change, and is a separate issue.
