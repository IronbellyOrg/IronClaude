---
topic: "Let agent calls and agent files accept ccsession model ids as well as Claude Code aliases, then refactor all agents (issue 915 parent, issue 916 sub-issue)"
domain: code
strategy: systematic
depth: deep
status: success
convergence_score: 0.886
adversarial_status: pass
base_variant: "haiku:refactorer (selected by tiebreaker; combined scores V1 0.894, V2 0.888, V3 0.879)"
models: "sonnet, haiku (aliases)"
source_adversarial_output: "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/merged-output.md"
created: 2026-11-27
---

<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 2 (haiku:refactorer) -->
<!-- Merge date: 2026-11-27 -->
<!-- Source: Base (original, modified): title and header lines; the Lens line and the Status line were replaced per Change 1 (Base-selection correction 9) -->
# SPEC: model ids in agent calls and agent files, with the smallest safe change

Status: proposed requirements, not approval to implement. Nothing in this document has been run, approved or merged.
Date: 2026-11-27.
Parent: issue 915, model selection support. Child: issue 916, agent-file migration.
Output scope: this file only. No source changes, launches, GitHub writes or staging.

<!-- Source: Base (original, modified): new top summary block, required by the merge brief; wording drawn from the plan decisions (Changes 2 to 21) -->
## Summary

Answers to the six questions, one or two lines each. The details follow in the numbered sections.

1. Failover (section 1): failover is finished in the proxy and cannot be turned off. A named model id is not a pin, so a sibling model can answer it. Every scored call therefore needs requested versus served evidence, and nothing was found in progress.
2. Alias-policy test impact (section 2): two of the four checks need a narrow widening, only after the owner approves decision D1 in chat. The id list is computed from the existing `review-tiers.default.json`, with no new file. The migration is six small steps: steps 1 to 4 belong to issue 915, steps 5 and 6 to issue 916.
3. Access (section 3): being on the model list is not the same as being served. One function, `preflight_models`, plus one smoke call per model decides it. A model that is not served, is substituted or is unknown stops the run with `E-TIER-UNAVAILABLE`, and no alias is used as a rescue.
4. Evaluation size (section 4): STAGE ONE is four models (Wonder, Sol, Ember, native Sonnet 5.5), four configurations, three repeats: 12 attempts, 60 card evaluations, 364 calls on an unmeasured 30-calls-per-run figure. No Opus. Stage one does not reach the 13 models in Tiers 1 to 4.
5. Mechanism (section 5): use route (d), one `claude -p --model <id>` child per role through the existing `ClaudeProcess`. Agent-call probe result: a named id on the native Agent call was refused by the tool's own input check before any subagent started (allowed values `sonnet`, `opus`, `haiku`, `fable`), so route (a) is closed on the tested build.
6. Agent refactor, issue 916 (section 6): 49 agents (the agents folder holds 50 `.md` files including `README.md`): 12 `sonnet`, 2 `opus`, 3 tier pins and 32 with no model line (33 files if the README is counted, which is how the issue counts). Counted directly with `ls` and `grep` on 2026-11-27; the research file's "51 files" was wrong (FR-061). 16 edit points (14 alias agents, 1 skill, 1 plugin mirror) go first. Every agent ends with an explicit outcome. The batches wait for owner decisions D4 and D5.

Also in this document: the issue 915 and issue 916 split (section "Parent/sub-issue split"), the UNVERIFIED list (section "UNVERIFIED list") and the Owner decisions list D1 to D13 (the last section).

Contents: Summary; 0 Conventions and glossary; Decision and evidence boundary; 1 Failover and requested versus served; 2 Alias-policy test impact and safe migration; 3 Access and models that are not served; 4 Evaluation size and selected models; 5 Mechanism selection and minimal route tests; 6 Agent refactor; Parent/sub-issue split; Non-functional requirements and acceptance; Test inventory; Risks; Not built yet; Evidence locations and remaining unknowns; UNVERIFIED list; Owner decisions list.

<!-- Source: Variant 3, Section 0 (conventions, glossary, assumptions A1 to A4) and Variant 1, Section 0 (evidence marks) per Change 1 -->
## 0. Conventions and glossary

