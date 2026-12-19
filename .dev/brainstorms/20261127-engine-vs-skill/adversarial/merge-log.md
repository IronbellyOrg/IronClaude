# Merge log: engine vs skill

Output: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/merged-recommendation.md`. Base: variant 2 (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/variant-2-sonnet-backend.md`). Plan: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/refactor-plan.md`. Date 2026-11-27.

## Applied changes
| # | Source | Target section | Status | Note |
|---|---|---|---|---|
| 1 | plan outline, contents list | Contents | APPLIED | 11 numbered H2 sections, 0 to 10 |
| 2 | plan section 0; paper 2 header; round 2 advocates | 0 | APPLIED | question, one-paragraph answer, terms list (module, engine, CLI, skill, lens, contract, sweep pattern, 520 and 549, D11, INV rows, spec, assessment, MS-22, M1-04 and M1-12, result states) |
| 3 | plan section 1; round 2 advocates item 1; base-selection | 1 | APPLIED | one-sentence recommendation, confidence 58 to 60 percent, `/sc:decide` with no existing command, skill plus module (not thin, not sweep pattern) |
| 4 | plan section 2; claims-verification rows 1 to 48; base V2 section 2 and 6; V1 section 1 and 5 | 2 | APPLIED | 17 tagged rows, three false claims, counting correction. Rows are a merged selection from both papers |
| 5 | plan section 3; round 2 advocate 1 item 3 and 4; probe INV-001, 002, 006, 027; base V2 section 4 | 3 | APPLIED | contract, humans, skills, agents, subcommands, version guard, exit codes. Added a V1 element (`contract` subcommand, schema per file) |
| 6 | plan section 4; assessment sections A to E | 4 | APPLIED | soft verdict, five-needs table, first slice, governance. Sub-item numbers marked as proposals |
| 7 | plan section 5; probe INV-018, 002, 003, 004; base V2 section 3 (write discipline) | 5 | APPLIED | background and poll, `decide answer`, write safety |
| 8 | plan section 6; claims-verification rows 13, 18, 19, 48; V1 section 7; base V2 section 8 | 6 | APPLIED | alias-only agents, `models.jsonl`, dispatch, eval arithmetic, INVALID rule, links |
| 9 | plan section 7; invariant-probe 9 HIGH rows and sentences | 7 | APPLIED | 9 HIGH rows with closing, plus 6 extra rows; likelihood and impact marked as judgement |
| 10 | plan section 8; round 2 advocates | 8 | APPLIED | three residual disagreements and flip conditions |
| 11 | plan section 9; merged-requirements sections 9, 11, 12, 14, 15 | 9 | APPLIED | 8 exact edits, listed only, not applied |
| 12 | plan section 10 | 10 | APPLIED | 7 decisions, each with what each answer does |

## Plan items not applied or adjusted
| Plan item | Status | Reason |
|---|---|---|
| Link to the two model-id issue numbers in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/DONE.txt` | SKIPPED (number only) | The file did not exist when checked; the path is named and the numbers are marked UNVERIFIED |
| Spec "section 15 decisions 6 and 8" | APPLIED with note | The spec lists 7 decisions today; decision 8 is therefore written as a new decision |
| Record of probe answers for INV-001, 002, 004, 006, 012, 018, 027, 028, 030 | APPLIED | in section 7 "Closing" column |
| Words target 2,500 to 3,500 | NOT MET | 4,439 words including tables and absolute paths; no content was cut because every section is required by the plan |
| Changes NOT being made (V1 "thin skill, sweep pattern"; V2 "five gates"; V1 isolation argument; V2 "uv and a matching package" cost; "CLI cannot launch agents") | APPLIED as exclusions | sections 1 and 2 state them as withdrawn |

## Post-merge validation
- Heading levels: 1 H1, 11 H2 (Contents plus 0 to 10), 0 H3 or lower. Order matches the plan outline.
- Internal references: every "section N" reference (1, 2, 3, 4, 5, 6, 7, 8, 9, 10) points to an existing H2; plan-required "section 15 of the spec" refers to the Decide spec, not this file.
- Opus mentions: 1 (line 143, "No Opus model is used in this design", a "not used" statement). Em or en dashes: 0 (grep for U+2014 and U+2013).
- Codes explained on first use: INV rows, CV row, MS-22, M1-04, M1-12, D11, READY and the other states, exit codes, `LENSES`, sha256 (a digest) and "click" (the CLI library) are explained in section 0 or inline. Unexplained: none known.
- Local files named by absolute path: yes; `~/.claude/...` is used for installed locations, as the repository rule requires.
- Nothing invented: all facts come from the listed sources; the likelihood and impact values, sub-item numbers, and the stale-lock gap (INV-003) are the plan's or probe's, marked as judgement or proposal. Not checked by me: any repo fact (I ran no gh, orca or superclaude command). Only checks run: file reads, one directory listing, and text counts.
