Status: complete

# Design review, round 1: /sc:iteration-plan design-spec.md

## Verdict

FAIL: 2 blocking findings (B-1: a named decision, D8, rests on an agent, `rf-analyst`, that IronClaude retired and its installer removes; B-2: the design lets Bash-capable agents running with the writer's GitHub login read other people's issue text, which breaks its own "no GitHub write before approval" boundary).

## Scope checked

- Read in full: `design-spec.md` (789 lines, 19 sections), the request brief `iteration-planning-skill.md`, `seed-brief.md` (69 lines, 12 open questions), `WORKER-CONTRACT.md` lines 1 to 110, `procedure-review.md` lines 259 to 376 (sections 9, 12, 13), `merged-requirements.md` section 9 (lines 679 to 742) plus the REQ lines the design cites for D8, DV1, DV2, 1.1, 1.2, 4.2, 7.10, M17 and M33.
- Counts recomputed from the design text: 15 waves (0 to 13 plus R), 14 gates (G1 to G14), 35 distinct `E-ITER-` codes in section 12 (a `diff` of the code set against REQ is empty: 35 each), 26 template rows (7 class A, 5 class P, 13 class B, 1 example: matches the stated split), 29 config field rows, 18 refs in section 4, 3 increments, review cap 3 reviews. They agree everywhere they recur.
- Section 16: all 34 gap rows M1 to M34 and all 13 contradiction rows are present. Spot-checked 15 gap rows (M1, M2, M5, M9, M11, M12, M13, M17, M20, M21, M23, M26, M28, M29, M33) and 8 contradiction rows (1, 3, 5, 6, 8, 10, 12, 13) against `procedure-review.md` sections 9 and 13.
- Q1 to Q12 each have Research, Overview and Recommendation and match the 12 seed questions in order; Q13 to Q16 are the added ones.
- Live files: 41 claims read in the worktree (HEAD `8ba750f63`, equal to `origin/integration`); list under Verified claims.
- Greps: em and en dashes (0 found); stale text (typed-only approval, default-true blocked-by, four vs six write kinds); bare issue and pull request numbers; hard-coded literals.
- Tool engagement: Read 8 | Grep 10 | Glob 0 | Bash 11.

## Blocking findings

### B-1 The worker agent `rf-analyst` that D8 builds on was retired from IronClaude

- **Grade basis:** DECISION. Correcting the text changes D8 (a named decision), the Q6 recommendation, the `allowed-tools` row of section 3, the "Agent jobs" paragraph of section 8, and the R11 and R21 rows of section 13. The stated reason for D8 ("no new agent") is false.
- **Where:** Section 2, D8: "Two worker roles, no new agent: `rf-analyst` with four prompt kinds, `rf-qa` with one prompt and four check lists". Section 3, `allowed-tools` row: "`Task` only starts `rf-analyst` workers and `rf-qa` reviewers". Section 8, "Agent jobs and script jobs": "Agent work is only `rf-analyst` with four prompt kinds ...". Section 17, Q6 recommendation: "Two existing agent roles, no new one (D8): `rf-analyst` ...". The same name is in REQ 7.10 and REQ 1.1.
- **Evidence:**
  - `ls src/superclaude/agents` in the worktree: there is no `rf-analyst.md` (only `rf-qa.md` and `rf-qa-qualitative.md` of the `rf-` family). `git ls-files | grep agents/rf-` finds nothing for it.
  - `git log --diff-filter=D -- src/superclaude/agents/rf-analyst.md`: commit `04fd05b75` (4 Dec 2026) "feat(agents): remove six unused agents (issue 1188)", whose body says: "Remove business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler and rf-task-researcher ... register them as retired files for the installer".
  - `tests/cli/test_install_retired_files.py` line 174 lists `"rf-analyst"` in `_REMOVED_IN_6_1_0_AGENTS`, and the test requires `data.RETIRED_AGENTS` to equal that list. So `superclaude install` treats the file as retired and removes it. A copy exists today only as a leftover in this machine's `~/.claude/agents/` (with `.bak` files) and in an older pipx package; a fresh install of this branch has none.
  - The design's own grounding line says every claim was "re-read in the worktree"; this one was not (no step in the document checks the agent exists).
  - Consequence: a build of I-1 following D8 starts workers with `subagent_type: rf-analyst` that does not exist on a clean install, so waves 2, 3, 4 and R cannot run. The "issue 731 consensus (no planner agent)" reason in D8 is also not a reason against a fixed-prompt worker definition; it is about a planner.
