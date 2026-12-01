# Grounding digest: estimator build (issue 721, phases P1 and P2 files)

- Worktree: `/home/coder/workspaces/worktrees/IronClaude/issue-721`, branch `clayphi/issue-721`
- HEAD when read: `44e87731900b9f092110659e434603a23dafc869` (committed 2026-11-28T15:10:33-06:00)
- Read on: 2026-12-01. Read-only research; this is the only file written.
- Design read: `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (311 lines, sections 1 to 12).
- Method: every `path:line` below was read with Read, Grep or a read-only shell command in this session. Anything not read is marked UNVERIFIED. Codegraph was not needed (all questions were file-text questions).
- Convention: "skill" means `src/superclaude/skills/sc-issue-protocol/`. Paths are repo-relative.

Contents: 1 skill layout, 2 claim.md and restated copies, 3 tests, 4 agents, 5 hooks, 6 CLI, 7 P0 tools, 8 build and sync, 9 prerequisites state, 10 where the design and the code disagree.

---

## 1. Skill folder layout

Files and sizes (bytes, from `find -printf`; line counts from `wc -l`):

| Path | Bytes | Lines |
|---|---|---|
| `SKILL.md` | 28089 | 199 |
| `refs/chains.md` | 4903 | 40 |
| `refs/claim.md` | 29107 | 151 |
| `refs/create.md` | 14623 | 101 |
| `refs/labels.md` | 5108 | 67 |
| `refs/tiers.md` | 5675 | 58 |
| `scripts/clickup_claim.py` | 11527 | 270 |
| `scripts/orca_worktree.py` | 75328 | 1950 |
| `scripts/origin_repo.py` | 7162 | 195 |
| `templates/` (15 files) | | `accuracy-check-comment.md`, `claim-comment.md`, `create-review-comment.md`, `description.md`, `draft-notes.md`, `flags-decision.md`, `issue-bug-complex.md`, `issue-bug-simple.md`, `issue-feature-complex.md`, `issue-feature-simple.md`, `issue-summary.md` (1024 B), `launch-prompt.md`, `next-steps.md`, `recommend-record.md`, `scout-report.md` (1449 B) |

- There is no `data/` folder in this skill and no skill under `src/superclaude/skills/` has a `data/` folder (`find src/superclaude/skills -maxdepth 2 -type d -name data` printed nothing). The only `data/` folder under `src/superclaude` is `src/superclaude/cli/review/data/`.
- There is a `scripts/` folder (three `.py` files). It has no `__init__.py`.
- SKILL.md has a "Files of this skill" table at `SKILL.md:24-50` (header `SKILL.md:26-27`; script rows `SKILL.md:33-35`; template rows `SKILL.md:36-50`; refs rows `SKILL.md:28-32`). `SKILL.md:199` lines against the 500-line cap at `tests/skills/test_issue_protocol.py:144`.

Exact call form of the existing scripts (all `uv run --no-project python "<skill base>/scripts/<name>.py" ...`):

| Script | Call in `refs/claim.md` | Also |
|---|---|---|
| `origin_repo.py` | `claim.md:14`: `uv run --no-project python "<skill base>/scripts/origin_repo.py" --claim "<argument>"` | `SKILL.md:72`, `SKILL.md:84`, `refs/create.md:13` (no `--claim`) |
| `orca_worktree.py preflight` | `claim.md:17` | `SKILL.md:84` |
| `clickup_claim.py` | `claim.md:51`: `... "<skill base>/scripts/clickup_claim.py" --issue-url <url> --issue-number <N> --repo <R> > "<D>/clickup.json"` | `SKILL.md:87` |
| `orca_worktree.py prompt` | `claim.md:84`: `... prompt --template "<skill base>/templates/launch-prompt.md" --level <L> [--submit] [--stage <stage>] --number <N> --repo <R> --source "<D>" --out "<D>/launch-prompt.md"` | |
| `orca_worktree.py worktree` | `claim.md:103` | |
| `orca_worktree.py launch` | `claim.md:122` | |

- `origin_repo.py` header (`origin_repo.py:1-30`): shebang `#!/usr/bin/env python3`, "Standard library only", module docstring with usage. It is the model for the stdlib-only scripts.
- Tests per script: `origin_repo.py` is tested by `tests/skills/test_issue_repo_resolution.py` (loaded by path with `importlib.util.spec_from_file_location`, lines 15-21) and `tests/issue_watch/test_origin_parity.py`; `orca_worktree.py` by `tests/skills/test_issue_orca_worktree.py` (fake `orca` on PATH, docstring lines 1-5) and `tests/skills/test_issue_l2_install.py`; `clickup_claim.py` by `tests/skills/test_clickup_claim.py`.

## 2. `refs/claim.md`

### 2.1 Wave 4 shape (the design's "numbered steps" do not exist in this file)

- `claim.md:54` heading `## Wave 4: accuracy check and summary`.
- `claim.md:56` one paragraph: "Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `complex` (default D8), with the job "accuracy check and summary", ..." This is where the accuracy job is spawned. It also holds the T1 to T2 fallback sentence.
- `claim.md:58-62` is a bullet list (not numbered): the worker "checks each concrete claim" (:58), writes `accuracy-check.md` (:59), runs `/sc:analyze` when out of date (:60), "always writes `<D>/issue-summary.md` ... type, complexity, the effort estimate in hours using the rubric below (B3), the one `spec-route: design|brainstorm` line ..." (:61), "returns both paths" (:62).
- `claim.md:64` "Missing or empty file: retry the worker once, then STOP `E-WORKER-NO-OUTPUT` naming the missing path."
- `claim.md:66` heading `### Effort and complexity rubric (default D5)`.
- A new "step 4b" has no number to follow. The natural insertion point is between `claim.md:62` and `claim.md:64` (after the worker bullets, before the missing-output rule), or as a new `### Step 4b` heading before `claim.md:66`. The SKILL.md claim-mode list does have numbers: `SKILL.md:88` is item "5. **Wave 4, accuracy check and summary.**" (the numbers there are step counts of the whole claim, not Wave numbers).
- No test indexes the Wave 4 text by position: `grep` for `_wave(claim, 4)` and `Wave 4` in `tests/skills/test_issue_protocol.py` found none. `tests/skills/test_issue_worker_agents.py:375-380` holds `_OLD_WAVE_4_LINE` (a negative fixture for the old pre-rename text, not a pin of the current text).

### 2.2 Rubric lines

