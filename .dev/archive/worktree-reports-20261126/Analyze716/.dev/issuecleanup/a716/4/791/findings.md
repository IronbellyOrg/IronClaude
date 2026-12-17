# Findings for #791 (C10): Worker check-in template and the hourly status pass

Checked against master `f2894fc44` (origin/master, 2026-11-24). Evidence run: `/sc:analyze src/superclaude/cli/issue_pipeline --focus architecture --depth quick` (`.dev/issuecleanup/a716/4/analyze/analyze-report.md`). Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (SPEC.md, DECISIONS.md, debates/D08, D15 VERDICT.md).

## Relevancy

Partly real, mostly unbuilt.

- Not built: there is no `/sc:coordinator` command, no `sc-coordinator-protocol` skill, no `--hourly` flag and no `refuse(argv)` (`ls src/superclaude/skills src/superclaude/commands`; `grep -rn 'sc:coordinator' src` finds nothing). SPEC.md:226 (FR-24) and SPEC.md:228 (FR-26) list them as NEW; SPEC.md:178 marks the command NOT BUILT.
- What already exists on master: the coordinator's periodic duty is the WC-16 sweep, run on every wake or wait timeout at most once per 5 minutes (`src/superclaude/core/WORKER-CONTRACT.md:290`), plus a fixed nudge text (`WORKER-CONTRACT.md:162-166`), a fixed typed-copy text (`WORKER-CONTRACT.md:141-145`) and an L3 ask "Reply with `status`: current step, what you are waiting for" (`WORKER-CONTRACT.md:154`). DECISIONS.md:502 already maps "hourly sweep = `/sc:sweep` (built, read-only)".
- The hourly cadence, the Monday-to-Friday schedule and the fixed answer fields have no source in the plan: SPEC.md:229-242 names no worker check cadence (the issue itself says so), and the "Monday to Friday, 24 hours" text comes only from 655 line 222.
- No merged PR delivers any part of this; `gh pr list` for #716 found only #729 (per the #716 closing review comment of 2026-11-24); UNVERIFIED that no unmerged branch exists.

## Value

- Gives the coordinator a safe, uniform way to ask a worker for status without GitHub text in a typed line (SEC-16, SPEC.md:305), and a rule that a half-filled answer counts as no answer.
- Depends on it: nothing in the build order. Related items C8 (#789) and C25 (#806) reuse the same pass and template tests.
- Without it: the coordinator still has the 5-minute sweep, the L1 probes at 10 minutes and the L3 ask (`WORKER-CONTRACT.md:111-115, 154`), so a silent worker is still caught; what stays worse is only that the status question has no fixed fields.

## Contradictions

- A routine hourly request typed into every running worker contradicts `WORKER-CONTRACT.md:138` ("never type into a busy, S11 or S4 session"), `WORKER-CONTRACT.md:183-193` (silence authorizes only L1, L2, L3), SPEC.md:242 FR-40 ("never interrupt a worker") and DECISIONS.md:603. It is consistent only if the request goes through the Orca mailbox (a worker pulls its mail at checkpoints, `WORKER-CONTRACT.md:62`) and not into the terminal.
- The issue's test refuses typing when output is under 60 seconds old: the "four typing rules" are cited by D15 VERDICT.md:98 as "rules 1, 2, 3, 5" but their text, and a 60-second condition, were not enumerated in the files read: UNVERIFIED. A similar condition ("idle, empty draft, 60 seconds without output") is at DECISIONS.md:416 but governs wake nudges to person-opened sessions, not workers.
- `refuse(argv)` is itself unbuilt (SPEC.md:228), so the Done-when test cannot run until the verb group exists.
- 655's "approvals included" part is rejected (D15 VERDICT.md:98; SPEC.md:242); the template must not carry it.
- No conflict with a merged PR found.

## Conflicts with other open issues

(checked `gh issue list --state open`, 140 issues)

- #782 (C1, skill layout): blocked by; the template lives in the skill's refs and C1 creates that skill.
- #806 (C25, template tests): overlap; C25 tests every template, C10's template test is the same kind.
- #789 (C8, issue body hash and re-read on every status pass): overlap; both define the same pass. The batch 3 findings for #789 move the issue re-read (S08-F8) into this issue (C10), so C10 owns the re-read and C8 keeps the hash record.
- #793 (C12, playbook): overlap; its S07-F4 line asks for the same check-in template and test.
- #757 (run the sweep outside the session and wake only on change): related; it moves only the read-only sweep outside the session and says nothing about sending a status request to workers, so it does not decide this item's interval.
- #767 (coordinator compacts too often; body not read, UNVERIFIED): related; a per-worker hourly pass adds context load.
- #795 (C14, report entry) and #720 (parked report restore): not blocking C10.

## Recommended priority

P3: the 5-minute sweep and the L1 to L3 steps already catch silent workers, so the gain is a fixed status format, and the item cannot start before the skill (#782) exists.

## Recommended complexity and size

medium, M: a template, a field parser, a schedule with a clock test, and the mailbox-only delivery rule, all inside a skill that does not exist yet.

## Suggested action

keep open with changes: (1) deliver the request through the Orca mailbox, not the terminal; (2) drop the Monday-to-Friday 24-hour schedule unless the owner sets it, and have the owner set the interval (#757 decides only where the read-only sweep runs, and is related, not the source of the interval); (3) build the issue re-read (S08-F8) here, once, as batch 3 recommends for #789 (`/home/coder/workspaces/worktrees/IronClaude/Analyze716/.dev/issuecleanup/a716/3/789/findings.md` lines 32 and 51), so C8 keeps only the body-hash record; (4) keep the template test and move its generic form to C25 (#806).
