## T1 card excerpt

## Claims (each Grounded by a live read on 2026-12-01 unless tagged [INFERRED])

- Coverage: all 12 in-scope inferred spec rows map to a task (`artifacts/coverage-matrix.md`, union 12/12). Parsed ids: 0, so `coverage_degraded: parsed-sparse` and the Tier-1 stop is forbidden.
- Task 1 target paragraph exists: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68` begins "Within the scope of `tests/skills/test_model_alias_policy.py`, the issue workers and the issue judges are the files that pin a picker ID" (Read).
- Task 3 target lines exist: `grep -rn Sonnet` over `src/superclaude/skills/sc-cleanup-audit-protocol` and `src/superclaude/commands/cleanup-audit.md` returns exactly 8 lines (SKILL.md 68, 95, 114; templates/final-report.md 77, 78, 79; commands/cleanup-audit.md 46, 56).
- Task 2 target test exists: `tests/skills/test_model_alias_policy.py:346-353` `test_cleanup_audit_docs_match_the_audit_scanner_pin` rejects only the word "Haiku" (Read).
- Task 4 target paragraph exists: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414` (Read). Line 494 of the same file says "Sonnet with analyzer persona" for the adversarial `sonnet:analyzer` agent spec; it is a different subject and the plan says not to touch it.
- Live agent `model:` lines on this branch: `grep -h "^model:" src/superclaude/agents/*.md | sort | uniq -c` gives 14 `claude-gw-tier1b`, 2 `claude-gw-tier2`, 2 `claude-gw-tier2b`, 32 `inherit`, 2 `opus`. Task 1's acceptance sentence ("shows 12 lines with `claude-gw-tier1b` plus the three issue-worker and three issue-judge pins") is ambiguous: the tier1b count is 14 (12 moved agents plus `issue-worker-t1` and `issue-judge-t1`).
- The only other copies of the three edited texts are `.claude/` (gitignored, refreshed by `make sync-dev`) and `.venv/lib/python3.10/site-packages/superclaude/_src/...` (installed copy, never edited); `plugins/superclaude/` has no copy (grep).
- Source item 5 (reflect sections 7.1 and 11.3 report-only) maps to Task 5 (a note file) and Constraints bullet 2 (no edit to the reflect SKILL.md).
- `.dev/issues/916/caller-override-inventory-tiers.md` is read by Task 5 "if present on this branch": it is present (from pull request 1020, on which this branch is based). [INFERRED: it stays present after the rebase onto origin/integration once 1020 is merged.]

## Open questions for the reviewers

- Is any acceptance criterion unverifiable or wrong against the live repo?
- Does any task edit text the spec says not to touch, or leave stale text the spec says to fix?
- Is the order Task 2 (red) then Task 3 (green) workable, and does Task 3's "git diff shows only the lines named above" hold when the replacement changes a line?
- Is anything the spec requires missing from the plan?


Persona lens for this review: refactorer. Check scope and ordering: does anything edit what the spec forbids, leave stale text the spec wants fixed, or order tasks so a check cannot pass?

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Return your review as your final message in this shape: a verdict line (PASS or FAIL, binary), then "## Findings" with one "### F<n>: <Blocking (Decision|Missing|Safety) | Medium | Note>, <title>" per finding, each with **Evidence:** (repo-relative file:line, re-Read by you), **What changes if corrected:** and **Confidence:** (0 to 1). Grade by consequence, not by label: Blocking only when correcting the text would change a named decision, required behaviour, acceptance check or quoted number, or a required deliverable is absent, or following the text would lose data or break a safety boundary. You are read-only: do not run commands that change anything. A zero-finding result is valid if you state what you checked. End with a line "reviewer_model_self_report: <the model you are running as>".

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T09:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-916 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-916 (this review reads Markdown and one test file; use Read/Grep only)

