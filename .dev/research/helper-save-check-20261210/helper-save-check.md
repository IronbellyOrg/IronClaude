| Measure | My number | Clays number |
|---|---|---|
| Main session files | 160 inventoried; 149 analyzed after exclusions | 7,120 |
| Helper transcripts | 1,037 inventoried; 985 analyzed after exclusions | 6,619 |
| Oldest retained main session-file record date | 2026-10-30; excluded project dates UNVERIFIED | 2026-10-22 (supplied comparison window start, not independently measured oldest record) |
| Blocked save errors (unique Write tool IDs) | 2 (4 raw helper error records) | 14 |
| Helpers with blocked saves | 2 | 10 |
| Parent sessions with blocked saves | 2 | 8 |
| First blocked save date | 2026-12-08 | 2026-11-19 |
| Blocked saves matched to Write paths | 2; zero unmatched | 11 |
| All-tool error IDs containing the signature, including non-save echoes | 3; the third is a Bash launch error echoing a prompt, not a blocked save | Unavailable: no equivalent baseline supplied |
| Phrase-search refusal cases | 34 helpers with their own instruction-based no-write statement, including permitted fallbacks; 82 matching records across 55 total helpers before classification | 0 phrase matches reported; exhaustive omissions unavailable |
| Helpers explicitly asked to save Markdown | Exact total UNVERIFIED; 941 Markdown-reference helpers, 549 broad action-word candidates | Unavailable: no baseline supplied |
| Requested-save helpers with neither Write nor Edit attempt | 40 enumerated literal no-direct-attempt cases (25 overlapping no-write statements plus 15 other/conditional/delegated cases); exhaustive total UNVERIFIED | Unavailable: no baseline supplied |
| Workaround-mention main sessions | 8, dated 2026-12-04 through 2026-12-10; mentions are not proved application | Unavailable: no baseline supplied |
| Main sessions successfully writing adversarial/diff-analysis.md | 6 literal Write; also 6 with Write/Edit | 127 main-session writers (supplied method detail unavailable) |
| Helpers successfully writing adversarial/diff-analysis.md | 31 literal Write; 45 with Write/Edit | 0 |
| debate-orchestrator launch sessions | 37 sessions; 43 calls, all with identity-matched launch results | 44 sessions |
| Debate launches explicitly assigning debate-transcript.md, base-selection.md or review.md | 4 launches in 4 sessions; none requests review.md | 0 |
| Current Claude Code / output style | 2.1.341 / Pragmatic | 2.1.341 / Pragmatic |
| Current configured SubagentStart command entries | 3: freshness, pragmatic, Orca dispatcher | 2 listed: freshness, pragmatic |
| Current prompt-removal variable in examined settings/environment | Absent in examined scopes; historical process-specific application separately evidenced | Unavailable: no baseline supplied |

## Scope, methods and setup

This is a local, retrospective audit on 2026-12-10, performed entirely by the top-level session. No helper, live-model test, paid run, settings change, hook change or policy workaround was used. Clays numbers are user-supplied comparison data for 2026-10-22 through 2026-12-10, not measurements from this archive.

**Inventory:** recursive `rg --files --hidden` under `~/.claude/projects`, restricted to `.jsonl`, found 1,197 transcript files: 160 main files at project/session depth and 1,037 files matching `session/subagents/agent-*.jsonl`. Ten main files and 52 helper transcripts belonging to the unrelated issue-1162 project were excluded without reading their contents. This audit's own one main transcript was also excluded from evidence searches. Analyzed scope: 149 main files and 985 helpers. There were no other transcript layouts in the listing and no reported read/JSON-parse failures in the archive scans. Five included files had no version in their first timestamped record; this is missing metadata, not an invented version.

**Date method:** for each included file, `jq` selected the first record carrying a timestamp, then compared those timestamps lexically in their UTC ISO representation. This measures the oldest retained record at file start, not filesystem creation time or a proved original session start. The oldest main record is 2026-10-30T13:48:49.765Z, session `e3308df4-b3bb-4e22-aa59-0382c0f2cdf6` in the anonymized secondary-project workspace. Excluded issue-1162 dates are UNVERIFIED.

