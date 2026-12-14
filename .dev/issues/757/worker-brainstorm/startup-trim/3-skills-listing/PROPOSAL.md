# Proposal, part 3 (rank 3): our entries in the skills listing

Run inline by one agent (owner-authorised): proposals and debate written as separate steps; no agent ran. Artifacts: `seed-brief.md`, `nested/adversarial-1/`, `size-table.md`, `scripts/`.

## 1. The part, its size, who pays

Measured (breakdown): ours = 7,802 tokens median where present, mean 4,952, 1.85 percent of the bill (0.72 main, 1.13 subagent).

Three new facts from this run decide everything:

1. **The listing is pinned at a cap.** Total skills listing: Claude-model sessions median 30,025 characters, max 30,099 (one at 30,594); some other models 25,591. Ours is about 21,200 of that. Our natural size is about 36,400 characters (145 entries: 33,183 description, 3,199 names); with built-ins (7.8k) and plugins (2.3k) the natural total is about 46.5k. So about 16k characters are already dropped every session. **Shortening our text alone saves about nothing**: other descriptions refill the freed space. Only a lower cap, or fewer sessions that carry the listing, saves tokens.
2. **Use is concentrated.** 3,243 unique Skill calls, 2,910 to our entries. 90 percent go to 20 of 145 entries; 77 entries (15,855 description characters) were never called. Protocol skills are called under both forms (`sc-x-protocol`, `sc:x-protocol`).
3. **Subagents rarely use the listing.** 6,884 subagent sessions carry it; 215 (3.1 percent) ever call Skill. 3,870 of them are general-purpose (harness, no repo lever); about 3,000 are custom agents.

Largest entries (description characters; tokens at 2.72; "pair" = a command and a protocol skill both listed; calls = unique Skill calls; full table `size-table.md`):

| entry | chars | tokens | listed | calls |
|---|---|---|---|---|
| sc-crash-recovery | 986 | 362 | once | 0 |
| sc-reflect-protocol | 905 | 333 | pair | 204 |
| tech-research | 831 | 306 | once | 18 |
| roadmap | 784 | 288 | once | 0 |
| tdd | 754 | 277 | once | 0 |
| operational-guide | 726 | 267 | once | 3 |
| task | 708 | 260 | once | 20 |
| sc-recommend | 699 | 257 | once | 66 |
| prd | 661 | 243 | once | 0 |
| sc-swarm-wizard-protocol / sc:swarm-wizard | 654 / 509 | 240 / 187 | pair | 0 |
| sc-troubleshoot-protocol | 619 | 228 | pair | 93 |
| orchestration | 590 | 217 | once | 182 |

Docs (code.claude.com skills and settings pages): names always listed; least-invoked descriptions dropped over budget; default budget 1 percent of the window (`skillListingBudgetFraction`, or `SLASH_COMMAND_TOOL_CHAR_BUDGET`); per-entry cap 1,536 characters (`skillListingMaxDescChars`); `skillOverrides` states on, name-only, user-invocable-only, off (hidden ones error when invoked by full name); `disable-model-invocation: true` drops the description and Claude cannot invoke the skill on its own; subagent `skills:` preloads full content (not used).

## 2. Options

Share of bill = ceiling 1.85 percent for ours, up to about 2.6 percent for the whole listing. Savings are estimates from the fixed-cap model (1,000 fleet-mean tokens = 0.37 percent of bill; presence 77 percent).

| id | option | tokens per session (low/mid/high) | share of bill (low/mid/high) |
|---|---|---|---|
| A | Do nothing | 0 | 0 |
| B | Conservative hygiene: tests, rewrite the 22 descriptions over 400 chars (trigger first), fix `sc:agent` | 0 / 0 / 0.3k | 0 / 0 / 0.1 percent |
| C | Lower the cap: `skillListingBudgetFraction` 0.006 (about 18k chars, UNVERIFIED) plus `skillListingMaxDescChars` 400 | 2.2k / 4.4k / 6.6k (caps 24k, 18k, 12k) | 0.5 / 1.2 / 1.7 percent |
| D | Remove Skill from custom agents that never use it (`disallowedTools: Skill`) | affects about 3,000 sessions, about 11k each | 0.3 / 0.5 / 0.6 percent |
| E | BMad name-only (`skillOverrides`) | 0.4k | 0.15 percent |
| F | Hide protocols or commands (`disable-model-invocation`, user-invocable-only, off) | full ours | up to 1.85 percent, **rejected** |

