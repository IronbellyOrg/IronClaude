# Tier 1 coverage matrix (UC-1, pre-execution)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081431/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081431/TASK-WF-issueSummary-20261203-081431.md`

Pass 1 (labelled IDs): none found (parsed_count = 0). Pass 2 (inferred, quote-pinned, source.md lines): 8 rows.
`inferred_count (8) > parsed_count (0)` so `coverage_degraded: parsed-sparse` is set and the Tier 1 stop is forbidden (Step 1B.2b).

| Row | source | Quote (source.md) | Plan task(s) | Result |
|---|---|---|---|---|
| INF-001 | inferred | "the coordinator must load the running Orca version's orchestration guide using `orca skills get orchestration`, before the first worker starts" (line 12) | Task 1 (loader), Task 2 (Wave 0 before any worker start) | covered |
| INF-002 | inferred | "follow its supervised loop, task instructions and completion accounting without storing a copy of the guide in IronClaude" (line 12) | Task 2 (follow, keep in context only), Task 4 (no vendored guide) | covered |
| INF-003 | inferred | "If the command fails or returns no usable text, startup must stop and escalate rather than dispatch work" (line 12) | Task 1 (exit 3/4), Task 2 (stop and report), Task 3 (tests) | covered |
| INF-004 | inferred | "the current worker contract and approved plan must override any broader permissions in the guide" (line 12) | Task 2 (precedence), Task 4 (precedence check) | covered |
| INF-005 | inferred | "Tests must demonstrate startup ordering, refusal on missing guide text, and absence of a vendored guide" (line 12) | Task 3 (refusal), Task 4 (ordering, no vendored guide) | covered; ordering proof is a text check, not a run |
| INF-006 | inferred | "changing Coder's coordinator launch prompt to reach this startup path, or filing a linked follow-up for that change" (line 12) | Task 5 (follow-up drafted as a file, not filed) | partly covered: drafted, not filed |
| INF-007 | inferred | "Coordinate the startup filename with #782, the escalation row with #783, Run startup with #786 and permission boundaries with #787" (line 14) | Constraints (provisional names), Task 2 | covered as constraints |
| INF-008 | inferred | "assumes one coordinator startup change with focused tests and a filed Coder follow-up, rather than implementation in a second repository" (line 14) | Constraints (no Coder repository change) | covered |

Union coverage: 8 of 8 rows mapped (`coverage_pct_union: 1.0`); parsed-only `coverage_pct: null` (no parsed rows).
`S_scope` = 6 files created (script, SKILL.md, ref, 2 tests, follow-up file) and 0 modified; `S_domains` = 3 (code/skill, tests, docs); `S_dev_density` = 0.0 (1 of 8 rows partly covered = 0.125).

## Tier 1 notes (Grounded unless tagged)

- `src/superclaude/core/WORKER-CONTRACT.md` has `### Run rule`, `WC-8`, `WC-13` (Read in this run).
- Weak points to test in Tier 2: Task 3's optional `LOAD_GUIDE_TIMEOUT` clause is conditional wording; Task 4's ordering check allows "inside a sentence that forbids it", which is fuzzy; the dual-surface path for `load-guide.sh` (`~/.claude/skills/...` vs project `.claude/skills/...`) is named only in the allowed-tools line; Task 5 drafts rather than files the follow-up. [INFERRED]

## Tier 1 calibration

calibration: inline-fallback (the orchestrator wrote the plan, so this is not blind). calibrated confidence 0.80 (citation grounding 4, coverage 5, classification clarity 4, risk surface 3, actionability 4). Tier 2 is forced by the parsed-sparse pre-filter regardless.