### .dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:1-30
```markdown
1	# Issue 916, follow-up: text made stale by moving the 12 sonnet agents to claude-gw-tier1b
2	
3	Date: 2026-12-01. Repo: IronbellyOrg/IronClaude. Branch: clayphi/issue-916-docs, local only, started from clayphi/issue-916-tiers (pull request 1020, not merged yet; its branch is not touched). Base for the later pull request: integration, after 1020 is merged and this branch is rebased onto origin/integration.
4	
5	## Why
6	
7	Pull request 1020 moves the 12 agents that said `model: sonnet` to `model: claude-gw-tier1b` (audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser). Some text outside that pull request's edit list now says the old thing. This follow-up corrects only that text.
8	
9	## Scope (documentation only, no behaviour change)
10	
11	1. `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, the paragraph at line 68 ("Within the scope of `tests/skills/test_model_alias_policy.py`, the issue workers and the issue judges are the files that pin a picker ID ... the other agent, skill and command files that have a frontmatter `model:` line name an alias"). After 1020 it is false: the 12 agents above also pin `claude-gw-tier1b`, and 32 agents say `inherit`. Rewrite it so it says the issue workers, the issue judges and those 12 agents pin a picker ID, the two `opus` owner exceptions and any remaining alias agents name an alias, and the rest say `inherit`. Read the test first (allow-lists and the rule for ordinary agents) and state only what it enforces.
12	2. The cleanup-audit text that calls the audit agents Sonnet. Eight lines in three files: `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` lines 68, 95 and 114; `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` lines 77, 78 and 79; `src/superclaude/commands/cleanup-audit.md` lines 46 and 56. Replace "Sonnet" with wording that stays true when the model changes, for example "the model set in the agent file" or plain "audit agents". Do NOT write a picker id (for example `claude-gw-tier1b`) in these files: `test_tier_ids_appear_only_in_allowed_paths` rejects picker ids outside the allowed paths. Read each line and change only what the move makes false; keep every other word.
13	3. `tests/skills/test_model_alias_policy.py`, `test_cleanup_audit_docs_match_the_audit_scanner_pin`: it only rejects the word "Haiku" in those cleanup-audit files. Make it also reject "Sonnet" (same file list), update its docstring, keep the name. It must fail on the pre-edit text of item 2 and pass after it.
14	4. `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 414 (the paragraph beginning "The optional `model:` field"): it says the test requires `opus`, `sonnet`, `haiku` or `inherit` except the allow-listed issue workers. Read the test and the agent files, then make the sentence true: ordinary agents may also name a known ccsession tier picker id (the 12 agents above do), the issue workers and judges and the two `opus` exceptions are allow-listed, and the plugin copies carry their source's model line (the parity test from pull request 1020). Keep the last two sentences (the Agent call's `model` parameter and the rule for skills).
15	5. Report only, no edit: `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 11.3 (around lines 1219-1233) picks a model class for `confidence-calibrator` per call, and section 7.1 starts `reflect-reviewer` with per-call model aliases. A per-call model beats the agent file, so those two paths do not use tier 1b. That is a design choice of the reflect protocol, not stale text, and changing it would change behaviour. The plan must leave both sections as they are and the pull request description must list this as a decision for the owner.
16	
17	## Constraints
18	
19	- Edit only the files named in items 1 to 4, and `.dev/issues/916/` for evidence. Any `plugins/superclaude/` mirror of an edited file is synced by the repository's own sync step if one exists; check with `grep -rl` before assuming there is none.
20	- No picker id and no undated native model id is added to the cleanup-audit files, the developer guide or any text outside the allowed paths.
21	- Do not touch the 1020 branch, any agent file, any `model:` line, `effort:`, `tools:` or `permissionMode:` line.
22	- Edit `src/superclaude/`, never `.claude/`. Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`.
23	- Local gates: `uv run pytest tests/skills/test_model_alias_policy.py`, the tests that cover the cleanup-audit and issue-protocol text (find them with grep on the file names), `make lint`, `uv run ruff format --check` on the changed Python file, `make verify-sync`. Use an empty `XDG_CONFIG_HOME` for pytest and `uv run --with ruff pytest` for tests that call `python -m ruff`.
24	- Commit locally on `clayphi/issue-916-docs`. Do not push. Do not open a pull request. Do not merge.
25	
26	## Outside the plan (done by the agent afterwards)
27	
28	When 1020 is merged: rebase this branch onto origin/integration, re-run the gates, then open the pull request with `/sc:pr-submit --monitor 3` and handle every review comment. Until then the branch stays local.
```

