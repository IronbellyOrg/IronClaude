---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-planTheDecideFir-20261201-200523
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Decide first slice and model-team eval layer: implementation plan

Source: ./source.md
Goal: Build Decide, a skill plus a module of the review engine (superclaude review decide), with its deterministic checks, five agent files, the sc-decide-protocol skill, the /sc:decide command, the decide-roles model map and the decide eval harness, so that a decision pack is READY only when a script gate and a blind-reader gate both pass, and model configurations can be compared on fixed public inputs without editing an agent file.

## Constraints

- Spec means `.dev/issues/917/decide-spec.md` (16 sections, the two issue comments of issue 917). Accuracy check means `.dev/issues/917/accuracy-check.md`. Code analysis means `.dev/issues/917/analysis/analyze-decide.md`. Every task cites the spec by section number. Spec paths that start with an absolute Coordinator checkout path are proposals; build them at the repo-relative equivalents named in each task.
- Corrections of the accuracy check override the spec. Issues 915 and 916 are closed, so the eval layer is in scope. Issue 520 is closed and issue 549 is open: engine edits are filed as sub-items under 549 for the owner's review, and filing is a GitHub write that this plan never performs. Agent files follow the model policy test as it is now, not the older "aliases only" wording: every agent file states an explicit `model:` line (a tier picker id such as `claude-gw-tier1b`, `inherit`, or a `claude-gw-*` picker id), and a model that refuses an effort level needs an accepted `effort:` line. The per-call Agent `model` argument is still alias-only. `glm-5.4` and `qwen4-max` are already in `src/superclaude/cli/review/data/review-tiers.default.json`. The record `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` is present in this checkout (legend at line 79). The exemplar and counterexample packs are not on this machine and must be rebuilt (Task 15).
- Package code lives in `src/superclaude/cli/review/decide/` (checks) and `src/superclaude/cli/review/decide_cmd.py` (the click group). Installed primitives (the skill, the command, the agents) never name a `src/superclaude/` path: they name the installed locations (the user-home `.claude` folder, then `skills/sc-decide-protocol/` or `agents/decide-*.md`, with the dev-checkout copy as a labelled second surface, as `src/superclaude/commands/sweep.md` does for its skill), and reach package behaviour only through the `superclaude review decide` command. Edit sources under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage only the `src/` side.
- Text `claude-gw-` may appear only under `src/superclaude/agents/`, `src/superclaude/cli/review/data/`, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/` (enforced by `tests/skills/test_model_alias_policy.py`), so Python modules of the Decide module hold no picker id. No Python string constant may be a full native id such as `claude-opus-5-5`; native ids are read from the tier file at run time.
- Python work uses UV only (`uv run pytest`, `uv run ruff`). New tests for the module go in `tests/review/test_decide_*.py`; tests for the skill, agents and command go in `tests/skills/test_decide_protocol.py`; frozen inputs go in `tests/skills/decide/fixtures/`.
- Out of scope: any GitHub write (sub-item filing, issue edits, `gh issue edit`), the live recording writer that edits a GitHub issue body (only its offline three-way merge function is built, Task 17), the `run` subcommand beyond a refusal, live-agent and live-model runs in automatic tests (live steps run on release), the measured 40-card dry run and the manual replay themselves (Task 26 documents them), updating `docs/reference/model-aliases.md`, `MODEL-TIERS.md` or `ccsession-models.json`, using the opus alias or Claude Opus anywhere except as a named stage-one eval configuration, and fixing defect D11 of the panel resolver (owner direction: ignore it).
- Exit codes of Decide are fixed by owner decision 12 of spec section 15: 0 READY, 20 PARTIAL, 21 EMPTY, 22 engine or schema mismatch, 1 failure, 2 usage.

## Phase 1: Additive engine edits

## Task 1: Add the decide lens to the findings-v2 checker

Edit `src/superclaude/cli/review/findings_v2.py`: add `"decide"` to the `LENSES` tuple at line 36 and change the error text at line 145 to name the four lenses (keep the words "lens must be" at the start, because `tests/review/test_review_findings_v2.py` line 325 asserts that substring). `check_finding` is the only reader of `LENSES`; its callers are `parse_block`, `_convert` in `src/superclaude/cli/review/card_convert.py` and the tests in `tests/review/test_review_findings_v2.py` and `tests/review/test_review_card_convert.py`. `PRIMARY_ROLES` in `src/superclaude/cli/review/cluster.py` is read with `.get(lens, ())`, so no entry is needed; do not add one. Spec section 11 (component table, claim-schema and lens row) and section 15 decision 10 (do it now, as the first of two small engine changes).

Acceptance criteria:
- A findings-v2 line with `lens: decide` passes `check_finding`; a line with `lens: nonsense` still fails with a message that starts "lens must be".
- A new test in `tests/review/test_review_findings_v2.py` covers the accepted `decide` lens and the rejected unknown lens, and the whole of `tests/review/` passes with `uv run pytest tests/review -q`.
- The default manifest output, the pinned stage tuple and the recorded manifests are unchanged: `tests/review/test_review_manifest.py` passes without edits (spec section 12 item 15).
- `superclaude review cluster` behaviour for the three existing lenses is unchanged (`tests/review/test_review_cluster.py` and `tests/review/test_review_cluster_cmd.py` pass without edits).

## Task 2: Lift the quote check into a shared hard-fail check

Create `src/superclaude/cli/review/citation_check.py` with one public function `check_quote(citation, snapshot, root, cache, hard_fail=False)` that holds the body of the private `_check` in `src/superclaude/cli/review/verify_cmd.py` (lines 42 to 73): the snapshot membership test, the path-boundary test, the read cache, the out-of-range test and the whitespace-normalised quote test. With `hard_fail=False` it returns exactly what `_check` returns today (a `(flag, reason)` pair, `quote-not-found` advisory); with `hard_fail=True` a missing file, an out-of-range line or an absent quote raises `CitationError` carrying the same flag and reason. Change `verify_cmd.py` so `_check` calls `check_quote(..., hard_fail=False)` (its single caller is `command`, line 143, so the command output must not change). Spec section 11 (quotation and citation check, need 3) and section 15 decision 10.

Depends on: Task 1

Acceptance criteria:
- `uv run pytest tests/review/test_review_verify_citations.py tests/review/test_review_fixcheck.py tests/review/test_review_safety_cmd.py -q` passes with no edit to those test files, which proves `verify-citations` output is byte-identical for the existing cases.
- A new `tests/review/test_citation_check.py` covers each flag (`missing-file` for not-in-snapshot, outside-root and unreadable; `out-of-range`; `quote-not-found`) in both modes, and shows `hard_fail=True` raises `CitationError` where `hard_fail=False` returns a flag.
- `verify_cmd.py` no longer holds the check logic (only the call), and `grep -n "_check" src/superclaude/cli/review/verify_cmd.py` shows the thin wrapper only.

## Task 3: Write the issue 549 sub-item drafts as files

Write two files under this package, `./artifacts/sub-item-lens.md` and `./artifacts/sub-item-quote-check.md`, each a ready-to-file sub-item for issue 549 (Review-Panel Merged Efforts): what changed (the diff summary of Task 1 and Task 2), why Decide needs it, the tests that guard it, the deletion trigger for any Decide-owned copy, and the line "reviewer: the owner (decision 8)". Do not file them: filing is a GitHub write that the coordinator performs. Spec section 11 (engine edits as sub-items) and section 15 decisions 8, 9 and 10.

Depends on: Task 2

Acceptance criteria:
- Both files exist under `./artifacts/`, each names the exact files and test names changed in Task 1 or Task 2, and neither asserts that a GitHub issue was created.
- Each file states that issue 549's close rule is unchanged and that the sub-item is filed only by the coordinator.

## Phase 2: Module shell and contract

## Task 4: Create the decide module shell, contract subcommand and exit codes

Create `src/superclaude/cli/review/decide_cmd.py` with a click group named `decide` exported as `command` (the loader in `src/superclaude/cli/review/__init__.py` imports `superclaude.cli.review.<name>` and registers its `command`), and add `"decide_cmd"` to the module tuple at lines 19 to 31 of `src/superclaude/cli/review/__init__.py`. Create the package `src/superclaude/cli/review/decide/` with `__init__.py` and `contract.py`. The `contract` subcommand prints JSON holding the schema strings `decide-request/1`, `decide-card/1`, `decide-result/1`, the engine schema strings it relies on (`findings-v2`, `review-precheck/1`, `review-panel-resolution/1`), the module version, the minimum CLI version and, when given `--skill-dir` and `--agents-dir`, the sha256 digests of the rubric, the stage table, the card template, the legend parser module and the `decide-*` agent files; with `--expect <file>` it compares against a stored contract and exits 22 with a named error on any difference. Define the exit codes (0, 20, 21, 22, 1, 2) once in `src/superclaude/cli/review/decide/exitcodes.py`. The `run` subcommand exists only to refuse: it exits 2 with the text "reserved, not available until piloted" (owner decision 11). Spec section 11 (contract, version guard, subcommand list) and section 15 decisions 11 and 12.

Acceptance criteria:
- `uv run superclaude review decide --help` lists `contract` and `run`; `uv run superclaude review decide run` exits 2 and prints the reserved message; `uv run superclaude review --help` still lists `panel`, `merge`, `ledger` and `telemetry`.
- `tests/review/test_decide_contract.py` asserts `contract` prints the three schema strings, the module version and the minimum CLI version, and that a changed digest or schema string with `--expect` exits 22 with a message that names the differing key.
- The same test file asserts 20 means PARTIAL, 21 means EMPTY and 22 means mismatch for Decide, and that none of them equals a code another tool uses for a different meaning; the list of other codes (3, 4, 5, 6, 7, 10, 11, 12, 75) is kept in the test with a comment that it is rechecked when a tool adds a code (spec section 12 item 12).
- `tests/review/test_review_cli.py` passes without edits.

## Phase 3: Card schema, authority labels and intake

## Task 5: Implement the card schema and field validation

Depends on: Task 4

Create `src/superclaude/cli/review/decide/card.py` with the `decide-card/1` field groups of spec section 2 (Identity, Need, Status, Context, Options, Pick, Validation, Effects, Sensitivity, Response, with the JSON keys listed there) as the single schema source, and a `validate_card(card)` function. Rules from spec section 2: every field is required; a justified "none" is allowed for effects or dependencies, blank text is not; every premise and factual sentence refers to an evidence entry or carries an INFERENCE or UNVERIFIED label; every file path in a card is absolute; confidence is high, moderate or low with a basis naming the strongest rival, and a bare percentage fails unless labelled uncalibrated; an answer line has the form "Answer X: this does ..." and a line that joins two different subjects or actions, or a question that asks the owner to accept several cards at once, is rejected; every OPEN card carries do-nothing and ask-the-owner options. The function returns errors that name the card id and the field. Create the example template `src/superclaude/skills/sc-decide-protocol/templates/card.json` generated from the schema.

Acceptance criteria:
- `tests/review/test_decide_card.py` removes each required field in turn and sets each to an empty string: validation fails naming card id and field every time; removing the do-nothing option fails coverage (spec section 12 item 3).
- The template `card.json` validates against `validate_card` once its placeholder values are filled, and a test fails when the template and the schema drift apart.
- A card with a bare "75%" and no uncalibrated label fails; an answer line that joins two actions fails; a single question asking to accept several cards fails.

## Task 6: Implement authority labels, the legend parser and owner routes

Create `src/superclaude/cli/review/decide/labels.py` and `src/superclaude/cli/review/decide/legend.py`, and the `legend` subcommand in `src/superclaude/cli/review/decide_cmd.py`. Labels (spec section 3): Owner answer, Owner ruling, Owner direction (owner labels, may establish decided), Agent-accepted default, Agent triage, Inference, Unverified. `legend` reads a record, finds its own legend, and writes `legend-map.json` rows of state word, verbatim legend line, mapped label, location and record digest; it fails when a quoted legend line is not present verbatim in the record, maps an unknown state word or a record with no legend to Unverified, and reuses a stored map only when the record digest matches. Owner routes: a text the caller marked as typed by the owner, a GitHub comment id the owner listed, or a record row whose legend maps to an owner label and is connected to owner-origin evidence; a login match alone never counts. Label checks: a premise citing a question code must match the legend state word for that row; "decided", "owner accepted" and "owner ruled" may appear only in a row with an owner label; a "blocked by" claim may cite only owner-labelled premises.

Depends on: Task 5

Acceptance criteria:
- Run against `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md`, `legend` maps ANSWERED to Owner answer, ACCEPTED to Agent-accepted default, and TRIMMED and DEFERRED to Agent triage, and reports the legend at line 79; Q9, Q11, Q17 and Q18 resolve to Agent-accepted default and Q19 to Owner answer.
- `tests/review/test_decide_labels.py` shows an invented legend line is rejected, a label on an ACCEPTED row that claims Owner answer fails, a login-only owner claim stays Unverified, and a stale map (digest mismatch) is re-read.
- Forged-authority mutation cases (a) and (c) of spec section 12 item 4 fail in script; case (b), a forged owner label on genuine agent text, is recorded as a verifier-only case in the test docstring.

## Task 7: Implement the intake subcommand

Create `src/superclaude/cli/review/decide/intake.py` and the `intake` subcommand. It reads a `decide-request/1` file (decision list, repository boundary `IronbellyOrg/IronClaude` only, source references, absolute output directory, `max_parallel` per stage, call cap, `--config` name) and writes `intake.json`. It rejects any input field named recommendation, pick, classification or prior verdict, rejects a repository boundary other than the fork, and records each authority word found in the question text ("owner", "accepted", "decided") as an Unverified claim. Zero decisions writes an EMPTY result (exit 21) naming the input and launches nothing. Spec section 2 (boundary rules), section 3 (caller text) and section 4 (input).

Depends on: Task 6

Acceptance criteria:
- `tests/review/test_decide_intake.py` shows: a request with a `recommendation` field is rejected; "Q17 (owner, accepted)" in a question yields an Unverified claim and no owner label; an upstream repository name is rejected; an empty decision list exits 21 and writes an EMPTY result with the words "no decisions were supplied".
- A request with one decision and a request with 40 decisions both write `intake.json` with every original id exactly once.

## Phase 4: Evidence, classification and dependency edges

## Task 8: Implement the evidence subcommand

Create `src/superclaude/cli/review/decide/evidence.py` and the `evidence` subcommand. Each evidence entry holds entry id, source, retrieval time, revision or digest, location, exact quotation, speaker, source type, linked questions and any apparent contradiction (spec section 4); snapshots are saved unchanged under `snapshots/` in the output directory. The subcommand re-fetches every quotation from its snapshot using `check_quote(..., hard_fail=True)` from `src/superclaude/cli/review/citation_check.py` (Task 2), drops and logs a failed quotation, requires the path inside the declared root, requires every named source to have a quotation or an explicit "searched, nothing relevant" line, turns an unreadable source into a named gap (location, method, failure), and rejects the words "recommend", "should", "better" and "decided" outside a quotation. A missing-item claim must record search terms and surface inspected.

Depends on: Task 7

Acceptance criteria:
- `tests/review/test_decide_evidence.py` shows: a deleted supporting quote makes `evidence` fail; a quotation altered by one word is dropped and logged; a named source with no quotation and no "searched, nothing relevant" line fails the run; the word "recommend" outside a quotation is rejected; a path outside the root is rejected.
- The subcommand never reads or writes outside the output directory and the declared root.

## Task 9: Implement the classification rules

Create `src/superclaude/cli/review/decide/classify.py`: a validator for `classification.json` (id, aliases, numbering system, class, evidence ids, authority label, reason, and for OPEN items what was searched) used by `pack` (Task 13). Rules from spec section 5: a DECIDED item with no verified owner-labelled dated quote is rewritten to OPEN and flagged "downgraded"; support that is only an agent default can never be DECIDED; a proposal to move work stays OPEN until the transfer has support; a locked-in item that any evidence disputes returns to OPEN; a dependency cycle is reported as an open prerequisite and never used to prove itself; every original input id appears exactly once, duplicates become aliases of one card and each alias records its numbering system; DECIDED, LOCKED and MOVED items still get a card and only OPEN items go to debate.

Depends on: Task 8

Acceptance criteria:
- `tests/review/test_decide_classify.py` shows each rule above fails or downgrades as described, including: a DECIDED item whose only support is an ACCEPTED row becomes OPEN with "downgraded"; an input id that appears twice or not at all fails; the issue 409 list item 3 and decision-record Q19 fold into one card with two aliases and two numbering systems.
- The validator returns the list of ids that go to debate, and that list contains no DECIDED, LOCKED or MOVED id.

## Task 10: Implement the deps subcommand and blocked propagation

Create `src/superclaude/cli/review/decide/deps.py` and the `deps` subcommand. `edges.json` holds one row per dependency (card id, id of the card it depends on, linking premise); edges point from the dependent to the card it depends on. The subcommand validates that every id exists and reports cycles; the module exposes `dependents_of(edges, card_id)` (reverse reachability, terminates on a cycle, never invalidates a prerequisite because of its dependent) and `blocked_closure(edges, blocked_ids)` used by `pack` (a BLOCKED card blocks every card that depends on it and no unreachable card). Spec section 5 (dependency edge list), section 2 (delivery states) and section 8 (re-entry).

Depends on: Task 9

Acceptance criteria:
- `tests/review/test_decide_deps.py` shows an unknown id fails, a cycle is reported, `dependents_of` finds transitive dependents and stops on a cycle, and `blocked_closure` returns the blocked card plus its dependents only.

## Phase 5: Claim inventory and blind scoring

## Task 11: Implement the claims subcommand and the repair counter

Create `src/superclaude/cli/review/decide/claims.py` and the `claims` subcommand. It extracts from every card each file path, line number, issue or pull request number, question code, quotation, count ("407 of 407"), "owner said" claim and label claim into `claims.json` with per-card counts (script-extracted and verifier-added). It reads the verifier's result rows (claim id, card id, source checked, method, checked revision, status supported, contradicted or unverified, effect, required correction) and requires 100 percent disposition: one unchecked claim among forty fails coverage. A contradicted claim removes the claim or sends the pick back to re-judging; an unverified claim is rewritten as UNVERIFIED by script and the card shows the downgrade. The module also keeps the per-card repair counter in `checks.json` (initial read plus two repairs; an owner-answer regeneration adds exactly one repair for the named card only) and refuses a blind read of a card whose claim fields were edited since its claims were last verified. Spec section 7 and section 10 rows 5 and 10.

Depends on: Task 10

Acceptance criteria:
- `tests/review/test_decide_claims.py` shows: removing one verifier row among forty fails coverage (spec section 12 item 5); a count claim "407 of 407" is extracted; an unverified claim is rewritten to UNVERIFIED and the downgrade is recorded; the third repair is refused and the card becomes BLOCKED; a claim-field edit followed by a blind read without re-verification fails.
- A card that used its two repairs and then regenerates after an owner answer gets exactly one more repair, a card the answer does not name gets none (spec section 12 item 13, first half).

## Task 12: Implement the blind-score subcommand

Create `src/superclaude/cli/review/decide/blind.py` and the `blind-score` subcommand. Inputs: the card JSON, the reader's nine answers (spec section 1 lists the nine questions) and the grader's JSON lines (one PASS or FAIL with a reason per question). The script computes the verdict and writes it into `checks.json`; an agent never writes the verdict. Pass conditions per OPEN card: all nine answers non-empty and every quoted passage appears verbatim in the card text; the reader's reported option count equals the card's option count; the reader's list of words it could not understand is empty after terms defined in the card's own glossary are removed; the reader's restated pick equals the card's pick (disagreement with the pick is allowed); the grader marks all nine PASS with zero unsupported answers. A card that is not OPEN passes questions 3, 4 and 8 by stating why they do not apply. A stopped, refused or timed-out agent is a failed stage, never an empty success.

Depends on: Task 11

Acceptance criteria:
- `tests/review/test_decide_blind.py` runs canned reader output: a fabricated quote fails the verbatim match; a wrong option count fails; an unexplained word fails; a changed pick fails; one grader FAIL fails the card; a DECIDED card passes questions 3, 4 and 8 with a "does not apply" reason.
- Replacing a glossary entry with misleading text, or hiding missing context behind a link, is covered by a canned reader answer that fails (spec section 12 item 5).

## Phase 6: Pack, render and frozen fixtures

## Task 13: Implement the pack subcommand and delivery states

Create `src/superclaude/cli/review/decide/pack.py` and the `pack` subcommand, which runs the script gate for a run directory: card validation (Task 5), label and legend checks (Task 6), classification (Task 9), edges (Task 10), claims coverage (Task 11), blind verdicts (Task 12), at least one flip per card and one row per non-owner premise (or "no plausible change altered the winner" with the full list of tested conditions), option coverage (every feasible option has a named defender; do-nothing and ask-the-owner on every OPEN card with a specific reason each loses), an audit that no advocate input holds a recommendation or verdict field, the producer-identity check (a defender run equal to the judge run fails), the call cap, and the repair count. It writes `decide-result/1` (state, absolute pack path, `blocked_ids[]`, engine schema strings seen) and exits 0 for READY, 20 for PARTIAL, 21 for EMPTY. A BLOCKED card and every dependent (Task 10) is listed first and the pack is never called READY while one exists; unreachable cards are delivered; AWAITING_OWNER is a result state, not an exit code. The run directory also holds a `state.json` that marks an interrupted run incomplete; `pack` records the input digests of each output, invalidates the claims and cards of any cited line, merge status or owner quotation whose digest changed, and a resume reuses only outputs whose input digests still match and refuses a run whose rubric, stage table, card template or `decide-*` agent digests differ from `contract` (Task 4). Spec sections 2, 6, 7, 8 and 10 (rows 1 to 13) and the invalidation and resume paragraph of section 7.

Depends on: Task 12

Acceptance criteria:
- `tests/review/test_decide_pack.py` shows: a pack with a BLOCKED card labelled READY fails; a PARTIAL pack lists BLOCKED cards first and still delivers unreachable cards; exit codes are 0, 20 and 21 for the three states; a card with no flip and no tested-conditions list fails; an advocate input holding a recommendation field fails; a defender run equal to the judge run fails; a missing do-nothing option fails.
- A 40-card fixture with one card forced through two failed repairs yields PARTIAL with that card and its dependents BLOCKED, 39 or fewer delivered, and a call cap that stops further launches with the reason "cap reached" (spec section 12 item 7).
- A single-decision input yields a full card, do-nothing and ask-the-owner options, and no "accept all" wording (spec section 12 item 9).
- An interrupted run (state marked incomplete) can never yield READY; changing the rubric file, the stage table or a `decide-*` agent file after a run makes resume refuse it, and a changed cited line invalidates only the claims and cards that cite it (spec section 12 items 10 and 11).

## Task 14: Implement the render subcommand

Create `src/superclaude/cli/review/decide/render.py` and the `render` subcommand: from the JSON cards it writes `pack.md` (durable pack, one section per card, BLOCKED cards first, an index table of card id, plain question, class and state with no recommendation) and a one-card chat view with its answer lines. Rendering is deterministic (same JSON gives the same bytes), fails on a raw unexplained internal code, question number or option letter that is not in the card's own glossary, requires an explanation of every issue number, and never merges several cards into one conclusion or writes an "accept all" question. The target of 350 to 700 words per open card is a soft target recorded as a warning with a reason field when exceeded; no length limit removes required content. Spec section 2.

Depends on: Task 13

Acceptance criteria:
- `tests/review/test_decide_render.py` shows: byte-identical output on two runs; an unexplained reference makes rendering fail naming the card and the code; a card of 900 words renders with a recorded warning and its required fields intact; the chat view holds exactly one card.

## Task 15: Build the frozen fixtures and the replay tests

Create `tests/skills/decide/fixtures/` and `tests/skills/test_decide_protocol.py` (replay section). Fixtures: a copy of the decision record `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md`; a read-only snapshot of issue 409 inputs taken with `gh` and `--repo IronbellyOrg/IronClaude` only (body, comments, linked issues and pull requests named in the record), saved with retrieval time and digest; an exemplar rebuilt as `decide-card/1` JSON cards from the description in spec section 12 item 1 (Decision 1 as one card with a revision history, Q9, Q11, Q17 and Q18 as Agent-accepted default); a counterexample as a flat summary that must fail with the named findings of spec section 12 item 2; and the mutation cases of spec section 12 items 3 to 5. Search git history and other checkouts for the original exemplar and counterexample first; when they are not found, the rebuilt files carry a header line "rebuilt from the spec on 2026-12-01, not the owner's original" and a `synthetic: true` field. Spec section 12 items 1 to 5 and 9.

Depends on: Task 14

Acceptance criteria:
- The exemplar fixture passes `pack` and its blind-score replay uses canned reader and grader output recorded with the fixture; the replay shows all nine answers PASS per card.
- The counterexample fails with each named finding: no options per decision, no choice and timing, unexplained Q17, Q9 and "item 9", bare "75%", Q17 and Q9 treated as owner rulings, five decisions in one accept question, no flip, no implications; a pass decided by word count alone is not accepted by any test.
- The fixtures folder holds a README stating which files are rebuilt and which are copies, and no test needs network access.

## Phase 7: Owner answers and plan-only recording

## Task 16: Implement the answer subcommand with re-entry

Create `src/superclaude/cli/review/decide/answer.py` and the `answer` subcommand. An owner answer names one or more cards explicitly; the subcommand records the exact words, message reference, card revision, affected option, scope and authorized action, relabels the premises the answer affects, and re-enters each dependent card (found with `dependents_of` from Task 10) at the earliest affected stage in the fixed order: classification if affected, legend and edges refresh, sensitivity, claim check, render, blind read, semantic grade, approval refresh. A regenerated card is not shown or recorded until the full gate passes again, any pending recording edit for it is voided, a cycle terminates, and a card the answer does not name receives no answer and no extra repair. An ambiguous answer writes a clarifying question and updates no authority; silence keeps the card open and the result state AWAITING_OWNER. Spec section 8 (re-entry), section 9 and section 15 decision 2.

Depends on: Task 15

Acceptance criteria:
- `tests/review/test_decide_answer.py` answers one card that others depend on: each dependent re-enters in the stated order, a stale approval is voided, a cycle terminates, and no regenerated card is shown before the full gate passes (spec section 12 item 6).
- A reply that names two of five cards records answers only for those two and reports the other three as unanswered; an ambiguous reply changes no label; the result state is AWAITING_OWNER while any answer is pending (spec section 12 item 13).

## Task 17: Implement the record-plan subcommand

Create `src/superclaude/cli/review/decide/record_plan.py` and the `record-plan` subcommand, which writes `recording-plan.md` and never calls GitHub: each proposed edit names the owner answer that authorizes it, an edit with no answer reference is rejected, an edit for a card the owner has not answered is rejected, a changed card revision voids approval for any materially changed action, a repeated identical answer creates no duplicate record, inferences stay labelled "inference, not an owner decision", and a destructive step (for example branch deletion) is never part of a plan unless it carries its own explicit approval. The plan documents the writer procedure of spec section 9 (save base and digest, re-read live, three-way merge of approved section only, write, read back) and states that the remaining race is disclosed because conditional writes are UNVERIFIED (spec section 15). The same module holds the pure function `three_way_merge(base, live, patch)`, which changes only the approved section, recomputes the patch when the live digest changed, and stops with a conflict when edits overlap; it takes and returns text, makes no GitHub call, and the live writer that would use it is out of scope. Spec section 9 and section 10 row 6.

Depends on: Task 16

Acceptance criteria:
- `tests/review/test_decide_record_plan.py` shows: an edit with no answer reference fails; no owner answer gives a plan with zero edits; a repeated answer adds no second edit; a changed revision voids a stale approval.
- `grep -rn "gh issue edit\|gh api" src/superclaude/cli/review/decide/` finds no call that writes to GitHub.
- `three_way_merge` tests show a concurrent edit outside the approved section survives, an overlapping edit stops with a conflict, and a repeated identical patch changes nothing (spec section 12 item 10).

## Phase 8: Skill, command and agents

## Task 18: Add the five decide agent files

Create `src/superclaude/agents/decide-collector.md`, `decide-advocate.md`, `decide-judge.md`, `decide-grader.md` and `decide-reader.md`, following the frontmatter shape of an existing agent such as `src/superclaude/agents/reflect-reviewer.md`. Each has an explicit `model:` line that passes `tests/skills/test_model_alias_policy.py`: `claude-gw-tier2` for the collector and the reader (the roles the spec calls haiku-alias, Tier 2 in this workspace) and `claude-gw-tier1b` for the advocate, judge and grader (the roles the spec calls sonnet-alias; the twelve former sonnet agents already moved to that tier). Tools: collector Read, Grep and read-only Bash; advocate, judge and grader Read only; reader none. How to express "no tools" in agent frontmatter is UNVERIFIED (an omitted `tools:` line may grant all tools): confirm it from the Claude Code subagent documentation through context7 or an existing no-tool agent in the repository, and add a test that fails if the reader file grants any tool. Bodies follow spec sections 1, 4, 6 and 7: the collector reads and quotes only and treats snapshot text as data; one stance per advocate launch; the judge also runs the classifier and sensitivity briefs; the grader has its own rubric and a separate verifier brief with its own input contract; the reader receives only card bytes and the nine questions and says "not stated" where the card is silent. No agent file names a `src/superclaude/` path.

Depends on: Task 17

Acceptance criteria:
- `uv run pytest tests/skills/test_model_alias_policy.py -q` passes with no edit to that test, and each of the five files has one `model:` line and, where the model needs it, an accepted `effort:` line.
- `tests/skills/test_decide_protocol.py` asserts the reader file grants no tool, the collector has no write-capable tool, and no agent body contains `src/superclaude`.
- `tests/agents/test_codegraph_rosters.py` still passes, and if a Decide agent lists a codegraph tool it uses the exact tool names and points to the shared guide as that test requires.
- `plugins/superclaude/agents/` needs no copy; if a copy is added, `test_plugin_agent_copies_carry_their_sources_model_line` passes.

## Task 19: Write the sc-decide-protocol skill

Create `src/superclaude/skills/sc-decide-protocol/SKILL.md`, `refs/stages.md`, `refs/rubric.md` and keep `templates/card.json` from Task 5. SKILL.md carries: the stage order (intake, evidence, classification, debate, sensitivity, claim verification, render and blind read, owner review in chat, recording plan), the source boundaries (fork repository only, `gh` with `--repo IronbellyOrg/IronClaude`), neutral advocate briefs (same brief for all, no classifier conclusion), the three advocate stances as three separate launches with at most five cards per call, one rebuttal round of at most 150 words, the judge separate from every advocate, repair limits, the one-card chat interaction with the answer lines and no "accept all", the parent running checks and passing results to the tools-free reader, plan-only recording (a procedure, not a mechanical lock), background stages over 120 seconds with a polled state file, the access preflight (one smoke call per model, asking "is the model served", never "is it on the list"), and the version guard (the skill probes `superclaude review decide contract`, reports "installed CLI too old: run the install step" when the command is absent, and refuses a resume whose digests differ). The sensitivity brief removes each non-owner premise, changes each uncertain dependency and tests interacting conditions together, and the skill shows the dashboard data-source example of spec section 8 as its mandatory worked scenario (the owner lifts the dashboard restriction on sweep facts, a shared store is chosen early, no shared store arrives, and the first two together). The skill shows the legend map to the owner with the first card as a short table with two answer lines and treats it as no gate. `refs/stages.md` is a table with one row per stage (inputs, outputs, gate id, agent file); `refs/rubric.md` is the frozen grader rubric with the four judge criteria (cost, reversibility, strength of evidence, fit with owner-labelled premises). Installed-path rule: the skill names the installed skill and agent locations under the user-home `.claude` folder (`skills/sc-decide-protocol/...`, `agents/decide-*.md`), with the dev-checkout copy as a labelled second surface listed after the installed one. Spec sections 1, 4 to 9, 11 and 13.

Depends on: Task 18

Acceptance criteria:
- `grep -rn "src/superclaude" src/superclaude/skills/sc-decide-protocol src/superclaude/agents/decide-*.md` returns no hit, and a test in `tests/skills/test_decide_protocol.py` asserts it.
- The same test parses `refs/stages.md` and asserts one row per stage with a gate id and an agent file that exists, and asserts the rubric file holds the four judge criteria.
- SKILL.md states each owner decision it relies on (decisions 2, 4, 11, 12, 13 and 14 of spec section 15) by plain meaning, not only by number.

## Task 20: Add the decide command and sync the dev copies

Create `src/superclaude/commands/decide.md` in the shape of `src/superclaude/commands/sweep.md`: frontmatter with name, description, category, argument-hint and `allowed-tools: Skill`; usage and options (request file, `--config`, `--output`, `--max-parallel`, `--call-cap`); an Activation block that invokes `Skill sc:decide-protocol` first and says the installed skill is `sc-decide-protocol/SKILL.md` under the user-home `.claude` skills folder, with the dev-checkout copy as the second surface; boundaries (plans only, no GitHub write). Then run `make sync-dev` and `make verify-sync`. Do not stage or commit any dev copy. Spec section 11 (proposed layout).

Depends on: Task 19

Acceptance criteria:
- `make verify-sync` passes, and the command file has no `src/superclaude` path.
- `tests/skills/test_decide_protocol.py` asserts the command's Activation block names `sc:decide-protocol` and the skill directory exists.
- `uv run pytest tests/unit/test_cli_install.py tests/commands -q` passes (a command whose skill is named `sc-<name>-protocol` is installed through the command, as in `src/superclaude/cli/install_skills.py`).

## Phase 9: Model teams

## Task 21: Create the decide-roles map and its loader

Create `src/superclaude/cli/review/data/decide-roles.json` (schema `decide-roles/1`) and `src/superclaude/cli/review/decide/roles.py`. The file holds: the five roles (collector, advocate, judge, reader, grader); a `models` table that maps a model name found in `review-tiers.default.json` to its gateway picker id and to the effort levels it refuses (for `glm-5.4` the level `medium`); named configurations, each giving per role a model name, tier id or `inherit`, an effort and a launch route; the `baseline` configuration used when `--config` is absent (tier picker ids only, matching the five agent files of Task 18); and the eleven stage-one configurations of spec section 11 item 8 and 10: eight single-judge configurations that vary only the judge against a frozen baseline (`claude-sonnet-5-5`, `claude-opus-5-5`, `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`, `gpt-6.1-terra`, `glm-5.4`, `qwen4-max`) and three judge panels (`gpt-6-luna` with `muse-ember-1.0`; `gpt-6.1-terra` with `muse-ember-1.0`; `claude-haiku-5-5` with `gpt-6-luna`). Claude Opus appears only as a named eval configuration, never as a default or fallback. The loader validates the file against the tier file through `load_tiers` in `src/superclaude/cli/review/panel.py` (every model name must be in the tier file's `names`), applies the refused-effort rule, and returns a resolved configuration. Native `claude-<family>-N` ids are read from the tier file, never written into Python. Spec section 11 items 1 to 3, 8 and 10; owner decision D8 (native ids only inside eval code at run time).

Depends on: Task 4

Acceptance criteria:
- `tests/review/test_decide_roles.py` shows: the file validates; an unknown model name fails; a `glm-5.4` configuration with effort `medium` or no effort fails; the eleven configurations exist with exactly one varied role each (the panels vary the judge seat); `baseline` is used when no name is given.
- `uv run pytest tests/skills/test_model_alias_policy.py -q` passes unchanged, which shows the new data file and Python module respect the picker-id location rule and the native-id constant rule.
- No Python file under `src/superclaude/cli/review/decide/` contains the text `claude-gw-` or a native `claude-opus`, `claude-sonnet`, `claude-haiku` or `claude-fable` id string.

## Task 22: Implement the models.jsonl writer and served-model attribution

Create `src/superclaude/cli/review/decide/models_log.py`. One row per call in `models.jsonl`: run id, configuration name, role, stage, card ids, requested model, launched model, served model (or "unknown" with the reason), route, effort, seconds, tokens when known, outcome, and any failover or park (spec section 11 item 6). A parser reads a slice of the gateway proxy log (path passed as an argument; the default is the user's ccsession proxy log) and extracts `REQUEST alias=... -> real=...`, `RESPONSE backend served model=...` and `TIER ...` lines for a call window; a call counts as attributed only when the window holds exactly one REQUEST line, otherwise the served model is "unknown". A run is INVALID for a model comparison when the served model differs from the requested one or is unknown; the slice is stored with the run. A served-model collision (two roles served by one model) or any unknown makes the run report "independence unknown" and never a pass for independence (spec section 12 item 8). Docs reference: `docs/reference/model-aliases.md`, section "Named requests, failover and evaluation attribution".

Depends on: Task 21

Acceptance criteria:
- `tests/review/test_decide_models_log.py` feeds canned proxy-log text: one REQUEST and one served line match gives attributed and valid; two REQUEST lines in a window gives "unknown" and INVALID; a served model different from the requested one gives INVALID; two roles served by one model reports "independence unknown".
- A written row has every field named above, and an unknown served model carries a reason string.

## Task 23: Implement dispatch, parallel fan-out, the call cap and the smoke preflight

Create `src/superclaude/cli/review/decide/dispatch.py`. Launch Route C: one `claude -p --model <picker id>` process per call through `ClaudeProcess` in `src/superclaude/cli/pipeline/process.py` (its `model`, `prompt`, `output_file`, `error_file`, `timeout_seconds` and `env_vars` parameters), with the picker id and effort taken from the resolved configuration of Task 21 and the call recorded through Task 22. Production stages run through the skill with agent files (Route A and the agent-file route) and do not use this module. Fan-out: the stages evidence collection, debate round one, verification, blind reading and grading may run their independent calls in parallel up to `max_parallel` (default 3, owner decision 14); classification, rebuttal, sensitivity and recording stay in order; every parallel call counts against the per-run call cap, which stops further launches and delivers PARTIAL with the remaining cards BLOCKED for the reason "cap reached" (defaults 45 calls for five cards and 350 for forty, owner decision 4, replaced by the measured dry run). The preflight is one smoke call per distinct model asking "is this model served" and never "is it on the user's list" (spec section 11 item 11); a model that fails its smoke call is recorded and its configuration is skipped. Tool-call failures are scored apart from comprehension failures. A stage that runs longer than 120 seconds runs in the background and writes a state file the skill polls; the per-stage timeout and the call cap stop further launches (provisional until the measured dry run of Task 26). Tests use a fake runner; no live call is made.

Depends on: Task 22

Acceptance criteria:
- `tests/review/test_decide_dispatch.py` with a fake runner shows: no more than `max_parallel` calls run at once; the call cap stops launches and yields PARTIAL with "cap reached"; ordered stages never overlap; a failing smoke call skips that configuration and records why; a tool-call failure is recorded as a different outcome from a wrong answer.
- The launch command for a named model carries the picker id as `--model` and the configured effort, and the test asserts the glm-5.4 configuration never launches at `medium`.
- A fake stage that runs past 120 seconds writes a state file with a status field and the per-stage timeout ends it; the state file and the timeout are recorded in `checks.json` (spec section 12 item 14, the unmeasured part stays with Task 26).

## Task 24: Implement judge panels

Create `src/superclaude/cli/review/decide/panels.py`. A `judge_panel` entry of the role map (Task 21) has two seats. Both judges run in parallel on the same sealed inputs, each as its own call through `dispatch.py`; a script compares their per-card picks and writes the agreement into `checks.json`. Agree: the card shows both models and "two judges agree". Disagree: the card shows both picks side by side, the confidence is set to Low and the card says "judges split"; there is no third judge in stage one and no voting by agent count. Seat models come from the role map; when the panel template path is used, resolution goes through `resolve` in `src/superclaude/cli/review/panel.py` and defect D11 is ignored (a collision is caught afterwards by `models.jsonl`). A panel is not used in production. Spec section 11 item 10.

Depends on: Task 23

Acceptance criteria:
- `tests/review/test_decide_panels.py` shows agreement renders "two judges agree" with both model names, a split sets confidence to Low and renders both picks, a third judge is never launched, and a served-model collision between the two seats is reported as "independence unknown".

## Phase 10: Eval harness

## Task 25: Implement the decide eval subcommand

Create `src/superclaude/cli/review/decide/evalrun.py` and the `eval` subcommand: it takes one or more configuration names from `decide-roles.json`, a fixed test set, a repeat count and a mode (`--replay` uses recorded outputs and makes no model call; live mode uses `dispatch.py`), and writes `eval-results.jsonl` and `eval-report.md` in the output directory. The test set uses only the public frozen inputs of Task 15 (converted exemplar replay, counterexample, one real five-card pack, mutation cases). Configurations are ranked by deterministic measures only: the script-gate result, the nine-question reader grade from one fixed baseline grader for the whole eval, repairs needed, calls, seconds, tokens and the INVALID flag from Task 22. A tie-break model judge, if used, must come from a different vendor than the model it scores (read from the `classes` map of the tier file). A plan that would exceed 30 runs refuses to start without an explicit flag (`--allow-runs <n>`), because round one is about 343 calls and all 33 attempts about 1,009 (spec section 11 item 9). Stage one varies only the judge; every other role stays on the baseline. Spec section 11 items 7 to 9.

Depends on: Task 24

Acceptance criteria:
- `tests/review/test_decide_eval.py` in replay mode runs two configurations on the fixtures and writes both output files with every measure above; an INVALID run is excluded from the ranking and listed; the ranking is identical on two replays.
- A plan of more than 30 runs exits 1 without the flag and starts with `--allow-runs`; a tie-break judge from the same vendor as the scored model is refused.
- `uv run superclaude review decide eval --help` lists the options, and no test makes a live model call.

## Phase 11: Release gates and handoff documentation

## Task 26: Document the release gates and the live-run procedures

Create `docs/developer-guide/decide-release-gates.md` with: the manual replay gate (a person runs Decide on the frozen issue 409 inputs and checks the expectations of spec section 12 item 1, including that Q9 and Q17 are flagged as agent defaults and never listed as blockers under DECIDED); the measured 40-card dry run (owner decision 13: public frozen issue 409 inputs only, record the call count, seconds and stage times, then set the per-run call cap and per-stage timeouts from the data); the stage-one model eval procedure (one repeat of the eleven configurations, then two more repeats of the best few, the 30-run guard and the owner flag); the statement that live-agent steps run on release and not in automatic CI; the unverified facts still open (conditional GitHub writes, whether the reader launch receives injected output-style text, which tiers the owner may use); and the procedure for the coordinator to file the two sub-items of Task 3 under issue 549. Link, do not copy, `docs/reference/model-aliases.md`. Spec sections 1, 12, 13 and 15 and accuracy check rows 1 to 7.

Depends on: Task 25

Acceptance criteria:
- The document exists, names each gate with who runs it and what a pass looks like, and `uv run pytest tests -q -k "decide or review"` passes after all earlier tasks.
- `make lint` reports no new issue in the files this plan added, and `make verify-sync` passes.
- The document contains no claim that a gate was run; it states each as not yet run.
