# Merge Log: issue 950 worker Stop hook spec

## Metadata

| Field | Value |
|---|---|
| Base | Variant A (`blind/variant-A.md`) |
| Executor | merge-executor |
| Plan | `adversarial/refactor-plan.md` (22 changes, R-01 to R-22) |
| Output | `/home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/issues/950/worker-spec/nested/adversarial-1/merged-output.md` (374 lines) |
| Changes applied | 22 of 22 (21 applied as planned, 1 modified in placement) |
| Status | Success (document status inside the file stays `partial`, as planned) |
| Timestamp | 2026-11-30 |

## Changes Applied

| Change | Result | Provenance tag | Validation |
|---|---|---|---|
| R-01 | applied | Base (original, modified) - S-preamble replaced | Latest-candidate rule, 256 KiB tail then 64 KiB head, Orca row match, `worker-list` fallback (3 pages, `--limit 20`); no first-entry rule left |
| R-02 | applied | Base (original, modified) - table per R-02 | Per-signal failure tables present in Worker identity and Delivery state |
| R-03 | applied | Base (original, modified) - session-id gate dropped | Session id is a log diagnostic only; no gate anywhere |
| R-04 | applied | Variant B/C, probe-resolution "New evidence" | Subsection "Observed Orca facts" with all measured figures; hook-shell calls marked GATED |
| R-05 | applied | Base (original, modified) | Orca row first, receipt rule, first-generation rule, transcript lag allows |
| R-06 | applied | Base (original, modified) | Old E7 and the "Ask timeout and resume" paragraph removed; pending ask is block cause B2 with `ask --resume <message_id>`, ID-only command, unknown ID allows, one block per ID |
| R-07 | applied | Base (original, modified) | Allow table E1 to E8 (E7 = S6 interrupt AND later handoff write, last 16 entries) and Block table B1, B2; combined reason |
| R-08 | applied | Variant C, "Block message and loop/spam control" | Cap 2 per dispatch ID, state layout, lock, reserve-before-emit, event key, 14-day cleanup, log mode never reserves |
| R-09 | applied | Variant C, "Block message" | I/O contract table: named fields only, empty stdout on allow, JSON with exit 0 on block |
| R-10 | applied | Base (original, modified) | Two-sentence default, pending-ask variant, handoff hint only for S6 |
| R-11 | applied | Base (original, modified) | Mode table: file `off` wins, then env `SUPERCLAUDE_WORKER_STOP_GUARD`, file, `log`; no `disabled` file; mode_source and mtime logged |
| R-12 | modified | Base (original, modified) | Budgets live in the "Budgets" subsection of the installer section; Delivery state carries a one-row pointer to it (plan named both places) |
| R-13 | applied | Variant C, "Log-only rollout" | Log field groups, no transcript text, rotation at 1 MiB, logging failure allows |
| R-14 | applied | Base (original, modified) | `:999` rewrite, `:217` and `:1184` recheck, fixture list, sync steps; line cites checked against the repo (below) |
| R-15 | applied | Variant B/C | P1 to P3 and the P2 matrix, including positive control, negative controls, S3 sweep, hook-shell `orca_exit=0` |
| R-16 | applied | Base (original, modified) | 11-row table with likelihood and impact |
| R-17 | applied | Variant B "Risks"; probe-resolution INV-017 to INV-019 | "What this hook does not do" placed after Risks |
| R-18 | applied | Base (original, modified) | Seven rows; row 1 rewritten; rows 6 and 7 added |
| R-19 | applied | coordinator addendum, change 2 | Second work item with gap, three requirements, idle-detection rule, file targets (unverified ones marked UNVERIFIED), "own plan and owner's go" |
| R-20 | applied | Base (original, modified) | Six questions, two answer lines each |
| R-21 | applied | Base (original, modified) | Decision summary rewritten as a table |
| R-22 | applied | document header | Provenance comment, status `partial`, INV-018, INV-019, INV-020 and INV-007 listed, convergence note |

Repo facts verified read-only: `_FRESHNESS_SCRIPTS` at `install_hooks.py:42`, iterated at `:269`; `_merge_settings` at `:303`; `hooks.json` has `SubagentStart` (`:159`), `SubagentStop` (`:179`), no `Stop`, and the launch guard timeout 5 at `:120-121`; `tests/cli/test_install_hooks.py` lines `:217`, `:999`, `:1184`; `tests/hooks/test_launch_level_guard*.py` exist; WC-3, WC-5, WC-14 and S3 to S12 exist in `src/superclaude/core/WORKER-CONTRACT.md`. Dropped as unconfirmed: the blind copies' line cites for `install_hooks.py:62-64`, `:82-88` and `:386-411` (replaced by the comment cites `:63` and `:73-87` and by the function name), and every contract line number (cited by rule id instead).

## Post-Merge Validation

### Structural integrity

| Check | Result |
|---|---|
| Heading hierarchy | H1, then 12 H2 in the base order (Decision summary, Worker identity, Delivery state, Exceptions and allow-list, Block message and loop/spam control, Log-only rollout and kill switch, Installer, Risks, What this hook does not do, Second work item, Acceptance-criteria mapping, Open questions); H3 only under an H2; no gaps |
| Placeholders | No `FILL:` markers left |
| Provenance | Header comment plus 18 `Source:` tags |
| Normalisation | No `~/.model` paths; installed hook path is `~/.claude/hooks/worker-stop-guard.sh`; the repo script path appears only in the installer section; no model names |
| Length | 374 lines (target 450 to 700 at most; the spec is shorter because it uses tables) |

### Internal references

| Kind | Total | Resolved | Broken |
|---|---|---|---|
| E-rule references (E1 to E8) | 10 | 10 | 0 |
| B-rule references (B1, B2) | 9 | 9 | 0 |
| Owner-question references (1, 3, 4, 5) | 5 | 5 | 0 |
| Section-name references (Budgets, Delivery state, Installer section, phases P1 to P3) | 7 | 7 | 0 |
| INV ids (defined by `debate/probe-resolution.md`, noted in the label paragraph) | 10 | 10 | 0 |
| **Total** | **41** | **41** | **0** |

### Contradiction re-scan

| Item | Result |
|---|---|
| Old E7 "pending ask allowed" | Gone everywhere; the only phrase left is the sentence stating there is no such rule |
| Mode precedence | File `off` wins in the mode table, Decision summary, and open question 6 |
| Session-id gate | Dropped; session ID appears only as a diagnostic |
| Cap | 2 per verified dispatch ID in the Decision summary, E8, Loop control, B2 and open question 5; no "3" or "lifetime" cap left |
| `SC_WORKER_STOP_GUARD`, `disabled` file, `<sid>.count` | Mentioned only as removed |
| `E9` | Appears once, as a proposed future row inside an owner-question answer, not as an existing rule |
| New contradictions | None found |

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 22 | 22 (21 as planned, 1 modified in placement: R-12) | 0 | 0 |
