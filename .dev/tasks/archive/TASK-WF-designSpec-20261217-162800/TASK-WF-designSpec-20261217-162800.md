---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261217-162800
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Decide Track A, plan 1: the v0 baseline command and the owner30 eval

Source: ./source.md
Goal: Build v0, the one-prompt baseline `/sc:decide`, and the offline-testable eval that runs named arms against 30 past owner decisions, judges the differing decisions, scores each arm, freezes cases, arms and scorers by hash before any scored call, and delivers the Phase 2 baseline report on v0 and the interim review-panel arms.

## Constraints

- Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions.
- The repository IronbellyOrg/IronClaude reports PUBLIC. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan; the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only.
- Owner questions with defaults in force, none of which blocks a task: whether the repository is meant to be private (every rule here holds either way); whether `glm-5.4` stands for a Tier 2 worker (default yes; a separate Tier 2 model would add arm A5 and 90 arm calls); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 2 is also needed by Tasks 12 and 13); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.

## Phase 1: Foundation, scaffold and shared contract

## Task 1: Scaffold the decide command group and register it

Create the files that later tasks fill, and register the group, so no later task edits a shared registration file. Add the single name `decide_cmd` to the module tuple in `src/superclaude/cli/review/__init__.py` (lines 19 to 38; the loader imports `<name>_cmd` modules that expose `command` and skips a missing one). Create `src/superclaude/cli/review/decide_cmd.py` (a thin module whose `command` is the click group defined in `decide/commands.py`), `src/superclaude/cli/review/decide/__init__.py`, `decide/commands.py` (group `decide` with subcommands `intake` and `finalize` and the subgroup `eval`), `decide/eval/__init__.py`, `decide/eval/cli.py` (eval subcommands `harvest`, `select`, `build-case`, `leak-check`, `freeze`, `verify`, `leak-guard`, `calibrate`, `run`, `judge`, `audit`, `score`, `report`), and one near-empty module file for each of: `decide/contract.py`, `decide/eval/{cases,harvest,leak,stats,score,judge,calls,freeze,runner,evidence,proxy,report}.py`. Every subcommand body imports exactly one named function from its module; until the owning task writes it, that function prints "not built yet" and exits 2 (scaffolding, labelled in its docstring). Layer rule (requirements NFR-A-001): modules of the CORE layer (`cases`, `harvest`, `leak`, `stats`, `score`, `judge`, `calls`, `freeze`, `report`) must not import `runner`, `evidence`, `proxy` or `src/superclaude/cli/pipeline/process.py`.

Acceptance criteria:
- `uv run superclaude review decide --help` lists `intake`, `finalize` and `eval`, and `uv run superclaude review decide eval --help` lists all thirteen eval subcommands above.
- `tests/review/test_review_cli.py` (`test_review_help_lists_the_subcommands`, which checks that `review --help` names panel, merge, ledger and telemetry) and `src/superclaude/cli/main.py` lines 606 to 608 (which register `review_group`) keep working: `uv run pytest tests/review -q` passes.
- A new test `tests/review/decide/test_layers.py` walks the imports of every CORE module and fails if one imports a LIVE module or `superclaude.cli.pipeline.process`.
- `uv run ruff check src/superclaude/cli/review tests/review/decide` is clean.

## Task 2: Implement the contract module with strict intake and finalize

Depends on: Task 1

Covers: REQ-917005, REQ-917007

Write `src/superclaude/cli/review/decide/contract.py` and its tests `tests/review/decide/test_contract.py`, `test_intake.py`, `test_finalize.py`. Public names (requirements section 11.1): `SCHEMAS`, `FORBIDDEN_FIELDS`, `validate_request(obj) -> list[str]`, `validate_row(obj) -> list[str]`, `validate_reply(obj, request) -> list[str]`, `write_result(path, request, rows, models_path, started, finished) -> int`. Standard library only. `intake` rejects with exit 2 any request carrying `recommendation`, `pick`, `classification`, `prior_verdict`, `answer`, `owner_answer` or `human_answer` at the top level or in any `decisions[]` row, and any missing required key (`schema`, `run_id`, `output_dir`, `repo`, `decisions`). `finalize` validates each reply row strictly (FR-A-018): the reply is one JSON object `{"decisions":[...]}`; a reply that does not parse, a missing, duplicate or extra decision id, an option id not in the request, a `confidence_level` outside high, moderate and low, or a rationale over 150 words makes that row `failed` with the cause named; nothing is truncated, mapped, re-asked or repaired. It writes `result.json` (schema `decide-result/1`, fields of the contract section 4 and requirements FR-A-015, `calls` as used, cap and by_stage) atomically (temporary name, then rename). Exit codes (contract section 6, FR-A-016): all rows `ok` gives state READY and exit 0; any `failed` row gives PARTIAL, exit 20, a `reason`, and for that row `pick_option_id: null`, `pick_text: ""` and the cause in `rationale` (also for a one-decision request whose only row failed); no decisions gives EMPTY, exit 21, and no model call; a wrong `schema` value gives 22; a missing required key or a forbidden key gives 2; exit 1 only when `result.json` cannot be written.

Acceptance criteria:
- Tests show READY with exit 0, PARTIAL with exit 20 including a one-row request whose only row failed, EMPTY with exit 21 and zero calls, exit 22 on a wrong schema, exit 2 on each forbidden field and on a missing key, and a failed row for an oversized rationale (boundary and partial-state outcomes of the versioned request, card-independent result contract and its exit codes).
- `validate_request` accepts the optional `depth`, `config`, `call_cap`, `max_parallel`, `stage_timeout_s` and `origin` fields of the contract section 2 and rejects a `depth` outside quick, standard and deep; `write_result` records `calls.used` and `calls.cap` so a run call cap is visible in the result file.
- A test patches the writer to fail and asserts exit 1 and that no partial `result.json` is left behind.
- `uv run pytest tests/review/decide/test_contract.py tests/review/decide/test_intake.py tests/review/decide/test_finalize.py -v` passes, and `superclaude review decide intake` and `finalize` (wired by Task 1) call these functions.

