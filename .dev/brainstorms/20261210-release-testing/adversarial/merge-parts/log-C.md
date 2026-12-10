# Merge Log: Part C (sections 7 to 12)

Plan: `../refactor-plan.md` (Changes 26 to 30). Base: `../variant-1-architect.md` lines 179 to 278.
Output: `part-C.md`.

## Change 26: Coder pin and Coder rows before the template exists
- Status: Applied
- Source: V3 section 7 (skill only reads the pin and prints the commands); V1 D7.2 (stand-in); Shared decision 14
- Target: Base D7.1, D7.2 (table C1 to C6 kept word for word)
- Before: D7.1 had the skill run `gh workflow run` after asking; D7.2 left S9 MISSING until P5 or a waiver
- After: D7.1 reads the pin and prints two commands, runs neither, rows need `coder_pin=match`; D7.2 stand-in with `where=stand-in`, S9 `n/a` with no waiver, a stand-in row without evidence is MISSING
- Provenance tag: `Variant 3 (backend), Section ref: 7, merged per Change #26`; `Base (original, modified)` on D7.2
- Self-check: row list S1, S2, S3, S5, S6, S9, M2 kept; no waiver path for "not built yet"; UNVERIFIED line kept.

## Change 27: The record, its fields and how `release` reads it
- Status: Applied
- Source: V1 D8.1 to D8.5; V3 section 8; V2 section 8; Shared decisions 8 and 9
- Target: Base D8.2, D8.3, D8.4, D8.5 (D8.1 kept, shortened); new D8.7
- Before: `computed` plus `owner_decision`, `by_criterion`, `RECORD none|stale|nogo|incomplete|forged`, `check <40-hex>` argument, five checks
- After: fields add `verdict` and per-row `comment_id`, `result_sha256`; `check --staging --remote --repo [--head]` with exit 0, 1, 2 and the 8 tokens of Shared decision 8; refuse rule; `--head` pinned to `--match-head-commit`; D8.7 list of what brief 3 must accept
- Provenance tag: `Variant 3 (backend), Section ref: 8; Variant 2 (analyzer), Section ref: 8; merged per Change #27`
- Self-check: token list equals Shared decision 8 (none, head_moved, nogo, incomplete, author_untrusted, row_changed, scorecard_version, read_failed). Two executor choices to confirm: (a) I added a `not_applicable: [{row, reason}]` field so an `n/a` row and its reason are recorded and `check` can recompute; (b) the decision gives no token for a recomputed verdict of FAIL or for a written `verdict` that differs from the recomputed one, so I mapped FAIL to `nogo` and the mismatch to `row_changed`. Both stay inside the fixed token list; change them if the lead wants other wording.

## Change 28: Closing issue 429 and the parent
- Status: Applied
- Source: V1 D8.6; V2 section 8; INV-020
- Target: Base D8.6
- Before: the skill's PR carried `Closes #429`; parent closed by `release` at the tag
- After: 429 closes through `/sc:closeout` after negative-case tests and one scratch rehearsal, closing note lists three uncovered items (`Test` issue type, staging ruleset, `Tests` trigger); parent stays open until `release` tags; closing at go is named as lifting the one-candidate guard
- Provenance tag: `Base (original, modified): D8.6 replaced per Change #28`
- Self-check: no `Closes #429` remains; the parent closes at the tag only.

## Change 29: Boundary with post-release and the registration list
- Status: Applied
- Source: V1 sections 9 and 10; V2 sections 9 and 10; V3 section 10
- Target: Base sections 9 and 10
- Before: post-release read nothing from release-testing; registration list without negative record tests or fake `gh` and `git`
- After: workstream C tests the tag URL and may read the record URL (optional); registration adds negative record tests, fake `gh` and thin `git` wrapper (confirmed: `tests/skills/test_closeout_protocol.py` does this), a no-branch-name check, and the `grep -rn 'src/superclaude'` line last
- Provenance tag: `Base (original, modified)` on both sections
- Self-check: live checks on 10 Dec. `_EXPECTED_IDS` exists (`tests/core/test_how_we_work_routing_table.py:58`, subset check, no edit needed for a new row); `_OTHER_COMMANDS` exists (line 27, equality, no edit for a job row); the model-alias test exists (`tests/skills/test_model_alias_policy.py`, `test_frontmatter_model_is_an_alias_when_present`); `_POST_REFRESH_ADDITIONS` at `test_routing_refresh.py:37` and `NEVER_AS_WORKER` at `test_worker_contract.py:978` (the base said 974-986; the tuple now starts at 978); `WORKER-CONTRACT.md:24` holds the never-as-worker list. Whether the worker-contract test pins `gh` lines of scripts stays UNVERIFIED (it names closeout's two scripts at lines 2890 and 2892).

## Change 30: Deliberately left out and open questions
- Status: Applied
- Source: V1, V2, V3 sections 11 and 12; plan table "Changes NOT Being Made"; S-010
- Target: Base sections 11 and 12
- Before: section 11 had 13 bullets; section 12 had 9 questions
- After: section 11 is the de-duplicated union in four groups (every row of the plan table plus the V2 and V3 lists); section 12 has 12 questions in the order of Change 30, each with "Recommend:" and one line per answer, plus an UNVERIFIED paragraph
- Provenance tag: `Base (original, modified): union ... per Change #30`
- Self-check: 12 questions (cap is 12); question 4 carries the "not yet" recommendation; question numbers cited in sections 7 and 11 (7, 8, 3, 4, 1) match.

## Size and checks
- Base sections 7 to 12: 17,318 bytes. Part C: about 25.6 KB (+48 percent), over the plan's "about 25 percent" (about 21.6 KB). The overrun comes from the mandated pieces: the check contract and token list (section 8), the union of all cuts with reasons (section 11), and 12 questions with answer lines (section 12). Section 7's table is unchanged by the plan. The lead can cut section 11 reasons or section 12 answer lines if the cap is strict.
- No em or en dashes; no branch names typed except `main` in table row C2 (the Coder repo's own branch word, as in the base); no model set; nothing posted.
- Decision ids cited all exist in the base (D1.3, D1.6, D2.3, D2.4, D2.6, D2.7, D2.8, D3.3, D3.5, D4.1, D4.2, D5.1 to D5.4, D5.6, D6.2, D6.4); new ids are D8.7 only.

