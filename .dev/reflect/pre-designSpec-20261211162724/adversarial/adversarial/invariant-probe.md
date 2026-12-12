# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Fault-finder: an independent agent on the `opus` alias (a class different from both debaters). It was read-only. Evidence cells are shortened by the orchestrator; every line number is the fault-finder's. Paths: `tests/skills/test_worker_contract.py` (WC), `tests/skills/test_closeout_protocol.py` (CP), `tests/commands/test_closeout_command.py` (CC), the plan (P), the design (S).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | No make target ever writes `plugins/superclaude/`, so the plugin copies change only if someone copies them | ADDRESSED | LOW | Makefile:65-71; scripts/build_superclaude_plugin.py:16-17, 76-77; `sync-dev` writes only `.claude/` (Makefile:109-163); `verify-sync` compares `src/` with `.claude/` only (Makefile:166-353); both trees hold the same 13 files today |
| INV-002 | state_variables | `cp` of the edited `settle.sh` keeps it executable for the byte-copy test | ADDRESSED | LOW | CC:164-165; `cp` onto an existing file keeps the target mode |
| INV-003 | interaction_effects | The C-001 repair (explicit copy into `plugins/`) fits the plan's own rules | UNADDRESSED | MEDIUM | P:19; S:21, S:256 ("never hand-edited"); CC:155-156 docstring repeats the wrong belief; the constraint must change with the repair |
| INV-004 | state_variables | The extended fake Orca must keep each row before its nested `projection` | ADDRESSED | LOW | settle.sh:1208 uses `[.. \| objects \| select(.dispatchId? == $d)] \| first`; jq lists the parent first; `projection` has no `dispatchId` |
| INV-005 | guard_conditions | Only the two scan tests of C-002 are broken by `worker-release` and the new terminal code | UNADDRESSED | HIGH | WC:2815-2826, WC:2880-2887, WC:4296-4313: every `gh pr` or `gh api` line in the skills, commands or agents must be listed by exact text in `WRITE_VERB_CLASSIFICATION`; Task 2 adds a new `gh pr view ... --json mergedAt ... \|\| term_out` line; no task adds the entry; Tasks 12 and 13 require the file to pass |
| INV-006 | guard_conditions | New wording about `gh pr view` or `gh issue view` in script comments or skill references passes the repo-flag scans | UNADDRESSED | MEDIUM | CP:1461-1464 (every `gh issue`/`gh pr` text in settle.sh, comments included, needs `--repo`); CP:4124-4132 and tests/skills/test_issue_worker_agents.py:45-62 for every `.md` of the skill and command; P:49 asks for a comment, Task 3 writes gate 8 into refs/settle.md |
| INV-007 | guard_conditions | Task 4 can add terminal wording to SKILL.md freely | UNADDRESSED | LOW | CP:3844-3845 fails on any `why=<token>` in SKILL.md that is not one of the 16 tokens or `gh_failed` |
| INV-008 | guard_conditions | Adding `make lint` to Task 13 covers the gates CI and the hooks enforce | UNADDRESSED | MEDIUM | `make lint` is `ruff check .` plus lint-architecture (Makefile:48-50); CI also runs `ruff format --check src/ tests/` (.github/workflows/test.yml:104-106); pre-commit runs ruff-format and `shellcheck --severity=warning` (.pre-commit-config.yaml:118-134); the plan runs only `bash -n` |
| INV-009 | guard_conditions | The new wording keeps every existing pin outside the three named test files | ADDRESSED | LOW | O9 tuple WC:4585-4596; settlement pins WC:5477-5500; mutations WC:5691-5708; vocabulary WC:5995-6027; closure clause WC:6049-6063; never-as-worker WC:5637; CC:121-124 |
| INV-010 | guard_conditions | C-003 is real: SKILL.md has no never-a-worker sentence | ADDRESSED | MEDIUM | only `commands/closeout.md:19` holds it; PROVENANCE.md:84 is a description; the proposed repair handles it |
| INV-011 | count_divergence | The line and token counts the plan relies on are right | ADDRESSED | LOW | `closeout.md` 98 lines; cap `<= 100` (CC:107-108); 16 rows match the `check` pattern (settle.sh:136; CP:3236-3237); 13 tokens (WC:5995-6009); 19 `kept` tokens |
| INV-012 | count_divergence | Task 12 can add a second "key phrase" to O9 and remove none | UNADDRESSED | MEDIUM | the O9 row is `(oid, date, phrase, limits)` with one `phrase` string used as `phrase in bullet` (WC:4618) and `text.replace(phrase, "")` (WC:4636); the only working form is to add it to `limits`; the bullet count must stay nine (WC:4613) |
| INV-013 | collection_boundaries | Moving the two scan-test edits earlier is enough for Tasks 8 and 9 to pass the whole file | UNADDRESSED | HIGH | Task 3 adds `terminal:` to templates/result.md; CP:3940-3941 asserts the exact key set without it (CP:3921-3934); the plan edits that test only in Task 10 (P:162), after Tasks 8 and 9 |
| INV-014 | collection_boundaries | Task 13 runs after every task its checks depend on | UNADDRESSED | MEDIUM | Task 13 depends only on Tasks 7 and 5 (P:200) but runs all three test files (P:211); Task 11's acceptance (P:179) says the plugin byte-copy test passes, which fails once the copy moves to Task 13 |
| INV-015 | collection_boundaries | Task 13 actually edits PROVENANCE.md | ADDRESSED | LOW | none of Task 13's search strings occurs in PROVENANCE.md (hits are SKILL.md:118, 124 and closeout.md:75), so it may get no edit; the copy repair copes with either case |
| INV-016 | collection_boundaries | `worker-release` appears exactly once in `settle.sh` after Task 2 | UNADDRESSED | LOW | the header Writes line (settle.sh:40-41, P:51) must not name the verb, or the count is two (P:21, P:57, S:365) |
| INV-017 | interaction_effects | Moving the scan-test edits into Task 2 conflicts with Task 8's fake-Orca changes | ADDRESSED | LOW | both tests only read script text (CP:1433-1464, CP:4154-4165); the full-run test runs only `task` (CP:4177-4202); `sync-dev` and `verify-sync` never touch `plugins/` |
| INV-018 | guard_conditions | The user guide edits cover every statement of the old behaviour | UNADDRESSED | LOW | docs/user-guide/commands.md:107 still describes closeout without a terminal release; Task 13 edits lines 392-432 only |
| INV-019 | sufficiency_challenge | After the four repairs every plan acceptance check can pass | UNADDRESSED | HIGH | falsified by INV-005 (classification table) and INV-013 (template test) and, for CI, INV-008 (ruff format); two more fixes needed beyond the four: a `WRITE_VERB_CLASSIFICATION` entry for each new line, and the template-test edit moved into Task 3 |

## Orchestrator verification

The orchestrator Read the cited lines of INV-005 and INV-013 (`WC:2812-2830`, `WC:2878-2890`, `WC:4296-4316`, `CP:3915-3945`) and found them as described. INV-012 was checked against `WC:4585-4625` earlier in this run. The three HIGH items are real defects of the plan, not artefacts of the probe.

## Summary

- **Total findings**: 19
- **ADDRESSED**: 8 (INV-001, 002, 004, 009, 010, 011, 015, 017)
- **UNADDRESSED**: 11
  - HIGH: 3 (INV-005, INV-013, INV-019)
  - MEDIUM: 5 (INV-003, 006, 008, 012, 014)
  - LOW: 3 (INV-007, 016, 018)

CONVERGENCE BLOCKED at the time of the probe: 3 HIGH-severity UNADDRESSED invariants (INV-005, INV-013, INV-019). They are put to both advocates in a follow-up round (see the debate transcript) and carried into the merged output as findings.
