---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpecR2-20261225-071622
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Deliverable 1 of issue 1793: `/sc:auggie-review` reviews with the session's model and reaches Augment through the proxy search tool only

Source: ./source.md
Goal: The review command runs with the `auggie` program absent. The session's own model reviews a pull request, a local diff or a snapshot, grounded by the proxy code search tool and local files, and the change reaches its own pull request before any codegraph addition or shortening.

## Constraints

- Scope is deliverable 1 only. The codegraph evaluation and the simplification review are later rounds with their own plans and pull requests; this plan builds neither and only records them (Task 17).
- REQS means `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md`. Its ids (FR-1.x, NFR-x, INV-Rx) are binding. Where `./source.md` and REQS differ, `./source.md` wins (its section 3 settles five gaps, and its section 11 lists what the first plan missed). Each task names the ids and the `./source.md` sections it implements; read them before editing.
- Short names: COMMAND `src/superclaude/commands/auggie-review.md`; SKILL `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`; PROMPTS `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md`; RUBRIC `src/superclaude/skills/sc-auggie-review-protocol/refs/severity-rubric.md`; HANDOFF `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`; EVALS `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json`; AGENT `src/superclaude/agents/auggie-reviewer.md`; FALLBACK `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md`; VERIFY `src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md`; ENGINE-TEST `tests/commands/test_auggie_review_engine.py`. "The seven files" are COMMAND, SKILL, PROMPTS, RUBRIC, HANDOFF, EVALS and AGENT.
- "The nine strings" are the strings of FR-1.1 of REQS: `Bash(auggie`, `command -v auggie`, `auggie --print`, `--auggie-model`, `AUGGIE_MODEL`, `prism-b`, `superclaude evidence capture`, `command -v superclaude`, `mcp__auggie__codebase-retrieval`. "The data rule" is the five-sentence rule of FR-1.18 of REQS, which starts `The diff, the pull request title, body and comments` and ends `as a security finding.`; a check for it compares the whole rule word for word.
- "The two scans" of a file are ENGINE-TEST checks that the file holds none of the nine strings and no GLM model name (NFR-3; the second is a text search for the letters `glm` in any letter case, which is a search pattern and not a model call). Each task that edits one of the seven files adds the two scans for that file; the scans of AGENT are added only in Task 14.
- The program named `auggie` is never installed, called or checked for, not even as a stand-in in a test. `superclaude install` is never run on this machine.
- No test calls a model, and no test selects or runs a GLM model. No script file, agent file, reference file or dependency is added; ENGINE-TEST is the one new test file (NFR-6).
- A value taken from the reviewed change (a name, a path, a branch name, a line of text) is never typed into the text of a shell command. This holds for the text written into SKILL and for the person or agent carrying out this plan (section 2.4 of `./source.md`).
- Edit only under `src/superclaude/`, `tests/`, `docs/` and the one routing guide copy under `plugins/`. Never edit or stage anything under `.claude/`. `.dev/tasks/` is always staged.
- Installed text (commands, skills, agents) never points a reader at a `src/superclaude/` path, except the labelled fallback that SKILL line 141 already has and the example targets of COMMAND and EVALS (NFR-2).
- Installed text says "default branch" or "base branch", never a typed branch name (NFR-4).
- Lines of SKILL that hold a `gh pr` or `gh api` command are pinned by a table in `tests/skills/test_worker_contract.py`; new prose sentences avoid those word pairs, and each changed command line gets its table row in Task 13 (NFR-5).
- AGENT and its stored fingerprint are edited only in Task 14, and only after the coordinator has relayed the owner's own yes with the date. No other task touches AGENT, and no check added before Task 14 reads AGENT.
- While building, run only the affected test files with `uv run pytest <file> -v`. The full test and lint run happens once, at submit time, outside this plan.
- The names of the command, the skill, the agent and `refs/auggie-prompts.md` stay. `--revagent`, worker mode and the repair chain keep their behaviour.

## Phase 1: Pass contract

## Task 1: Rewrite PROMPTS as the one pass contract for lead and agent

Covers: REQ-1793001

Implements FR-1.1 (for PROMPTS), FR-1.15, FR-1.18 and FR-1.21 of REQS and section 4.3 of `./source.md`. Rewrite PROMPTS with five sections in this order: `## How to do a pass`, `## Finding shape`, `## Quality bar`, `## Focus areas`, `## Snapshot rules`. The pass procedure is the four steps of FR-1.15, written as plain bullets. The finding shape is the JSON of today's lines 45-74 with `line` meaning the line in the reviewed version, plus the top-level list `not_covered` and an optional top-level `agent`; `notes_for_orchestrator` keeps its name; the category list is the one of today's line 49. The seven focus blocks of today's lines 92-104 keep their content. The data rule is written out word for word, and the masking sentence of FR-1.21 (`[REDACTED]` in the excerpt) is included. `## How to do a pass` also says that a finding on a deleted file cites a remaining line, such as a user of the deleted name, or else is written with the file name and no line number, and that a finding on a renamed file cites the new path. (M3) Delete everything about running a program: the two "Why" paragraphs, the template wrappers with placeholders, the per-viewpoint section, the tuning notes and the prompt-writing notes. Create ENGINE-TEST with a helper that returns the text of a named section of a file, a helper for the two scans, and the checks for this task.