Risk register and rollback:

| id | what could break | likelihood | severity | detected by | rollback |
|---|---|---|---|---|---|
| A | nothing new | n/a | n/a | n/a | n/a |
| B | a pinned test text changes (closeout ending, `/sc:help` first line); a rewritten trigger is worse | low | low | tests; `make verify-sync` | `git revert` of the edit, then `make sync-dev` |
| C | fewer descriptions survive, so the model picks rarely-used skills less often on its own; 400-char cut chops trigger text if B is skipped; the char mapping is guessed | medium | low (names stay, exact-name calls work, users type `/sc:`) | `/doctor` listing size; transcript script; Skill-call error count | delete the key (instant) |
| D | an agent that needs Skill loses it; `disallowedTools` may not remove the listing | low (only zero-call agents) | medium | agent tool tests; subagent first-request size; failed Skill calls | revert the frontmatter line, `make sync-dev` |
| E | a BMad skill chained by another through Skill is hidden from the model | low | low | Skill errors | remove override |
| F | every command-to-protocol call and worker chain fails (WC-7); ABSOLUTE RULE broken | high | **critical** | n/a, silent until used | n/a |

## 3. Recommendation: B first, then C (piloted), then D for a named list

Why it wins on risk: B cannot change behaviour and is the safety net; C is one reversible key that keeps every name and exact-name call, and is the only option that cuts the listing itself; D has the best evidence (3.1 percent use) but touches agent files, so it goes last with a named list. F is rejected: it breaks the rule that every `/sc:` command loads its protocol. Convergence 0.78 (`nested/adversarial-1/`).

Ordered rollout:

0. **Baseline and tests (no behaviour change).** Add `tests/skills/test_listing_invocability.py`: (a) for every `Skill <name>` and "invoke skill" reference in `src/superclaude/commands/*.md`, the name resolves to a skill directory or a frontmatter `name:` alias in `src/superclaude/skills`; (b) no skill or command under `src/superclaude` sets `disable-model-invocation` or `user-invocable: false` (only `ccsession-tag` may be checked case by case); (c) each description is non-empty (the `/sc:help` rule) and at most 400 characters once Stage 1 is done; (d) the `sc:agent` description exists. Record baseline listing size with `scripts/s8_detail.py`.
1. **B: rewrite the 22 descriptions over 400 chars** (14,107 chars in all): use case and trigger first, then one detail; keep the pinned closeout ending; then `make sync-dev` and `make verify-sync`. Editable here in `src/superclaude/skills/*/SKILL.md` and `commands/swarm-wizard.md`: sc-reflect, sc-recommend, sc-swarm-wizard, sc-troubleshoot, sc-pr-submit, sc-issue, sc-closeout, sc-post-release. The other 13 (sc-crash-recovery, orca-cli, orchestration, computer-use, task-builder, and the main-checkout skills tech-research, roadmap, tdd, operational-guide, task, prd, tech-reference, readme) have no source in this checkout (UNVERIFIED where they come from). Never stage `.claude/` mirrors.
2. **C pilot, then commit.** Put `skillListingBudgetFraction: 0.006` and `skillListingMaxDescChars: 400` in an untracked `.claude/settings.local.json` of one worktree for a day; compare. If the listing total drops to about 18k and Skill-call errors stay at zero, add the same keys to the tracked `.claude/settings.json` (the one `.claude/` file allowed in git; it applies to IronClaude checkouts only). If 0.006 gives a different cap, adjust, or use `SLASH_COMMAND_TOOL_CHAR_BUDGET` for a fixed count.
3. **D: named list.** Add `disallowedTools: Skill` to `src/superclaude/agents/*.md` of types with zero observed Skill calls and "All tools": system-architect, technical-writer, requirements-analyst, root-cause-analyst, merge-executor (1 call; owner check) and similar; keep Skill for debate-orchestrator (7), rf-task-researcher (5), quality-engineer (3), rf-qa (2) and any rf agent whose prompt names a skill. Make this the same edit as rank 1 (Artifact tools) and rank 5.
4. Owner-only: Section 5.