- `claim.md:66-74` exactly as the design says (66 heading; 68 header row `| Complexity | Rule |`; 70 `| simple | up to 4 hours of work in one area |`; 71 `| medium | over 4 and up to 16 hours |`; 72 `| complex | over 16 hours, or more than one subsystem, or a security or data-migration change |`; 74 `Effort is always recorded in hours.`).

### 2.3 Wave 5 step 3 (launch-level sentences)

- `claim.md:76` heading `## Wave 5: next steps (orchestrator)`. Steps: 1 at `:80`, 2 at `:81`, 3 at `:82`, 4 (plan boundary) at `:83`, 5 (render launch prompt) at `:84`, 6 at `:85`. Step 3 is one long line, `claim.md:82`. It begins `3. Resolve the level `<L>`.` and its sentences, in order:
  1. "When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs."
  2. "When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`."
  3. "If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`."
  4. "Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours."
  5. "Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`."
  6. "`--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`."
- A label "Launch level rule" would go at the start of `claim.md:82`, i.e. between `3. ` and `Resolve the level`. See section 3 for why that is safe for the pinned test.

### 2.4 Every place of the 16-hour rule, "Effort estimate", "Complexity", "Launch level"

**16-hour rule (restated copies the deferred switch commit would change):**

| Where | Line | What it restates |
|---|---|---|
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | 71, 72 | the rubric bands (4 and 16 hours) |
| same | 82 | Wave 5 step 3 (above) |
| `src/superclaude/commands/issue.md` | 43 | `--pipeline` flag-table row: "a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree` (the rule is in the skill, `refs/claim.md`)" |
| `src/superclaude/core/HOW-WE-WORK.md` | 301 | "with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify" |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | 301 | byte copy of the line above (the plugin guide copy; `tests/commands/test_routing_plugin_parity.py:36-44` pins that it equals the src guide, and `tests/skills/test_issue_protocol.py:1328` `test_guide_row_mentions_the_blocker_check_and_the_plugin_copy_matches` reads both) |
| `docs/user-guide/commands.md` | 327 | flag-table row, same wording as `issue.md:43` |
| `docs/designs/sc-issue-claim-pipeline-flag.md` | 21, 43, 45, 66, 78, 87 | "amended 2026-11-18 (second)" notes and the examples line |
| `docs/designs/sc-issue-command.md` | 44, 68, 451 | line 44 and 68 the same amendment; line 451 is the table row `D5` with the rubric bands |

Not restated: `SKILL.md` has no "16 hours". `SKILL.md:17` says "the rule is in `refs/claim.md`, Wave 5" and `SKILL.md:88` says "(effort in hours)" and "when `scout.md` says `complex`". The design's section 6 row lists `SKILL.md` among files with a restated 16-hour rule; the code has no such restatement (it has the `says `complex`` spawn rule instead). `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1557` contains the words "launch level" (the `--pipeline` and `--level` flags) but not the 16-hour rule.

Related "complex spawns T1" restatements the switch commit also removes (design section 6, FR-37, FR-41): `claim.md:56` ("sizes the issue `complex`"), `SKILL.md:88` ("scout.md says `complex`"), `src/superclaude/agents/issue-worker-t1.md:3` (description "complex claims") and `:21`, `src/superclaude/agents/issue-worker-t2.md:21`, `refs/tiers.md:15` ("accuracy check and summary on complex claims").

**"Effort estimate"** (exact phrase) in the skill: `refs/claim.md:82`; `templates/issue-summary.md:9`; `templates/claim-comment.md:10` (`- **Effort estimate:** <hours> hours`); `templates/next-steps.md:14`. Nothing under `docs/` has the phrase. Test pin: `tests/skills/test_issue_protocol.py:903`.

**"Complexity"** in the claim path: `claim.md:31` (scout "first complexity guess"), `:61`, `:66`, `:68`, `:80`, `:81`, `:82`, `:93`; `templates/issue-summary.md:8` (`- Complexity: <simple | medium | complex> (rubric: `refs/claim.md`)`); `templates/claim-comment.md:11`; `templates/next-steps.md:15`; `templates/scout-report.md:37` (First guesses). Many more hits are create-mode (the GitHub "Complexity" issue field): `refs/create.md:20,36,38,92,97`, `refs/labels.md:7,28,30,43,48,55`, `SKILL.md:3,9,18,99,100,103,146,178,195`, `templates/flags-decision.md:11`, `templates/scout-report.md:50`, `templates/issue-feature-complex.md:64,66,67`, `refs/chains.md:9,33,35`, `templates/launch-prompt.md:42`, `src/superclaude/commands/issue.md:4,6,17,98,103`. These are a different thing (the issue-field value) and the estimator build must not touch them. In `docs/`: `docs/designs/sc-issue-command.md` has 26 hits, `docs/user-guide/commands.md` 2, `docs/designs/issue-watcher-status-pipelines.md` 3.

**"Launch level"** (the phrase): not in the skill folder. In `src/superclaude` it appears only in `hooks/scripts/launch-level-guard.sh:60,64,92` and `skills/sc-implement-protocol/refs/commit-step.md:162` (and the plugin mirrors of both). The skill calls the thing "the level `<L>`" (`claim.md:82`, `:84`, `:124`). In docs: `docs/designs/issue-watcher-status-pipelines.md:1,5`, `docs/designs/issue-watcher.md:946`, `docs/designs/sc-issue-claim-pipeline-flag.md:1`, `docs/designs/sc-issue-launch-level-hook.md:241,242,249`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1557`. The label "Launch level rule" is therefore new text, not a rename.

Consumers that read the summary lines: `src/superclaude/cli/issue_pipeline/brief.py:7` and `cli/issue_pipeline/templates/worker-brief.txt:3` read only the `spec-route:` line; no Python under `cli/issue_pipeline` or `cli/issue_watch` reads `Complexity` or `Effort` (`grep -rnE 'Complexity|Effort'` printed nothing). `tests/issue_pipeline/test_brief.py:104-111` pins `spec-route` in the template and claim ref (see section 3).

## 3. Tests that pin these texts

### 3.1 `tests/skills/test_issue_protocol.py` lines 878 to 927 (the Wave 5 step 3 pins)

`test_default_level_is_full_and_only_worktree_waits_for_a_person` (878-892):

```
wave5 = _wave(claim, 5)
assert "(explicit)" in wave5 and "(default: " in wave5 and "16 hours" in wave5      # :884
assert "`<L>` is the same level as in Wave 5." in _wave(claim, 8)                    # :885
```

`test_default_level_rule_is_bug_full_complex_feature_worktree` (895-927), the pin the design calls 895-927:

```
next_steps = wave5.index("Write `<D>/next-steps.md`")            # :898
start = wave5.index("Resolve the level `<L>`")                   # :899
boundary = wave5.index("Set the plan boundary")                  # :900
assert next_steps < start < boundary                             # :901
rule = wave5[start:boundary]                                     # :902
for token in ("`Type`", "`Complexity`", "`Effort estimate`", "issue-summary.md"):  # :903-904
    assert token in rule