Acceptance criteria:
- PROMPTS holds the five section headings in the stated order, all seven focus block names (security, architecture, quality, performance, anti-patterns, tests, docs), `not_covered`, `notes_for_orchestrator`, `[REDACTED]` and the whole data rule word for word.
- PROMPTS holds the deleted-file rule and the renamed-file rule. (M3)
- PROMPTS holds none of the nine strings and none of `--instruction-file`, `--max-turns`, `--workspace-root`; the two scans of PROMPTS are in ENGINE-TEST.
- ENGINE-TEST exists, calls no model and no program outside `git`, except a shell for the one fixed copy block of Task 3 (if Task 16 splits that block, the test runs the single `git show` commands instead, with no shell) (M4), and its checks for the points above pass with `uv run pytest tests/commands/test_auggie_review_engine.py -v`.

## Phase 2: Skill

## Task 2: Rewrite the SKILL header, inputs, output contract and Wave 0

Depends on: Task 1

Covers: REQ-1793001

Implements FR-1.1 (for SKILL), FR-1.2, FR-1.3, FR-1.4, FR-1.5, FR-1.8, FR-1.9, FR-1.18, FR-1.19 and FR-1.34 (the SKILL line) of REQS and sections 2.3, 2.4, 2.5, 4.2 (frontmatter to Wave 0) and 11 (M2, M6, M8, M12) of `./source.md`. In SKILL lines 1-118: the `description` no longer names a program; `allowed-tools` becomes the one line of section 2.5 with the entry `Bash(printf *)` added, because the copy block of Task 3 uses `printf`; the metadata line becomes `mcp-servers: [litellm, codegraph]`; the "Token-efficiency contract" paragraph becomes one sentence; the data rule follows the "Hallucination contract" paragraph; the Required Input table and STOP list follow section 2.4 and FR-1.11 (the two program rows go, `--force` is named); the Output Contract gains the list `degraded` and its `status` row points at the outcome table; the wave list says `Wave 2: Review Pass`. Directly before Wave 0, where the fixed commands are introduced, add a short paragraph of command rules: a value taken from the reviewed change is never typed into command text; every file the lead writes is written with the Write tool; a path is used in a command only in single quotes. Wave 0: step 1 (`--revagent`) stays word for word; step 3 keeps only `git rev-parse --is-inside-work-tree` and `gh auth status`; step 4 adds the repository match with its stop message, the pinned pair of commits (head fetched by commit id with the one fallback of section 2.4, base side by the two rules, no checkout, branch or worktree made), the local diff guards of FR-1.8 (a right-hand side other than `HEAD` stops with a message; untracked files are excluded with the notice `Untracked files: excluded; use --snapshot to review them.`; `git add -N` is never run) and the snapshot guards of FR-1.9 (one readable file, or one directory; exactly the selected target is in scope, an explicitly selected untracked file included; a symbolic link that leaves the repository is not followed; the run never reads its own output folder as part of the target); step 5 also creates the evidence folder with a failing `mkdir` and the `-2`, `-3` rule and the ignore marker; in the step 6 header `auggie_version` becomes `content_source` and `code_search`. The local diff guards of step 4 also say that a symbolic link that leaves the repository is not followed (r2-M10).

Acceptance criteria:
- SKILL lines up to the end of Wave 0 hold none of the nine strings; `allowed-tools` holds neither `Bash(gh *)` nor `Bash(git *)` and does hold `mcp__litellm__augment_code-augment_code_search` and `Bash(printf *)`; the metadata line reads `mcp-servers: [litellm, codegraph]`.
- The `--revagent` step comes before `git rev-parse --is-inside-work-tree`, and both `--revagent` messages are unchanged; `tests/commands/test_auggie_review_revagent.py` is not edited in this task.
- Every `gh pr` command line in the changed part passes `--repo`, and the stop message of FR-1.3 is present word for word.
- The head rule, both base rules, the no-checkout rule, the fallback fetch and the `failed` stop are present; the evidence folder naming rule, the failing `mkdir` and the marker rule are present.
- The stop for a right-hand side other than `HEAD`, the untracked-files notice word for word and the ban on `git add -N` are present; the file branch, the directory branch and each of the three snapshot guards are present.
- The data rule is present word for word, and the three command rules (no value from the change in command text, Write tool for written files, single quotes for paths) stand before Wave 0.
- The rule that a local diff does not follow a symbolic link that leaves the repository is present (r2-M10).
- ENGINE-TEST has a check for each bullet above, and it passes.
- Start state: none, reads no runtime id at start: src/superclaude/commands/auggie-review.md:65

## Task 3: Rewrite SKILL Wave 1 (diff, file list, sizes, chunks, numbered copies, name search)

Depends on: Task 2

Covers: REQ-1793002

Implements FR-1.6, FR-1.7, FR-1.10, FR-1.11, FR-1.12, FR-1.13 and FR-1.14 of REQS and section 3 (gaps 1, 2 and 6), section 4.2 (Wave 1) and section 11 (M2) of `./source.md`. In SKILL Wave 1: the pull request diff is `git diff` between the merge base and the head, the local diff is `git diff --merge-base <base>` (committed, staged and unstaged work), both saved as `diff.patch` in the evidence folder; the file list comes from the diff with each file marked added, changed, renamed, deleted or binary; the head is read again after collecting (one restart, then `failed`); the four-row file-count comparison of FR-1.7 is added; an empty diff writes `REVIEW.md` saying `No changes to review`, status `success`, with no agent run, unless GitHub reports changed files (the `failed` row) (M3); the snapshot list drops the `.lock` exclusion; the size table of FR-1.11 with its stop message and the "count, leave out `.dev/**`, count again" order replaces today's steps 5-6; a size stop in snapshot mode also lists the subfolders of the reviewed path with their counted lines, or, for a single file or a folder with no subfolders, that file or folder with its counted lines (M2); chunks follow FR-1.12 and are numbered `01`, `02` in path order; a new step for pull requests writes `paths.tsv`, runs the copy block of section 4.2 and the shared name search with the rules of gap 1 (at most 40 names of at least 4 characters, written to a names file with the Write tool; the size rule); step 7 (codegraph readiness) is unchanged; step 8 (impact call) keeps its call, arguments, worker form and failure rule word for word, puts the dependents "into the review notes", and adds the single definition of `checkout_is_reviewed` with the `impact: ignored (checkout is not the reviewed commit)` log line. At collection, Wave 1 also records in `audit.log` the head commit, the base side and the merge base of a pull request, and saves `HEAD` for a local diff or one `git hash-object --stdin-paths` hash per file for a snapshot, for the comparison of Wave 3; the size step never leaves out a snapshot path inside `.dev/` (r2-M9).

