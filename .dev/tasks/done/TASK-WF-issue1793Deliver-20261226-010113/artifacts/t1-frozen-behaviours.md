# Task 1: frozen behaviours, sizes and test baseline

Written by `.dev/issues/1793/tools-d3/gen_t1.py build` from command output and source lines. Quoted test source is in `./artifacts/t1-test-quotes.md` (B blocks, the test bodies) and `./artifacts/t1-test-names.md` (K blocks, module-level names a quoted test uses, and X blocks, table entries of W).

## Part one: start state

Output of `git status --short -- src tests`, taken first, at 2026-12-26T01:39:10Z (between the fences; nothing was printed):

~~~~~text
~~~~~

`make sync-dev` and `make verify-sync`, output saved as `./artifacts/t1-sync.log`. Output of `grep -n -E 'rc=|in sync' ./artifacts/t1-sync.log`:

~~~~~text
10:rc=0
259:✅ All components in sync.
260:rc=0
~~~~~

Output of `sha256sum` on the two source files and their project copies:

~~~~~text
eeea934cc71566011b23bcc86d467f8d9560f1124bfdc8a46a1c577b27f22fa0  src/superclaude/commands/auggie-review.md
eeea934cc71566011b23bcc86d467f8d9560f1124bfdc8a46a1c577b27f22fa0  .claude/commands/sc/auggie-review.md
84d8b87891a88db606f9b16922dce72e47af29539d4328d6b4f2ea99341c635f  src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
84d8b87891a88db606f9b16922dce72e47af29539d4328d6b4f2ea99341c635f  .claude/skills/sc-auggie-review-protocol/SKILL.md
~~~~~

| Source file | Project copy | Equal |
|---|---|---|
| `src/superclaude/commands/auggie-review.md` | `.claude/commands/sc/auggie-review.md` | yes |
| `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` | `.claude/skills/sc-auggie-review-protocol/SKILL.md` | yes |

## Part two: sizes before

Output of `wc -l` on the four files:

~~~~~text
  175 src/superclaude/commands/auggie-review.md
  534 src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
   89 src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md
   91 src/superclaude/agents/auggie-reviewer.md
  889 total
~~~~~

## Part three: the frozen behaviours

