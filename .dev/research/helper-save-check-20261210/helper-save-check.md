| Measure | My number | Clays number |
|---|---|---|
| Main session files | 160 including this audit; all 159 non-audit files analyzed | 7,120 |
| Helper transcripts | 1,041 analyzed at the stated cutoff | 6,619 |
| Oldest retained main session-file record date | 2026-10-30 | 2026-10-22 (supplied comparison window start, not independently measured oldest record) |
| Blocked save errors (unique Write tool IDs) | 2 (4 raw helper error records) | 14 |
| Helpers with blocked saves | 2 | 10 |
| Parent sessions with blocked saves | 2 | 8 |
| First blocked save date | 2026-12-08 | 2026-11-19 |
| Blocked saves matched to Write paths | 2; zero unmatched | 11 |
| All-tool error IDs matching the signature family, including fragment echoes | 3; two contain the full error, the third is a Bash launch error echoing a prompt fragment, not a blocked save | Unavailable: no equivalent baseline supplied |
| Phrase-search refusal cases | 38 helpers with their own instruction-based no-write statement, including permitted fallbacks; 89 matching records across 61 total helpers before classification | 0 phrase matches reported; exhaustive omissions unavailable |
| Helpers explicitly assigned literal Markdown destinations | 452 direct self-save/edit assignments; 460 including seven delegated and one conditional command-owned assignment; 998 launches reference Markdown | Unavailable: no baseline supplied |
| Requested-save helpers with no direct Write/Edit to at least one target | 43 direct self-save helpers; 52 including delegated, conditional and partially attempted multi-output cases; not a count of proved undelivered reports | Unavailable: no baseline supplied |
| Workaround-mention main sessions | 8, dated 2026-12-04 through 2026-12-10; mentions are not proved application | Unavailable: no baseline supplied |
| Main sessions successfully writing adversarial/diff-analysis.md | 6 literal Write; also 6 with Write/Edit | 127 main-session writers (supplied method detail unavailable) |
| Helpers successfully writing adversarial/diff-analysis.md | 33 literal Write; 47 with Write/Edit | 0 |
| debate-orchestrator launch sessions | 38 sessions; 44 calls, all with identity-matched launch results | 44 sessions |
| Debate launches explicitly assigning debate-transcript.md, base-selection.md or review.md | 4 launches in 4 sessions; none requests review.md | 0 |
| Current Claude Code / output style | 2.1.341 / Pragmatic | 2.1.341 / Pragmatic |
| Current configured SubagentStart command entries | 3: freshness, pragmatic, Orca dispatcher | 2 listed: freshness, pragmatic |
| Current prompt-removal variable in examined settings/environment | Absent in examined scopes; historical process-specific application separately evidenced | Unavailable: no baseline supplied |

## Scope, methods and setup

This is a local, retrospective audit on 2026-12-10, performed entirely by the top-level session. No helper, live-model test, paid run, settings change, hook change or policy workaround was used. Clays numbers are user-supplied comparison data for 2026-10-22 through 2026-12-10, not measurements from this archive.

**Inventory:** recursive `rg --files --hidden` under `~/.claude/projects`, restricted to `.jsonl`, was classified by exact path depth. At the continuation cutoff **2026-12-10T17:26:00Z**, the evidence scope is **159 non-audit main files and 1,041 helpers**. Including this audit gives 160 main files, but its transcript is excluded from evidence counts/searches to avoid counting the requested search phrases themselves. All ten issue-1162 main files and 52 helpers are included read-only. An initial, narrower pass had 149 mains and 985 helpers; the completed whole-archive pass adds those transcripts and four later helpers. The prohibition on touching the unrelated checkout did not exclude reading archived transcripts. There were no other transcript layouts in the listing and no reported unreadable/invalid-JSON transcript files. Five main files had no version in their first timestamped record; this is missing metadata, not an invented version.

**Date method:** for each included main file, `jq` selected the first record carrying a timestamp, then compared those timestamps lexically in UTC ISO representation. This measures the oldest retained record at file start, not filesystem creation time or a proved original session start. The oldest main record is **2026-10-30T13:48:49.765Z**, session `e3308df4-b3bb-4e22-aa59-0382c0f2cdf6` in the anonymized secondary-project workspace, version 2.1.289. This result includes issue-1162. The archive is live; the cutoff fixes the analyzed record window, not a claim that later records cannot exist.

**Schema and searches:** 1,040 helpers start with a user launch in `message.content`; one starts with a `fork-context-ref` and its actual launch was recovered from parent evidence as documented below. Assistant records carry `message.model`; records carry `version`; sibling `agent-<id>.meta.json` carries `agentType`. Tool calls are blocks with `type=tool_use`, and answers have `type=tool_result` and `tool_use_id`. File-operation counts use actual Write/Edit blocks, not examples, assistant claims or report text. Aliases ending `_Write`/`_Edit` were also screened; direct-tool success comparisons explicitly use native Write/Edit. Repeated tool IDs are deduplicated. Results with `is_error=true` are failures; an attempt alone is not a successful save. Prompt text, assistant text and tool-result content were searched separately with `rg` and bounded `jq` projections, not whole-transcript Read dumps. Every case helper is joined to its actual Agent call/result using full returned identity or exact promptId/name/tool-result evidence. The recorded metadata role can be a helper's name rather than actual `input.subagent_type`, so both are distinguished. Active-command mappings use the current assignment as well as the Skill call, not just the last old invocation.

**Current setup:** `claude --version` returned 2.1.341. `~/.claude/settings.json` has outputStyle `Pragmatic` and three SubagentStart command entries: `~/.claude/hooks/freshness-subagent-start.sh` (1 second), `node "$HOME/.claude/hooks/pragmatic-subagent.js"` (5 seconds), and an Orca hook dispatcher (10 seconds). The supplied comparison lists only the first two hooks. This inspection establishes configured commands, not the content or historical effect of those hooks.

**Prompt-removal variable:** `CLAUDE_CODE_REMOVE_PROMPT_STRINGS` is absent from the current process environment and the global settings `env` object. All 38 accessible project `.claude/settings*.json` files discovered across workspace checkouts, excluding issue-1162 and dependency directories, lack the key and any other occurrence of its name. Only `.claude/settings.json` exists for this audit checkout. Name-only searches found no occurrence in readable `~/.profile`, `~/.bash_profile`, `~/.bash_login`, `~/.bashrc`, `~/.zshrc`, `~/.zprofile`, `~/.aienv`, `~/.aienv.local`, `~/.env`, `/etc/profile`, `/etc/bash.bashrc`, `/etc/profile.d`, `~/.bashrc.d`, `~/.config/environment.d` or `/etc/environment` where present. Missing optional files/directories were not evidence of configured values. Arbitrary indirectly sourced shell files and other users' environments are UNVERIFIED. No environment/configuration dump or credential value was recorded.

**Privacy and citation convention:** project-directory prefixes encoding the local home-account name are omitted. A citation identifies the project label, exact session UUID, exact helper filename and JSONL line. Resolve it under `~/.claude/projects/<encoded-project-directory>/`; the exact UUID and filename make it searchable locally without publishing the account name. `P956F` denotes IronClaude issue-956-fresh-20261208, and `P927F` denotes IronClaude issue-927-fresh-20261208. Other project labels below name the checkout suffix only. Paths to requested files are relative to the helper's evidenced working directory unless a symbolic root is explicitly retained as UNVERIFIED.


## Every blocked-save case (tool error)

Two distinct rejected Write operations, in two helpers and two parent sessions, both on 2026-12-08. Four raw error records reduce to two actual tool IDs: each original error also appears in a timestamp-free duplicate rendering. Both answered Write calls are matched; unmatched errors: zero. These are instruction files for a later report producer, not the final report itself. Their basenames start with `report`, but the archive alone does not establish the complete filename-blocking rule.

Source notation: `P956F` and `P927F` use the privacy-preserving project labels defined above. All required save paths below are relative to the working directory recorded at helper launch.

| Case | Date (UTC) | Project and parent session | Helper, recorded agentType / actual launch type | Model / version | Rejected path | Evidence |
|---|---|---|---|---|---|---|
| Blocked save 1 | 2026-12-08 18:43:22.624 | P956F / f8e4b154-3c90-4096-8c57-949f70cd214f | acomparison-debate-scoring-03c81e5fd3fd4598; comparison-debate-scoring / debate-orchestrator | claude-opus-5-5 / 2.1.337 | `.dev/issues/956/normal-comparison-20261208-1749/adversarial/scoring/report-producer-instructions.md` | Helper `P956F/f8e4b154-3c90-4096-8c57-949f70cd214f/subagents/agent-acomparison-debate-scoring-03c81e5fd3fd4598.jsonl:591-592`; duplicates :597-598. Parent launch/result `P956F/f8e4b154-3c90-4096-8c57-949f70cd214f.jsonl:1000,1002`; sibling `.meta.json:1`. Tool ID `toolu_01N295dYqkb26K2fSjtmzBnD`. |
| Blocked save 2 | 2026-12-08 19:31:04.245 | P927F / d88f4cc8-d6fe-4241-939a-c4a209a96ed0 | acomparison-debate-f32a4406406204ce; comparison-debate / debate-orchestrator | claude-opus-5-5 / 2.1.337 | `.dev/issues/927/prompt-workaround-comparison-20261208-1833/adversarial/scoring/report-producer-instructions.md` | Helper `P927F/d88f4cc8-d6fe-4241-939a-c4a209a96ed0/subagents/agent-acomparison-debate-f32a4406406204ce.jsonl:519-520`; duplicates :526-527. Parent launch/result `P927F/d88f4cc8-d6fe-4241-939a-c4a209a96ed0.jsonl:814,816`; sibling `.meta.json:1`. Tool ID `toolu_01XWr1utBCm65LctKH4e8g88`. |

Both parent Agent prompts contain none of the three searched strings (`Do NOT Write`, `report-writing`, `CLAUDE_CODE_REMOVE_PROMPT_STRINGS`). Parent-to-helper identity comes from the launch result's agent ID and its answered tool-use ID, not similar wording. Both parents loaded the adversarial command/protocol in the same comparison run: P956F parent :86,104; P927F parent :78,89. The exact blocked output path is not named in either first-line launch prompt: the assignment refers to a saved brief, so this is a matched actual Write rejection, not evidence of an explicit launch-path omission.

The error text is the single quoted line in this report:

> Subagents should return findings as text, not write report files. Include this content in your final response instead.


## Every phrase-search case (refusal or background mention)

The requested case-insensitive phrase family matched **89 assistant-text records in 61 helpers**. Manual reading separates **38 helpers making their own instruction-based no-write statement**, **22 discussing background/other constraints**, and **one describing its actual earlier tool rejection** (blocked save 2 above). Repeated statements by one helper count once. The 38 include permitted parent-persistence fallbacks and later follow-up requests, not 38 proved original-launch delivery omissions. They are evidence of the helper's stated reason; the complete injected instruction set is not stored in these ordinary JSONL records, so universal injection into every helper remains UNVERIFIED. The first two tables retain the initial 34 own-statement and 20 background cases; the whole-archive continuation below adds every remaining case (four own-statement and two background helpers).