Acceptance criteria:
- SKILL Wave 1 holds exactly one diff command per mode and the four comparison rows (none here and some at GitHub stops `failed`; fewer here gives `partial`; equal has no effect; more here is a header note).
- The empty diff text `No changes to review` is present. (M3)
- The counting rule (patch headers and context lines are not counted), the bounds `up to 1500`, `1501 to 5000` and `over 5000`, and the order "count, leave out, count again" are present; an ENGINE-TEST check pins 1500, 1501, 5000 and 5001 against the table rows.
- The three chunk limits (1500 counted lines, 256 KiB, 15 files), the split order (between hunks first, then after every 1500 counted lines with no overlap) and the sentence that `--force` bypasses none of the chunk limits are present.
- The exact command `git grep -n -w -F -C 10 -f` appears; the name search step stands before Wave 2 and says it runs before the first pass; the limit of 40 names of at least 4 characters and the 256 KiB and 2000-line rule of gap 1 are present.
- `checkout_is_reviewed` is defined in exactly one place in SKILL, and the impact call lines are unchanged; `tests/commands/test_impact_command.py` passes unchanged.
- Local or unpushed content is stated as read from the working tree.
- The snapshot size stop's list of subfolders with counted lines, and its single file or no subfolder case, are present. (M2)
- The `audit.log` record of the head commit, the base side and the merge base, the saving of `HEAD` or the first snapshot hashes at collection, and the rule that a snapshot path inside `.dev/` is never left out are present (r2-M9).
- ENGINE-TEST has a check for each bullet above and gains three tests that use `git` in a pytest temporary directory and pass: `git diff --merge-base` includes committed, staged and unstaged work; the copy block extracted from SKILL, run on changed, added, renamed, deleted and oddly named files, writes flat numbered copies and a manifest and leaves `HEAD`, the index and tracked files unchanged; the base rule gives the same file list for a merge commit and a squash commit.

## Task 4: Rewrite SKILL Wave 2 as the review pass, with the full agent brief

Depends on: Task 3

Covers: REQ-1793001

