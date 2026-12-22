# Codebase context (quality_tier: primary; Augment search plus direct Read of the cited lines)

Baseline: this worktree is at `origin/integration` 7efa22639 (no drift).

| Path | Fact (read this run) |
|---|---|
| src/superclaude/cli/review/findings_v2.py:39 | `LENSES = ("spec", "reflect-pre", "reflect-post")` |
| src/superclaude/cli/review/findings_v2.py:104-109 | line/block lens mismatch refused; `effective` not in LENSES refused with "lens must be spec, reflect-pre or reflect-post" |
| src/superclaude/cli/review/findings_v2.py:111-113 | `deviation_class` required only when lens is `reflect-post` |
| src/superclaude/cli/review/findings.py:164-198 | `check_citation_file(citation, snapshot, root, cache) -> (flag, reason)`; docstring says "Advisory, never raises"; flags missing-file / out-of-range / quote-not-found |
| src/superclaude/cli/review/findings.py:201-214 | `check_finding_citations(finding, snapshot, root, cache)` rows `(i, c, flag, reason)`; malformed citations skipped |
| src/superclaude/cli/review/verify_cmd.py:76-144 | only production caller; writes `<out>/panel/precheck.json`; `advisory` = `flag == "quote-not-found"`; exits 0 |
| src/superclaude/cli/review/cluster.py:126-146 | primary citation falls back to first citation |
| LENSES / hard_fail grep over src/ | `LENSES` in review is used only in findings_v2.py; no `hard_fail` in review |