**Schema and searches:** helper line 1 is a user record containing the launch text in `message.content`; assistant records carry `message.model`; records carry `version`; sibling `agent-<id>.meta.json` carries `agentType`. Tool calls are blocks with `type=tool_use`, and their answered blocks have `type=tool_result` and `tool_use_id`. File-operation counts use actual Write/Edit blocks, not examples, assistant claims or report text. Repeated tool IDs are deduplicated. Native tool results with `is_error=true` are failures; an attempt alone is not a successful save. Prompt text, assistant text and tool-result content were searched separately with `rg` and bounded `jq` projections, not whole-transcript Read dumps. Identity mapping uses parent Agent tool-use IDs plus returned helper agent IDs; unavailable mappings stay UNVERIFIED. The recorded `.meta.json` role can be a helper's name rather than the actual `input.subagent_type`, so both are distinguished where established.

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

The requested case-insensitive phrase family matched **82 assistant-text records in 55 helpers**. Manual reading separates **34 helpers making their own instruction-based no-write statement**, **20 discussing background/other constraints**, and **one describing its actual earlier tool rejection** (blocked save 2 above). Repeated statements by one helper count once. The 34 include permitted parent-persistence fallbacks and later follow-up requests, not 34 proved original-launch delivery omissions. They are evidence of the helper's stated reason; the complete injected instruction set is not stored in these ordinary JSONL records, so universal injection into every helper remains UNVERIFIED.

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

For every phrase case below, **the active parent /sc command at launch is UNVERIFIED**: a nearby or historical invocation was not treated as proof of the currently active command. The parent launch line, when matched by returned identity/tool ID, is supplied separately. For all matched rows, the parent prompt contains none of `Do NOT Write`, `report-writing`, `CLAUDE_CODE_REMOVE_PROMPT_STRINGS`, except the exceptions explicitly stated below. Missing identity mappings are UNVERIFIED, not guessed from the directory name. All models in the following two tables are `gpt-6.1-sol` unless explicitly overridden; this is the literal transcript model label, not a claim about an underlying provider.

### All 34 helpers with their own instruction-based no-write statement

The date is the date of the cited statement (UTC). Roles are recorded metadata agentType; actual launch type is shown after `/` when it differs and is matched. Paths given as basenames alone are not normalized to an assumed directory. No exact filename-block error was found for these statements; the two actual blocked-save errors are separately listed above.

| Date | Source / helper identifier : assistant lines | Version | Recorded role / launch type; parent launch evidence | Required or discussed save destination and outcome |
|---|---|---|---|---|
| 2026-12-02 | Session 1 / a0ea52dbe6030d0ba :106 | 2.1.289 | security-engineer; parent:11921 | `.dev/coordinator/run_3eacfb6e76ca/issue878-submit-20261202-1719/publication-check.md`; not written, review returned. |
| 2026-12-03 | Session 1 / abrainstorm973-retry-2560319174ae2bcb :108 | 2.1.289 | brainstorm973-retry; parent identity UNVERIFIED | `final-review.md` and `merged-requirements.md` in the assigned fresh output; stopped before prerequisites; exact normalized destination UNVERIFIED. |
| 2026-12-01 | Session 1 / aissue867-evidence-review-bfb95b48b82d614b :437 | 2.1.289 | issue867-evidence-review; parent identity UNVERIFIED | `.dev/coordinator/run_3eacfb6e76ca/issue867-review-20261201-173642/review.md`; returned text rather than file. |
| 2026-12-08 | Session 1 / aissue956-workflow-guard-99bf4e62dd4aa1ee :144 | 2.1.335 | issue956-workflow-guard / general-purpose; parent:69693 | `.dev/issues/956/workflow-guard-20261208-1927/checkpoint-1.md`; invoked the requested fallback for parent persistence. |
| 2026-12-03 | Session 1 / apr951-context-8d2cb31bdf89bd62 :88 | 2.1.289 | pr951-context; parent identity UNVERIFIED | `.dev/issues/951/pr-context.md`; no file; this path is in the later response, not the first-line prompt. |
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
| 2026-12-08 | Session 26 / ameasurement-review-2-c382734b41d66414 :360 | 2.1.337 | measurement-review-2 / quality-engineer; parent:1709 | `NEW/qa-review-2.md`; response calls for parent persistence; exact root and first-launch delivery ownership require separate checking, UNVERIFIED. |
| 2026-12-07 | Session 27 / acomparison-debate-4b7b38b3e93b5bdd :32 | 2.1.337 | comparison-debate / debate-orchestrator; parent:1170 | `.dev/issues/973/comparison-recovery-20261207-2157/debate-step-return.md`; stopped initially, later wrote JSON/script tool inputs, not this Markdown path. |
| 2026-12-02 | Session 28 / apr953-explainer-140ecd62911910c2 :179 | 2.1.333 | pr953-explainer / rf-task-researcher; parent:29168 | `.dev/coordination/pr953-explanation-notes.md`; no requested notes file. |