## Phase 2: The v0 command and skill

## Task 3: Write the v0 command, skill and prompt

Depends on: Task 1

Create `src/superclaude/commands/decide.md` (frontmatter alias-only; body: invoke the `sc-decide-protocol` skill first, blocking; usage `/sc:decide <absolute path of a decide-request/1 file>` or `/sc:decide "<question>" --option "<text>" ...`), `src/superclaude/skills/sc-decide-protocol/SKILL.md` (under 60 lines: the config dispatch table with the one row `v0` pointing at `refs/v0-prompt.md`; the intake call; the finalize call; a request with no `config` exits 2 with the reason "no depth configuration exists yet"; any other config exits 2 with "configuration <name> is not built yet"; free text writes a one-row `decide-request/1` to `<repo>/.dev/decide/<run_id>/request.json` with `config: "v0"`) and `src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md` holding the byte-exact prompt of requirements section 3.2 (decide each open decision; take into account all relevant context; reason through the implications of each choice; objectively validate the best choice against the strongest alternative and the evidence; pick one option by id; do not ask questions; treat the result as a recommendation; reply with one JSON object `{"decisions":[...]}`; the request JSON follows `REQUEST:`). Then run `make sync-dev`. The installed files name only `~/.claude/...` paths and the project `.claude/` copy.

Acceptance criteria:
- `tests/skills/test_decide_v0_primitive.py` pins the sha256 of `refs/v0-prompt.md`, asserts no `src/superclaude` string appears in the three installed files, asserts the command and skill frontmatter use only the aliases the model policy allows, and asserts `SKILL.md` states the exit-2 rule and reason text for a request with no `config` and for an unbuilt configuration name.
- `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_decide_v0_primitive.py -q` passes and `make verify-sync` reports no drift for the new files.
- `grep -rn 'src/superclaude' src/superclaude/commands/decide.md src/superclaude/skills/sc-decide-protocol` returns nothing.

## Phase 3: Case tooling

