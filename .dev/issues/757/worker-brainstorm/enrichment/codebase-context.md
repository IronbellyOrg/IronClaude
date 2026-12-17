# Codebase context (enrichment, quality_tier: fallback_1)

Source: native Read/Grep and read-only `--help` calls in this checkout (HEAD 0dd726d18). The Augment search and `/sc:analyze` were not called, so this is not the primary tier.

| Fact | Where |
|---|---|
| WC-16 coordinator loop, "Phase 1 adds this duty, not a scheduler" | src/superclaude/core/WORKER-CONTRACT.md:290 |
| Liveness supervision, the `--wait` types list, the in-session "sweep" | WORKER-CONTRACT.md:96-111 |
| A3: `orca terminal send --text ... --enter --wait-submit` only on a positively idle empty prompt | WORKER-CONTRACT.md:136 |
| sweep `run`: collect, classify, render, `_publish`, print JSON; exit 2 usage/binding, 1 other | src/superclaude/cli/sweep/commands.py:242-288 |
| `_publish`: temp file + `os.link` to first free `<ts>-sweep[-n].md`, never overwrites; one report per run | commands.py:153-208 |
| `_check_output`: output must be `<root>/.dev/sweeps/` or below | commands.py:99-123 |
| Orca read allowlist (10 templates, 7 verbs), binary `orca-ide` | src/superclaude/cli/sweep/probes.py:43-60 |
| JSON v1: observed_at, collected, scope, sources[age_seconds], rows[row_id, class, waiting_kind, rule, evidence, notes, policy, person_started, safe_to_close], worktrees[...], waiting{a,b}, summary{counts,...}, report_path | src/superclaude/cli/sweep/report.py:613-695 |
| Dispatcher cron model: one entry, absolute paths, `flock(LOCK_EX|LOCK_NB)` skip of overlapping ticks | src/superclaude/cli/issue_watch/dispatch.py:1-10,154-171,449-451 |
| CronCreate only appears as an allowlist string | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:890 |
| `orca orchestration send --to <run:id\|dispatch:id>` types: status, dispatch, worker_done, merge_ready, escalation, handoff, decision_gate, question, heartbeat; "a sender in no Run must use run:<id>" | `orca orchestration send --help` (Orca 1.4.245-aidev02) |
| tests that pin the read-only contract | tests/sweep/test_readonly.py, test_probes_allowlist.py, test_cli_contract.py |

Consequences used by the brainstorm:

1. A wake is an Orca write; it cannot share the sweep package or its allowlist.
2. `sweep run` writes a report per call; calling it every few minutes would create a new file per tick even when nothing changed.
3. Fingerprint inputs must drop `observed_at`, `collected.*`, `sources[].age_seconds` and free-text `evidence`.
4. cron has no bound terminal, so `--run` must be explicit.
