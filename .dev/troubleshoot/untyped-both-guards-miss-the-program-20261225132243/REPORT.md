# Troubleshoot Report

**Target**: Both guards miss the program name orca-ide, and recognising it the simple way would allow a quoted-message send that the launch guard refuses today; close both gaps without allowing any command that is refused today
**Type**: auto
**Tier reached**: 2
**Confidence**: 0.92
**Status**: success
**Escalation reason**: forced_by_depth_deep
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/doc-context.md
**Duration**: 2619
**Date**: 2026-12-25T14:06:22Z

---

## In plain words

Background: Two small checking scripts run before every command of a supervised Claude Code session and refuse forbidden calls of the Orca program (the tool that manages worktrees and agent sessions). Both know that program only by the name `orca`, so the same forbidden calls typed as `orca-ide`, its second installed name, pass. A fix was found that makes both scripts see `orca-ide` and, in 613 measured comparisons of today's scripts against fixed copies, turns no refusal into an allowance.
What each answer does: No answer needed in this report. The plan built from it is sent to the coordinator for approval before any code changes.
Risks: Any command that names `orca-ide` without one of the allowed words after it (for example `which orca-ide`) becomes refused in a supervised session, as is already true for `orca`. After the change is merged, every machine must run `superclaude install --force`, or supervised launches stop with a message about an old guard. Two other documented names of the program, `orca-dev` and `orca.cmd`, stay unseen.

## Summary

Forbidden Orca calls made under the name `orca-ide` pass both guards, because each guard compares the program word with the single name `orca`. The fix adds `orca-ide` to both name tests and, in the launch guard, keeps the stricter of the two readings for a send or ask, so the quoted-message send the owner named stays refused. Fixed copies of both scripts were compared with today's scripts in 613 comparisons of commands and levels (Evidence 13 to 16; some commands appear in more than one run): 127 changed, all from allowed to refused, none from refused to allowed. The two requirements of the issue can both be met; no guard is weakened. The separate hardening check is blocked on one point (two other documented names of the program stay unseen), so the result is handed on as a success with a hardening blocker, not as a clean closure.

## Documentation Context

- **Relevant refs**: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, docs/designs/issue-pipeline-guard-g2.md, docs/designs/sc-issue-launch-level-hook.md, .dev/tasks/to-do/TASK-FIX-launch-guard-orca-names-20261111-235205/TASK-FIX-launch-guard-orca-names-20261111-235205.md
- **Documented behavior**: a supervised session may send or ask only with no `--to`, `--run`, `--environment` or `--pairing-code`, and every other Orca word stays blocked; the technical reference records the `orca-ide` gap as a defect that is not fixed.
- **Restrictions honored**: one sed and four tr in the launch guard; the 8192-byte and 64-argument limit of the send check; no new bracket before the third bracket of the send pattern; the worktree guard's refusal text; the plugin copies equal to the source; the version line and its claim-time check move together; the owner's limit that nothing refused becomes allowed.
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/doc-context.md

## Diagnosability Context

**Verdict**: sufficient
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a

Existing signal: each guard answers only with an exit code and, on refusal, a prose message; an allowance leaves no trace. Gap: a refusal does not say which word or which name test fired. Implication: the decision is a fixed function of the command text, so paired probe rows that change only the program name were enough to locate the cause; every producer has its own captured exit code.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: Both guards recognise the Orca program by comparing the base word of a command with the one literal name `orca`, in three places, so the same program under its second installed name `orca-ide` is never classified.

**Cause class**: incomplete allow or deny list (a name test that covers one of several names of the same program)

**Detailed explanation**: The launch guard deletes quotes and backslashes from the command text, cuts the text into segments and words, and takes each word's base name (Evidence 1 to 3). Only a word whose base name is exactly `orca` enters the branch that classifies Orca calls (Evidence 4), so `orca-ide agent launch` adds no refusal class. The worktree guard has the same shape: only the command word `orca`, or one that starts with a dollar sign, starts the collection that can refuse a create without `--agent` (Evidence 8). The installed hooks are these two scripts (Evidence 10, 11).