Tests: add the file above; keep `tests/skills/test_closeout_protocol.py`, `test_issue_protocol.py` and `tests/commands/test_help_text_fixes.py` green (they pin name, description tail, non-empty first line); add an agent test that `disallowedTools: Skill` appears only on the list. Others (grep, may be incomplete): `tests/commands/test_closeout_command.py`, `test_issue_command.py`, `test_worktrees_command.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `test_sc_recommend_routing_contract.py`, `test_worker_contract.py`, `tests/unit/test_cli_install.py`, `tests/agents/*`.

Measure the saving afterwards (transcript method of the breakdown): re-run `s8_detail.py` on sessions after the change; compare per model the median of `listing_groups` skills totals (target 30,025 to about 18,000 on Claude models) and median start-up tokens, main and subagent separately; count subagent sessions that carry a listing (expect about 3,000 fewer). Compare `skills:our_*` group sizes before and after.

Verify no regression: (1) run the new test; (2) a script that, for each file in `~/.claude/commands/sc/`, extracts the skill name it tells the model to invoke and checks it exists as a directory or alias in `~/.claude/skills/`; (3) count unique Skill tool-use ids whose result is an error ("skillOverrides", unknown skill) per day before and after, expect zero change; (4) run one `/sc:brainstorm` and one `/sc:pr-submit` in the pilot worktree and confirm the protocol loads; (5) Skill calls per session must not fall (a fall means lost auto-discovery).

## 4. Interactions with other parts

- Rank 1 (Artifact tools) and rank 5 (agent bodies): same agent frontmatter files as Stage 3. One combined edit (`disallowedTools: Skill, Artifact, ArtifactComments, ArtifactData`) avoids conflicts. A `tools:` allowlist is the alternative but risks dropping MCP tools.
- Rank 2 (project CLAUDE.md): its ABSOLUTE RULE on `/sc:` skill invocation is the constraint that rejects F; no text change needed. If rank 2 moves rules out, keep that paragraph.
- Rank 4 (user CLAUDE.md, doubled BASH policy): independent; savings add.
- Built-in skills (1,661) and plugins (294) share the cap, so C also trims those.
- `.claude/settings.json` is hand-edited; another part adding a deny rule there must merge, not overwrite.

## 5. Decisions only the owner can make

1. Scope of the cap: IronClaude checkouts only (project file, recommended) or every project on this host (`~/.claude/settings.json`; the installer's `user_settings_defaults.json` could carry it).
2. Accept that rarely used skills (77 never-called entries) lose their description and are no longer matched by the model on its own.
3. BMad (46 skills, 25 calls): leave, name-only, or remove from the main checkout. Also the 14 installed skills with no source here (sc-diffgate, orca-cli, setup-bmad, ...) and stale `.md.bak` command copies.
4. Which custom agents lose Skill.
5. Whether the saving is worth auto-selection loss that no eval can test today.

## 6. UNVERIFIED

- How 1 percent of the window becomes about 30,000 characters (observed, not derived); the 0.006 target.
- Whether project-level settings override the user file for these keys (docs say "any file").
- Whether `disallowedTools: Skill` removes the listing from a subagent (measured link is Skill-tool presence).
- The usage ranking source of "least invoked" (per user, per session?).
- That name-only entries free budget for others (docs say so).
- This checkout may be behind master (28 skill and 38 command sources against 41 and 50 installed).
- Effect of fewer descriptions on the model's own skill choice (no eval exists).