- FR-nnn is a functional requirement. NFR-nnn is a non-functional requirement. D-nn is an owner decision (see the Owner decisions list). Every FR states one rule and ends with an `Accept:` line. Test names in `Accept:` lines are proposals, not existing coverage.
- Ids of the form INV-nnn, S-nnn, C-nnn, X-nnn and A-nnn point to rows in the debate files listed under "Evidence locations and remaining unknowns" (INV-nnn rows are in `invariant-probe.md`; the others are in `debate-transcript.md`). They are cited only as sources.
- Alias: one of `sonnet`, `opus`, `haiku`, `fable`.
- Tier id: `claude-gw-tier1a`, `claude-gw-tier1b`, `claude-gw-tier2`, `claude-gw-tier2b`.
- Named id: `claude-gw-<model>`, for example `claude-gw-glm-5.3`, built by the gateway shim.
- Native id: a real Claude id kept as it is, for example `claude-sonnet-5-5`.
- Picker id: the spelling the running proxy shows in its model list.
- Park: a model skipped for 5 minutes (doubling up to 60 minutes) after repeated server errors, or for the `Retry-After` time or 3,600 seconds after an out-of-usage reply.
- Served: the model the backend says answered. It is read only from the proxy log line `RESPONSE backend served model=`.
- Marks: PROVEN means observed or read this session, with a path. CITED means taken from an enrichment file, with the source named. UNVERIFIED means not tested or not read. Every UNVERIFIED points to a test in the Test inventory, to an owner decision, or to an item in the UNVERIFIED list.
- Assumptions. A1: access to all tier models is granted to the person running the evaluation. A2: no source edit happens in this work; this document only specifies. A3: the live gateway list and `ccsession-models.json` may differ from the examples here at run time (UNVERIFIED for today's lists). A4: "30 calls per five-card run" is quoted from the risk study, not measured.

<!-- Source: Base (original, modified): Boundary section; FR-001 to FR-003 given Accept lines; stage-one, entry-point, starting-issues and dependency paragraphs added per Change 2 (Variant 1 Section 1 principle P2 and Section 9; invariant resolution INV-026) -->
## Decision and evidence boundary

Choose one existing ClaudeProcess child process per role for the first evaluation.
It already passes an arbitrary model string to the Claude CLI through --model.
Do not build another launcher, another model registry or a replacement Agent tool.
The native Agent-call model field cannot accept named ids on the tested build (probe result in section 5).
This proposal meets the selection goal through supported dispatch surfaces, not by changing that field.
Literal acceptance of ids by the native tool remains outside this repository's control.

This first evaluation is STAGE ONE: four models. It does not reach the 13 models in Tiers 1 to 4. The expansion rule is in section 4 (FR-043).

One entry point for every user. One function, `preflight_models`, with one definition in the dispatch layer, is called by the review engine dispatch and by the eval runner (FR-030). A human reaches it by running the existing reflect or eval command, which calls it and prints the fixed `E-TIER-UNAVAILABLE` message. A skill reaches it the same way, through that command. No new command-line verbs are added until a second non-Python caller exists.

Starting issues, each with one clause (detail in the table in section 1). IronClaude 384: the alias-only decision that this work partly reverses (D1). IronClaude 488: tier layout and the rule that a first 429 goes back to Claude Code. IronClaude 489: the requested-versus-served join is future work there. IronClaude 516: `issue-worker-t3` carries `effort: low`. IronClaude 523: Ember rollout, UNVERIFIED. IronClaude 546 and 551: the model-policy hook, dropped. Coder 445: the starting tier. Coder 477: workspace routing, not model serving. Coder 494: Tier 2b and member access.

Dependency: issue 916 starts after the issue 915 steps up to owner approval of the policy change are done. Issue 915 can finish without issue 916.

FR-001: Accept a maintained named id or tier id in the engine's role selection input.
Keep native Agent-call aliases as a separate input type with their present constraints.
Accept: a unit test of the role selection input passes for a named id on the maintained list and for a tier id, and still passes `sonnet` unchanged as an alias (test name `test_role_selection_accepts_maintained_ids_and_aliases`, a proposal).

FR-002: Resolve a role once before launch and retain its requested id unchanged in the run record.
Translate picker ids to backend ids using existing ccsession alias rules, not string guesses.
Accept: a unit test shows the run record holds the requested id exactly as sent and that the backend id mapping comes from the ccsession alias rules (test name `test_requested_id_kept_unchanged`, a proposal).

FR-003: Preserve ordinary alias-based callers until the owner approves the production policy change.
No evaluator result alone authorizes migration of installed agents.
Accept: before D1 is answered in chat, `uv run pytest tests/skills/test_model_alias_policy.py -q` passes with no edit to any file under `src/superclaude/agents/`, `commands/` or `skills/`.

<!-- Source: Base (original): assumptions block -->
Assumptions: owner access is granted; availability still needs a real check.
The supplied research is evidence about the checkout and observations on 2026-11-27.
It is not proof that every live gateway model or route works today.
UNVERIFIED means no qualifying live proof was supplied or obtained for this proposal.
Conflicting older statements are superseded by the later Agent-call probe.
The launch brief's source-edit prohibition applies to this research, not the proposed future work.
No dates or model versions are inferred from training knowledge.

<!-- Source: Base (original, modified): S1 table kept with all 10 rows; Evidence column added (Variant 1 Section 2.1 style) and six rows added per Change 3 (enrichment failover-research.md) -->
## 1. Failover and requested versus served

| Work | State supported by the supplied evidence | Effect | Evidence |
|---|---|---|---|
| Named and tier fallback, issue 392 and merged change 481 | FINISHED | A named model goes first, then its best accessible tier | CITED: issue 392 closed 2026-11-10, change 481 merged 2026-11-10 |
| Immediate out-of-usage switching | FINISHED | Matches switch rules and parks the failed model | CITED: same issue and change |
| Other server-error handling | FINISHED | Third consecutive failure switches after parking | CITED: same issue and change |
| Image rejection, issue 737 and merged change 738 | FINISHED | Skips that model for this request without parking | CITED: failover-research.md |
| Thinking-effort rejection, issue 517 and merged change 865 | FINISHED | Same request-local skip, no park | CITED: failover-research.md |
| Tier 2b and member access, Coder issue 494 | FINISHED per research | Changes which fallback lists can apply | CITED: Coder 494 closed 2026-11-12 |
| Served-model log | FINISHED | Reports backend model when the response contains it | CITED: proxy `audit()` per failover-research.md |
| Run-to-request-to-served join, issue 489 follow-up | NOT STARTED per research | Existing shared log cannot safely label concurrent runs | CITED: issue 489 is open |
| Model-policy hook, issues 546 and 551 | NOT STARTED, dropped | No enforcement or failover effect today | CITED: both closed not planned |
| Dispatch support and agent migration, issues 915 and 916 | Proposal stage | No completed implementation established | CITED: both open |
| IronClaude 384 (alias mapping inside a ccsession workspace) | FINISHED | `opus` is tier1a, `sonnet` is tier1b, `haiku` is tier2 inside a ccsession workspace. This is the alias-only decision that this work partly reverses; the owner must confirm (D1) | CITED: closed 2026-11-05 |
| IronClaude 488 (tier layout 2b, 3, 4) | FINISHED | Owner rule: a first 429 goes back to Claude Code and is not an immediate retry on the next model | CITED: closed 2026-11-17 |
| IronClaude 516 (`issue-worker-t3` gets `effort: low`) | FINISHED, merged pull request | A workaround, superseded in effect by change 865 | CITED: merged 2026-11-12 |
| IronClaude 523 (Muse Ember in Tier 4) | Closed per research; rollout UNVERIFIED | If shipped it adds a model to Tier 4 fallback lists (D2) | CITED: closed 2026-11-24, closing change not read |
| Fallback table in the body of issue 392 | UNVERIFIED for today's lists | The code reads `ccsession-models.json` at run time, so the table is an example only | CITED: failover-research.md |
| Anything in progress | NONE FOUND | No relevant implementation is verified as IN PROGRESS | CITED: research summary |

No relevant implementation is verified as IN PROGRESS by these sources.
Open issues mean outstanding work, not evidence that implementation has begun.
Coder issue 445 concerns the starting tier; its fix details remain UNVERIFIED.
Coder issue 477 concerns workspace routing, not model serving.
Muse Ember's live rollout from issue 523 remains UNVERIFIED despite reported closure.
Older member-access text omits Tier 2b; use current resolved access data, not that text.

<!-- Source: Base (original, modified): FR-004 amended with the window caveat (invariant probe INV-006, Change 4); Accept lines added -->
FR-004: Record the named fallback rule at resolution time using current accessible tiers.
The best tier is the model's lowest list position, with ties going to the higher tier.
Snapshot the requested model first and that tier's remaining ordered candidates and windows.
Record explicit no-fallback forwarding for an id outside all accessible tiers.
Tier order alone overstates the siblings: the proxy also skips a backup whose window is smaller than the requested model's window and any parked model. Substitution detection does not depend on this list (served differs from requested).
Accept: a unit test over a fixture tier file shows the recorded snapshot lists the requested model first, then the tier's ordered candidates with windows, and shows "no fallback" for an id outside all accessible tiers (test name `test_named_fallback_snapshot`, a proposal).

<!-- Source: Variant 1, Section 2.2 (worked Sonnet 5.5 fallback), added per Change 4 -->
FR-005: The worked case is native `claude-sonnet-5-5`. It is first in tier1b (tier file data, which may differ from `ccsession-models.json`), so the expected fallbacks are `gpt-6.1-sol` then `muse-wonder-full-1.0`, not Opus. Confirm with a live check; until then this is UNVERIFIED.
Accept: a unit test computes the tier1b list from `src/superclaude/cli/review/data/review-tiers.default.json` and asserts that no Opus id is in it (test name `test_tier1b_list_has_no_opus`, a proposal).

<!-- Source: Base (original): FR-005 and FR-006, renumbered FR-006 and FR-007; Accept lines added -->
FR-006: Preserve existing proxy switching, window checks and cooldown rules unchanged.
Repeated server failures park for 5 minutes, doubling to at most 60 minutes.
Out-of-usage parking uses Retry-After or the default hour; transport failures need not switch.
A request may skip its named model immediately if that model is already parked.
Accept: this work's pull request diff touches no file under `src/superclaude/skills/ccsession-tag/`.

FR-007: Never describe a named id as a strict pin or a tier id as a single model.
No per-call failover-off setting was found in tier mode.
CCSESSION_TIERS=0 changes the entire mode and is not this evaluation's workaround.
Accept: `grep -rn "CCSESSION_TIERS" src/superclaude/cli` shows no line added by this work, and no spec or doc sentence calls a named id a pin.

<!-- Source: Base (original, modified): FR-007 to FR-009 replaced by six FRs (FR-008 to FR-013) per Change 5; merges Base unknown-is-never-filled rule, Variant 3 FR-031 row fields and FR-002 normalization, Variant 1 FR-002 run id and route and FR-006, and invariant probe INV-001, 002, 003, 005, 008, 012, 015, 016 -->
Existing evidence is incomplete: the backend-reported model comes from an early response slice.
The proxy's successful-forwarding line (`TIER ... answered`) records its choice, not independent backend confirmation.
Neither is currently joined to a run id; a timestamp-only join is insufficient, because the log time is to the second.

FR-008 (run record): retain these fields. Run id; role; configuration; attempt; repeat; requested id as sent; `route` (closed set: `process`, `agentfile`, `env`, `alias`); launch value; effective effort; backend id mapping; every observed served id with its line count; status; exit result; start and end time; data digest of the model data and the tier file; the `model_data` version read from the proxy health reply at the start and at the end of the cell (a change marks the cell UNKNOWN); fallback snapshot; `claude --version`. Record unavailable or unknown evidence as UNKNOWN, never filled with the request value.
Accept: `test_run_record_has_all_fields` builds a record from a canned log and finds every field above present, with UNKNOWN (not the requested id) where the log has no served line (a proposal).

FR-009 (what counts as evidence): only the `RESPONSE backend served model=` line is backend evidence. The `TIER ... answered` line is recorded but never counts. Compare names after normalization: lowercase, strip `[1m]`, strip `claude-gw-`. A requested name with no known served spelling is UNKNOWN, not VALID. The first smoke output for each id defines the accepted served spelling and is stored in the run record. A native id such as `claude-sonnet-5-5` has no alias, so what the backend reports for it is UNVERIFIED until that smoke call. A row also needs exit success and non-empty output together with the served line.
Accept: `test_served_id_normalization` passes for requested `claude-gw-qwen3.8-max[1m]` against served `Qwen3.8-max`, and `test_row_needs_exit_success_and_output` fails a row whose served line is present but whose exit result is non-zero (proposals).

FR-010 (statuses, one crosswalk): discovery results are LISTED and UNLISTED (informational only). Service results are SERVED, SUBSTITUTED, UNSERVED and UNKNOWN. Row reasons are EFFORT_REJECTED and NO_ACCESS. There is no AMBIGUOUS status, because a shared log is not used for scoring. A SUBSTITUTED or UNKNOWN call makes that role result invalid and unscored.
Accept: a grep of the run-record code for status names finds only the names in this requirement (`test_status_set_is_closed`, a proposal).

FR-011 (join): use one dedicated proxy and one dedicated log for the pilot (`GW_PROXY_PORT`, `GW_PROXY_LOGFILE`; the proxy lines for these were re-read by the advocates, not by the merge). Its upstream is `CCSESSION_GATEWAY_URL`, never an inherited session shim URL (no shim chains). The pilot runner starts the proxy and drains or redirects its stderr. Calls are serialized. For each call the runner: (1) polls the proxy health reply (`/__ccsession_shim`) until `active` is 0, before it reads the log size (per the invariant probe, proxy lines 620 to 629 and 651; line numbers not re-read by the merge); (2) reads the log size before and after, a missing file counting as size 0; (3) reads the byte range; (4) treats a size drop or a changed `.1` file as rotation (the log rotates at 5 MiB with one old copy, per advocate 3's re-read) and marks the cell UNKNOWN; (5) cross-checks the number of `served model=` lines against the count defined by the first smoke call; (6) marks the call UNKNOWN on any failure. A call whose byte range holds no `served model=` line after the settle is UNKNOWN, never SUBSTITUTED. Never join on clock strings.
Accept: `test_settle_on_active_zero_before_size_read`, `test_missing_log_reads_size_zero`, `test_rotation_marks_unknown`, `test_line_count_cross_check` and `test_no_served_line_is_unknown_not_substituted` pass over canned log text (proposals). How many `served model=` lines one scored call writes is read from the first smoke call; if the count cannot be defined, the cell is UNKNOWN.

FR-012 (isolation test and fallback): before scoring, one isolation test shows that the dedicated proxy and its log own every line. If that cannot be shown, stop scoring and open a correlation issue (a request-id line in the existing proxy); do not add a separate logging service and do not claim that the shared log is sufficient. Isolation of port, process and log ownership is UNVERIFIED until demonstrated. A child-only `GW_PROXY_LOGFILE` override does not reconfigure an already-running shared proxy. Two positions stay on record because the debate did not settle them. Advocates 1 and 3 accept a byte-range join under the conditions in FR-011. Advocate 2 rejects it unless exclusive ownership, completed writes and durable, rotation-aware capture are shown. The rule here is the one all three can accept: meet the conditions or stop.
Accept: the pilot report contains an isolation-test result line; with that line missing or failed, the plan refuses to score (`test_scoring_blocked_without_isolation_result`, a proposal).

FR-013 (state carried between cells): record any `count=N` and any park line seen in a cell. The next cell starts only when the log shows no park for the requested model; replacements are capped at two and owner-approved. The health reply does not expose the failure counts. Do not adopt a very large `CCSESSION_FAILS_BEFORE_SWITCH`, because that removes the server-error switching that is under test. Left to the implementer: a fresh proxy per cell or per pilot (a restart forgets a park that is still true upstream). The child's `env_vars` set the three `ANTHROPIC_DEFAULT_*` values so a side request cannot reach another model; whether the child sends side requests is UNVERIFIED.
Accept: `test_next_cell_waits_for_no_park` passes over a canned log with a park line (a proposal).

<!-- Source: Base (original, modified): S2 heading numbered; four-check table kept; sub-blocks 2.1 and 2.2 inserted per Change 6 (Variant 3 Sections 2.1 and 2.4); later sub-blocks 2.3 to 2.5 follow Changes 7 to 9 -->
## 2. Alias-policy test impact and safe migration

The four checks do not all inspect the same surface.
| Existing check | Current effect | Required change |
|---|---|---|
| Frontmatter alias check | A new non-pin named or tier id fails; a changed pin fails exact equality | Accept maintained ids only on approved model-bearing surfaces; preserve three worker bindings |
| Tier-text allow-list check | A new tier string outside approved paths fails; named gateway ids do not trigger it | Admit only migrated files and necessary dispatch metadata, with reasons |
| Python full-id constant check | Native versioned ids fail in non-docstring constants, except existing exclusions; frontmatter is not inspected | Keep ids in maintained data; narrowly allow catalog-validated undated ids if code truly needs them |
| Markdown --model full-id check | Native versioned ids after --model or --models fail; frontmatter is not inspected | Allow catalog-validated undated native ids in approved dispatch examples; still reject dated ids |

A non-pin model: claude-gw-glm-5.3 fails only the first of these checks today.
A non-pin model: claude-gw-tier2 fails the first and second checks today.
A frontmatter model: claude-sonnet-5-5 fails the first, not the last two.
The current full-id regular expression matches undated native version ids too.
Changing its wording to 'dated' alone would not change its behavior.

<!-- Source: Variant 3, Section 2.1 ("Other tests that break or need a decision when 916 lands"), reshaped as a table of all eleven tests per Change 6 -->
### 2.1 All eleven tests in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py`

| Test | Reads | Today | What changes |
|---|---|---|---|
| `test_frontmatter_model_is_an_alias_when_present` | frontmatter of agents, skills, commands | A non-alias, non-pin model fails | Widened to alias, `inherit`, exact pin or maintained id (FR-018), only after D1 |
| `test_tier_ids_appear_only_in_allowed_paths` | text under agents, commands, skills, cli, hooks, core | A tier string outside the allow-list fails | Add the model-line-only rule for `src/superclaude/agents/` (FR-019), only after D1 |
| `test_python_selection_constants_are_not_full_model_ids` | Python string constants | Native versioned ids fail | Unchanged (check 3) |
| `test_markdown_does_not_pass_full_model_ids_to_model_flags` | Markdown lines with `--model` | Native versioned ids after the flag fail | Changed explicitly only where an approved undated native-id example is needed (FR-020, D8) |
| `test_cleanup_audit_docs_match_the_audit_scanner_pin` | `audit-scanner` frontmatter | Asserts it equals `sonnet` | Fails the day audit-scanner moves; change it in the same batch (FR-025) |
| `test_reflect_default_model_is_an_alias` | `_DEFAULT_MODEL` in `src/superclaude/cli/reflect/commands.py` | Asserts `_DEFAULT_MODEL in ALIASES`; the value is `"opus"` | Outside issues 915 and 916; owner flag D11 |
| `test_issue_worker_allow_list_entries_exist` | the pin map and allow-list | Valid | Stays (the three pins stay on the exact-match map unless D10 folds them) |
| `test_mapping_document_states_the_exports_and_tiers_exist` | `docs/reference/model-aliases.md` | Valid | Unaffected unless the docs page is rewritten; then its three export lines must stay |
| `test_d12_manual_test_does_not_pin_the_old_reflect_model` | a manual test file | Valid | Unaffected |
| `test_issue_chains_use_the_default_brainstorm_models` | issue chain defaults | Valid | Unaffected |
| `test_retry_ladder_uses_the_variable_names_the_workspace_exports` | retry variable names | Valid | Unaffected |

<!-- Source: Variant 3, Section 2.4 (edge-case table, eight rows) plus three preflight rows from invariant probe INV-019, per Change 6 -->
### 2.2 Id edge cases (each one parametrized case; test names are proposals)

| Case | Input | Expected |
|---|---|---|
| Collision suffix | `claude-gw-glm-5.3-2` | On the list only if `assign_aliases` would produce it from the tier file; otherwise fails and names the id |
| `[1m]` suffix | `claude-gw-tier1b[1m]` | Fails; the launcher form is not a frontmatter form |
| Lowercasing | tier file `Qwen3.8-max` | The maintained id is `claude-gw-qwen3.8-max`; `claude-gw-Qwen3.8-max` fails |
| Model outside every tier | `claude-gw-grok-4.7` after removal from all tiers | The list rule fails, and the model reports "no failover rule" |
| Native id | `claude-sonnet-5-5` | Passes the list rule; still caught by the Python full-id check if put in a Python constant |
| Opus id | `claude-opus-5-5` in a shipped agent | Fails by the resolved-tier rule (FR-021) |
| Empty or quoted value | `model: ""` and `model: "claude-gw-glm-5.3"` | The empty value fails; the quoted value passes |
| `inherit` | `model: inherit` | Passes |
| Preflight: empty id list | `[]` | Fails; an empty list is not a vacuous success (FR-032) |
| Preflight: single id | one id | The report says a judge swap equals its baseline (FR-032) |
| Preflight: log file not yet existing | no proxy log file | Size reads as 0 (FR-011, FR-032) |

<!-- Source: Base (original, modified): FR-010 and FR-011 replaced by FR-014 to FR-017 per Change 7; Variant 3 FR-010 (computed list), invariant resolution INV-014, round 2 advocate 3 section 3 (X-002) and advocate 2 evidence 2 (ordered assignment) -->
### 2.3 Id authority: no third list

FR-014: There is no new catalog file, role map file or hand-kept id list. The maintained list is computed from the model names in `src/superclaude/cli/review/data/review-tiers.default.json`, turned into picker ids with the ordered `assign_aliases` rule (tier models first, collision suffixes `-2`, `-3`, native ids kept as they are), not with `gateway_alias` alone. Advocates 2 and 3 verified that `gateway_alias` is only the sanitizer; re-verify `models.py` before citing. Catalog presence is a static check, not proof of service availability. A named id must also have the recorded fallback rule of FR-004.
Accept: `grep -rn "model-catalog\|model-roles" src/superclaude` finds no new file, and a unit test computes the list from the tier file and finds the pilot ids on it (`test_maintained_list_is_computed_from_the_tier_file`, a proposal).

FR-015: The static drift test compares only the models that the selected roles use, not whole files, and reads the bundled file (`BUNDLED`), not `load()` (which returns the newer of the user cache and the bundled file, so it depends on the machine). At run time the check is the live picker list from the running proxy plus the smoke call (FR-028, FR-029); the list is not recomputed at run time. A mismatch between the repository's two files (tier file and `ccsession-models.json`) fails validation with both versions recorded. Two positions stay on record, because the debate left the runtime mapping unresolved. Advocates 1 and 3 favor statically computed names plus the live listing at run time. Advocate 2 wants ordered assignment validated against effective data, with a record of the snapshots (the data digest in FR-008).
Accept: `test_drift_compares_selected_roles_from_bundled_file` fails when a fixture's two files disagree on a used model and records both versions (a proposal).

FR-016: State plainly that tier membership by model name is not in `ccsession-models.json` (it holds slot names such as `T2Model01`). `muse-ember-1.0` is in the bundled data only as review seat tier5c. The runtime source of truth is the workspace env file, which CI does not have. Whether Ember has a real proxy tier is an owner and Coder question (D2) and stays UNVERIFIED.
Accept: the section 4 text and the pilot report both carry this statement; the first smoke call for Ember settles the live case.

FR-017: The code that locates `models.py` at run time is a first task. It sits in a skill folder and no file under `src/superclaude/cli` imports it. A path-based locator has precedent in `src/superclaude/cli/doctor.py` and `src/superclaude/cli/install_ccsession.py` (advocate 3 re-read; re-verify the lines). That the locator loads cleanly is UNVERIFIED. If it fails, the drift test reads the bundled files by relative path and says so.
Accept: a unit test loads `models.py` through the locator and calls `assign_aliases` on a fixture list (`test_models_locator_loads`, a proposal); the first implementation task closes only when it passes.

<!-- Source: Base (original, modified): FR-012 to FR-016 replaced and split into FR-018 to FR-025 per Change 8; Variant 3 FR-011, FR-013, FR-014, FR-016 and Section 2.2; Variant 1 N5 and N8 (Section 3.3) -->
### 2.4 Id rules, tier text, native ids and never-Opus

FR-018: Frontmatter `model:` is allowed when it is an alias, `inherit`, an exact issue-worker pin, or an id on the maintained list (FR-014). A `[1m]` suffix, an empty value and a dated id fail. Nothing here takes effect before D1.
Accept: `test_frontmatter_model_is_allowed_when_present` passes for each allowed form and fails for `claude-gw-tier1b[1m]`, an empty value and a dated id (a proposal).

FR-019: Tier-text rule. A file under `src/superclaude/agents/` may contain `claude-gw-tier` only on its `model:` line, and the id must be on the list. A mention in the body still fails. The three pin files stay on the exact-match map (keep them exact and documented during migration). Never allow the whole agents or skills tree merely for convenience. Remove a migrated path exception when its last tier reference is removed.
Accept: `test_tier_text_in_agents_only_on_the_model_line` passes with the id on the `model:` line and fails when the same id is in the agent body (negative fixture in a temporary directory; a proposal).

FR-020: Dated ids. `DATED_ID` is `claude-(opus|sonnet|haiku|fable)-[0-9-]*\d{8}` (an eight-digit date). The existing `FULL_ID` stays on Python constants (check 3 unchanged). The Markdown `--model` check (check 4) is changed explicitly, and only where an approved undated native-id example is needed (D8). The current `FULL_ID` also matches `claude-sonnet-5-5`, so rewording it to "dated" alone changes nothing.
Accept: `test_no_dated_anthropic_id_in_frontmatter` fails on `claude-sonnet-4-5-20250929` and passes on `claude-sonnet-5-5` (a proposal).

FR-021: Never-Opus is computed, not matched by string. The check resolves the alias or tier of each frontmatter id and its start and fallback candidates, including `claude-gw-tier1a` (first model Opus 5.5) and the `opus` alias. The legacy set that holds `auggie-reviewer` and `eval-suite-author` is labelled "legacy regression baseline, not approval to launch". There is no `eval_only` flag. An Opus cell exists only as an explicit owner-named cell (section 4, FR-043).
Accept: `test_no_opus_in_resolved_candidates` fails for a fixture agent whose id resolves to a tier with Opus as a candidate, and passes for the labelled legacy set (a proposal).

FR-022: Native Agent-call values stay limited to the tool schema. Frontmatter acceptance is never reused as validation for Agent-call arguments. The tool allows `fable` today while the policy set omits it, so any inclusion needs an explicit test.
Accept: a unit test shows an Agent-call argument check rejects a named id that frontmatter validation accepts (`test_agent_call_values_use_the_tool_schema`, a proposal).

FR-023: Mutation test. Temporary fixtures with a dated id, an unlisted named id and an Opus default must each fail the matching check.
Accept: `test_policy_mutations_fail` runs the three fixtures and sees three distinct failures (a proposal).

FR-024: Fixtures. Add negative fixtures for unknown ids, dated ids, missing fallback records, unauthorized tier strings, mismatched pins and unsupported native Agent-call inputs. Keep compatibility fixtures for existing aliases, absent model fields and the current worker pins.
Accept: the negative fixtures fail and the compatibility fixtures pass in one run of `uv run pytest tests/skills/test_model_alias_policy.py -q`.

FR-025: The audit-scanner assertion moves with its migration and the matching audit docs. Keep reflect's alias-default assertion and the launcher-export checks until their own approved change; the existing reflect default is `opus` and is not inherited into this pilot (D11). Other checks about retry variables, issue-chain defaults and obsolete ids remain active.
Accept: the batch that migrates `audit-scanner` also edits `test_cleanup_audit_docs_match_the_audit_scanner_pin`, and the policy suite is green after that batch.

<!-- Source: Base (original, modified): "Safe migration order" six steps kept in base order; labelled by issue; additive-first wording from Variant 1 Section 3.4 and the after-every-step command from Variant 3 Section 2.6, per Change 9 -->
### 2.5 Safe migration order

Safe migration order, each step independently shippable and revertable. Steps 1 to 4 belong to issue 915. Steps 5 and 6 belong to issue 916. Steps 1 to 3 edit no file under `src/superclaude/agents/`, `commands/` or `skills/` (checked by the pull request diff).
1. (Issue 915) Add maintained-list validation and dispatch tests using existing behavior; change no production selections. This step is additive tests that change no verdict: the loader, the log parser, the unused `preflight_models` and the mutation test (FR-023).
   Revert by removing additive tests and validation not yet used by a consumer.
2. (Issue 915) Add evidence capture and unavailable-result handling to the existing engine launch boundary.
   Keep named-id evaluation disabled by default; revert this isolated dispatch change.
3. (Issue 915) Prove the existing process route using temporary run configuration and public fixtures.
   Revert by deleting that run configuration, with no installed agent changes.
4. (Issue 915) Begin with owner approval in chat for D1; an evaluator or a debate cannot supply that approval. Only then add narrow policy-test acceptance (check 1 and the tier-text rule) and negative fixtures.
   Keep all old aliases valid; revert the acceptance change while production files are unchanged.
5. (Issue 916) The canary: migrate one agent and its callers, tests and docs together, then release that coherent batch.
   Revert the batch to its prior alias or inherited behavior without changing the dispatcher.
6. (Issue 916) Repeat small batches, migrate the skill, sync development copies and verify packaging parity.
   Revert any batch separately; retire obsolete exceptions only after its consumers migrate.
Do not remove compatibility support until rollback no longer needs it.

FR-026: Ship the migration in the order above, each step as one pull request with one stated revert command (NFR-009).
Accept: after every step, `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py tests/unit/test_ccsession_tiers.py -q` shows zero failures (PROVEN: the three test files exist on 2026-11-27, checked by the merge executor), and the pull request body names the revert command.

## 3. Access and models that are not served

<!-- Source: Base (original, modified): S3 FR-017 to FR-020 replaced by FR-027 to FR-034 per Change 10; FR-018's unconditional stop on listing absence replaced (debate C-021, X-004); Variant 3 FR-021 (fixed message), FR-024 (one function), Variant 1 FR-012 and FR-013; invariant probe INV-005, INV-019 -->
FR-027: Put selection checks in the shared engine dispatch boundary before ClaudeProcess starts. This is not a frontmatter parser inside ClaudeProcess and not a new global policy hook. Static policy tests validate files and stay offline; the runtime boundary validates this runner's resolved selection. Treat the owner's entitlement as granted, without silently changing the runner's identity or access.
Accept: the policy test file imports nothing that opens a socket, and `grep -rn "frontmatter" src/superclaude/cli/pipeline/process.py` finds no parser added by this work.

FR-028: Listing is discovery only. A model found on the live picker list is LISTED; it is never SERVED. A model absent from the list is UNLISTED and is not unavailable, because hidden models still route (the proxy builds an alias for them in `transform_models`, per advocate 2's re-read; re-verify). SERVED needs a smoke call whose `served model=` line matches, plus the same evidence on every scored call; a smoke call proves only the first call.
Accept: `test_listed_is_not_served` shows that a model on a stub list with no matching served line is reported LISTED, not SERVED, and that a model absent from the stub list is reported UNLISTED (a proposal).

FR-029: Run one bounded text smoke call for each distinct selected id before scoring, at the real effort of the real run. A model that rejects the effort is recorded EFFORT_REJECTED and is rerun at a lower effort or dropped, never scored as a model failure. The effort-reject phrase the proxy matches is held in one named constant with one test.
Accept: `test_effort_rejection_is_recorded_not_scored_as_model_failure` and `test_effort_reject_phrase_is_a_named_constant` pass (proposals).

FR-030: `preflight_models(ids, role)` has exactly one definition, in the dispatch layer. It returns a structured result (role, id, class, reason), makes no model call, and is the only place in code that emits `E-TIER-UNAVAILABLE`. The command boundary prints the fixed message `E-TIER-UNAVAILABLE: <role> requests <id>, which this session cannot serve (<reason>).` and exits non-zero. Today `E-TIER-UNAVAILABLE` is prose only (grep found nine hits in four Markdown files and no Python), so this is new code.
Accept: `grep -rn "def preflight_models" src/superclaude` finds one definition, and a stub-gateway test shows that no request reaches the stub for `sonnet` (`test_unserved_model_never_falls_back_to_an_alias`, a proposal).

FR-031: Failure classes and one crosswalk. Discovery reasons: LISTED, UNLISTED, NO_ACCESS (a policy label, not a service fact, because a model in no allowed tier is forwarded with no failover). Service results: SERVED, SUBSTITUTED, UNSERVED, UNKNOWN (same set as FR-010). SUBSTITUTED, UNSERVED and UNKNOWN stop new scoring, keep the invalid row and retain the diagnostic. A transport timeout also stops the attempt. A gateway 4xx mid-run for an id that passed preflight marks the call FAILED_UNSERVED and stops; it is never retried under another id. A changed configuration needs a new explicitly selected run, never a hidden retry substitution. Proxy failover may still occur internally; classify it, stop new scoring work and retain the evidence. What production does on substitution is owner decision D4.
Accept: `test_midrun_unserved_marks_failed_and_stops` and `test_substituted_stops_new_scoring` pass against the stub gateway (proposals).

FR-032: Preflight edge cases. An empty id list fails (not a vacuous success). A single id is reported as equal to its baseline. The log file may not exist yet (size 0). There is a floor of three models after a miss; below three the pilot stops and asks the owner.
Accept: the three edge rows in the table of section 2.2 pass, and `test_floor_of_three_models` stops a two-model plan (proposal).

FR-033: Outside a ccsession tier workspace every `claude-gw-*` id is UNSERVED, and the reason says so in plain words ("not in a ccsession tier workspace").
Accept: a unit test with the proxy absent returns UNSERVED with that reason text (`test_gateway_ids_unserved_outside_ccsession`, a proposal).

FR-034: Never replace an unavailable id with `sonnet`, `haiku` or another launcher alias.
Accept: `test_unserved_model_stops_with_e_tier_unavailable` checks the fixed message and a non-zero exit code, and the stub gateway records no alias request (a proposal).

<!-- Source: Base (original, modified): S4 retitled STAGE ONE; FR-021 and FR-022 amended; FR-023 replaced and split (FR-037 to FR-041); plan guard, expansion rule and judge-only statement added per Change 11 (Variant 3 FR-030; invariant resolution INV-026; invariant probe INV-011, INV-028) -->
## 4. Evaluation size and selected models (STAGE ONE)

FR-035: Start with four models, not all 13 and not a full role combination matrix. This is STAGE ONE. Use `claude-gw-muse-wonder-1.0`, `claude-gw-gpt-6.1-sol`, `claude-gw-muse-ember-1.0` and native `claude-sonnet-5-5`, spelled as the runtime picker shows them. The first three come from the current provisional review panel; Sonnet is the Claude comparison. Use the runtime picker list to confirm these spellings and any collision suffix. Opus is neither a default nor an evaluation cell in this proposal. Muse Ember may have no real proxy tier; see FR-016 and decision D2 (UNVERIFIED).
Accept: the run plan header lists exactly these four ids and no Opus id (`test_plan_lists_four_models_no_opus`, a proposal).

FR-036: Freeze the existing Decide role prompts, five-card public fixture set and deterministic checks. For this pilot, select one existing role, the judge, as the only role varied across configurations. Judge-role wiring and a runnable Decide path remain UNVERIFIED. If no runnable Decide judge with frozen prompts exists, report the block and do not build Decide under issue 915. All other roles request native Sonnet 5.5, never the reflect CLI's implicit default.
Accept: the pilot report states whether a runnable Decide judge with frozen prompts was found; if not, the report is a block report and no scored attempt exists.

| Configuration | Judge request | All other roles |
|---|---|---|
| C0 | Claude Sonnet 5.5 | Claude Sonnet 5.5 |
| C1 | Muse Wonder 1.0 | Claude Sonnet 5.5 |
| C2 | GPT-6.1 Sol | Claude Sonnet 5.5 |
| C3 | Muse Ember 1.0 | Claude Sonnet 5.5 |

<!-- Source: Base (original, modified): FR-023 split into FR-037 to FR-041, arithmetic stated once per Change 11 (debate X-010, A-014; Variant 3 FR-030 plan guard) -->
The single arithmetic for stage one (other sections point here):
- 4 configurations x 3 repeats = 12 scored attempts. Each attempt is five cards, so 60 card evaluations (not 60 configurations).
- Calls: 12 x 30 = 360, conditional on the 30-calls-per-run figure from the risk study, which is unmeasured. Add 4 smoke calls (one per distinct model, at real effort) for 364.
- Ceiling with two owner-authorized replacement attempts: 14 attempts x 30 = 420, plus 4 smoke calls, 424 calls (same assumption).
- If Ember misses its smoke call: three models, C0 plus two judge swaps, 3 configurations x 3 repeats = 9 attempts, 270 calls, 273 with 3 smoke calls. The restart is explicit and recosted, never silent.

FR-037: Run three repeats of four configurations: 4 x 3 = 12 scored attempts, 60 card evaluations.
Accept: the run plan header prints "12 attempts, 60 card evaluations" (`test_plan_header_prints_arithmetic`, a proposal).

FR-038: The call budget is 12 x 30 = 360 calls plus 4 smoke calls, 364 in all, only under the 30-calls-per-run assumption. Measure the real count after the first cell and recompute before spending the rest.
Accept: the pilot report holds the measured calls per run beside the 30-call assumption, and the plan header shows the recomputed total.

FR-039: Mechanism probes (section 5) are counted and reported apart, never hidden in the scored denominator.
Accept: the pilot report has a separate probe table with its own call count.

FR-040: Permit at most two owner-authorized replacement attempts (ceiling 14 attempts, 424 calls); otherwise report an incomplete pilot.
Accept: a plan with a third replacement is refused without an owner flag (`test_replacement_cap_is_two`, a proposal).

FR-041: If Ember misses its smoke call, stop and restart explicitly as three models (9 attempts, 273 calls). The restart is recosted and never silent (D2).
Accept: a smoke miss for Ember makes the runner stop and print the recosted plan; no scored attempt starts until the owner approves it.

FR-042: Plan guard. The run plan prints this arithmetic in its header and refuses a plan above 30 runs without an owner flag.
Accept: `test_plan_over_30_runs_requires_owner_flag` passes (a proposal).

FR-043: Expansion rule. Stage one does not reach the 13 models in Tiers 1 to 4. Add a model only after it passes the smoke call at its real effort. GLM-5.3 (effort rejection), Grok 4.7 (500K window) and text-only cases are the first widening cells. Opus appears only as an explicit owner-named cell.
Accept: a plan that adds a model with no passing smoke record is refused (`test_expansion_needs_smoke_pass`, a proposal), and the pilot report never says that all models in Tiers 1 to 4 were evaluated.

FR-044: The judge pilot gives judge evidence only. Production roles need their own role smoke check (own prompt, own tools, configured effort) plus the owner decision. A winning judge configuration does not establish a winner for the other agent roles.
Accept: the pilot report carries this sentence, and no agent batch in issue 916 cites a pilot row as its approval.

FR-045: Report quality, failures, substitutions, latency, token use and measured cost separately. Do not rank invalid attempts or use the judge's self-score as the sole quality measure. Keep repeat order balanced and preserve effort settings; no automatic escalation to a larger model.
Accept: the pilot report has separate columns for those measures, and invalid attempts carry no rank.

<!-- Source: Base (original, modified): S5 FR-025 kept except its one vague closing phrase, replaced by concrete rules (FR-047); FR-026 kept as FR-051; probe block added per Change 12 (enrichment agent-call-probe.md; round 2 advocate 3 section 3; invariant probe INV-005, INV-029) -->
## 5. Mechanism selection and minimal route tests

FR-046: Use route (d), one `claude -p --model <id>` child per role, for the pilot, through `ClaudeProcess` (`src/superclaude/cli/pipeline/process.py`; the probe notes cite lines 163 to 164, re-verify). Reuse its model argument, child environment, timeout and output handling. Its existing command builder needs no model-specific branch for a gateway id. This is the smallest supported route that avoids changing 49 agents and reaches four named models. Historical raw-id process evidence exists; this gateway's four pilot models still need smoke tests. Preserve role prompts and tool restrictions explicitly; a process is not an automatic subagent equivalent.
Accept: a unit test over `build_command` shows `--model <named id>` in the command for each of the four pilot ids with no model-specific branch added (`test_build_command_passes_named_id`, a proposal).

FR-047: Tool profile rule for a route (d) child. A role that needs no tools uses the existing restricted reviewer profile. A role that needs tools gets an explicit tool list. Blanket permission bypass is never the default.
Accept: a unit test shows the child command for a no-tools role carries the restricted profile and for a tools role carries an explicit list, and that neither carries `--dangerously-skip-permissions` by default (`test_child_tool_profile`, a proposal).

FR-048: Negative write test for the restricted profile. The profile flag only removes the two default arguments (`--dangerously-skip-permissions` and `--tools default`, per advocate evidence at `process.py:150-154`; re-verify), so it does not by itself prove that writes are denied. Two positions stay on record because the debate left the proof level unresolved. Advocate 1 said the flag leaves no write tools. Advocates 2 and 3 said to test it. The requirement is the test.
Accept: `test_restricted_profile_denies_writes` runs one restricted child that is asked to write a file in a temporary directory and finds that no file was written (a proposal; live, so run it by hand).

FR-049: Child-environment test. One test shows the effective base URL and the expected exports of the child without logging secrets. `process.py` applies `env_vars` last.
Accept: `test_child_effective_base_url` passes and its output contains no token (a proposal).

FR-050: How route (d) sets effort. `ClaudeProcess` has no effort parameter and `build_command` emits none; `extra_args` is the only carrier. The exact flag or variable is UNVERIFIED and is a first task. The run record holds the effective effort (FR-008), and the smoke call uses the same effort as the real run (FR-029).
Accept: a unit test shows that the child command for a cell carries the chosen effort through `extra_args`, and the run record shows it (`test_child_effort_reaches_command_and_record`, a proposal).

FR-051: Keep gateway dispatch separate from reflect's alias-only launch contract.
The gateway environment currently resolves seats with null launch values.
Do not put raw ids into reflect's sonnet/opus/haiku-only launch validation to bypass it.
Populate a process launch only for the new approved consumer and test existing reflect behavior unchanged.
Accept: the existing reflect launch-validation tests pass unchanged after the change, and no raw id appears in the alias-only validation set.

<!-- Source: Base (original, modified): new probe block from enrichment agent-call-probe.md, inserted before the route table per Change 12 -->
### Agent-call probe result (observed 2026-11-27)

One Agent-tool call with `model: "claude-gw-glm-5.3"` was refused before any subagent started, by the tool's own input check. The error was `InputValidationError`, `invalid_value`, allowed values `sonnet`, `opus`, `haiku`, `fable`, with the message "Invalid option: expected one of sonnet, opus, haiku, fable". The same schema shows in the session's tool list.
- PROVEN for this Claude Code build: the Agent call `model` parameter is a closed list of four aliases, so a named id cannot ride on the call.
- UNVERIFIED: a tier id would be refused by the same check; a newer build could widen the list; `CLAUDE_CODE_SUBAGENT_MODEL`; frontmatter with a gateway id (three issue-worker agents already use tier ids and run, per `docs/reference/model-aliases.md`); `claude -p --model <id>`.
- The build number was not recorded in the probe, so the re-test records `claude --version` (FR-060).

| Route | Status and use | Smallest qualifying test |
|---|---|---|
| (a) Id on native Agent call | CLOSED on the tested build; re-probe only after a `claude --version` change or a schema change, and a re-probe is never an adoption by itself | Existing named GLM probe already fails input validation before spawn; the one-line recheck is the call in the probe block |
| (b) Per-run alias remap | UNVERIFIED: existing launcher exports work; named remap for Agent calls is not shown | Fresh child, sonnet mapped to Wonder and haiku to Sol; invoke both aliases and audit both served ids |
| (c) Generated frontmatter | UNVERIFIED: documented full-id surface; gateway portability not shown | One temporary project agent naming Wonder, spawn by name with no call-level model, run inside a ccsession session and read the served line (the three tier pins do not exercise the named-id alias path) |
| (d) Per-role CLI process | SELECTED: existing implementation and historical evidence; effort mechanism is a first task (FR-050) | One bounded child per pilot id, require exit success, expected response and attributable served id |
| (e) CLAUDE_CODE_SUBAGENT_MODEL | Documented environment surface; gateway behavior UNVERIFIED | Fresh child with Wonder override, spawn without model, verify child served id and unchanged parent selection |

The probe proves a named id is refused locally, not refused by the gateway.
The enum also excludes tier ids, but a tier-id invocation itself was not executed: UNVERIFIED live test.
A newer build widening the schema is UNVERIFIED and not a dependency of the chosen route.
No repository shim can make the current native tool accept values outside its input schema.

<!-- Source: Base (original, modified): FR-027 to FR-030 kept in substance and renumbered FR-052 to FR-057; FR-058 to FR-060 added from Variant 3 FR-052, Variant 1 Section 7 and FR-023, and the probe re-tests, per Change 12 -->
FR-052: For route (b), set remaps on the fresh Claude child after ccsession's tier exports. Do not edit the shared shell or workspace defaults; a later ccsession launch may overwrite remaps. Repeat the sonnet test under a Sonnet parent to expose the documented family-inheritance caveat. Use only `sonnet` and `haiku` as controlled aliases, limiting this fallback to two mapped models per child. Three `ANTHROPIC_DEFAULT_*` variables exist (the third remappable alias is `opus`); this pilot deliberately does not use it.
Accept: the route (b) test in the route table above records both served ids for the two aliases.

FR-053: For route (c), write generated agents only in an isolated run directory outside source. Copy existing role content and change only model selection; preserve tool and effort restrictions. Test discovery and clean removal; do not pass a call-level alias that overrides frontmatter. The route (c) probe runs inside a ccsession session and reads the served line, because the three tier pins do not exercise the named-id alias path.
Accept: after the route (c) test the isolated directory is removed and no file under `src/` or `.claude/` changed (`git status` shows none).

FR-054: For route (e), test normal precedence against one explicitly modeled agent. Test `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` separately only if a cell says so, including suppression of call overrides; the runner never sets it otherwise. A global child override selects one model for that child's subagents, not heterogeneous roles. Never assume that it changes the parent model or that FORCE is harmless to worker tier pins.
Accept: no run configuration sets `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` unless its cell is marked for it (`test_force_never_set_by_default`, a proposal).

FR-055: Use (c) only if native subagent behavior is essential and its probe passes. Use (b) only for existing alias callers in fresh isolated runs that fit the two-alias limit. Use (e) only for a uniform-model run after precedence proof; it is not a four-seat dispatcher.
Accept: each use of (b), (c) or (e) in a run plan cites its passing route test.

FR-056: Do not automatically fall back between routes after an availability failure.
Accept: `test_no_route_fallback_on_unserved` shows that an UNSERVED result stops the run and starts no other route (a proposal).

FR-057: Each candidate route test captures launch input, tool or schema outcome, exit result, served evidence and cleanup. Unknown evidence means that route stays UNVERIFIED, not that another model may answer instead.
Accept: each route test record has those five fields, with UNKNOWN where evidence is missing.

FR-058: A route is adopted only after a pass with a NAMED id on the pilot ids; a pass with a tier id is not enough. A pass with `claude-gw-glm-5.3` says nothing about the pilot ids, so the route tests use Wonder and Sol (Wonder for (c), (d) and (e); Wonder and Sol for (b)).
Accept: the evidence file for each adopted route lists a named pilot id as the passing id.

FR-059: Route tests run cheap first, with a stop gate: the log-parser unit test (no live cost), then the route (a) recheck, then (d), (c), (e), (b), then the dedicated proxy test, then the four smoke calls. If both (d) and (c) fail, no route is supported and the work stops with an owner question.
Accept: the pilot runbook lists the tests in this order and names the stop gate.

FR-060: Re-probe rule and re-tests. Every route test records `claude --version`. The three one-fresh-session re-tests for the other routes are, with the pilot id `claude-gw-muse-wonder-1.0` in place of the probe's test id: (e) `CLAUDE_CODE_SUBAGENT_MODEL=claude-gw-muse-wonder-1.0 claude -p "spawn one subagent with no model and ask it to say OK"`; (c) a throwaway agent file in a temporary project folder (not under `src/`) with `model: claude-gw-muse-wonder-1.0`, spawned by name; (d) `claude -p --model claude-gw-muse-wonder-1.0 "say OK"`. For each, read the proxy log line `RESPONSE backend served model=` (default file `~/.cache/ccsession/proxy.log`) and compare. These are manual, live tests and are marked so (see the Test inventory).
Accept: the 915 evidence file lists route, `claude --version`, served id, pass or fail for each.

<!-- Source: Base (original, modified): S6 FR-031 to FR-035 replaced and extended into FR-061 to FR-072 per Change 13; Variant 1 Section 8.1 (counts with names), Variant 3 Sections 6.2 and 6.3, invariant probe INV-009, 010, 013, 022, 027, 028, 030; FR-032's inline list moved to the Owner decisions list per Change 21 -->
## 6. Agent refactor, issue 916

The inventory below was counted directly on 2026-11-27 (PROVEN, `ls` and `grep` over `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/`, re-checked by the orchestrator): 50 Markdown files including `README.md`, so 49 agents, 17 with a model line (12 `sonnet`, 2 `opus`, 3 tier pins) and 32 without. The research file said 51 files and 50 agents; that was wrong by one. The issue text ("50 agent files, 33 without a model line") counts `README.md` as a file, which is why its numbers are one higher in the no-model group.

FR-061: Inventory. The inventory is 49 agents; `README.md` is the 50th file and is not an agent, and the completeness test excludes it explicitly, because the policy test's `glob("*.md")` includes it. Partition: 12 `sonnet` + 2 `opus` + 3 tier-pinned + 32 without a model line = 49 agents (PROVEN). Model-bearing agent files, all in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/`:

| Group | Files (each `<name>.md` in the folder above) |
|---|---|
| `model: sonnet` (12) | `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser` |
| `model: opus` (2) | `auggie-reviewer`, `eval-suite-author` |
| Tier pins (3) | `issue-worker-t1` (`claude-gw-tier1b`), `issue-worker-t2` (`claude-gw-tier2`), `issue-worker-t3` (`claude-gw-tier2b`, also `effort: low`) |

Outside `agents/`: the skill `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-bare-review/SKILL.md` (`model: sonnet`, PROVEN at line 5) and the plugin mirror `/home/coder/workspaces/worktrees/IronClaude/Coordinator/plugins/superclaude/agents/workflow-reviser.md` (`model: sonnet`, PROVEN at line 6). Edit points: 14 alias agents (12 `sonnet`, 2 `opus`) + 1 skill + 1 mirror = 16. The 3 pins are exact-match compatibility controls, handled by D10, and add 3 edit points only if D10 folds them.
Accept: a completeness test lists every agent file except `README.md` and fails on any file with no explicit outcome (FR-062); the inventory count in the test equals the count settled by the first inventory task.

FR-062: Every agent ends with an explicit outcome: migrated, or kept on inheritance with owner approval recorded. A test cannot read an issue, so the proposed test-readable form (a proposal, owner decision D3, not settled in the debate) is that an agent kept on inheritance carries an explicit `model: inherit` line, which the policy test already allows. The all-ids target is openly revised wherever inheritance stays; after migration, count and reconcile every agent, with no unexplained missing model fields. The first batches edit the 14 alias agents plus the skill and the mirror. Two positions stay on record because the debate did not settle when approval for the 33 is asked. Advocate 1 would record the exceptions for the 33 in the issue and ship the first batches. Advocates 2 and 3 want approval for each retained inheritance first.
Accept: with `model: inherit` approved (D3), `test_every_agent_has_an_explicit_model_outcome` passes over the inventory; if D3 is declined, the outcomes live in the issue and the section records that no test can verify completeness.

FR-063: Batch order. The gate first (D1, D4, D5); then the three pins as compatibility controls; then the canary, `eval-run-reporter` first and `eval-docs-loader` next (report and read roles, low blast radius); then the audit family of five with the audit-scanner test change in the same batch; then the reviewer family (`confidence-calibrator`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`); then `workflow-reviser` with its plugin mirror and `sc-bare-review` together; then the two `opus` agents, only after D6 and a role smoke check; then the 33 last, grouped by real caller and permitted tools, not by file name. Opus agents are not first.
Accept: each batch pull request names its family and lists the files it edits; a batch that edits a later family's file is refused in review.

FR-064: Caller-override inventory before each batch. Remove only overrides that would defeat the approved frontmatter id. A migrated frontmatter id is not effective if every caller still overrides it with `sonnet`. Include per-call `model:` in skills and the environment variables `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form, which the repository cannot inventory (a residual risk, ADDRESSED with that residual).
Accept: each batch pull request body holds the override inventory for its agents and names what it removed.

FR-065: Per-call aliases in skills are listed as exceptions needing owner approval (D12), because route (a) is closed and they keep an alias for good. Per the probe: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-recommend/SKILL.md` line 73 (`model: haiku`, PROVEN by a re-read on 2026-11-27) and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-adversarial-protocol/SKILL.md` line 1972 (the line read on 2026-11-27 holds `model: "opus or sonnet (highest available)"`, which is prose and not a launch value, so its status as an exception is UNVERIFIED).
Accept: the exceptions list in the 916 issue names each per-call alias with its file and line and carries the owner's answer to D12.

FR-066: Outside-ccsession gate. Installed agents run in other projects, and a gateway id there stops with `E-TIER-UNAVAILABLE`. Keep portable alias or inherit behavior on general agents until the owner approves a narrower environment (D5). Each migrated agent states its behavior outside a ccsession workspace in its body. A documented failure is not preserved service (advocate 2). Advocate 1's weaker view (round 2): migration is limited to gateway-pipeline agents until the owner rules, with each migrated agent stating its outside behavior; rendering an alias at install time where no gateway exists was offered as a possible fix, UNVERIFIED and deferred (see Not built yet).
Accept: `test_gateway_id_agents_document_outside_workspace_behavior` passes for every migrated agent (a proposal).

FR-067: Production gate (INV-027). Eval-chosen ids are not a production guarantee. A named id is never a pin, so after 916 an agent with a named id can be answered by a sibling model with no record. The 916 batches wait for owner decision D4 or ship with a served-model check. Until D4 is decided, migrated agents keep alias behavior where failover must not change the model. Eval results are never an approval.
Accept: no 916 batch pull request merges before D4 is recorded in the issue, or it contains the served-model check.

FR-068: Plugin mirrors. Per a re-count on 2026-11-27 (PROVEN), `/home/coder/workspaces/worktrees/IronClaude/Coordinator/plugins/superclaude/agents/` holds 22 files: 9 identical to their source and 13 that differ; only `workflow-reviser.md` carries a model line, and it matches its source. No check covers plugin frontmatter. Add a check that every plugin agent model line equals its source, or an explicit owner-approved exception list.
Accept: `test_plugin_agent_model_lines_match_source` passes, or fails with the exception list named (a proposal).

FR-069: Each batch states the before and after `model:` lines and one revert command in its pull request body, updates `docs/reference/model-aliases.md` in the first batch that changes an id, runs `make sync-dev` and `make verify-sync`, and stages no `.claude/` path.
Accept: `make verify-sync` exits 0 on the batch branch, and the pull request body holds the two lines and the revert command.

FR-070: Keep effort settings as they are. Do not remove `issue-worker-t3`'s `effort: low` merely because request-local fallback now exists. `implement-retry-adviser` has `effort: high`. A model change on either re-checks effort. Preserve current effort settings unless a separate tested change is approved.
Accept: a diff of the two files shows their `effort:` lines unchanged unless a pull request cites a tested change.

FR-071: Recommend a verified Sonnet option for the two `opus` agents, pending owner approval (D6) and role smoke checks. Do not silently preserve an Opus default through a `tier1a` replacement: inside a ccsession workspace `opus` maps to tier1a, whose first model is Opus 5.5 (CITED).
Accept: the batch for these two agents carries the D6 answer and a role smoke check record before it merges.

FR-072: Obtain owner decisions in chat before changing production assignments; the full list is the Owner decisions list (the last section). Do not treat this document or an issue description as an answer to those decisions. The agent records each answer in the 915 or 916 issue.
Accept: each 916 batch pull request cites the recorded chat answer for the decisions it depends on.

<!-- Source: Base (original, modified): "Parent/sub-issue split" restructured into a two-column table; base sentences kept; done-when lines from Variant 3 Section 7 and dependency sentence from Variant 1 Section 9, per Change 14 -->
## Parent/sub-issue split

| Issue 915 (parent) | Issue 916 (sub-issue) |
|---|---|
| The decision and evidence boundary; resolution inputs and maintained-id validation | The 50-agent inventory and explicit outcomes (FR-061, FR-062) |
| `preflight_models` and the `E-TIER-UNAVAILABLE` code home (FR-030) | Caller-override inventory (FR-064) |
| The run record, the requested versus served evidence and the isolation test (FR-008 to FR-013) | Every agent batch, including the canary (FR-063) |
| The route probes, with temporary fixtures only and no production agent file (section 5) | `sc-bare-review`, the plugin mirror and the plugin check (FR-063, FR-068) |
| The policy-test additive steps, and the narrow policy widening only after D1 (migration steps 1 to 4) | Call-site alias exceptions (FR-065) |
| The stage-one pilot and its report (section 4) | The docs page `docs/reference/model-aliases.md` (FR-069) |
| The agent-call probe result and the re-probe rule (FR-060) | The D4 gate and the D5 gate (FR-066, FR-067) |
| No promise to change the native Agent schema | Tests that move with a batch, such as the audit-scanner pin (FR-025) |

Issue 915 owns resolution inputs, maintained-id validation, the selected existing dispatch route, availability errors, requested and served evidence, bounded mechanism probes and the small evaluation. It also owns the narrow policy acceptance needed before any production file can migrate. It does not promise a change to Claude Code's native Agent schema. Issue 916 depends on that support and on owner decisions; it owns the 49-agent inventory, caller overrides, role assignments, `sc-bare-review`, mirrors, matching docs and migration checks.

Done when, issue 915: the section 4 pilot report plus all four smoke checks with accountable served evidence, the preflight tests green, and the route probes recorded with `claude --version`.
Done when, issue 916: all 50 inventory rows plus the skill and the mirror have an approved outcome, `make verify-sync` and the policy suite are green, and D4 is answered.
Dependency: 916 starts after 915 reaches owner approval of the policy change. 915 can finish without 916.

Separate later issues, part of neither: the proxy request-id or `REQUEST` line (issue 489 scope), installer rendering of ids, any model beyond stage one, the Decide module, reflect's `_DEFAULT_MODEL = "opus"` (D11), and the dropped model-policy hook. Keep Decide's implementation and broad model comparisons outside both issues unless separately authorized. Decide stays outside both issues; per the debate no GitHub issue for Decide exists yet, and whether one exists now is UNVERIFIED. Do not restart the dropped model-policy hook or add an independent launcher framework.

<!-- Source: Base (original, modified): NFR-001 to NFR-008 kept; NFR-009 and NFR-010 added from Variant 1 NFR-003 and NFR-001 and Variant 3 NFR-003, per Change 15 -->
## Non-functional requirements and acceptance

NFR-001: Keep existing alias callers and reflect behavior unchanged until their explicit migration.
NFR-002: Reuse ClaudeProcess and ccsession data; add no dependency, registry service or duplicate launcher.
NFR-003: Make each migration batch revertable without deleting run evidence or changing tier semantics.
NFR-004: Keep credentials, request bodies and private evidence out of logs; evaluate only approved public fixtures.
NFR-005: Require timeouts, normal permission controls and cleanup for every temporary child and agent file.
NFR-006: Store data digests and actual served observations so an audit does not depend on mutable tier text.
NFR-007: Run model-policy, process, launcher and affected caller tests before each relevant release batch.
Sync development copies through the existing process; never stage generated .claude mirrors.
NFR-008: Report attempted, valid, invalid and unavailable counts separately; no successful-run-only summaries.
NFR-009: Each migration step is one pull request with one stated revert command (Variant 1 NFR-003).
NFR-010: The log parser is a pure function over text lines, covered by canned-line tests, so CI needs no network or proxy (Variant 1 NFR-001, Variant 3 NFR-003).

<!-- Source: Base (original): acceptance paragraph kept, per Change 15 -->
Acceptance requires all four smoke checks, accountable served evidence and the 12-attempt pilot report.
Issue 916 completion additionally requires all 50 inventory rows and the skill to have approved outcomes.
This document does not claim those gates have run.

<!-- Source: Variant 3, Section 8 (8.1 failover attribution, 8.2 unserved model, 8.3 effort rejection) and Section 2.5, plus tests required by the debate and the invariant probe, per Change 16 -->
## Test inventory

These are proposals, not coverage. New folders such as `tests/evals/` are UNVERIFIED to exist. Shim-level tests go in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/unit/test_ccsession_tiers.py` and reuse its `shim` fixture (PROVEN: defined at line 883 on 2026-11-27) and `StandInGateway` class (PROVEN: line 745). Mark any live-gateway test with a skip marker and run it by hand; CI has no gateway.

### Failover attribution and evidence

| Test | Arrange | Expected |
|---|---|---|
| `test_named_id_served_by_backup_is_flagged_substituted` | First model returns a switch-rule 429, the backup answers | Run record SUBSTITUTED, served id is the backup |
| `test_run_record_has_all_fields` | Canned log, one run | Every FR-008 field present |
| `test_served_id_normalization` | Requested `claude-gw-qwen3.8-max[1m]`, served `Qwen3.8-max` | Matches after normalization |
| `test_no_served_line_is_unknown_not_substituted` | Log range without `served model=` | UNKNOWN |
| `test_named_id_in_no_tier_gets_no_failover` | Model absent from every tier the role may use | The gateway error passes back unchanged, no second model tried |
| `test_collision_suffix_id_resolves_to_its_own_model` | Two upstream ids sanitize alike | The `-2` id maps to the second model only |
| `test_qwen_id_is_lowercased_in_the_picker` | Upstream `Qwen3.8-max` | Picker id `claude-gw-qwen3.8-max` |
| `test_settle_on_active_zero_before_size_read` | Health reply shows `active` 1 then 0 | The size is read only after 0 (FR-011) |
| `test_missing_log_reads_size_zero` | No log file yet | Size 0, no error |
| `test_rotation_marks_unknown` | Size drops between reads | Cell UNKNOWN |
| `test_line_count_cross_check` | Two `served model=` lines where one was defined | Cell UNKNOWN |
| `test_next_cell_waits_for_no_park` | Canned log with a park line | The next cell does not start |

### Unserved model

| Test | Expected |
|---|---|
| `test_preflight_lists_ids_and_makes_no_model_call` | Stub `/v1/models` with three ids; preflight returns LISTED for those and UNLISTED for a fourth; the stub's `/v1/messages` count is 0 |
| `test_unserved_model_stops_with_e_tier_unavailable` | The message names the role and the id; the exit code is non-zero |
| `test_unserved_model_never_falls_back_to_an_alias` | Zero `/v1/messages` requests reach the stub for `sonnet` |
| `test_midrun_unserved_marks_failed_and_stops` | A gateway 404 on call 2 ends the run FAILED_UNSERVED |
| `test_run_header_lists_unreachable_models` | The header has `unreachable:` lines |
| `test_preflight_empty_single_and_floor_cases` | Empty list fails; one id is reported equal to its baseline; below three models the pilot stops (FR-032) |

### Effort rejection

| Test | Expected |
|---|---|
| `test_effort_rejection_is_recorded_not_scored_as_model_failure` | The shim skips the model for that request; the row says EFFORT_REJECTED; the cell is rerun at lower effort or dropped |
| `test_effort_rejecting_model_with_low_effort_is_served` | The request carries the lower effort; the requested model is served |
| `test_effort_reject_phrase_is_a_named_constant` | The phrase the proxy matches sits in one named constant with one test, so a gateway wording change touches one line |

### Policy, route and agent tests required by the debate

| Test | Expected |
|---|---|
| `test_child_effective_base_url` | The child's effective base URL and exports are shown, with no secret in the output (FR-049) |
| `test_restricted_profile_denies_writes` | A restricted child asked to write a file writes nothing (FR-048; live, by hand) |
| `test_policy_mutations_fail` | The three mutation fixtures each fail the matching check (FR-023) |
| `test_every_agent_has_an_explicit_model_outcome` | Completeness over the inventory, excluding `README.md` (FR-061, FR-062) |
| `test_plugin_agent_model_lines_match_source` | Plugin model lines equal their source, or the exception list is named (FR-068) |
| `test_plan_over_30_runs_requires_owner_flag` | A plan above 30 runs is refused without an owner flag (FR-042) |

Removed from the inventory on purpose: a test that snapshots the Agent-call model list (its offline schema read is UNVERIFIED, and a one-line recheck on a changed `claude --version` replaces it, FR-060); an AMBIGUOUS-window test (the dedicated log replaces it); a test that counts model aliases in agent frontmatter (it counts environment variables only); and any test that makes each migrated agent cite a pilot row (the judge pilot gives judge evidence only, FR-044).

<!-- Source: Base (original, modified): Risks table, 7 base rows kept; rows appended from Variant 3 Section 9, Variant 1 Section 11 and the invariant probe, per Change 18 -->
## Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Shared-log attribution credits another model | High | High | Prove isolated evidence first; otherwise add correlation before scoring |
| Named-id failover silently changes the evaluated model | Medium | High | Compare every served request, invalidate substitution and stop new work |
| Process route loses subagent tools or role behavior | Medium | High | Preserve prompts and restrictions; probe one real role before the pilot |
| Policy relaxation admits arbitrary or dated ids | Medium | High | Maintained-list membership, narrow exceptions and negative fixtures |
| Inheritance migration changes 33 callers unexpectedly | High | High | Migrate last, inspect overrides and ship small revertable batches |
| Model listing or rollout is stale | Medium | Medium | Snapshot current data and require real smoke success |
| Scope grows into a new execution framework | Medium | Medium | Reuse existing process helper; defer unneeded routes and full matrices |
| Policy test widened too far (from Variant 3) | Medium | Medium | Computed list (FR-014), `DATED_ID` (FR-020), negative fixtures (FR-024), mutation test (FR-023) |
| Migrated agents break outside ccsession workspaces (Variant 3) | High if all 17 model-bearing agents move | High | D5, outside-behavior text in each agent (FR-066), migrate gateway-pipeline agents only |
| Maintained list and the proxy's live data disagree (Variant 3) | Medium | Medium | Drift test compares the two repository files and records both versions (FR-015); live listing at run time |
| A route test passes with a tier id but fails with a named id (Variant 3) | Medium | Medium | A route needs a named-id pass on the pilot ids (FR-058) |
| A Claude Code upgrade changes the Agent enum or precedence (Variants 3 and 1) | Low | Medium | Recheck on a changed `claude --version` (FR-060) |
| Opus enters a default by accident, for example the reflect default (Variant 3) | Medium | Medium | Resolved-tier never-Opus check (FR-021); D11 |
| The effort-reject phrase changes at the gateway (Variant 3) | Low | Medium | One named constant and one test (FR-029) |
| The four-model plan creeps into the full grid (Variant 3) | Medium | High | Plan guard of 30 runs (FR-042) and the expansion rule (FR-043) |
| The id list goes stale as tiers change (Variant 1) | High | Medium | No catalog file exists; the data digest is in every record (FR-008) |
| Two sources of truth appear, an id repeated in prose or code (Variant 1) | Medium | Medium | Ids live in data, check 3 stays, review rejects a repeated id |
| Park and failure counts from one cell change the first call of the next (INV-002) | Medium (estimate) | Medium (estimate) | Park-wait rule and one fresh dedicated proxy (FR-013) |
| Tier data changes mid-pilot (INV-003) | Low (estimate) | Medium (estimate) | `model_data` version at the start and end of each cell; a change marks the cell UNKNOWN (FR-008) |
| Route (d) effort differs between the smoke call and the real run (INV-005) | Medium (estimate) | Medium (estimate) | Same effort for both and an effective-effort field (FR-029, FR-050) |
| The dedicated proxy is chained to a session shim (INV-008) | Low (estimate) | High (estimate) | Upstream is `CCSESSION_GATEWAY_URL` only (FR-011) |
| Side requests make the served-line count undefined (INV-012) | Medium (estimate) | Medium (estimate) | Define the count from the first smoke call; else the cell is UNKNOWN (FR-011, FR-013) |
| A native id is served under another spelling and stops the baseline cell (INV-016) | Medium (estimate) | Medium (estimate) | The first smoke output defines the accepted spelling (FR-009) |
| A cold alias map refresh misses and sends the raw `claude-gw-*` name upstream, giving an error, not a substitution (INV-020) | Low (estimate) | Medium (estimate) | The smoke call catches it only if a gateway 4xx counts as UNSERVED, so FR-031 counts it |
| A route (d) child gets no `--settings` window map and no `[1m]` suffix, so compaction can differ from a subagent in a ccsession session (INV-023) | UNVERIFIED how likely | UNVERIFIED how much it matters for a short Decide judge prompt | Note in the pilot report; test only if the judge prompt nears the window |
| A named id is answered by a sibling model in production with no record (INV-027) | High | High | The D4 gate (FR-067) |
| Route (d) judge evidence does not transfer to the agents (INV-028) | Medium (estimate) | High (estimate) | Role smoke check per agent plus the owner decision (FR-044) |
| Plugin agent copies diverge from their source (INV-022) | Medium (estimate) | Medium (estimate) | Plugin model-line check (FR-068) |
| Call-site aliases in skills cannot move while route (a) is closed (INV-030) | High (estimate) | Low (estimate) | List them as owner-approved exceptions (FR-065, D12) |

Rows marked "(estimate)" were given likelihood and impact values by the merge executor; the debate did not rate them.

<!-- Source: Variant 1, Section 10 ("Not built yet (on purpose)") and Base "Evidence" sentence "Skipped deliberately", per Change 19 -->
## Not built yet, on purpose

- A model-policy hook: issues 546 and 551 were dropped, and the test plus the preflight cover the cases.
- A proxy request-id line or `REQUEST` line: a separate later issue (issue 489 scope); this work needs no proxy change by default.
- A switch to turn failover off: none was found; `CCSESSION_TIERS=0` ends tier mode and is not a workaround.
- Installer rendering of ids (render at install time): deferred until a deployment need and a way to detect a gateway are shown.
- Any model beyond stage one, any grid beyond four configurations, and any Opus cell not named by the owner.
- The Decide module.
- A dashboard for the records.
- Changes to reflect's alias-only launch contract.
- A catalog file, a role map file or resolver command-line verbs: the maintained list is computed from existing data and one function covers the preflight.

<!-- Source: Base (original, modified): "Evidence locations and remaining unknowns" kept without line numbers; debate and enrichment paths added and the base UNVERIFIED sentence moved into the UNVERIFIED list, per Change 20 -->
## Evidence locations and remaining unknowns

All six supplied source documents were read in full; the probe supersedes their earlier uncertainty about route (a).
Directly checked source also includes the policy test, launcher export block and ClaudeProcess command/environment code.
Source anchors, deliberately without potentially stale line numbers:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/pipeline/process.py
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/ccsession
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/reference/model-aliases.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/data/review-tiers.default.json
Debate and enrichment sources behind this merge:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/debate-transcript.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/base-selection.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/invariant-probe.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/rounds/invariant-resolution.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/agent-call-probe.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/failover-research.md
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/codebase-context.md
Skipped deliberately: full model matrix, new launcher, new policy hook and production edits.
The principal remaining risk is scoring a model without proof that it served the request.

<!-- Source: Variant 3, Section 10 (consolidated UNVERIFIED list, 11 items) and Variant 1 Section 0 marks; extended with items from the debate and the invariant probe, per Change 20 -->
## UNVERIFIED list

Each item is followed by the test or owner decision that would settle it.

1. A named id served live through routes (b), (c), (d) and (e); only tier ids have precedent. Settled by the route tests (FR-058, FR-060).
2. A tier id on the Agent call refused by the same enum, and a newer build widening that list. Settled by the re-probe rule (FR-060).
3. `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form: precedence against frontmatter and the call parameter, and whether a gateway id is accepted. Settled by the route (e) test (FR-054).
4. Whether `muse-ember-1.0` has a real proxy tier and whether Ember rolled out (issue 523). Settled by D2 and the first smoke call.
5. Whether the fallback table in the body of issue 392 still matches today's data. Settled by the live fallback check in FR-005.
6. Whether the Coder defaults file has a failover off switch (not read). Settled by reading it; owner and Coder question.
7. Decide judge readiness and frozen prompts. Settled by the Decide gate (FR-036).
8. That the runtime locator for `models.py` loads cleanly. Settled by `test_models_locator_loads` (FR-017).
9. The effort option for route (d). Settled by the first task in FR-050.
10. Whether the child sends side requests, and how many `served model=` lines one call writes. Settled by the first smoke call (FR-011, FR-013).
11. Whether the dedicated proxy can be started by the runner with a non-chained upstream. Settled by the isolation test (FR-012).
12. Frontmatter named ids inside a ccsession session. Settled by the route (c) test (FR-053).
13. The backend spelling for native `claude-sonnet-5-5`. Settled by the first smoke output (FR-009).
14. The compaction effect of the missing window map on a route (d) child. Settled by a test only if the judge prompt nears the window (Risks).
15. Plugin mirror counts and the two call-site line numbers. Re-counted and re-read on 2026-11-27 by the merge executor (PROVEN for the plugin counts and the line-73 read; the line-1972 text is prose, so its status is still open, FR-065); re-count again before writing batch numbers.
16. The 30-calls-per-run figure and all dollar cost. Both are unmeasured; settled by the measurement in FR-038.
17. The test file paths proposed under `tests/evals/` and the live-gateway marker. Settled when the first test file is created.
18. Whether a GitHub issue for Decide exists.
19. Line numbers taken from the research files and the advocates (proxy, process, models, ccsession): not re-read by the merge executor unless stated above. Re-read before citing.
20. The agent count is settled: 49 agents plus `README.md` (PROVEN, 2026-11-27). The first inventory task (FR-061) re-checks it before the first batch.

Build number gap: the agent-call probe did not record `claude --version`, so the build that refused the call is unknown. The re-test records it (FR-060).

<!-- Source: Variant 2 FR-032 (five decisions), Variant 1 Section 8.4 (D1 to D7), Variant 3 Section 6.4 (D1 to D6), invariant resolution (D4, Ember); union of the three lists per Change 21 and debate row C-029 -->
## Owner decisions list

All approvals are given by the owner in chat and recorded by the agent in the issue 915 or 916 thread. This document never asks the owner to write a file, and neither this document nor an issue description counts as an answer.

| ID | Question and what each answer would do |
|---|---|
| D1 | Confirm the partial reversal of the 2026-11-05 alias-only decision (issue 384): may primitives name tier ids and maintained named ids, and on which surfaces (agent frontmatter only; also skills and commands)? YES: migration step 4 (narrow widening of checks 1 and tier-text) may proceed and 916 may start after the pilot. NO: stop after additive steps and the route (d) pilot; checks stay as they are; 916 does not start; the pilot still runs through route (d). Source: X-001, A-011. |
| D2 | Does `muse-ember-1.0` have a real proxy tier, and is it usable for this owner? (Owner and Coder question.) YES: Ember stays in stage one (4 models, 12 attempts, 364 calls). NO or not served: the smoke call stops the plan; restart as 3 models (9 attempts, 273 calls). UNVERIFIED today. Source: INV-014, A-017, C-007. |
| D3 | Scope and form for the 32 agents with no model line: migrate, keep inheritance, or ask per agent. And if kept, may they carry an explicit `model: inherit` line so a test can check the outcome? YES (explicit line): the completeness test can enforce "49 explicit outcomes" and the all-ids target is revised openly. NO: outcomes live in the issue only and no test can verify completeness (INV-010). Also decides whether approval for retained inheritance is asked before or after the first batches ship (X-008 unresolved). |
| D4 | What does production do when a named id is answered by a sibling model? (a) accept failover silently, (b) accept it with a served-model check and a recorded warning, (c) stop with `E-TIER-UNAVAILABLE`. Until answered, 916 batches wait or ship with a served-model check, and migrated agents keep alias behavior where failover must not change the model. (a) makes named ids no stronger than aliases in production; (b) needs the evidence function in production code (more work in 916); (c) makes named ids brittle during parks (5 to 60 minutes). Source: X-005, INV-027. |
| D5 | May general shipped agents require a gateway at all? YES (only gateway-pipeline agents): those agents migrate and state their outside behavior. NO (general agents stay portable): they keep alias or inherit until a narrower supported environment is approved. Source: C-031, A-013 (unresolved, advocate 1 versus 2 and 3). |
| D6 | The two `opus` agents (`auggie-reviewer`, `eval-suite-author`): (a) move to a checked Sonnet option (recommended, after a role smoke check), (b) keep `opus` as owner-approved exceptions recorded in the legacy baseline, (c) move to a named id chosen later. (a) removes tier1a Opus spend in one line each. (b) records an explicit exception. (c) waits for stage two evidence. Source: X-007, C-030, A-019. |
| D7 | Does `sc-bare-review` follow its caller or get an explicit maintained id? Follow caller: the skill keeps an alias and a mirror stays equal. Explicit id: the skill edits with the reviewer family batch and the outside-ccsession gate applies. Source: V2 FR-032.4. |
| D8 | May undated native ids such as `claude-sonnet-5-5` appear on approved surfaces (frontmatter, approved Markdown examples)? YES: check 4 is changed narrowly where an example needs it; dated ids still fail. NO: native ids appear only as the `--model` argument inside route (d) code and never in files. Source: C-014, C-013. |
| D9 | Accept the stage-one rule that an unserved, substituted or unknown answer stops new scoring, and accept the budget: 12 attempts, 360 calls plus 4 smoke = 364, ceiling 424 with two replacements, all on the unmeasured 30-calls assumption. YES: the pilot may run when D1 and D2 allow. NO: the owner names a different stop rule or budget; the plan guard changes with it. Also decides expansion cells after stage one (GLM-5.3, Grok 4.7, text-only, an Opus cell only if the owner names it). Source: V2 FR-032.5, INV-026. |
| D10 | The three issue-worker tier pins: keep the exact-match map (recommended, they carry the `E-TIER-UNAVAILABLE` rule) or fold them into the maintained list. Keep: no change to pins and tests. Fold: the pin map is removed and three agents join the batches. Source: V1 D5, V3 D5, INV-009. |
| D11 | Reflect's `_DEFAULT_MODEL = "opus"` (in `src/superclaude/cli/reflect/commands.py`) and the test that asserts it is an alias: outside 915 and 916. Keep: nothing changes here. Change: a separate issue, which must keep the alias-only launch contract of reflect separate from gateway dispatch. Source: V1 D7, V3 D6, C-029. |
| D12 | Per-call aliases inside skills (`sc-recommend`, `sc-adversarial-protocol`, per the probe): they cannot take a named id while route (a) is closed. Approve them as listed exceptions (they keep an alias for good until the Agent schema widens) or ask for a skill-level change. Source: INV-030. |
| D13 | Intent for each role: named id first (this model, then its tier siblings) or tier ladder (the best accessible model of a tier)? Applies to the 14 alias agents now and to the 32 later. Named: needs D4 answered because a named id is not a pin. Ladder: uses tier ids already allowed as pins. Source: V2 FR-032.2. |

### Owner answers recorded so far (added 2026-11-27, after the brainstorm)

The owner gave these answers in chat on 2026-11-27. They are recorded here and in the agent's memory file `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/model-ids-d1-approved.md`. D2 to D10 were posted once as a comment on issue 915 with the owner's go (see below the table); nothing was posted on issue 916. The merged text above is unchanged and still shows each decision as open.

| ID | Owner answer | Reading used, where it was not literal |
|---|---|---|
| D1 | Approved. | The surfaces (frontmatter only, or also skills and commands) were not narrowed, so the default of this document applies. |
| D2 | "Yes, it exists." `muse-ember-1.0` stays in stage one. | The smoke call still runs; an unserved Ember still stops the plan and restarts it with 3 models (9 attempts, 273 calls). |
| D3 | "Second option": the 32 agents with no model line keep inheriting and get an explicit `model: inherit` line. | The completeness test can then enforce 49 explicit outcomes; the "all agents get ccsession ids" target is revised openly in issue 916. Migrating any of the 32 is not approved. |
| D4 | A: production accepts failover silently. | Named ids are no stronger than aliases in production. Eval runs still stop on substitution (D9). |
| D5 | Yes; "I don't care about breaking anyone outside the gateway." | Read broadly: general shipped agents may require the gateway, wider than the "only gateway-pipeline agents" wording of the yes option. The D4 and D5 gates on issue 916 are cleared. |
| D6 | b: keep `opus` as owner-approved exceptions. | Applied to both `auggie-reviewer` and `eval-suite-author`. `/sc:auggie-review --revagent sonnet` still overrides per run. |
| D7 | "Follow the caller." | `sc-bare-review` keeps its alias (`model: sonnet`) and its plugin mirror stays equal; no edit. |
| D8 | No. | Undated native ids appear only as the `--model` argument inside route (d) eval code, never in files; no policy check is narrowed. |
| D9 | Yes, accepted; "pilot may run." | The stop rule and the 364-call budget (ceiling 424) stand. The first attempt should count its real calls before the rest run. |
| D10 | Keep the pin map. | The three `issue-worker` pins stay exact matches with their tests and the `E-TIER-UNAVAILABLE` rule. |
| D11 | "Change it." | Reflect's `_DEFAULT_MODEL = "opus"` and its alias test are changed through a separate issue, outside 915 and 916. The owner then said to file it, and it is issue 927: https://github.com/IronbellyOrg/IronClaude/issues/927. |
| D12 | "Accept as exceptions." | The per-call aliases inside skills (`sc-recommend`, `sc-adversarial-protocol`) stay as listed alias exceptions in 916 until the Agent tool's allowed list widens. Whether the `sc-adversarial-protocol` "opus or sonnet" text is a real launch value is UNVERIFIED. |
| D13 | "Your recommendation is approved." | Tier ladder for the 14 alias agents: each gets the tier its alias already resolves to, so behavior stays the same. Named ids only where an eval gives a reason. |

All thirteen decisions are now answered. On 2026-11-27 the owner approved two comments on issue 915: D2 to D10 at https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969 and D11 to D13 at https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7229502249. Nothing was posted on any other issue. On 2026-11-28 the owner approved editing only the description of issue 916 to match these answers; that edit was made (new body: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/916/issue-body-v2.md`). The 916 title was not changed.

Further owner answer, 2026-11-28: asked whether breaking Members (who cannot be served `claude-gw-tier1b`) is accepted, the owner said NO and that "the model restrictions based on roles should not extend to models being specified in agents." The role limit is enforced by `tier_access` in `src/superclaude/skills/ccsession-tag/models.py` (line 628) through the proxy (`local-gateway-alias-proxy.py` line 232) and the Coder rule `CCSESSION_TIER_RULES`; an agent file cannot lift it. A change to the proxy or the Coder rules is needed; the owner then said yes to filing it and to recording the answer on 916. It is filed as issue 932: https://github.com/IronbellyOrg/IronClaude/issues/932. The description of 916 now records the answer and says the 12-agent move to `claude-gw-tier1b` waits for 932 (the `model: inherit` lines for the 32 do not). Open in 932 and not decided: whether the proxy can tell an agent request from a direct user choice (UNVERIFIED), and whether the proxy, the Coder rules or both change.

Agent-call probe result, in short: one Agent-tool call with a named id (`claude-gw-glm-5.3`) was refused by the tool's own input check before any subagent started; the allowed values are `sonnet`, `opus`, `haiku` and `fable`; route (a) is closed on the tested build. Details and the re-test rule are in section 5.

Split, in short: issue 915 holds the boundary, preflight, evidence, route probes, the additive policy steps, the stage-one pilot and the probe result; issue 916 holds the agent inventory, every agent batch, the plugin mirror and check, call-site alias exceptions, the docs page and the D4 and D5 gates. The table is in the section "Parent/sub-issue split".

The UNVERIFIED items are collected in the section "UNVERIFIED list".