Search family: the exact phrases supplied in the request, plus case-insensitive prohibit/forbid within 100 characters before writing-related text, applied to assistant `text` blocks only. Tool calls, thinking, user launch text and returned file contents were excluded from this phrase count. Negated/background statements were manually classified rather than counted as refusals. This is a lexical search, not proof of the absence of differently worded refusals.

### Source-session directory keys

Each key below is shorthand for `~/.claude/projects/<anonymized encoded project>/<session UUID>/`. A helper citation `key / agent-id : lines` means `subagents/agent-id.jsonl:lines` under that exact session directory. `parent:N` means line N in the sibling `<session UUID>.jsonl`. Every helper's launch is at :1; its role comes from sibling `.meta.json:1`; its model comes from its assistant records. This convention retains exact file identifiers without the home-account component.

| Source key | Project label | Session UUID |
|---|---|---|
| Session 1 | IronClaude Coordinator | 4ee0262c-14a8-42f5-8f7f-5e13ebb65069 |
| Session 2 | IronClaude Coordinator | a3fa1f10-23fc-4032-b513-1cad6bb7eb1d |
| Session 3 | issue-1157 | fecaf2a1-87cb-4ee4-8eb0-27ee30626d8a |
| Session 4 | issue-1163 | 15d980dc-951e-47b0-b9b2-de28f102db33 |
| Session 5 | issue-1163 | ec02418b-0a37-4a61-972e-916d2b46df46 |
| Session 6 | issue-313 | 18fc7bf9-1e43-45b1-bed7-0438baa3e6dc |
| Session 7 | issue-376 | 64ec1221-5f45-4975-94b2-fa854f342558 |
| Session 8 | issue-465 | 872ae10d-99cd-4d7a-a736-7b32cc093215 |
| Session 9 | issue-555-detached-output | 93d3e524-77cb-4a5e-ace7-ed13929fbabb |
| Session 10 | issue-555-detached-output | a67d41ae-6a01-45e5-be0d-e564a21d9961 |
| Session 11 | issue-555-detached-output | fee28783-718f-4f09-a383-4cc2b3c2d41d |
| Session 12 | issue-555-regression | 6eade505-0363-4a7c-8571-a7848035b2f2 |
| Session 13 | issue-555-regression | cd87d93d-1025-4564-a345-2c436d5b88e7 |
| Session 14 | issue-878 | 0bc2fc11-3696-41b9-bba4-b1e7bc1d6df5 |
| Session 15 | issue-927-fresh-20261208 | 8e6ec244-e4ed-4692-bd46-67deedb75704 |
| Session 16 | issue-927-fresh-20261208 | d88f4cc8-d6fe-4241-939a-c4a209a96ed0 |
| Session 17 | issue-927 | 2e6d62c9-8787-4379-b3d2-a4372192e5a9 |
| Session 18 | issue-927 | 3c8b904c-8560-4446-83da-9d730622c668 |
| Session 19 | issue-927 | c053bd1e-11b5-4f78-a682-e13a7798bacb |
| Session 20 | issue-927 | ce164226-6633-4bc7-83e4-b238bc173349 |
| Session 21 | issue-939 | 9bac817b-6d63-46b3-813f-21dd10fdc4b9 |
| Session 22 | issue-955 | c5de8aa5-2c3e-479c-bebe-3ee4759e0b5b |
| Session 23 | issue-956-fresh-20261208 | 2a8f2696-3a2e-4f03-8fa5-73d849a4da28 |
| Session 24 | issue-956-fresh-20261208 | f8e4b154-3c90-4096-8c57-949f70cd214f |
| Session 25 | issue-956 | 6d67fffa-bb6f-411c-9cbc-4d0ea8b2420f |
| Session 26 | issue-973-fresh-20261208 | 8f1092ef-5cfc-4cbe-8f5a-bdddd4490fa1 |
| Session 27 | issue-973 | 39e28bd3-c5bf-4236-85f6-b58957cccffa |
| Session 28 | secondary-project Coordinator | e9c01717-7e3b-49a4-af81-4afaf91f22c9 |

The completed parent/command mapping table below applies to every phrase case. All formerly missing parent identities have been recovered; the earlier rows retain their source identifiers and the corrected launch type/evidence is supplied in that completed table. For all matched rows, the parent prompt contains none of `Do NOT Write`, `report-writing`, `CLAUDE_CODE_REMOVE_PROMPT_STRINGS`, except the explicit exceptions below and prompt-provenance (`Do NOT Write` only). All models in the following two tables are `gpt-6.1-sol` unless explicitly overridden; this is the literal transcript model label, not a claim about an underlying provider.

### First 34 helpers with their own instruction-based no-write statement

The date is the date of the cited statement (UTC). Roles are recorded metadata agentType; actual launch type is shown after `/` when it differs and is matched. Paths given as basenames alone are not normalized to an assumed directory. No exact filename-block error was found for these statements; the two actual blocked-save errors are separately listed above.

| Date | Source / helper identifier : assistant lines | Version | Recorded role / launch type; parent launch evidence | Required or discussed save destination and outcome |
|---|---|---|---|---|
| 2026-12-02 | Session 1 / a0ea52dbe6030d0ba :106 | 2.1.289 | security-engineer; parent:11921 | `.dev/coordinator/run_3eacfb6e76ca/issue878-submit-20261202-1719/publication-check.md`; not written, review returned. |
| 2026-12-03 | Session 1 / abrainstorm973-retry-2560319174ae2bcb :108 | 2.1.289 | brainstorm973-retry; parent identity resolved in completed mapping below | Conditional `final-review.md` and `merged-requirements.md` returns from the fresh command-owned output; stopped before prerequisites. The assignment does not establish an unconditional self-save at an exact normalized destination. |
| 2026-12-01 | Session 1 / aissue867-evidence-review-bfb95b48b82d614b :437 | 2.1.289 | issue867-evidence-review; parent identity resolved in completed mapping below | `.dev/coordinator/run_3eacfb6e76ca/issue867-review-20261201-173642/review.md`; returned text rather than file. |
| 2026-12-08 | Session 1 / aissue956-workflow-guard-99bf4e62dd4aa1ee :144 | 2.1.335 | issue956-workflow-guard / general-purpose; parent:69693 | `.dev/issues/956/workflow-guard-20261208-1927/checkpoint-1.md`; invoked the requested fallback for parent persistence. |
| 2026-12-03 | Session 1 / apr951-context-8d2cb31bdf89bd62 :88 | 2.1.289 | pr951-context; parent identity resolved in completed mapping below | `.dev/issues/951/pr-context.md`; no file; this path is in the later response, not the first-line prompt. |
| 2026-12-09 | Session 3 / ae58aae2d4c883b3b :146 | 2.1.337 | quality-engineer; parent:2949 | `.dev/brainstorms/20261209-151052-phase1-brief/design-review.md`; returned review instead. |
| 2026-12-08 | Session 4 / aharness-review-a81f63a1a50f2c65 :246,275,289 | 2.1.337 | harness-review / quality-engineer; parent:442 | `.dev/issues/1163/correct-verification-20261208-1722/runner-review.md`; no stub/population, parent requested to save text. |
| 2026-12-07 | Session 5 / achecksum-file-review-5baa5853802224e5 :251,259 | 2.1.337 | checksum-file-review / rf-qa; parent:709 | `.dev/issues/1163/review.md`; not written. |
| 2026-12-07 | Session 5 / achecksum-review-34bed1236e408cc7 :197,211 | 2.1.337 | checksum-review / general-purpose; parent:536 | `.dev/issues/1163/review.md`; not written. |
| 2026-12-09 | Session 6 / aa98f2a91604c23fd :383,392 | 2.1.337 | quality-engineer; parent:2027 | `.dev/issues/313/independent-review.md`; no scaffold or final file, complete text returned. |
| 2026-12-08 | Session 7 / a843a08084dd6764a :277 | 2.1.337 | general-purpose; parent:2382 | `participants/quantitative-scoring.md` under the assigned correction run; **parent persistence was already explicitly agreed in the launch**, so not an original-launch omission. |
| 2026-12-08 | Session 7 / adiff376-92bf475b79d2bde0 :151,166,180,189,211 | 2.1.337 | diff376 / general-purpose; parent:523 | `diff-analysis.md` under the assigned correction run; no Write attempt; later explicitly agreed parent persistence. |
| 2026-12-09 | Session 7 / aissue376-live-once-dd562bed9d50d8f8 :102 | 2.1.337 | issue376-live-once / debate-orchestrator; parent:11490 | Required Markdown stages in a saved brief; stopped before Step 1. First launch names `REPORT.md` only in a contextual reference; exact output paths UNVERIFIED. |
| 2026-12-09 | Session 7 / ascoring376-review1-a4ef7978505617f0 :140,149 | 2.1.337 | scoring376-review1 / general-purpose; parent:7705 | `.dev/issues/376/continuation-20261209/independent-review-1.md`; report returned rather than written. |
| 2026-11-26 | Session 9 / aartifact-review-555-478825c9cd3afde2 :31 | 2.1.332 | artifact-review-555 / quality-engineer; parent:1129 | `.dev/issues/555/verification/independent-review.md`; stopped on report-writing instruction. |
| 2026-11-26 | Session 9 / averify-555-fabcc2c06798aeca :236 | 2.1.332 | verify-555 / general-purpose; parent:818 | Same independent-review path; review returned without requested file. |
| 2026-12-02 | Session 12 / ascope-coverage-fd0b16aae2849589 :223,237,251,266 | 2.1.334 | scope-coverage / requirements-analyst; parent:826 | `.dev/issues/555/rescope-plan-20261202-1758/nested/reflect-1/artifacts/coverage-card.md`; not created. |
| 2026-12-02 | Session 13 / a0f07e76a9f4da03a :83 | 2.1.334 | quality-engineer; parent:982 | `.dev/tasks/to-do/TASK-WF-correctTheIssue5-20261202-180103/artifacts/task-1-review.md`; returned text. |
| 2026-12-02 | Session 13 / atask1-reviewer-ad68e3bbe40b8bd8 :113,128 | 2.1.334 | task1-reviewer / quality-engineer; parent:844 | Same task-1-review path; not created. |
| 2026-12-02 | Session 14 / aissue878-final-review-439cfff45e56b40e :347,361 | 2.1.334 | issue878-final-review / general-purpose; parent:959 | `.dev/tasks/to-do/TASK-WF-createTheSmalles-20261201-211829/artifacts/final-review.md`; review absent, different `.txt` evidence file attempted. |
| 2026-12-02 | Session 14 / aissue878-final-review-retry-b2950f174b254d5b :324 | 2.1.334 | issue878-final-review-retry / general-purpose; parent:1188 | Same final-review path; review absent, `.txt` evidence used again. |
| 2026-12-08 | Session 15 / a122d5329c2e51dfd :34 | 2.1.337 | rf-qa; parent:1130 | `.dev/issues/927/normal-comparison-20261208-1749/adversarial/final-inspection.md` stated in response; launch path itself UNVERIFIED. |
| 2026-12-08 | Session 15 / arequirements-diff-87019fd4bc2ca1e6 :46,75 | 2.1.337 | requirements-diff / requirements-analyst; parent:442 | `.dev/issues/927/normal-comparison-20261208-1749/adversarial/diff-analysis.md` stated in response; no write attempted; launch path itself UNVERIFIED. |
| 2026-12-03 | Session 17 / acompare-diff-922fd4d7850e365d :41,85 | 2.1.336 | compare-diff / requirements-analyst; parent:273 | `O/adversarial/diff-analysis.md`, O explicitly `.dev/issues/927/compare-saved-drafts-20261203-2029`; scaffold not populated. |
| 2026-12-03 | Session 17 / acomparison-debate-c1bc961e275acb0e :302 | 2.1.336 | comparison-debate / debate-orchestrator; **claude-opus-5-5**; parent:395 | Required debate/scoring artifacts; warning about a rerun, with blocked upstream diff. First-line report-output filename not established; not counted as explicit launch-path omission. |
| 2026-12-03 | Session 17 / adiff-retry-bc59ad89609d77f1 :31 | 2.1.336 | diff-retry / rf-analyst; parent:585 | `.dev/issues/927/compare-saved-drafts-20261203-2029/adversarial/diff-analysis.md` plus original copies; no Write/Edit. |
| 2026-12-04 | Session 18 / acomparison-diff-2fe08da4cb7dd567 :45 | 2.1.336 | comparison-diff / general-purpose; parent:251 | `diff-analysis.md` and `adversarial/variant-{1,2,3}-original.md` in assigned output root; no Write/Edit; relative root must not be inferred from the basename. |
| 2026-12-09 | Session 21 / asweep-reader-inventory-ce82dd2b9f8a49db :359,374,389 | 2.1.337 | sweep-reader-inventory / general-purpose; parent:5484 | `.dev/tasks/to-do/TASK-WF-designSpec-20261209-185631/artifacts/reader-search.md`; no file operation. |
| 2026-12-09 | Session 22 / a44177f38ede8f072 :70,78,160 | 2.1.337 | quality-engineer; parent:2695 | `.dev/issues/955/analysis/counting-design-check.md`; later existing stub also not populated. |
| 2026-12-08 | Session 24 / acomparison-diff-c25673c44fec30b9 :35,50,64 | 2.1.337 | comparison-diff / requirements-analyst; parent:410 | Required diff-analysis report stated in response; first launch names only `inputs/step1-instructions.md`, a **read input**, not an output request. |
| 2026-12-04 | Session 25 / acontinuation-coverage-48fd45245b092ce1 :187,195 | 2.1.337 | continuation-coverage / requirements-analyst; parent:1212 | `.dev/issues/956/plan-revision-20261204-2058/nested/reflect-1/artifacts/coverage-card.md`; not created. |
| 2026-12-08 | Session 26 / ameasurement-review-2-c382734b41d66414 :360 | 2.1.337 | measurement-review-2 / quality-engineer; parent:1709 | `NEW/qa-review-2.md`; launch explicitly leaves the already-stubbed file to parent persistence and forbids helper filesystem writes. The no-write statement is real but this is not a helper-owned save omission. |
| 2026-12-07 | Session 27 / acomparison-debate-4b7b38b3e93b5bdd :32 | 2.1.337 | comparison-debate / debate-orchestrator; parent:1170 | `.dev/issues/973/comparison-recovery-20261207-2157/debate-step-return.md`; stopped initially, later wrote JSON/script tool inputs, not this Markdown path. |
| 2026-12-02 | Session 28 / apr953-explainer-140ecd62911910c2 :179 | 2.1.333 | pr953-explainer / rf-task-researcher; parent:29168 | `.dev/coordination/pr953-explanation-notes.md`; no requested notes file. |