assert rule.index("cannot be read") < rule.index("`full` for a bug")                # :905
assert "`<L>` is `worktree` and no other check runs" in rule                         # :906
assert "also gets `worktree`" in rule                                                # :907
assert ("`full` for a feature whose complexity is `simple` or `medium` and whose "
        "effort is 16 hours or less") in rule                                        # :908-911
assert ("`worktree` for a feature whose complexity is `complex` or whose effort "
        "is over 16 hours") in rule                                                  # :912-915
assert "an explicit value always wins" in rule                                       # :916
assert "Hold one line and print nothing yet" in rule                                 # :918
assert "Print one line" not in rule                                                  # :919
```

then 920-927 pin the `launched`, `already_launched` and failed-worktree bullets of the Final output (`Print the `Level:` line of Wave 5 with this result.`, `` `Level: <stored level> (stored)` ``, `the stored level wins`, `print no `Level:` line`).

Reading of the order: the slice is cut at the first occurrence of "Write `<D>/next-steps.md`" (step 2, `claim.md:81`), "Resolve the level `<L>`" (step 3) and "Set the plan boundary" (step 4, `claim.md:83`). A label such as "Launch level rule:" placed before "Resolve the level `<L>`" in step 3 leaves all three `index` results in the same order and keeps every substring inside `rule`. A label placed after "Resolve the level" would also be inside `rule`. Only a label that breaks one of the quoted substrings (or inserts the words "Write `<D>/next-steps.md`" or "Set the plan boundary" earlier) fails the test. Note `:899` searches the phrase "Resolve the level `<L>`", so the label must not rename that phrase.

### 3.2 Other tests that read `refs/claim.md`, `templates/issue-summary.md`, `refs/tiers.md`, or list skill, agent or hook files

`tests/skills/test_issue_protocol.py` (defined helpers at 115-131 and 237-241: `_text`, `last_nonempty_line`, `headings`, `chain_rows`, `_wave`):

| Test (line) | What it pins | Effect of the build |
|---|---|---|
| `test_every_named_path_exists_and_every_file_is_named` (147-157) | globs `refs/*.md`, `templates/*.md`, `scripts/*.py` on disk (:152) and requires `SKILL.md` to name each (regex `_SKILL_PATH` at :110: `(?:refs|templates|scripts)/[A-Za-z0-9_.-]+\.(?:md|py)`) | a new `refs/estimate.md`, `scripts/estimate_filter.py` and `scripts/estimate_lookup.py` fail it until `SKILL.md` names them. `data/*.json` is not covered by the regex or the glob. |
| `test_all_five_refs_exist` (224-231) | exact list of 5 refs: chains, claim, create, labels, tiers | **fails** when `refs/estimate.md` is added; must be edited |
| `test_st5_orca_script_is_named_in_the_files_table_and_exists` (244-248) and `test_st5_launch_prompt_template_is_in_the_files_table_and_exists` (288-292) | `len(list(REFS.glob("*.md"))) == 5` at :248 and :292 | **fail** when a sixth ref is added |
| `test_skill_frontmatter_and_size` (137-144) | `< 500` lines of `SKILL.md`, `allowed-tools` text | SKILL.md has 199 lines; room for the new table rows |
| `test_spawn_rule_text_present` (160-164) and `test_analyze_lookup_names_both_copies` (171-178) | parametrized over `[SKILL, *REFS.glob("*.md")]`: each ref must contain "never pass the `model` parameter" (:39 `SPAWN_RULE`); each line naming `~/.claude/commands/sc/analyze.md` must also name the project copy | **a new `refs/estimate.md` must contain the spawn-rule sentence** or `test_spawn_rule_text_present` fails for it |
| `test_st4_markdown_orca_command_lines_have_no_forbidden_flag` (516-530) | scans `[SKILL, *REFS.glob, *TEMPLATES.glob]` (:517) for forbidden Orca flags | new refs and templates are scanned automatically |
| `test_every_gh_issue_pr_label_mention_carries_repo` (936-938) | `_FORK_FILES = [SKILL, *REFS.glob("*.md"), *AGENTS]` (:933); every `gh issue|pr|label` mention names `--repo` | new ref must follow; `AGENTS` is the explicit 3-worker list (:37) so a new agent file is not scanned here |
| `test_no_brace_placeholder` (941-958) | `SKILL_DIR.rglob("*")` incl. any `data/` file: no `{owner}/{repo}` | the table JSON is scanned (UTF-8 errors skip) |
| `test_no_source_tree_path_in_skill_files` (972-983) | every file under `SKILL_DIR.rglob("*")` must not contain `src/superclaude/` | applies to `data/estimate-table.json` and the new scripts and ref (design 3.3 relies on this) |
| `test_posted_template_ends_with_marker` (726) | posted templates end with their marker | `issue-summary.md` is not in `POSTED_MARKERS` (:103-108), so the template may gain the marker block |
| `test_st7_plan_boundary_line_and_the_k_rule` (542), `test_st9_*` (556-621), `test_pipeline_none_*` (621-660), `test_st10_*` (664) | other claim.md Wave 5, 6 and Final output pins | unaffected by Wave 4 additions |
| `test_blocker_check_*` (1192-1330) | Wave 2 item order | unaffected |

`tests/skills/test_issue_worker_agents.py`: `WORKERS` dict is explicit, three names (:21-26); `test_tools_exclude_edit` pins `["Read","Grep","Glob","Write","Bash"]` (:101-106) for those three only; `worker_instruction_texts()` (:409-428) reads the three agents, `SKILL.md`, every `refs/*.md` and the `issue.md` Outputs table; `test_worker_written_names_avoid_harness_block` (:472-492) and `test_old_summary_path_is_gone` (:495-503, scans every `templates/*.md`) apply to any new `.md` name in a code span (a new file named `output.md` and `input.md` are fine; names starting with REPORT, SUMMARY, FINDINGS or ANALYSIS are refused by `_HARNESS_REPORT_NAME`). `PLAN_SECTIONS_RULE` and `gh_lines_missing_repo` (:34, :45) are shared helpers.

`tests/skills/test_issue_t1_fallback.py`: `DOCS` lists SKILL.md, tiers.md, claim.md, create.md (:17) for the T1 to T2 fallback wording ("T1 -> T2 fallback" at `refs/tiers.md:34`, `claim.md:56`, `SKILL.md:64,168`); `:65-69` scans `SKILL.rglob("*")` for `.md`, `.py`, `.json` files and requires no `claude-gw-tier1a`.

`tests/skills/test_model_alias_policy.py`:
- `ISSUE_WORKER_PINS` dict (:29-33) maps `src/superclaude/agents/issue-worker-t3|t2|t1.md` to their pins; `test_frontmatter_model_is_an_alias_when_present` (:83-101) fails any agent whose frontmatter `model:` is neither an alias nor in that dict. **A new `issue-estimator.md` with `model: claude-gw-tier2` fails until it is added to `ISSUE_WORKER_PINS`.**
- `TIER_TEXT_ALLOWED` (:38-44) is built from `ISSUE_WORKER_PINS` plus `src/superclaude/skills/sc-issue-protocol/` (so `refs/estimate.md` and `refs/tiers.md` may name `claude-gw-tier*`); `test_tier_ids_appear_only_in_allowed_paths` (:104-119) scans `agents`, `commands`, `skills`, `cli`, `hooks`, `core` text files, so the same dict must list the new agent.

`tests/skills/test_worker_contract.py`: `AUDIT_ROOTS` = `src/superclaude/{skills,commands,agents}` (:1886-1890). `WRITE_VERB_RE` (:1894-1897) matches `git add|commit|push|merge|stash|update-ref|worktree add|remove` and `gh pr|gh api` in every text file there; `_scan_write_verbs` (:1927-1948) walks `root.rglob("*")`; `_check_all_classified` (:1951-) fails when a hit has no entry in `WRITE_VERB_CLASSIFICATION`. New files in the skill or agents folder (including the filter, lookup script, `refs/estimate.md`, the agent) must avoid those verbs or be classified; `src/superclaude/cli/` is not an audit root. Example entries: `:3069-3099` for the issue workers and SKILL.md.

`tests/issue_pipeline/test_brief.py:16-19,104-111`: `SUMMARY_TEMPLATE` and `CLAIM_REF` paths; asserts `"- spec-route: <design | brainstorm> [em dash] <one-line reason>" in summary`, claim.md contains `` `spec-route: design|brainstorm [em dash] <reason>` ``, "only when the complexity is Simple or Medium" and "every Complex issue, is `brainstorm`". Any edit to `claim.md:61` or `issue-summary.md:10` must keep these strings (the switch commit changes who writes the line, per DD-7).

`tests/commands/test_issue_command.py`: `:13` `SKILL` path; `:170` pins the flag-table cell "`full` or `worktree`, picked from the issue"; `:245` `` "`refs/claim.md`" in text ``; `:261` activation text.

`tests/issue_watch/test_marker_contract.py:20` (`FILES = (Path("refs") / "claim.md", Path("templates") / "claim-comment.md")`, marker contract); `tests/issue_watch/test_origin_parity.py`; `tests/cli/test_issue_body_templates.py`; `tests/org_rulesets/test_page.py:13` (reads `.dev/issues/838/issue-summary.md`); `tests/skills/test_issue_orca_worktree.py:1789,2184` read `refs/claim.md` (`.split("## Final output")`); `tests/core/test_how_we_work_routing_table.py` and `tests/core/test_how_we_work_worktree_policy.py` read the guide.

`tests/skills/test_clickup_claim.py`, `test_issue_repo_resolution.py`, `test_issue_l2_install.py`: script tests, load the scripts by path.

No test pins `refs/tiers.md` text except `test_issue_t1_fallback.py` (DOCS list, "no fallback for T3 or T2" at `refs/tiers.md:42` via `test_tiers_says_no_fallback_for_t3_or_t2`, `:48-49`; the FALLBACK_LINE at `:43-45`) and the tier-text allow-list above. Adding a tier row for the estimator to `refs/tiers.md:11-15` is free of test pins; the "no fallback" sentence is at `refs/tiers.md:42` and must keep the exact text "no fallback for T3 or T2".

### 3.3 Naming pattern and helpers for the new `test_issue_estimate_*.py` files

- Location: `tests/skills/` (has `__init__.py`, so modules import as `tests.skills.<name>`, as `test_issue_protocol.py:25` does with `from tests.skills.test_issue_worker_agents import ...`). Existing pattern: `tests/skills/test_issue_<topic>.py` (`test_issue_l2_install.py`, `test_issue_orca_worktree.py`, `test_issue_protocol.py`, `test_issue_repo_resolution.py`, `test_issue_t1_fallback.py`, `test_issue_worker_agents.py`, `test_issue_create_question_scenarios.py`). So `test_issue_estimate_lookup.py`, `test_issue_estimate_filter.py`, `test_issue_estimate_guard.py` (or the guard under `tests/hooks/`, below) fit.
- Script tests load by path: `importlib.util.spec_from_file_location(name, _SCRIPT)` + `module_from_spec` + `exec_module` (`test_issue_repo_resolution.py:15-21`); subprocess runs with `sys.executable` (same file imports `subprocess`, `sys`).
- Hook tests live in `tests/hooks/` (has `__init__.py`) as `test_<hook-name>.py`; they run the real script with `subprocess.run([BASH, str(HOOK)], input=<json bytes>, capture_output=True, env=env)` with HOME in `tmp_path` (`tests/hooks/test_block_bare_python.py:21-47`); a payload is `{"tool_name": ..., "tool_input": {...}}`.
- Shared helpers: none in `tests/skills/conftest.py` (the file does not exist; `ls tests/skills` shows no conftest). Root `tests/conftest.py` has session-autouse `_pollution_snapshot` (:28), autouse `_redirect_reflexion_writes(tmp_path, monkeypatch)` (:82), and plain fixtures `sample_context`, `low_confidence_context`, `sample_implementation`, `failing_implementation`, `temp_memory_dir` (:120-205). The `GhHarness` and `check_gh_args` helpers exist only in `.dev/estimation/tools/conftest.py` today.
- `tests/estimate/` does not exist (`ls tests/estimate` failed). `tests/cli/` has no `__init__.py`; `tests/skills`, `tests/hooks`, `tests/recommend`, `tests/sweep`, `tests/issue_watch` do. The design (section 8 step 1) says "`tests/estimate/` fixtures"; P0 tests currently live in `.dev/estimation/tools/test_*.py` (section 7).

## 4. Agents

- `src/superclaude/agents/issue-worker-t2.md` frontmatter (`:1-7`): `name: issue-worker-t2`, `description: ...`, `category: analysis`, `tools: Read, Grep, Glob, Write, Bash`, `model: claude-gw-tier2`. No `effort`, no `permissionMode` (pinned absent by `test_issue_worker_agents.py:109-114`). `issue-worker-t3` carries `effort: low` (`test_issue_worker_agents.py:85-92`). Body structure: heading, spawn paragraph (`:11`), "Your files are tool inputs, not reports" (`:13-15`), "Jobs for this tier" (`:17-24`), "Rules" (`:26-35`).
- The estimator agent per design 5.1 (tools `Read, Grep, Glob, Write`, no Bash) is new; no agent file today lists exactly that set.
- No agent file declares frontmatter `hooks:` (`grep -n "hooks:" src/superclaude/agents` printed nothing). So the frontmatter-hook route is first use in the repo; no test, installer path or pattern exists for it. Whether Claude Code honours it is UNVERIFIED here (the design cites the docs; not re-read).
- Installation: `src/superclaude/cli/install_agents.py:38-40` globs `agent_source.glob("*.md")` minus `_EXCLUDE_FILES = {"README.md", "__init__.py"}` (:14); copy at `:70-71` (`shutil.copy2`); a forced overwrite backs up a differing file (`:58-68`, `backup_if_differs`). So a new `src/superclaude/agents/issue-estimator.md` installs with no code change. Listing helpers `list_available_agents` (:133-147).
- Dev sync: `Makefile:126-130` (sync-dev copies `src/superclaude/agents/*.md` to `.claude/agents/`); `Makefile:202-226` (verify-sync diffs both directions, flags a file only in `.claude/agents/`).
- Plugin: `plugins/superclaude/agents/` has 22 agent files and **no `issue-worker-*` file** (listing: `backend-architect` ... `workflow-reviser`, plus `__init__.py`). There is no `plugins/superclaude/skills/sc-issue-protocol`, and nothing under `plugins/superclaude` has `issue` in its path (`find plugins/superclaude -path '*issue*'` printed nothing). Plugin skills present: `confidence-check`, `sc-git-protocol`, `sc-implement-protocol`, `sc-recommend`, `sc-workflow-protocol`. See section 10.
- Tests that enumerate or constrain all agents: `tests/agents/test_tavily_tool_parity.py:24,35,106` (rglob over agents and skills for tavily ids; a no-tavily agent is unaffected); `tests/agents/test_codegraph_rosters.py:21-44` (four named agents only); `tests/audit/test_agent_regression.py:16` (named agents); `tests/cli/test_install_retired_files.py:93-94` (sets of command and agent stems against a retired list); `tests/skills/test_model_alias_policy.py` (section 3.2); `tests/skills/test_worker_contract.py` (section 3.2). No test asserts a total agent count (`grep "len(.*agents"` printed nothing).
- Docs that list agents by name: `src/superclaude/agents/README.md` (2 `src/superclaude` hits, an existing agents README; whether it has a roster table is UNVERIFIED) and `CHANGELOG.md` mention `issue-worker-t3`; `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` names the issue workers (UNVERIFIED whether a new agent needs a row).

## 5. Hooks

Layout of `src/superclaude/hooks/`: `README.md`, `__init__.py`, `auggie-projects.txt.example`, `hooks.json`, and `scripts/` with 17 shell scripts and 1 JS file: `auggie-flag-clear.sh`, `block-bare-python.sh`, `codegraph-session-start.sh`, `freshness-file-changed.sh`, `freshness-post-read.sh`, `freshness-pre-edit.sh`, `freshness-session-start.sh`, `freshness-subagent-start.sh`, `freshness-subagent-stop.sh`, `freshness-user-prompt.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh`, `pragmatic-subagent.js`, `reject-workspace-writes.sh`, `require-orca-worktree-agent.sh`, `run-ledger-record.sh`, `sc-recommend-phase0.sh`. The plugin mirror `plugins/superclaude/hooks/scripts/` holds 15 of these (missing: `pragmatic-subagent.js`, `reject-workspace-writes.sh`, `sc-recommend-phase0.sh`), plus `plugins/superclaude/hooks/hooks.json`.

Model PreToolUse guards:
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh` (39 lines, the simplest model): `set -u` (:15); `INPUT="$(cat 2>/dev/null || true)"` (:17); `TARGET="$(printf '%s' "$INPUT" | jq -r '.tool_input.file_path // empty' 2>/dev/null)"` (:20); no path means allow (`:23`); on a match prints the reason on stderr and `exit 2` (:31-36); else `exit 0` (:39). Decision contract at `:6-8`.
- `src/superclaude/hooks/scripts/block-bare-python.sh`: contract at `:9-14` ("allow -> exit 0; block -> one message on stderr + exit 2; never exit 1. Fail open ... jq or awk missing, input not valid JSON"); jq-missing fail-open at `:67-70`; stdin read at `:331-332`; extraction `jq -j 'if .tool_name == "Bash" then (.tool_input.command // "" | strings) else "" end'` at `:334-336`; block message and `exit 2` at `:343-344`. Its test `tests/hooks/test_block_bare_python.py` is the executable model (section 3.3).
- Tool-input field names seen in this repo: `tool_input.file_path` for Edit, Write (`freshness-pre-edit.sh:24`), and Read (`freshness-post-read.sh:13`; `tests/hooks/test_launch_level_guard.py:1479` uses `("Read", {"file_path": "/etc/passwd"})`); `tool_input.command` for Bash. The field names for Grep and Glob are not used by any script or test here (grep of `tool_input\.[a-z_]+` in `hooks/scripts` shows only `command`, `file_path`, `skill`, `name`). UNVERIFIED, as the design says (section 5.3 and section 10).

Installation and registration:
- `src/superclaude/cli/install_hooks.py:42-99` is `_FRESHNESS_SCRIPTS`, a hard-coded list of script names; `_copy_scripts` (:256-295) copies each from `hooks/scripts/` to `~/.claude/hooks/`, `os.chmod(..., 0o755)` (:290), skipping an existing file unless `force` (:284-286). A script missing from the list is never installed.
- `hooks.json` entries are merged into `~/.claude/settings.json` by `_merge_settings` (:303-496), matching by exact command string (`_owns_command`, :128-134). A frontmatter-declared hook needs no `hooks.json` entry; it would use the installed path form `~/.claude/hooks/<name>.sh` (the form used throughout `hooks.json`, e.g. `:90,:100`).
- `make verify-sync` enforces the list: `Makefile:307-326` ("=== Installer Registration ===") compares `src/superclaude/hooks/scripts/*.sh` and `*.js` against `_FRESHNESS_SCRIPTS` and reports "MISSING from _FRESHNESS_SCRIPTS" or "STALE". So adding `estimate-agent-guard.sh` requires an entry in `_FRESHNESS_SCRIPTS`.
- `make sync-dev` copies `src/superclaude/hooks/scripts/*.sh` and `*.js` to `.claude/hooks/` with `chmod +x` (`Makefile:137-143`); `verify-sync` hook checks at `:254-278`.
- Tests that pin a script: `tests/cli/test_install_hooks.py:785-793` (`test_block_bare_python_script_is_packaged_listed_and_mirrored`: in `_FRESHNESS_SCRIPTS`, executable, `source.read_bytes() == mirror.read_bytes()` against `plugins/superclaude/hooks/scripts/`) and `:726-735`, `:851-858`, `:948-954`, `:1103-1127` for the others; `tests/cli/test_install_hooks.py:808-823` installs for real into a temp HOME. A guard that is not mirrored to the plugin follows the pattern of `reject-workspace-writes.sh` (not in the plugin tree). Project-local registrations (the `.claude/settings.json` file, tracked, 2 PreToolUse entries: `reject-workspace-writes.sh`, `sc-recommend-phase0.sh`) use `$CLAUDE_PROJECT_DIR/.claude/hooks/...`, as noted in `install_hooks.py:54-78`.
- Plugin build and hooks: `scripts/build_superclaude_plugin.py:76-77` copies the `hooks` folder wholesale from `plugins/superclaude/` (see section 8); a hook only reaches a plugin install if it is also placed under `plugins/superclaude/hooks/scripts/`.

## 6. CLI: `superclaude estimate`

- `src/superclaude/cli/main.py:557-596`: the registration pattern is a deferred import followed by `main.add_command(<group>, name="<name>")`, each pair with the comment `# noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports`. Exact lines: `:577` `from superclaude.cli.issue_watch.cli import issue_watch_group  # noqa: ...`, `:579` `main.add_command(issue_watch_group, name="issue-watch")`, `:581` import `issue_pipeline_group` from `superclaude.cli.issue_pipeline.cli`, `:583` `main.add_command(issue_pipeline_group, name="issue-pipeline")`, then `sweep` (:585-587), `review` (:590-592), `observe` (:594-596), `if __name__ == "__main__":` at `:598`. The design's "main.py:579,583" is right (those are the two `add_command` lines). A new `estimate` pair belongs after `:596` and before `:598`.
- Group definition pattern: `issue_pipeline/cli.py:57-59` `@click.group(name="issue-pipeline")` / `def issue_pipeline_group() -> None:`; `issue_watch/cli.py:101-102` `@click.group("issue-watch")`; `sweep/commands.py:214-215` `@click.group("sweep")`.
- Package models:
  - `src/superclaude/cli/issue_watch/`: `__init__.py` (empty), `audit.py`, `cli.py`, `cycle.py`, `defaults.py`, `dispatch.py`, `first_run.py`, `generate.py`, `github.py`, `launch.py`, `predicates.py`, `record.py`, `repo_init.py`, `repos.py`, `runner.py`.
  - `src/superclaude/cli/issue_pipeline/`: `__init__.py` (docstring only), `approval_line.py`, `approval_record.py`, `brief.py`, `cli.py`, `complete.py`, `plan_hash.py`, `reads.py`, `release.py`, `stage_predicates.py`, `templates/worker-brief.txt`. It imports from `issue_watch`, never the reverse (`__init__.py` docstring; pinned by `tests/issue_watch/test_module_boundaries.py`).
  - `src/superclaude/cli/sweep/`: `__init__.py` lazily exposes the group with a module `__getattr__` (`sweep/__init__.py:4-10`) so importing the package loads nothing; `commands.py`, `classify.py`, `ledger.py`, `models.py`, `probes.py`, `report.py`. This is the lazy model; the other two import the group at registration.
- Registration tests: `tests/cli/test_issue_pipeline_registered.py:10-15` (`"issue-pipeline" in main.commands`, `"issue-watch" in main.commands`, `CliRunner().invoke(main, ["issue-pipeline", "--help"])` exits 0 and its output contains a subcommand name); `tests/sweep/test_cli_registration.py:32-69` (help exits 0; lazy import check). A new `tests/cli/test_estimate_registered.py` (or `tests/estimate/test_cli_registration.py`) follows the first.
- No existing code or test references an `estimate` group (`grep "superclaude estimate|estimate_group"` over src, tests, docs returned nothing). Unrelated `estimate` word hits exist in `cli/review/__init__.py`, `cli/init_lite.py`, `cli/audit/*.py` (token budgeting).

## 7. P0 tools to promote

`.dev/estimation/tools/` holds 16 modules, `__init__.py` (empty), `conftest.py`, `findings_template.txt`, `proposal_template.txt`, and 15 test files (`test_*.py`, 4309 lines in total). Tools (line counts, purpose from each module docstring):

| Module | Lines | Purpose |
|---|---|---|
| `acquire.py` | 394 | acquire raw issue, comment, PR, commit and edit-history data (read only) |
| `active_time.py` | 148 | resolve each record's start; compute active working time and overhead from attributed intervals |
| `adapters.py` | 65 | interval records and a registry of time-source adapters |
| `backtest_baseline.py` | 691 | draft the back-test pre-registration; compute arm zero (the recorded claim estimate) |
| `build_dataset.py` | 217 | build `dataset.jsonl`, `rejects.jsonl`, `manifest.json` from acquired raw pages (no network) |
| `classify_paths.py` | 222 | the one path classifier: changed paths to registry entries, plus the structural complexity word |
| `findings_figures.py` | 1455 | compute every figure of `evidence/findings.md`; write the findings |
| `per_claim.py` | 340 | write `evidence/registry-per-claim.md` and its local twin |
| `proposal_figures.py` | 620 | write `evidence/proposal.md` and check it |
| `rebuild.py` | 101 | rebuild a finished snapshot with the draft registry (no network) |
| `records.py` | 358 | one dataset record per closed issue from the raw pages |
| `scope_check.py` | 209 | final scope check of the plan (argparse; read only) |
| `survey.py` | 215 | survey the IronbellyOrg repositories (read only) |
| `table.py` | 395 | write `table.json` and `table-report.md` from `dataset.jsonl` |
| `transcripts.py` | 171 | read session transcripts for timestamps only; per-issue intervals |
| `visibility.py` | 130 | visibility gate and output router |

Import style:
- Modules import siblings as the top-level package `tools`: a `try:` block with `from tools import X` and an `except ImportError`/fallback block that does `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))` and repeats `from tools import X` (for example `acquire.py:31-36`, `active_time.py:36-39`, `build_dataset.py:19-22`, `table.py:33-36`). Several modules are run as scripts (`if __name__ == "__main__":` at `acquire.py:391`, `build_dataset.py:213`, `table.py:390`, and others); `scope_check.py` uses argparse (`:28,:195`).
- Tests import `from tools import acquire, visibility` and `from tools.conftest import GhHarness, check_gh_args` (`test_acquire.py:10-11`, `test_gh_calls.py:13-14`), `from tools.test_records import ...` (`test_build_dataset.py:10`, `test_classify_paths.py:15`).
- Promotion therefore means rewriting each `from tools import X` (and the `sys.path.insert` fallback) to `from superclaude.cli.estimate import X` (or relative imports), and rewriting `from tools.conftest import ...` and `from tools.test_records import ...` in the tests. `conftest.py` (`check_gh_args`, `GhHarness`, `OWNER = "IronbellyOrg"`, read-only gh allowlist) moves with the tests to `tests/estimate/conftest.py` (`tests/conftest.py` stays root).

Collection and packaging:
- `pyproject.toml:107-109`: `testpaths = ["tests"]`, `python_files = ["test_*.py"]`. So `.dev/estimation/tools` is not collected by `uv run pytest` (confirmed by config; the folder README says to run `uv run pytest .dev/estimation/tools -q`, `.dev/estimation/README.md:9`). Collection of that folder works through pytest's rootdir-relative sys.path prepend, because `tools/__init__.py` exists and `.dev/estimation/` has none (inferred; not executed).
- `pyproject.toml:78-83` hatchling wheel: `packages = ["src/superclaude"]`, `include = ["src/**", "plugins/**"]`; `:85-87` `force-include` copies `src` to `superclaude/_src` and `plugins` to `superclaude/_plugins`; sdist includes `src/`, `plugins/`, `tests/` (`:89-97`). So a new `src/superclaude/cli/estimate/` package ships with the wheel with no config change; `src/superclaude/cli/review/data/` is the existing precedent for a data folder inside a package.
- `pyproject.toml:174-182`: ruff `exclude = ["docs/"]` and `extend-exclude = [".dev/", ...]`, so `.dev/estimation/tools` is not linted today, but promoted code under `src/` and `tests/` will be: ruff rules `E, F, I, N, W, TID`, line length 88 (`:175-186`), Python target 3.10 (`:176`, `requires-python >=3.10` at `:16`). The promoted code must pass `make lint`. UNVERIFIED how much of the 4000-plus lines of tool code passes today (not run).
- State of `.dev/estimation/`: `git status --short .dev/estimation` printed `?? .dev/estimation/` and `git ls-files .dev/estimation | wc -l` printed 0: the whole folder is untracked in this worktree. It also holds `policy.json`, `policy-hash.txt`, `preregistration.draft.json` (9331 B), `subsystems.json` (18026 B, already present), `dataset/`, `evidence/`, `local/` (ignored by `.dev/estimation/.gitignore`, which holds `local/`).

## 8. Build and sync

- `make sync-dev` (`Makefile:108-163`): for each `src/superclaude/skills/*/` dir that has `SKILL.md`, it runs `find "$skill_dir" -type f ! -name '__init__.py' ! -path '*/__pycache__/*'` and copies each file to `.claude/skills/<name>/<rel>` creating folders (`:112-125`). So a `data/` folder and `data/estimate-table.json` are copied. Agents: `:126-130`. Commands: `:131-136`. Hooks: `*.sh` and `*.js` to `.claude/hooks/` with `chmod +x` (`:137-143`). Templates (`:148-157`).
- `make verify-sync` (`Makefile:166-353`): skills compared by `diff -rq --exclude='__init__.py' --exclude='__pycache__'` per skill dir (`:171-187`) so a new `data/` file or a missing copy shows as DIFFERS; reverse checks for `.claude/` only items (`:188-200`); agents (`:202-226`); commands (`:228-252`); hooks (`:254-278`); templates (`:280-305`); installer registration (`:307-326`); hooks cross-consistency (`:328-346`). `.claude/` is gitignored (`git check-ignore -v` returned `.gitignore:127:.claude/*` for the `.claude/skills/sc-issue-protocol/data/...` path); `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` and `src/superclaude/cli/estimate/x.py` are not ignored (`check-ignore` printed nothing for them).
- Installer: `install_skill.py:50-52` copies the whole skill folder with `shutil.copytree(skill_source, skill_target)`, so `data/` installs; `install_skills.py:100-110` skips a skill whose directory exists unless `force`. `sc-issue-protocol` is installed standalone: `_has_corresponding_command` (`install_skills.py:40-59`) strips only the `sc-` prefix, giving `issue-protocol`, which has no `commands/issue-protocol.md`. `_is_valid_skill_dir` (`install_skill.py:99-112`) accepts any folder with `SKILL.md`.
- Plugin build: `scripts/build_superclaude_plugin.py:44-47` `copy_tree` is `shutil.copytree(src, dest, dirs_exist_ok=True)` with no filter; `:76-77` copies `agents, commands, hooks, rules, scripts, skills` from `plugins/superclaude/` (a hand-kept tree that is tracked, 127 files, `git ls-files plugins | wc -l`). So it would copy a `data/` folder if one existed under a plugin skill; the build does not read `src/superclaude/` at all. The design's UNVERIFIED point 3 ("whether the `data/` folder is included by the plugin build script") resolves to: the script has no filter, but the issue skill is not in `plugins/superclaude/skills/` today, so nothing about it reaches a plugin build.
- Plugin parity tests exist only for `sc-recommend` (`tests/commands/test_routing_plugin_parity.py:36-44`: the plugin copy equals src plus the guide) and for named hook scripts (section 5).
- Hardcoded-path rule: `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` today hits 25 files (top: `sc-reflect-protocol/refs/ops-integration.md` 10, `sc-reflect-protocol/SKILL.md` 8, `sc-cli-eval-protocol/refs/eval-contracts.md` 8, `sc-recommend/SKILL.md` 7); none inside `sc-issue-protocol/`, `agents/issue-worker-t*.md` or `commands/issue.md` (a second grep over those paths printed nothing). The issue skill is also pinned by `tests/skills/test_issue_protocol.py:972-983` (every file under the skill folder) and `tests/skills/test_issue_worker_agents.py:139-143` (the three worker files only: `"src/superclaude/" not in text`); a new agent file is not covered by the second test unless added. The CLAUDE.md rule names `tests/skills/test_primitive_dual_surface_lookup.py`, which pins only the adversarial-skill and persona lookups (`:13-45`); it does not scan the issue skill.
- Consequence for the registry (design 3.3): `.dev/estimation/subsystems.json` is outside the skill folder, so `src/superclaude/skills/...` prefixes in its entries do not trip `test_no_source_tree_path_in_skill_files`.

## 9. State of issue prerequisites in the repo

`templates/issue-summary.md` (25 lines):
- `:1` `# Summary: #<N> <issue title>`
- `:3-4` optional fallback line comment and `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.`
- `:6` `- Issue: <issue url>`
- `:7` `- Type: <feature | bug>`
- `:8` `- Complexity: <simple | medium | complex> (rubric: `refs/claim.md`)`
- `:9` `- Effort estimate: <hours> hours`
- `:10` `- spec-route: <design | brainstorm> [em dash] <one-line reason> (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)`
- `:12` `## What the issue asks for`, `:16` `## Relevant files and systems (cheatsheet)`, `:22` `## Analysis`.
- There is **no `Effort breakdown` section and no `Estimate basis:` line** today. The design's P1 template change is purely additive; the existing `Effort estimate:` and `Complexity:` lines are today's accuracy-worker lines.

`templates/scout-report.md` `First guesses` block: `:35` `### First guesses`, `:37` `- Complexity: <simple | medium | complex>: <one-line reason>`, `:38` `- Type: <feature | bug>: <one-line reason>`. The `### Merged pull requests since creation` table is at `:21-27` (columns `PR | Title | Merged at | Changed files`) and `### Commits on the default branch since creation` at `:29-33`; both headings and columns match what the design's filter (5.2) expects. The writer of `First guesses` is `issue-worker-t3` (`refs/claim.md:31`); the T3 agent body is at `src/superclaude/agents/issue-worker-t3.md:16` (long line).

Other claim-side files that echo the two lines: `templates/claim-comment.md:10-11` (`- **Effort estimate:** <hours> hours`, `- **Complexity:** <simple | medium | complex>`), `templates/next-steps.md:14` (`- Effort estimate: <hours> hours`) and `:15`.

## 10. Where the design and the real code disagree (for the plan)

1. **"Wave 4 step 4b" has no numbered steps to extend.** `refs/claim.md` Wave 4 is one paragraph plus an unnumbered bullet list (`claim.md:56-62`); the numbered list is in `SKILL.md:84-92` (items 1-9, Wave 4 is item 5 at `:88`). The plan has to say whether it adds a heading or a lettered paragraph, and `SKILL.md:88` needs the same addition.
2. **"`test_issue_protocol.py` unchanged and green" (design section 8 step 6, section 6 last paragraph says P1 leaves 895-927 unedited) is false for the rest of the file.** Adding `refs/estimate.md` breaks `test_all_five_refs_exist` (`:224-231`) and the `== 5` asserts at `:248` and `:292`; it also needs a `SKILL.md` table row (`test_every_named_path_exists_and_every_file_is_named`, `:147-157`) and the spawn-rule sentence in the new ref (`:160-164`). Only the 895-927 pin can stay untouched.
3. **A new agent file with `model: claude-gw-tier2` fails `tests/skills/test_model_alias_policy.py` until it is added to `ISSUE_WORKER_PINS` (`:29-33`)**, a file the design does not list.
4. **The plugin tree has no issue skill, no `issue-worker-*` agents and no issue command.** Design DD-3 ("a plugin install") and the build-script UNVERIFIED item concern a copy that does not exist; the build script (`build_superclaude_plugin.py:76-77`) copies whatever is under `plugins/superclaude/` without a filter. Hook mirroring to `plugins/superclaude/hooks/scripts/` is optional (three existing scripts are not mirrored).
5. **`SKILL.md` has no restated 16-hour rule.** Design section 6 lists it among the copies to change; the real copies are `commands/issue.md:43`, `core/HOW-WE-WORK.md:301` plus its plugin copy at `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:301` (must stay byte-equal, `tests/commands/test_routing_plugin_parity.py`), `docs/user-guide/commands.md:327`, `docs/designs/sc-issue-claim-pipeline-flag.md` (6 lines) and `docs/designs/sc-issue-command.md` (3 lines).
6. **The words "Launch level" are not in the skill today.** The label "Launch level rule" is new; the existing text calls it "the level `<L>`" (`claim.md:82`).
7. **`install_hooks._FRESHNESS_SCRIPTS` is the only registration the guard needs** (plus the script file); `make verify-sync` fails without it (`Makefile:307-326`). There is no `hooks.json` entry for a frontmatter-declared hook, and no agent declares `hooks:` today, so the first use has no test model; Grep and Glob field names remain UNVERIFIED in the repo.
8. **New files inside `skills/` or `agents/` are scanned by `tests/skills/test_worker_contract.py`** for write verbs (`git add|commit|push|merge|stash|update-ref|worktree add|remove`, `gh pr`, `gh api`; `:1886-1897`). The filter and lookup scripts and `refs/estimate.md` must avoid those strings or be classified; `src/superclaude/cli/estimate/` is outside the audit roots.
9. **`.dev/estimation/` is entirely untracked** (`?? .dev/estimation/`), and `subsystems.json` already exists there. Moving the tools means rewriting `from tools import ...` (section 7), changing the test location (design says `tests/estimate/`, which does not exist), and passing ruff and Python 3.10 rules that `.dev/` currently skips (`pyproject.toml:177-182`).
10. **`refs/tiers.md` has a duplicated heading** (`## `E-TIER-UNAVAILABLE` (default D4)` at `:32` and again at `:44`, with the fallback section at `:34-42` between them). Not a test pin; mention only so the plan does not copy a wrong anchor.
