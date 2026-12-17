# Tier 1 reflection card (UC-1, pre-execution), second review

Spec: `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md` (350 lines; issue 733 body at lines 1 to 285, planner addendum 286 to 320, Revision 1 at 321 to 350)
Tasklist: `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md` (12 tasks, 4 phases; regenerated after the first review, which ended with 8 blocking findings)
Author of the card: the orchestrator session (executor class sonnet; the same session wrote the plan). The card is self-review and shares the plan author's blind spots; the T2 reviewers exist to break that.

## Coverage (Step 1B.0 two-pass extraction)

- Pass 1 (ID_REGEX `R-|REQ-|SPEC-|T-`): 0 parsed ids (the spec's own `UI-NN` prefix is not in the fixed regex).
- Pass 2: 54 quote-pinned rows (37 labelled `UI-NN` paragraphs, 17 acceptance-criteria lines) over the issue body only (lines 1 to 285). Matrix: `artifacts/coverage-matrix.json`.
- Containment match (threshold 0.6, single best task): 47 of 54 matched, `coverage_pct_union` 0.8704, `S_dev_density` (union) 0.1296.
- Unmapped by containment: INF-006 (UI-06, 0.595), INF-014 (UI-14), INF-022 (UI-22), INF-026 (UI-26), INF-028 (UI-28), INF-030 (UI-30), INF-034 (UI-34). The advisory label cross-check says all 37 UI labels are cited by at least one task.
- Not enumerated by Pass 2: the Revision 1 section (source.md:321 to 350), whose M-1 to M-14 items are requirement-bearing and must each be delivered by a task.
- `coverage_degraded: parsed-sparse` (inferred 54 above parsed 0): Tier-1 stop forbidden (Step 1B.2b).

## Structural signals

- S_scope 12 tasks (about 24 files touched or created). S_domains 3 (code: the new Python script; tests; installed-primitive Markdown and docs). S_dev_density 0.1296.

## Findings (self-review; each grounded or tagged)

- F1, Medium, grounded: Task 2 runs `stoprule.py check --report <report>` without `--spec`, which departs from UI-24(e) as written (source.md:121 to 127). The plan states the reason (with `--spec`, `check` re-reads cited evidence files, so a resume after the build edited them would fail) and lists it as an owner-confirmation default. The reason rests on my reading of `stoprule.py` `check_evidence` (lines 260 to 285), not on a run.
- F2, Medium, grounded: three plan-added choices the issue does not list stay unconfirmed: the `--exclude-json` input (Task 3), `E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` mapped to `failed` (Task 4), and the helper-only stop token `index-locked` (Task 4).
- F3, Medium, [INFERRED]: Task 6 raises the `UNATTENDED_EXPECT` count to 24 and adds `P4_COMMANDS` while the contract text it must agree with changes only in Task 9. A grep of `tests/skills/test_worker_contract.py` shows the only count pin is line 2508, so the order looks safe, but no test run backs this.
- F4, Medium, [INFERRED]: Tasks 6 to 9 each say their own pytest subset passes at the end of the task; the plan never ran any of those subsets, and the first-run review found pin conflicts this way (nesting pins, line cap, halt-word scan). The revised plan answers the three known ones (Tasks 6, 7, 8) by construction.
- F5, Note, grounded: UI-26 (no waiver flag) rests on Task 2's parser test and one Task 7 sentence; UI-28 (no detection of Orca, launch level, guard) rests on one sentence in Task 6.
- F6, Note, grounded: the live check (source.md:275) is excluded and the plan says so.
- F7, Note, grounded: Task 12's full run covers `tests/skills tests/commands tests/core tests/cli` only; the repository's other test folders are not run.

## Risk surface

- Blast radius: `tests/skills/test_worker_contract.py` (6250 lines) is edited in Tasks 6 and 9; `refs/` and `SKILL.md` edits sit under a 230-line cap with 221 lines today.
- Approval gate: the plan builds the code path that replaces a person's plan approval with a stoprule PASS (UI-24 to UI-26) and writes the owner's 2026-11-23 approvals (O3, O5) into `WORKER-CONTRACT.md` as a phase sentence (Task 9). The owner's own words are not in the repository.
- Chain-map row WRK-05 stays open after this plan (pipeline wiring is excluded by the issue). Issue 957 (plan-hash binding) may add a second hash gate.

## Recommendations

- Have the owner confirm F1 and F2 as accepted plan choices before `/sc:implement` (file: the plan, Tasks 2, 3 and 4; verifier: the owner or the coordinator accepts them in chat).
- Run `uv run pytest tests/skills -q -k "implement or worker_contract"` as the first command of Task 6's implementer to get a green baseline before any edit (file: `tests/skills/test_worker_contract.py`; verifier: the baseline result is recorded in the ledger).
- Quote O3 and O5 in Task 9 only after the owner confirms their wording (file: `src/superclaude/core/WORKER-CONTRACT.md`; verifier: owner's chat answer).