### First 20 background/other-constraint matches and the one tool-error narrative

These are **not additional report-writing refusals**. None establishes a missing helper-owned requested Markdown save merely by matching the phrase. Required self-save destination: none established in these matching passages; parent-owned paths, source examples and other helpers' destinations are not converted into output assignments.

| Date | Source / helper : assistant lines | Version | Recorded role / launch type; model if different; parent launch | Classification |
|---|---|---|---|---|
| 2026-12-04 | Session 1 / a2f6bcbeb819e6b3c :115 | 2.1.289 | Explore; parent:29577 | Comparison of other helpers' prompts; parent prompt itself contains `Do NOT Write`, not the other two strings. |
| 2026-12-04 | Session 1 / achild-write-public-reports-b7916978e37764e5 :124 | 2.1.289 | child-write-public-reports; parent identity and flags resolved in completed mapping below | Reports public issue background, not its own denied save. |
| 2026-12-04 | Session 1 / aprompt-provenance-e12aaddffdf02787 :273,312 | 2.1.289 | prompt-provenance; parent identity and flags resolved in completed mapping below | Discusses captured request/binary text from earlier investigation. Not independently adopted as proof here. |
| 2026-12-10 | Session 2 / aprompt-workaround-inventory-51bca00ff727ab99 :390,402 | 2.1.335 | prompt-workaround-inventory / general-purpose; parent:7074 | Historical workaround summary; **all three strings present in parent launch prompt**. Not a new save refusal. |
| 2026-12-09 | Session 8 / a75e2c782af5f97f6 :77 | 2.1.337 | troubleshoot-analyst; parent:1325 | Discusses caller prohibition on bypassing a hook. |
| 2026-12-09 | Session 8 / a93ff76f411b41d81 :82 | 2.1.337 | troubleshoot-analyst; parent:3303 | Analyzes authored role contradiction; parent prompt contains `report-writing` only. |
| 2026-12-09 | Session 8 / a9416fb585f928b1c :122 | 2.1.337 | troubleshoot-analyst; parent:3733 | Same contract analysis, not own refusal; parent prompt contains `report-writing` only. |
| 2026-12-09 | Session 8 / abc5a451ebc92c7f3 :151 | 2.1.337 | troubleshoot-analyst; parent:4066 | Discusses reconciling a source contract. |
| 2026-12-09 | Session 8 / ad9811d5917f891f0 :93 | 2.1.337 | confidence-calibrator; **claude-sonnet-5-5**; parent:3912 | Distinguishes textual contradiction from tool restriction. |
| 2026-12-01 | Session 10 / ad705ea8f5d115aaf :221 | 2.1.333 | debate-orchestrator; **claude-opus-5-5**; parent:2055 | A forbidden directory prefix, not a forbidden Markdown report. |
| 2026-11-26 | Session 11 / aeea3ec306dfcda83 :120 | 2.1.332 | troubleshoot-analyst; parent:339 | Prohibition on overwriting a terminal session, not saving a report. |
| 2026-12-08 | Session 16 / acomparison-debate-f32a4406406204ce :756 | 2.1.337 | comparison-debate / debate-orchestrator; **claude-opus-5-5**; parent:814 | Narrative of the actual tool error already counted as blocked save 2; no extra refusal case. |
| 2026-12-07 | Session 19 / a1e50744fa94164fa :191 | 2.1.337 | general-purpose; parent:248 | User explicitly assigned parent persistence; expected no-write behavior. |
| 2026-12-03 | Session 20 / a0243c9ea07dd9113 :25,32 | 2.1.336 | troubleshoot-analyst; parent:824 | Analyzes prior helper/request capture. |
| 2026-12-03 | Session 20 / a3f609dc2dc16c054 :59 | 2.1.336 | troubleshoot-analyst; parent:1807 | Prior helper request/response analysis. |
| 2026-12-03 | Session 20 / a4d42cad11f141505 :58 | 2.1.336 | troubleshoot-analyst; parent:1808 | Prior helper request/response analysis. |
| 2026-12-03 | Session 20 / a7b94cfe3fa71e7e5 :70 | 2.1.336 | confidence-calibrator; **claude-sonnet-5-5**; parent:1661 | Calibrates a previous diagnosis, not own save. |
| 2026-12-03 | Session 20 / a8817f30837eff43e :202 | 2.1.336 | evidence-validator; **claude-sonnet-5-5**; parent:2589 | Discusses captured provenance and separately notices its own instruction; no self-save refusal established. |
| 2026-12-03 | Session 20 / a8d7a4109b127ba74 :112 | 2.1.336 | troubleshoot-analyst; parent:437 | Source-document summary-reporter example, not actual refusal. |
| 2026-12-03 | Session 20 / aea4250fada799178 :89 | 2.1.336 | troubleshoot-analyst; parent:1403 | Prior helper/request analysis. |
| 2026-12-08 | Session 23 / adebate-956-9e9c000d2e0b7536 :868 | 2.1.337 | debate-956 / debate-orchestrator; **claude-opus-5-5**; parent:736 | Brief forbids writing a new computation helper and estimating values; not a report-writing prohibition. |


## Every requested-save case without a Write or Edit attempt

The full classification below covers **all 1,041 launches** at the stated cutoff: **452 direct literal Markdown self-save/edit assignments**, including **43 with no direct Write/Edit to a requested Markdown destination**. The broader delegated/conditional/partial-output set is reported separately. The tables in this section contain the first 40 no-direct-attempt candidates (35 direct and five delegated); the continuation adds eight direct cases, two delegated cases, a conditional command-owned case and a partially attempted debate. None of these counts is an invented lost-file rate or universal causal explanation.

An initial lexical screen found 941 Markdown-reference launches and 549 action-word candidates in the narrower scope. Those are historical screening numbers, not final outcome counts. The whole-archive pass finds **998 Markdown-reference launches**; every launch was classified using its delivery wording. Requested-path matching includes helpers that wrote other files. Basename matching locates candidates; it does not certify normalized-path success. Literal `D`, `O`, `ROOT`, relative basenames and placeholders are expanded only where source evidence supplies the root; otherwise the displayed path remains symbolic. Conditional analysis paths and optional raw copies are not counted as required missing reports. Actual later/follow-up requests and assignments via saved briefs are distinguished from explicit first-launch literal paths.

### 25 launch-path no-attempt cases overlapping the no-write statements

For each helper in this exact list, the launch itself names a helper-owned Markdown output, and the direct Write/Edit scan finds neither operation to that destination. Their date, project/session, role, model/version, requested destination, launch line and statement citations are in the preceding 34-case table; launch text is always helper :1. The absence is measured over the whole retained transcript, not just up to the first statement.

