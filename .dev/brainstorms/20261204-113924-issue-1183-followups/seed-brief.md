---
topic: "Follow-ups from the issue 721 wrap-up: seven open items on the evidence-based claim estimate (spec-route derivation, table header, headline rounding, working-hours figures, refused rebuild, review notes) @.dev/issues/1183/issue-summary.md"
domain: code
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-04T11:40:00Z
---

# Seed Brief: issue-1183-followups

## Problem Statement

Pull request 1181 switched the claim to the evidence-based estimator and used the class median as the effort estimate. Seven review follow-ups were left open because none was High, P1 or security. The most important is item 2: after the switch nothing re-derives the `spec-route:` line from the new complexity word, so an issue the worker called simple or medium (`spec-route: design`) that the lookup now calls complex keeps `design`. A launched agent then skips the brainstorm step the complex rule requires. The other six items are a misleading table header, an unrounded headline figure, small "working hours" numbers, an unexplained refused dataset rebuild, a missing statement of the owner's decision on issue 721, and five minor review notes.

## Known Context

- Source of truth for the items: issue 1183 (`gh issue view 1183`), `.dev/issues/1183/issue-summary.md`. Every item is still open on origin/integration.
- Item 1: the owner decided on 3 Dec 2026 not to wait for shadow data; issue 721 has no comment saying so. Only the coordinator writes to issues, so this worker can draft the text but never post it.
- Item 2: `refs/estimate.md` (spec-route ownership table, lines 33 and 40) says `spec-route:` stays as the worker wrote it; `refs/claim.md` has no derivation step; `templates/launch-prompt.md` line 59 reads it to pick the stage.
- Items 3 and 4: `src/superclaude/cli/estimate/estimate_table.py` lines 119-124 hardcode the header policy values; `estimate_lookup.py` `_headline` (about line 1470-1484) prints the median unrounded while the basis line prints `p50 5.08`.
- Item 5: class medians are 6.74 h (Feature complex) and 5.08 h (pooled complex) against recorded 24-48 h estimates. No launch level changes.
- Item 6: `estimate rebuild 4af79006e845 --rescan-transcripts` refuses because the git-ignored `survey-local.json` no longer hashes to the first manifest value; the 55 public records did not change; cause not proven.
- Item 7: five small notes (docstring fallback cases, a lost `overhead is None` assertion, `rebuild.py` docstring, literal command line in the band evidence file, stale `fresh-build.py` path at `dataset-rebuild-20261203.md:47`).
- Dev-checkout rule: edit `src/superclaude/`, then `make sync-dev`; never stage `.claude/`.

## Constraints

- This stage produces requirements and a design only. No implementation, commit or push at the spec stage.
- A worker never posts an issue comment or changes an issue, label or Project field; the coordinator does.
- No Orca link flags for this repo; nothing touches SuperClaude upstream.
- Installed primitives must not name `src/superclaude/...` paths (they run in other projects).
- Changes to `estimate-table.json` or the constants block must keep claims reproducible (header must match the values the lookup actually uses).
- Items 2, 5 and 6 contain owner decisions; a design may recommend but must mark what needs the owner.

## Success Criteria

- Item 2 has one concrete rule: which complexity words map to which `spec-route:` value, where the derivation step lives (claim step, lookup script output, or both), and a test or check that fails if it regresses.
- Items 3 and 4 each have a specific fix (or a stated decline with reason) and a regression test.
- Items 5 and 6 each end as either a stated explanation in `refs/estimate.md` or a recorded decision to leave as is, with the evidence path.
- Item 7: each of the five notes is fixed or dropped with a one-line reason.
- Item 1 has the exact comment text ready for the coordinator to post, since this worker cannot post it.
- The requirements are small enough to implement in one pull request with a bounded diff and name every file touched.

## Open Questions

- Item 2: should the lookup script emit a derived `spec-route:` (single place) or should the claim step compute it from the complexity word (two places to keep in sync)? What does a worker-written `design` on a complex result become: overwritten, or flagged?
- Item 2: does a complex result with a stated "Done when" list still go to brainstorm (the issue summary rule: "always for Complex") and does the reverse (estimator says medium after the worker said complex) ever downgrade to design?
- Items 3 and 4: fix the header in code (read the constants block) or regenerate `estimate-table.json`? Round the headline with the existing `format_decimal` or a new helper, and to how many decimals?
- Item 5: document in `refs/estimate.md` only, or also relabel the headline so "hours" is not read as a planning size?
- Item 6: is a bounded investigation of the hash mismatch worth doing now, or is documenting the refusal and keeping the fresh-build path the right call?
- Item 1: the owner decision text, and which later step carries it to the coordinator.

## Enrichment Context

Sources: codebase (quality_tier `fallback_1`: the Augment search returned HTTP 503, so codegraph search plus direct Grep/Read were used) and research-deep (`primary`). Full artifacts: `enrichment/codebase-context.md`, `enrichment/research-deep.md`. Graph tokens: `graph:codegraph_search spec_route` (3 rows, leads only; every fact below was read from the file).

- Item 2 has more consumers than the issue names. `cli/issue_pipeline/route_floor.py` already reads the `Complexity:` line of the summary and enforces brainstorm-then-design for a feature of medium or complex complexity, but only for a claim made WITHOUT `--stage`; a `--stage spec` claim skips it (`refs/claim.md` Wave 5 step 2a), so for the watcher path `spec-route:` is the only guard. `cli/issue_pipeline/brief.py` reads the route for the spec stage; `templates/launch-prompt.md:59` tells the agent to follow it.
- Item 2 is pinned by tests that say the opposite of the change: `tests/skills/test_issue_estimate_claim_wiring.py` (Step 4b text "`spec-route:` stays", and byte-equal `spec-route` line before and after `apply`), `tests/skills/test_issue_estimate_apply.py:1242` ("never the lookup script's line"), and `tests/issue_pipeline/test_brief.py:103` (named "the spec judgment is recorded in issue-summary, not decided by code"). A design must change these deliberately.
- Item 3: `estimate_table.py:119-125` hardcodes `primary_idle_s: None`, `clock_end: None` and the illustration quantiles; the owner values live only in the constants block of `refs/estimate.md`, which the table build does not read.
- Item 4: `estimate_lookup.py:1484` formats the exact p50; the basis line shows two decimals.
- Item 6: the evidence file already names a probable cause (the local survey file was rewritten after commit `6e3cad939` moved non-public rows; the old content is not stored), so "not proven" means "cannot be proven".
- Research: a derived field stored beside its source goes stale unless one writer updates both or readers derive it (single-source-of-truth rule); mechanical mappings belong in deterministic code; headline medians in the published examples are rounded to whole or one or two figures; cycle time (active working time) and elapsed time are routinely confused, so name which one a figure is. Nothing found on re-deriving a design-versus-brainstorm route.
