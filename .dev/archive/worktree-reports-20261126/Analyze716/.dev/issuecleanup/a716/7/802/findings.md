# Findings: issue #802 (C21) Text hygiene: no em or en dashes and no secrets in what the coordinator writes

Checked 2026-11-24 against master (HEAD f2894fc44). Plan files read read-only from /home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/ and /home/coder/workspaces/IronClaude/.dev/implement/reference-our-research-a-3463b8ef/sections/section-10.md. Static command run: `/sc:analyze src/superclaude/cli --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a716/7/analyze` (report: /home/coder/workspaces/worktrees/IronClaude/Analyze716/.dev/issuecleanup/a716/7/analyze/analyze-report.md).

## Relevancy

The need is real, and the two writers it names do not exist yet.
- `report-entry` and `escalate` are "NOT BUILT anywhere" (SPEC.md:62). Stage S15c (SPEC.md:499) builds them. The only master reference is a caller: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037 and :1042 run `superclaude orchestrator report-entry` and report `surface_absent` when it is missing. Note the verb group is spelled `orchestrator` there and `superclaude coordinator` in the plan (FR-26, SPEC.md:228); one of them has to change.
- Dash scan: a runtime dash check exists only in shell, inside `/sc:closeout`. `text_refused` in src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:161-188 refuses a text that holds an em dash or an en dash (also a closeout marker, the PR title, or a name from deny-names.txt); it is tested in tests/skills/test_closeout_protocol.py. It is not wired into `report-entry` or `escalate`, and it is a separate mechanism from the plan's `names_check`. Besides that there are only two test-time document checks (tests/commands/test_worktrees_command.py:158 `test_no_em_or_en_dash`; tests/core/test_how_we_work_routing_table.py:330 wants real em dashes in one example). So the new verbs should port or share the settle.sh dash rule, not start fresh.
- Secret scan: a detector exists, but nothing applies it to coordinator text. src/superclaude/cli/audit/credential_scanner.py has a closed pattern set (`_SECRET_PATTERNS`, line 18 onward), `REDACTION_MARKER = "[REDACTED]"` (line 64) and `redact_output()`; the observer has its own text cleaner (src/superclaude/cli/observe/sanitize.py). The scanner keeps `match_text` in memory (line 74), so reuse must not log it. The incident behind it is real: a debate agent printed the local Orca auth token into its own transcript (DECISIONS.md:1176 item (g); SPEC.md:545 lists rotating it as an open owner action, "not rotated").
- The naming scan is the nearest mechanism: `names_check` on `report-entry` and `escalate` (FR-37, SPEC.md:239; debate QG2). It checks agent names only (section-10.md:138).
- The item's text sources are mixed: handoff prompts and PR and issue text are not written by `report-entry` or `escalate`. The existing handoff text already has a no-secrets line only in Clay's design (C9, #790 S04-F26), and the claim comments written by `/sc:issue` are explicitly not scanned (DECISIONS.md, QG2 implications for OD-3, D:838).
- Also parked: the report entry's home (the work-report skill) was parked by the owner on 2026-11-22 (comment on #716; restoration is #720, safety fix #719). Entries and escalation lines are written into that report (FR-49, SPEC.md:260), so the done-when test target (`report-entry`) waits for the report-entry writer stage (S15c) or the restore.

## Value

- Gives: a safety net so a token, key or password-shaped string never lands in a report entry, escalation or comment, which are visible to others; and a mechanical form of the owner's plain-writing rule (no em or en dashes).
- Depends on it: C27 (#808, ClickUp credential and "ruling-17 secret rule"), C9 (#790 handoff no-secrets line), C25 (#806 template tests) are related to it (only #808 names it, by row id).
- Without it: the only guard is the writer's own care; the one recorded leak had no filter in the way. The dash half is cosmetic, the secret half is a real safety control.

## Contradictions

Yes, one real conflict and two scope questions:
- Fail-open versus fail-closed. VERDICT QG2:59 (and DECISIONS.md OD-4, "Winning recommendation") says `report-entry` and `escalate` must write even when a check fails, the matched span is replaced by a visible marker, and "the original match is kept in the action log". For a secret that would store the secret. C21's done-when says "rejected or masked"; the safe reading is: mask always with a visible marker, never reject (a rejected escalation leaves a person untold, QG2), never write the original match anywhere. This is the opposite of OD-4's logging rule, so it needs its own recorded rule. The item's own watch-out says "fail-closed with no logging of the match"; "mask, never reject" is this finding's reasoned departure from the word "fail-closed" and is an owner choice, not settled.
- Scope: OD-3 chose scope B (the naming rule runs in two verbs only; claim comments by `/sc:issue` not scanned; the owner has not answered in chat, QG2:63 "the owner has not ruled on the naming rule at all"). C21 extends the check to "handoff prompts, PR and issue text", which is wider than scope B. Keep the done-when on the two verbs and treat the wider reach as a later owner decision.
- Provenance: "ruling 17" is cited without being shown to be an owner ruling (QG2:63 names rulings 15, 27, 28 and 39 as Clay's; ruling 17 is not classified). The dash rule matches the owner's own writing rule (SPEC-BRIEF.md:32, "No em dashes or en dash ranges"), so no direction conflict; UNVERIFIED that ruling 17 itself was accepted.
No conflict found with WORKER-CONTRACT.md or CLAUDE.md rules.

## Conflicts with other open issues

- #795 C14 (report entry content): blocked by the parked report skill (#720, #719); C21's test target `report-entry` shares that block. Overlap: same writer.
- #790 C9: overlap (handoff template tells the worker never to print secrets; the scan here is the mechanical backstop for text the coordinator writes). #790 itself is also in the template tests of #806 C25.
- #808 C27 (capped notice after an escalation entry): depends on / shares the secret rule; its watch-out cites C21.
- #806 C25 (template tests): related; a template test and a scan test should share one fixture.
- #801 C20 (S09-F34 refuses credential changes): compatible, different layer.
- #718 (dashboard and report views; its D2 shows the entry): related reader of the same text; the marker text, not the original, is what the sweep and dashboard see.
- #719/#720: gating (see Relevancy).
- #758 (assume the user is coming in blind): related plain-English rule for questions; no conflict.

## Recommended priority

P3: the dash rule is cosmetic and the secret rule has no writer to attach to until the parked report skill or stage S15c exists; it should be built with `escalate`, not before.

## Recommended complexity and size

medium, M: the dash rule already exists in shell (settle.sh:161) and the secret patterns and marker exist in audit/credential_scanner.py, so both are reuse or port work, but the remaining work is the no-logging rule, a false-positive plan (QG2 notes the same risk for names), and tests across two verbs.

## Suggested action

keep open with changes: (1) recommend changing the done-when to "masked with a visible marker, never rejected, the original never logged" (owner choice), reusing the patterns and marker of audit/credential_scanner.py and the dash rule of settle.sh `text_refused`; (2) limit the first build to `report-entry` and `escalate` (scope B) and move handoff, PR and issue text to a later owner decision; (3) fix the verb group spelling mismatch (`orchestrator` in settle.sh:1037 versus `coordinator` in SPEC.md:228) before the test is written; (4) state that it waits for the writer stage or the report-skill restore.