Why quoted words change the decision, and why the simple fix would break the owner's limit: because quotes are deleted before the word scan (Evidence 1), the words inside a quoted message are scanned like command words. In `orca-ide orchestration send --body "orca orchestration send"` the scan finds the word `orca` followed by `orchestration send` inside the message and marks the command as a send (Evidence 5). The marked command is then checked as raw text against a pattern that demands `orca` as the first word (Evidence 6, 7); the text starts with `orca-ide`, the pattern fails, and the command is refused (Evidence 12, row 1). Adding `orca-ide` to that pattern as an alternative would make the pattern succeed and the command allowed: exactly the change the owner forbade. The intended behaviour of a supervised session is documented: it may send or ask only to its own coordinator, with no address option, and every other Orca word stays blocked. Both goals can be met together, because the pattern can keep demanding `orca` whenever any `orca` send or ask word was seen, and accept `orca-ide` only when the send or ask words were seen under `orca-ide` alone, a case that today's script does not check at all.

## Evidence

1. `src/superclaude/hooks/scripts/launch-level-guard.sh:546` — `T=$(printf '%s\n' "$cmd" | sed -E -e "s/\\\$(['\"])/\\1/g" -e "s/['\"\\\\]//g" -e 's#/+#/#g' -e 's#/(\./)+#/#g' -e 's/`/ $;/g') || ll_deny LL-BROKEN` (quotes and backslashes are deleted before the word scan)
2. `src/superclaude/hooks/scripts/launch-level-guard.sh:554` — `IFS=';' read -r -a segs <<<"$W"` (the text without quotes is cut into segments; line 588 cuts a segment into words with `ws=($seg)`)
3. `src/superclaude/hooks/scripts/launch-level-guard.sh:592` — `b=${w##*/}` (the base name of each word, so a path ending in the program name counts)
4. `src/superclaude/hooks/scripts/launch-level-guard.sh:600` — `orca)` (the only case label that classifies an Orca word)
5. `src/superclaude/hooks/scripts/launch-level-guard.sh:628` — `'orchestration send' | 'orchestration ask') LL_SA=1 ;; # G2: decided on the raw command after the word loops`
6. `src/superclaude/hooks/scripts/launch-level-guard.sh:643` — `if [ "$LL_SA" = 1 ]; then` (the raw-text check runs only when a send or ask word was seen)
7. `src/superclaude/hooks/scripts/launch-level-guard.sh:645` — `LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"` (the raw text must start with the program word `orca`)
8. `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` — `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }`
9. `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:102` — `if (a1[o] == "worktree" && a2[o] == "create" && !hasagent[o] && !hashelp[o]) { print "orca"; exit }` (the only refusal, reached only for a collection started at line 145)
10. `src/superclaude/hooks/hooks.json:67` — `"command": "~/.claude/hooks/launch-level-guard.sh",` (the launch guard is a registered hook; the same at line 150)
11. `src/superclaude/hooks/hooks.json:110` — `"command": "~/.claude/hooks/require-orca-worktree-agent.sh",`
12. Command: `PYTHONPATH=. timeout 120 uv run python .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/probe.py` → output (tier1-observation.md, Run 1) shows `rc=2 REFUSE | orca-ide orchestration send --body "orca orchestration send"`, `rc=0 ALLOW  | orca-ide agent launch`, `rc=2 REFUSE | orca agent launch`, `rc=2 REFUSE | orca worktree create --name x`, `rc=0 ALLOW  | orca-ide worktree create --name x`
13. Command: `PYTHONPATH=. timeout 550 uv run python .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/probe3.py > .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/probe3.out` (tier1-observation.md, Run 3) → the saved output probe3.out ends `TOTAL compared=350 changed=92 refused-today-now-allowed=0` (today's scripts against copies with the fix)
14. Saved output of probe4.py (tier1-observation.md, Run 4, 2026-12-25T13:54:31Z, exit 0; file probe4.out; the exact command line was not saved) shows `launch[full] compared=115 changed=28 refused-today-now-allowed=0`, `launch[no-record] compared=115 changed=0 refused-today-now-allowed=0`, `TOTAL compared=238 changed=29 refused-today-now-allowed=0`
15. Saved output of probe5.py (tier1-observation.md, Run 5, 2026-12-25T14:01:18Z, exit 0; file probe5.out; the exact command line was not saved) shows `launch old=0 new=2 positive | 'orca-ide agent launch'`, `launch old=0 new=0 lookalike-negative | 'orca-idex agent launch'`, `launch old=0 new=0 other-name | 'orca-dev agent launch'`, `worktree old=0 new=0 other-name | 'orca.cmd worktree create --name x'`
16. Command: `PYTHONPATH=. timeout 120 uv run python .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/probe6.py` → output (probe6.out) shows `launch old=2 new=2 slip=0 | 'orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"'`, `worktree old=2 new=2 | 'orca worktree create() orca-ide status'`, `worktree old=0 new=0 | 'orca worktree create() orca-ide status --agent'`
17. `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` — `GUARD_VERSION_LINE = "# launch-level-guard-version: 6"` (the claim-time check demands this exact line in the installed guard)
18. `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1696` — `| **DEFECT (launch-level guard) and documented ceiling (worktree gate):** Orca CLI invoked as `orca-ide`, `orca-dev` or `orca.cmd` | Neither the worktree gate nor the guard's ESCAPE class sees it (rc 0 in the probes of 8.2)` (the documents record the gap as a defect)
19. `src/superclaude/hooks/scripts/run-ledger-record.sh:37` — `orca_names='orca|orca-ide'` (a sibling script already knows the second name; it records and never refuses)

## Proposed Fix

Five lines of script change, in two files, plus the version line and everything pinned to it.

Launch guard, `src/superclaude/hooks/scripts/launch-level-guard.sh`:

- Line 584: add `LL_PN=orca-ide` to the line that sets `LL_SA=0`. The name `LL_PN` is unused today. The name `LL_SI` is taken and must not be used.
- Line 600: the label becomes `orca | orca-ide)`.
- Line 628: becomes `'orchestration send' | 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;` (comment kept).
- Line 645: the literal `orca` in the pattern becomes `${LL_PN}`. No bracket is added, so the third bracket read at line 650 keeps its number. Line 643 does not change.
- Line 10: `# launch-level-guard-version: 6` becomes `# launch-level-guard-version: 7`.

Worktree guard, `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`:

- Line 145: the condition becomes `b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])`; the body does not change. The printed word at line 102, the refusal text and the test of the printed word do not change.

Why nothing refused becomes allowed: in the launch guard, refusal classes are only ever added, and a new recognised word can only add one. The raw-text check has three cases: a send or ask word under `orca` was seen (the pattern is today's text); one was seen only under `orca-ide` (today's script does not check at all, so the check can only add a refusal); none was seen (the check does not run, as today). In the worktree guard the new clause is false while a collection is pending, so the script does what it does today; when none is pending, today's script cannot refuse on that command until a later `orca` or dollar word, whose handling is unchanged.

**Files to change**:
- `src/superclaude/hooks/scripts/launch-level-guard.sh` — lines 10, 584, 600, 628, 645 as above
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` — line 145 as above
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh` — byte-for-byte copy of the source
- `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` — byte-for-byte copy of the source
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` — line 1022, the guard version line to 7 (the pre-push version line beside it stays 6)
- `tests/hooks/test_launch_level_guard.py` — new `orca-ide` rows; version pins to 7, with 6 added to the list of old stamps
- `tests/hooks/test_launch_level_guard_worker.py` — one timing row with many `orca-ide` words
- `tests/hooks/test_require_orca_worktree_agent.py` — new `orca-ide` rows
- `tests/skills/test_issue_orca_worktree.py` — version pins to 7 and a case that an installed guard at 6 is rejected
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-pipeline.md`, `docs/user-guide/freshness-hooks.md` — the sentences that state guard version 6, and the defect rows for `orca-ide`
- Any plugin copy of `orca_worktree.py` or of these documents that the repository's sync tests require to match

**Test to verify**:
- Written first and failing before the script change: `orca-ide` forms (bare, with a path, behind a wrapper such as `sudo`) of every call that is refused under `orca` in both guards, including a send with `--to`; the version pins at 7; the rejected-at-6 claim case.
- Passing before and after, refused: `orca-ide orchestration send --body "orca orchestration send"`, its single-quote and ask forms, the both-names row of Evidence 16, and `orca worktree create() orca-ide status`.
- Passing before and after, allowed: a plain `orca-ide` send and ask, `orca-ide status`, a create with `--agent`, and lookalikes such as `orca-idex` and `cat notes/orca-ide.md`.
- Not pinned either way: the rows with an empty `()` that are allowed today (see Risk).
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py` passes after the fix, then `make test`, `make lint`, `make verify-sync`.

**Apply with**: the remediation chain of this run (`sc:workflow` builds the plan, then `/sc:implement` on the plan after approval).

## Alternative Fixes Considered

- **Fix 1 — a second flag in the launch guard and a plain added name test in the worktree guard** (the Tier 1 proposal as written, `tier1-hypothesis.md`)
  - Rejected because: its worktree guard edit applies the reset at line 145 to `orca-ide`, so `orca worktree create() orca-ide status`, refused today (Evidence 16), would become allowed, which breaks the owner's limit; and the flag name it uses, `LL_SI`, is already taken in the launch guard. Its launch guard part keeps the quoted-message send refused. Combined score 0.7604 against 0.9333 for the chosen fix.
- **Fix 3 — keep today's send and ask check untouched and add a second independent check for the other name** (named as an option, not recommended, in `tier2-root-cause-analyst-hypothesis.md`)
  - Rejected because: it was not run; by reading, it keeps every refusal but newly refuses a message that is allowed today (`orca orchestration send ... --body "use orca-ide orchestration send"`) with no gain in safety, and it duplicates or re-indents about 35 lines of a security script. It tied with the chosen fix on the worktree guard point and did not beat it on any point. Combined score 0.7931 against 0.9333.

## Risk + Rollback

- **Likelihood of regression**: low for refusals turning into allowances (measured: none in 613 comparisons, Evidence 13 to 16; argued case by case above); medium for new refusals of harmless commands that name `orca-ide` with a word outside the allowed list, in supervised sessions only.
- **Test coverage of the changed code**: good after the planned tests; none names `orca-ide` today.
- **Rollback**: revert the one commit and run `superclaude install --force` again; the version line returns to 6.
- A machine whose installed guard still reads version 6 refuses supervised launches after the merge until `superclaude install --force` is run there. The pull request must say so.
- The refusal code shown for a command that is already refused can change (for example a commit followed by an `orca-ide` launch is now reported as an escape); the command stays refused.
- Rows with an empty `()` between two calls that are allowed today stay allowed: `orca-ide worktree create() orca status`, `orca status() orca-ide worktree create --name x`, and the `--agent` and `--help` endings of `orca worktree create() orca-ide status`. bash rejects each shape as a syntax error, so bash cannot run them; other shells were not checked.
- The measurement is over a finite list of commands. It is a measurement, not a proof.

## Follow-up tasks

- The names `orca-dev` and `orca.cmd`, and any name set in the environment variable `ORCA_CLI_COMMAND`, stay unseen by both guards (Evidence 15 and 18 for the two names; among the hook scripts, only the run-recording script reads the variable (`src/superclaude/hooks/scripts/run-ledger-record.sh:38`), by reading). Suggested type: bug.
- The empty `()` hole in the worktree guard, which exists today for two calls under `orca`. Suggested type: bug.
- Whether the worktree guard's refusal text should name `orca-ide` too. The coordinator's brief for this dispatch (pasted into the session, not a file in the repository) says the text stays as it is for this issue. Suggested type: docs.
- The worktree guard has no version line, so the claim-time check cannot see a stale installed copy of it. Suggested type: refactor.
- The worktree guard's header comments still say only `orca`. Suggested type: docs.
- `orca-ide` stays stricter than `orca` for a quoted message that holds the words of an `orca` send. This is the owner's limit; changing it needs the owner's word. Suggested type: docs.
- Other spellings (upper case, a renamed copy, a name built from a variable, a call through `bash -c`, `eval` or `xargs`) stay unseen, as today. Suggested type: bug.
- `docs/designs/sc-issue-launch-level-hook.md` already states an older guard version. Suggested type: docs.

## Grounding Gaps

- The installed copies of the guards under the home folder were not run with the fix; the measurements ran the repository scripts and scratch copies through the tests' own hook call with a temporary home folder.
- Shells other than bash were not checked for the empty `()` rows.
- The code index (codegraph) was not fresh and does not list shell scripts; grounding used search and direct reading.
- The first returns of the three Tier 2 analysts arrived cut off and were dispatched again; the cut-off files are kept beside the complete ones.
- The first evidence check returned FAIL with no failed assertion: one command line was quoted with the wrong time limit (Evidence 13) and the two entries under Alternative Fixes Considered misdescribed the losing proposals. All three were corrected from the saved files and the draft was checked again. The second check verified all 19 citations and found one false clause in a follow-up line (about which code reads the environment variable); it was replaced with the checker's own wording after the named line was read. evidence-validation.md holds both rounds.
- The command lines of Runs 4 and 5 were not saved, only their outputs and times.
- The self-review returned FAIL on two Medium test-plan points and no Blocking point; both were measured (Evidence 16) and the test plan above already carries the corrections.

## Next Steps

- Tier 2 with `--fix`: the owner ordered the fix for this issue, so the remediation chain proceeds: `sc:workflow` builds the plan, the plan goes to the coordinator for approval, then `/sc:implement` runs on it.

## Audit

- **Hypothesis cards**: tier1-hypothesis.md, tier2-security-engineer-hypothesis.md, tier2-root-cause-analyst-hypothesis.md (chosen), tier2-quality-engineer-hypothesis.md, all under /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/
- **Adversarial artifacts** (Tier 2 only): /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/adversarial/adversarial/
- **Self-review** (Tier 2 only): FAIL with no Blocking finding (two Medium, three Notes); mapped to no blocker; /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/self-review.md
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/audit.log

## Pipeline Hardening Closure

**Applicable**: true
**Closure verdict**: blocked
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: performed

**Wave statuses**:

- **HC0 Applicability + Boundary Scan**: PASS — two separate evaluators of one command text, each with its own name list, and a sibling script with a wider list
- **HC1 Runtime-Entrypoint Verification**: PASS — the real scripts were run through the tests' own hook call; accepted substitute for the installed copies
- **HC2 Contract Enumeration**: PASS — 19 rows covering the version pins, plugin copies, refusal text and timing limits
- **HC3 Unmask + Sweep**: FAIL — the documented family has four names and the fix covers two; `orca-dev` and `orca.cmd` stay unseen
- **HC4 Effective-Input Proof**: N/A — no indirect selector in this change; reviewers were handed explicit paths and the file comparison shows exactly five changed lines
- **HC5 Off-Path Reviewer + Waiver**: PASS — an independent reader reviewed the merged proposal; its findings were measured and carried forward

**Evidence cards**:

- Runtime-entrypoint card: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/runtime-entrypoint-card.md
- Contract ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/contract-ledger.md
- Unmask/sweep card: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/unmask-sweep.md
- Effective-input card: —

**Known escapes caught**: None claimed

**Closure blockers**:

- NOT PROVEN — failed hardening wave: HC3