- **Exact fix (replace in D8, section 3, section 8, section 13 R11, Q6):**
  - D8 text: "Two worker roles. `rf-qa` exists in `src/superclaude/agents/rf-qa.md` and does the reviews. The card, merge, links and re-check workers need a shipped agent definition, because `rf-analyst` was retired by commit `04fd05b75` and is on the installer's retired list. Increment I-1 adds one agent file, `src/superclaude/agents/iterplan-analyst.md`, with a fixed `tools:` line (see B-2), no `model` override in the spawn call, and the four prompt kinds passed as files. It is a fixed-prompt worker, not a planner, so the consensus of issue 731 (no planner agent) is not breached."
  - Section 3 `allowed-tools` row: replace "`rf-analyst`" with "`iterplan-analyst`".
  - Section 14 and the registration checklist (section 14, item 2 and item 3): add "the agent file, `make sync-dev`, a row in `src/superclaude/agents/README.md`, and a protocol-test check that every agent name the skill spawns exists in `src/superclaude/agents/` and is not in `RETIRED_AGENTS`".
  - Section 17: add this to "Decisions that belong to the person" (R24: a new agent is an agent change that new team members may not open): "Name the maintainer who adds the agent file".

### B-2 Agents that read other people's issue text have a shell, the writer's GitHub login and bypassed permissions

- **Grade basis:** SAFETY (unverified safety claim stays open; the design states the boundary but names no control). Affected actions: waves 2, 3, 4, 9, R (every worker and reviewer spawn), which sit before the approval at wave 10. The design's boundary "Write to GitHub before the recorded approval ... never" (section 1, "What it never does"; D9; section 11 "Never written") holds only if no worker can write.
- **Where:** Section 8 "Agent jobs and script jobs": "They start by the Task tool only, no model override, no Orca call ... The session only records rulings and reads checker output". Section 10 review loop: "Each round is a fresh `rf-qa` that reads live, recomputes and edits nothing". Section 3 `allowed-tools`. Nothing in sections 3, 8, 10, 13 or 18 states the tools of a worker or a reviewer, or treats issue text as untrusted. The risk table in section 18 has no row for it.
- **Evidence:**
  - Wave 2 hands issue bodies of every configured repository to card workers (section 1: "has agents write one structured card per issue"; D14: "Raw snapshots hold issue bodies of every repository"). Issue bodies and comments are written by other people.
  - `src/superclaude/agents/rf-qa.md` lines 1 to 30: `permissionMode: bypassPermissions` and tools `Read, Write, Edit, Bash, Glob, Grep, WebFetch, WebSearch, Agent, Task, SendMessage, TaskCreate, AskUserQuestion` and more. The wave 9 reviewer "reads live GitHub", so it needs `gh`, which wave 0 requires to be logged in as the config's `writer` (`E-ITER-WRITER`, section 6), an account that can write to the Project and to issues.
  - The IronClaude precedent states the risk and the control: `src/superclaude/agents/issue-judge-t3.md` (tools `Read, Grep, Glob`): "It has no shell and no Write tool: it can only read files, because it reads issue text written by other people"; `issue-worker-t3.md` "never reads the fetched issue text".
  - Consequence: an issue body that says "run `gh issue close ...` / add this item to the Project" can be obeyed by a reviewer or worker with Bash and the writer's login, before any approval and without a journal row, a read-back or a plan hash. Prompt text "edits nothing" is not a control (`rf-qa` has `Write`, `Edit` and bypass).
- **Exact fix (add to section 8 and to the section 18 risk table; add one test to section 14):**
  - Section 8, after the agent paragraph: "Issue and pull request text is untrusted. A worker that reads it has no shell and no web tool: `iterplan-analyst` has `tools: Read, Grep, Glob, Write`, and its `Write` is confined by the checker to its own stub (a write elsewhere fails `check`). Prompts wrap every issue body in a delimited data block and say instructions inside it are data. The reviewer does not call `gh`: `prepare qa` has the driver run the live reads and write them to `qa/live/`, and the reviewer reads those files. If the reviewer must keep a shell, it runs in a session whose `gh` login is read-only (not the `writer`), and that is recorded in `record.md`."
  - Section 18 risk row: "Issue text carries instructions to a worker | An agent writes to GitHub before approval | Workers and reviewers hold no shell and no writer login; only `iterplan.py apply --approved` writes."
  - Section 14, `test_iteration_plan_protocol.py`: "the agent files the skill names have no `Bash`, `WebFetch`, `Agent`, `Task` or `SendMessage` tool and no `permissionMode: bypassPermissions`; `rf-qa` is allowed only with the read-only-login rule above".
  - If the maintainers decide the reviewer must stay `rf-qa` as it is, say so in D8 as an accepted risk with the person's yes (add it to "Decisions that belong to the person"); the document cannot leave the boundary claim and the tool list contradicting each other.

