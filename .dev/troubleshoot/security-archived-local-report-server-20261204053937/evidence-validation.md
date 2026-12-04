# Evidence Validation Report

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-719/.dev/troubleshoot/security-archived-local-report-server-20261204053937/REPORT.md.draft
**Timestamp**: 2026-12-04T05:44:47Z
**Persisted by**: orchestrator, on receipt of the evidence-validator agent result (agent has Read/Grep/Glob only)
**Total citations**: 7 (Evidence items 1-7)
**Verified**: 4
**Dropped**: 1 (Evidence 7 as worded; reworded, not deleted)
**Passed through (command, no reexec)**: 2
**Suggested report status**: partial

No structural FAIL fired and A8 did not fire, so there is no blocked contribution. The partial comes from the dropped citation.

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line (capture) | `artifacts/archived-page-ensure-server.txt:12-21` (archived `page.py:318-327`) | verified |
| 2 | file:line (capture) | `artifacts/archived-common.txt:5-8` (archived `common.py:59-62`) | verified |
| 3 | file:line (capture) | `artifacts/archived-page-ensure-server.txt:8` (archived `page.py:314`) | verified; the `return` is at capture line 9, so widen to `:8-9` |
| 4 | file:line (stdlib) + behaviour-definition | stdlib `http/server.py` lines 674, 780, 789; row 1 | verified; should also name `translate_path` (837) so the cited lines carry "serves files under the root"; listing happens only when there is no `index.html` (`server.py:781`) |

Provenance limit: items 1-3 verify against capture files only; the git tag objects are not readable by the validator.

## Dropped citations

| # | Type | Location | Reason | Recommended action |
|---|------|----------|--------|--------------------|
| 1 | observation-file cite | Evidence 7: `tier1-observation.md` items 3, 4, 5, 8 | snippet-mismatch: the draft said one search for `http.server`, `SimpleHTTPRequestHandler`, `serve_forever`, `HTTPServer(` and port `8765` "finds only the ccsession gateway proxy and test fakes". Item 3 searched `src plugins scripts tests` with a narrower pattern (`http\.server.*--directory\|--directory.*coordinator\|SimpleHTTPRequestHandler\|serve_forever`); item 8 ran the wider pattern only outside `src`, `tests`, `plugins`, `.dev`. | Reword to cite each search with its actual pattern and scope. |

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| 1 | Evidence 5: `ls src/superclaude/skills/agent-work-report` | Not re-executed; `tier1-observation.md` item 1 matches |
| 2 | Evidence 6: `git ls-tree -r --name-only HEAD \| grep -i 'agent-work-report'` | Not re-executed; `tier1-observation.md` item 2 matches (count 2 on `HEAD` and `origin/integration` `6edf3355ef6b5769af343df9517d9745208374a4`) |

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no | — | — | Diagnosis headline is the literal `UNDETERMINED`, not an enum token; calibrated 0.30 |
| A2 | skipped | — | — | input absent: diff_path (null) |
| A3 | no | — | — | Date `2026-12-04T05:43:55Z` is not later than artifact mtime + 5 min and not `T00:00:00Z` |
| A4 | no | — | — | `Closure verdict: not_applicable` is in the contract set |
| A5 | skipped | — | — | `candidate-fixes.md` absent (Tier 2 did not run); no consensus claimed |
| A6 | skipped | — | — | no Reference-context value or probe rows |
| A7 | skipped | — | — | input absent: producers_path (null) |
| A8 | no | — | — | `OBSERVE-VIA: nobody`; non-CI run site |
| A9 | skipped | — | — | no reference-arm capture |
| A10 | skipped | — | — | input absent: tasklist_path (null) |

## Notes

- Skipped inputs: `assertion_skipped: A2 (diff_path)`, `A7 (producers_path)`, `A10 (tasklist_path)`; A6 and A9 skipped (no probes); A5 skipped (no `candidate-fixes.md`).
- A5 and A1 ambiguities: either literal reading would also give partial, which is already the status.
- Unresolved placeholder: draft line 12 `**Duration**: __DURATION__` must be filled before publishing.
- Observation item 4: `ss -ltnp | grep ':8765'` was recorded as printing `no listener on 8765`; that text came from a `|| echo` wrapper, so the cited command string differs from the command run.
- Uncited sub-claim: "any Host header" has no citation; disclosed in Grounding Gaps.
- Item 8 wording: ".dev hits are gateway test fakes" is slightly stronger than captured ("where shown").