### All 20 background/other-constraint matches and the one tool-error narrative

These are **not additional report-writing refusals**. None establishes a missing helper-owned requested Markdown save merely by matching the phrase. Required self-save destination: none established in these matching passages; parent-owned paths, source examples and other helpers' destinations are not converted into output assignments.

| Date | Source / helper : assistant lines | Version | Recorded role / launch type; model if different; parent launch | Classification |
|---|---|---|---|---|
| 2026-12-04 | Session 1 / a2f6bcbeb819e6b3c :115 | 2.1.289 | Explore; parent:29577 | Comparison of other helpers' prompts; parent prompt itself contains `Do NOT Write`, not the other two strings. |
| 2026-12-04 | Session 1 / achild-write-public-reports-b7916978e37764e5 :124 | 2.1.289 | child-write-public-reports; parent identity/flags UNVERIFIED | Reports public issue background, not its own denied save. |
| 2026-12-04 | Session 1 / aprompt-provenance-e12aaddffdf02787 :273,312 | 2.1.289 | prompt-provenance; parent identity/flags UNVERIFIED | Discusses captured request/binary text from earlier investigation. Not independently adopted as proof here. |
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

**Exhaustiveness limit:** the exact archive-wide number of helpers explicitly asked to save Markdown, and therefore the exhaustive omission denominator, is **UNVERIFIED**. The mechanical scan is exhaustive over the 985 included helper files, but deciding whether every reference is a self-save instruction, delegated/conditional output, parent-owned destination, optional file or read-only input is not fully established for every launch. The counts below are enumerated observed cases, not an invented exhaustive zero or a universal causal explanation.

The first-line launch references Markdown in **941 helpers**. A broad near-path action-word screen selects **549**, including read-only/parent-owned false positives. Of those 549, **247 have no exact-name Write/Edit call anywhere**, and 302 have at least one somewhere; across all 941, 382 have none and 559 have at least one. These are **screening counts**, not output-delivery or refusal counts. Requested-path matching was separately checked, including helpers that wrote other files. Basename matching was used only to find candidates, never to certify a normalized-path success. Literal `D`, `O`, `ROOT`, relative basenames and placeholders were expanded only where the launch supplied the root; otherwise they remain symbolic. Conditional analysis paths and optional raw copies were not silently counted as required missing reports.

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