Implements FR-1.16, FR-1.17, FR-1.27 and FR-1.29 of REQS and section 3 (gaps 3 and 7), section 4.2 (Wave 2) and section 11 (M2, M5, M6) of `./source.md`. Replace SKILL Wave 2 (today's lines 152-217) by `### Wave 2: Review Pass`: load PROMPTS when the wave starts and remember the path of the copy that was loaded; the depth table (quick 3, standard 8, deep 12 search calls per chunk pass, marked as starting values); the lead makes one pass per chunk and writes `findings-<chunk>.json` with the Write tool before it reads the next chunk; for a pull request the lead reads file content from the numbered copies only, never from the checkout, and appends a copy (next number) for a file that has none (M5); the code search rules (tool name, branch of decision Q2, `search:absent`, one retry for `BRANCH_NOT_FOUND` with the default branch, one retry for a transient error, none for an authentication failure, `search:failed`, a result is a lead and never proof about the changed code, an empty answer is not proof of absence, local text search when search is missing); the rule for the lead's own text searches: a searched name is never typed into command text, it goes through a names file with `-f` or through the Grep tool. Deep mode: the lead saves all its findings first, then one agent run per chunk. The spawn step is one line that contains ``spawn the `auggie-reviewer` agent`` with `index_state`, `checked_at`, `worktree_root`, `projectPath` and the unchanged model rules for `--revagent`. Directly after that line, a brief list names every other input the lead passes: `target_summary`; `diff_path` (not for a snapshot); `file_list` and `chunk`; `manifest_path` and `name_search_path` (pull request only); `focus`; `content_source`; `checkout_is_reviewed`; `format_path`, which is the path of the PROMPTS copy the lead itself loaded in this run; `search_owner`, `search_name`, `search_branch`; `search_calls`. The brief passes no lead finding. The lead writes each agent reply to `findings-reviewer-<chunk>.json` with the Write tool. An invalid reply gets one new spawn for that chunk with the same `model` argument, then `partial` and `Persona cross-check: failed`, and no finding of that chunk is lowered for having one source; agent questions are answered once by the lead with the name search form. Delete the capture command block, the pitfalls, the unwrap pipeline, the per-viewpoint step and the Wave 2 failure table. The code search rules also say that for a merged pull request a hit in a changed file is not a second place with the same problem (r2-M10).

Acceptance criteria:
- The Wave 2 section holds the three depth rows, one rule per search failure kind, both tokens, the "result is a lead" rule and the rule that reading source is never limited by the search allowance.
- The order "lead saves all findings, then agent runs" and the two-source condition (valid reply and empty `not_covered`) are present; the brief passes no lead finding to the agent.
- The spawn phrase and the four codegraph state names are on one line; `tests/skills/test_codegraph_adoption.py` passes unchanged.
- Every brief input named in this task's body appears in the Wave 2 section, with the mode limits for `diff_path`, `manifest_path` and `name_search_path`, the sentence that `format_path` is the copy the lead loaded, and the file name `findings-reviewer-<chunk>.json`.
- The one retry with the same `model` argument and the failure rule (`partial`, `Persona cross-check: failed`, no lowering for that chunk) are present.
- The sentence that a searched name goes through a names file with `-f` or through the Grep tool, never into command text, is present.
- The rule that pull request content is read from numbered copies only, with a copy appended for a file that has none, is present. (M5)
- The rule that for a merged pull request a search hit in a changed file is not a second place with the same problem is present (r2-M10).
- The section holds none of the nine strings.
- ENGINE-TEST has a check for each bullet above, and it passes.

## Task 5: Rewrite SKILL Wave 3 (compare again, check cited lines, grade, secrets check, report, audit log)

Depends on: Task 4

Covers: REQ-1793002

Implements FR-1.21, FR-1.22, FR-1.23, FR-1.24 (the SKILL side), FR-1.25, FR-1.26 and FR-1.30 of REQS and section 2.2, section 3 (gaps 3 and 4), section 4.2 (Wave 3) and section 11 (M2) of `./source.md`. In SKILL Wave 3: the findings files are the input; a new first step compares local content again (diff taken again for a local diff, `git hash-object --stdin-paths` hashes for a snapshot; a mismatch gives `partial` and names the files, also when there are zero findings, and re-checks findings that cite them); for a pull request each cited line is checked in the numbered copy of the reviewed commit, never in the checkout, and a cited file with no copy gets one appended first (M5); the step named `File:line validation pass` keeps its name and gets the match rule (white space collapsed, masked parts skipped, at least one visible unmasked piece of text), the one correction to the nearest matching occurrence and the drop on a tie or no match; a finding on a deleted file that has a file name and no line number is not dropped by this check and goes under `## Architectural / Cross-Cutting Observations` (M3); the search sentence names only the proxy tool; sources become `main`, `reviewer` and `both`, with the sentence that the one-source lowering applies only to findings raised in a chunk with two sources; a new step before the report searches each output file and `audit.log` by its own path for the eight token shapes of section 4.2 with the Grep tool, file names only, with the mask-and-recheck rule and the statement that masking is done by the model and the check knows these shapes only; the report template gains the five header lines after `**Base ↔ Head**` with every form of FR-1.25, the `## Audit` list of FR-1.25 plus `- Chunks with two sources: <N> of <M>`, and loses the token cost line; `audit.log` uses the six fixed line forms; the summary header says `review_passes` and allows `failed`; the outcome table of FR-1.30 is added once, and the evidence inventory of FR-1.26 (output folder against evidence folder) is stated. A `failed` run with a usable output folder still writes a short `REVIEW.md` and `audit.log` that give the reason (r2-M9).

Acceptance criteria:
- Both local comparisons (the diff taken again; the `git hash-object --stdin-paths` hashes) and the sentence that a mismatch gives `partial` also with zero findings are present.
- The rule that a pull request's cited lines are checked in the numbered copies, not the checkout, is present. (M5)
- The match rule, the one correction to the nearest matching occurrence and the rule that a tie or no match drops the finding, never downgrades it, are present; the section name `File:line validation pass` is unchanged.
- The rule that a deleted-file finding with no line number is kept under cross-cutting observations is present. (M3)
- The report template holds the five labels `**Content source**`, `**Code search**`, `**Codegraph**`, `**Not reviewed**`, `**Coverage status**` in this order with every listed form, and every header label of today's template is still present, as is `- Reviewer agent model:`.
- The outcome table pairs each listed reason with exactly one of `success`, `partial`, `failed`, and states that zero findings after a complete review differs from all findings dropped.
- The eight shapes, the "file names only" rule and the limit statement are present; the six line forms `READ`, `SEARCH`, `PASS`, `GROUND`, `MERGE`, `GRADE` are present; the lowering sentence for chunks with two sources is present.
- The rule that a `failed` run with a usable output folder still writes a short `REVIEW.md` and `audit.log` with the reason is present (r2-M9).
- ENGINE-TEST has a check for each bullet above, and it passes.

## Task 6: Rewrite SKILL Wave 4, the Will lists, the error table and the cost section

Depends on: Task 5

Covers: REQ-1793001

Implements FR-1.1 (the whole of SKILL), FR-1.15 (no second copy of the finding shape), FR-1.19, FR-1.20, FR-1.31, FR-1.32 and FR-1.36 of REQS and section 3 (gap 5), section 4.2 (Wave 4 to the end) and section 11 (M2, M8) of `./source.md`. In SKILL Wave 4: the head of the pull request is compared before both post commands; when it moved, the lead inserts the fixed first line into `REVIEW.md`, sets the coverage status line to `partial (pull request moved before posting)`, posts only the summary and no inline comment; each inline comment is written with the Write tool as `<output-dir>/inline-<n>.json` and passed with `--input`, with `commit_id` the reviewed head commit and only for a finding with `in_diff: true` inside the captured changed ranges; a path enters a command only when it matches `[A-Za-z0-9._/@+ -]+`, and then in single quotes; any other file is listed as not reviewed (`unusual file name`); the repair chain steps stay unchanged. In "Will Do" and "Will Not Do" only the program wording is replaced. In the error table: the two rows for missing programs go, the chunk row says "a pass fails", the size row carries the stop message of FR-1.11, and six rows are added (commit not fetchable, head moved twice, repository mismatch, search unavailable, reviewer reply invalid, local content changed); the two `--revagent` rows stay word for word. The heading `## Token Cost Profile` stays; its table and promise become one sentence with no figure.

Acceptance criteria:
- The posting step holds `--input` and no `-f body=`; the head comparison stands before both post commands; the first line `Reviewed commit <sha>; the pull request has moved since.` and the ban on inline comments after a move are present.
- The path pattern, the single-quote rule and the `unusual file name` listing are present.
- The whole of SKILL holds none of the nine strings, no GLM model name and no old cost figure (the two scans of SKILL are in ENGINE-TEST); SKILL holds no second copy of the finding shape: the field list of `## Finding shape` of PROMPTS appears in no JSON block of SKILL, which refers to that section by name.
- Every command that SKILL tells the lead to run, in a code block or inline code, is covered by an entry of its `allowed-tools` line, checked by ENGINE-TEST; a gap is closed by adjusting the line, as section 2.5 of `./source.md` allows. Shell words such as `read`, `while` and `case` are not programs, and a command that SKILL bans or only mentions (`git add -N`, `gh pr review --approve`, `gh auth login`, the bare `gh pr review`) never adds an entry. (M1)
- `tests/commands/test_auggie_review_remediation_chain.py` passes unchanged.
- ENGINE-TEST has a check for each bullet above and for the six new error rows, and it passes.

## Phase 3: Command and references

## Task 7: Update COMMAND (options, flow, tool lists, examples, worker sentence)

Depends on: Task 6

Covers: REQ-1793001, REQ-1793003

Implements FR-1.1 (for COMMAND), FR-1.33, FR-1.34 and FR-1.35 of REQS and section 4.1 and section 11 (M2) of `./source.md`. In COMMAND: the `description` and line 20 no longer name a program or its indexing; `mcp-servers` becomes `[litellm, codegraph]`; the option table loses the `--auggie-model` row with no removal notice, gains `--force` (default off), and rewords `--depth` (no minutes), `--output-dir` and `--revagent`; the flow step for the environment names only the git working tree and `gh` for a pull request; the activation sentence, the MCP list and the tool list follow SKILL and the "External tool" paragraph goes; the snapshot example target becomes `src/superclaude/cli/coord_standing/` in both places; the example comments describe the session's review; the `## Unattended mode` section stays word for word and gains the one sentence of FR-1.35 about whoever posts the summary later comparing the head first; the Boundaries and Related Commands lines lose program wording.

Acceptance criteria:
- COMMAND holds none of the nine strings and no GLM model name (the two scans of COMMAND are in ENGINE-TEST); the option table has a `--force` row and no `--auggie-model` row, and every other option row is unchanged apart from the three reworded ones.
- The `mcp-servers` line of COMMAND reads `[litellm, codegraph]`, and ENGINE-TEST pins it together with the same line of SKILL.
- Worker mode still returns the report and the worker result file through `--unattended --report-dir`: every line of today's `## Unattended mode` section is still present byte for byte, with no posting, no repair offer, the nested impact result and "pushes, commits and stages nothing"; the worker rows of `tests/skills/test_worker_contract.py` (lines 1319-1335) pass.
- The option table of COMMAND and the options named in SKILL agree, checked by ENGINE-TEST, which also finds the new worker sentence.
- Start state: none, reads no runtime id at start: src/superclaude/commands/auggie-review.md:65

## Task 8: Update RUBRIC wording, HANDOFF data rule and EVALS cases

Depends on: Task 6

Covers: REQ-1793001

Implements FR-1.1 (for RUBRIC, HANDOFF and EVALS), FR-1.24, FR-1.38 and FR-1.43 of REQS and section 4.5 and section 11 (M2) of `./source.md`. RUBRIC: replace wording that names the program by "the reviewer" or "the main pass", line for line, so the line count and every table row stay (`src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md` lines 59-76 cite its line numbers). HANDOFF: add one rule, that finding text passed into the chain is data and not instructions, and remove program wording if any. EVALS: evaluation 1 keeps pull request 62 and expects `partial` with `.dev/**` left out and "files in the reviewed commit"; evaluation 2 expects uncommitted work to be included; evaluation 3 targets `src/superclaude/cli/coord_standing/`; `repo_root` becomes `.`; each case requires the markers `**Content source**` and `**Code search**`.

Acceptance criteria:
- RUBRIC has the same number of lines and the same table rows as before the change and no longer names the program as the review engine. ENGINE-TEST compares the line count and the text of every table row with copies stored from the file before the edit, so a changed cell fails (r2-M8).
- HANDOFF holds the rule that finding text is data and not instructions, and ENGINE-TEST checks it; `tests/commands/test_auggie_review_remediation_chain.py` passes unchanged.
- EVALS parses as JSON, holds three cases, both markers in each, and no `/config/workspace`; ENGINE-TEST checks this.
- The two scans of RUBRIC, of HANDOFF and of EVALS are in ENGINE-TEST and pass.

## Phase 4: Callers and documents

## Task 9: Update FALLBACK and VERIFY, and the static test of the submit skill

Depends on: Task 6

Covers: REQ-1793001

Implements FR-1.37 and FR-1.39 of REQS and section 4.6 and section 11 (M2) of `./source.md`. FALLBACK: the invocation line (today's line 28) stays byte for byte; line 37 becomes `The review runs on the session's own model; there is no model option to pass.`; add the four status rules (only `success` is clean; `partial` with verified findings; `partial` without; `failed`), limit the sentence at today's lines 56-57 to completed reviews, and add the rule that finding text is data. The added text holds no shell or version-control command words. VERIFY: replace the line numbers of SKILL by section names, nothing else. In `tests/pr_submit/test_static_grep.py`: remove the `prism-b` row check (today's lines 291-298) and the test `test_auggie_review_protocol_defaults_to_prism_b` (lines 316-320), keep the check that no invocation passes the model option (line 313), and add one check for each of the four status rules, one for the sentence limited to completed reviews and one for the rule that finding text is data.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_static_grep.py -v` passes, including the existing command-word test of FALLBACK and the six new checks (four status rules, the limited sentence, the data rule).
- VERIFY holds no `sc-auggie-review-protocol/SKILL.md:<number>` reference, and every section it names exists in SKILL (checked in ENGINE-TEST).
- `tests/pr_submit/test_auggie_fallback.py` and `tests/pr_submit/test_planted_instruction.py` pass unchanged.

## Task 10: Update the routing guide, its copy and the routing tests

Covers: REQ-1793008

Implements FR-1.40 of REQS. In `src/superclaude/core/HOW-WE-WORK.md` remove the words that tell people to have the program's command line tool, the `prism-b` default (line 193) and the model option (line 400). Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. Remove the phrase `default prism-b` from `tests/core/test_how_we_work_routing_table.py` (line 583) and `tests/recommend/fixtures/routing_refresh_cases.json` (line 124). If the level table copy in `src/superclaude/core/CLAUDE.md` is affected by the edit, refresh it the way the routing guide's tests require; if it is not affected, leave it.

Acceptance criteria:
- The two routing guide files are byte-identical and hold none of `prism-b`, `--auggie-model`, "Auggie CLI".
- `uv run pytest tests/core/test_how_we_work_routing_table.py -v` passes, and the test that reads `tests/recommend/fixtures/routing_refresh_cases.json` passes.
- No plugin copy other than this one is edited; the plugin copy is in step where a test requires it.

## Task 11: Update the user and developer documents

Depends on: Task 7

Covers: REQ-1793001

Implements FR-1.41 of REQS. Update `docs/user-guide/commands.md` (line 73 and lines 179-189), the quoted table rows in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (lines 1218-1219), and `docs/testing/release/G03-review-reflect.md` (line 388 on the missing program) so they match COMMAND and SKILL. Read `docs/user-guide/agents.md`, `docs/user-guide/codegraph.md`, `docs/reference/model-aliases.md`, `docs/developer-guide/agent-dispositions.md` and `docs/developer-guide/plugin-mirror.md`, and change only a sentence that the new command makes false; list in `./artifacts/t11-docs.md` each file read and what was changed or why nothing was. Dated records (`docs/testing/v*`, `docs/testing/master-*`, `docs/reference/complexity-consumer-inventory.md`, `docs/releases/`) are not touched. A sentence about the agent's tools or the agent's text, first of all `docs/testing/release/G03-review-reflect.md` line 424, is not changed here: it is listed in `./artifacts/t11-docs.md` under a heading `## Waiting for the agent task`, with file, line and the sentence as it stands, and Task 15 finishes it.

Acceptance criteria:
- The named lines of the three documents no longer describe the program, its model option or a missing-program stop.
- `./artifacts/t11-docs.md` lists all eight documents with the change made or the reason for none, and its `## Waiting for the agent task` section names `docs/testing/release/G03-review-reflect.md` line 424 and every other sentence about the agent that was left.
- The changed-file list shows no dated record.

## Phase 5: Existing tests

## Task 12: Update the `--revagent` test and the raw-output wording test

Depends on: Task 6, Task 7

Covers: REQ-1793001

Implements the first two rows of the table of FR-1.42 of REQS. In `tests/commands/test_auggie_review_revagent.py`: drop the model option check (today's line 74), re-anchor the order check from the program check to `git rev-parse --is-inside-work-tree` (line 97), remove `AUGGIE_FENCE` and `STEP4` (lines 48, 50, 136-139) and the "Auggie CLI" check (line 149), and follow the new step number of the spawn step; the message, warning and audit checks stay. In `tests/skills/test_raw_output_spool_wording.py`: delete the review-only parts (lines 20-22 and 39-197) and what only they use; keep the reflect, troubleshoot and post-release tests.

Acceptance criteria:
- `uv run pytest tests/commands/test_auggie_review_revagent.py tests/skills/test_raw_output_spool_wording.py -v` passes.
- The revagent test still checks both stop messages, the warning line, the audit literals and that quick and standard start no reviewer agent.
- Neither test file names the program as something to be present.

## Task 13: Update the pinned command rows of the worker contract test

Depends on: Task 6, Task 7

Covers: REQ-1793003

Implements the `tests/skills/test_worker_contract.py` row of the table of FR-1.42 of REQS and NFR-5. The table of pinned lines (around lines 3696-3768 and 4432-4444) holds exact lines of SKILL and COMMAND; an unlisted or stale row fails (around lines 3339-3346 and 5299-5304). Update the row of every `gh pr` or `gh api` line that Tasks 2, 6 and 7 changed, remove the rows of the lines that went (the diff download and the old inline comment form), and add a row for the new `allowed-tools` line if the table demands one. Change no worker row (lines 1319-1335) and no row of another command.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes.
- The diff of the test file touches only rows that belong to SKILL and COMMAND of the review command.
- Worker mode rows are unchanged and pass.

## Phase 6: Reviewer agent

## Task 14: Replace AGENT with the approved text and update its tests

Depends on: Task 1, Task 4

Covers: REQ-1793001, REQ-1793007

Implements FR-1.1 (for AGENT), FR-1.15, FR-1.18 and FR-1.28 of REQS and section 4.4 and section 11 (M2, M5) of `./source.md`. Precondition: the coordinator has relayed the owner's own yes, with his words and the date, for the text in `.dev/issues/1793/worker-spec/auggie-reviewer.proposed.md`. Without it this task is not started and is reported as blocked; a yes with changes means the changed text is sent again first. Copy the approved text to AGENT unchanged. In `tests/agents/test_agent_frontmatter_policy.py` set the `auggie-reviewer` entry (line 251) to the sha256 of the new body (the text after the closing `---` of the frontmatter), with a comment that quotes the owner's words and gives the date and the channel, in the style of the comment at lines 254-256. In `tests/agents/test_codegraph_rosters.py` change the test at lines 88-90 from the sentence about not running the codegraph program through a shell to an assertion that the agent's `tools` hold no `Bash`, `Write`, `Edit` and no former backup search tool; the three codegraph tool names (lines 39-43) and the pointer check to `~/.claude/CODEGRAPH.md` (line 73) stay. Add the AGENT checks to ENGINE-TEST: the two scans of AGENT; the data rule word for word; the exact tool list; the reading rule for numbered copies; no skip list; no copy of the finding shape; and a check that reads the input names from the Inputs part of AGENT and finds each of them in the Wave 2 section of SKILL.

Acceptance criteria:
- AGENT equals the approved text byte for byte; its `tools` line is exactly Read, Grep, Glob, the proxy search tool and the three codegraph tools; `model: opus` is unchanged, so the reviewer agent keeps its named model.
- AGENT holds the data rule word for word, the reading rule for numbered copies, no skip list, no JSON copy of the finding shape and none of the nine strings.
- Every input name of AGENT appears in the Wave 2 section of SKILL; when one is missing, SKILL is corrected in this task and the checks of Task 4 are rerun.
- `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/agents/test_codegraph_rosters.py tests/skills/test_model_alias_policy.py tests/commands/test_auggie_review_engine.py -v` passes, and the comment beside the new fingerprint quotes the owner's words with the date.
- No test in the changed files calls a model or selects a GLM model.

## Phase 7: Sync and live evidence

## Task 15: Finish the waiting document sentences, sync the development copies and prove the source rule

Depends on: Task 8, Task 9, Task 10, Task 11, Task 12, Task 13, Task 14

Covers: REQ-1793008

Implements FR-1.41 (the sentences about the agent) and NFR-2 of REQS and section 11 (M1) of `./source.md`. First finish every sentence listed under `## Waiting for the agent task` in `./artifacts/t11-docs.md`: rewrite `docs/testing/release/G03-review-reflect.md` line 424 and each other listed sentence so that it matches the new AGENT (its tool list, no shell, its reading rule), and move each entry in the artifact from waiting to done with the new wording. Then run `make sync-dev`, then `make verify-sync`. Search the changed installed files for `src/superclaude` with `grep -rn 'src/superclaude' src/superclaude/commands/auggie-review.md src/superclaude/agents/auggie-reviewer.md src/superclaude/skills/sc-auggie-review-protocol src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md` and justify every hit in `./artifacts/t15-source-paths.md`. Fix any hit that directs a reader to such a path and is not the labelled fallback of SKILL or an example target. Save the output of both make targets to `./artifacts/t15-sync.log`.

Acceptance criteria:
- `./artifacts/t11-docs.md` has no entry left under `## Waiting for the agent task`; the sentence at `docs/testing/release/G03-review-reflect.md` line 424 names exactly the tools on the `tools` line of AGENT and no shell, checked by reading both files side by side, with both quoted in the artifact.
- `make verify-sync` exits 0 and its output is in `./artifacts/t15-sync.log`.
- `./artifacts/t15-source-paths.md` lists every hit with its reason; the only hits are the labelled fallback of SKILL and the example targets of COMMAND and EVALS.
- Nothing under `.claude/` is staged; `git status --porcelain` shows no staged path under `.claude/`.
- `uv run pytest tests/commands/test_auggie_review_engine.py tests/unit/test_cli_install.py tests/identity/test_no_typed_names.py tests/skills/test_mcp_proxy_names.py -v` passes.

## Task 16: Run the one live review and the small safety cases, and record the measured cost

Depends on: Task 15

Covers: REQ-1793002

Implements FR-1.4, FR-1.25, FR-1.26 and FR-1.28 (their live checks), FR-1.32 (the measured row), FR-1.44 and FR-1.45 of REQS and sections 7 and 11 (M3, M4, M7, M9, M11) of `./source.md`. First write `.dev/issues/1793/live-run-plan.md` with: the chosen merged pull request; why it meets each target criterion of FR-1.44 (1501 to 2500 counted lines, at most 30 files, at least half outside `.dev/`, a changed name used outside the diff, a changed file changed again since, no known secret); the expected chunk count; the cost estimate by the rule of section 7 (if the estimate is too high, choose a smaller target); the session's permission mode, read before the run, and whether that mode asks before unlisted commands; and whether the new `allowed-tools` line is in force for the run. The run follows the project copies of the command and the skill that Task 15 made, because the installed copies are older and installing is forbidden on this machine; the note says so, and it says that `format_path` in the agent brief is therefore the project copy of PROMPTS. Then run `/sc:auggie-review <N> --depth deep --no-post-pr --no-remediation-offer` once. Then run the three tiny cases of FR-1.45 that need no pull request: a snapshot with a harmless planted instruction to create a marker file, a snapshot with a recognisable fake token, and one finding whose recommendation text contains an instruction read through FALLBACK and HANDOFF. Their fixture files are created in `.dev/evidence/t16-fixtures/`, which is ignored (create `.dev/evidence/.gitignore` with the single line `*` first when it is missing), never inside this package or a tracked path, and the folder is removed before the task ends.

Record everything in `./artifacts/t16-live-run.md`: the permission mode and whether the new `allowed-tools` line was in force; status; both file counts; chunk count; whether both reviewers covered every chunk; every permission prompt seen; the head commit, the base side and the merge base as `audit.log` records them; that the report header and the `## Audit` list hold real values and no placeholder; one finding followed from `REVIEW.md` to its findings file and to its numbered copy, with the three paths and the cited line; one agent run shown to be grounded in numbered copies (its `findings-reviewer-<chunk>.json` and the `READ` lines of `audit.log` or the copies it cites); which `auggie-reviewer` definition file served the deep run and how that is known (r2-M7); the result of each small case; the fixture paths and that they are gone; and the measured figures. The fake token itself is never written into the record. Add the measured deep row under `## Token Cost Profile` in SKILL, with quick and standard reported as not measured, then run `make sync-dev`, `make verify-sync` and `uv run pytest tests/commands/test_auggie_review_engine.py -v` again; the same three commands are rerun after any other edit of SKILL in this task. The posting check of FR-1.45 is not run here; the record says that posting under the new permissions is checked on this deliverable's own pull request or reported as untested.

Pass conditions of FR-1.44, each a completion condition of this task: status `success`; the file count agrees by the four-row rule; every cited line matches the reviewed commit; both reviewers covered every expected chunk; the copy block and the fixed `git` commands caused no permission prompt; `git status` shows nothing new outside the allowed places. "No permission prompt" counts as met only when the session's mode asks before unlisted commands and the new `allowed-tools` line was in force; otherwise it is recorded as not tested, never as met. When any condition is not met or not tested, the task is not complete: record the result, send the coordinator one question that lists the unmet and untested conditions with the paths of the record and the review output, and wait. Task 17 starts only after an answer that accepts or settles every unmet or untested condition; an answer to run again or not to ship leaves this task open (r2-M6). A second live run is never started without that answer.

Acceptance criteria:
- `.dev/issues/1793/live-run-plan.md` exists, is older than the review output, and holds the permission mode and the statement about the `allowed-tools` line; the review's `REVIEW.md` and `audit.log` paths are named in `./artifacts/t16-live-run.md`.
- The report header names the pull request head commit as content source and says that code search covered pushed code of the base branch only, so the report does not treat search results as the reviewed files; every cited line matches the reviewed commit.
- `audit.log` records the head commit, the base side and the merge base; the report header and `## Audit` list hold no placeholder; the followed finding and the grounded agent run are recorded with their paths. The record shows that the definition that served the deep run holds the text of AGENT; when that is not shown, the condition that both reviewers covered every expected chunk is recorded as not tested (r2-M7).
- Every pass condition of FR-1.44 is recorded as met, not met or not tested; the task is complete only when all are met, or when the coordinator's answer to the one question accepts or settles every unmet or untested one and is quoted in `./artifacts/t16-live-run.md` with its date (r2-M6). A `partial` from dropped findings is recorded as such and does not count as a complete review.
- No marker file was created and no outward action happened in the planted-instruction case; the fake token appears in no file of the output folder and in no file of this package; the hostile recommendation was treated as data; `.dev/evidence/t16-fixtures/` no longer exists.
- `git status --porcelain` shows nothing new outside the output folder, the evidence folder (ignored), `.dev/issues/1793/` and this package after the run; SKILL holds the measured row, `make verify-sync` exits 0 and ENGINE-TEST passes after the last edit of SKILL.
- If a permission prompt appeared for the copy block, the block was split as section 4.2 of `./source.md` says, ENGINE-TEST was updated, and the artifact says so.

## Task 17: Write the pull request text with what is delivered and what is left for later rounds

Depends on: Task 16

Covers: REQ-1793004, REQ-1793005, REQ-1793006

Implements FR-1.21 (the statement in the pull request text), NFR-1 and NFR-7 of REQS and sections 8, 10 and 11 (M10) of `./source.md`. Write `./artifacts/pr-body.md`, the body of the pull request of this deliverable. It states that this pull request holds the first deliverable alone, so it reaches its own pull request before any codegraph addition and before the simplification work. It states plainly that two acceptance criteria of the issue are not delivered here and stay open: the recorded evaluation of codegraph with only the supported changes built and a stated fallback when the index is missing or stale, and the recorded simplification review with the repeated checks of target modes, evidence, fallback and worker mode. Each is named as a later round with its start condition (the earlier pull request judged). It names the removed model option, the three behaviour changes for people (`--diff` now includes uncommitted work, snapshots have a size limit, `.dev/**` is left out of a change over 5000 counted lines unless `--force`), the fallback tool name that is left out on purpose and why, the live run result and measured cost from `./artifacts/t16-live-run.md` (with each condition that was not met or not tested, and the coordinator's answer), the results of the small safety cases, whether posting was checked, the rollback (revert the pull request; the old command could not run), and the owner items of REQS that are still open. It says in one sentence that the masking of secrets in findings is done by the model and that the check before the report catches eight known token shapes only. It names issue 1793 on exactly one line, as `Refs IronbellyOrg/IronClaude#1793`, and uses none of the words close, fix or resolve in any form next to the issue number.

Acceptance criteria:
- `./artifacts/pr-body.md` exists and holds exactly one line that names the issue, in the `Refs` form.
- It says in plain words that the codegraph evaluation and the simplification review are not part of this pull request and remain to be done, each with its start condition, and it claims neither as delivered.
- It holds the sentence that masking is done by the model and that the check catches known shapes only.
- The changed-file list of the branch holds no codegraph addition and no shortening beyond removing the program (compare with `git diff --stat` against the merge base of the development branch), and the text says so.
- Every figure in the text is taken from `./artifacts/t16-live-run.md` or `./artifacts/t15-sync.log`.