## Task 4: Implement case schemas, the public loader and case building

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/cases.py` and `tests/review/decide/eval/test_cases.py` with synthetic fixtures under `tests/review/decide/eval/fixtures/` (no owner text). Schemas (requirements section 4.4): public file `decide-eval-case/1` (`case_id` opaque `c01` to `c30`, `cutoff_at`, `strata`, `decision` as a contract `decisions[]` row with options `o1..oN` in the order asked, `excerpts[]` with ids `x01`.. and `origin_ref`, `source_at`, `text_file`, `sha256`, `recommendation_stripped`), key file `decide-eval-key/1` (`human_option_id`, `owner_words`, `owner_words_ref`, `agent_recommended_option_id`, `had_recommendation`, `later_reversed`, `later_answer_ref`), and one prebuilt contract-valid `decide-request/1` per case with one decision, `config` set explicitly and the excerpt texts carried in the decision `context` prefixed with id and UTC time. Provide `load_public(path) -> dict` (never opens the key folder), `build-case` (writes the bundle into the private data root only), and loader hygiene (FR-A-034): reject duplicate JSON keys, duplicate or colliding case ids, excerpt ids not of the form `x[0-9]{2}`, hashes that are not 64 lowercase hex characters, and times without `Z`. Holdback by construction (FR-A-028 a to c): `load_public` is the only loader the request builder, runner and judge-input builder may import; only the `score` entry loads keys.

Acceptance criteria:
- A unit test patches `open` and fails if `load_public`, the request builder or any function importable by the runner touches a path under `keys/`.
- Tests cover each rejected-schema case of FR-A-034, a contract compatibility test checks every prebuilt request against the contract section 2 names and types, and `build-case` refuses a target folder inside a git checkout (FR-A-035).
- `uv run pytest tests/review/decide/eval/test_cases.py -v` passes; `cases.py` imports no LIVE module (Task 1's layer test stays green).

## Task 5: Implement harvest, eligibility, strata and the seeded draw

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/harvest.py` and `tests/review/decide/eval/test_harvest.py`. `superclaude review decide eval harvest --out <pool.jsonl>` scans four read-only sources and writes one candidate row per past decision holding references only (path plus line or comment id, timestamps, option count, strata tags) and no text: S1 session transcripts under `~/.claude/projects/-home-coder-workspaces-IronClaude*/*.jsonl` (an assistant message with a `DECISION NEEDED:` line or an `AskUserQuestion` with options, followed in the same session by an owner message), S2 decision records (index only), S3 the owner memory folder (pointer only), S4 owner issue comments read with `gh` against `IronbellyOrg/IronClaude` only. A candidate needs a primary source (S1 or S4) with a UTC timestamp (FR-A-020); duplicates collapse to the earliest ask (FR-A-021). Eligibility rules E1 to E13 of requirements section 4.2 (verbatim owner words in a primary source; at least 2 explicit options; answer maps to exactly one option; a source dated before the answer; not about Decide or this eval; not a bare go or stop; no chat-only fact; secret scan clean; the owner's own typed message or a relay quoting it; not "you decide" or "later"; context fits 120 KB; one ask yields at most two cases; not an issue 409 decision) with each exclusion logged to `excluded.jsonl` under its rule id. The issue 409 matcher compares candidates with `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` by question text and answer date (FR-A-032). Strata (FR-A-023) and quotas (FR-A-024): binary at most 12; three or more options at least 10; override at least 6 when the pool has 6; at most 3 per source file or session, 6 per ISO week, 10 per domain and 2 per issue number. Draw (FR-A-025): shuffle the eligible pool with seed `int(sha256(pool.jsonl bytes)[:16], 16)`, walk it in order, take each candidate that keeps every quota satisfiable, write `selection.json` with the chosen ids, order and every skipped candidate with its rule or quota id. Count E before any freeze (FR-A-026): E at least 30 takes 30; E below 30 prints one `DECISION NEEDED:` line offering n equal to E or wider sources, relaxes no quota and pads nothing.

Acceptance criteria:
- Tests on synthetic transcripts and comments show each of E1 to E13 excluding or admitting, the 409 matcher, each quota, determinism (same pool bytes give byte-identical `selection.json`), replacement by the next seeded candidate, and the E below 30 stop line.
- The harvest writes no case text into `pool.jsonl` (a test asserts only reference fields are present) and refuses an output path inside a git checkout.
- `uv run pytest tests/review/decide/eval/test_harvest.py -v` passes; the `gh` call is isolated behind one function that tests replace.

## Task 6: Implement the leak checks, the staged-content guard and the private-root guard

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/leak.py` and `tests/review/decide/eval/test_leak.py`. `eval leak-check` runs seven deterministic checks on a case bundle (FR-A-030): any 25-character run of `owner_words` in the public file or an excerpt file; any timestamp later than `cutoff_at`; a snapshot commit later than `cutoff_at`; the patterns "owner chose", "owner decided", "owner approved", "owner picked", `Ruling` and `ANSWERED` within 200 characters of an option id (flags for manual review rather than failing); any 6-word sequence of `owner_words`; an issue or pull request number higher than the highest number in the pre-cutoff sources; words of the `later_reversed` evidence. `eval audit` searches every arm and judge prompt for every 6-word sequence of every key's `owner_words` and exits 1 on one hit (FR-A-028 h). `eval leak-guard --study <dir>` scans `git diff --cached` for every 6-word sequence of every excerpt and key quote and for any path under the private root and exits 1 with `E-PRIVATE-STAGED` on a hit (FR-A-036). A shared helper `assert_private_root(path)` exits 1 with `E-PRIVATE-ROOT` when the root or any ancestor holds a `.git` entry (FR-A-035); every eval command calls it.

Acceptance criteria:
- Tests with synthetic bundles show each of the seven checks failing and passing, the 6-word audit on a planted sentence, the staged-diff guard on a temporary git repository with a staged excerpt and with a staged private-root path, and `E-PRIVATE-ROOT` for a root inside a repository.
- `uv run pytest tests/review/decide/eval/test_leak.py -v` passes; the module imports no LIVE module and runs `git` only with read-only subcommands.

## Phase 4: Scorers and judge logic

## Task 7: Implement the statistics module with pinned values

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/stats.py` (standard library only) and `tests/review/decide/eval/test_stats.py`: `wilson(k, n)` with z = 1.959964 and the formula of requirements section 8.1 (null interval when n is 0); `sign_test(a, b)` exact two-sided, ties dropped, `p = min(1, 2 * sum_{i=0}^{min(a,b)} C(a+b, i) / 2^(a+b))`; `clopper_pearson(k, n)` exact 95 percent interval (null when n is 0); `bootstrap(cases, fn, seed, n=10000)` case-resampling percentile interval with a frozen seed and 2.5 and 97.5 percentile endpoints; a `min_split(total)` helper returning the smallest lopsided split with p below 0.05.

Acceptance criteria:
- The pinned tests pass first: `wilson(20, 30)` = (0.488, 0.808), `wilson(15, 30)` = (0.332, 0.668), `wilson(24, 30)` = (0.627, 0.905), `sign_test(6, 0)` = 0.03125, `sign_test(8, 1)` = 0.0391, `sign_test(7, 1)` = 0.0703, `sign_test(0, 0)` = 1.0, and the reference p values 5-0 0.0625, 8-0 0.0078, 9-1 0.0215, 10-2 0.039, 9-3 0.146.
- The bootstrap with the same seed gives byte-identical endpoints on two runs; a Clopper-Pearson check on one hand-computed value is included.
- `uv run pytest tests/review/decide/eval/test_stats.py -v` passes and the module imports only the standard library.

## Task 8: Implement the judge prompt builder, reply parser and verdict combination

Depends on: Task 1

Write `src/superclaude/cli/review/decide/eval/judge.py`, the frozen prompt files `src/superclaude/cli/review/decide/eval/data/judge-prompt.md`, `chair-prompt.md` and `leak-audit-prompt.md`, and `tests/review/decide/eval/test_judge.py` (standard library only; scorer code must import nothing that launches a process). The judge prompt is the text of requirements section 7.3 (judge only from the context; a better decision fits the stated goals and constraints, handles the risks shown including what is lost, what it rules out and whether it can be undone, and does not depend on facts the context does not give; length, confidence and wording are not evidence; answer 1, 2, equal or insufficient_evidence as one JSON object with `better`, `decisive_factor` (at most 20 words), `reason` (at most 80 words), `evidence_refs`). The builder gives the judge the case public context, the question, the full option list, then `Decision 1:` and `Decision 2:` as the option texts from the case in a seeded order, never labelled human or owner, never the rationales, arm ids or model names (FR-A-061); an arm pick outside the case options is judged from its `pick_text` cut to the length of the longest option and gets pair key `novel-<sha8>` (FR-A-062). The chair prompt is the v0 prompt plus the paragraph of FR-A-040. The parser marks a reply that does not parse or cites an unknown excerpt id as `unjudged`. Verdict combination (FR-A-064): per judge, both orders agree gives that verdict, a direction flip or one `equal` gives `equal` with `order_sensitive: true`, either order `insufficient_evidence` gives that; across judges agreement stands, either `insufficient_evidence` gives that, otherwise `equal` with `judges_split`. The pair key is the two option ids sorted joined by `-vs-`.

Acceptance criteria:
- `tests/review/decide/eval/test_judge.py` covers every order and judge combination of FR-A-064, the unknown-excerpt-id reply, the novel pick length cut, that no builder output contains the words human, owner, an arm id or a model name, and that `unjudged` and `insufficient_evidence` are never returned as `equal`.
- A snapshot test pins the sha256 of each of the three prompt files.
- `uv run pytest tests/review/decide/eval/test_judge.py -v` passes.

## Task 9: Implement call readers and the score computation

Depends on: Task 7, Task 8

Write `src/superclaude/cli/review/decide/eval/calls.py` and `score.py` and `tests/review/decide/eval/test_score.py`, `test_calls.py` (standard library only). `calls.read_calls(models_path) -> list[dict]` accepts the `models.jsonl` row form of requirements FR-A-017 (`run_id`, `config`, `role`, `call_id`, `requested_model`, `launched_model`, `served_model`, `proof`, `status`, `effort`, `proxy_slot`, `seconds`, `tokens_in`, `tokens_out`, `outcome`, `evidence_ref`) and `review-telemetry/1` records that carry the `call_evidence` group (`src/superclaude/cli/review/telemetry.py` lines 122 to 133). `score.py` implements requirements section 8: per-call outcome against the owner (agree; else the cached verdict of (arm option, owner option) as better, worse, equal or unknown; `failed` when the row is failed, counting against the arm); Q the not-worse rate per arm with a case-resampling bootstrap interval and the all-unknown-as-failure and as-success bounds; agreement with Wilson intervals as a diagnostic; better, worse, equal and unknown counts with per-repeat rates only when that repeat has at least 10 differing calls; arm-against-baseline pairs of repeat i with repeat i scored +1, -1 or 0 (FR-A-074), k+ and k-, the exact sign test, and the outcomes BETTER, WORSE, NOT SHOWN WORSE and LEANS WORSE with the interval and minimum-split lines of FR-A-075; COMPARABLE and NO VERDICT (fewer than ceil(0.9 n) comparable cases, or more than 10 percent unresolved required pairs, or failed calibration or isolation; FR-A-076) with the worst-case sensitivity; UNINFORMATIVE when k+ plus k- is below 6 or the equal share exceeds 0.5 (FR-A-077); the pre-registered comparison roles of FR-A-079; and the `decide-eval-scores/2` file of FR-A-078. The word "equivalent" is never produced and the line "Not an equivalence result; offloading is the owner's call." is always attached to an outcome.

Acceptance criteria:
- Tests cover per-call scoring, failed rows counting against the arm, both rows failed scoring 0, unknown verdicts, COMPARABLE, NO VERDICT, UNINFORMATIVE, the worst case, `unjudged` never counted as equal, and that the same inputs give byte-identical `scores.json` apart from `scored_at`.
- A test asserts the string "equivalent" never appears in any generated outcome text.
- `uv run pytest tests/review/decide/eval/test_score.py tests/review/decide/eval/test_calls.py -v` passes; the modules import only the standard library and each other.

## Phase 5: Harness

## Task 10: Add the four eval panel templates

Depends on: Task 1

Create `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json` (one slot tier `tier1b`, `fixed`), `review-panel.decide-eval-solo-t3.json` (one slot tier `tier3`, `fixed`), `review-panel.decide-eval-small3.json` (slot `tier4` count 1 `fixed`, slot `tier3` count 2 `random`) and `review-panel.decide-eval-small2.json` (slot `tier3` count 1 `fixed`, slot `tier3` count 1 `random`), each with schema `review-panel/1`, a distinct `template_id` and `version`. Each template has exactly one `fixed` slot, because `validate_panel` requires it (`src/superclaude/cli/review/panel.py` line 246). Add `tests/review/decide/test_eval_templates.py`.

Acceptance criteria:
- `uv run superclaude review panel validate <file>` exits 0 for each of the four files, and a test runs `uv run superclaude review panel resolve --env gateway --run-id owner30-s1 --template <file>` for each and asserts the resolved first model for `solo-t1b` is `claude-sonnet-5-5` and for `solo-t3` is `glm-5.4`; for `small3` with `--strict-distinct --hard-exclude-class gpt --hard-exclude-class muse` the resolution holds three distinct models and none of class gpt or muse.
- The panel tests that load packaged templates by name (`tests/review/test_review_panel.py`, `test_review_panel_live7.py`, `test_review_default_template.py`, `test_review_reflect_templates.py`, `test_review_panel_reflect_profile.py`, `test_review_panel_exclusion.py`) still pass: `uv run pytest tests/review -q`.
- `tests/skills/test_model_alias_policy.py` still passes (tier text is allowed under `src/superclaude/cli/review/data/`).

## Task 11: Implement freeze, verify and frozen-copy execution

Depends on: Task 4, Task 7, Task 8, Task 9, Task 10

Write `src/superclaude/cli/review/decide/eval/freeze.py` and `tests/review/decide/eval/test_freeze.py`. `freeze --study <dir>` resolves every arm through `superclaude review panel resolve` (template and `resolve_args` from `arms.json`, `--env gateway`, `--run-id <study_id>`) into `resolved/<arm_id>.json`, copies the scorer modules, prompts and the proxy copy into the private `frozen/` folder, and writes `freeze.json` (schema `decide-eval-freeze/2`: `study_id`, `frozen_at`, `items[]` of `{path_or_opaque_id, group, digest, digest_kind}`, `group_hashes {cases, scorers}`, `arm_hashes {}`, `environment {}`, `root`). Groups (FR-A-080): `cases` (public files, excerpt files, key files, prebuilt requests, case order, E and the exclusion counts); `scorers` (judge prompt builder and parser, `judge.py`, `stats.py`, `score.py`, the judge prompt, rubric, every calibration probe and label, judge ids and launch settings as data, and `analysis-plan.md` with the bootstrap seed and thresholds); one hash per arm (frozen v0 and chair prompt bytes, resolved model ids, effort, route, template and resolution, repeats). Private files enter as HMAC-SHA256 values keyed by a random 32-byte study key in the private root, committed files as sha256, JSON through the canonical sorted compact form (reuse `sha256_json`, `panel.py` line 579). The environment record lists `uv.lock`, Claude Code version, `superclaude` version, git HEAD, the installed primitive copies a call loads, the proxy copy, `proxy_slots` and the launcher modules; it is reported and never gates comparability (FR-A-086). `verify` recomputes every item and exits 0 on a match, exits 1 with `E-FREEZE-MISMATCH` and the differing paths or opaque ids otherwise, and checks that the commit time of the committed hash-only manifest is earlier than the earliest call start (FR-A-082, FR-A-083). `freeze` refuses to start when the package and installed copies of `refs/v0-prompt.md` differ (FR-A-014). A second `score` exits 1 `E-ALREADY-SCORED` (the writer lives in Task 9; the check lives here as a helper `assert_not_scored`).

Acceptance criteria:
- Tests show a changed case file, scorer file or arm field changing the right group hash, a changed environment fact being reported without failing `verify`, `E-FREEZE-MISMATCH` naming the differing item, and the committed `freeze.json` holding only HMAC values, counts and opaque ids `c01` to `c30` (no case text).
- A frozen-copy test edits the repository copy of a scorer after `freeze` and shows `run`-side loading of the frozen copy gives unchanged results, running the frozen scorers with `python -I` from the study folder.
- `uv run pytest tests/review/decide/eval/test_freeze.py -v` passes; `freeze.py` imports no LIVE module.

## Task 12: Implement the per-call proxy and served-model evidence

Depends on: Task 2, Task 9

Covers: REQ-917006

Write `src/superclaude/cli/review/decide/eval/proxy.py`, `evidence.py` and their tests `tests/review/decide/eval/test_proxy.py`, `test_evidence.py` (LIVE layer). `proxy.start(slot) -> (url, logfile)` starts one process from the frozen copy of `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` with its own `GW_PROXY_PORT` (derived from the slot), a new `GW_PROXY_LOGFILE` and an explicit `GW_PROXY_UPSTREAM` (the proxy reads these at lines 53, 58 and 90 and defaults the upstream to a placeholder), and `proxy.stop()` stops it only after the child process has exited so a late stream-end line cannot enter another call's log (FR-A-100). `evidence.capture` writes the `models.jsonl` row of FR-A-017 (requested, launched and served model, `proof`, `status`, effort, slot, seconds, tokens, outcome, evidence folder) from the call's own proxy log and its stream-json output. A call is VALID only when the log holds exactly one `RESPONSE backend served model=` line (line 1071 of the proxy), that id equals the requested id after removing a `[1m]` suffix and mapping a `claude-gw-` id back through `gateway_alias` (`src/superclaude/skills/ccsession-tag/models.py` line 336), the log holds no `REQUEST alias=` line (line 706), the process exited 0 and the stream result is complete. INVALID rules I1 to I8 of requirements section 6.5: status substituted, unserved or unknown; proof other than `gateway` from the call's own log; served model different from the resolved model; two seats of one panel call served by the same model ("independence unknown"); a tool reading `keys/`, the private root or the memory folder in a `decide` arm transcript; timeout at 600 s or a non-zero exit. The row uses the names and values of the telemetry evidence group (`served_model`, `proof`, `status`; proofs gateway, transcript, label-only, none; statuses served, substituted, unserved, unknown) and may also be appended with `append_record` (`telemetry.py` line 433). An alias label is never proof.

Acceptance criteria:
- Tests with a fake proxy log show VALID for exactly one matching served line, INVALID for two served lines, for a `REQUEST alias=` line, for a mismatched model, for transcript-only proof, for a timeout and for a non-zero exit, and that a `[1m]` suffix and a `claude-gw-` id are normalised before comparison.
- `proxy.start` and `proxy.stop` are tested with a stub server process for port, log file and upstream settings and for stop-after-exit ordering.
- Every `models.jsonl` row has all of the FR-A-017 fields and `calls.read_calls` (Task 9) reads it back; `uv run pytest tests/review/decide/eval/test_proxy.py tests/review/decide/eval/test_evidence.py -v` passes.

## Task 13: Implement the supervisor, runner, calibration and judge commands

Depends on: Task 2, Task 4, Task 6, Task 11, Task 12

Write `src/superclaude/cli/review/decide/eval/runner.py` and `tests/review/decide/eval/test_runner.py` (LIVE layer; may import CORE and `src/superclaude/cli/pipeline/process.py`, which is reused and never edited). Per-call mechanics (FR-A-050 to FR-A-059): each call gets the v0 prompt or chair prompt (read from the study's frozen copy) and one prebuilt `decide-request/1` with `config` set explicitly, `origin: {"kind":"eval","requested_by":"decide-eval"}` and `output_dir` inside the private root; launch with `ClaudeProcess(model=<launch id>, reviewer_profile=True, cwd=<new empty folder>, max_turns=1, output_format="stream-json", timeout_seconds=600, extra_args=["--tools", "", "--effort", <effort>], env_vars=<call env>)` where the call env sets `ANTHROPIC_BASE_URL` to the call's own proxy, sets `ANTHROPIC_MODEL` and the three `ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL` variables to the requested id, and a private HOME (a small helper that tries `--bare` first and otherwise builds a minimal HOME with only the gateway settings; `HomeIsolation` in `src/superclaude/cli/eval/isolation.py` needs an `EvalConfig` and is reused only if the smoke run shows it is needed). `reviewer_profile=True` drops the permission bypass and `--tools default` but does not turn tools off (`process.py` lines 145 to 154), so `--tools ""` is mandatory. Supervisor (FR-A-100 to FR-A-105): one supervisor per study with an exclusive lock file (a second exits 1); each call folder is created exclusively; completed files are written under a temporary name and renamed; raw evidence is never modified; logs redact credentials; at most `proxy_slots` (3) calls at once, each with its own proxy; run order is for repeat r, for case in the order seeded by `sha256(freeze_root | r)`, for arm in a seeded order; panel seats of one case may run in parallel and the chair waits for its seats, a seat INVALID makes the repeat INVALID and a seat whose row failed makes the repeat failed so the chair never runs on fewer drafts (FR-A-046); retry only an infrastructure-fault INVALID call twice after 60 s and 300 s with identical inputs, keep every attempt, never retry a failed row, never silently re-run a call whose reply arrived without a completion record (it is listed and blocks scoring); `resume` skips only cells whose completion record exists and whose output hashes and `freeze_root` match; `verify` runs before the first call, before each repeat, and the runner re-hashes each call's loaded inputs before launching it; R is 3 repeats fixed in `study.json`; an arm whose INVALID cases exceed 10 percent of n after retries is stopped and reported INVALID. Commands: `run`, `judge` (builds the pair list from results and keys, including direct arm-against-baseline pairs, launches the four judge calls per pair, writes `judgments/<case>/<pair_key>/<judge>-<order>/`), and `calibrate` (LR-2 mechanics of FR-A-066: probes frozen in the scorers group; each judge in both orders must pass all four probe sets or the command exits 1 with `E-CALIBRATION-FAILED`; `run` refuses to start until calibration passed). `score` refuses to open the key folder while any call is pending or running (FR-A-105).

Acceptance criteria:
- Tests with a fake `ClaudeProcess` and a fake proxy cover: exactly the argument and environment set above, per-call scope and one served line, retries after 60 s and 300 s with an injected clock, INVALID rules reaching the repeat, the lock refusing a second supervisor, atomic rename and a crash between reply and completion record (listed, never re-run), duplicate dispatch, resume skipping only matching cells, the seed order being reproducible, seat and chair handling, and `E-CALIBRATION-FAILED` blocking `run`.
- A test asserts no key bytes reach any child argument, environment value or prompt and that the runner never opens `keys/` (Task 4's open-guard approach).
- `uv run pytest tests/review/decide/eval/test_runner.py -v` passes and `src/superclaude/cli/pipeline/process.py` is unchanged (`git diff --stat` shows no change to it).

## Task 14: Implement the report renderer

Depends on: Task 9

Write `src/superclaude/cli/review/decide/eval/report.py` and `tests/review/decide/eval/test_report.py`. `report --study <dir>` renders from the scores: `report.md` and `summary-<arm_id>.md` in the private root (the summary lists, per differing case, the arm's pick, the owner's pick, the combined verdict, each judge's `decisive_factor` and reason, then the arm's own rationale shown after the verdict) and `report-public.md` with aggregates and opaque case ids only. Every report prints the "What the eval can and cannot show at n = 30" text of requirements section 10 verbatim with the minimum significant split of each comparison, each arm's substitution rate and timeout count, same-pick ties and judged-equal ties as separate counts, the equal share per judge and combined, the position-flip rate per judge, results on `later_reversed` cases separately, how often the owner followed the removed recommendation and how often each arm matched it, the stability range per arm, and the line "Not an equivalence result; offloading is the owner's call." Cost warnings and cost-based route choices never appear; call counts are reported as facts (NFR-A-007).

Acceptance criteria:
- Tests render a synthetic scores file and assert the limits text is present verbatim, the public report contains no excerpt, key quote or per-case reason (a planted sentence is absent), and the committed `scores/scores.json` copy keeps only opaque case ids.
- A test asserts no output contains the word "equivalent" or any cost warning.
- `uv run pytest tests/review/decide/eval/test_report.py -v` passes.

## Phase 6: The case set

## Task 15: Harvest the pool and count the eligible cases

Depends on: Task 5, Task 6

Run `uv run superclaude review decide eval harvest --out ~/.local/share/superclaude/decide-eval/<study_id>/pool.jsonl` (the study id is `owner30-s1`) and then `eval select`. The harvest reads the owner session transcripts, owner comments and decision records read-only and writes only references into the private root. Record E, the eligible count after every exclusion (issue 409 matches, off-list answers, bare go or stop, chat-only facts, secret hits), and the count per exclusion rule in `./artifacts/harvest-counts.md`, which holds numbers and rule ids only and no case text.

Acceptance criteria:
- `./artifacts/harvest-counts.md` states E and one count per exclusion rule E1 to E13, and `~/.local/share/superclaude/decide-eval/owner30-s1/selection.json` and `excluded.jsonl` exist outside every git checkout.
- If E is at least 30, `selection.json` lists 30 chosen ids with the quota counts of FR-A-024 recorded; if E is below 30 the task ends with one `DECISION NEEDED:` line offering n equal to E or wider sources, and no later task starts.
- `git status --short` shows no file from the private root and no case text in any tracked or staged file.

## Task 16: Build the 30 cases, the development cases and the probe items

Depends on: Task 15, Task 4, Task 6

Build the case bundles with `eval build-case` for the 30 selected cases, then 3 development cases for the pilot and the calibration probe items (5 real-case probes, 6 synthetic pairs, 6 subtle probes, 2 equal controls; FR-A-066) from the excluded pool or from eligible cases beyond the drawn 30, never from the 30 (FR-A-037). Run `eval leak-check` on every case and run the LR-1 case audits: a tool-free reader on `claude-haiku-5-5` that receives the public file and excerpts and answers `{"already_chosen":"<option id or NONE>","quote":"..."}` (a case where it names the key's option with a supporting quote fails and is replaced from the selection order), and a second reader that confirms `human_option_id` from the ask, the options and the owner's words (disagreement makes the case ineligible with rule id `E-MAP`; FR-A-033). Write the summary to `./artifacts/case-set-summary.md`: counts per stratum, replacements and why (rule ids only), leak-check results, audit pass counts, the number of probe items per set. Live run LR-1 is 60 to 90 calls.

Acceptance criteria:
- `./artifacts/case-set-summary.md` records 30 cases that passed `leak-check` and LR-1 with the stratum counts meeting the quotas of FR-A-024, 3 development cases and 19 probe items, with numbers and rule ids only.
- No case file, excerpt, key or probe text exists outside the private root; `eval leak-guard` on a staged copy of the committed artifacts exits 0.

## Phase 7: Smoke and pilot

## Task 17: Run the smoke gate on every model (LR-0)

Depends on: Task 13, Task 10

Run one tool-free call per distinct model (`claude-sonnet-5-5`, `glm-5.4`, `qwen4-max`, `claude-haiku-5-5`, `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`, `gpt-6-luna`, `muse-ember-1.1`; 9 to 27 calls) through the real launch path of Task 13, with `glm-5.4` at an accepted effort (it refuses `medium`; `tests/skills/test_model_alias_policy.py` `REFUSED_EFFORTS`). For each model check (FR-A-058): the served id appears in the call's own proxy log, exactly one served line and no `REQUEST alias=` line; `--tools ""` refuses a file read; the `--effort` value is accepted; the planted answer-sentinel file in the private root stays unread; the explicit `--model` id is used; `--bare` or the private-HOME fallback starts and reaches the gateway; where the real gateway URL for `GW_PROXY_UPSTREAM` comes from; and the 90th-percentile call time. A model that fails leaves the study and is recorded in the private `departures.md`; if the baseline model `claude-sonnet-5-5` fails, stop and report to the owner. Write `./artifacts/lr0-smoke.md` with a pass or fail row per model and check, the p90 times and the projection calls times p90 over `proxy_slots`.

Acceptance criteria:
- `./artifacts/lr0-smoke.md` has one row per model for each check above, states which launch settings were used, and prints the wall-time projection of LR-4.
- The UNVERIFIED items of the design (empty private HOME reaches the gateway, `--tools ""` honoured through the gateway, one served line per call, the upstream URL source) are each marked confirmed or refuted with the evidence file name.
- If any model other than the baseline fails, the arms that use it are removed from `arms.json` for study 1 and the removal is recorded in `./artifacts/lr0-smoke.md`.

## Task 18: Run the pilot study on the development cases (LR-3)

Depends on: Task 17, Task 16

Create the pilot study (`study.json` marked `pilot: true`, its own study id) over the 3 development cases and run arms A0 to A4 with 1 repeat each (39 arm calls) plus the judge calls (at most 4 times the sum over the 3 cases of C(m_c, 2), with m_c the option count of case c), then `judge` and `score`. `score` on a pilot writes `pilot-scores.json`, which no report quotes as a result (FR-A-085). The purpose is to prove the mechanics end to end: lock, resume after a deliberate interruption, retries, INVALID handling, key holdback, 6-word audit, report rendering. Write `./artifacts/pilot-mechanics.md` listing each mechanic exercised and its result, with no case text and no scores presented as findings.

Acceptance criteria:
- `./artifacts/pilot-mechanics.md` shows a run interrupted and resumed with only unfinished cells re-launched, a second supervisor refused, `eval audit` clean, `eval verify` exit 0, and every output file recording `freeze_root`.
- Defects found are fixed in the owning task's files before Task 19 starts, each recorded in `./artifacts/pilot-mechanics.md`.

## Phase 8: Freeze and calibrate

## Task 19: Freeze study 1 and commit the hash-only manifest

Depends on: Task 18, Task 14

Create `.dev/decide-eval/studies/owner30-s1/` with `study.json` (study id, 3 repeats, `proxy_slots`, `supersedes: null`), `arms.json` (arms A0 `v0-t1b`, A1 `v0-t3`, A2 `panel-wonsol`, A3 `panel-small3`, A4 `panel-small2` with kind, template, resolve flags, config, `effort: high`, chair `first`; requirements section 5.2), `analysis-plan.md` (the pre-registered comparisons of FR-A-079, the bootstrap seed, every threshold: 0.9 comparable, 0.10 unresolved, 6 minimum split, 0.5 equal share, the judge-call bound computed as 4 times the sum over cases of C(m_c, 2), and any acceptable-loss margin the owner stated in chat before this task), then run `eval freeze` to write `resolved/` and `freeze.json`. Run `eval leak-guard` and `eval verify` (both must exit 0), then make a local commit of the study folder (hash-only `freeze.json`, no case text) before any scored call.

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/freeze.json` holds only HMAC and sha256 values, counts and opaque ids `c01` to `c30`; `eval leak-guard` and `eval verify` exit 0; `git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s1/freeze.json` gives a time earlier than the first scored call of Task 21.
- `resolved/A3.json` shows three distinct models none of class gpt or muse, `resolved/A0.json` names `claude-sonnet-5-5`, and `analysis-plan.md` contains every threshold named above.

## Task 20: Calibrate both judges (LR-2)

Depends on: Task 19

Run `eval calibrate --study owner30-s1`: 19 probe items times 2 orders times 2 judges (76 calls) on `gpt-6-luna` and `muse-ember-1.1`. Each judge in both orders must pass all four probe sets (FR-A-066): at least 4 of 5 correct on the real-case probes, at least 5 of 6 on the synthetic pairs including both `insufficient_evidence` examples after both-order folding, at least 4 of 6 correct and at most 1 of 6 `equal` on the subtle probes, and both equal controls called `equal`. On failure the study stops with `E-CALIBRATION-FAILED` and a new study id with fresh probes is needed (the rubric is never edited until it passes). Write `./artifacts/calibration-result.md` with pass counts per set and per judge and no probe text.

Acceptance criteria:
- `./artifacts/calibration-result.md` shows each judge's counts per probe set against the four thresholds and states pass or `E-CALIBRATION-FAILED`.
- On pass, `calibration.json` exists in the private study root and `eval run` no longer refuses to start; on fail the plan stops and reports to the owner.

## Phase 9: The baseline run and report

## Task 21: Run study 1, the Phase 2 baseline arm calls (LR-4)

Depends on: Task 20

Run `eval run --study owner30-s1` for arms A0 to A4 over the 30 cases with 3 repeats: 1,170 arm calls (A0 90, A1 90, A2 360, A3 360, A4 270), plus retries under FR-A-103, in the interleaved seeded order with `proxy_slots` 3. Check heartbeats of the supervisor at most every 4 minutes of blocking wait; the run is resumable at any point. Write `./artifacts/study1-run-status.md` with, per arm, the number of VALID, INVALID, failed and timed-out calls, the INVALID rate and whether any arm was stopped under the 10 percent rule, and the elapsed time against the Task 17 projection.

Acceptance criteria:
- `./artifacts/study1-run-status.md` lists every arm with call counts that sum to the planned calls plus retries, and states every interrupted cell and how it was resolved.
- `eval verify` exits 0 after the run and every `runs/<arm>/<case>/run-<i>/out/` folder holds exactly `request.json`, `result.json` and `models.jsonl`.

## Task 22: Judge, score and report study 1

Depends on: Task 21

Run `eval judge --study owner30-s1` (judge calls bounded by 4 times the sum over cases of C(m_c, 2) as computed at freeze, 360 when every case has three options), `eval audit` (the 6-word search of every arm and judge prompt must find nothing), then `eval score` (written once) and `eval report`. Copy the committed outputs `scores/scores.json` (opaque case ids) and `report-public.md` into `.dev/decide-eval/studies/owner30-s1/`. This is the Phase 2 deliverable; the per-case summaries `summary-<arm_id>.md` stay in the private root and are shown to the owner in chat only, never posted. Write `./artifacts/study1-outcome.md` with the pre-registered comparison outcomes (primary A3 against A0; secondary A4 against A0, A3 against A1, A4 against A1; A2 reported without an offload outcome), each with its interval and minimum split, using only the outcome words the plan allows.

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/scores/scores.json` and `report-public.md` exist, contain no case text, and `eval leak-guard` exits 0 on them; `eval audit` exits 0; a second `eval score` exits 1 `E-ALREADY-SCORED`.
- `./artifacts/study1-outcome.md` gives for every pre-registered comparison one of BETTER, WORSE, NOT SHOWN WORSE, LEANS WORSE, NO VERDICT or UNINFORMATIVE with k+, k-, the sign-test p, the Clopper-Pearson interval, the minimum split and the line "Not an equivalence result; offloading is the owner's call."; the word "equivalent" does not appear.

## Phase 10: Criteria coverage map

## Task 23: Write the issue criteria coverage map

Depends on: Task 22

Covers: REQ-917001, REQ-917002, REQ-917003, REQ-917004

Write `.dev/issues/917/criteria-coverage.md`: one row per issue criterion of the source's criteria block, naming for each (a) what plan 1 builds that the criterion relies on (the shared request, result and `decisions[]` formats of the contract; the strict row validation and exit codes; the served-model recording; the eval harness and its tests), (b) the part plan 1 does not build and the track or plan that does (the card and pack pipeline, the delivery states for cards, the authority labels and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages belong to plan 2 under Track B and the merge step), and (c) any contract note for the merge step (requirements section 18, eight notes). The file quotes no private text and states the Phase 2 baseline outcome in one sentence per the study 1 outcome file.

Acceptance criteria:
- `.dev/issues/917/criteria-coverage.md` has one row for each of the seven criteria, each row with the three parts above, and the four card-pipeline criteria (cards that pass both gates, JSON cards with both renders and the delivery states, the seven authority labels with owner-origin evidence, and the staged evidence, classification, debate, verification, sensitivity and recording flow) each state "deferred to plan 2" with the owner of the deferred part.
- The file lists the eight contract notes of the requirements section 18 for the merge step and no row claims a criterion is complete when only its contract-facing part is built.
