<!-- /sc:issue feature template (simple). -->

## Feature Summary

Make `superclaude sweep run` print a short result and stop the sweep report repeating the same text.

## Problem Statement

`superclaude sweep run` prints its whole data structure to standard output: `payload = json.dumps(to_json(result, ctx, str(report)))` then `click.echo(payload)` (`src/superclaude/cli/sweep/commands.py:291-292`). On 2026-11-29 that was 491,640 bytes (about 480 KB) for 514 sessions and 25 worktrees. The Claude Code tool cut it off at about 2 KB with "Output too large", so the exit code and the two fields the `/sc:sweep` skill needs (`report_path` and `summary`, under 1 KB together) had to be recovered from a saved file. The skill (`~/.claude/skills/sc-sweep-protocol/SKILL.md`) takes only those two fields from the output.

The report file was 532,360 bytes and 2,413 lines (`.dev/sweeps/20261129-124815-sweep.md`). Measurements below are from one sweep and two read-only scripts on 2026-11-29.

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

## User Story

As a coordinator, I want a short sweep result and a report without repeated text, so that I can read the result without output truncation.

## Proposed Solution

1. Standard output carries a short result: the report path, the summary (counts, `total`, `visible`, `historical`, `bound_reached`, `total_is_lower_bound`) and nothing else that scales with the number of sessions or worktrees.
2. The report lists sessions it could not determine once, grouped by reason with a count and the identifiers, without repeating the same explanation text on every row.
3. Worktree package lists are stored once per distinct package, with each worktree pointing at the packages it holds.
4. The same source list does not appear three times in the report (header line, Source coverage, What I could not determine).

Constraints and open questions:

