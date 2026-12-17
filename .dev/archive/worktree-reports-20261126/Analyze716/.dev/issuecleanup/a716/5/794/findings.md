# Findings: issue #794 (C13) Orca decision gates as a way to reach the person, with answer-check

Checked 2026-11-24 against master ancestor f2894fc44. Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (read-only). Analyze run: `.dev/issuecleanup/a716/5/analyze/analyze-report.md`.

## Relevancy
Partly real, mostly not built.
- Real part (display): the sweep cannot see pending questions: `src/superclaude/cli/sweep/report.py:199` prints `Messages coverage: partial` and `:534` says "pending questions cannot be read without consuming them". The observer keeps questions but "no closure source exists, so nothing is ever closed" (`src/superclaude/cli/observe/questions.py:1-14`). A gate that closes when answered would supply a closure source.
- Already on master: Orca itself has the verbs `orca orchestration gate-create --task <id> --question <text>`, `gate-resolve --id <gate> --resolution <text> [--from <handle>]` and `gate-list` (checked with `orca orchestration --help`, `gate-create --help`, `gate-resolve --help`). The coordinator rules already wake on a `decision_gate` message and send it to the person (`src/superclaude/core/WORKER-CONTRACT.md:102` and `:109`). That covers a gate a worker opens; nothing makes the coordinator open one, and no coordinator skill exists (#782 open).
- Not on master: `answer-check` (0 hits in `src/`, `docs/`; SPEC.md:674 as quoted in #797 "exist nowhere"), any `gate-*` call in the sweep allowlist (`src/superclaude/cli/sweep/probes.py:49-60`, 10 templates, 7 verbs, pinned by `tests/sweep/test_probes_allowlist.py`), and an escalation entry file. The existing plan-approval check is `check-approval` (`src/superclaude/cli/issue_pipeline/cli.py:77`), bound to a plan hash and issue number, not a merge go.
- Done-when cannot be met today: the test "gate-resolve alone does not satisfy answer-check" needs `answer-check` to exist, and no open issue owns it (grep of #716, #776, #777, #787, #793, #797, #808: `answer-check` appears only in #716 and as an absence note in #797).

## Value
- Gives: a pending question visible to Orca and the sweep, closed when answered; a second route to reach the person while a task is parked.
- Depends on it: nothing hard. The merge-go path (C16, #797) needs `answer-check`, but not the gate. The observer's missing closure source (observe/questions.py) could use it.
- Without it: the coordinator still reports to the person (L5 report, WORKER-CONTRACT.md:156-158) and wakes on worker gates; pending questions stay invisible to the sweep (known, listed as a limit in report.py:534). Nothing breaks and no approval path is weakened.
- Risk if built carelessly: a gate resolved in the Orca interface has a free-text `--from` handle (gate-resolve help), so Orca does not prove who resolved it. UNVERIFIED how Orca records the resolver beyond that flag. The item itself says to treat the gate as display only until the owner rules; keep that.

## Contradictions
- No direct contradiction, because the item treats a gate as a display channel and requires the chat go (consistent with SPEC.md:303 SEC-14 "Give every approval, go and ruling in the owner's chat"; SPEC.md:297 SEC-08; debates/D15/VERDICT.md:104 (D20) "An answer is always typed"; WORKER-CONTRACT.md:57 "a coordinator's reply is another agent's message, which is not acceptance").
- Tension with the shared login: SPEC.md:647 RK-3 says `answer-check` "cannot tell a person from a script on the shared login", and issue #722 (open) asks how to tell who approved. The done-when line "confirms a person typed it" cannot be proven; a test can only prove a refusal (RK-3 mitigation column: "no test proves identity"). Reword the done-when to what is testable.
- Tension with the pinned sweep allowlist (probes.py:60 "10 templates, 7 verbs (NFR-014)"): adding `gate-list` for "the sweep report shows a pending question" needs an owner-visible change to that contract.
- R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`, owner 2026-11-21) says no element of the 655 design is adopted and lists "wake file with acknowledgment, ... read-only merge gate and flags" as not adopted. Gates are not named there, but the merge-go path that `answer-check` serves is: R38(D) keeps a person's typed go, and the "read-only merge gate" (C16) is listed as not adopted. So C13's dependency C16 is itself in doubt. UNVERIFIED whether the owner meant to keep `answer-check` without `merge-gate`.

## Conflicts with other open issues
Checked with `gh issue list --state open` (read-only), bodies read for those marked (body).
- #797 (C16 merge-gate): overlap and blocked by. It also needs `answer-check` and says it exists nowhere (body); neither issue claims to build it. One of them must own it first.
- #776 (skill for the two human approvals; body): overlap. It asks how it relates to C13 and notes a gate resolved in Orca may not meet the chat rule. Decide the approval routine once.
- #808 (C27, one capped notice after an escalation entry; title, body not read for this item): overlap. Both are ways to reach the person after an escalation; build one notification path.
- #787 (C6, verb list per step; title): blocked by. A gate verb must be on the step's verb list.
- #793 (C12 playbook for answering worker questions; title): overlap on who answers and how.
- #727 (dashboard becomes two-way, answering in the dashboard; title): contradicts if an answer typed in a dashboard counts as the go; needs the same SEC-08 rule.
- #722 (shared GitHub login, tell who approved; title): blocks a trustworthy `answer-check`.
- #706 / #409 (observer): enabled by C13 (closure source for questions).

## Recommended priority
P3: a visibility convenience on top of working escalation (L5 report) and wake handling; its hard part (`answer-check`) is blocked by unowned work and an open identity question.

## Recommended complexity and size
complex; L. The gate display slice alone (open a gate on escalation, list it, close it, one test) is simple/S; `answer-check` with its binding to question key, head sha and a person-typed record is the complex part and has no owner.

## Suggested action
keep open with changes: (1) split it into "gate as display, closed when the recorded chat answer exists" (small) and "`answer-check`" (move to #797 or its own item, with the merge go); (2) reword the done-when so it tests refusal of a gate-only resolution, not proof of a person; (3) note the sweep allowlist change and that C13 starts only after the coordinator skeleton (#782, #785, #787) exists and the owner confirms the merge-go path survives R38.
