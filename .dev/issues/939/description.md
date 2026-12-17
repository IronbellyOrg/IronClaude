# Description given to /sc:issue --create

Make `superclaude sweep run` print a short result, and stop the sweep report repeating the same text

## Problem

`superclaude sweep run` prints its whole data structure to standard output: `payload = json.dumps(to_json(result, ctx, str(report)))` then `click.echo(payload)` (`src/superclaude/cli/sweep/commands.py`, lines 291 and 292). On 2026-11-29 that was 491,640 bytes (about 480 KB) for 514 sessions and 25 worktrees. The Claude Code tool cut it off at about 2 KB with "Output too large", so the exit code and the two fields the `/sc:sweep` skill needs (`report_path` and `summary`, under 1 KB together) had to be recovered from a saved file. The skill (`~/.claude/skills/sc-sweep-protocol/SKILL.md`) takes only those two fields from the output.

The report file the command writes is larger than the printed output: 532,360 bytes and 2,413 lines (`.dev/sweeps/20261129-124815-sweep.md`).

## Measured on 2026-11-29 (one sweep, two read-only scripts)

Printed JSON, by top-level key:

| Key | Size | Share | Repeated text |
|---|---|---|---|
| `rows` (514 session rows) | 265.5 KB | 55% | `safe_to_close` is 86.2 KB with only 6 distinct values (1.0 KB if stored once); `evidence` is 43.3 KB with 7 distinct values (0.6 KB); `notes` is 34.2 KB with 9 distinct values (1.1 KB). About 160 KB is copies of about 3 KB of text. |
| `worktrees` (25 entries) | 155.7 KB | 32% | 148.8 KB is each worktree's `packages` list: 1,635 entries but only 309 distinct (about 28 KB). Five worktrees list 93 to 95 packages and six list 176 to 201. |
| `sources` (468 rows) | 57.9 KB | 12% | 360 are `orca worker-show` rows; 50 were read, 310 say "unscanned: show cap reached (50)" and 22 contract rows say "outside root". |
| everything else | under 1 KB | 0.2% | scope, summary, waiting, timestamps, report path |

Report file, by section (532 KB):

| Section | Size | Share |
|---|---|---|
| Sessions (514 rows) | 303.5 KB | 58% |
| Could not determine (the same 509 sessions listed again) | 99.9 KB | 19% |
| What I could not determine (the unscanned sources, 809 lines) | 44.8 KB | 8.6% |
| Source coverage (all 468 sources) | 40.3 KB | 7.6% |
| Header (one line that names every source again) | 22.6 KB | 4% |
| All remaining sections | 8.7 KB | 1.6% |

Why 509 of 514 sessions are "could not determine": 310 are cut by the show cap (50 `worker-show` reads), 149 have no Orca row, and each still gets a full row with the same long explanation text.

## What we want

1. Standard output carries a short result: the report path, the summary (counts, `total`, `visible`, `historical`, `bound_reached`, `total_is_lower_bound`) and nothing else that scales with the number of sessions or worktrees.
2. The report lists the sessions it could not determine once, grouped by reason with a count and the identifiers, and does not repeat the same explanation text on every row.
3. Worktree package lists are stored once per distinct package, with each worktree pointing at the packages it holds.
4. The same source list does not appear three times in the report (header line, Source coverage, What I could not determine).

## Constraints and open questions

- The printed JSON is a documented contract: `to_json` in `src/superclaude/cli/sweep/report.py` is "the JSON v1 object (DESIGN 7.4): every key present, values sanitized but never cut", with `schema_version` 1. A shorter output is a schema decision (a new version, or a flag that selects it), not just a trim. Which one is open.
- UNVERIFIED: who else reads the full printed JSON besides the `/sc:sweep` skill (the coordinator's liveness pass, tests, scripts). Nothing was searched for other readers in this report.
- UNVERIFIED: whether the value 50 for the show cap is a default, a flag or a constant; it is split across Runs in `src/superclaude/cli/sweep/probes.py` (around line 148), which was not read in full. Whether the cap itself should rise is a separate question from the size.
- UNVERIFIED: the package lists repeat because each worktree of the same repository holds its own checked-in copy of the task folders; only the repeat itself was measured.
- Out of scope: changing how sessions are classified, and the read-only rule (the report stays the one file the sweep writes).

## Related

- The `/sc:sweep` command (`~/.claude/commands/sc/sweep.md`) and its skill.
- Issue 534 (follow-ups from the read-only sweep) may overlap; its content was not read here.
