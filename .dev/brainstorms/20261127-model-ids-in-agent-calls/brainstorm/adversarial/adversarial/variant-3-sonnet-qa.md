# Requirements SPEC (variant 3, QA lens): model ids in agent calls

Parent issue 915 (let agent calls accept ccsession model ids). Sub-issue 916 (agent refactor). Date 2026-11-27. Author lens: QA engineer (test surface, edge cases, regression risk, acceptance criteria).
Repo root: /home/coder/workspaces/worktrees/IronClaude/Coordinator. Policy test: /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py (re-read this session; line numbers below are from that read).

## 0. Conventions, assumptions, verification marks
- FR-nnn is a functional requirement, NFR-nnn a non-functional one. Every FR has an "Accept:" line (command and expected result).
- UNVERIFIED means I could not prove it from code or a live run in this session. VERIFIED means I read it in code this session or the brief's probe showed it.
- Plain-words glossary: "alias" is one of `sonnet`, `opus`, `haiku`, `fable`. "Tier id" is `claude-gw-tier1a`, `claude-gw-tier1b`, `claude-gw-tier2`, `claude-gw-tier2b` and so on. "Named id" is `claude-gw-<model>` (for example `claude-gw-glm-5.3`), built by the gateway shim. "Native id" is a real Claude id kept as is (`claude-sonnet-5-5`). "Served" is the model the backend says answered.
- A1. Access is granted to the owner for all tiers (brief). A2. No source edit happens in this run; this document only specifies. A3. The live gateway list and `ccsession-models.json` may differ from the examples here at run time (UNVERIFIED for today's lists). A4. "30 calls per five-card run" is quoted from the risk evaluation (spec section 13 there), not re-measured.

## 1. Failover (question 1)

### 1.1 State table
| Item | Status | Evidence | Effect on a named id |
|---|---|---|---|
| Named id resolves by `named_fallback` (best tier position, ties to the higher tier), not a pin | FINISHED | issue 392 closed, PR 481 merged 2026-11-10; proxy `named_fallback` at line 440 (grep this session) | Requested model first, then the rest of its best tier |
| Out-of-usage reply switches at once; model parked for `Retry-After` else 3600 s | FINISHED | failover-research.md (a) | Immediate switch |
| Other server errors: counted, 3rd in a row parks (5 min, doubling to 60) | FINISHED | same | Two errors go back to Claude Code unchanged, third moves on |
| Image rejection and effort rejection skip the model for that request, no park | FINISHED | issues 737 and 517 closed; `_EFFORT_REJECT` at proxy line 426; tests at `tests/unit/test_ccsession_tiers.py` lines 1140, 1197, 1249 | A named GLM can be answered by another model of its tier |
| A model in no tier the role may use: plain forwarding, no failover | FINISHED (README per research, code line 711 not re-read) | failover-research.md (b) | No safety net |
| Switch to turn failover off | NOT FOUND (only `CCSESSION_TIERS=0`, which ends tier mode) | failover-research.md (c); Coder repo defaults file not read, UNVERIFIED | A named id cannot be pinned |
| Served model logged as `RESPONSE backend served model=` | FINISHED | proxy `audit()` at line 151; research (d) | After the fact, shared file, no run id |
| Requested versus served joined to a run | NOT STARTED (issue 489 lists it as future work) | research (d) | None |
| Model-policy hook (546, 551) | NOT STARTED, closed not planned | research (e) | None |
| In progress | NONE found; 915 and 916 are open, 489 is open | research summary | n/a |

### 1.2 Requirements
- FR-001. A run that names an id MUST record three fields per request: `requested_id` (as sent), `launch_route` (one of agent-frontmatter, env-alias, claude-p-model, subagent-env), `served_id` (from the log line). Accept: run the eval record writer on a fake log (test `test_run_record_has_requested_launch_route_served`); expected: all three keys present, none empty.
- FR-002. `served_id` MUST be compared to `requested_id` after normalizing both: lowercase, strip a trailing `[1m]`, strip a `claude-gw-` prefix. A mismatch MUST set `status=INVALID_SUBSTITUTED`, never silently credit the requested model. Accept: `uv run pytest tests/evals/test_served_join.py -k substituted -v` passes (path UNVERIFIED, see 2.5).
- FR-003. Because the proxy log carries no run id, the join MUST use the time window [run start, run end] plus the model names, and MUST mark the run `AMBIGUOUS` when another request with a different served model falls in the same window and the shim is shared. Accept: test `test_overlapping_windows_mark_run_ambiguous`.
- FR-004 (SHOULD, proxy change, separate issue). The proxy SHOULD log a `REQUEST named model=<id> tier=<tier>` line for a named id so requested is on record. Today only a tier-alias request writes `REQUEST alias=... -> real=...` (research (d), UNVERIFIED by live run). Accept: new shim test `test_named_request_logs_requested_name_and_tier` asserts the line.
- FR-005. A run MUST write the tier file version (`review-tiers/1`, 1.2.0 today) and the proxy log slice beside its record, so a later reader can replay which tiers applied. Accept: file exists and the record names the version.
- NFR-001. The join MUST NOT read credentials; it reads only the redacted log (the proxy writes no key, token, header or body, research (d)). Accept: grep of the produced slice for `Bearer` and `sk-` returns nothing.
- NFR-002. Failover MUST stay on for named ids in production. The eval path detects substitution; it does not try to disable it (no switch exists). Accept: no code path sets `CCSESSION_TIERS=0` for an eval run; `grep -rn "CCSESSION_TIERS" src/superclaude/cli` shows none added.
- UNVERIFIED: whether the fallback table in issue 392 still matches today's `ccsession-models.json`; whether IronClaude 523 (muse-ember-1.0 in Tier 4) shipped its data change.

## 2. Alias-policy test impact (question 2)

### 2.1 What each check does today and what happens if an agent names a ccsession id
| Check (real test name, line) | Reads | `model: claude-gw-glm-5.3` in a non-pin agent | `model: claude-gw-tier2` in a non-pin agent | Action |
|---|---|---|---|---|
| Frontmatter alias check `test_frontmatter_model_is_an_alias_when_present` (83) | agents, skills, commands frontmatter | FAILS (`model not in ALIASES`, line 99) | FAILS | CHANGE: accept maintained-list ids (FR-010) |
| Tier-text allow-list `test_tier_ids_appear_only_in_allowed_paths` (104) | text under agents, commands, skills, cli, hooks, core | passes (no `claude-gw-tier` text) | FAILS (agents/ is not in `TIER_TEXT_ALLOWED`, line 38) | CHANGE: allow-list gains a frontmatter-only rule for agents/ (FR-011) |
| Python full-id check `test_python_selection_constants_are_not_full_model_ids` (139) | Python string constants | not read | not read | KEEP unchanged; note `FULL_ID` (line 52) matches any `claude-sonnet-5-5` too, not only dated ids |
| Markdown `--model` check `test_markdown_does_not_pass_full_model_ids_to_model_flags` (164) | Markdown lines with `--model(s)` | `claude-gw-*` not matched by the regex (line 53) | same | KEEP; add a sibling that checks the flag value is allowed (FR-013) |

Other tests that break or need a decision when 916 lands (checked by reading the file this session):
- `test_cleanup_audit_docs_match_the_audit_scanner_pin` (199) asserts `audit-scanner` frontmatter equals `sonnet`. It FAILS the day audit-scanner moves to an id. CHANGE in the same step that migrates that agent.
- `test_issue_worker_allow_list_entries_exist` (246) and `ISSUE_WORKER_PINS` (29): stay valid; the three pins either remain or fold into the maintained list (decision in 2.3).
- `test_reflect_default_model_is_an_alias` (176): asserts `_DEFAULT_MODEL in ALIASES`; `src/superclaude/cli/reflect/commands.py:37` is `_DEFAULT_MODEL = "opus"` (re-read). That is an existing Opus default and conflicts with the never-default-to-Opus rule; it is NOT in scope for 915 or 916. Flag it to the owner; do not change it here.
- `test_mapping_document_states_the_exports_and_tiers_exist` (231): unaffected unless `docs/reference/model-aliases.md` is rewritten; then its three export lines must stay.
- Unaffected: `test_d12_manual_test_does_not_pin_the_old_reflect_model`, `test_issue_chains_use_the_default_brainstorm_models`, `test_retry_ladder_uses_the_variable_names_the_workspace_exports`.

### 2.2 Allow-list change
- `TIER_TEXT_ALLOWED` (line 38) keeps its four entries. Add one rule, not a path: "a file under `src/superclaude/agents/` may contain `claude-gw-tier` only on its `model:` frontmatter line, and the id must be on the maintained list". A body mention (for example in a Markdown example) still fails.
- `ISSUE_WORKER_PINS` stays as a stricter exact-match map (a pin file must equal its pinned id, lines 96-98), checked before the maintained-list rule.

### 2.3 New invariants (replace the alias-only rule)
- FR-010. Frontmatter `model:` MUST be one of: an alias or `inherit`; an exact issue-worker pin; or an id on the maintained list. The maintained list is computed, not hand-typed: the union of (a) the model names in `src/superclaude/cli/review/data/review-tiers.default.json`, turned into picker ids with `gateway_alias` from `src/superclaude/skills/ccsession-tag/models.py:336` (native ids kept as is, `is_native_model` at line 341), and (b) the tier ids that file names. Accept: `uv run pytest tests/skills/test_model_alias_policy.py::test_frontmatter_model_is_on_the_maintained_list -v` passes on a tree where one agent names `claude-gw-glm-5.3`.
- FR-011. See 2.2. Accept: `test_tier_text_in_agents_only_on_the_model_line` passes with the id on the `model:` line and FAILS when the same id appears in the agent body (negative fixture in a tmp dir).
- FR-012. Every named id used by any agent MUST have a recorded fallback rule: `named_fallback`'s result (tier and ordered backups) is stored in a checked-in table `fallback_rule` with a `tier_file_version`. The test recomputes the rule from `review-tiers.default.json` and fails when the stored rule differs (drift). Accept: `test_every_named_id_in_frontmatter_has_a_fallback_rule` and `test_recorded_fallback_rules_match_the_tier_file`. UNVERIFIED: that the proxy's `named_fallback` (which reads `ccsession-models.json` at run time) and the review tier file agree; the test MUST compare both and report a difference rather than assume.
- FR-013. NO full dated Anthropic id anywhere in frontmatter, Python or Markdown flags. Add `DATED_ID = re.compile(r"claude-(opus|sonnet|haiku|fable)-[0-9-]*\d{8}")` (eight-digit date). Existing `FULL_ID` stays for Python constants and `--model` flags. Accept: `test_no_dated_anthropic_id_in_frontmatter` fails on `claude-sonnet-4-5-20250929` and passes on `claude-sonnet-5-5` (undated native id from the tier file).
- FR-014. A `[1m]` suffix MUST NOT appear in frontmatter or Markdown of agents (it is a launcher detail; the proxy strips it, proxy line 679 per research). Accept: `test_frontmatter_ids_have_no_context_suffix`.
- FR-015 (SHOULD). Frontmatter ids for a model whose tier has a known effort rejection (issue 516, `issue-worker-t3` carries `effort: low`) MUST also carry an `effort:` line. Accept: `test_effort_rejecting_models_carry_an_effort_line`. UNVERIFIED which models reject today (the proxy decides at run time from the reply text).
- NFR-003. The policy test keeps reading `src/superclaude` only and stays STATIC (no network, no proxy). Accept: the file imports nothing that opens a socket; `uv run pytest tests/skills/test_model_alias_policy.py` runs offline in under 5 seconds (UNVERIFIED timing).

### 2.4 Edge cases the new tests must cover (each is one parametrized case)
| Case | Input | Expected |
|---|---|---|
| Collision suffix | `claude-gw-glm-5.3-2` | on the list only if `assign_aliases` (models.py:361) would produce it from the tier file; otherwise FAIL naming the id |
| `[1m]` suffix | `claude-gw-tier1b[1m]` | FAIL (FR-014); the launcher form is not a frontmatter form |
| Lowercasing | tier file `Qwen3.8-max` | maintained id is `claude-gw-qwen3.8-max`; `claude-gw-Qwen3.8-max` FAILS |
| Model outside every tier | `claude-gw-grok-4.7` after removal from all tiers | frontmatter test FAILS (not on list), and FR-012 reports "no failover rule" |
| Native id | `claude-sonnet-5-5` | passes the list rule; still caught by Python `FULL_ID` if put in a Python constant |
| Opus id | `claude-opus-5-5` in frontmatter of a non-eval agent | FAILS by an explicit `OPUS_IDS` deny rule (FR-016) |
| Empty or quoted value | `model: ""` | FAIL; `model: "claude-gw-glm-5.3"` passes (the helper strips quotes, line 70) |
| `inherit` | `model: inherit` | passes |
- FR-016. An Opus id or the `opus` alias MAY appear only in a named eval-cell file outside `src`, never in a shipped agent unless the owner decides (see 6). Accept: `test_no_opus_in_shipped_agents_except_owner_approved` with an `OWNER_APPROVED_OPUS` set that is empty by default. NOTE: this set would currently list `auggie-reviewer` and `eval-suite-author` until the owner decides, which is a regression guard, not a new rule.

### 2.5 Tests to add or change (exact list)
In `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py`:
1. CHANGE `test_frontmatter_model_is_an_alias_when_present` to `test_frontmatter_model_is_allowed_when_present` (alias, inherit, exact pin, or maintained id).
2. ADD `test_frontmatter_model_is_on_the_maintained_list`, `test_maintained_list_is_computed_from_the_tier_file`.
3. CHANGE `test_tier_ids_appear_only_in_allowed_paths` (keep), ADD `test_tier_text_in_agents_only_on_the_model_line`.
4. ADD `test_no_dated_anthropic_id_in_frontmatter`, `test_frontmatter_ids_have_no_context_suffix`, `test_no_opus_in_shipped_agents_except_owner_approved`, `test_effort_rejecting_models_carry_an_effort_line`.
5. ADD `test_every_named_id_in_frontmatter_has_a_fallback_rule`, `test_recorded_fallback_rules_match_the_tier_file`.
6. ADD a parametrized `test_policy_edge_cases` driving the 2.4 table against a tmp-dir fixture tree (the same pattern as `ISSUE_WORKER_PINS` negative checks).
7. KEEP `test_python_selection_constants_are_not_full_model_ids` and `test_markdown_does_not_pass_full_model_ids_to_model_flags` unchanged.
8. In step 916-migrate-audit-scanner only: CHANGE `test_cleanup_audit_docs_match_the_audit_scanner_pin` to read the new value.
New test modules (paths are proposals, UNVERIFIED that the folders exist): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/unit/test_ccsession_tiers.py` gets the shim-level tests (the file already has a `shim` fixture and `StandInGateway`, line 745); a new `tests/evals/test_served_join.py` gets run-record tests.

### 2.6 Safe migration order (each step ships alone and reverts alone)
1. Add the maintained-list loader and its two tests, with NO rule change yet (tests assert the computed list contains the five known named ids and the three tier ids). Revert: delete the helper.
2. Add `DATED_ID`, the no-suffix test and the Opus deny set (seeded with the two known opus agents so it passes today). These are stricter, change no agent. Revert: delete the tests.
3. Widen the frontmatter rule (FR-010) and add the agents/ tier-text rule (FR-011). Still no agent changes. Accept: whole file green; a fixture agent with `claude-gw-glm-5.3` passes, with `claude-gw-glm-9.9` fails.
4. Add the fallback-rule table and its two tests (FR-012) with an empty table (no ids in use yet).
5. Migrate ONE low-risk agent as a canary (for example `eval-run-reporter`, sonnet today) to a named id; run the 2.5 suite plus `make verify-sync`. Revert: one file.
6. Only then follow the 916 order in section 6.
Rule: after every step run `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py tests/unit/test_ccsession_tiers.py -q` and expect zero failures.

## 3. Access: discovering a model that is not served (question 3)

Current rule (VERIFIED in `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` lines 32-49 and `SKILL.md` line 169): a spawn whose pinned id is not served stops with `E-TIER-UNAVAILABLE`, names the agent file and the id, and does NOT fall back to an alias. A named id in no usable tier goes through the shim with no failover (research (b)), so an unserved named id shows up only as a gateway error on the first call. That is too late and too vague for an eval, so a preflight is needed.

- FR-020. Before the first model call of a run, a preflight MUST resolve every requested id into one of: `SERVED`, `NOT_SERVED`, `NO_ACCESS` (tier not usable for this role), `NOT_ON_LIST`. Sources: the shim's `GET /v1/models` list (the same list the picker uses, proxy docstring lines 1-27 per research), and `python3 .../ccsession-tag/models.py tiers` (the launcher's own usable-tier list, `ccsession` line 1113 per research). UNVERIFIED: that `GET /v1/models` omits models the role may not use; the preflight test below proves it on a live shim.
- FR-021. Any id that is not `SERVED` MUST stop the run before work starts with `E-TIER-UNAVAILABLE: <role> requests <id>, which this session cannot serve (<reason>).` Exit code non-zero. NO alias, tier or other-model substitution. Accept: `test_unserved_model_stops_with_e_tier_unavailable` (stub gateway lacking the id) expects the message and exit code, and `test_unserved_model_never_falls_back_to_an_alias` expects that no request reaches the stub gateway for `sonnet`.
- FR-022. The run header MUST list every unreachable model and the reason (risk 4 in the alias-risk evaluation). Accept: header lines `unreachable: <id> NO_ACCESS` present in a fixture run for a Member-role stub with no Tier 1.
- FR-023. Mid-run, a gateway 4xx for an id that passed preflight MUST mark the call `FAILED_UNSERVED` and stop the run (never retry under another id). Accept: `test_midrun_unserved_marks_failed_and_stops`.
- FR-024 (where the check lives). In ONE shared function, `preflight_models(ids, role)`, called by the dispatch layer that fills the review engine's `launch` map (`src/superclaude/cli/review/panel.py`, `launch = environment.get("launch", {})` per research line 615, UNVERIFIED re-read) and by the eval runner. NOT in the static policy test (no network), NOT in the proxy (it must keep forwarding), NOT in each agent file. Accept: `grep -rn "def preflight_models" src/superclaude` returns exactly one definition; both callers import it.
- Edge cases: a Member role has no Tier 1, so `claude-gw-tier1a` and `claude-opus-5-5` resolve `NO_ACCESS` (MODEL-TIERS.md per risk evaluation fact 7); a collision-suffixed id (`-2`) resolves only if the live list has it; `Qwen3.8-max` must be requested as the lowercased id; a trailing `[1m]` is stripped before the lookup.
- NFR-004. Preflight completes in under 5 seconds for 4 ids and makes zero model calls (it only lists). Accept: stub-gateway test counts `/v1/messages` hits as 0.

## 4. Size: models and configurations (question 4)

### 4.1 Pick
Four models, all from the evidence in the brief (default review panel plus the Claude option):
| Id | Why | Tier source |
|---|---|---|
| `claude-gw-muse-wonder-1.0` | default panel slot t5a | review-panel.wonsol.json (research section 5) |
| `claude-gw-gpt-6.1-sol` | default panel slot t5b | same |
| `claude-gw-muse-ember-1.0` | default panel slot t5c | same; UNVERIFIED that Tier 4 lists it (523) |
| `claude-sonnet-5-5` | the Claude option; native id, no alias | tier1b first entry |
Not chosen: Opus (never default; no eval cell needed to answer the questions here, so none is added), Haiku 5.5 (Tier 4, cheap baseline, can be a later cell), GLM, Qwen, Grok, Terra, Luna (kept out to start small; GLM and Qwen stay in the test fixtures only).

### 4.2 Configurations (three)
- C1 uniform: every Decide role runs the same model. 4 models.
- C2 default panel: the 3 panel models in their panel slots; sonnet-5-5 as fallback (muse-wonder-1.0's fallback per the tier file).
- C3 judge sweep: baseline sonnet-5-5 everywhere, swap ONLY the judge role to each of the other 3 models.

### 4.3 Run arithmetic (3 repeats each, 30 calls per five-card run, A4)
- C1: 4 models x 3 repeats = 12 runs.
- C2: 1 configuration x 3 repeats = 3 runs.
- C3: 3 swaps x 3 repeats = 9 runs (the sonnet baseline is C1's sonnet row, reused).
- Total: 12 + 3 + 9 = 24 runs; 24 x 30 = 720 calls. Compare: the risk evaluation's 13-model judge pilot is 13 x 3 = 39 runs and 1,170 calls; the full 4-model, 5-role grid is 4^5 = 1,024 configurations (30,720 calls per repeat) and is NOT planned.
- Stop rule: if C1 shows a model that fails the smoke test (FR-040), drop it before C2 and C3 and recompute (3 models: 9 + 3 + 6 = 18 runs).
- FR-030. The run plan MUST print this arithmetic in its header and refuse to start a plan above 30 runs without an owner flag. Accept: `test_plan_over_30_runs_requires_owner_flag`.
- FR-031. Every run row MUST carry `requested_id`, `served_id`, `launch_route`, `effort`, `repeat`, `status`. Accept: `test_run_row_schema`.
- FR-040. Smoke test per model before any scored run: one trivial call, one tool call, one call at the configured effort. A model that rejects the effort is recorded `EFFORT_REJECTED` and its cell is rerun with a lower effort or dropped, not scored as a failure of the model. Accept: `test_effort_rejection_is_recorded_not_scored_as_model_failure`.

## 5. Mechanism (question 5)

### 5.1 Route table
| Route | State | Max distinct models per process | Policy test impact | Keeps subagents |
|---|---|---|---|---|
| (a) id on the Agent call | CLOSED for this build: the tool refused `claude-gw-glm-5.3` with `InputValidationError ... expected one of "sonnet"\|"opus"\|"haiku"\|"fable"` (probe, 2026-11-27) | n/a | none | yes |
| (b) remap `ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL` per run | tier id VERIFIED served on 2026-11-05 (with an `unrecognized_model` notice, risk evaluation fact 4); named id UNVERIFIED | 3 (fable has no known variable, UNVERIFIED) | none (agents stay alias-only) | yes |
| (c) generated agent files with a full id, written outside `src` | frontmatter full id documented (sub-agents docs); 3 tier-id pins already run (VERIFIED in repo, `docs/reference/model-aliases.md`); named id UNVERIFIED | one per agent file, no limit | none outside `src`; the new rule applies inside `src` | yes |
| (d) one `claude -p --model <id>` per role | VERIFIED in code: `src/superclaude/cli/pipeline/process.py:164` `cmd.extend(["--model", self.model])`; named id served live UNVERIFIED | one per process | none | no (one flat session per role) |
| (e) `CLAUDE_CODE_SUBAGENT_MODEL` (and `_FORCE`) | documented only; zero hits in `src/superclaude` (research section 6); precedence against the frontmatter field UNVERIFIED; with `_FORCE` the Agent parameter is ignored | 1 for all subagents | none | yes |

### 5.2 What the probe proves and what stays UNVERIFIED
- Proves: for the installed Claude Code build, the Agent call parameter is a closed list of four aliases and an id never reaches the proxy through it. So route (a) cannot be the basis of 915 as written; "allow agent calls to accept ccsession ids" is only reachable through (b), (c), (d) or (e), or by a future Claude Code change.
- Stays UNVERIFIED: a tier id on the Agent call (same enum, so expected refused, not tested); a newer Claude Code build widening the list; whether `fable` is mapped to anything in tier mode.
- FR-050. Recheck the probe on every Claude Code upgrade with the one-line call. Accept: `test_agent_call_model_enum_snapshot` (an eval-side test that reads the tool schema from `claude --help` or a recorded schema file; if the enum grows, the test fails and prompts a re-evaluation). UNVERIFIED how to read the schema offline; fall back to a manual checklist item in the 915 close-out.

### 5.3 Choice
- Smallest supported route for the evals: (d), one process per role and model. Reason: the code exists and is used by the pipeline executor and reflect (`process.py` and `reflect/runner.py`), exact control of the id, no policy change, no generated files. Cost: no subagent orchestration inside one session.
- Fallbacks, in order: (c) when one session must hold several different models and delegate to subagents; (b) when 3 or fewer models are enough and no files should be written; (e) for the uniform C1 runs (one model for everything) when the run is a normal subagent workflow.
- Production agents (916) use (c) in the repo: a frontmatter id, which already has precedent (the three pins).

### 5.4 Minimal test per unverified route (one fresh session each; expected result and pass rule)
Common recording step: note `T0=$(date -u +%FT%TZ)`, run, note `T1`, then read lines of `~/.cache/ccsession/proxy.log` between T0 and T1 with `awk '$1>="'$T0'" && $1<="'$T1'"'` (lines start with an ISO timestamp, research (d)); run when no other session shares the shim (else the result is AMBIGUOUS, FR-003).
- Test (d): `claude -p --model claude-gw-glm-5.3 "say OK"`. Pass: reply contains OK and the slice contains `served model=` with a glm id. Fail: `unrecognized_model` error or a different served id (record the served id; this is substitution evidence, not a pass).
- Test (c): a temp folder OUTSIDE the repo (for example `mktemp -d /tmp/ironclaude-route-c.XXXXXXXX`) with `.claude/agents/probe-glm.md` whose frontmatter is `model: claude-gw-glm-5.3`; run `claude -p "use the probe-glm agent to say OK"` there. Pass: served id is glm. Delete the folder after. Never create it under the repo `.claude/` (project rule: that folder is sync output).
- Test (b): `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-glm-5.3 claude -p "spawn one subagent with model haiku and have it say OK"`. Pass: slice shows glm served for the subagent request. Also check the main request is NOT served by glm.
- Test (e): `CLAUDE_CODE_SUBAGENT_MODEL=claude-gw-glm-5.3 claude -p "spawn one subagent with no model and ask it to say OK"`; then repeat with an agent file that says `model: sonnet` and with `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` to learn the precedence. Pass: served id matches the expected winner per the docs; record any surprise.
- Negative control for all: repeat with an id that is not served (`claude-gw-nonexistent-9`) and expect the preflight (FR-021) to stop, or a gateway error, never a quiet answer by another model.
- FR-051. Each route that is used MUST have its minimal test recorded once in the 915 evidence file with the Claude Code version string. Accept: the evidence file lists route, version, T0, T1, served id, pass or fail.
- FR-052. A route MUST NOT be adopted until its test passes with a NAMED id (not only a tier id). Accept: gate in the 915 checklist.
- NFR-005. Route tests send one short prompt each (about 5 model calls in total for all routes); they run manually, not in CI (CI has no gateway). Accept: tests are marked `@pytest.mark.live_gateway` and skipped without the marker flag.

## 6. Sub-issue 916: the agent refactor (question 6)

### 6.1 Scope with counts (re-verified this session by `^model:` count)
- 50 agents (51 files, `README.md` is not one). 17 have a `model:` line: 12 `sonnet`, 2 `opus`, 3 tier pins (`issue-worker-t1` tier1b, `-t2` tier2, `-t3` tier2b). 33 have none (they inherit the caller's model).
- The 12 sonnet: audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser.
- The 2 opus: `auggie-reviewer.md`, `eval-suite-author.md`.
- Outside `agents/`: skill `src/superclaude/skills/sc-bare-review/SKILL.md` (`model: sonnet`, line 5 per research, not re-read) and the mirror `plugins/superclaude/agents/workflow-reviser.md` (line 6 per research). No command sets a model.
- Also touched: `docs/reference/model-aliases.md` (must be updated when the rule changes), `.claude/` dev copies via `make sync-dev` (never staged, project rule).

### 6.2 Key regression risk (QA finding)
A shipped agent that names a tier or gateway id stops with `E-TIER-UNAVAILABLE` outside a ccsession tier workspace (`tiers.md` lines 32-49, for the three pins today). The installed agents run in OTHER projects and on machines without the gateway. Migrating all 17 would therefore break non-ccsession users. FR-060: an agent file that names a gateway id MUST say in its body how it behaves outside a ccsession workspace (stop, or fall back to the alias on purpose). Accept: `test_gateway_id_agents_document_outside_workspace_behavior`. UNVERIFIED whether the owner wants that; it is decision D3 below.

### 6.3 Order (risk-ordered, each a separate PR step, each gated by the 2.5 suite)
1. 915 steps 1 to 4 of section 2.6 (policy test widened, nothing migrated).
2. Evals (section 4) decide the id per ROLE. No agent moves to an id before its role has a result (FR-061). Accept: each migrated agent names the eval row that chose its id in its commit message.
3. Canary: `eval-run-reporter`, `eval-docs-loader` (report and read roles, low blast radius).
4. Audit family (5 files) together with the change to `test_cleanup_audit_docs_match_the_audit_scanner_pin`.
5. Reviewer family: `confidence-calibrator`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`. Extra check: `src/superclaude/cli/reflect/runner.py` counts the `ANTHROPIC_DEFAULT_*` aliases to pick the Tier-2 topology (`count_model_aliases`, line 291 per research); confirm that an id in frontmatter does not change that count (UNVERIFIED; add `test_reflect_topology_unchanged_by_agent_frontmatter_ids`).
6. `workflow-reviser` plus its plugins mirror, then `sc-bare-review`. Accept: `make verify-sync` clean.
7. The two opus agents, only after decision D2.
8. The 33 no-model agents: no change (scope discipline; they inherit). The 3 pins: stay, or join the maintained list (D5).

### 6.4 What the owner must decide first (before step 2)
- D1. Confirm that the 2026-11-05 decision (issue 384: primitives use aliases) is partly reversed. Without this the policy change (FR-010) has no mandate.
- D2. What `auggie-reviewer` and `eval-suite-author` become. Options: keep `opus` as owner-approved exceptions; move to a Sonnet-class id; move to a named id chosen by the evals. QA recommendation: do not choose Opus; an Opus cell may exist only as a named eval cell (FR-016); if the owner keeps Opus, record it in `OWNER_APPROVED_OPUS`.
- D3. Whether general shipped agents may require a gateway at all (6.2). Recommendation: only agents used inside gateway-dependent pipelines migrate; the rest stay on aliases.
- D4. Whether a named id's failover (served by another model of its tier) is acceptable for production agents, since it is not a pin and no off switch exists.
- D5. Fate of the three issue-worker pins (keep exact-match map, or fold into the maintained list).
- D6. Not in scope but found: `reflect/commands.py:37 _DEFAULT_MODEL = "opus"` and the test that asserts it is an alias. Owner to say whether it stays.

## 7. Parent/sub-issue split
- Issue 915 (parent): the mechanism decision and evidence (section 5), the policy-test change and migration steps 1 to 4 (section 2), the fallback-rule table, the preflight and `E-TIER-UNAVAILABLE` rule (section 3), the run record and served-versus-requested join (section 1), the eval plan with its arithmetic (section 4). Done when the 2.5 test list is green and the route tests are recorded.
- Issue 916 (sub-issue): the migration of agent files, the skill and the plugins mirror (6.1 and 6.3 steps 3 to 8), the docs page update, and the owner decisions D1 to D5. Done when the migrated files each cite an eval row and `make verify-sync` and the policy suite are green.
- Boundary: 916 may not start step 3 until 915 step 3 (widened rule) has merged. 916 does not touch the proxy, the engine or the policy helper; 915 does not touch agent files except the canary.

## 8. New test inventory (names, file, check)
Shim-level tests go in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/unit/test_ccsession_tiers.py` and reuse its `shim` fixture and `StandInGateway` (lines 745 and 946 onward). Existing neighbours that must stay green: `test_named_model_uses_its_best_position_tier` (1363), `test_named_model_rejecting_effort_moves_on_without_parking` (1249), `test_effort_rejection_moves_on_without_parking` (1197), `test_model_with_1m_suffix_finds_its_tier_window` (1593).

### 8.1 Failover attribution
| Test | Arrange | Expected |
|---|---|---|
| `test_named_request_logs_requested_name_and_tier` | stand-in gateway answers; request `claude-gw-glm-5.3` | log has the requested-name line (FR-004) and the `served model=` line |
| `test_named_id_served_by_backup_is_flagged_substituted` | first model returns a switch-rule 429, backup answers | run record `INVALID_SUBSTITUTED`, served id is the backup |
| `test_run_record_has_requested_launch_route_served` | fake log, one run | all three fields present (FR-001) |
| `test_served_id_normalization_ignores_suffix_prefix_and_case` | requested `claude-gw-qwen3.8-max[1m]`, served `Qwen3.8-max` | VALID |
| `test_overlapping_windows_mark_run_ambiguous` | two runs, one shared log, interleaved lines | both `AMBIGUOUS` (FR-003) |
| `test_no_served_line_marks_run_unknown` | log slice without `served model=` (the proxy logs nothing when the first 8192 bytes have no model field, research (d)) | `UNKNOWN`, not VALID |
| `test_named_id_in_no_tier_gets_no_failover` | model absent from every tier the role may use | a gateway error passes back unchanged, no second model tried |
| `test_member_role_without_tier1_resolves_tier1_named_id_as_no_access` | role rule lists only tiers 2, 3, 4 | `NO_ACCESS` (FR-020) |
| `test_collision_suffix_id_resolves_to_its_own_model` | two upstream ids sanitize alike | `-2` id maps to the second model only |
| `test_qwen_id_is_lowercased_in_the_picker` | upstream `Qwen3.8-max` | picker id `claude-gw-qwen3.8-max` (`gateway_alias`, models.py:336) |

### 8.2 Unserved model
| Test | Expected |
|---|---|
| `test_preflight_lists_served_ids_from_the_models_endpoint` | stub `/v1/models` with 3 ids; preflight returns SERVED for those, NOT_SERVED for a fourth |
| `test_unserved_model_stops_with_e_tier_unavailable` | message names role and id; exit code non-zero (FR-021) |
| `test_unserved_model_never_falls_back_to_an_alias` | zero `/v1/messages` requests reach the stub (FR-021) |
| `test_preflight_makes_no_model_calls` | `/v1/messages` hit count 0 (NFR-004) |
| `test_midrun_unserved_marks_failed_and_stops` | gateway 404 on call 2 ends the run `FAILED_UNSERVED` (FR-023) |
| `test_run_header_lists_unreachable_models` | header has `unreachable:` lines (FR-022) |

### 8.3 Effort rejection
| Test | Expected |
|---|---|
| `test_effort_rejection_is_recorded_not_scored_as_model_failure` | the shim skips the model for that request; the run row says `EFFORT_REJECTED` and served id is the next model, so status is `INVALID_SUBSTITUTED` unless the cell was rerun with lower effort (FR-040) |
| `test_effort_rejecting_model_with_low_effort_is_served` | same stand-in model, request carries the lower effort; served is the requested model |
| `test_only_model_rejecting_effort_stops_the_run_with_a_note` | when every model of the walk rejects effort, the 400 passes back (existing neighbour 1262) and the run stops `EFFORT_REJECTED_ALL`, not out-of-usage |
| `test_effort_rejecting_models_carry_an_effort_line` | policy-level (2.5 item 4) |
Edge: the effort check is a substring match on the reply text `always engages in thinking` (proxy `_EFFORT_REJECT`, line 426); a gateway wording change silently disables it. Add `test_effort_reject_phrase_is_a_named_constant_in_one_place` so a change touches one line and one test.

## 9. Risks
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Eval row credited to the wrong model (silent failover) | Medium | High | FR-001 to FR-003; mark INVALID_SUBSTITUTED or AMBIGUOUS; never average those rows |
| Shared proxy log cannot tell sessions apart | High | Medium | Run alone on the shim; FR-004 for a requested-name line; later add a run id (issue 489 scope, owner decision) |
| Policy test widened too far, lets a wrong or dated id in | Medium | Medium | Computed maintained list; `DATED_ID`; negative fixtures (2.4) |
| Migrated agents break outside ccsession workspaces | High if all 17 move | High | 6.2, D3, FR-060; migrate only gateway pipelines |
| Maintained list and the proxy's live `ccsession-models.json` disagree | Medium | Medium | FR-012 compares both and reports the difference |
| Named id not served for this role or is renamed (collision suffix) | Medium | High | Preflight (section 3), edge tests in 8.1 |
| A route test passes with a tier id but fails with a named id | Medium | Medium | FR-052: adoption needs a named-id pass |
| Claude Code upgrade changes the Agent enum or precedence | Low | Medium | FR-050 recheck per upgrade |
| Opus enters a default by accident (existing `reflect` default) | Medium | Medium | FR-016 deny set; D6 flagged to owner |
| Effort-reject phrase changes at the gateway | Low | Medium | One constant plus a test (8.3) |
| Four-model plan creeps into the full grid | Medium | High | FR-030 refuses plans above 30 runs without an owner flag |

## 10. Consolidated UNVERIFIED list
1. A named id served live through routes (b), (c), (d), (e); only tier ids have precedent.
2. A tier id on the Agent call refused (inferred from the same enum); a newer Claude Code build widening it.
3. `CLAUDE_CODE_SUBAGENT_MODEL` precedence against frontmatter and the Agent parameter; whether it accepts a gateway id.
4. Whether `GET /v1/models` omits models the role may not use (preflight design assumes it does or that `models.py tiers` covers it).
5. Whether the proxy logs a requested name for a named id (code read only, not a live run).
6. Whether muse-ember-1.0 is in Tier 4 today (issue 523 closing PR not read) and whether today's tier lists match the issue 392 table.
7. Whether the Coder defaults file has a failover off switch (not read).
8. That `named_fallback` and `review-tiers.default.json` agree on tier contents.
9. Test file paths under `tests/evals/` and the live-gateway marker (proposals, folders not checked); suite runtime under 5 seconds.
10. The 30-calls-per-run figure (quoted from the risk evaluation, not re-measured) and dollar cost (unmeasured).
11. `sc-bare-review/SKILL.md:5` and `plugins/.../workflow-reviser.md:6` line numbers (from the research file, not re-read).