- The printed JSON is a documented contract: `to_json` in `src/superclaude/cli/sweep/report.py:614-617` is "the JSON v1 object (DESIGN 7.4): every key present, values sanitized but never cut", with `schema_version` 1. DESIGN 7.4 is `docs/designs/orchestrator-mode.md:567-605`. A shorter output is a schema decision (a new version, or a flag that selects it), not just a trim. Which one is open.
- UNVERIFIED: who else reads the full printed JSON besides the `/sc:sweep` skill (the coordinator's liveness pass, tests, scripts). Nothing was searched for other readers in the original measurement report. A quick checkout search of `src/`, `tests/`, `docs/`, `scripts/` and the sweep skill found: `tests/sweep/test_cli_contract.py:179-185,214-220,997-1039` parses stdout and checks sources, rows, worktrees and the v1 key set; `tests/sweep/test_readonly.py:375-386` parses `report_path`; `tests/sweep/test_report.py:941-951,959-978` consumes `to_json` directly; the installed and source skill parse `report_path` and `summary` (`~/.claude/skills/sc-sweep-protocol/SKILL.md:23-26`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md:23-26`). The design describes the skill consumer (`docs/designs/orchestrator-mode.md:567-605,668-669`). No additional production stdout consumer was identified in this limited text search; external consumers and the coordinator's actual runtime use remain UNVERIFIED. Issue #757 describes a proposed future direct JSON-builder consumer, not a verified running consumer.
- UNVERIFIED in the original measurement: whether the value 50 for the show cap is a default, a flag or a constant; it is split across Runs in `src/superclaude/cli/sweep/probes.py` (around line 148), which was not read in full. The quick pass found `Budget.__init__(shows: int = 50)` at `src/superclaude/cli/sweep/probes.py:124-134`; `share_shows` splits it across Runs and redistributes unused shares at `:145-169`, while `:207-208` formats the cap reason. The CLI creates `Budget()` at `src/superclaude/cli/sweep/commands.py:266` and its options at `:222-246` expose no show-cap flag. Whether the cap itself should rise is a separate question from the size.
- Verified 2026-11-29: the package lists repeat because each worktree of a repository carries its own checkout of the same tracked task folders. In all 10 large worktrees that still exist, every listed package id is tracked in git there (`git ls-files .dev/tasks`) and none is untracked. The five Coder worktrees share 93 of 95 distinct ids (98%); the five IronClaude worktrees share 175 of 203 (86%). A sixth IronClaude worktree (`issue-698`, 199 packages in the sweep) was removed after the sweep, so it could not be checked. The fix is therefore to store each package once per repository, not once per worktree.

## Acceptance Criteria

- [ ] The selected stdout contract supplies the report path and all named summary fields, with no output element scaling with session or worktree count; settle the version-versus-flag decision explicitly.
- [ ] Undetermined sessions appear once, grouped by reason with counts and identifiers, without repeated explanations.
- [ ] Each distinct package is stored once in the report and each worktree points to its packages.
- [ ] Source information is not repeated as the same list in the header, Source coverage and What I could not determine.
- [ ] Preserve the read-only rule and one report file; do not change classification.

## Out of Scope

Changing how sessions are classified, raising the show cap, and changing the read-only rule (the report stays the one file the sweep writes).

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/sweep/commands.py:222-248,266,281-292` — CLI options, collection, publication and stdout.
- `src/superclaude/cli/sweep/report.py:182-199,519-558,609-695` — repeated source locations, section sequence, renderer and v1 JSON builder. The footer also lists sources (`:541-543`), so inspect it when removing duplication.
- `src/superclaude/cli/sweep/probes.py:124-169,207-208` — budget default and per-Run sharing; cap changes are separate.
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md:23-26` and `~/.claude/skills/sc-sweep-protocol/SKILL.md:23-26` — stdout consumer.
- `docs/designs/orchestrator-mode.md:567-605` — documented v1 contract; `tests/sweep/test_cli_contract.py`, `tests/sweep/test_report.py`, `tests/sweep/test_readonly.py` — contract, report and write-boundary tests.

Quick static pass: Codegraph index_state=fresh, access=cli, checked_at=2026-11-29T14:14:40Z; graph lookups unavailable to this worker, so used Glob/Grep/Read. Auggie unavailable. No live sweep was run.

## Related Issues/PRs

- #590 — context, classification coverage: first live run classified 1 of 264 sessions, with a show cap of 50; its requested changes concern coverage, not smaller output.
- #766 — context, classification coverage: read workers show as Could not Determine; it asks for classification and probe corrections, not smaller output.
- #757 — context: run the coordinator sweep outside the session and wake it only on change; its goal is quieter scheduled operation, not a smaller sweep stdout/report payload.
- #706 — observer follow-ups, including sweep source and scale tests; possible relation.
- #534 — umbrella for the sweep's Phase 1 follow-ups, read in full on 2026-11-29 (body and 6 comments). No item asks for a smaller printed output or a report without repeated text, so it is not a duplicate. The one adjacent item is raising or paging the 50-read cap (child #590); that is out of scope here.
- #895 — run ledger for sweep.
- #409 — orchestration dashboard.
- #339 — orchestrator umbrella.

## Priority

Medium: planned feature, with degraded output size and a saved-file workaround.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: Decide the compact-output schema version or selection flag and compatibility for identified readers; update the contract in `docs/designs/orchestrator-mode.md` and the CLI in `src/superclaude/cli/sweep/commands.py` and `report.py`. Assumption: the plan must explicitly decide migration rather than silently breaking v1.
- Step 2: Rework report sections in `src/superclaude/cli/sweep/report.py` to group unknown sessions and share package/source information, preserving identifiers, counts and coverage; check the sweep skill and update it only if the selected contract requires it.
- Step 3: Update the tests below without changing classification or the single-report write boundary.

## Test plan

- Tests to add or change: `tests/sweep/test_cli_contract.py` for bounded compact stdout, all summary fields and the selected v1 compatibility path; `tests/sweep/test_report.py` for grouped reasons, identifiers, deduplicated packages and source coverage; `tests/sweep/test_readonly.py` for the one-report boundary. Assumption: synthetic fixtures with multiple sessions and worktrees are sufficient to exercise size scaling and preserve information.
- Regression gate: `make test`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: run `uv run pytest tests/sweep/ -v`, then the regression gate; confirm compact stdout has the promised fields, the report retains counts and identifiers without duplicated lists, and v1 handling follows the chosen decision.

<!-- sc:issue:create template=issue-feature-simple -->
