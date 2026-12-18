# Evidence validator result (agent `evidence-validator`, full re-read, received 2026-12-18)

Input: `REPORT.md.draft` (first draft). Result: `citations_total=74 citations_revalidated=71 citations_dropped=1 citations_inferred=2`. Suggested status from the validator: partial.

- VERIFIED 71. INFERRED-OK 2 (MF-5: `src/superclaude/cli/sweep/probes.py:2318-2326` and `plan:106`, tagged [INFERRED] in the draft, counted without re-reading as instructed).
- DROPPED 1: MF-3, claim "its cases need ... rule `fallback` and "result unknown" (`plan:96`)". `plan:51` and the rule half hold; `plan:96` has class `could not determine` and rule `fallback` but no result; "result unknown" appears only at `plan:94` (hand-built `Row(...)` cases in `tests/coord_watch/test_observation.py`, not `scan()` cases). Action taken: the "result unknown / `results` mapping" half was removed from MF-3 in `REPORT.md` and from Recommendation R-003 (dropped, not downgraded). `adversarial/merged-verdict.md` still contains the dropped half of MF-3 (it is an unedited debate artifact).
- Pass 2 table: six of six quotes MATCH their cited lines (`source.md:28` to `:33`).
- Arithmetic: confidence mean 0.8133 -> 0.81 correct; finding counts 2 blocking, 3 medium, 5 notes correct; coverage 12/17 = 0.7059 and 5/17 = 0.2941 correct.
- Wording items the validator raised and the orchestrator fixed: "FAIL from MF-1 alone" (now "would stay FAIL even if MF-2 were regraded"); `make lint` also runs the architecture lint (MF-4 sentence now says so).
- The validator did not check the Tier 1 card's 0.64.

Consequences: `evidence_validator_ran: true`, `citations_dropped: 1` forces `status: partial` (SKILL.md 11.2). `zero-drop-flag` does not apply.