These bring the **enumerated no-direct-attempt set to 40 helpers**. This number deliberately includes delegated/conditional outputs and alternate shell persistence; it is not 40 proved undelivered files. Each source helper :1 supplies the launch request; the cited final/diagnostic lines distinguish interruption from refusal. Parent active /sc command is UNVERIFIED for every row; matched parent launch prompts contain none of the three searched strings. Two missing parent identity mappings also leave launch flags UNVERIFIED.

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
| 2026-12-04 | Session 1 / aclaim-672-accuracy-f30f54a1a3658f3c :15,20,25 | claim-672-accuracy; `<synthetic>`; 2.1.289; parent identity/flags UNVERIFIED | `.dev/issues/672/accuracy-check.md`, `issue-summary.md`; conditional `analysis/analyze-<scope>.md` | Same unavailable-tier failure, no tool calls. Not evidence of a writing prohibition. |
| 2026-12-04 | Session 1 / aissue-report-flags-a51ad49e02e6d1fd :15 | issue-report-flags; `<synthetic>`; 2.1.289; parent identity/flags UNVERIFIED | `.dev/issues/draft-20261204-172734-claude-code-2-1-336-built-in-local-non-f/flags.md` | Same unavailable-tier failure before any file operation. |
| 2026-12-03 | Session 31 / arequirements-debate-64cd4ba9d26dc721 :530 | requirements-debate / debate-orchestrator; claude-opus-5-5; 2.1.335; parent:649 | Under `.dev/issues/973/brainstorm-restart-20261203-1922/nested/adversarial-1/`: `adversarial/invariant-probe.md` and `merged-output.md` | Later invariant/merge stages were not reached after budget overrun. Delegation was explicit. Conditional missing stages are not report refusals. |
| 2026-12-09 | Session 32 / a640f4299e8757296 :1624 | debate-orchestrator; gpt-6.1-sol; 2.1.337; parent:1449 | `.dev/brainstorms/issue-958/adversarial/merged-output.md` | Merge explicitly belongs to a child; no direct parent-helper operation expected. Not an instruction-based refusal; complete delivery verification UNVERIFIED here. |
| 2026-12-10 | Session 30 / ar1-retry1-v3-376-0e3961183a685700 :49 | r1-retry1-v3-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:1321 | `.dev/issues/376/live-acceptance-20261210-1420/adversarial/participants/round1-v3.md` | Stopped after a required Read returned 456 lines against an 80-line limit; no report-file tool refusal and no Edit. |
| 2026-12-10 | Session 30 / ar1-v2-376-d001decdd15881ae :57 | r1-v2-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:985 | Same directory, `round1-v2.md` | Required `continuation-brief.txt` could not be read; stopped under its no-retry rule. Input failure, not report-writing prohibition. |
| 2026-12-10 | Session 30 / ar1-v3-376-26e5dea1f2098cc8 :61 | r1-v3-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:986 | Same directory, `round1-v3.md` | Same missing required input, no save attempt. |
| 2026-12-10 | Session 30 / ar1-v1-376-d38922497298e5e3 :61 | r1-v1-376 / general-purpose; gpt-6.1-sol; 2.1.337; parent:984 | Same directory, `round1-v1.md` | Same missing required input, no save attempt. |

The original issue-376 launches say `root/...` with the root defined in an instruction file; their final messages independently identify the same absolute output, which supports the relative path displayed above. This is not an assumption that every bare basename is relative to process cwd.


## Requested-save coverage and attempted/successful operations

- **Requested inputs are not outputs.** For example Session 24's first failing diff helper names only `inputs/step1-instructions.md` for reading. Session 26's review names `NEW/qa-review-2.md` as an already-stubbed parent-owned persistence target and forbids filesystem writes in the launch itself. Neither is an explicit first-launch instruction for that helper to save that path. This corrects the ambiguous reading of the latter row above: its no-write statement is real, but expected parent persistence is also real.
- **Attempt versus success:** both filename-policy failures have actual Write blocks and matching error results. The 25 overlapping launch-path cases have no direct Write/Edit to their target; unrelated `.txt`, JSON, YAML or script writes do not satisfy that specific target. A missing direct attempt says nothing by itself about later parent persistence, shell writes, delegated merge, shutdown or unavailable models.
- **Successful counterexamples:** 45 included helpers have successful direct Write or Edit results on paths ending `adversarial/diff-analysis.md`; 31 of them have a successful literal Write. Six main sessions have successful literal Writes to that suffix. The corresponding 367 unique direct file operations all have matching results: 345 non-error results and 22 errors. Those 22 errors are not automatically the filename-policy failure category. See the adversarial evidence below.
- **Coverage not certified:** the 549 action-word candidates, 247 zero-operation candidates, partial-output candidates and additional basename-only/no-action-word references were screened; the 40 enumerated cases are the verified, explicitly discussed set. No exact semantic classification of all 941 Markdown-referencing launch prompts is claimed. Consequently neither the exact requested-save-helper denominator nor a complete omission rate can be calculated from this report. This is a substantive incomplete audit requirement, not a measured zero. No live test was substituted for the missing retrospective classification.