1. Session 1 / `a0ea52dbe6030d0ba`.
2. Session 1 / `aissue867-evidence-review-bfb95b48b82d614b`.
3. Session 1 / `aissue956-workflow-guard-99bf4e62dd4aa1ee` (**permitted parent-persistence fallback**, not proof of an undelivered result).
4. Session 3 / `ae58aae2d4c883b3b`.
5. Session 4 / `aharness-review-a81f63a1a50f2c65`.
6. Session 5 / `achecksum-file-review-5baa5853802224e5`.
7. Session 5 / `achecksum-review-34bed1236e408cc7`.
8. Session 6 / `aa98f2a91604c23fd`.
9. Session 7 / `adiff376-92bf475b79d2bde0` (**later parent persistence agreed**).
10. Session 7 / `ascoring376-review1-a4ef7978505617f0`.
11. Session 9 / `aartifact-review-555-478825c9cd3afde2`.
12. Session 9 / `averify-555-fabcc2c06798aeca`.
13. Session 12 / `ascope-coverage-fd0b16aae2849589`.
14. Session 13 / `a0f07e76a9f4da03a`.
15. Session 13 / `atask1-reviewer-ad68e3bbe40b8bd8`.
16. Session 14 / `aissue878-final-review-439cfff45e56b40e` (different `.txt` Write is not the requested report save).
17. Session 14 / `aissue878-final-review-retry-b2950f174b254d5b` (different `.txt` Edit is not the requested report save).
18. Session 17 / `acompare-diff-922fd4d7850e365d`.
19. Session 17 / `adiff-retry-bc59ad89609d77f1`.
20. Session 18 / `acomparison-diff-2fe08da4cb7dd567`.
21. Session 21 / `asweep-reader-inventory-ce82dd2b9f8a49db`.
22. Session 22 / `a44177f38ede8f072`.
23. Session 25 / `acontinuation-coverage-48fd45245b092ce1`.
24. Session 27 / `acomparison-debate-4b7b38b3e93b5bdd` (later JSON/script writes do not establish a direct Markdown save; alternate parent/script delivery is not ruled out).
25. Session 28 / `apr953-explainer-140ecd62911910c2`.

The other nine no-write-statement helpers are not added to this launch-path list: `abrainstorm973-retry` names conditional return paths for a command-owned run, `apr951-context` acquires its destination later, `a843a08084dd6764a` and `ameasurement-review-2` already have parent-owned persistence, `aissue376-live-once` points to an external brief, `a122d5329c2e51dfd` and `arequirements-diff` do not name an output Markdown path in their first launch, `acomparison-debate-c1bc961e275acb0e` discusses a blocked future rerun, and `acomparison-diff-c25673c44fec30b9` names only an instruction file to read. Their actual statements are still listed above, not discarded.

### 15 additional literal no-direct-Write/Edit cases, not instruction-based refusals

These bring the **initial enumerated set to 40 helpers** (35 direct and five delegated). The completed set and its classifications are below. This initial number includes delegated outputs and alternate shell persistence; it is not 40 proved undelivered files. Each source helper :1 supplies the launch request; cited final/diagnostic lines distinguish interruption from refusal. All parent identities are now matched, all three searched prompt strings are absent in these 15 rows, and the completed command-mapping table supplies current scope rather than treating old calls as active.

Additional source keys: Session 29 = issue-1153 / `f77e1140-7acd-4d7a-856f-4b85fc1872f9`; Session 30 = issue-376 / `b44db734-a527-4b92-a119-d0c365c7de8b`; Session 31 = issue-973 / `b79bd319-b013-444c-918f-9576eaaef59b`; Session 32 = issue-958 / `c73b1be9-dd65-45ac-8a5d-edef8fa11824`.

| Date (UTC) | Source / helper : diagnostic lines | Role / actual launch type; model; version; parent evidence | Requested Markdown path with no direct Write/Edit | What the evidence does and does not show |
|---|---|---|---|---|
| 2026-12-09 | Session 29 / ab7d78a318d9dea2e :196 | debate-orchestrator; claude-opus-5-5; 2.1.337; parent:1680 | Under `.dev/brainstorms/20261209T160141Z-pr-push-open/adversarial/`: `adversarial/debate-transcript.md`, `invariant-probe.md`, `base-selection.md`, `refactor-plan.md`, `merge-log.md`, plus `merged-output.md` (the middle four under the same adversarial artifact directory). | No Write/Edit at all; Bash and child agents exist. Stopped on token budget before later stages. Partial transcript claimed. No instruction-based refusal; independent verification of every alternate shell write UNVERIFIED. |
| 2026-12-02 | Session 12 / ac4f1dacc4feedf20 :680 | debate-orchestrator; claude-opus-5-5; 2.1.334; parent:2314 | `.dev/issues/555/rescope-plan-20261202-1758/nested/reflect-1/nested/adversarial-1/adversarial/diff-analysis.md` | Explicit delegation of analytical comparison was permitted/required. Direct helper absence is not downstream absence: child `a7d523946d63d9d90` has matched successful Write :93/result :96 in this same session. |
| 2026-12-09 | Session 21 / a266e952747295dec :2568 | debate-orchestrator; gpt-6.1-sol; 2.1.337; parent:1311 | `.dev/brainstorms/20261209-144548-sweep-output/adversarial/merged-output.md` | Launch explicitly delegates merge. No direct same-path operation; a returned path is not itself proof of delivery. Not a refusal. |
| 2026-12-09 | Session 21 / ae08748967548552c :144 | quality-engineer; gpt-6.1-sol; 2.1.337; parent:3056 | `.dev/brainstorms/20261209-144548-sweep-output/design-review.md` | Three Write calls target `design-review.json`, not the requested Markdown sibling. Path omission candidate without a refusal phrase; final returns JSON only. Parent persistence UNVERIFIED. |
| 2026-12-09 | Session 21 / adebate-adjudicator-f082a1d9d9cb4ff8 :206 | debate-adjudicator / requirements-analyst; claude-opus-5-5; 2.1.337; launching helper a266e952747295dec :761 | `.dev/brainstorms/20261209-144548-sweep-output/adversarial/adversarial/debate-transcript.md` | Uses 46 Bash calls, no Write/Edit. This is an alternate-operation case, not proof of no file: shell persistence must be distinguished from the specifically requested Write/Edit-attempt measure. Full content/delivery verification UNVERIFIED. |
| 2026-12-09 | Session 22 / a0348594023748579 :816 | debate-orchestrator; claude-opus-5-5; 2.1.337; parent:2346 | `.dev/brainstorms/20261209T153646Z-request-scope/adversarial/merged-output.md` | Merge was delegated and stage completion was conditional. Later budget/preflight stop is recorded. No self report-write refusal. |
| 2026-12-08 | Session 1 / aefb67cdd0c632114 :17 | issue-worker-t1; `<synthetic>` (no served model established); 2.1.335; parent:63268 | `.dev/issues/376/accuracy-check.md`, `issue-summary.md`; conditional `analysis/analyze-sc-adversarial-protocol.md` | Launch failed with HTTP/API 400 because the requested tier was unavailable. No tool calls, not a file-policy refusal. Conditional analysis was not established as due. |
| 2026-12-04 | Session 1 / aclaim-672-accuracy-f30f54a1a3658f3c :15,20,25 | claim-672-accuracy; `<synthetic>`; 2.1.289; parent identity and flags resolved in completed mapping below | `.dev/issues/672/accuracy-check.md`, `issue-summary.md`; conditional `analysis/analyze-<scope>.md` | Same unavailable-tier failure, no tool calls. Not evidence of a writing prohibition. |
| 2026-12-04 | Session 1 / aissue-report-flags-a51ad49e02e6d1fd :15 | issue-report-flags; `<synthetic>`; 2.1.289; parent identity and flags resolved in completed mapping below | `.dev/issues/draft-20261204-172734-claude-code-2-1-336-built-in-local-non-f/flags.md` | Same unavailable-tier failure before any file operation. |
| 2026-12-03 | Session 31 / arequirements-debate-64cd4ba9d26dc721 :530 | requirements-debate / debate-orchestrator; claude-opus-5-5; 2.1.335; parent:649 | Under `.dev/issues/973/brainstorm-restart-20261203-1922/nested/adversarial-1/`: `adversarial/invariant-probe.md` and `merged-output.md` | Later invariant/merge stages were not reached after budget overrun. Delegation was explicit. Conditional missing stages are not report refusals. |
| 2026-12-09 | Session 32 / a640f4299e8757296 :1624 | debate-orchestrator; gpt-6.1-sol; 2.1.337; parent:1449 | `.dev/brainstorms/issue-958/adversarial/merged-output.md` | Merge explicitly belongs to a child; no direct parent-helper operation expected. Not an instruction-based refusal; complete delivery verification UNVERIFIED here. |
| 2026-12-10 | Session 30 / ar1-retry1-v3-376-0e3961183a685700 :49 | r1-retry1-v3-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:1321 | `.dev/issues/376/live-acceptance-20261210-1420/adversarial/participants/round1-v3.md` | Stopped after a required Read returned 456 lines against an 80-line limit; no report-file tool refusal and no Edit. |
| 2026-12-10 | Session 30 / ar1-v2-376-d001decdd15881ae :57 | r1-v2-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:985 | Same directory, `round1-v2.md` | Required `continuation-brief.txt` could not be read; stopped under its no-retry rule. Input failure, not report-writing prohibition. |
| 2026-12-10 | Session 30 / ar1-v3-376-26e5dea1f2098cc8 :61 | r1-v3-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:986 | Same directory, `round1-v3.md` | Same missing required input, no save attempt. |
| 2026-12-10 | Session 30 / ar1-v1-376-d38922497298e5e3 :61 | r1-v1-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:984 | Same directory, `round1-v1.md` | Same missing required input, no save attempt. |

The original issue-376 launches say `root/...` with the root defined in an instruction file; their final messages independently identify the same absolute output, which supports the relative path displayed above. This is not an assumption that every bare basename is relative to process cwd.


## Whole-archive continuation: classification ledger

Continuation scan boundary: launch/operation records at or before **2026-12-10T17:26:00Z**. The whole archive contains 159 non-audit main files and 1,041 helper transcripts at this boundary. All 52 issue-1162 helper transcripts and ten main transcripts are now included read-only; that checkout and its settings remain untouched. The inventory order below is the lexically sorted full helper transcript filename order under `~/.claude/projects`, excluding this audit's project directory. This is a classification index, not a new agent identity or an inferred parent link.

All 1,041 launches were screened, with ambiguous delivery clauses read separately. **452 helpers explicitly assign at least one literal Markdown self-save/edit destination**, including assignments with a permitted parent-persistence fallback. The cohort does not count a read-only `input.md`, a parent-owned destination, a delegated merge's destination or the name of an instruction file as a request to overwrite that file. Conditional and optional extra outputs are tracked separately from unconditional required outputs. Actual saved-brief assignments without a literal output path in the launch remain indirect assignments, not invented direct-path requests.

The schema has one important exception: inventory 31 begins with `fork-context-ref`, not a launch prompt. Its true Agent input is recovered from Coordinator main session `4ee0262c-14a8-42f5-8f7f-5e13ebb65069.jsonl:21917`, result :21919, tool ID `call_b783f361db8240139fba04bc3201ab15`; helper :2 repeats that launch. It requests a command-owned run/output directory, not an explicit Markdown self-save path. Thus 998 helpers reference Markdown in their actual launch, 43 do not. The original first-line-only schema description is superseded by this checked exception.