### .dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:1-95
```markdown
1	---
2	schema: workflow-plan/1.2
3	source: ./source.md
4	strategy: systematic
5	depth: standard
6	slug: TASK-WF-docsScope-20261201-095750
7	version: "1"
8	priority: Medium
9	created_date: "2026-12-01"
10	---
11	
12	# Correct the text made stale by moving the 12 `sonnet` agents to `claude-gw-tier1b` (issue 916 follow-up)
13	
14	Source: ./source.md
15	Goal: The issue-protocol tier text, the eight cleanup-audit lines and the developer-guide paragraph no longer say the 12 moved agents carry an alias or Sonnet, the cleanup-audit guard test rejects the word Sonnet, and the reflect protocol's per-call model choices are recorded as an owner decision without being edited. No agent file, no `model:` line and no behaviour changes.
16	
17	## Constraints
18	
19	- Edit only: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, `src/superclaude/commands/cleanup-audit.md`, `tests/skills/test_model_alias_policy.py`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `.dev/issues/916/` for evidence. The only other copies of these texts are the gitignored `.claude/` mirror (refreshed by `make sync-dev`) and an installed copy under `.venv/`, which is never edited.
20	- Do not touch any file under `src/superclaude/agents/` or `plugins/superclaude/`, any `model:`, `effort:`, `tools:` or `permissionMode:` line, or `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
21	- No picker id (for example `claude-gw-tier1b`) and no undated native model id (for example `claude-sonnet-5-5`) is written into the cleanup-audit files or the developer guide: `test_tier_ids_appear_only_in_allowed_paths` rejects picker ids outside `src/superclaude/skills/sc-issue-protocol/`, `src/superclaude/skills/ccsession-tag/`, the agent folder and two data folders.
22	- This branch is `clayphi/issue-916-docs`, local only. Nothing is pushed, no pull request is opened and nothing is merged until pull request 1020 is merged; the branch `clayphi/issue-916-tiers` is not modified.
23	- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`) because this workstation's global git ignore otherwise breaks `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`; use `uv run --with ruff pytest` for any test that calls `python -m ruff`, because `.venv` has no `ruff` module.
24	- Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` writes there and `make verify-sync` must pass.
25	
26	## Phase 1: Correct the issue-protocol tier text
27	
28	## Task 1: Rewrite the picker-id paragraph in `refs/tiers.md`
29	
30	Edit the paragraph of `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` that begins "Within the scope of `tests/skills/test_model_alias_policy.py`, the issue workers and the issue judges are the files that pin a picker ID" (line 68 at the time of writing; locate it by that text). First read `tests/skills/test_model_alias_policy.py` (the allow-lists `ISSUE_WORKER_PINS` and `OWNER_MODEL_PINS`, `test_frontmatter_model_is_an_alias_when_present` and the rule for ordinary agents) and the `model:` line of the agent files, then rewrite the paragraph so it says only what is true: the six issue workers and judges pin a picker ID on purpose, the 12 agents named in `./source.md` (audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser) pin `claude-gw-tier1b`, the two owner exceptions `auggie-reviewer` and `eval-suite-author` name `opus`, the other agent files say `inherit`, and the skill and command files that have a frontmatter `model:` line name an alias. Keep the rest of the file as it is. Run `make sync-dev` after the edit.
31	
32	Acceptance criteria:
33	- The paragraph in `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` names the six issue workers and judges, the 12 agents above with `claude-gw-tier1b`, the two `opus` owner exceptions and the `inherit` agents, and no longer says that only the issue workers and judges pin a picker ID.
34	- Each count and name in the paragraph matches the live agent files: `grep -h "^model:" src/superclaude/agents/*.md | sort | uniq -c` shows 12 lines with `claude-gw-tier1b` plus the three issue-worker and three issue-judge pins, two `opus`, and the rest `inherit`; the task output records that command's output in `./artifacts/t1-model-lines.txt`.
35	- The tests that read this file still pass: the tests found with `grep -rln "sc-issue-protocol/refs/tiers\|refs/tiers.md" tests` plus `tests/skills/test_model_alias_policy.py`, run with the settings of the Constraints, with the result in `./artifacts/t1-tests.log`.
36	- `make verify-sync` passes after `make sync-dev`, so the ignored `.claude/` copy of `refs/tiers.md` equals the source.
37	
38	## Phase 2: Make the cleanup-audit text and its guard agree
39	
40	## Task 2: Extend the cleanup-audit guard test to reject the word Sonnet
41	
42	In `tests/skills/test_model_alias_policy.py`, change `test_cleanup_audit_docs_match_the_audit_scanner_pin` (it asserts `audit-scanner` names `claude-gw-tier1b`, then lists the files under `src/superclaude/skills/sc-cleanup-audit-protocol` plus `src/superclaude/commands/cleanup-audit.md` that contain "Haiku") so that it also fails for any of those files that contains "Sonnet". Keep the function name and the `audit-scanner` assertion, update the docstring so it says the cleanup-audit docs name neither Haiku nor Sonnet because the audit agents' model is set in their agent files, and keep the failure message naming the files. Write the check so a failure names each offending file (a list of relative paths, as the test does today).
43	
44	Acceptance criteria:
45	- Before Task 3 runs, `test_cleanup_audit_docs_match_the_audit_scanner_pin` fails and the failure lists exactly `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` and `src/superclaude/commands/cleanup-audit.md`; the failing run is saved in `./artifacts/t2-red.log`.
46	- Every other test in `tests/skills/test_model_alias_policy.py` still passes in the same run (only that one test fails).
47	- `uv run ruff format --check tests/skills/test_model_alias_policy.py` and `make lint` pass.
48	
49	## Task 3: Replace the word Sonnet in the eight cleanup-audit lines
50	
51	Depends on: Task 2
52	
53	Read each line, then change only the word that the move makes false and keep every other word. The eight lines are: `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` lines 68 ("`audit-scanner` (Sonnet), ... `audit-analyzer` (Sonnet), ... `audit-comparator` (Sonnet)"), 95 ("audit-scanner (Sonnet, Pass 1)" and the four others on that line) and 114 ("Uses Sonnet agents"); `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` lines 77, 78 and 79 ("Sonnet agents" on each of the three pass lines); `src/superclaude/commands/cleanup-audit.md` lines 46 ("Pass 1 (Sonnet surface scan ...", "Pass 2 (Sonnet structural audit", "Pass 3 (Sonnet cross-cutting comparison") and 56 ("Uses Sonnet agents"). Use wording that stays true when the model changes, for example "the audit agents" or "(model set in the agent file)", the same way in all three files, and write no picker id and no model name. Run `make sync-dev` after the edits.
54	
55	Acceptance criteria:
56	- `grep -rn "Sonnet" src/superclaude/skills/sc-cleanup-audit-protocol src/superclaude/commands/cleanup-audit.md` prints nothing, and `git diff` for the three files shows only the lines named above changed.
57	- `test_cleanup_audit_docs_match_the_audit_scanner_pin` and `test_tier_ids_appear_only_in_allowed_paths` in `tests/skills/test_model_alias_policy.py` pass.
58	- The tests that read the three files pass: those found with `grep -rln "sc-cleanup-audit-protocol\|cleanup-audit.md" tests` plus `tests/skills/test_model_alias_policy.py`, run with the settings of the Constraints, with the result in `./artifacts/t3-tests.log`.
59	- No sentence in the three files still contradicts the audit agents' model line: each edited line reads correctly on its own.
60	- `make verify-sync` passes after `make sync-dev`, so the ignored `.claude/` copies of the three files equal their sources.
61	
62	## Phase 3: Correct the developer guide
63	
64	## Task 4: Rewrite the `model:` paragraph of the developer guide
65	
66	Edit the paragraph of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` that begins "The optional `model:` field is read by Claude Code as an alias" (line 414 at the time of writing; locate it by that text). It says `tests/skills/test_model_alias_policy.py` requires `opus`, `sonnet`, `haiku` or `inherit` except for the allow-listed issue workers. Read the test (`ALIASES`, `ISSUE_WORKER_PINS`, `OWNER_MODEL_PINS`, `test_frontmatter_model_is_an_alias_when_present`, `test_every_agent_has_an_explicit_model_outcome`, `test_plugin_agent_copies_carry_their_sources_model_line` and the rule that lets an ordinary agent name a known tier picker id) and the live agent files, then rewrite the first two sentences so they are true: the test requires an explicit `model:` outcome for every agent file; an agent file may name an alias, `inherit` or a known ccsession tier picker ID such as `claude-gw-tier1b` (the 12 agents named in `./source.md` do), the issue workers and judges and the two `opus` exceptions are allow-listed, and each plugin agent copy carries its source's model line. Keep the last two sentences of the paragraph unchanged ("The Agent call's `model` parameter accepts aliases only and overrides the frontmatter. So a skill that needs a pinned tier spawns the agent by `subagent_type` and must not pass `model`."). Do not touch line 485 or any other paragraph.
67	
68	Acceptance criteria:
69	- The paragraph no longer says the test requires only `opus`, `sonnet`, `haiku` or `inherit` and names the picker-id case, the allow-lists and the plugin-copy parity test, each matching the test file as it is on disk.
70	- The last two sentences of the paragraph are byte-identical to the text before the edit, and `git diff` for `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` shows changes only inside that one paragraph.
71	- Tests that read the developer guide pass: those found with `grep -rln "Developer-Guide-Commands-Skills-Agents" tests`, run with the settings of the Constraints, with the result in `./artifacts/t4-tests.log` (if `grep` finds none, the log says so).
72	
73	## Phase 4: Record the reflect decision
74	
75	## Task 5: Write the owner-decision note about reflect's per-call models
76	
77	Create `.dev/issues/916/reflect-per-call-model-note.md`. Read `src/superclaude/skills/sc-reflect-protocol/SKILL.md` around section 7.1 (reviewer composition, where `reflect-reviewer` is started with per-call model aliases) and section 11.3 (blind calibration, where a model class is picked for `confidence-calibrator`), and `.dev/issues/916/caller-override-inventory-tiers.md` (which already lists these callers if present on this branch). The note states, with the file and line number of each passage read from the live file: that a per-call model beats the agent file's `model:` line, so these two paths do not use `claude-gw-tier1b`; that this is a design choice of the reflect protocol (heterogeneous reviewer classes, disjoint calibrator class) and not stale text; that changing it would change reflect's behaviour and is therefore left unchanged here; and the one question for the owner (whether reflect should keep passing a per-call model for these two agents, or leave the choice to the agent file). It is written for the pull request description to quote. The reflect `SKILL.md` is not edited.
78	
79	Acceptance criteria:
80	- `.dev/issues/916/reflect-per-call-model-note.md` exists, cites `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 and section 11.3 each with a line number that matches the live file, and ends with the single owner question.
81	- `git diff --stat` for `src/superclaude/skills/sc-reflect-protocol/SKILL.md` is empty and no file under `src/superclaude/agents/` or `plugins/superclaude/` changed in this plan.
```

### .dev/reflect/pre-docsScope-20261201095932/artifacts/coverage-matrix.md:1-30
```markdown
1	# Coverage matrix (UC-1, Step 1B.0)
2	
3	Pass 1 (regex `R-|REQ-|SPEC-|T-` ids): 0 parsed ids in source.md. parsed_count = 0.
4	Pass 2 (inference): 13 rows (12 in scope, 1 excluded by the spec itself), so inferred_count (13) > parsed_count (0): `coverage_degraded: parsed-sparse`, the Tier-1 stop is forbidden (Step 1B.2b), route to Tier 2.
5	Matching note: the deterministic content-word containment script was not run (no CLI call made); the mapping below is a manual orchestrator mapping, recorded as `degraded_components: coverage-mapping:manual`.
6	
7	Spec = `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md` (every citation is a line of that file). Plan = `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md`.
8	
9	| id | source | quote (verbatim, spec) | citation | mapped task / section | result |
10	|---|---|---|---|---|---|
11	| INF-001 | inferred | "Rewrite it so it says the issue workers, the issue judges and those 12 agents pin a picker ID, the two `opus` owner exceptions and any remaining alias agents name an alias, and the rest say `inherit`." | source.md:11 | Task 1 | covered |
12	| INF-002 | inferred | "Read the test first (allow-lists and the rule for ordinary agents) and state only what it enforces." | source.md:11 | Task 1 | covered |
13	| INF-003 | inferred | "Replace \"Sonnet\" with wording that stays true when the model changes, for example \"the model set in the agent file\" or plain \"audit agents\"." | source.md:12 | Task 3 | covered |
14	| INF-004 | inferred | "Eight lines in three files:" (SKILL.md 68, 95, 114; final-report.md 77, 78, 79; cleanup-audit.md 46, 56) | source.md:12 | Task 3 | covered |
15	| INF-005 | inferred | "Do NOT write a picker id (for example `claude-gw-tier1b`) in these files" | source.md:12 | Task 3, Constraints bullet 3 | covered |
16	| INF-006 | inferred | "Make it also reject \"Sonnet\" (same file list), update its docstring, keep the name. It must fail on the pre-edit text of item 2 and pass after it." | source.md:13 | Task 2 (red log), Task 3 (green) | covered |
17	| INF-007 | inferred | "make the sentence true: ordinary agents may also name a known ccsession tier picker id (the 12 agents above do), the issue workers and judges and the two `opus` exceptions are allow-listed, and the plugin copies carry their source's model line" | source.md:14 | Task 4 | covered |
18	| INF-008 | inferred | "Keep the last two sentences (the Agent call's `model` parameter and the rule for skills)." | source.md:14 | Task 4 | covered |
19	| INF-009 | inferred | "The plan must leave both sections as they are and the pull request description must list this as a decision for the owner." | source.md:15 | Task 5 (note file for the PR text); Constraints bullet 2 | covered |
20	| INF-010 | inferred | "Edit only the files named in items 1 to 4, and `.dev/issues/916/` for evidence." | source.md:19 | Constraints bullet 1 | covered |
21	| INF-011 | inferred | "Do not touch the 1020 branch, any agent file, any `model:` line, `effort:`, `tools:` or `permissionMode:` line." | source.md:21 | Constraints bullets 2 and 4 | covered |
22	| INF-012 | inferred | "Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`." and the local gates (`make lint`, `uv run ruff format --check`, the covering tests, empty `XDG_CONFIG_HOME`, `uv run --with ruff pytest`) | source.md:22-23 | Tasks 1, 2, 3, 4 acceptance; Constraints bullets 5 and 6 | covered |
23	| INF-013 | inferred | "Commit locally on `clayphi/issue-916-docs`. Do not push. Do not open a pull request. Do not merge." and the section "Outside the plan (done by the agent afterwards)" | source.md:24, 26-28 | none: commit and rebase belong to the agent afterwards; Constraints bullet 4 states no push | excluded-by-spec (commit) / covered (no push) |
24	
25	coverage_pct (parsed-only): null (0 parsed rows)
26	coverage_pct_union: 12/12 in-scope rows covered = 1.0 (INF-013 is excluded by the spec's own "Outside the plan" section and not counted)
27	unmapped_requirements: []
28	unmapped_requirements_union: []
29	S_dev_density (union, UC-1): 0/13 = 0.0
```

### tests/skills/test_model_alias_policy.py:340-355
```python
    text = (SRC / "skills/sc-issue-protocol/refs/chains.md").read_text(encoding="utf-8")
    steps = re.findall(r"`(/sc:brainstorm[^`]*)`", text)
    assert len(steps) >= 2
    assert [step for step in steps if "--models" in step] == []


def test_cleanup_audit_docs_match_the_audit_scanner_pin() -> None:
    """audit-scanner names tier 1b, so the cleanup-audit docs do not say Haiku."""
    assert _frontmatter_model(SRC / "agents/audit-scanner.md") == "claude-gw-tier1b"
    files = [
        *sorted((SRC / "skills/sc-cleanup-audit-protocol").rglob("*.md")),
        SRC / "commands/cleanup-audit.md",
    ]
    assert [_rel(p) for p in files if "Haiku" in p.read_text(encoding="utf-8")] == []


```

## Coverage slice

All 13 rows of the matrix above (small plan: every reviewer sees every row).