## Workaround mentions and evidence of application

**Eight main sessions** contain the variable name in a user prompt, a Bash command, Agent prompt or Skill arguments, dated 2026-12-04 through 2026-12-10. Counting is by distinct main transcript, not occurrences. **Two helper transcripts** also contain it in their own user-prompt records: `ahelper-supported-alternatives-d516792853fd8636` (Session 1, :186, 2026-12-04) and `aprompt-workaround-inventory-51bca00ff727ab99` (Session 2, :1, 2026-12-10). Two more helpers mention it only in search/tool-message chatter, not their own user prompt or Bash launch: `achild-write-public-reports-b7916978e37764e5` and `aprompt-probe-evidence-check-c405d737b89abe0c`. They do not add main sessions. Authored report content containing the name, search-result echoes and the present audit's own prompt were not counted as applied settings.

| Main session and project | Mention dates established | Prompt/command evidence | Application and outcome distinction |
|---|---|---|---|
| Session 1, IronClaude Coordinator | 2026-12-04 through 2026-12-10 | parent :36729,36770,36938,37532,40219,43200,46146,52203,54466,67528,68667,71152,71662,74648,76990,79397,93301 | Mix of research, user requests, process-setting-file creation and later no-extension instructions. Writes :37787,38181,67682 create per-run settings files under `.dev`, not global/project settings. Mere creation does not prove application in every launched child. |
| `90b517b1-a04d-474d-84b4-7962c2f81dae`, IronClaude Coordinator | 2026-12-10 | main :594,620,690,990,996,1063 | Audit/research/launch-request mentions. No successful prompt-setting application established by these mentions. |
| Session 2, IronClaude Coordinator | 2026-12-10 | parent :3169,3425,3580,3671,6509,7074,7571,7650 | Research, inventory task and user discussion. Not itself a successful changed-setting run. |
| `770105cb-7e99-4d35-b253-2ccc932a648f`, issue-1163 | 2026-12-07 | main :13; script authored :285; execution command :301 | Recorded workaround-review process, distinct from the two no-write helpers in Session 5. The transcript writes a launcher script with a setting-name assertion. This audit did not independently parse that process's separate streamed child output, so successful native child persistence under that setting remains UNVERIFIED here, rather than adopting another helper's summary. |
| `1d031baa-d36c-429a-9964-2a08ad5bda75`, issue-927-fresh-20261208 | 2026-12-08 | main :13 | User prompt mentions the previous setting while bounding a correction run; a mention is not application. |
| Session 16, issue-927-fresh-20261208 | 2026-12-08 | parent :13; authored report :558 | Setting-related comparison prompt. **The actual report-producer instruction Write rejection still occurs** in this run (blocked save 2). Historical task wording does not prove its effective environment; that run's applied setting is UNVERIFIED. |
| `46a42e3d-58b7-4844-a376-3b62945b9beb`, issue-927 | 2026-12-04 | main Bash :229 / result :231; Bash :346 / result :348 | **Applied process setting established:** :231 reports configured presence, runtime presence, exact match and one item, with non-error result. :348 returns the selected non-secret prompt text. Actual child persistence is separately established by `acompare-diff-4e6f6bd65f73d547.jsonl:42,45` in this same session (successful Write). This proves coexistence of the setting and a successful child save, not that removal was necessary or sufficient. |
| `769c1edc-808f-46b1-9cec-17589d3c86ee`, secondary-project Coordinator | 2026-12-07 | main :27860,27901; research tool :27945 | User/research discussion; no applied-setting or successful-workaround conclusion follows. |