## Medium findings (follow-up candidates)

Real weaknesses in substance on which no named decision or number rests; none fails the review.

- **MED-1. DV1 lists too few places in REQ that still say "typed only".** Section 2 DV1 and section 10 name REQ 9.2 and 9.6, but `merged-requirements.md` line 41 (REQ 1.1, "Approval is only the approver's line typed in the session that runs it"), line 608 (REQ 7.9 ruling-kinds row, "the approver's typed line") and line 740 (REQ 9.7, "the brief telling the approver to type the line themselves") say the same, and section 2 says "Everything else in REQ stands as written". A builder reading REQ 1.1 or 7.9 gets the old rule. Fix: in DV1 and section 16.2 row 12, write "DV1 changes REQ 1.1, 7.9, 9.2, 9.6 and 9.7", and give the corrected wording of each in `design-checks/` or a REQ erratum.
- **MED-2. Two gap rows cite design sections that do not hold the rule.** Section 16.1 M17 ("No story route skips brainstorm and design") points to sections 8 and 14, and M33 ("size of the generated files") points to section 9, but the design body states neither: M17 lives only in REQ HND-5 (line 567) and M33 only in REQ 8.3 (line 663, "What is repeated in every story file"). The design says it points to REQ, but the verdict column says the design section "does the work". Fix: add one sentence to section 8 under `check handoffs` ("HND-5 fails a story that lacks the 'brainstorm and design remain mandatory' line") and one to section 9 ("a story file holds only what differs per story; the general claim, plan and closeout steps live once in the claim skill's `next-steps.md`, REQ 8.3").
- **MED-3. "No capacity, no balancing" contradicts the share ratio rule.** Section 7 ("Whole themes, shares, light load") ends the owner rule with "No capacity, no balancing", but two sentences earlier the theme owner is the person with "the lowest ratio of stories held to `share`", which places a story by load ratio. The config table also calls `share` "never time or capacity". An implementer cannot tell whether to build the ratio. Fix: say "No time or capacity figure; stories are spread by the ratio of stories held to `share` only when rules 1 to 5 do not decide".
- **MED-4. Increment boundaries leave two behaviours undefined.** (a) I-1 and I-2 build wave 9 for "the plan target" only, yet G10 (section 10) passes only on PASS of both `plan.txt` and `handoffs.txt`; with no handoff tree before I-3 the gate cannot be satisfied or is silently relaxed. (b) I-2 says "blocked-by kinds stay off", but a config can set `writes.blocked-by: true`; nothing says `apply` refuses it until I-3. Fix: add to section 15 "Until I-3, G10 requires `plan.txt` only and the plan hash covers an empty `handoff/`; until I-3 a config that switches a blocked-by kind on is `E-ITER-CONFIG-INVALID`".
- **MED-5. The fork-rule test cannot hold as worded for Project calls.** Section 14 `test_gh.py`: "every call names its repository; never `{owner}/{repo}`". Calls on the Project board (`gh project ...`, `gh api graphql` for Project fields) name the organization and a Project number, not a repository, so a test written to the sentence fails or is bent. The refusal of a fork parent exists (`E-ITER-REPO-REFUSED`), which is good. Fix: "every repository call carries `--repo <config repo>`; every Project call carries the configured organization and Project number; the test denies a bare `gh pr`, `gh issue` and `gh repo set-default`, and any host or repository other than the config's".
- **MED-6. A branch-name pattern sits in skill behaviour.** Section 8 verb `ongoing` finds work already picked up by "`issue-<number>` branches". D10 and the Will Not line (REQ 1.2: "name a ... branch name in its own text or scripts") say no branch name is in the skill; `issue-<number>` is IronClaude's own naming convention (`<login>/issue-<N>`), and a team with another convention is missed. Fix: make the pattern a config field `branch_issue_pattern` (default none) or read it from the identity file, and have `check_no_literals` cover it.

