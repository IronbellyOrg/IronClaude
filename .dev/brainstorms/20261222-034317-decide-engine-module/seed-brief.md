---
topic: "Decide as a required review engine module: accept the decide finding kind and add an opt-in strict mode to the shared citation checker, advisory staying the default @.dev/issues/1041/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-22T03:43:17Z
---

# Seed Brief: decide-engine-module

## Problem Statement

The review engine refuses a findings-v2 line whose lens is `decide` (the closed tuple `LENSES` in `src/superclaude/cli/review/findings_v2.py:39`, with a literal error text at line 109 that lists only three kinds). Its shared citation checker (`check_citation_file` and `check_finding_citations` in `src/superclaude/cli/review/findings.py:164-214`) only returns flags and never fails the caller. Decide, the engine module that prepares owner decisions, already has code under `src/superclaude/cli/review/decide/`, so it cannot yet use either behaviour. Issue 1041 (owner-directed claim: "Claim issue 1041, full pipeline and submit") asks for exactly two engine edits and nothing else.

## Known Context

- The extraction of the checker into the shared module is already done (PR 1068, issue 1002, closed). Only the `decide` kind and an opt-in strict mode remain. The checker must be reused, never copied.
- Only one production caller of the checker exists: `verify_cmd.py:103` (`review verify-citations`). It writes flags and a re-read list and exits 0. In its output rows `advisory` is already `flag == "quote-not-found"`.
- `LENSES` is used only at `findings_v2.py:108`. Clustering (`cluster.py:126-146`) falls back to the first citation when no preferred role matches, so a `decide` finding already groups; a test must pin that, production grouping stays unchanged.
- Existing flags: `missing-file` (reasons `not-in-snapshot`, `outside-root`, `not-readable`), `out-of-range`, `quote-not-found`. A malformed citation is skipped by `check_finding_citations` (reported elsewhere by the block checker).
- Existing tests: `tests/review/test_review_verify_citations.py` (250 lines, asserts advisory success, unchanged cards, repeat-run output, and that no private checker remains in `verify_cmd`), `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_manifest.py` (805 lines; builds stages from the production tuple, so it does not independently pin it).
- The issue's allowed-file list omits `findings.py`, the checker's present home.
- Owner direction for this run: environment fixes allowed (make sync-dev, uv sync --extra dev, chmod 755); one full test run alone in the background; keep only summary and failure lines of full runs as evidence.

## Constraints

- Advisory behaviour stays the default; strict is opt-in per call (and, if exposed on the command, per flag).
- No new checker module; no change to the cluster fingerprint, the reflect contract, the manifest stage tuple or the meaning of the three existing lens values.
- Unknown lens values stay refused; a line lens that differs from the block lens stays refused; `deviation_class` rule for `reflect-post` stays.
- `review verify-citations` output on its existing fixtures is byte-for-byte unchanged by default.
- Nothing under `.claude/` is staged; `make sync-dev` / `make verify-sync` must pass; UV only.
- This branch opens one pull request (the issue asked for two); the pull request body uses `Refs` unless every acceptance criterion is delivered.

## Success Criteria

- A `decide` finding line and block validate; an unknown lens, and a line/block lens mismatch, are still refused with a message that lists `decide`.
- A test pins that a `decide` finding clusters by its first citation (resolved, unresolved, absent) without a production grouping change.
- A strict call of the shared checker fails hard on the defined citation problems; the default call only flags. Both are tested, and the new tests fail before the change.
- `review verify-citations` default output is unchanged on all existing fixtures.
- Manifest guard: default manifest output and stage tuple are pinned independently, and the 13 recorded manifests are either found and compared or the criterion is reported as unverified, never invented.
- `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect -q` pass.

## Open Questions

- Strict API shape: a `hard_fail: bool = False` parameter on `check_finding_citations` (and `check_citation_file`) that raises a named exception, versus a separate wrapper that inspects returned rows. Which exception type, and what does it carry (all failures or the first)?
- Which existing flags stop a strict call: `missing-file` and `out-of-range` surely; does `quote-not-found` (already marked `advisory` in the command rows) stop it, and is a skipped malformed citation a strict failure?
- Does the command get an opt-in `--strict` option (exit non-zero after writing `precheck.json`), or is strict API-only for Decide callers in this issue?
- How the allowed-file list is reconciled: add `findings.py` explicitly with the reason, and state the diff scope in the plan.
- How to meet the "13 recorded manifests" guard when no such fixtures are found: add an independent pinned-stage-tuple test plus an explicit unverified note, or search further.
- Two pull requests (issue text) versus one (this claim): how the plan keeps the two changes separately reviewable inside one branch (two commits).

## Enrichment Context

Codebase scan (quality_tier primary, Augment search plus direct reads); full table in `enrichment/codebase-context.md`. Research skipped: no external library is involved. Key facts: the checker already lives in `findings.py` and is "Advisory, never raises"; `verify_cmd.py:103` is its only production caller; `LENSES` is used only at `findings_v2.py:108`; clustering already falls back to the first citation.