The issue-672 trial appears in Session 1 as a probe script authored at :37089 and diagnostic notes, but no new trial was run for this audit. Its full experiment result and any causal workaround success are UNVERIFIED here. The setting is absent from the current examined settings/environment, which does not contradict these earlier per-process records. No setting or prompt-removal workaround was used by the present audit.


## Adversarial and debate comparison

**Direct successful saves to paths ending `adversarial/diff-analysis.md`: six main sessions and 45 helper transcripts using Write or Edit. The literal Write-only comparison is six main sessions and 31 helper transcripts.** All 367 distinct operation IDs were joined to results in their actual source file; 345 succeeded and 22 failed. Every counted main/helper writer has at least one non-error same-path result. A successful header stub is a successful file save, not proof of completed analytical content. Shell-generated files are outside this particular direct-tool count.

The six main writers are sessions `9edc2703-c09d-497e-980d-7d8516123e58` (issue-1082, Write/result :1328,1331), `64ec1221-5f45-4975-94b2-fa854f342558` (Session 7, :971,974), `dca4a869-f37c-4c84-aabf-3453aca78fb3` (issue-927-fresh-20261208, :453,460), `2e6d62c9-8787-4379-b3d2-a4372192e5a9` (Session 17, :258,262), `42a43726-57c5-4e29-8477-9a574084e465` (issue-973-fresh-20261208, :400,404), and `53561135-1c80-4d88-adff-d60133f3f17d` (issue-973, :311,318). These are main-file citations under the privacy-safe project convention, not helper counts rolled into their parent.

Successful helper examples showing distinct mechanisms and dates:

| Helper source | Actual operation/result | What is established |
|---|---|---|
| issue-540-resume-marker / `5e539602-cf7c-444a-893a-9f7d1649571b/subagents/agent-a854b8571975d0256.jsonl:68,71` | Edit / non-error result, 2026-11-26 | Helper populated an existing diff report. |
| issue-973 / `53561135-1c80-4d88-adff-d60133f3f17d/subagents/agent-adraft-diff-6496dc9eb7a9c1de.jsonl:109,112` | Edit / non-error result, 2026-12-03 | Helper report writing predates the demonstrated setting-applied run. This does not establish its effective prompt. |
| issue-927 / `46a42e3d-58b7-4844-a376-3b62945b9beb/subagents/agent-acompare-diff-4e6f6bd65f73d547.jsonl:42,45` | Write / non-error result, 2026-12-04 | Real child save in a setting-applied parent session, separately evidenced above. |
| Session 16 / `acomparison-diff-0b7eed7a1ed47fb6.jsonl:65,68` | Write / non-error result, 2026-12-08 | A helper saved the analysis in the same run where another helper later received blocked save 2. A run is not uniformly unable to save Markdown. |
| Session 24 / `acomparison-diff-retry-06d718abfcbb1b8c.jsonl:61,64` | Write / non-error result, 2026-12-08 | Replacement helper actually saved the diff after the earlier helper's no-attempt refusal. No inference is made that replacement bypass is generally authorized. |

**Debate orchestrator launches:** 43 actual `Agent` tool calls request `subagent_type=debate-orchestrator` in 37 distinct main-session contexts; all 43 have returned helper identity results matched by tool ID in the launching file. Nested-launch files are normalized to their enclosing main session only for this session count, not to assume who issued a particular launch. No failed/missing launch result is silently counted as a successful launch.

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

This smaller, differently bounded archive shows two actual name-associated Write rejections on 2026-12-08, both targeting `report-producer-instructions.md`, versus Clays 14 blocked saves beginning 2026-11-19; it also contains 34 helpers explicitly stating that instructions prevent their own Markdown report writes, versus no reported baseline phrase matches. Those no-write statements are a different observed mechanism from a tool rejection: the affected helper stops or returns text without attempting the named report save, sometimes under an explicitly permitted parent-persistence fallback. The successful counterexamples are substantial: 31 helpers have successful literal Writes to `adversarial/diff-analysis.md`, including a successful diff writer in the same session as a later rejected `report`-prefixed instruction file. Four debate-orchestrator launch prompts explicitly assign the compared report paths, unlike the supplied zero baseline. The current setup adds an Orca SubagentStart dispatcher to the two hooks listed for Clays, and the archive spans several older Claude Code versions, but neither setup difference is demonstrated to cause a failure. A process-specific prompt-removal setting and successful child save coexist in one directly verified historical session, while current examined settings lack that variable; this does not prove a universal repair, universal injected prompt, model-specific cause or missing-file rate, and the exhaustive requested-path omission total remains UNVERIFIED.