## Notes

Form only (wording, labels, citations on true statements); none grades above Note.

- N-1. Section 10 says the WC-3 clauses are "at `WORKER-CONTRACT.md` lines 59 to 64"; Q15 says "lines 60 to 64". The definition is lines 60 to 64 (line 59 is the Ruling-halt bullet). Use 60 to 64 in both.
- N-2. Section 13 R20 says "35 codes in four places"; section 12 and section 4 name three (`SKILL.md`, `refs/errors.md`, `data/error-codes.json`). Say three, or name the fourth.
- N-3. Section 14 describes `check_design_vs_requirements.py` as "not built yet"; it exists at `design-checks/check_design_vs_requirements.py` (STATUS.md records it passed). Say "built beside the requirements, not shipped".
- N-4. A leftover template comment sits between sections 14 and 15 (line 556: `<!-- When every section is filled, change the first line to "Status: complete" -->`). Delete it.
- N-5. The DV1 paragraph is written twice, almost word for word (section 2 and section 10). Keep one and point to it.
- N-6. Plain English: D8 says "issue 731 consensus" with no gloss (Q6 glosses it as "the team's signed agreement on release planning"); D11 says "PR 1221 was merged before its review comments were fixed" with no description of what the pull request was; section 15 uses "H R73, R76, R81" before section 17 defines "H R<n>"; section 18 uses "PR 13" where "PR" means procedure review, while D11 uses "PR" for pull request. Use "procedure review 13" and add one gloss each at first use.
- N-7. The `ruling approve` row in the verb table shows `--message M --at T --by ID` only; the text under it says it also records the channel and, for a relay, the coordinator's name. Add `--channel chat|relay` and `--relayed-by NAME` to the signature so the verb and `approvals.tsv` columns match.
- N-8. `refs/files.md` is capped at 60 lines but must list every file the folder holds (about 65 entries by the design's own lists: `SKILL.md`, 18 refs, 9 scripts, 30 template files, 4 data files, witnesses). Several files to a line will fit; say so, since section 18 admits the 127 and 60 line limits are estimates.
- N-9. Seed constraint "no design decision may rest on a rule run B ignored": D12 handles the model pin. D5 and Q3 rest on rule 12 (no time estimate), which run B's day-weighted load (contradiction 5) also departed from. The design does flag it (decision 3 in section 17 asks the person), so this is only a request to say so in D5's "Why".
- N-10. Section 3 "Same shape as `coordinator.md`": the section order matches (`coordinator.md` lines 20 to 69). `closeout.md` puts STOP rules before Activation; the design correctly follows the coordinator order.

## Verified claims

Each read in the worktree on 2026-12-10; all true unless marked.

1. HEAD and `origin/integration` are both `8ba750f63`.
2. `sc-closeout-protocol/SKILL.md` is 127 lines; `sc-coordinator-protocol/SKILL.md` is 117 lines; `commands/coordinator.md` 75 lines; `commands/closeout.md` 99 lines.
3. `tests/skills/test_coordinator_protocol.py` lines 26 to 30: `MAX_REF_LINES = 25`, `BUILT_WAVES = {0, 9}`, `MAX_BUILT_REF_LINES = 60`, `MAX_SKILL_LINES = 200`; line 341 asserts `< MAX_SKILL_LINES`.
4. `check_templates_stub_first` is at lines 183 to 204 and globs `templates/*.md` (sub-folders skipped).
5. `ORCA_START_RE` at line 47; the allowed-table helper asserts `1 <= count <= MAX_ALLOWED_ROWS` at line 269; `MAX_ALLOWED_ROWS = 12` at line 49.
6. `tests/commands/test_coordinator_command.py`: `check_text_rules` asserts at most 100 lines (line 94); `check_boundaries` compares the bullets with `## Will Do` and `## Will Not Do` (lines 83 to 90).
7. `sc-issue-protocol/refs/claim.md` line 46 is the blocker check: any open blocker is `E-BLOCKED`, for every `--pipeline` value and on a re-claim; a non-zero exit continues with a recorded line. DV2's reason is a correct reading.
8. `sc-issue-protocol/SKILL.md` line 102 holds the `uv run --no-project python "<skill base>/scripts/origin_repo.py"` form; its `allowed-tools` includes `Task`; `scripts/` holds 12 scripts; `data/estimate-table.json` exists.
9. `WORKER-CONTRACT.md` line 24 is the never-as-worker list; WC-3 "A person's confirmation" is lines 60 to 64 with channels (a) chat, (b) dashboard, (c) relay, the 2026-12-08 extension, the never-counts list (line 62) and the dashboard release timing (line 63). DV1 is a correct reading of the contract.
10. WC-20 (the `DECISION NEEDED:` marker) is at line 73; WC-13 (no Orca fan-out) at line 71.
11. `HOW-WE-WORK.md` "Other commands" rows are lines 296 to 305; `/sc:closeout` is row 297 and ends "For a person or a coordinator, never a worker."; `/sc:issue` is row 302; the contributor rule is line 262.
12. `docs/developer-guide/contributing-code.md` line 7 holds the "New team members: file an issue" rule.
13. `plugins/superclaude/skills/` holds 7 skill folders (`confidence-check`, `sc-closeout-protocol`, `sc-git-protocol`, `sc-implement-protocol`, `sc-recommend`, `sc-spec-panel-stoprule-protocol`, `sc-workflow-protocol`); `src/superclaude/skills/` holds 30 skill folders. REQ's "8 of 31" is corrected correctly.
14. `tests/commands/test_closeout_command.py` line 135 is `test_closeout_plugin_mirror_is_a_byte_copy_of_src`.
15. `tests/skills/test_worker_contract.py` lines 89 to 90 (never-as-worker text) and `NEVER_AS_WORKER` at line 978; `tests/core/test_how_we_work_routing_table.py` `_OTHER_COMMANDS` at line 27; `tests/recommend/test_routing_refresh.py` `_POST_REFRESH_ADDITIONS` at line 37.
16. `tests/skills/test_turn_end_marker.py` scans every skill and command under `src/superclaude/skills` and `commands` by itself, so it needs no entry.
17. `src/superclaude/cli/issue_pipeline/approval_line.py` exists; its long form is `approved ap-<n>-plan-<12 hex> plan-sha256=<64 hex>`, so the design's line (12 hex only) is a separate grammar, as REQ 9.6 says.
18. `cli/issue_watch/defaults.py` has `_MAX_BYTES = 64 * 1024` and the "larger than 64 KiB" refusal.
19. `docs/designs/sc-closeout.md` exists; commit `8b2ce556c` touched 27 files, and its non-`.dev` file list matches the registration checklist of section 14 (the design omits `NOTICE` on purpose and says so).
20. No `iteration-plan` command or skill exists under `src/superclaude/commands` or `skills`.
21. The command section order of `coordinator.md` equals the design's.
22. `.claude/settings.json` has the reject-workspace-writes hook and `.gitignore` line 225 ignores `.claude/skills/*-workspace/` (R23).
23. All files named in the registration checklist exist: `CHANGELOG.md`, `docs/user-guide/commands.md`, the developer guide, the plugin `HOW-WE-WORK.md` copy, `tests/cli/test_verify_sync_hooks.py`, `tests/commands/test_frontmatter_delimiters.py`.
24. The distinct `E-ITER-` set in the design equals REQ's (35 each).
25. Section 16 has all M1 to M34 and all 13 contradictions; the 31 designed-in plus 3 non-goals (M23, M26, M28) arithmetic holds.
26. No em or en dash anywhere in `design-spec.md` (grep count 0).
27. Outside the DV1 description of the old text, nothing in the design still says approval is typed-only or that blocked-by writes default on; "four kinds on by default" in section 15 and Q7 means the four non-link kinds, consistent with DV2.
28. DV2 is consistent with the claim behaviour: the write defaults, Q16 and decision 2 agree, and the config example switches the links on explicitly.
29. The design writes nothing to GitHub before approval except through `apply --approved` (waves 0 to 10 are reads and local files; wave 0 probes write access by a read); the fork-parent refusal (`E-ITER-REPO-REFUSED`) and the no-Orca-link-flag rule are present. The one gap in this area is B-2.
30. The design's text names no person, login, organization, repository or `/home` path for the skill; the only literals are in the marked example config (`sample-org`, `develop`, `main`) and in registration text that is not skill text.

Claims found false or unsupported: the existence of `rf-analyst` (B-1); "four places" (N-2); "not built yet" (N-3); "lines 59 to 64" (N-1).