The behaviour text of rows 1 to 17 is copied from line 463 of `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md`; row 18 is evidence (point 5 of `./source.md`). File keys: E = `tests/commands/test_auggie_review_engine.py`, R = `tests/commands/test_auggie_review_revagent.py`, C = `tests/commands/test_auggie_review_remediation_chain.py`, W = `tests/skills/test_worker_contract.py`, S = `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, CM = `src/superclaude/commands/auggie-review.md`. Each test is given with its file key, the line of its `def`, its body lines and its B block.

| No | Behaviour | Named tests |
|---|---|---|
| 1 | the four targets | `test_skill_required_input_and_output_contract` (E, def 283, lines 283-289, B1)<br>`test_wave1_one_diff_command_per_mode` (E, def 300, lines 300-317, B2)<br>`test_skill_local_diff_guards` (E, def 248, lines 248-253, B3)<br>`test_skill_snapshot_guards` (E, def 256, lines 256-266, B4)<br>`test_skill_head_gh_pr_commands_pass_repo` (E, def 201, lines 201-208, B5) |
| 2 | every stop message | `test_error_table_rows` (E, def 1104, lines 1104-1123, B6)<br>`test_wave1_size_rules` (E, def 372, lines 372-385, B7)<br>`test_error_handling_rows` (R, def 102, lines 102-108, B8)<br>`test_skill_head_gh_pr_commands_pass_repo` (E, def 201, lines 201-208, B5)<br>`test_skill_pinned_commits` (E, def 211, lines 211-230, B9)<br>`test_wave1_one_diff_command_per_mode` (E, def 300, lines 300-317, B2)<br>`test_skill_local_diff_guards` (E, def 248, lines 248-253, B3)<br>`test_skill_revagent_step_first_and_messages_unchanged` (E, def 191, lines 191-198, B10)<br>`test_wave1_file_count_rows_and_empty_diff` (E, def 320, lines 320-336, B11)<br>`test_wave3_outcome_table` (E, def 910, lines 910-925, B12)<br>`test_command_examples_and_flow` (E, def 1207, lines 1207-1212, B13)<br>`test_command_unattended_section_keeps_every_line` (E, def 1185, lines 1185-1191, B14)<br>`test_validation_precedes_env_check_and_is_depth_independent` (R, def 92, lines 92-99, B15)<br>`test_classification_table_has_no_stale_entries` (W, def 5330, lines 5330-5335, B16)<br>`test_unattended_section_content` (W, def 1822, lines 1821-1823, B17) |
| 3 | content source per mode | `test_wave2_pull_request_content_from_numbered_copies_only` (E, def 749, lines 749-752, B18)<br>`test_skill_pinned_commits` (E, def 211, lines 211-230, B9)<br>`test_wave1_one_diff_command_per_mode` (E, def 300, lines 300-317, B2)<br>`test_wave3_report_header` (E, def 879, lines 879-907, B19) |
| 4 | sizes and chunks | `test_wave1_size_bounds` (E, def 368, lines 359-369, B20)<br>`test_wave1_chunks` (E, def 388, lines 388-398, B21) |
| 5 | the data rule in three places | `test_skill_data_rule_and_command_rules_before_wave0` (E, def 269, lines 269-280, B22)<br>`test_prompts_data_rule_and_masking` (E, def 128, lines 128-132, B23)<br>`test_agent_data_rule_and_reading_rule_for_numbered_copies` (E, def 1350, lines 1350-1362, B24) |
| 6 | no reviewed text in shell commands | `test_wave2_searched_name_never_in_command_text` (E, def 743, lines 743-746, B25)<br>`test_posting_path_rule` (E, def 1008, lines 1008-1011, B26) |
| 7 | secrets | `test_wave3_secrets_check_audit_forms_and_lowering` (E, def 928, lines 928-957, B27) |
| 8 | the order of lead and agent, and an agent that never sees the lead's findings | `test_wave2_order_two_sources_and_no_lead_finding` (E, def 687, lines 687-698, B28) |
| 9 | checking of cited lines | `test_wave3_match_rule_and_step_name` (E, def 851, lines 851-868, B29)<br>`test_wave3_pull_request_lines_checked_in_numbered_copies` (E, def 844, lines 844-848, B30) |
| 10 | the added header lines and the output contract fields | `test_wave3_report_header` (E, def 879, lines 879-907, B19)<br>`test_skill_required_input_and_output_contract` (E, def 283, lines 283-289, B1) |
| 11 | missing search and codegraph fallbacks | `test_wave2_depth_rows_and_search_rules` (E, def 664, lines 664-684, B31)<br>`test_codegraph_fallback_covers_every_state` (E, def 1474, lines 1474-1475, B32)<br>`test_codegraph_two_conditions_in_skill_and_agent` (E, def 1470, lines 1470-1471, B33) |
| 12 | the outcome table | `test_wave3_outcome_table` (E, def 910, lines 910-925, B12) |
| 13 | posting limits | `test_posting_step` (E, def 986, lines 986-1005, B34) |
| 14 | worker mode | `test_command_unattended_section_keeps_every_line` (E, def 1185, lines 1185-1191, B14)<br>`test_unattended_section_content` (W, def 1822, lines 1821-1823, B17) |
| 15 | the repair chain | `test_chain_order` (C, def 70, lines 69-71, B35)<br>`test_dispatch_literals` (C, def 79, lines 79-90, B36) |
| 16 | `--revagent` | `test_skill_revagent_step_first_and_messages_unchanged` (E, def 191, lines 191-198, B10)<br>`test_validation_precedes_env_check_and_is_depth_independent` (R, def 92, lines 92-99, B15) |
| 17 | the grading tables | `test_rubric_keeps_its_line_count_and_every_table_row` (E, def 1264, lines 1264-1267, B37) |
| 18 | evidence | `test_skill_evidence_folder` (E, def 233, lines 233-245, B38)<br>`test_copy_block_writes_flat_numbered_copies` (E, def 505, lines 505-567, B39) |

Line 463 as it stands:

<!-- quote file=.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md lines=463-463 -->
~~~~~text
463:   2. *Frozen behaviours.* This list is written down before the first cut, and each entry still has a passing named test: the four targets; every stop message; content source per mode; sizes and chunks; the data rule in three places; no reviewed text in shell commands; secrets; the order of lead and agent, and an agent that never sees the lead's findings; checking of cited lines; the added header lines and the output contract fields; missing search and codegraph fallbacks; the outcome table; posting limits; worker mode; the repair chain; `--revagent`; the grading tables.
~~~~~

### Row 10: header labels and output contract fields

Output of `grep -n -F 'Base ↔ Head' tests/commands/test_auggie_review_engine.py`:

~~~~~text
886:        "**Base ↔ Head**",
~~~~~

The output contract table is at lines 56 to 66 of S. The second column says whether the field name, in backticks or in double quotes, occurs in blocks B19, B1 or in the blocks of the names they use (K29, K14, K1, K2, K3). It is a text search over those blocks only.

| Field (S line) | Occurs in those blocks |
|---|---|
| `status` (58) | yes |
| `report_path` (59) | no |
| `audit_log_path` (60) | no |
| `pr_review_url` (61) | no |
| `findings_count` (62) | no |
| `dropped_count` (63) | no |
| `remediation_offered` (64) | no |
| `remediation_accepted` (65) | no |
| `degraded` (66) | yes |

### Row 2: the stop lines

Search one. Output of `grep -n -i -E 'stop|refus|failed'` on S:

<!-- search file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md -->
~~~~~text
26:## Required Input (STOP if missing)
36:**STOP** if:
42:- A commit of the pull request cannot be fetched (status `failed`; the working tree never takes its place)
58:| `status` | string | `success`, `partial` or `failed`, by the outcome table in Wave 3 |
66:| `degraded` | list of strings | `search:absent`, `search:failed`, and the `graph:*` tokens of `~/.claude/CODEGRAPH.md`; empty when nothing was degraded |
99:   - Missing value (no following token, or the next token starts with `--`) → STOP: `--revagent requires a value: one of opus, sonnet, haiku, fable.`
100:   - Any other value, e.g. `connect`, `Opus`, `claude-sonnet-4-6`, `inherit` → STOP: `--revagent: unsupported value '<v>'. Supported: opus, sonnet, haiku, fable (native Agent tool model aliases). Full model IDs and backend/gateway aliases are not accepted; map them to a backend model via your Claude Code / gateway alias configuration instead.`
104:   - `git rev-parse --is-inside-work-tree` (STOP if not in repo)
105:   - For PR mode: `gh auth status` (STOP if unauthed)
107:   - Repository: `<owner>/<repo>` comes from `git remote get-url origin`. Every `gh` call that accepts `--repo` passes `--repo <owner>/<repo>`, because in a fork a bare number can otherwise resolve to the parent repository. A pull request URL of another repository → STOP: `This pull request belongs to <a/b>, but this checkout is <c/d>. Run the review from a checkout of <a/b>.`
109:     - Head side: `headRefOid`. Fetch it by its commit id with `git fetch --no-tags origin <headRefOid>` and confirm it with `git cat-file -e <headRefOid>^{commit}`. If the fetch by id fails, fetch `refs/pull/<N>/head` once (`git fetch --no-tags origin refs/pull/<N>/head`) and confirm that it resolves to `headRefOid`. If that fails too, stop with status `failed`; the working tree never takes the place of a commit that cannot be fetched.
110:     - Base side: for a merged pull request, the first parent of the merge commit (fetch the merge commit by its id the same way, then `git rev-parse <merge commit>^1`); for any other pull request, `baseRefOid`. Never a branch name and never today's branch tip. `baseRefOid` is fetched by its id like the head (`git fetch --no-tags origin <baseRefOid>`, confirmed with `git cat-file -e <baseRefOid>^{commit}`), unless the commit is already present; if that fetch fails, stop with status `failed`.
113:   - Diff: validate that `<base>` exists (`git rev-parse <base>`). A right-hand side other than `HEAD` in `--diff <base>...HEAD` → STOP: `--diff reviews <base>...HEAD only; the right-hand side must be HEAD.` Untracked files are out of scope: list them in the audit log (from `git status --porcelain`), and the `**Not reviewed**` header line states `Untracked files: excluded; use --snapshot to review them.` Never run `git add -N`, because the review stages nothing. A symbolic link that leaves the repository is not followed.
150:   - PR: after collecting, read `headRefOid` again. If it moved, restart Wave 1 once with the new head; if it moves again, stop with status `failed`.
155:     | None here, some at GitHub | Stop, status `failed` |
160:   - An empty diff writes a `REVIEW.md` that says `No changes to review`, with status `success` and no agent run, unless GitHub reports changed files (then the `failed` row above applies).
169:   | over 5000 | Leave out `.dev/**` and count again. 1 to 5000 remaining lines: review them, status `partial`. None remaining, or still over 5000: stop, status `failed` | Review all in chunks and leave nothing out. If some files are not reached, they are listed and the status is `partial` |
172:   - The stop message is `Diff too large (<N> lines). Narrow the target, or rerun with --force.`
175:   - A size stop in snapshot mode also lists the subfolders of the reviewed path with their counted lines; for a single file, or a folder with no subfolders, it lists that file or folder with its counted lines.
178:   - A chunk ends at the first of 1500 counted lines, 256 KiB of text or 15 files. The byte and file limits only split a review and never stop it.
203:   with `--diff <base> --depth 1 --output-dir <output-dir>/inputs/impact --caller sc-auggie-review-protocol` and read only `status`, `degraded`, `readiness.index_state`, `dependents[].caller` and `dependents[].file` from its `return-contract.yaml`. Put only those dependent names and files into the review notes, as context, and copy `degraded` into the audit log. The Wave 3 diff-hunk rule is unchanged: a finding citing a line outside the diff hunks is still downgraded to "context" or dropped by severity, and a dependent file never brings a finding into scope. `status: blocked|failed` counts as `graph:absent` (continue without it).
205:   Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) the call passes `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of `--output-dir <output-dir>/inputs/impact` (`<n>` counts from 1 and is never reused), and the nested contract is listed in `artifacts`, also when the call failed.
207:   **`checkout_is_reviewed`** is the one value that says whether the checkout holds the reviewed version. For a pull request it is `yes` only when `HEAD` equals the reviewed head commit and no tracked file is modified (`git rev-parse HEAD`, `git status --porcelain`). For a local diff or a snapshot it is `yes` unless the comparison of Wave 3 failed. This one value decides the use of the dependents list and every codegraph use by the lead and the agent; codegraph also needs `index_state: fresh`. When the value is `no`, the dependents are ignored and the audit log says `impact: ignored (checkout is not the reviewed commit)`.
235:   - Still failing: record `search:failed` with the first line of the error and make no more search calls.
236:   - A retry counts as a search call. The branch that worked, or `search:failed`, is remembered for the whole run, so the same recovery is never paid twice. `search:absent` and `search:failed` go into the `degraded` list of the output contract.
239:   - When search is missing or failed, use the shared name search of Wave 1 step 7 and local text search: `git grep` on the reviewed commit (pull request, lead only) or the Grep tool (local diff and snapshot).
245:5. For `--depth deep` **only**, after the lead has saved the findings of all its passes, spawn the `auggie-reviewer` agent via the `Task` tool, one run per chunk, for an independent review pass that sees none of the lead's findings — this provides the cross-check used in Wave 3. The brief passes the Wave 1 codegraph run state: `index_state`, `checked_at`, `worktree_root` and the `projectPath` the agent passes on every codegraph call (the agent uses its codegraph tools only when `index_state: fresh` and `checkout_is_reviewed` is `yes`). Model selection: when `revagent` is set, pass `model: <revagent>` on this `Task` spawn (it overrides the agent's frontmatter `model`); when `revagent = default`, pass no `model` argument, so the frontmatter default applies. Any re-spawn of a reviewer agent in the same run (retry, or re-run after a failed or invalid output) reuses the same `model` argument.
262:   - **Invalid reply.** A reply that is not valid JSON in the shape of `## Finding shape` gets one new spawn for that chunk with the same `model` argument. After that the run continues without it: status `partial`, `Persona cross-check: failed`, and no finding of that chunk is lowered for having one source.
265:**Exit criteria**: One `findings-<chunk>.json` per chunk in `<output-dir>`, and for `--depth deep` one `findings-reviewer-<chunk>.json` per chunk whose agent reply was valid. The audit log notes every search call, retry and failed pass.
358:- Review passes: <N> (completed: <N>, failed: <N>)
361:- Persona cross-check: <enabled|disabled|failed>
377:   **Code search**: failed (search:failed, <first error line>); cross-file checks used local text search only
384:   **Coverage status**: complete | partial (<reasons>) | failed (<reason>)
392:   PASS <chunk> <lead|reviewer> <completed|failed> [model=<value|frontmatter>]
418:| `partial` | Any of: a finding was dropped; all findings were dropped (a notice says the review is inconclusive, and nothing is posted); a pass failed or a chunk was not finished; an agent chunk is missing or invalid; `.dev/**` was left out; a file was not read (binary, unusual name, over limit, not reached under `--force`); fewer files here than at GitHub; local content changed during the run; the pull request moved before posting; the token-shape check still hits; posting failed |
419:| `failed` | Any of: the target or a commit cannot be resolved; the repository does not match; no changed files here while GitHub reports some; the head moved twice during collection; the size stop, including when leaving out `.dev/**` would leave nothing; a target with only binary files; every pass failed |
421:Missing search alone does not lower the status; the header states it. Zero findings after a complete review is a different result from all findings dropped or everything skipped, and the report says which one it is. A `failed` run with a usable output folder still writes a short `REVIEW.md` and `audit.log` that give the reason.
434:status: <success|partial|failed>
510:| `gh` unauthed for PR mode | STOP at Wave 0 with `gh auth login` hint | None |
511:| `--revagent` given with no value | STOP at Wave 0 with `--revagent requires a value: one of opus, sonnet, haiku, fable.` | None |
512:| `--revagent` given an unsupported value (e.g. `connect`) | STOP at Wave 0 with `--revagent: unsupported value '<v>'. Supported: opus, sonnet, haiku, fable (native Agent tool model aliases). Full model IDs and backend/gateway aliases are not accepted; map them to a backend model via your Claude Code / gateway alias configuration instead.` | None |
513:| The repository does not match the pull request | STOP at Wave 0 with the repository message of Wave 0 step 4; status `failed` | None |
514:| A commit cannot be fetched | STOP at Wave 0 after the one fallback fetch; status `failed` | None |
515:| The head moves twice during collection | STOP at Wave 1 after the one restart; status `failed` | None |
516:| Code search unavailable | Record `search:absent` or `search:failed` in `degraded`; the report header states it; the status is not lowered | The shared name search and local text search |
518:| Reviewer reply invalid | One new spawn for that chunk with the same `model` argument; if it is invalid again, status `partial` and `Persona cross-check: failed` | The lead's findings of that chunk stay, and none is lowered for having one source |
522:| `sc:workflow` unavailable | Surface the remediation spec path and stop; do not fail the whole review | None |
524:| Over 5000 counted lines without `--force` | STOP at Wave 1 with `Diff too large (<N> lines). Narrow the target, or rerun with --force.` | None |
~~~~~

Search two. Output of the same command on CM:

<!-- search file=src/superclaude/commands/auggie-review.md -->
~~~~~text
30:**STOP** if none of the above are resolvable. Do not invent a target.
51:| `--force` | off | Review a change of over 5000 counted lines in chunks and leave nothing out; without it such a change is narrowed or the review stops |
57:| `--revagent` | unset: reviewer agents use their frontmatter model | Model for the INTERNAL review-agent spawns only (the `--depth deep` `auggie-reviewer` pass and any re-spawn of it); it does not change the lead session model. Accepted: `opus`, `sonnet`, `haiku`, `fable`. These are the native Agent tool `model` aliases; a missing value or any other value (e.g. `connect`, a full model ID, a gateway alias) STOPs with an error before any work, and never falls back to the default. `--revagent` picks the request alias; which concrete model an alias resolves to is Claude Code / gateway configuration (e.g. `ANTHROPIC_DEFAULT_SONNET_MODEL`, a LiteLLM alias), and `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` overrides per-invocation models. At `--depth quick` or `standard` no internal reviewer runs, so the flag only prints a WARN |
65:1. **Parse arguments** → resolve target type (PR / diff / snapshot) and validate `--revagent`: a missing or unsupported value STOPs here, before step 2 environment checks
79:- **litellm (Augment code search)**: `mcp__litellm__augment_code-augment_code_search` gives background about pushed code of one branch; a result is a lead, never proof about the change under review, and a missing or failing search does not stop the review
139:- **Report directory.** Exactly one of `--output-dir <dir>` or `--report-dir <dir>`; both, or neither, is refused before any work and the refusal is printed in chat only. `--report-dir` follows the path rules of `--output-dir` and is the skill's `<output-dir>`. A directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, or one that cannot be created or written, counts as no report directory known (refusal printed in chat only).
140:- **Contract.** `<report-dir>/return-contract.yaml` is written on every outcome and holds the skill's Output Contract fields beside the worker fields, with `pr_review_url` empty. `report_path` is `<report-dir>/REVIEW.md`, the skill's `<output-dir>/REVIEW.md`. `artifacts` lists `audit.log` and the other files of the output directory the run wrote, and the nested contract; paths git ignores are left out (WC-4). The skill's own `status` values `success`, `partial` and `failed` map to the worker values `succeeded`, `partial` and `failed`; the skill's `status` field itself keeps its value.
141:- **Person-mode flags.** `--post-pr` and `--remediation-offer` are refused before any work (contract `worker_status: failed`, the flag in `reason`).
143:- **Nested invocations.** The diff- and PR-mode `sc:impact-protocol` call receives `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of `<output-dir>/inputs/impact`, `<n>` counting from 1 and never reused, and its contract is listed in `artifacts`, also when the call failed. A nested contract is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
164:- Run outside a git working tree or, for PR targets, without an authed `gh` CLI — STOP with a clear error
~~~~~

Lines that the stop table below names and that hold none of the three search words:

<!-- quote file=src/superclaude/commands/auggie-review.md lines=66-66 -->
~~~~~text
66: 2. **Validate environment** → repo is a git working tree, `gh` authed (if PR target)
~~~~~

<!-- quote file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md lines=38-38 -->
~~~~~text
38: - Target cannot be resolved (PR not found, ref doesn't exist, path missing)
~~~~~

<!-- quote file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md lines=39-39 -->
~~~~~text
39: - The session is not inside a git working tree
~~~~~

<!-- quote file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md lines=40-40 -->
~~~~~text
40: - For PR mode, `gh auth status` reports unauthed
~~~~~

<!-- quote file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md lines=41-41 -->
~~~~~text
41: - A pull request URL names another repository than this checkout's origin (message in Wave 0 step 4)
~~~~~

<!-- quote file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md lines=43-43 -->
~~~~~text
43: - `--diff` names a right-hand side other than `HEAD`
~~~~~

<!-- quote file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md lines=44-44 -->
~~~~~text
44: - The change is over 5000 counted lines without `--force`, at every `--depth`, and leaving out `.dev/**` leaves nothing or still more than 5000 (Wave 1 size step): `Diff too large (<N> lines). Narrow the target, or rerun with --force.`
~~~~~

<!-- quote file=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md lines=45-45 -->
~~~~~text
45: - `--revagent` value missing or unsupported (see Wave 0 step 1)
~~~~~

Every hit of the two searches, marked:

| Line | Mark |
|---|---|
| S 26 | stop: target cannot be resolved (section heading) |
| S 36 | lead-in of the STOP list (lines 38 to 45) |
| S 42 | stop: commit cannot be fetched |
| S 58 | not a stop: values of the `status` field |
| S 66 | not a stop: names of the `degraded` tokens |
| S 99 | stop: `--revagent` |
| S 100 | stop: `--revagent` |
| S 104 | stop: not in a git working tree |
| S 105 | stop: `gh` not logged in |
| S 107 | stop: other repository |
| S 109 | stop: commit cannot be fetched |
| S 110 | stop: commit cannot be fetched |
| S 113 | stop: right-hand side other than `HEAD` |
| S 150 | stop: head moves twice |
| S 155 | stop: none here, some at GitHub |
| S 160 | stop: none here, some at GitHub |
| S 169 | stop: size |
| S 172 | stop: size |
| S 175 | stop: size |
| S 178 | not a stop: chunk limits split a review |
| S 203 | not a stop: status values of the impact call |
| S 205 | not a stop: nested contract of the impact call |
| S 207 | not a stop: value of `checkout_is_reviewed` |
| S 235 | not a stop: `search:failed` token |
| S 236 | not a stop: `search:failed` token |
| S 239 | not a stop: `search:failed` token |
| S 245 | not a stop: re-run of a reviewer agent after a failed or invalid output |
| S 262 | not a stop: an invalid reply gives status `partial` |
| S 265 | not a stop: content of the audit log |
| S 358 | not a stop: report template line |
| S 361 | not a stop: report template line |
| S 377 | not a stop: report header form |
| S 384 | not a stop: report header form |
| S 392 | not a stop: audit log form |
| S 418 | not a stop: `partial` row of the outcome table |
| S 419 | stop: `failed` row of the outcome table |
| S 421 | not a stop: what a `failed` run still writes |
| S 434 | not a stop: contract template line |
| S 510 | stop: `gh` not logged in |
| S 511 | stop: `--revagent` |
| S 512 | stop: `--revagent` |
| S 513 | stop: other repository |
| S 514 | stop: commit cannot be fetched |
| S 515 | stop: head moves twice |
| S 516 | not a stop: missing search is recorded |
| S 518 | not a stop: an invalid reply gives status `partial` |
| S 522 | stop: `sc:workflow` unavailable |
| S 524 | stop: size |
| CM 30 | stop: target cannot be resolved |
| CM 51 | stop: size (option row of `--force`) |
| CM 57 | stop: `--revagent` (option row) |
| CM 65 | stop: `--revagent` |
| CM 79 | not a stop: a missing search does not stop the review |
| CM 139 | stop: worker-mode refusal |
| CM 140 | not a stop: mapping of the status values |
| CM 141 | stop: worker-mode refusal |
| CM 143 | not a stop: nested contract of the impact call |
| CM 164 | stop: not in a git working tree; `gh` not logged in |

The stops. "Asserted lines" are lines of the named test or constant, quoted in the block given. The two probe columns come from the searches listed after the table: a probe is a piece of text copied from one of the stop's lines, searched as fixed text in the Python files under `tests`. A probe with a hit in a file of this command is in the fourth column with the place of the hit; the fifth column holds the probes for which that search printed no line in a file of this command.

| Stop | Worded at | Tests and asserted lines | Probes found | Probes not found |
|---|---|---|---|---|
| target cannot be resolved | S 26, S 38, S 419, CM 30 | `test_wave3_outcome_table` (E 917, 918, 919, 920; B12)<br>`OUTCOME_REASONS` (E 820; K15) | `the target or a commit cannot be resolved`: E 820 (`OUTCOME_REASONS`) | `Target cannot be resolved`<br>`none of the above are resolvable` |
| not in a git working tree | S 39, S 104, CM 66, CM 164 | `test_skill_revagent_step_first_and_messages_unchanged` (E 192, 193, 194; B10)<br>`test_command_examples_and_flow` (E 1210, 1211; B13)<br>`test_validation_precedes_env_check_and_is_depth_independent` (R 93, 94; B15) | `git rev-parse --is-inside-work-tree`: R 94 (`test_validation_precedes_env_check_and_is_depth_independent`), E 193 (`test_skill_revagent_step_first_and_messages_unchanged`) | `The session is not inside a git working tree`<br>`STOP if not in repo`<br>`Run outside a git working tree`<br>`repo is a git working tree` |
| `gh` not logged in | S 40, S 105, S 510, CM 66, CM 164 | `test_skill_revagent_step_first_and_messages_unchanged` (E 196, 197, 198; B10)<br>`test_command_examples_and_flow` (E 1210, 1211; B13) | ``gh` authed (if PR target)`: E 1211 (`test_command_examples_and_flow`) | ``gh auth status` reports unauthed`<br>`STOP if unauthed`<br>``gh auth login` hint`<br>`without an authed `gh` CLI` |
| other repository | S 41, S 107, S 419, S 513 | `test_skill_head_gh_pr_commands_pass_repo` (E 207; B5)<br>`REPO_STOP` (E 170, 171, 172, 173; K6)<br>`test_error_table_rows` (E 1110, 1116; B6)<br>`OUTCOME_REASONS` (E 821; K15) | `This pull request belongs to <a/b>`: E 171 (`REPO_STOP`)<br>`The repository does not match the pull request`: E 1110 (`test_error_table_rows`)<br>`the repository does not match`: E 821 (`OUTCOME_REASONS`) | `names another repository than this checkout's origin` |
| commit cannot be fetched | S 42, S 109, S 110, S 419, S 514 | `test_skill_pinned_commits` (E 218, 226, 229, 230; B9)<br>`test_error_table_rows` (E 1108, 1116; B6) | `if that fetch fails, stop with status `failed``: E 226 (`test_skill_pinned_commits`)<br>`A commit cannot be fetched`: E 1108 (`test_error_table_rows`) | `A commit of the pull request cannot be fetched`<br>`STOP at Wave 0 after the one fallback fetch` |
| right-hand side other than `HEAD` | S 43, S 113 | `test_skill_local_diff_guards` (E 250; B3)<br>`test_classification_table_has_no_stale_entries` (W 5330-5335, B16) | `A right-hand side other than `HEAD``: E 250 (`test_skill_local_diff_guards`), W 3739 (`WRITE_VERB_CLASSIFICATION`)<br>`the right-hand side must be HEAD`: W 3739 (`WRITE_VERB_CLASSIFICATION`) | `names a right-hand side other than `HEAD`` |
| size | S 44, S 169, S 172, S 175, S 419, S 524, CM 51 | `test_wave1_size_rules` (E 379, 384; B7)<br>`test_error_table_rows` (E 1118, 1119, 1120, 1121, 1122; B6)<br>`OUTCOME_REASONS` (E 824; K15) | `Diff too large (<N> lines). Narrow the target, or rerun with --force.`: E 379 (`test_wave1_size_rules`), E 1120 (`test_error_table_rows`)<br>`the size stop`: E 824 (`OUTCOME_REASONS`) | `still over 5000: stop, status `failed``<br>`A size stop in snapshot mode`<br>`the review stops` |
| `--revagent` | S 45, S 99, S 100, S 511, S 512, CM 57, CM 65 | `test_skill_revagent_step_first_and_messages_unchanged` (E 195; B10)<br>`test_error_table_rows` (E 1123; B6)<br>`test_error_handling_rows` (R 102-108, B8)<br>`test_validation_precedes_env_check_and_is_depth_independent` (R 92-99, B15) | `--revagent requires a value: one of opus, sonnet, haiku, fable.`: R 21 (`MISSING_MSG`), E 163 (`REVAGENT_MISSING`)<br>`--revagent: unsupported value '<v>'`: R 23 (`UNSUPPORTED_MSG`), E 165 (`REVAGENT_UNSUPPORTED`)<br>`missing or unsupported value STOPs`: R 99 (`test_validation_precedes_env_check_and_is_depth_independent`) | ``--revagent` value missing or unsupported`<br>`STOPs with an error before any work` |
| head moves twice | S 150, S 419, S 515 | `test_wave1_one_diff_command_per_mode` (E 314, 315, 316, 317; B2)<br>`test_error_table_rows` (E 1109, 1116; B6)<br>`OUTCOME_REASONS` (E 823; K15) | `moves again, stop with status `failed``: E 316 (`test_wave1_one_diff_command_per_mode`)<br>`The head moves twice during collection`: E 1109 (`test_error_table_rows`)<br>`the head moved twice during collection`: E 823 (`OUTCOME_REASONS`) | none |
| none here, some at GitHub | S 155, S 160, S 419 | `test_wave1_file_count_rows_and_empty_diff` (E 322, 327, 334, 336; B11)<br>`OUTCOME_REASONS` (E 822; K15) | `\| None here, some at GitHub \| Stop, status `failed` \|`: E 322 (`test_wave1_file_count_rows_and_empty_diff`)<br>`unless GitHub reports changed files`: E 334 (`test_wave1_file_count_rows_and_empty_diff`)<br>`no changed files here while GitHub reports some`: E 822 (`OUTCOME_REASONS`) | none |
| only binary files; every pass failed | S 419 | `test_wave3_outcome_table` (E 917, 918, 919, 920; B12)<br>`OUTCOME_REASONS` (E 825, 826; K15) | `a target with only binary files`: E 825 (`OUTCOME_REASONS`)<br>`every pass failed`: E 826 (`OUTCOME_REASONS`) | none |
| worker-mode refusal | CM 139, CM 141 | `test_command_unattended_section_keeps_every_line` (E 1185-1191, B14)<br>`test_unattended_section_content` (W 1821-1823, B17) | none | `is refused before any work and the refusal is printed in chat only`<br>`are refused before any work` |
| `sc:workflow` unavailable | S 522 | none named | none | `Surface the remediation spec path and stop`<br>``sc:workflow` unavailable` |

The probe searches. Command for each: `grep -rn -F --include=*.py -- '<probe>' tests`. Each hit is given as file and line, the top-level name that holds the line, and whether that place reads this command or this skill (E, R and C are the test files of this command and its skill, so a hit there counts; a hit in W counts when its table entry names `auggie-review`, and such an entry is quoted as an X block; a hit in any other file counts as no when that file does not hold the text `auggie`).

| Stop | Probe | Hits |
|---|---|---|
| target cannot be resolved | `Target cannot be resolved` | no line printed |
| target cannot be resolved | `none of the above are resolvable` | no line printed |
| target cannot be resolved | `the target or a commit cannot be resolved` | tests/commands/test_auggie_review_engine.py:820 `OUTCOME_REASONS` reads this command: yes |
| not in a git working tree | `The session is not inside a git working tree` | no line printed |
| not in a git working tree | `STOP if not in repo` | no line printed |
| not in a git working tree | `git rev-parse --is-inside-work-tree` | tests/commands/test_auggie_review_revagent.py:94 `test_validation_precedes_env_check_and_is_depth_independent` reads this command: yes<br>tests/commands/test_auggie_review_engine.py:193 `test_skill_revagent_step_first_and_messages_unchanged` reads this command: yes<br>tests/troubleshoot/backtest/test_git_replay_integration.py:7 reads this command: no |
| not in a git working tree | `Run outside a git working tree` | no line printed |
| not in a git working tree | `repo is a git working tree` | no line printed |
| `gh` not logged in | ``gh auth status` reports unauthed` | no line printed |
| `gh` not logged in | `STOP if unauthed` | no line printed |
| `gh` not logged in | ``gh auth login` hint` | no line printed |
| `gh` not logged in | `without an authed `gh` CLI` | no line printed |
| `gh` not logged in | ``gh` authed (if PR target)` | tests/commands/test_auggie_review_engine.py:1211 `test_command_examples_and_flow` reads this command: yes |
| other repository | `names another repository than this checkout's origin` | no line printed |
| other repository | `This pull request belongs to <a/b>` | tests/commands/test_auggie_review_engine.py:171 `REPO_STOP` reads this command: yes |
| other repository | `The repository does not match the pull request` | tests/commands/test_auggie_review_engine.py:1110 `test_error_table_rows` reads this command: yes |
| other repository | `the repository does not match` | tests/commands/test_auggie_review_engine.py:821 `OUTCOME_REASONS` reads this command: yes |
| commit cannot be fetched | `A commit of the pull request cannot be fetched` | no line printed |
| commit cannot be fetched | `if that fetch fails, stop with status `failed`` | tests/commands/test_auggie_review_engine.py:226 `test_skill_pinned_commits` reads this command: yes |
| commit cannot be fetched | `A commit cannot be fetched` | tests/commands/test_auggie_review_engine.py:1108 `test_error_table_rows` reads this command: yes |
| commit cannot be fetched | `STOP at Wave 0 after the one fallback fetch` | no line printed |
| right-hand side other than `HEAD` | `names a right-hand side other than `HEAD`` | no line printed |
| right-hand side other than `HEAD` | `A right-hand side other than `HEAD`` | tests/commands/test_auggie_review_engine.py:250 `test_skill_local_diff_guards` reads this command: yes<br>tests/skills/test_worker_contract.py:3739 `WRITE_VERB_CLASSIFICATION` reads this command: yes |
| right-hand side other than `HEAD` | `the right-hand side must be HEAD` | tests/skills/test_worker_contract.py:3739 `WRITE_VERB_CLASSIFICATION` reads this command: yes |
| size | `Diff too large (<N> lines). Narrow the target, or rerun with --force.` | tests/commands/test_auggie_review_engine.py:379 `test_wave1_size_rules` reads this command: yes<br>tests/commands/test_auggie_review_engine.py:1120 `test_error_table_rows` reads this command: yes |
| size | `still over 5000: stop, status `failed`` | no line printed |
| size | `A size stop in snapshot mode` | no line printed |
| size | `the size stop` | tests/commands/test_auggie_review_engine.py:824 `OUTCOME_REASONS` reads this command: yes |
| size | `the review stops` | no line printed |
| `--revagent` | ``--revagent` value missing or unsupported` | no line printed |
| `--revagent` | `--revagent requires a value: one of opus, sonnet, haiku, fable.` | tests/commands/test_auggie_review_revagent.py:21 `MISSING_MSG` reads this command: yes<br>tests/commands/test_auggie_review_engine.py:163 `REVAGENT_MISSING` reads this command: yes |
| `--revagent` | `--revagent: unsupported value '<v>'` | tests/commands/test_auggie_review_revagent.py:23 `UNSUPPORTED_MSG` reads this command: yes<br>tests/commands/test_auggie_review_engine.py:165 `REVAGENT_UNSUPPORTED` reads this command: yes |
| `--revagent` | `missing or unsupported value STOPs` | tests/commands/test_auggie_review_revagent.py:99 `test_validation_precedes_env_check_and_is_depth_independent` reads this command: yes |
| `--revagent` | `STOPs with an error before any work` | no line printed |
| head moves twice | `moves again, stop with status `failed`` | tests/commands/test_auggie_review_engine.py:316 `test_wave1_one_diff_command_per_mode` reads this command: yes |
| head moves twice | `The head moves twice during collection` | tests/commands/test_auggie_review_engine.py:1109 `test_error_table_rows` reads this command: yes |
| head moves twice | `the head moved twice during collection` | tests/commands/test_auggie_review_engine.py:823 `OUTCOME_REASONS` reads this command: yes |
| none here, some at GitHub | `\| None here, some at GitHub \| Stop, status `failed` \|` | tests/commands/test_auggie_review_engine.py:322 `test_wave1_file_count_rows_and_empty_diff` reads this command: yes |
| none here, some at GitHub | `unless GitHub reports changed files` | tests/commands/test_auggie_review_engine.py:334 `test_wave1_file_count_rows_and_empty_diff` reads this command: yes |
| none here, some at GitHub | `no changed files here while GitHub reports some` | tests/commands/test_auggie_review_engine.py:822 `OUTCOME_REASONS` reads this command: yes |
| only binary files; every pass failed | `a target with only binary files` | tests/commands/test_auggie_review_engine.py:825 `OUTCOME_REASONS` reads this command: yes |
| only binary files; every pass failed | `every pass failed` | tests/commands/test_auggie_review_engine.py:826 `OUTCOME_REASONS` reads this command: yes |
| worker-mode refusal | `is refused before any work and the refusal is printed in chat only` | no line printed |
| worker-mode refusal | `are refused before any work` | no line printed |
| `sc:workflow` unavailable | `Surface the remediation spec path and stop` | no line printed |
| `sc:workflow` unavailable | ``sc:workflow` unavailable` | no line printed |

## Part four: the baseline

The baseline command of the plan's Constraints, output saved as `./artifacts/t1-baseline-test.log` with the command on its first line. Output of `grep -n -E '^\$ |passed|failed|error|rc=' ./artifacts/t1-baseline-test.log`:

~~~~~text
1:$ uv run pytest tests/commands/test_auggie_review_engine.py tests/commands/test_auggie_review_revagent.py tests/commands/test_auggie_review_remediation_chain.py tests/commands/test_impact_command.py tests/skills/test_worker_contract.py tests/skills/test_codegraph_adoption.py tests/skills/test_model_alias_policy.py tests/pr_submit tests/identity/test_no_typed_names.py tests/agents tests/unit/test_cli_install.py tests/core/test_how_we_work_routing_table.py tests/cli/reflect/test_remediation_source_template.py -q
87:5655 passed, 3 skipped, 6 xfailed, 1 warning in 279.94s (0:04:39)
88:rc=0
~~~~~

A separate check beside the baseline: the tests named in part three, run by node id with `-v`, output saved as `./artifacts/t1-named-tests.log`. Its first line (the command) and its last three lines:

~~~~~text
$ uv run pytest tests/commands/test_auggie_review_engine.py::test_skill_required_input_and_output_contract tests/commands/test_auggie_review_engine.py::test_wave1_one_diff_command_per_mode tests/commands/test_auggie_review_engine.py::test_skill_local_diff_guards tests/commands/test_auggie_review_engine.py::test_skill_snapshot_guards tests/commands/test_auggie_review_engine.py::test_skill_head_gh_pr_commands_pass_repo tests/commands/test_auggie_review_engine.py::test_error_table_rows tests/commands/test_auggie_review_engine.py::test_wave1_size_rules tests/commands/test_auggie_review_revagent.py::test_error_handling_rows tests/commands/test_auggie_review_engine.py::test_skill_pinned_commits tests/commands/test_auggie_review_engine.py::test_skill_revagent_step_first_and_messages_unchanged tests/commands/test_auggie_review_engine.py::test_wave1_file_count_rows_and_empty_diff tests/commands/test_auggie_review_engine.py::test_wave3_outcome_table tests/commands/test_auggie_review_engine.py::test_command_examples_and_flow tests/commands/test_auggie_review_engine.py::test_command_unattended_section_keeps_every_line tests/commands/test_auggie_review_revagent.py::test_validation_precedes_env_check_and_is_depth_independent tests/skills/test_worker_contract.py::test_classification_table_has_no_stale_entries tests/commands/test_auggie_review_engine.py::test_wave2_pull_request_content_from_numbered_copies_only tests/commands/test_auggie_review_engine.py::test_wave3_report_header tests/commands/test_auggie_review_engine.py::test_wave1_size_bounds tests/commands/test_auggie_review_engine.py::test_wave1_chunks tests/commands/test_auggie_review_engine.py::test_skill_data_rule_and_command_rules_before_wave0 tests/commands/test_auggie_review_engine.py::test_prompts_data_rule_and_masking tests/commands/test_auggie_review_engine.py::test_agent_data_rule_and_reading_rule_for_numbered_copies tests/commands/test_auggie_review_engine.py::test_wave2_searched_name_never_in_command_text tests/commands/test_auggie_review_engine.py::test_posting_path_rule tests/commands/test_auggie_review_engine.py::test_wave3_secrets_check_audit_forms_and_lowering tests/commands/test_auggie_review_engine.py::test_wave2_order_two_sources_and_no_lead_finding tests/commands/test_auggie_review_engine.py::test_wave3_match_rule_and_step_name tests/commands/test_auggie_review_engine.py::test_wave3_pull_request_lines_checked_in_numbered_copies tests/commands/test_auggie_review_engine.py::test_wave2_depth_rows_and_search_rules tests/commands/test_auggie_review_engine.py::test_codegraph_fallback_covers_every_state tests/commands/test_auggie_review_engine.py::test_codegraph_two_conditions_in_skill_and_agent tests/commands/test_auggie_review_engine.py::test_posting_step tests/skills/test_worker_contract.py::test_unattended_section_content[auggie-review] tests/commands/test_auggie_review_remediation_chain.py::test_chain_order tests/commands/test_auggie_review_remediation_chain.py::test_dispatch_literals tests/commands/test_auggie_review_engine.py::test_rubric_keeps_its_line_count_and_every_table_row tests/commands/test_auggie_review_engine.py::test_skill_evidence_folder tests/commands/test_auggie_review_engine.py::test_copy_block_writes_flat_numbered_copies -v
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================== 45 passed, 1 warning in 145.93s (0:02:25) ===================
rc=0
~~~~~

Node ids given: 39. Node ids with a `PASSED` line: 39. Result lines in that log: 45; of them with `FAILED`, `SKIPPED`, `XFAIL`, `XPASS` or `ERROR`: 0. The result lines:

~~~~~text
tests/commands/test_auggie_review_engine.py::test_skill_required_input_and_output_contract PASSED [  2%]
tests/commands/test_auggie_review_engine.py::test_wave1_one_diff_command_per_mode PASSED [  4%]
tests/commands/test_auggie_review_engine.py::test_skill_local_diff_guards PASSED [  6%]
tests/commands/test_auggie_review_engine.py::test_skill_snapshot_guards PASSED [  8%]
tests/commands/test_auggie_review_engine.py::test_skill_head_gh_pr_commands_pass_repo PASSED [ 11%]
tests/commands/test_auggie_review_engine.py::test_error_table_rows PASSED [ 13%]
tests/commands/test_auggie_review_engine.py::test_wave1_size_rules PASSED [ 15%]
tests/commands/test_auggie_review_revagent.py::test_error_handling_rows PASSED [ 17%]
tests/commands/test_auggie_review_engine.py::test_skill_pinned_commits PASSED [ 20%]
tests/commands/test_auggie_review_engine.py::test_skill_revagent_step_first_and_messages_unchanged PASSED [ 22%]
tests/commands/test_auggie_review_engine.py::test_wave1_file_count_rows_and_empty_diff PASSED [ 24%]
tests/commands/test_auggie_review_engine.py::test_wave3_outcome_table PASSED [ 26%]
tests/commands/test_auggie_review_engine.py::test_command_examples_and_flow PASSED [ 28%]
tests/commands/test_auggie_review_engine.py::test_command_unattended_section_keeps_every_line PASSED [ 31%]
tests/commands/test_auggie_review_revagent.py::test_validation_precedes_env_check_and_is_depth_independent PASSED [ 33%]
tests/skills/test_worker_contract.py::test_classification_table_has_no_stale_entries PASSED [ 35%]
tests/commands/test_auggie_review_engine.py::test_wave2_pull_request_content_from_numbered_copies_only PASSED [ 37%]
tests/commands/test_auggie_review_engine.py::test_wave3_report_header PASSED [ 40%]
tests/commands/test_auggie_review_engine.py::test_wave1_size_bounds[1500-up to 1500] PASSED [ 42%]
tests/commands/test_auggie_review_engine.py::test_wave1_size_bounds[1501-1501 to 5000] PASSED [ 44%]
tests/commands/test_auggie_review_engine.py::test_wave1_size_bounds[5000-1501 to 5000] PASSED [ 46%]
tests/commands/test_auggie_review_engine.py::test_wave1_size_bounds[5001-over 5000] PASSED [ 48%]
tests/commands/test_auggie_review_engine.py::test_wave1_chunks PASSED    [ 51%]
tests/commands/test_auggie_review_engine.py::test_skill_data_rule_and_command_rules_before_wave0 PASSED [ 53%]
tests/commands/test_auggie_review_engine.py::test_prompts_data_rule_and_masking PASSED [ 55%]
tests/commands/test_auggie_review_engine.py::test_agent_data_rule_and_reading_rule_for_numbered_copies PASSED [ 57%]
tests/commands/test_auggie_review_engine.py::test_wave2_searched_name_never_in_command_text PASSED [ 60%]
tests/commands/test_auggie_review_engine.py::test_posting_path_rule PASSED [ 62%]
tests/commands/test_auggie_review_engine.py::test_wave3_secrets_check_audit_forms_and_lowering PASSED [ 64%]
tests/commands/test_auggie_review_engine.py::test_wave2_order_two_sources_and_no_lead_finding PASSED [ 66%]
tests/commands/test_auggie_review_engine.py::test_wave3_match_rule_and_step_name PASSED [ 68%]
tests/commands/test_auggie_review_engine.py::test_wave3_pull_request_lines_checked_in_numbered_copies PASSED [ 71%]
tests/commands/test_auggie_review_engine.py::test_wave2_depth_rows_and_search_rules PASSED [ 73%]
tests/commands/test_auggie_review_engine.py::test_codegraph_fallback_covers_every_state PASSED [ 75%]
tests/commands/test_auggie_review_engine.py::test_codegraph_two_conditions_in_skill_and_agent PASSED [ 77%]
tests/commands/test_auggie_review_engine.py::test_posting_step PASSED    [ 80%]
tests/skills/test_worker_contract.py::test_unattended_section_content[auggie-review] PASSED [ 82%]
tests/commands/test_auggie_review_remediation_chain.py::test_chain_order[command option row] PASSED [ 84%]
tests/commands/test_auggie_review_remediation_chain.py::test_chain_order[command example] PASSED [ 86%]
tests/commands/test_auggie_review_remediation_chain.py::test_chain_order[skill step 4] PASSED [ 88%]
tests/commands/test_auggie_review_remediation_chain.py::test_chain_order[ref offer prompt] PASSED [ 91%]
tests/commands/test_auggie_review_remediation_chain.py::test_dispatch_literals PASSED [ 93%]
tests/commands/test_auggie_review_engine.py::test_rubric_keeps_its_line_count_and_every_table_row PASSED [ 95%]
tests/commands/test_auggie_review_engine.py::test_skill_evidence_folder PASSED [ 97%]
tests/commands/test_auggie_review_engine.py::test_copy_block_writes_flat_numbered_copies PASSED [100%]
~~~~~

Output of `git status --short -- src tests` after all of the above (between the fences; nothing was printed):

~~~~~text
~~~~~