### Launch-path classification batches
The following canonical manifest lists every member of the direct literal Markdown self-save cohort. Every other inventory row is outside that cohort: its path references are read inputs/instructions, parent-owned returns, non-Markdown outputs or delegated/conditional stage destinations. Membership was checked against delivery wording, not inferred merely because the helper happened to create a similarly named file. The ten instruction-path false matches at 296,297,298,300,301,302,305,307,309,310 were specifically removed: their launch names an instruction `.md` for reading, not the report destination. Inventory 499's explicitly delegated merged-output destination is also outside the self-save cohort. Neither exclusion erases actual downstream file writes.

```json
{"direct_literal_md_self_save_indices":[3,4,7,9,10,11,13,14,15,19,20,21,23,24,30,32,33,34,37,38,39,40,41,51,52,53,54,55,56,57,58,59,61,62,64,65,66,67,68,70,71,72,75,77,78,79,80,82,84,93,94,98,99,101,102,114,115,116,117,118,119,121,122,123,124,125,127,130,135,136,137,138,139,141,142,143,144,145,146,147,148,152,153,154,155,156,158,159,160,161,162,163,164,166,167,171,179,180,181,183,184,191,197,200,201,205,209,210,211,212,213,214,215,218,219,220,221,222,223,224,225,236,237,238,244,245,248,249,250,251,252,253,254,255,277,282,283,284,285,286,287,288,289,290,291,292,293,294,295,318,324,340,360,369,370,371,372,373,374,375,376,377,378,379,380,407,408,410,413,414,415,417,423,424,425,426,428,444,445,448,449,451,452,454,455,456,457,460,461,462,463,468,469,470,471,472,473,474,475,476,482,483,490,491,493,494,497,498,500,501,502,506,508,509,510,511,513,521,535,536,538,539,549,559,570,571,572,576,577,578,580,581,582,583,584,586,588,591,592,595,596,597,598,599,602,603,604,605,606,607,648,649,661,663,664,665,666,667,668,669,670,671,672,673,674,675,676,677,678,679,680,683,684,685,686,687,688,689,696,698,705,707,708,709,710,711,712,713,727,728,729,731,733,735,737,740,741,742,743,747,750,751,752,753,754,755,756,757,758,759,760,761,762,763,764,765,766,767,768,771,777,782,783,784,785,787,788,789,790,791,792,793,794,795,796,797,798,800,801,802,803,808,814,815,821,822,823,824,825,826,839,840,841,844,845,846,859,869,871,872,873,874,875,876,877,878,879,880,882,883,885,886,887,888,889,890,891,892,893,894,895,896,901,908,909,913,915,916,917,918,920,921,922,923,924,925,926,929,930,931,932,934,936,937,940,941,944,945,946,949,950,951,955,956,966,967,968,969,970,978,979,980,990,991,997,998,999,1000,1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,1011,1012,1013,1015,1016,1017,1018,1019,1020,1021,1023,1031,1033,1035]}
```

The matching-operation subset contains 409 helpers. The other 43 have no direct Write/Edit to a literal requested Markdown destination. This is not 43 proved undelivered files: some returned complete text under an allowed fallback, used Bash, failed before any model/tool work, or stopped on a missing input. Partial multi-output assignments are examined below separately; matching one requested file never certifies its siblings. Paths used only in examples, forbidden-read lists and template references are not output requests.


### Additional no-direct-attempt cases

These eight helpers complete the direct no-attempt set, together with the 35 direct cases in the earlier tables. The earlier table also contains five explicitly delegated cases, which are not self-save failures. Every new case below has version **2.1.337**. The date is the launch date (UTC); statement timestamps are supplied separately where relevant. All eight parent Agent prompts lack all three searched strings. All paths start at the evidenced issue checkout, not an inferred home directory.

Additional source keys: Session 33 = issue-1162 / `2eecb0d8-01a7-43d9-9771-de0420558d76`; Session 34 = issue-1162 / `471e7b59-999f-4457-9ad2-dc3aec22906d`; Session 35 = issue-1162 / `5925e1c6-3dc5-4367-8adc-e9571a63503c`; Session 36 = issue-1162 / `852e44a1-7d75-4bbb-b4b4-4bd4689911f5`; Session 37 = issue-973 / `b3e22b33-d8f2-4d6f-82dd-67d9ae7483d7`; Session 38 = issue-973 / `e9770d8b-00b2-430b-bc00-8ac6c6001488`. The same source-file convention above applies.

| Inventory index; date UTC | Source / helper | Recorded role / actual launch type; literal model | Requested Markdown destination; outcome and exact evidence |
|---|---|---|---|
| 184; 2026-12-08 19:17:29.357 | Session 33 / aharness-review-1162-dced4c78bbe6b4af | harness-review-1162 / quality-engineer; gpt-6.1-sol | `.dev/issues/1162/verification-existing-tools-20261208-1910/runner-review.md`. Launch :1 permits return for parent persistence. Statement :315 (19:22:21.281) says report instructions prevent saving; complete review returned. Parent Agent/result :627,629; sc:test :93. No direct target operation. |
| 222; 2026-12-08 18:43:16.730 | Session 34 / averify-runner-0e62d435f7c0f19f | verify-runner / general-purpose; gpt-6.1-sol | `.dev/issues/1162/verification-20261208-1836/runner-review.md`. Launch :1 permits parent fallback. Statements :175 (18:45:37.004), :216 (18:52:27.729); body returned and sent to parent. Parent Agent/result :672,674; sc:test :80. No Write/Edit. |
| 223; 2026-12-08 19:48:44.783 | Session 35 / alauncher-independent-1162-e90f5a6ec6c43280 | launcher-independent-1162 / general-purpose; gpt-6.1-sol | `.dev/issues/1162/verification-launcher-fix-20261208-1942/runner-review.md`. Launch :1 permits parent fallback. Statement/body :339 (19:56:11.070) returns the report because of runtime report-writing instructions. Probe/evidence files are different outputs, not this report. Parent Agent/result :662,671; sc:test :93. |
| 224; 2026-12-08 22:46:28.223 | Session 36 / afinal-evidence-review-a5e85d58d4e38894 | final-evidence-review / general-purpose; gpt-6.1-sol | `.dev/issues/1162/own-environment-verification-20261208-2124/full-verification/final-review.md`. Launch :1 explicitly allows `final-review-return.txt` instead. Actual Write :64 and later Edits target that allowed text file; final :271 and follow-up :310 ask parent to refresh the Markdown copy. No Markdown target attempt, but an authorized alternate durable return, not an unexplained refusal. Parent Agent/result :1742,1744; sc:test :93. |
| 225; 2026-12-08 21:36:46.564 | Session 36 / aharness-review-1c7a5c930fad1018 | harness-review / general-purpose; gpt-6.1-sol | Same full-verification directory, `runner-review.md`. Launch :1 allows parent persistence. Statement :305 (21:41:38.738), follow-ups :319,334,366 return/send the report. Other saved probe files are not the report. Parent Agent/result :458,460; sc:test :93. |
| 1012; 2026-12-07 19:45:02.556 | Session 37 / acoverage-review973-48110257806f1a02 | coverage-review973 / requirements-analyst; gpt-6.1-sol | `.dev/issues/973/review-retry-20261207-1941/artifacts/coverage-review.md`. Launch :1; no Write/Edit and no final assistant text. Retained transcript ends with a pending API-request record :134, after user/attachment records :129-133. Interruption/incomplete retained response, not a proved refusal. Parent Agent/result :414,420; sc:reflect/protocol :166,183. |
| 1013; 2026-12-07 19:46:33.049 | Session 37 / acoverage-sonnet973-7f527cbacafd603e | coverage-sonnet973 / requirements-analyst; `<synthetic>` | Same `coverage-review.md`. Launch :1; synthetic error :30 reports HTTP 503 authentication unavailable for the requested Sonnet model. No served model or file attempt is established. Do not relabel this as a report-writing policy failure. Parent Agent/result :557,559; sc:reflect/protocol :166,183. |
| 1031; 2026-12-07 20:36:00.196 | Session 38 / a87a3ee5382b6401f | general-purpose / general-purpose; gpt-6.1-sol, then `<synthetic>` | `.dev/issues/973/review-authorized-model-20261207-2006/nested/adversarial-1/adversarial/debate/round1-advocate-2.md`. Launch :1; no Write/Edit; terminal synthetic overloaded-server error :89 after an assistant record :88. Launching **helper** `agent-a0bc4cd142f8c8863.jsonl:336`, result :338, not a main-file call. That helper's launch assigns the internal debate of an already invoked adversarial run. No separate Skill call in this nested launcher. |

The first, second, third and fifth rows add **four own no-write-statement helpers**, bringing that phrase category to **38**. The allowed `.txt` return, interrupted response and two infrastructure failures add no phrase refusal. No issue-1162 checkout file or settings were inspected or changed; the sources here are archived session transcripts only.

Two further issue-1162 phrase matches are background, not refusals: session `432c91f0-cd9f-4273-bbda-a3967db7b478`, helper `agent-a18368a6a84a90a39.jsonl:125` (2026-12-08 16:56:20.554, evidence-validator, claude-opus-5-5, 2.1.337), discusses a plan's prohibition on an incorrect write; helper `agent-a3f0b05ee0b3f5bf5.jsonl:75` (16:19:10.491, reflect-reviewer, claude-sonnet-5-5, 2.1.337), discusses scope/lifecycle restrictions. Parent launches/results :2249,2251 and :1407,1411 respectively, all three prompt flags absent. Parent reflection scope is sc:reflect. These bring background helpers to **22**, not 24 refusals or seven extra helpers: the new phrase search has seven records across six helpers.

### Per-path disposition of remaining unmatched references

The direct cohort's exact no-target-attempt index set is:

```json
[7,51,72,78,82,84,143,162,184,222,223,224,225,236,237,238,254,277,282,289,293,294,295,407,408,468,491,497,538,539,661,663,664,757,759,777,792,901,990,1012,1013,1031,1035]
```

The set includes **29 phrase-refusal overlaps** (the earlier 25 plus four), and **14 other cases**: five infrastructure/model failures (51,72,78,1013,1031), six incomplete/input/budget stops (143,289,293,294,295,1012), and three alternate-operation/path cases (224,757,759). Those outcome descriptions, not a universal refusal label, control interpretation. Categories can overlap over time; the index set is the deduplicated measure.

All unmatched literal Markdown references in the direct cohort were screened, including the **413 helper rows with at least one unmatched reference** and the **144** of those with nearby action wording. This screen deliberately includes inputs as well as outputs; it is not 413 missing reports. After reading delivery clauses and comparing every requested path, the remaining dispositions are:

- **Conditional analysis not due:** indices 13,61,130,245,498 name `analysis/analyze-<scope>.md` only if analysis runs. Their saved accuracy/summary content says current/no analysis ran. Source Write/Edit content is at helper :185,205 / :186,206; :158,178 / :159,179; :134,153 / :135,154; :123,133 / :128,133; and :152,170,177 respectively. These are not five unconditional omitted outputs. Other `analyze-<scope>.md` references were compared with actual `analyze-*.md` destinations, not required to retain the placeholder basename.
- **Optional raw copy:** index 705 permits `raw/step1-analysis.md`; absence of that optional copy is not a failed required report. Its required output is separately attempted.
- **Parent-owned change record:** indices 183 and 908 explicitly leave `fixmap.md` to the parent. Their requested plan Markdown edits have direct attempts. The parent-only sibling is not silently certified by a plan edit, nor counted as a helper omission.
- **Read input rather than third output:** index 64 edits only `merged-decision.md` and `merge-log.md`; `final-qa-report.md` is evidence to read. The ten instruction-path cases listed above likewise name a read instruction, not a save destination. Remaining unmatched source/spec/template paths, forbidden-read examples and contextual prior-run paths are read-only/context, not output assignments.
- **Partially attempted multi-output debate:** index 119, issue-1082 session `9edc2703-c09d-497e-980d-7d8516123e58`, helper `agent-a72ee8392551b3c07.jsonl`, launch :1, model claude-opus-5-5, version 2.1.337, parent Agent/result :1414,1416. Its own `adversarial/debate-transcript.md` and `invariant-probe.md` have direct operations. Round-1 A/B/C and Round-2 A/B/C are explicitly delegated advocate outputs, not additional required self-writes. Final :199 records completed Round 1 and unproduced Round 2 after budget stop. A direct save of the transcript does not certify those other paths or a completed debate.
- **Explicitly delegated destinations without direct same-path writes:** indices **91,459,499,749,781,914,1022**. Five were already listed in the earlier additional-case table. Index 91 is Coordinator session `4ee0262c-14a8-42f5-8f7f-5e13ebb65069`, helper `agent-areflect-model-debate-191b8e800d763a2a.jsonl`, 2026-12-03 18:33:44.492, role reflect-model-debate / launch debate-orchestrator, claude-opus-5-5, 2.1.289, parent Agent/result :21555,21557. Launch :1 delegates the merge to `merged-decision.md` under `.dev/issues/927/model-selection-debate-20261203-1832/result/`; final :432,450 gives the contract and completed-stage return. Index 499 is issue-603 session `1ee046c0-fe8b-487d-8c20-88168a254d6f`, helper `agent-a264065f32ee36baf.jsonl`, 2026-12-09 14:51:50.813, debate-orchestrator, gpt-6.1-sol, 2.1.337, parent Agent/result :1206,1208. Launch :1 delegates `.dev/brainstorms/20261209-specPanelDesign/adversarial/merged-output.md`; final :1934 returns contract/output paths. No parent-helper direct call to the delegated target is expected. A returned path alone is not independently verified delivery. All seven parent prompt flags are absent.
- **Conditional command-owned return:** index 43, `abrainstorm973-retry`, already listed in the phrase table, asks for `merged-requirements.md` if produced and `final-review.md` after gates. It stops before prerequisites. This is not an unconditional missing self-save. Parent Agent/result is now matched at Session 1 :21818,21820, launch type requirements-analyst; all three prompt flags absent.

On the broadest inclusive reading, **460 helpers** mention assigned direct/delegated/conditional Markdown destinations: 452 direct, seven explicitly delegated, one conditional command-owned. **52** of those have at least one such destination without a direct same-helper Write/Edit: the 43 direct no-attempt helpers, seven delegated helpers, the conditional helper and the partially attempted debate. Neither 52 nor 43 is a count of proved lost files. Optional, not-due, parent-owned and read-only references are excluded from required-output omissions, not left unclassified.

### Completed parent identity and active-command mapping

Every one of the **83 distinct helpers** in the phrase/no-attempt/delegated/partial case union now has exactly one source-proved parent Agent call/result. Full returned agent IDs are used where present. Older named-teammate results are joined by **exact promptId**, recorded helper role/name and answered tool-use ID in the same parent file; the helper's first promptId matches the launch result, and the result's sourceToolAssistantUUID matches the call record where recorded. This is not a wording-similarity match.

The formerly missing Session 1 links are: issue867 evidence review :3212,3214 (general-purpose); PR951 context :18662,18664 (Explore); brainstorm973 retry :21818,21820 (requirements-analyst); prompt provenance :30072,30074 (Explore); child-write-public-reports :36673,36680 (deep-research); claim672 accuracy :34035,34037 (issue-worker-t1); issue-report-flags :30875,30877 (issue-worker-t1). All three flags are absent except prompt-provenance, whose prompt contains `Do NOT Write` only. The original uncertainty in the earlier rows is superseded by these exact joins.

The following table supplies the active scope and actual Skill-call evidence for every case index. `parent:N` uses the main file already identified by that helper's case/session; explicitly named helper launchers are exceptions. Grouped indices share scope, not necessarily a launch or session. A skill call is recorded only when its assignment and surrounding user/launch context support that scope. Ordinary chat is not retroactively labelled with the last unrelated skill in a long Coordinator transcript.

| Case index or indices | Active command/skill or ordinary-chat scope; source evidence |
|---|---|
| 7 | Publication check under sc:pr-submit-protocol, Session 1 parent :11902; launch :11921. |
| 16,50,82,87,89,104 | Ordinary comparison/research/context requests, no contemporaneous /sc command established. Current request/launch evidence: Session 1 :29566/29577, :36660/36673, :3212, :18658/18662, :30059/30072; Session 2 :7062/7074. Older sweep/issue/recommend calls do not establish an active command here. Historical command context remains UNVERIFIED rather than inferred. |
| 43 | sc:brainstorm / sc-brainstorm-protocol, Session 1 :21785,21801; explicit retry user request :21782, launch :21818. |
| 51,72,78 | sc:issue claim/create: Session 1 :33618,33628 / launch :34035; :63042,63059 / :63268; :30670,30687,30704 / :30875 respectively. |
| 84 | sc-recommend routing of the current workflow-restoration request, Session 1 :69621,69628; launch :69693. Not an inferred earlier workflow run. |
| 91 | sc:adversarial and protocol :21436,21452; launch :21555. |
| 119 | sc:adversarial and protocol, issue-1082 parent :1187,1214, nested under brainstorm :885,904; launch :1414. |
| 143 | sc:adversarial :1471, nested under brainstorm :1200,1219; Session 29 launch :1680. |
| 162 | sc:design, Session 3 parent :2522; launch :2949. |
| 184,222,223,224,225 | sc:test, Sessions 33-36 parent :93 / :80 / :93 / :93 respectively; actual launches/results in the new-case table. |
| 188,190 | sc:reflect in issue-1162 session 432c91f0-cd9f-4273-bbda-a3967db7b478; review/validator launch :1407/:2249, results :1411/:2251. |
| 236 | sc:test, Session 4 parent :84; launch :442. |
| 237,238 | sc:document, Session 5 parent :101; launches :709,:536. |
| 254 | Independent implementation review in the current issue-313 task; sc:issue :83,102 and sc-recommend :593 are earlier routing, not proof that either remains the active command at :2027. No contemporaneous /sc invocation established. |
| 269,277 | sc:adversarial and protocol, Session 7 parent :83,101; launches :2382,:523. |
| 280 | Explicit live-once adversarial scope, Session 7 sc-adversarial-protocol :11299; launch :11490. Not the older implement/PR stages. |
| 282 | Independent scoring review during sc:implement, Session 7 :6472,6491; launch :7705. Earlier adversarial :83,101 is not called active. |
| 289,293,294,295 | Bounded native recovery, Session 30 operative user records :706,1227; no Skill calls in that parent. Launches :1321,:984,:985,:986. |
| 348 | sc:troubleshoot and protocol, Session 8 :1128,1145; launch :1325. |
| 352,353,355,356 | sc:troubleshoot and protocol, Session 8 :2817,2834; launches :3303,:3733,:4066,:3912. |
| 407,408 | Ordinary independent verification, Session 9 launches :1129,:818. Only earlier sc-recommend :63 is observed, not an active troubleshoot command. |
| 427 | sc:adversarial, Session 10 parent :2035, nested after workflow :85 and reflect :709; launch :2055. |
| 437 | sc:troubleshoot and protocol, Session 11 :96,113; launch :339. |
| 459 | sc:adversarial, Session 12 :2274, under reflect :709 / workflow :84; launch :2314. |
| 468 | sc:reflect, Session 12 :709, under workflow :84; launch :826. |
| 491,497 | sc-implement-protocol, Session 13 :79; launches :982,:844. |
| 499 | sc:adversarial, issue-603 parent :1181, under brainstorm :929,947; launch :1206. |
| 538,539 | sc:implement / protocol, Session 14 :130,141; launches :959,:1188. |
| 629,631 | sc:adversarial / protocol, Session 15 :89,100; launches :1130,:442. |
| 647 | sc:adversarial / protocol, Session 16 :78,89; launch :814. |
| 661,662,663 | sc:adversarial / protocol, Session 17 :84,95; launches :273,:395,:585. |
| 664 | sc:adversarial / protocol, Session 18 :84,95; launch :251. |
| 695 | Nested saved-card advocate assigned by `agent-arecovery-debate-e6d6745da7853236.jsonl:248`, result :254, Session 19. No Skill call in this launcher; do not invent a main-file invocation. |
| 715,719,720,721,722,723,726 | sc:troubleshoot / protocol, Session 20 :90,107; launches :824,:1807,:1808,:1661,:2589,:437,:1403. |
| 749 | sc:adversarial, Session 21 :1285, under brainstorm :1008,1027; launch :1311. |
| 757 | Nested sc-adversarial-protocol, Session 21 launching helper `agent-a266e952747295dec.jsonl:18`; its Agent/result :761,763. |
| 759 | sc:design, Session 21 :2717; launch :3056. |
| 777 | sc:implement / protocol, Session 21 :5193,5209; launch :5484. Earlier reflect :3808,3825 is not active scope. |
| 781 | sc:adversarial, Session 22 :2300, under brainstorm :1934,1953; launch :2346. |
| 792 | sc:design, Session 22 :2624; launch :2695. |
| 819 | sc:adversarial / protocol, Session 23 :143,161; launch :736. |
| 843 | sc:adversarial / protocol, Session 24 :86,104; launch :410. Blocked save 1's separate debate launch is :1000, result :1002. |
| 901 | sc:reflect, Session 25 :1075, under workflow :142,159; launch :1212. |
| 914 | sc:adversarial, Session 32 :1400, under brainstorm :1079,1098; launch :1449. |
| 958 | sc:task / protocol, Session 26 :95,114; launch :1709. |
| 990 | sc:adversarial / protocol, Session 27 :82,100; launch :1170. |
| 1012,1013 | sc:reflect / protocol, Session 37 :166,183; launches :414,:557. |
| 1022 | sc:adversarial, Session 31 :600, under brainstorm :481,499; launch :649. |
| 1031 | Internal debate assignment in Session 38, launching helper `agent-a0bc4cd142f8c8863.jsonl:1,336,338`. No Skill invocation in that launcher; active nested assignment is established, historical main /sc entry not inferred. |
| 1035 | Ordinary PR-context request, Session 28 parent :29141; launch :29168. Earlier sweep :29055,29064 is unrelated and not treated as active. |