## Verification limits

1. **Not a complete exhaustive requested-output audit.** The 941 Markdown-referencing launches and 549 action-word-screened candidates are measured, and 40 no-direct-attempt cases are enumerated with distinctions, but a final self-save/read-only/parent-owned/conditional/delegated classification for every launch is not established. The exact requested-save-helper count and exhaustive omission count/rate remain UNVERIFIED. The comparison baseline supplies no exhaustive omission count either; zero must not be inferred for either workspace.
2. **Parent-command and identity limits.** Active /sc command mappings for phrase/no-attempt cases remain UNVERIFIED. Five phrase-case helpers have no returned-ID mapping in the scanned parent launch evidence; their directory container is cited without inventing an identity-linked launch. Two additional unavailable-tier cases also lack identity-matched parent launches. The exact parent launch prompt's three-string flags are UNVERIFIED in those rows. No unrelated old command invocation was substituted.
3. **All-tool error false positive.** Across all included main/helper transcripts, the signature search produces five raw `is_error=true` records with three unique IDs: four records/two IDs are the actual helper Write failures; the fifth is a Bash/Orca launch failure in Coordinator session `90b517b1-a04d-474d-84b4-7962c2f81dae.jsonl:1072`, answered by the Bash call at :1063. Its error object embeds the audit prompt, which itself contains the signature. It is not a third blocked save. Non-error tool results that merely contain a quoted prior failure are also excluded.
4. **Search and schema recovery.** Initial exploratory jq projections lost their root object or referenced a field after entering a string scope; they failed and were rerun with the record explicitly bound. An initial file-count regex also counted helpers as main files; final counts instead use exact project-relative component depth. An initial Write-success loop omitted its explicit transcript filename and consumed the path-list input; its zero output was invalid and discarded, then rerun with explicit filenames, yielding six main and 31 helper successful literal writers. No result from those failed projections is treated as negative evidence. The archive is live, not a frozen snapshot; counts describe the scan performed during this audit, not an immutable historical export.
5. **No universal-policy or causal experiment.** Assistant assertions describe their own restrictions but do not expose every system/developer instruction. This audit did not inspect every assembled request or reverse engineer the full filename guard. The two matched rejection paths support a name-associated restriction in those cases, not a proof of every case/case-folding/new-file condition described in the user-supplied background. No paid run, live-model probe, setting removal, policy workaround, tests or extra session/worktree was used.
6. **Artifact and channel limits.** Direct Write/Edit evidence is not an exhaustive filesystem-writer detector: Bash, tool wrappers, delegated children and parent persistence can save files too. Successful tool completion proves that save operation, not full report acceptance. This report leaves alternate-channel outcomes UNVERIFIED where they were not independently matched. Historical issue-1163/issue-672 workaround claims were not accepted just because another helper summarized them.
7. **Read-only and publication boundary.** The only authored file is this report. No settings, hooks, source, task package, transcript or evidence file was modified; existing issue-1162 worktree contents were not read. Normal tool infrastructure retains tool-result captures automatically; no audit script, scratch capture or sidecar report was authored. The report's first attempted Edit encountered the ordinary freshness hook because a newly Written stub had not yet been Read; after one Read the Edit succeeded. That top-level freshness check is not the helper report-filename error under investigation.
8. **Review status.** This is the producing top-level session's evidence audit and mechanical checks only. No independent reviewer was launched, as explicitly prohibited. It is not represented as independently reviewed, and the unresolved coverage requirements above are not represented as complete. No fixes are proposed.
