# /sc:analyze report: src/superclaude/cli/issue_pipeline (focus architecture, depth quick)

Run for issues #788 (C7), #789 (C8), #790 (C9), sub-issues of #716. Master checkout: f2894fc44 (2026-11-24). Source is read only; nothing was modified.

Codegraph: index_state=fresh, checked_at=2026-11-24T21:02:24Z; degraded: none (rows used only as leads, each confirmed by Read or Grep)

## Layout (codegraph_files, 10 files, 2122 lines)

`approval_record.py` (416, adoption and approval rows, locked), `cli.py` (489, verbs `adopt-create`, `adopt-mark`, `record-*`, `release-worker`, `complete`, `stage-status`), `complete.py` (431), `reads.py` (182, jq projections: the issue body and comment text never leave jq), `stage_predicates.py` (301), `brief.py` (80) with `templates/worker-brief.txt` (31 lines), `plan_hash.py`, `approval_line.py`, `release.py`.

## Architecture findings

| # | Severity | Finding | Evidence |
|---|---|---|---|
| A1 | Medium | The coordinator lifecycle (Task, worker-start, Dispatch id, Run binding, check-ins, worker_done) is prose in `src/superclaude/core/WORKER-CONTRACT.md:292-303`. No `/sc:coordinator` command or `sc-coordinator-protocol` skill exists on master (no match under `src/superclaude/skills` or `commands`). | Glob/ls of skills and commands |
| A2 | Medium | One per-issue record exists on master: the adoption row of `approval_record.py` (`adopt_create` :235, `adopt_mark` :268, states `reserved`, `started` with the Dispatch id, `uncertain`). The plan (SPEC FR-29, FR-84) says a different single record, `issues/<repo-key>__<N>.json`, replaces it; no code names `repo-key` (grep over `src/superclaude`: only an unrelated ccsession-tag script). The two designs disagree and master has the older one. | `approval_record.py:1-14`; SPEC.md:231, :244 |
| A3 | Medium | `brief.py` builds the worker brief from closed slots only (issue number, stage word, route, nonce); `test_fixed_lines_equal_the_contract_template_word_for_word` (`tests/issue_pipeline/test_brief.py:252`) pins the five fixed lines. The brief has no Fixes/Refs line, no secrets line, no round block, no regression-gate line. Every row stops before `/sc:implement`, and `Outward actions: none` (`worker-brief.txt:16`). | `brief.py:19-80`, `worker-brief.txt:8-17` |
| A4 | Low | `reads.py` and `stage_predicates.py` are built so no GitHub text reaches the coordinator; there is no body hash anywhere (grep `body_sha` in `src/superclaude`: no match; the only body-edit test is the watcher's `unchanged_since`, `issue_watch/predicates.py:275`). | `reads.py:7-9`, `stage_predicates.py:7-9` |
| A5 | Low | `closeout` already reads the PR's link as data (`closing`, `refs`, `none`) and reports `already_closed`; it does not depend on a worker's wording. | `sc-closeout-protocol/PROVENANCE.md:48`, `scripts/settle.sh:230,286,686,797`, `refs/settle.md:28` |

## Recommendations

1. Settle the single-record question (A2) before any C7 or C8 build, in one owner ruling.
2. Build the skill skeleton (A1) first; C7 to C9 add steps and templates to it.
3. Keep the brief closed-slot property (A3, A4) when adding any C8 or C9 text.

Full per-issue evidence is in `.dev/issuecleanup/a716/3/<issue>/findings.md`.