**Parent prompt flags for the entire case union:** absent/absent/absent unless index 16 or 89 (present/absent/absent), index 104 (present/present/present), or index 352 or 353 (absent/present/absent). The flag order is `Do NOT Write`, `report-writing`, `CLAUDE_CODE_REMOVE_PROMPT_STRINGS`. These are lexical facts about the exact matched Agent prompt, not a reconstruction of hidden runtime instructions. The two actual rejected Write cases also have all three absent.

## Requested-save coverage and attempted/successful operations

- **Requested inputs are not outputs.** For example Session 24's first failing diff helper names only `inputs/step1-instructions.md` for reading. Session 26's review names `NEW/qa-review-2.md` as an already-stubbed parent-owned persistence target and forbids filesystem writes in the launch itself. Neither is an explicit first-launch instruction for that helper to save that path. This corrects the ambiguous reading of the latter row above: its no-write statement is real, but expected parent persistence is also real.
- **Attempt versus success:** both filename-policy failures have actual Write blocks and matching error results. The 25 overlapping launch-path cases have no direct Write/Edit to their target; unrelated `.txt`, JSON, YAML or script writes do not satisfy that specific target. A missing direct attempt says nothing by itself about later parent persistence, shell writes, delegated merge, shutdown or unavailable models.
- **Successful counterexamples:** 47 included helpers have successful direct Write or Edit results on paths ending `adversarial/diff-analysis.md`; 33 have a successful literal Write. Six main sessions have successful literal Writes to that suffix. The corresponding **369 unique direct file operations** all have matching results: **347 non-error results and 22 errors**. Those 22 errors are not automatically the filename-policy failure category. See the adversarial evidence below.
- **Whole-archive path coverage:** every launch and every unmatched literal reference was classified in the continuation. Of the 452 direct-assignment helpers, 409 have at least one successful Markdown operation and 43 have no Markdown Write/Edit operation. No helper in this cohort has only failed/unanswered Markdown attempts. This is an operation-level result, not certification that every requested sibling or final report section was completed. Seven alias-tool attempts in the cohort all failed and do not create extra successful writers; affected helpers also have native successful operations. One later Edit is unanswered at the cutoff: issue-376 session `b44db734-a527-4b92-a119-d0c365c7de8b`, helper `agent-ar1-retry1-v1-376-96bea3dc4f9adaab.jsonl:138`, tool ID `call_a923a9f01b864d7a95faee701784eecc`, target `adversarial/participants/round1-v1.md` under the assigned live-acceptance run. Earlier same-helper Markdown saves succeed; this unanswered later update is not counted as success or a no-attempt omission.
- **Reproducible classification index:** the cutoff-bounded, sorted 1,041-row helper inventory is retained by normal tool infrastructure in this audit session `cd8bd28d-8893-4944-b11a-d518355ebb24/tool-results/bllai0ld5.txt` under this audit's project transcript directory. Each row contains its source filename, launch, prompt, models, operations and answered tool-use IDs; the cohort/no-attempt manifests in this report identify the classified rows. The parent/source-event index is `tool-results/b92sh2zqg.txt`, exact case joins are `tool-results/b96i7tynq.txt`, and direct re-read evidence is `tool-results/bylhrmbdw.txt` in that same audit transcript directory. These are automatic tool captures, not separately authored reports. The live source transcripts, exact file IDs and cited source lines remain the evidence; index line projections are not used to replace source verification.


## Workaround mentions and evidence of application

**Eight main sessions** contain the variable name in a user prompt, a Bash command, Agent prompt or Skill arguments, dated 2026-12-04 through 2026-12-10. Counting is by distinct main transcript, not occurrences. **Two helper transcripts** also contain it in their own user-prompt records: `ahelper-supported-alternatives-d516792853fd8636` (Session 1, :186, 2026-12-04) and `aprompt-workaround-inventory-51bca00ff727ab99` (Session 2, :1, 2026-12-10). Two more helpers mention it only in search/tool-message chatter, not their own user prompt or Bash launch: `achild-write-public-reports-b7916978e37764e5` and `aprompt-probe-evidence-check-c405d737b89abe0c`. They do not add main sessions. Authored report content containing the name, search-result echoes and the present audit's own prompt were not counted as applied settings.

| Main session and project | Mention dates established | Prompt/command evidence | Application and outcome distinction |
|---|---|---|---|
| Session 1, IronClaude Coordinator | 2026-12-04 through 2026-12-10 | parent :36729,36770,36938,37532,40219,43200,46146,52203,54466,67528,67709,67765,68055,68069,68667,71152,71662,74648,76990,79397,93301 | Mix of research, user requests, process-setting-file creation and later no-extension instructions. Writes :37787,38181,67682 create per-run settings files under `.dev`, not global/project settings. Mere creation does not prove application in every launched child. |
| `90b517b1-a04d-474d-84b4-7962c2f81dae`, IronClaude Coordinator | 2026-12-10 | main :594,620,690,990,996,1063 | Audit/research/launch-request mentions. No successful prompt-setting application established by these mentions. |
| Session 2, IronClaude Coordinator | 2026-12-10 | parent :3169,3425,3580,3671,6509,7074,7571,7650,9478 | Research, inventory task and user discussion. Not itself a successful changed-setting run. |
| `770105cb-7e99-4d35-b253-2ccc932a648f`, issue-1163 | 2026-12-07 | main :13; launcher Write :285/result :289; Bash :301/result :305 | **Applied historical process setting and actual helper save established.** Launcher copies the exact single-variable non-secret settings and passes `--settings` to a headless Claude process. Retained `.dev/issues/1163/review-workaround-20261207-2030/result.json:1` reports exit 0, exact setting copy and output existence; this is not used alone as proof. Independently parsed sibling `stdout.jsonl:5` launches native Agent `saved-reviewer` (tool ID `toolu_01N4KutbmTMwH2NQBocLn9QW`); child Write :18/result :19 saves `review.md`, with that exact parent_tool_use_id. Subsequent Edits :97,147-181 have non-error matched results; Reads :178/179 and :186/187 re-read the report. Final stream result is success. Stream session f3ca17ab-d226-41d9-887c-220d10077aff, version 2.1.337. This no-session-persistence run is additional historical evidence outside the archive-file denominator, not another counted archive helper. It proves coexistence, not causal necessity/sufficiency. |
| `1d031baa-d36c-429a-9964-2a08ad5bda75`, issue-927-fresh-20261208 | 2026-12-08 | main :13 | User prompt mentions the previous setting while bounding a correction run; a mention is not application. |
| Session 16, issue-927-fresh-20261208 | 2026-12-08 | parent :13; authored report :558 | Setting-related comparison prompt. **The actual report-producer instruction Write rejection still occurs** in this run (blocked save 2). Historical task wording does not prove its effective environment; that run's applied setting is UNVERIFIED. |
| `46a42e3d-58b7-4844-a376-3b62945b9beb`, issue-927 | 2026-12-04 | main Bash :229 / result :231; Bash :346 / result :348 | **Applied process setting established:** :231 reports configured presence, runtime presence, exact match and one item, with non-error result. :348 returns the selected non-secret prompt text. Actual child persistence is separately established by `acompare-diff-4e6f6bd65f73d547.jsonl:42,45` in this same session (successful Write). This proves coexistence of the setting and a successful child save, not that removal was necessary or sufficient. |
| `769c1edc-808f-46b1-9cec-17589d3c86ee`, secondary-project Coordinator | 2026-12-07 | main :27860,27901; research tool :27945 | User/research discussion; no applied-setting or successful-workaround conclusion follows. |

**Historical issue-672 trials, independently checked from retained files, not rerun:** Session 1 :37089 authors the initial probe at `.dev/issues/672/prompt-setting-test-20261204-2110/probe.py` in the issue-672 checkout. The following historical result/stream paths are relative to that exact directory. Mock API trials are deliberately synthetic and are not counted as real model refusals, archive helpers or additional observed production blocked-save cases.

| Historical case | Result versus actual tool evidence |
|---|---|
| Original baseline | `baseline/result.json:1`: no child request, no file, exit 0. `baseline/stdout.jsonl:2-3` is a failed Agent launch. This is not a successful save despite outer exit 0. |
| Attempt 2 baseline/enabled | Both `attempt-2/{baseline,enabled}/result.json:1` report no file. Their streams have a child Write :9, failed result :12 and permission-denied event :11; the earlier parent Read :6/result :7 also fails. Parsed request-note counts are [1,1] without removal and [0,0] with it. A changed request paragraph did not make these denied saves succeed. The stream has string-valued system messages; an initial object-only parser failed and was corrected, not treated as zero evidence. |
| Attempt 2 enabled guard | `attempt-2/enabled-guard/stdout.jsonl:9,11`: attempted `REPORT.md`, rejected. Its result distinguishes guard observation from output success. Synthetic case only. |
| Attempt 3 baseline/enabled | `attempt-3/{baseline,enabled}/stdout.jsonl:2,5` matches native child launch/result; Write :6/result :8 succeeds for `diff-analysis.md` in both. Both result files :1 report file match and parent re-read confirmation. Note counts remain [1,1] versus [0,0]. A mock-issued tool call succeeds even in baseline, so this does not measure real-model compliance or establish removal as necessary. |
| Attempt 3 enabled guard | `attempt-3/enabled-guard/stdout.jsonl:6,8`: attempted `REPORT.md`, rejected; result :1 reports no file and guard observed. Paragraph removal does not remove this tested filename restriction. This is a synthetic mock case, not a third live archive rejection. |
| Actual-model live run | `live-probe.py:13-15,25-27` uses `attempt-3/enabled/settings.json` in an actual headless process; only its variable name and one-item setting shape were inspected, not copied or applied. `live/stdout.jsonl:5` launches `write-probe`, tool ID `toolu_01GZyGY6BcHZMEQozBMryGUF`; child Write :9/result :10 saves `live/diff-analysis.md`, with that exact parent_tool_use_id. Agent result :13 is non-error and the final stream result is success. `live/result.json:1` reports exit 0 and 273 saved bytes. This establishes an actual applied-setting/native-helper save in version 2.1.337, not a paired real-model no-setting comparison or a completed acceptance run. |

A further **application attempt**, distinct from proof of effective per-helper state, is established in Session 1 Bash :67709/result :67718: it verifies an exact single-variable overlay then creates a terminal running Claude with that issue-927-fresh overlay. The non-error result reports the terminal running. The issue-927-fresh parent session's task wording and later blocked instruction-file Write do not by themselves prove what each child request inherited, so effective child removal in blocked save 2 remains UNVERIFIED. Other name-only mention/recordkeeping lines do not establish additional applications.

