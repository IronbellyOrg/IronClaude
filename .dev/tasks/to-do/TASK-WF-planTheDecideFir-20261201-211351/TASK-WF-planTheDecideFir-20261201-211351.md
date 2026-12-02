---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-planTheDecideFir-20261201-211351
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Decide first slice and model-team eval layer: implementation plan (revision 1)

Source: ./source.md
Goal: Build Decide, a skill plus a module of the review engine (superclaude review decide), with its deterministic checks, five agent files, the sc-decide-protocol skill, the /sc:decide command, the decide-roles model map and the decide eval harness, so that a decision pack is READY only when a script gate and a blind-reader gate both pass, and model configurations can be compared on fixed public inputs, with attributable served models, without editing an agent file.

## Constraints

- Spec means `.dev/issues/917/decide-spec.md` (16 sections, the two issue comments of issue 917). Accuracy check means `.dev/issues/917/accuracy-check.md`. Code analysis means `.dev/issues/917/analysis/analyze-decide.md`. Review report means the reflect review of the first version of this plan (named in `./source.md`). Every task cites the spec by section number. Spec paths that start with an absolute Coordinator checkout path are proposals; build them at the repo-relative equivalents named in each task.
- Corrections of the accuracy check override the spec. Issues 915 and 916 are closed, so the eval layer is in scope. Issue 520 is closed and issue 549 is open: engine edits are filed as sub-items under 549 for the owner's review, and filing is a GitHub write that this plan never performs. Agent files follow the model policy test as it is now, not the older "aliases only" wording: every agent file states an explicit `model:` line (a tier picker id such as `claude-gw-tier1b`, `inherit`, or a `claude-gw-*` picker id), and a model that refuses an effort level needs an accepted `effort:` line. The per-call Agent `model` argument is still alias-only. `glm-5.4` and `qwen4-max` are already in `src/superclaude/cli/review/data/review-tiers.default.json`. The record `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` is present in this checkout (legend at line 79). The exemplar and counterexample packs are not on this machine and must be rebuilt (Task 15).
- Decided in this plan, for the owner to confirm (each one resolves a conflict the review report found): the spec says the role map baseline holds aliases only (l.369) and also that every stage-one role except the judge stays on Claude Sonnet 5.5 (l.375). This plan keeps two things apart: the production `baseline` configuration (tier picker ids that match the five agent files) and the frozen stage-one eval baseline (every role on `claude-sonnet-5-5`), and l.375 governs the stage-one eval grid only. Ranked eval calls run one at a time so each call's proxy-log window holds only its own lines, with a REQUEST line only when the request names a gateway model (M-02); parallel fan-out stays for production stages and for unranked runs. Evidence quotations in Decide are checked strictly verbatim (spec l.201) through an added `strict` option, while the engine's `verify-citations` keeps its whitespace-normalised behaviour (spec l.401).
- Stop point (owner decisions 8 and 10): Tasks 1 and 2 ship as two separate small engine pull requests before any Decide code, and Task 3 ends with a handoff file that tells the coordinator to file them. Task 4 and every later task start on a branch created after the coordinator reports both engine pull requests merged or accepted for owner review, as `./artifacts/engine-pr-status.md` records (M-06). The executor of this plan stops after Task 3 until then.
- Package code lives in `src/superclaude/cli/review/decide/` (checks) and `src/superclaude/cli/review/decide_cmd.py` (the click group). Installed primitives (the skill, the command, the agents) never name a `src/superclaude/` path: they name the installed locations (the user-home `.claude` folder, then `skills/sc-decide-protocol/` or `agents/decide-*.md`, with the dev-checkout copy as a labelled second surface, as `src/superclaude/commands/sweep.md` does for its skill), and reach package behaviour only through the `superclaude review decide` command. Edit sources under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage only the `src/` side.
- Text `claude-gw-` may appear only under `src/superclaude/agents/`, `src/superclaude/cli/review/data/`, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/` (enforced by `tests/skills/test_model_alias_policy.py`), so Python modules of the Decide module, the skill and the command hold no picker id. No Python string constant may be a full native id such as `claude-opus-5-5`; native ids are read from the tier file at run time.
- Python work uses UV only (`uv run pytest`, `uv run ruff`). New tests for the module go in `tests/review/test_decide_*.py`; tests for the skill, agents and command go in `tests/skills/test_decide_protocol.py`; frozen inputs go in `tests/skills/decide/fixtures/`.
- Out of scope: any GitHub write (sub-item filing, issue edits, `gh issue edit`), the live recording writer that edits a GitHub issue body (only its offline three-way merge function is built, Task 17), the `run` subcommand beyond a refusal, live-agent and live-model runs in automatic tests (live steps run on release), the measured 40-card dry run and the manual replay themselves (Task 26 documents them), updating `docs/reference/model-aliases.md`, `MODEL-TIERS.md` or `ccsession-models.json`, using the opus alias or Claude Opus anywhere except as a named stage-one eval configuration, and fixing defect D11 of the panel resolver (owner direction: ignore it).
- Exit codes of Decide are fixed by owner decision 12 of spec section 15: 0 READY, 20 PARTIAL, 21 EMPTY, 22 engine or schema mismatch, 1 failure, 2 usage.

## Phase 1: Additive engine edits and the stop point

## Task 1: Add the decide lens to the findings-v2 checker

Edit `src/superclaude/cli/review/findings_v2.py`: add `"decide"` to the `LENSES` tuple at line 36 and change the error text at line 145 to name the four lenses (keep the words "lens must be" at the start, because `tests/review/test_review_findings_v2.py` line 325 asserts that substring). `check_finding` is the only reader of `LENSES`; its callers are `parse_block`, `_convert` in `src/superclaude/cli/review/card_convert.py` and the tests in `tests/review/test_review_findings_v2.py` and `tests/review/test_review_card_convert.py`. `PRIMARY_ROLES` in `src/superclaude/cli/review/cluster.py` is read with `.get(lens, ())`, so no entry is needed; do not add one. Spec section 11 (component table, claim-schema and lens row) and section 15 decision 10 (do it now, as the first of two small engine changes). This edit ships as its own pull request.

Acceptance criteria:
- A findings-v2 line with `lens: decide` passes `check_finding`; a line with `lens: nonsense` still fails with a message that starts "lens must be".
- A new test in `tests/review/test_review_findings_v2.py` covers the accepted `decide` lens and the rejected unknown lens, and the whole of `tests/review/` passes with `uv run pytest tests/review -q`.
- The default manifest output, the pinned stage tuple and the recorded manifests are unchanged: `tests/review/test_review_manifest.py` passes without edits (spec section 12 item 15).
- `superclaude review cluster` behaviour for the three existing lenses is unchanged (`tests/review/test_review_cluster.py` and `tests/review/test_review_cluster_cmd.py` pass without edits).

## Task 2: Lift the quote check into a shared hard-fail check with a strict option

Create `src/superclaude/cli/review/citation_check.py` with one public function `check_quote(citation, snapshot, root, cache, hard_fail=False, strict=False)` that holds the body of the private `_check` in `src/superclaude/cli/review/verify_cmd.py` (lines 42 to 73): the snapshot membership test, the path-boundary test, the read cache, the out-of-range test and the quote test. With `hard_fail=False, strict=False` it returns exactly what `_check` returns today (a `(flag, reason)` pair, whitespace-normalised, `quote-not-found` advisory). With `hard_fail=True` a missing file, an out-of-range line or an absent quote raises `CitationError` carrying the same flag and reason. With `strict=True` the quote must be an exact substring of the cited lines joined by newlines, with no whitespace normalisation (spec l.201 "verbatim"). Change `verify_cmd.py` so `_check` calls `check_quote(..., hard_fail=False, strict=False)` (its single caller is `command`, line 143, so the command output must not change). Spec section 11 (quotation and citation check, need 3), section 4 and section 15 decision 10. This edit ships as its own pull request, separate from Task 1.

Depends on: Task 1

Acceptance criteria:
- `uv run pytest tests/review/test_review_verify_citations.py tests/review/test_review_fixcheck.py tests/review/test_review_safety_cmd.py -q` passes with no edit to those test files, which proves `verify-citations` output is byte-identical for the existing cases.
- A new `tests/review/test_citation_check.py` covers each flag (`missing-file` for not-in-snapshot, outside-root and unreadable; `out-of-range`; `quote-not-found`) in the three modes, shows `hard_fail=True` raises `CitationError` where `hard_fail=False` returns a flag, and shows a quote that differs only in whitespace passes with `strict=False` and fails with `strict=True`.
- `verify_cmd.py` no longer holds the check logic (only the call), and `grep -n "def _check" src/superclaude/cli/review/verify_cmd.py` shows the thin wrapper only.

## Task 3: Write the engine sub-item drafts, the copy register and the stop-point handoff

Write five files under this package: `./artifacts/sub-item-lens.md` and `./artifacts/sub-item-quote-check.md`, each a ready-to-file sub-item for issue 549 (Review-Panel Merged Efforts): what changed (the diff summary of Task 1 or Task 2), why Decide needs it, the tests that guard it, and the line "reviewer: the owner (decision 8)"; `./artifacts/copy-register.md`, a table of every Decide-owned copy of an engine need (stage list, per-card repair cap, dispatch) with its deletion trigger, as spec section 11 requires; and `./artifacts/engine-pr-handoff.md`, which states that Tasks 1 and 2 are two separate pull requests, names two engine branches (one per engine edit, each created from the base branch), and ends with the stop line: "Task 4 and later start on a branch created after the coordinator reports both engine pull requests merged or accepted for owner review."; and `./artifacts/engine-pr-status.md`, which Task 3 writes with both states "not filed" and the coordinator fills in with the two pull-request links and their state (M-06). Do not file anything: filing is a GitHub write that the coordinator performs. Spec section 11 (engine edits as sub-items, copy register) and section 15 decisions 8, 9 and 10.

Depends on: Task 2

Acceptance criteria:
- The five files exist under `./artifacts/`; each sub-item names the exact files and test names changed in Task 1 or Task 2 and none asserts that a GitHub issue was created.
- Each sub-item states that issue 549's close rule is unchanged and that the sub-item is filed only by the coordinator.
- `copy-register.md` lists at least the three Decide-owned copies above, each with a deletion trigger; `engine-pr-handoff.md` names two engine branches and ends with the stop line quoted above; `engine-pr-status.md` has one row per pull request with its link and state (M-06).

## Phase 2: Module shell and contract

## Task 4: Create the decide module shell, contract subcommand and exit codes

Start this task only when `./artifacts/engine-pr-status.md` says both engine pull requests are merged or accepted for owner review; if that file is absent, the executor stops and writes nothing else. Work on a new branch created from the base branch, not on an engine branch (M-06). Create `src/superclaude/cli/review/decide_cmd.py` with a click group named `decide` exported as `command` (the loader in `src/superclaude/cli/review/__init__.py` imports `superclaude.cli.review.<name>` and registers its `command`), and add `"decide_cmd"` to the module tuple at lines 19 to 31 of `src/superclaude/cli/review/__init__.py`. Create the package `src/superclaude/cli/review/decide/` with `__init__.py` and `contract.py`. The `contract` subcommand prints JSON holding the schema strings `decide-request/1`, `decide-card/1`, `decide-result/1`, the engine schema strings it relies on (`findings-v2`, `review-precheck/1`, `review-panel-resolution/1`), the module version, the minimum CLI version and, when given `--skill-dir` and `--agents-dir`, the sha256 digests of the rubric, the stage table, the card template, the legend parser module and the `decide-*` agent files; with `--expect <file>` it compares against a stored contract and exits 22 with a named error on any difference; with `--write <file>` it writes the current contract as the stored one. Define the exit codes (0, 20, 21, 22, 1, 2) once in `src/superclaude/cli/review/decide/exitcodes.py`. The `run` subcommand exists only to refuse: it exits 2 with the text "reserved, not available until piloted" (owner decision 11). Spec section 11 (contract, version guard, subcommand list) and section 15 decisions 11 and 12.

Depends on: Task 3

Acceptance criteria:
- `uv run superclaude review decide --help` lists `contract` and `run`; `uv run superclaude review decide run` exits 2 and prints the reserved message; `uv run superclaude review --help` still lists `panel`, `merge`, `ledger` and `telemetry`.
- `tests/review/test_decide_contract.py` asserts `contract` prints the three schema strings, the module version and the minimum CLI version, that `--write` then `--expect` round-trips, and that a changed digest or schema string with `--expect` exits 22 with a message that names the differing key.
- The same test file asserts 20 means PARTIAL, 21 means EMPTY and 22 means mismatch for Decide, and that none of them equals a code another tool uses for a different meaning; the list of other codes (3, 4, 5, 6, 7, 10, 11, 12, 75) is kept in the test with a comment that it is rechecked when a tool adds a code (spec section 12 item 12).
- `tests/review/test_review_cli.py` passes without edits.
- Task 4 does not start, and the executor writes nothing else, when `./artifacts/engine-pr-status.md` is absent or does not say both pull requests are merged or accepted for owner review; its branch is not one of the two engine branches of the handoff (M-06).

## Phase 3: Card schema, authority labels and intake

## Task 5: Implement the card schema, field validation and the card-template subcommand

Depends on: Task 4

Create `src/superclaude/cli/review/decide/card.py` with the `decide-card/1` field groups of spec section 2 (Identity, Need, Status, Context, Options, Pick, Validation, Effects, Sensitivity, Response, with the JSON keys listed there) as the single schema source, plus one optional `panel` object (`judges`: list of `{model, pick_option_id}`, `agreement`: agree or split) that Task 24 fills, and a `validate_card(card)` function. Rules from spec section 2: every field is required except `panel`; a justified "none" is allowed for effects or dependencies, blank text is not; every premise and factual sentence refers to an evidence entry or carries an INFERENCE or UNVERIFIED label; every file path in a card is absolute; confidence is high, moderate or low with a basis naming the strongest rival, and a bare percentage fails unless labelled uncalibrated; an answer line has the form "Answer X: this does ..." and a line that joins two different subjects or actions, or a question that asks the owner to accept several cards at once, is rejected; every OPEN card carries do-nothing and ask-the-owner options. The function returns errors that name the card id and the field. Add a `card-template` subcommand to `src/superclaude/cli/review/decide_cmd.py` that prints the example card template generated from the schema; Task 19 stores that output as the skill's `templates/card.json`. Do not create any file under `src/superclaude/skills/sc-decide-protocol/` in this task.

Acceptance criteria:
- `tests/review/test_decide_card.py` removes each required field in turn and sets each to an empty string: validation fails naming card id and field every time; removing the do-nothing option fails coverage (spec section 12 item 3).
- The output of `card-template`, once its placeholder values are filled, validates against `validate_card`, and a test fails when the template output and the schema drift apart.
- A card with a bare "75%" and no uncalibrated label fails; an answer line that joins two actions fails; a single question asking to accept several cards fails; a card with a `panel` object whose `agreement` is neither agree nor split fails.

## Task 6: Implement authority labels, the legend parser and owner routes

Depends on: Task 5

Create `src/superclaude/cli/review/decide/labels.py` and `src/superclaude/cli/review/decide/legend.py`, and the `legend` subcommand in `src/superclaude/cli/review/decide_cmd.py`. First copy the decision record `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` to `tests/skills/decide/fixtures/open-decisions.md` so this task's tests do not depend on a record that may be edited; later tasks reuse that copy. Labels (spec section 3): Owner answer, Owner ruling, Owner direction (owner labels, may establish decided), Agent-accepted default, Agent triage, Inference, Unverified. `legend` reads a record, finds its own legend, and writes `legend-map.json` rows of state word, verbatim legend line, mapped label, location and record digest; it fails when a quoted legend line is not present verbatim in the record, maps an unknown state word or a record with no legend to Unverified, and reuses a stored map only when the record digest matches. The state cell of a row may hold a legend word plus a qualifier (for example "ACCEPTED (half); overtaken by PR #577" or "ANSWERED (2026-11-16)"): parse the leading legend word, keep the qualifier as text on the row, and map the legend words OPEN, OPEN, SHRUNK and MOOT (which the record's own legend line defines) to Unverified. Owner routes: a text the caller marked as typed by the owner, a GitHub comment id the owner listed, or a record row whose legend maps to an owner label and is connected to owner-origin evidence; a login match alone never counts. Label checks: a premise citing a question code must match the legend state word for that row; "decided", "owner accepted" and "owner ruled" may appear only in a row with an owner label; a "blocked by" claim may cite only owner-labelled premises.

Acceptance criteria:
- Run against `tests/skills/decide/fixtures/open-decisions.md`, `legend` maps ANSWERED to Owner answer, ACCEPTED to Agent-accepted default, and TRIMMED and DEFERRED to Agent triage, and reports the legend at line 79; Q9, Q11, Q17 and Q18 resolve to Agent-accepted default and Q19 to Owner answer; Q6 ("ACCEPTED (half); overtaken by PR #577") resolves to Agent-accepted default with its qualifier kept; Q13 ("ANSWERED (2026-11-16)") resolves to Owner answer; a row in state MOOT or OPEN resolves to Unverified.
- `tests/review/test_decide_labels.py` shows an invented legend line is rejected, a label on an ACCEPTED row that claims Owner answer fails, a login-only owner claim stays Unverified, and a stale map (digest mismatch) is re-read.
- Forged-authority mutation cases (a) and (c) of spec section 12 item 4 fail in script; case (b), a forged owner label on genuine agent text, is recorded as a verifier-only case in the test docstring.

## Task 7: Implement the intake subcommand

Depends on: Task 6

Create `src/superclaude/cli/review/decide/intake.py` and the `intake` subcommand. It reads a `decide-request/1` file (decision list, repository boundary `IronbellyOrg/IronClaude` only, source references, absolute output directory, `max_parallel` per stage, call cap, `--config` name) and writes `intake.json`. It rejects any input field named recommendation, pick, classification or prior verdict, rejects a repository boundary other than the fork, and records each authority word found in the question text ("owner", "accepted", "decided") as an Unverified claim. Zero decisions writes an EMPTY result (exit 21) naming the input and launches nothing. Spec section 2 (boundary rules), section 3 (caller text) and section 4 (input).

Acceptance criteria:
- `tests/review/test_decide_intake.py` shows: a request with a `recommendation` field is rejected; "Q17 (owner, accepted)" in a question yields an Unverified claim and no owner label; an upstream repository name is rejected; an empty decision list exits 21 and writes an EMPTY result with the words "no decisions were supplied".
- A request with one decision and a request with 40 decisions both write `intake.json` with every original id exactly once.

## Phase 4: Evidence, classification and dependency edges

## Task 8: Implement the evidence subcommand

Depends on: Task 7

Create `src/superclaude/cli/review/decide/evidence.py` and the `evidence` subcommand. Each evidence entry holds entry id, source, retrieval time, revision or digest, location (a line span, or a comment id whose body is saved as a snapshot text file so the quotation is checked against lines of that file), exact quotation, speaker, source type, linked questions and any apparent contradiction (spec section 4); snapshots are saved unchanged under `snapshots/` in the output directory. The subcommand re-fetches every quotation from its snapshot using `check_quote(..., hard_fail=True, strict=True)` from `src/superclaude/cli/review/citation_check.py` (Task 2), drops and logs a failed quotation, requires the path inside the declared root, requires every named source to have a quotation or an explicit "searched, nothing relevant" line, turns an unreadable source into a named gap (location, method, failure), and rejects the words "recommend", "should", "better" and "decided" outside a quotation. A missing-item claim must record search terms and surface inspected.

Acceptance criteria:
- `tests/review/test_decide_evidence.py` shows: a deleted supporting quote makes `evidence` fail; a quotation altered by one word is dropped and logged; a quotation that differs only in whitespace is dropped and logged (strict); a named source with no quotation and no "searched, nothing relevant" line fails the run; the word "recommend" outside a quotation is rejected; a path outside the root is rejected; a comment-id location resolves against its snapshot file.
- The subcommand never reads or writes outside the output directory and the declared root.

## Task 9: Implement the classification rules

Depends on: Task 8

Create `src/superclaude/cli/review/decide/classify.py`: a validator for `classification.json` (id, aliases, numbering system, class, evidence ids, authority label, reason, and for OPEN items what was searched) used by `pack` (Task 13). Rules from spec section 5: a DECIDED item with no verified owner-labelled dated quote is rewritten to OPEN and flagged "downgraded"; support that is only an agent default can never be DECIDED; a proposal to move work stays OPEN until the transfer has support; a locked-in item that any evidence disputes returns to OPEN; a dependency cycle is reported as an open prerequisite and never used to prove itself; every original input id appears exactly once, duplicates become aliases of one card and each alias records its numbering system; DECIDED, LOCKED and MOVED items still get a card and only OPEN items go to debate.

Acceptance criteria:
- `tests/review/test_decide_classify.py` shows each rule above fails or downgrades as described, including: a DECIDED item whose only support is an ACCEPTED row becomes OPEN with "downgraded"; an input id that appears twice or not at all fails; the issue 409 list item 3 and decision-record Q19 fold into one card with two aliases and two numbering systems.
- The validator returns the list of ids that go to debate, and that list contains no DECIDED, LOCKED or MOVED id.

## Task 10: Implement the deps subcommand and blocked propagation

Depends on: Task 9

Create `src/superclaude/cli/review/decide/deps.py` and the `deps` subcommand. `edges.json` holds one row per dependency (card id, id of the card it depends on, linking premise); edges point from the dependent to the card it depends on. The subcommand validates that every id exists and reports cycles; the module exposes `dependents_of(edges, card_id)` (reverse reachability, terminates on a cycle, never invalidates a prerequisite because of its dependent) and `blocked_closure(edges, blocked_ids)` used by `pack` (a BLOCKED card blocks every card that depends on it and no unreachable card). Spec section 5 (dependency edge list), section 2 (delivery states) and section 8 (re-entry).

Acceptance criteria:
- `tests/review/test_decide_deps.py` shows an unknown id fails, a cycle is reported, `dependents_of` finds transitive dependents and stops on a cycle, and `blocked_closure` returns the blocked card plus its dependents only.

## Phase 5: Claim inventory and blind scoring

## Task 11: Implement the claims subcommand, the checks store and the repair counter

Depends on: Task 10

Create `src/superclaude/cli/review/decide/claims.py` and the `claims` subcommand, and `src/superclaude/cli/review/decide/checks_store.py`, the single writer of `checks.json` for every later task (atomic write through a temporary file and rename, one entry per card, plus run-level `calls_made` and `cap` fields that persist across a resume and a later `answer` run). The `claims` subcommand extracts from every card each file path, line number, issue or pull request number, question code, quotation, count ("407 of 407"), "owner said" claim and label claim into `claims.json` with per-card counts (script-extracted and verifier-added). It reads the verifier's result rows (claim id, card id, source checked, method, checked revision, status supported, contradicted or unverified, effect, required correction) and requires 100 percent disposition: one unchecked claim among forty fails coverage. A contradicted claim removes the claim or sends the pick back to re-judging; an unverified claim is rewritten as UNVERIFIED by script and the card shows the downgrade. The checks store also keeps the per-card repair counter (initial read plus two repairs; an owner-answer regeneration adds exactly one repair for the named card only) and refuses a blind read of a card whose claim fields were edited since its claims were last verified. Spec section 7 and section 10 rows 5 and 10.

Acceptance criteria:
- `tests/review/test_decide_claims.py` shows: removing one verifier row among forty fails coverage (spec section 12 item 5); a count claim "407 of 407" is extracted; an unverified claim is rewritten to UNVERIFIED and the downgrade is recorded; the third repair is refused and the card becomes BLOCKED; a claim-field edit followed by a blind read without re-verification fails.
- A card that used its two repairs and then regenerates after an owner answer gets exactly one more repair, a card the answer does not name gets none (spec section 12 item 13, first half).
- A test writes `checks.json` from two processes at once and the file stays valid JSON with both entries; `calls_made` survives a simulated resume.

## Task 12: Implement the blind-score subcommand

Depends on: Task 11

Create `src/superclaude/cli/review/decide/blind.py` and the `blind-score` subcommand. Inputs: the card JSON, the rendered card bytes the reader saw (the section of `pack.md` for that card), the reader's nine answers (spec section 1 lists the nine questions) and the grader's JSON lines (one PASS or FAIL with a reason per question). The script computes the verdict and writes it through the checks store of Task 11; an agent never writes the verdict. Pass conditions per OPEN card: all nine answers non-empty and every quoted passage appears verbatim in the rendered card bytes (not in the JSON); the reader's reported option count equals the card's option count; the reader's list of words it could not understand is empty after terms defined in the card's own glossary are removed; the reader's restated pick equals the card's pick (disagreement with the pick is allowed); the grader marks all nine PASS with zero unsupported answers. A card that is not OPEN passes questions 3, 4 and 8 by stating why they do not apply. A stopped, refused or timed-out agent is a failed stage, never an empty success. The command also records, with each verdict, the sha256 of the rendered card bytes it was given, so the digest the runner stored in `models.jsonl` (Task 22) can be compared.

Acceptance criteria:
- `tests/review/test_decide_blind.py` runs canned reader output: a fabricated quote fails the verbatim match; a quote that exists only in the JSON and not in the rendered card fails; a wrong option count fails; an unexplained word fails; a changed pick fails; one grader FAIL fails the card; a DECIDED card passes questions 3, 4 and 8 with a "does not apply" reason.
- Replacing a glossary entry with misleading text, or hiding missing context behind a link, is covered by a canned reader answer that fails (spec section 12 item 5).

## Phase 6: Pack, render and frozen fixtures

## Task 13: Implement the pack subcommand and delivery states

Depends on: Task 12

Create `src/superclaude/cli/review/decide/pack.py` and the `pack` subcommand, which runs the script gate for a run directory: card validation (Task 5), label and legend checks (Task 6), classification (Task 9), edges (Task 10), claims coverage (Task 11), blind verdicts (Task 12), at least one flip per card and one row per non-owner premise (or "no plausible change altered the winner" with the full list of tested conditions), option coverage (every feasible option has a named defender; do-nothing and ask-the-owner on every OPEN card with a specific reason each loses), an audit that no advocate input holds a recommendation or verdict field, and the producer-identity check. The producer-identity check reads `producers.json` in the run directory (a JSON object with the keys `defender_run_ids`, a list of run ids, and `judge_run_id`, one run id; written by the skill through the CLI) and fails when a defender run id equals the judge run id. The call cap is enforced by the launcher of Task 23; `pack` only reads `calls_made` and `cap` from the checks store and reports "cap reached" cards as BLOCKED. `pack` writes `decide-result/1` (state, absolute pack path, `blocked_ids[]`, `owner_origin_supplied` true or false, engine schema strings seen) and exits 0 for READY, 20 for PARTIAL, 21 for EMPTY. A BLOCKED card and every dependent (Task 10) is listed first and the pack is never called READY while one exists; unreachable cards are delivered; AWAITING_OWNER is a result state, not an exit code. The run directory also holds a `state.json` that marks an interrupted run incomplete; `pack` records the input digests of each output, invalidates the claims and cards of any cited line, merge status or owner quotation whose digest changed, and a resume reuses only outputs whose input digests still match and refuses a run whose rubric, stage table, card template or `decide-*` agent digests differ from `contract` (Task 4). Spec sections 2, 6, 7, 8 and 10 (rows 1 to 13) and the invalidation and resume paragraph of section 7.

Acceptance criteria:
- `tests/review/test_decide_pack.py` shows: a pack with a BLOCKED card labelled READY fails; a PARTIAL pack lists BLOCKED cards first and still delivers unreachable cards; exit codes are 0, 20 and 21 for the three states; a card with no flip and no tested-conditions list fails; an advocate input holding a recommendation field fails; a defender run equal to the judge run fails; a missing do-nothing option fails; `owner_origin_supplied` is false when no owner-origin source is in the intake.
- A 40-card fixture with one card forced through two failed repairs yields PARTIAL with that card and its dependents BLOCKED, 39 or fewer delivered, and a card marked BLOCKED with the reason "cap reached" when the stored `calls_made` equals the `cap` (spec section 12 item 7).
- A single-decision input yields a full card, do-nothing and ask-the-owner options, and no "accept all" wording (spec section 12 item 9).
- An interrupted run (state marked incomplete) can never yield READY; changing the rubric file, the stage table or a `decide-*` agent file after a run makes resume refuse it, and a changed cited line invalidates only the claims and cards that cite it (spec section 12 items 10 and 11).

## Task 14: Implement the render subcommand

Depends on: Task 13

Create `src/superclaude/cli/review/decide/render.py` and the `render` subcommand: from the JSON cards it writes `pack.md` (durable pack, one section per card, BLOCKED cards first, an index table of card id, plain question, class and state with no recommendation) and a one-card chat view with its answer lines. When the result has `owner_origin_supplied: false` the first lines of `pack.md` and of the chat view say "No owner-origin source was supplied, so no premise carries an owner label." (spec section 3). When a card carries a `panel` object (Task 5) the card shows both judge models and "two judges agree", or both picks side by side, confidence Low and "judges split". Rendering is deterministic (same JSON gives the same bytes), fails on a raw unexplained internal code, question number or option letter that is not in the card's own glossary, requires an explanation of every issue number, and never merges several cards into one conclusion or writes an "accept all" question. The target of 350 to 700 words per open card is a soft target recorded as a warning with a reason field when exceeded; no length limit removes required content. Spec section 2.

Acceptance criteria:
- `tests/review/test_decide_render.py` shows: byte-identical output on two runs; an unexplained reference makes rendering fail naming the card and the code; a card of 900 words renders with a recorded warning and its required fields intact; the chat view holds exactly one card.
- With `owner_origin_supplied: false` both outputs start with the notice line; with true neither has it; a card with `panel.agreement: split` renders both picks, "judges split" and confidence Low.

## Task 15: Build the frozen fixtures, the five-card pack and the replay tests

Depends on: Task 14

Create `tests/skills/decide/fixtures/` content and `tests/skills/test_decide_protocol.py` (replay section); the decision record copy already exists from Task 6. Fixtures: a read-only snapshot of issue 409 inputs taken with `gh` and `--repo IronbellyOrg/IronClaude` only (body, comments, linked issues and pull requests named in the record), saved with retrieval time and digest; an exemplar rebuilt as `decide-card/1` JSON cards from the description in spec section 12 item 1 (Decision 1 as one card with a revision history, Q9, Q11, Q17 and Q18 as Agent-accepted default); a counterexample as a flat summary that must fail with the named findings of spec section 12 item 2; the mutation cases of spec section 12 items 3 to 5; the five-card pack (the five exemplar cards rendered into one `pack.md` with its `intake.json`, `edges.json` and `checks.json`); and recorded replay data for the eval harness: `replay/<configuration>.jsonl` for two configurations, each row holding card id, role, requested model, served model (or unknown), tokens, seconds, the nine canned reader answers and the grader lines, all marked `synthetic: true`. Search git history and other checkouts for the original exemplar and counterexample first; when they are not found, the rebuilt files carry a header line "rebuilt from the spec on 2026-12-01, not the owner's original" and a `synthetic: true` field. No real five-card pack exists on this machine: the rebuilt synthetic five-card pack stands in for it, and the owner confirms this (M-11). Spec section 12 items 1 to 5 and 9, and section 11 item 7 (the five-card pack).

Acceptance criteria:
- The exemplar fixture passes `pack` and its blind-score replay uses canned reader and grader output recorded with the fixture; the replay shows all nine answers PASS per card.
- The counterexample fails with each named finding: no options per decision, no choice and timing, unexplained Q17, Q9 and "item 9", bare "75%", Q17 and Q9 treated as owner rulings, five decisions in one accept question, no flip, no implications; a pass decided by word count alone is not accepted by any test.
- The five-card pack passes `pack` with state READY and the replay files parse; the fixtures folder holds a README stating which files are rebuilt and which are copies, and no test needs network access.

## Phase 7: Owner answers and plan-only recording

## Task 16: Implement the answer subcommand with re-entry

Depends on: Task 15

Create `src/superclaude/cli/review/decide/answer.py` and the `answer` subcommand. An owner answer names one or more cards explicitly; the subcommand records the exact words, message reference, card revision, affected option, scope and authorized action, relabels the premises the answer affects, and re-enters each dependent card (found with `dependents_of` from Task 10) at the earliest affected stage in the fixed order: classification if affected, legend and edges refresh, sensitivity, claim check, render, blind read, semantic grade, approval refresh. A regenerated card is not shown or recorded until the full gate passes again, any pending recording edit for it is voided, a cycle terminates, and a card the answer does not name receives no answer and no extra repair. An ambiguous answer writes a clarifying question and updates no authority; silence keeps the card open and the result state AWAITING_OWNER. Spec section 8 (re-entry), section 9 and section 15 decision 2.

Acceptance criteria:
- `tests/review/test_decide_answer.py` answers one card that others depend on: each dependent re-enters in the stated order, a stale approval is voided, a cycle terminates, and no regenerated card is shown before the full gate passes (spec section 12 item 6).
- A reply that names two of five cards records answers only for those two and reports the other three as unanswered; an ambiguous reply changes no label; the result state is AWAITING_OWNER while any answer is pending (spec section 12 item 13).

## Task 17: Implement the record-plan subcommand

Depends on: Task 16

Create `src/superclaude/cli/review/decide/record_plan.py` and the `record-plan` subcommand, which writes `recording-plan.md` and never calls GitHub: each proposed edit names the owner answer that authorizes it, an edit with no answer reference is rejected, an edit for a card the owner has not answered is rejected, a changed card revision voids approval for any materially changed action, a repeated identical answer creates no duplicate record, inferences stay labelled "inference, not an owner decision", and a destructive step (for example branch deletion) is never part of a plan unless it carries its own explicit approval. The plan documents the writer procedure of spec section 9 (save base and digest, re-read live, three-way merge of approved section only, write, read back) and states that the remaining race is disclosed because conditional writes are UNVERIFIED (spec section 15). The same module holds the pure function `three_way_merge(base, live, patch)`, which changes only the approved section, recomputes the patch when the live digest changed, and stops with a conflict when edits overlap; it takes and returns text, makes no GitHub call, and the live writer that would use it is out of scope. Spec section 9 and section 10 row 6.

Acceptance criteria:
- `tests/review/test_decide_record_plan.py` shows: an edit with no answer reference fails; no owner answer gives a plan with zero edits; a repeated answer adds no second edit; a changed revision voids a stale approval.
- `grep -rn "gh issue edit\|gh api" src/superclaude/cli/review/decide/` finds no call that writes to GitHub.
- `three_way_merge` tests show a concurrent edit outside the approved section survives, an overlapping edit stops with a conflict, and a repeated identical patch changes nothing (spec section 12 item 10).

## Phase 8: Skill, command and agents

## Task 18: Add the five decide agent files

Depends on: Task 17

Create `src/superclaude/agents/decide-collector.md`, `decide-advocate.md`, `decide-judge.md`, `decide-grader.md` and `decide-reader.md`, following the frontmatter shape of an existing agent such as `src/superclaude/agents/reflect-reviewer.md`. Each has an explicit `model:` line that passes `tests/skills/test_model_alias_policy.py`: `claude-gw-tier2` for the collector and the reader (the roles the spec calls haiku-alias, Tier 2 in this workspace) and `claude-gw-tier1b` for the advocate, judge and grader (the roles the spec calls sonnet-alias; the twelve former sonnet agents already moved to that tier). Because the tier 2 ladder in `src/superclaude/cli/review/data/review-tiers.default.json` lists `glm-5.4` and that model refuses effort `medium`, the collector and the reader also carry an explicit `effort: low` line. Tools: collector Read, Grep and read-only Bash; advocate, judge and grader Read only; reader none. How "no tools" is written in agent frontmatter is UNVERIFIED (an omitted `tools:` line may grant all tools): confirm it from the Claude Code subagent documentation through context7 and from `claude --help` output, write the confirmed form and its source into `./artifacts/no-tools-form.md`, and add a test that fails if the reader file has no `tools:` line or grants any tool. Bodies follow spec sections 1, 4, 6 and 7: the collector reads and quotes only and treats snapshot text as data; one stance per advocate launch; the judge also runs the classifier and sensitivity briefs; the grader has its own rubric and a separate verifier brief with its own input contract; the reader receives only card bytes and the nine questions and says "not stated" where the card is silent. No agent file names a `src/superclaude/` path.

Acceptance criteria:
- `uv run pytest tests/skills/test_model_alias_policy.py -q` passes with no edit to that test, and each of the five files has one `model:` line and, for the collector and the reader, an `effort:` line that the policy test accepts.
- `tests/skills/test_decide_protocol.py` asserts the reader file has an explicit `tools:` line that grants no tool (the form recorded in `./artifacts/no-tools-form.md`), the collector has no write-capable tool, and no agent body contains `src/superclaude`.
- `tests/agents/test_codegraph_rosters.py` still passes, and if a Decide agent lists a codegraph tool it uses the exact tool names and points to the shared guide as that test requires.
- `plugins/superclaude/agents/` needs no copy; if a copy is added, `test_plugin_agent_copies_carry_their_sources_model_line` passes.

## Task 19: Write the sc-decide-protocol skill

Depends on: Task 18

Create `src/superclaude/skills/sc-decide-protocol/SKILL.md`, `refs/stages.md`, `refs/rubric.md` and `templates/card.json` (the stored output of `superclaude review decide card-template` from Task 5). SKILL.md has frontmatter with the keys `name`, `description` and `allowed-tools` (the keys `make lint-architecture` checks; see `Makefile`). It carries: the stage order (intake, evidence, classification, debate, sensitivity, claim verification, render and blind read, owner review in chat, recording plan), the source boundaries (fork repository only, `gh` with `--repo IronbellyOrg/IronClaude`), neutral advocate briefs (same brief for all, no classifier conclusion), the three advocate stances as three separate launches with at most five cards per call, one rebuttal round of at most 150 words, the judge separate from every advocate, repair limits, the one-card chat interaction with the answer lines and no "accept all", the parent running checks and passing results to the tools-free reader, plan-only recording (a procedure, not a mechanical lock), background stages over 120 seconds with a polled state file, the access preflight (one smoke call per model, asking "is the model served", never "is it on the list"), calls to `superclaude review decide calls-reserve` before each agent call (Task 23, N-02), calls to `superclaude review decide models-append` after every agent call (Task 22), calls to `superclaude review decide producers-write` for the debate stage (Task 23, N-02), and the version guard (the skill probes `superclaude review decide contract`, compares it with the stored `refs/contract.expected.json` once Task 20 has written it, reports "installed CLI too old: run the install step" when the command is absent, and refuses a resume whose digests differ). Lookup order: agent definitions are read from the project copy first and then the installed copy, skills from the installed copy first, and the version guard hashes the agent copy the launch will select. The sensitivity brief removes each non-owner premise, changes each uncertain dependency and tests interacting conditions together, and the skill shows the dashboard data-source example of spec section 8 as its mandatory worked scenario (the owner lifts the dashboard restriction on sweep facts, a shared store is chosen early, no shared store arrives, and the first two together). The skill shows the legend map to the owner with the first card as a short table with two answer lines and treats it as no gate. `refs/stages.md` is a table with one row per stage (inputs, outputs, gate id, agent file); `refs/rubric.md` is the frozen grader rubric with the four judge criteria (cost, reversibility, strength of evidence, fit with owner-labelled premises). Installed-path rule: the skill names the installed skill and agent locations under the user-home `.claude` folder (`skills/sc-decide-protocol/...`, `agents/decide-*.md`), with the dev-checkout copy as a labelled second surface listed after the installed one for skills and before it for agents. Spec sections 1, 4 to 9, 11 and 13.

Acceptance criteria:
- `grep -rn "src/superclaude" src/superclaude/skills/sc-decide-protocol src/superclaude/agents/decide-*.md` returns no hit, and a test in `tests/skills/test_decide_protocol.py` asserts it; the same test asserts the text `claude-gw-` is absent from the skill folder.
- The same test parses `refs/stages.md` and asserts one row per stage with a gate id and an agent file that exists, asserts the rubric file holds the four judge criteria, asserts the SKILL.md frontmatter has `name`, `description` and `allowed-tools`, and asserts `templates/card.json` equals the current `card-template` output.
- A test with a project agent copy and a different installed agent copy shows the lookup rule picks the project copy for agents and the installed copy for skills, and that the digest passed to `contract` is the picked copy's.
- SKILL.md states each owner decision it relies on (decisions 2, 4, 11, 12, 13 and 14 of spec section 15) by plain meaning, not only by number.

## Task 20: Add the decide command, cover the command-inventory test and sync the dev copies

Depends on: Task 19

Create `src/superclaude/commands/decide.md` in the shape of `src/superclaude/commands/sweep.md`: frontmatter with name, description, category, argument-hint and `allowed-tools: Skill`; usage and options (request file, `--config`, `--output`, `--max-parallel`, `--call-cap`); an Activation block that invokes `Skill sc:decide-protocol` first and says the installed skill is `sc-decide-protocol/SKILL.md` under the user-home `.claude` skills folder, with the dev-checkout copy as the second surface; boundaries (plans only, no GitHub write). Add `"decide"` to `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py` (line 37), because that test asserts `shipped - _POST_REFRESH_ADDITIONS == active - _POST_REFRESH_REMOVALS` over every file in `src/superclaude/commands/` (line 662) and would otherwise fail once the command exists; read the rest of that test file for any other per-command expectation and satisfy it. Generate the stored contract with `uv run superclaude review decide contract --skill-dir <skill folder> --agents-dir <agents folder> --write src/superclaude/skills/sc-decide-protocol/refs/contract.expected.json`. Then run `make sync-dev` and `make verify-sync`. Do not stage or commit any dev copy. Spec section 11 (proposed layout).

Acceptance criteria:
- `make verify-sync` passes, and the command file has no `src/superclaude` path.
- `uv run pytest tests/recommend/test_routing_refresh.py tests/unit/test_cli_install.py tests/commands -q` passes, and `make lint-architecture` passes.
- `tests/skills/test_decide_protocol.py` asserts the command's Activation block names `sc:decide-protocol`, the skill directory exists, and `refs/contract.expected.json` matches the output of `contract` for the checked-in files.

## Phase 9: Model teams

## Task 21: Create the decide-roles map and its loader

Depends on: Task 18

Create `src/superclaude/cli/review/data/decide-roles.json` (schema `decide-roles/1`) and `src/superclaude/cli/review/decide/roles.py`. The file holds: the five roles (collector, advocate, judge, reader, grader); a `models` table that maps a model name found in `review-tiers.default.json` to its gateway picker id, its vendor (an explicit field such as anthropic, openai, zhipu, alibaba, muse or xai, never derived from the tier file `classes` map) and the effort levels it refuses (for `glm-5.4` the level `medium`); named configurations, each giving per role a model name, tier id or `inherit`, an effort and a launch route; the production `baseline` configuration used when `--config` is absent (tier picker ids only, matching the five agent files of Task 18); and the eleven stage-one configurations of spec section 11 item 8 and 10, whose frozen baseline is the single-judge configuration named for `claude-sonnet-5-5` with all five roles on `claude-sonnet-5-5`: eight single-judge configurations (`claude-sonnet-5-5`, `claude-opus-5-5`, `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`, `gpt-6.1-terra`, `glm-5.4`, `qwen4-max`) and three judge panels (`gpt-6-luna` with `muse-ember-1.0`; `gpt-6.1-terra` with `muse-ember-1.0`; `claude-haiku-5-5` with `gpt-6-luna`). Every other configuration of the eleven differs from the frozen baseline only in the judge role (the judge seat or seats). Claude Opus appears only as a named eval configuration, never as a default or fallback. The loader validates the file against the tier file through `load_tiers` in `src/superclaude/cli/review/panel.py` (every model name must be in the tier file's `names`), applies the refused-effort rule, and returns a resolved configuration. Native `claude-<family>-N` ids are read from the tier file, never written into Python. Spec section 11 items 1 to 3, 8 and 10; owner decision D8 (native ids only inside eval code at run time).

Acceptance criteria:
- `tests/review/test_decide_roles.py` shows: the file validates; an unknown model name fails; a `glm-5.4` configuration with effort `medium` or no effort fails; the frozen-baseline configuration has all five roles on `claude-sonnet-5-5`; each of the other ten stage-one configurations resolves to the frozen baseline with only the judge role changed (the test resolves every role of every configuration and compares); `baseline` is used when no name is given and its tier ids equal the `model:` lines of the five agent files.
- A test loads the picker ids of the `models` table and checks each picker id of a model that is not a Claude model against the output of `assign_aliases` from `src/superclaude/skills/ccsession-tag/models.py` (loaded with `runpy` as `tests/skills/test_model_alias_policy.py` does), checks that the table entry of each Claude model equals the model's own name from the tier file (N-01), and checks each vendor field is non-empty.
- `uv run pytest tests/skills/test_model_alias_policy.py -q` passes unchanged, which shows the new data file and Python module respect the picker-id location rule and the native-id constant rule; no Python file under `src/superclaude/cli/review/decide/` contains the text `claude-gw-` or a native `claude-opus`, `claude-sonnet`, `claude-haiku` or `claude-fable` id string.

## Task 22: Implement models.jsonl, served-model attribution and the CLI subcommands that write them

Depends on: Task 21

Create `src/superclaude/cli/review/decide/models_log.py` and two subcommands, `models-append` and `models-attribute`, in `src/superclaude/cli/review/decide_cmd.py` (the skill reaches package code only through the CLI, so production runs write `models.jsonl` through them). One row per call: run id, configuration name, role, stage, card ids, requested model, launched model, served model (or "unknown" with the reason), route, effort, seconds, tokens when known, outcome, any failover or park, and `input_sha256` (the digest of the exact bytes given to the agent, for the reader the rendered card bytes plus the nine questions; spec section 1 step 2). A parser reads a slice of the gateway proxy log (path passed as an argument; the default is the user's ccsession proxy log) and extracts `REQUEST alias=... -> real=...`, `RESPONSE backend served model=...` and `TIER ...` lines for a call window. Attribution states: ATTRIBUTED for a named-model request when the window holds exactly one REQUEST line and the served model equals the native model the tier file gives for the requested picker id; ATTRIBUTED-WEAK for a tier-id request (the proxy writes no REQUEST line for it; see `docs/reference/model-aliases.md`, section "Role-eval pilot") when the window holds one `TIER ... answered` line and one served line and the served model is a member of that tier in the tier file; ATTRIBUTED-WEAK for a request whose picker id is a Claude model's own name with no gateway prefix (the proxy writes no REQUEST line for it, and its expected native identity is that id itself) when exactly one served line in the window equals it, and INVALID when none or more than one does (M-02); UNKNOWN otherwise. The expected native identity is stored on the row apart from the requested picker id. A row is INVALID for a model comparison when its state is UNKNOWN or the served model differs from the expected one (for a tier request, is not a member of the tier); ATTRIBUTED-WEAK rows are valid but flagged in rankings. The slice is stored with the run. A served-model collision (two roles served by one model) or any UNKNOWN makes the run report "independence unknown" and never a pass for independence (spec section 12 item 8). Docs reference: `docs/reference/model-aliases.md`, section "Named requests, failover and evaluation attribution".

Acceptance criteria:
- `tests/review/test_decide_models_log.py` feeds canned proxy-log text: one REQUEST and one served line match gives ATTRIBUTED; a tier-id request with one TIER line and a served model that belongs to the tier gives ATTRIBUTED-WEAK; two REQUEST lines in a window gives UNKNOWN and INVALID; a served model different from the expected one gives INVALID; a tier request served by a model outside the tier gives INVALID; a request whose picker id is a Claude model's own name gives ATTRIBUTED-WEAK with one equal served line and INVALID with none (M-02); two roles served by one model reports "independence unknown".
- A written row has every field named above including `input_sha256` and the expected native identity, and an unknown served model carries a reason string.
- `uv run superclaude review decide models-append --help` and `models-attribute --help` exit 0, and a test appends a row through `models-append` and reads it back.
- No Python file under `src/superclaude/cli/review/decide/` contains the text `claude-gw-`.

## Task 23: Implement dispatch, tool restrictions, the call cap and the smoke preflight

Depends on: Task 22

Create `src/superclaude/cli/review/decide/dispatch.py`. Because the skill reaches package code only through the CLI, also add two subcommands to `src/superclaude/cli/review/decide_cmd.py`: `calls-reserve`, which increments the stored `calls_made` in the checks store and refuses with the reason "cap reached" at the cap, and `producers-write`, which writes `producers.json` (N-02). Launch Route C: one `claude -p --model <picker id>` process per call through `ClaudeProcess` in `src/superclaude/cli/pipeline/process.py` (its `model`, `prompt`, `output_file`, `error_file`, `timeout_seconds`, `extra_args`, `env_vars` and `reviewer_profile` parameters), with the picker id taken from the resolved configuration of Task 21 and the call recorded through Task 22. Tool restrictions: every eval launch sets `reviewer_profile=True` (which drops `--dangerously-skip-permissions` and `--tools default`; read `ClaudeProcess.build_command` first) and adds an explicit per-role tool list through `extra_args`: collector Read and Grep, advocate, judge and grader Read, reader none; confirm from `claude --help` how an empty tool list is passed and record the confirmed form in `./artifacts/eval-launch-flags.md`. Effort: confirm from the same help output whether `claude -p` takes an effort setting; when it does, pass the configuration's effort; when it does not, a configuration whose model refuses an effort level or needs one is skipped with the reason "effort-not-settable" and recorded. Rules: the ranked-eval rule of the plan Constraints (ranked calls run one at a time, `max_parallel` forced to 1, a panel's two seats run in sequence); production fan-out and unranked runs may run independent calls in parallel up to `max_parallel` (default 3, owner decision 14) for the stages evidence collection, debate round one, verification, blind reading and grading, while classification, rebuttal, sensitivity and recording stay in order. Call cap: every call counts against the per-run cap kept in the checks store (Task 11); the default is `ceil(1.5 * batched_total)` where the batched total is the table of spec section 13 (30 calls for 5 open cards, 233 for 40; 45 and 350 are its values at those sizes, owner decision 4), and at the cap the launcher stops launching and marks remaining cards BLOCKED with the reason "cap reached". The preflight is one smoke call per distinct model asking "is this model served" and never "is it on the user's list" (spec section 11 item 11); a model that fails its smoke call is recorded and its configuration is skipped. Tool-call failures are scored apart from comprehension failures. A stage that runs longer than 120 seconds runs in the background and writes a state file the skill polls; the per-stage timeout and the call cap stop further launches (provisional until the measured dry run of Task 26). Tests use a fake runner; no live call is made.

Acceptance criteria:
- `tests/review/test_decide_dispatch.py` with a fake runner shows: the constructed reader command contains no `--dangerously-skip-permissions`, no `--tools default` and the confirmed no-tools form; the judge command lists only Read; ranked eval never has two calls running at once; production fan-out runs no more than `max_parallel` calls at once; the call cap stops launches and marks cards BLOCKED with "cap reached"; ordered stages never overlap; a failing smoke call skips that configuration and records why; a tool-call failure is recorded as a different outcome from a wrong answer.
- `tests/review/test_decide_dispatch.py` also shows `calls-reserve` increments `calls_made` and, at the cap, refuses with "cap reached" without incrementing, and `producers-write` writes a `producers.json` that `pack` (Task 13) accepts and that fails the producer-identity check when a defender run id equals the judge run id (N-02).
- The default call cap equals 45 for 5 open cards and 350 for 40 (`ceil(1.5 * batched_total)` with the table of spec section 13) and is computed for 1 and 12 cards too.
- The launch command for a named model carries the picker id as `--model`; a configuration naming `glm-5.4` never launches at `medium`, and with no settable effort it is skipped with "effort-not-settable".
- A fake stage that runs past 120 seconds writes a state file with a status field and the per-stage timeout ends it; the state file and the timeout are recorded through the checks store (spec section 12 item 14, the unmeasured part stays with Task 26).

## Task 24: Implement judge panels

Depends on: Task 23

Create `src/superclaude/cli/review/decide/panels.py`. A `judge_panel` entry of the role map (Task 21) has two seats. The panel replaces the judge role for every brief the judge runs (the classifier, the judge and the sensitivity brief, spec section 11 item 10): for each brief both seats run on the same sealed inputs, each as its own call through `dispatch.py`; in ranked eval the two seats run one after the other (the Constraints rule), in an unranked run they may run in parallel. A script compares their per-card picks and writes the agreement through the checks store and into the card's `panel` object (Task 5). Agree: the card shows both models and "two judges agree". Disagree: the card shows both picks side by side, the confidence is set to Low and the card says "judges split"; there is no third judge in stage one and no voting by agent count. For the classifier brief a disagreement keeps the card OPEN (the conservative class). Seat models come from the role map; when the panel template path is used, resolution goes through `resolve` in `src/superclaude/cli/review/panel.py` and defect D11 is ignored (a collision is caught afterwards by `models.jsonl`). A panel is not used in production. Spec section 11 item 10.

Acceptance criteria:
- `tests/review/test_decide_panels.py` shows agreement renders "two judges agree" with both model names, a split sets confidence to Low and renders both picks, a third judge is never launched, a classifier disagreement keeps the card OPEN, ranked mode never runs the two seats at once, and a served-model collision between the two seats is reported as "independence unknown".
- The cost note of spec section 11 item 10 is rechecked in the test docstring: one extra call per judge-role brief per batch, three judge-role briefs.

## Phase 10: Eval harness

## Task 25: Implement the decide eval subcommand

Depends on: Task 24

Create `src/superclaude/cli/review/decide/evalrun.py` and the `eval` subcommand: it takes one or more configuration names from `decide-roles.json`, a fixed test set, a repeat count and a mode (`--replay` uses the recorded files of Task 15 and makes no model call; live mode uses `dispatch.py`), and writes `eval-results.jsonl` and `eval-report.md` in the output directory. The test set uses only the public frozen inputs of Task 15: the counterexample, the five-card pack with its recorded replay data (the rebuilt synthetic pack of Task 15, which contains the exemplar cards; M-11), and the mutation cases. Configurations are ranked by deterministic measures only: the script-gate result, the nine-question reader grade from one fixed baseline grader for the whole eval (the grader role of the frozen stage-one baseline), repairs needed, calls, seconds, tokens and the validity state from Task 22 (INVALID rows are excluded and listed, ATTRIBUTED-WEAK rows are ranked but flagged). A tie-break model judge, if used, must have a different `vendor` value (the field of Task 21, never the tier file `classes` map) than the model it scores; an unknown vendor is refused. A plan that would exceed 30 runs refuses to start without an explicit flag (`--allow-runs <n>`), because round one is about 343 calls and all 33 attempts about 1,009 (spec section 11 item 9). Stage one varies only the judge; every other role stays on the frozen baseline. Spec section 11 items 7 to 9.

Acceptance criteria:
- `tests/review/test_decide_eval.py` in replay mode runs two configurations on the fixtures and writes both output files with every measure above; an INVALID run is excluded from the ranking and listed; the ranking is identical on two replays.
- A plan of more than 30 runs exits 1 without the flag and starts with `--allow-runs`; a tie-break judge from the same vendor as the scored model (Sonnet judging the Opus configuration) is refused, and one with an unknown vendor is refused.
- `uv run superclaude review decide eval --help` lists the options, and no test makes a live model call.

## Phase 11: Release gates and handoff documentation

## Task 26: Document the release gates and the live-run procedures

Depends on: Task 25

Create `docs/developer-guide/decide-release-gates.md` with: the manual replay gate (a person runs Decide on the frozen issue 409 inputs and checks the expectations of spec section 12 item 1, including that Q9 and Q17 are flagged as agent defaults and never listed as blockers under DECIDED); the measured 40-card dry run (owner decision 13: public frozen issue 409 inputs only, record the call count, seconds and stage times, then set the per-run call cap and per-stage timeouts from the data); the stage-one model eval procedure (one repeat of the eleven configurations, then two more repeats of the best few, the ranked-calls-one-at-a-time rule, the 30-run guard and the owner flag); the statement that live-agent steps run on release and not in automatic CI; the unverified facts still open (conditional GitHub writes, whether the reader launch receives injected output-style text, which tiers the owner may use, the confirmed no-tools and effort forms of `./artifacts/no-tools-form.md` and `./artifacts/eval-launch-flags.md`); the plan-level decided rules the owner is asked to confirm (baseline split, serial ranked calls, strict verbatim evidence); and the procedure for the coordinator to file the two sub-items of Task 3 under issue 549. Link, do not copy, `docs/reference/model-aliases.md`. Spec sections 1, 12, 13 and 15 and accuracy check rows 1 to 7.

Acceptance criteria:
- The document exists, names each gate with who runs it and what a pass looks like, and `uv run pytest tests/review tests/skills tests/recommend tests/unit/test_cli_install.py tests/commands tests/agents -q` passes after all earlier tasks.
- `make lint` reports no new issue in the files this plan added, and `make verify-sync` passes.
- The document contains no claim that a gate was run; it states each as not yet run.