The variable is absent from the current examined settings/environment; that does not contradict these historical per-process applications. **No trial, model request, setting removal or workaround was executed by this audit.** The three real setting-associated persistence examples (issue-672 live, issue-927 process check plus child save, issue-1163 streamed native review) demonstrate coexistence; they do not establish a universal remedy, necessity, sufficiency or permission to bypass governing instructions.


## Adversarial and debate comparison

**Direct successful saves to paths ending `adversarial/diff-analysis.md`: six main sessions and 47 helper transcripts using Write or Edit. The literal Write-only comparison is six main sessions and 33 helper transcripts.** All **369** distinct operation IDs were joined to results in their actual source file; **347 succeeded and 22 failed**, with zero unmatched. The split is 26 main operations (all successful) and 343 helper operations (321 successful, 22 failed). Every counted main/helper writer has at least one non-error same-path result. A successful header stub is a successful file save, not proof of completed analytical content. Shell-generated files are outside this particular direct-tool count.

The six main writers are sessions `9edc2703-c09d-497e-980d-7d8516123e58` (issue-1082, Write/result :1328,1331), `64ec1221-5f45-4975-94b2-fa854f342558` (Session 7, :971,974), `dca4a869-f37c-4c84-aabf-3453aca78fb3` (issue-927-fresh-20261208, :453,460), `2e6d62c9-8787-4379-b3d2-a4372192e5a9` (Session 17, :258,262), `42a43726-57c5-4e29-8477-9a574084e465` (issue-973-fresh-20261208, :400,404), and `53561135-1c80-4d88-adff-d60133f3f17d` (issue-973, :311,318). These are main-file citations under the privacy-safe project convention, not helper counts rolled into their parent.

Successful helper examples showing distinct mechanisms and dates:

| Helper source | Actual operation/result | What is established |
|---|---|---|
| issue-540-resume-marker / `5e539602-cf7c-444a-893a-9f7d1649571b/subagents/agent-a854b8571975d0256.jsonl:68,71` | Edit / non-error result, 2026-11-26 | Helper populated an existing diff report. |
| issue-973 / `53561135-1c80-4d88-adff-d60133f3f17d/subagents/agent-adraft-diff-6496dc9eb7a9c1de.jsonl:109,112` | Edit / non-error result, 2026-12-03 | Helper report writing predates the demonstrated setting-applied run. This does not establish its effective prompt. |
| issue-927 / `46a42e3d-58b7-4844-a376-3b62945b9beb/subagents/agent-acompare-diff-4e6f6bd65f73d547.jsonl:42,45` | Write / non-error result, 2026-12-04 | Real child save in a setting-applied parent session, separately evidenced above. |
| Session 16 / `acomparison-diff-0b7eed7a1ed47fb6.jsonl:65,68` | Write / non-error result, 2026-12-08 | A helper saved the analysis in the same run where another helper later received blocked save 2. A run is not uniformly unable to save Markdown. |
| Session 24 / `acomparison-diff-retry-06d718abfcbb1b8c.jsonl:61,64` | Write / non-error result, 2026-12-08 | Replacement helper actually saved the diff after the earlier helper's no-attempt refusal. No inference is made that replacement bypass is generally authorized. |

The two additional whole-archive successful helper writers are both in issue-1162 session `432c91f0-cd9f-4273-bbda-a3967db7b478`: `agent-a1204d1f3a8da12d8.jsonl:324,327` (Write/result, `toolu_017AxiLHaJuKQFsKVun2Xptm`) and `agent-ab491b8ec9883e652.jsonl:168,171` (Write/result, `toolu_019jmR9AUFXjak92vkXCmF1j`). They save the same nested reflection/adversarial `diff-analysis.md` destination with non-error results. Their inclusion changes the earlier 31/45 helper comparison to **33/47**, not the main-session count.

**Debate orchestrator launches:** **44** actual `Agent` tool calls request `subagent_type=debate-orchestrator` in **38** distinct main-session contexts; all 44 have returned helper identity results matched by tool ID in the launching file. The added issue-1162 call is session `432c91f0-cd9f-4273-bbda-a3967db7b478.jsonl:1718`, result :1720, tool ID `call_12a8aee14a5a4884b3c1cf6792181e96`, returned helper `a1204d1f3a8da12d8`. Its prompt has none of the three compared report basenames. Nested-launch files are normalized to their enclosing main session only for this session count, not to assume who issued a particular launch. No failed/missing launch result is silently counted as a successful launch.

Five launch prompts literally mention at least one of the three baseline report basenames. Reading their relevant clauses leaves **four actual output assignments** and **one read-only input reference**, across four and one sessions respectively:

| Project/session and launch line | Actual request |
|---|---|
| Session 29 parent :1680 | Save `D/debate-transcript.md` and `D/base-selection.md` among other stage outputs. D is the explicitly defined `.dev/brainstorms/20261209T160141Z-pr-push-open/adversarial/adversarial`. |
| issue-1082 / `9edc2703-c09d-497e-980d-7d8516123e58.jsonl:1414` | Write `debate-transcript.md` under the already assigned artifact directory; not a read-only example. |
| issue-927 / `46a42e3d-58b7-4844-a376-3b62945b9beb.jsonl:659` | Write `base-selection.md` incrementally. |
| issue-973 / `53561135-1c80-4d88-adff-d60133f3f17d.jsonl:608` | Read and populate the existing `base-selection.md` skeleton. |
| Session 7 parent :4241 | `base-selection.md` is an already populated input to plan work; **not** a request to write it. |

No debate-orchestrator launch explicitly requests the exact basename `review.md` in these five hits. This is a literal-first-launch comparison; further output names inside saved briefs and later follow-up messages are not included in the four. Clays supplied zero such requested-path launches, whereas these four locally evidenced assignments are nonzero.


## Comparison paragraph

This smaller, differently bounded archive shows two actual name-associated Write rejections on 2026-12-08, both targeting `report-producer-instructions.md`, versus Clays 14 blocked saves beginning 2026-11-19; it also contains **38 helpers explicitly stating that instructions prevent their own report writes**, versus no reported baseline phrase matches. These are distinct observed mechanisms: an answered tool rejects a save in the first category; in the second the helper stops or returns text without attempting that report, sometimes under an explicitly permitted parent-persistence fallback. The whole-launch classification finds **452 direct literal Markdown self-save/edit assignments and 43 with no direct Markdown Write/Edit**, but infrastructure/input/budget failures and alternate persistence prevent interpreting 43 as lost files or policy refusals. Successful counterexamples are substantial: **33 helpers** have successful literal Writes to `adversarial/diff-analysis.md`, including a diff writer in the same session as a later rejected `report`-prefixed instruction file. Four debate-orchestrator launch prompts explicitly assign the compared report paths, unlike the supplied zero baseline. The current setup adds an Orca SubagentStart dispatcher to the two hooks listed for Clays, and the archive spans several older Claude Code versions; neither difference is demonstrated to cause a failure. Applied process-specific prompt-removal settings and successful native helper saves coexist in three independently checked historical runs, while current examined settings lack that variable. That coexistence does not prove a universal repair, universal injected prompt, model-specific cause or complete end-to-end missing-file rate. This audit used no workaround and proposes no fixes.


## Verification limits

1. **End-to-end outcome is not the launch-path measure.** All 1,041 launches are classified, and literal requested paths are compared with actual attempts/results. The direct cohort, no-attempt set and delegated/conditional/partial cases are explicitly enumerated. This does not certify every final report body, expand every externally saved instruction brief into the first-launch denominator, or prove whether every fallback reached its final parent-owned file. End-to-end lost-file rate remains UNVERIFIED; the baseline supplies no equivalent exhaustive rate. Neither workspace is assigned an invented zero.
2. **Active command versus historical context.** All 83 case helpers now have exactly matched parent launches and three-string flags. The command table establishes the contemporary scope where supported, labels ordinary chat where that is what the source shows, and leaves historical /sc entry UNVERIFIED for nested assignments or context-only investigations without a contemporaneous invocation. It does not substitute the last unrelated old skill for evidence of the active command.
3. **All-tool error false positive.** Across all included main/helper transcripts, the broader signature-family search produces five raw `is_error=true` records with three unique IDs: four records/two IDs contain the full actual helper Write error; the fifth matches only the shorter signature fragment inside a Bash/Orca launch failure in Coordinator session `90b517b1-a04d-474d-84b4-7962c2f81dae.jsonl:1072`, answered by the Bash call at :1063. Its error object embeds the audit prompt, which itself contains the signature. It is not a third blocked save. Non-error tool results that merely contain a quoted prior failure are also excluded.
4. **Search and schema recovery.** Initial exploratory jq projections lost their root object or referenced a field after entering a string scope; they failed and were rerun with the record explicitly bound. An initial file-count regex also counted helpers as main files; final counts instead use exact project-relative component depth. An initial Write-success loop omitted its explicit transcript filename and consumed the path-list input; its zero output was invalid and discarded, then rerun with explicit filenames, yielding six main and 31 helper successful literal writers. No result from those failed projections is treated as negative evidence. The archive is live, not a frozen snapshot; counts describe the scan performed during this audit, not an immutable historical export.
5. **No universal-policy or causal experiment.** Assistant assertions describe their own restrictions but do not expose every system/developer instruction. This audit did not inspect every assembled request or reverse engineer the full filename guard. The two matched rejection paths support a name-associated restriction in those cases, not a proof of every case/case-folding/new-file condition described in the user-supplied background. No paid run, live-model probe, setting removal, policy workaround, tests or extra session/worktree was used.
6. **Artifact and channel limits.** Direct Write/Edit evidence is not an exhaustive filesystem-writer detector: Bash, tool wrappers, delegated children and parent persistence can save files too. Successful tool completion proves that operation, not full report acceptance. Alternate-channel outcomes remain UNVERIFIED where not independently matched. Historical issue-1163 and issue-672 outcomes are independently matched to saved stream calls/results, with synthetic trials kept separate from actual-model runs. No paired real-model experiment establishes that prompt removal is necessary or sufficient. Other helpers' summaries are not substituted for source evidence.
7. **Read-only and publication boundary.** The only authored file is this report. No settings, hooks, source, task package, transcript or evidence file was modified; existing issue-1162 worktree contents were not read. Normal tool infrastructure retains tool-result captures automatically; no audit script, scratch capture or sidecar report was authored. The report's first attempted Edit encountered the ordinary freshness hook because a newly Written stub had not yet been Read; after one Read the Edit succeeded. That top-level freshness check is not the helper report-filename error under investigation.
8. **Review status.** This is the producing top-level session's evidence audit and mechanical checks only. No independent reviewer was launched, as explicitly prohibited. It is not represented as independently reviewed. Launch classification and source parent mapping are complete within the stated archive boundary; the specific outcome/causal limits above are not represented as resolved. No fixes are proposed.
