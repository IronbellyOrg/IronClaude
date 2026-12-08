---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261201-001129
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Make /sc:issue --create check existing issues before posting (issue 963)

Source: ./source.md
Goal: `/sc:issue --create` searches the repo's issues several ways, reads each candidate's body, sorts every candidate into Duplicate, Overlap, Related, Blocked by or Blocks, and acts on that kind before anything is posted, at quick, standard and deep depth, with the pair of issues 702 and 723 caught by a test fixture and every existing create test still passing.

## Constraints

- Scope: only `--create` changes. `--claim`, the claim scripts (`clickup_claim.py`, `orca_worktree.py`), issue assignment and the issue-body templates (`issue-feature-*.md`, `issue-bug-*.md`) stay as they are, except that the body workers receive the classified findings. Source design question 7 (claim reuse) is settled as: out of scope, because the claim path shares no code with create classification.
- Every worker stays read-only on GitHub. Only the orchestrator writes: `gh issue create`, `gh issue comment`, the Complexity field POST and the new dependency POST. Every `gh` line in the skill and agent files carries `--repo <R>`; every `gh api` path spells `repos/<R>/...`.
- No new file under `refs/`: `tests/skills/test_issue_protocol.py::test_all_five_refs_exist` pins exactly five refs. New templates and the one new script must each be named in the Files table of `SKILL.md` (`test_every_named_path_exists_and_every_file_is_named`).
- No em dashes or en dashes and no secret-like text in anything create writes or posts, and none in any file this plan changes.
- Skill and agent files never contain a source-tree path of the package (`test_no_source_tree_path_in_skill_files`); name installed paths only.
- Edit only the package sources under `src/superclaude/`, `tests/` and `docs/designs/`. Never hand-edit the generated `.claude/` copies; `make sync-dev` regenerates them and they are not committed.
- Design decisions settled by this plan (the source's seven open questions). Search: the lookup worker runs several searches, not one: the description's keywords, its distinctive nouns, the paths and components it names, and the labels it will carry, then unions and deduplicates the hits. Screening: a small stdlib script scores each hit against the description by shared distinctive terms in title and body, so a pair like 702 and 723 (different titles, same job) is shortlisted. Judge: after the lookup, the depth's worker reads the shortlisted bodies and writes one ruling per candidate with a quoted evidence line from each side (quick uses the T3 worker, standard T2, deep T1 with the existing T1 to T2 fallback). Asking: one combined question per run, only for a contradiction (rule of issue 834, unchanged), a Duplicate, or an Overlap; Related, Blocked by, Blocks and ordinary additions never ask. Duplicate is never posted: the question offers a comment on the existing issue or stop; with no person to ask, the run stops and posts nothing. Overlap carries the worker's recommendation (post with the overlap stated, or comment instead) and the person can overrule; with no person to ask, the recommendation is followed. Comment: posted by the orchestrator with `gh issue comment <M> --repo <R> --body-file`, from a new template that ends with the marker `<!-- sc:issue:create-related -->`, edited rather than repeated on a re-run. Dependencies: GitHub's issue dependency REST endpoint `POST repos/<R>/issues/<N>/dependencies/blocked_by` with body `{"issue_id": <numeric id of the blocking issue>}` (documented at docs.github.com/en/rest/issues/issue-dependencies; needs write access to Issues on the repo, answers 201, and 403, 404, 410 or 422 on refusal; read back with the GET of the same path, which `refs/claim.md` already uses). Blocked by writes on the new issue; Blocks writes on the existing issue with the new issue's id. A refused or unsupported write never stops the run once the issue exists: the relationship stays named in the body and a `not set: dependency ...` line reports it. Depth budgets: searches run (quick 3, standard 5, deep 8), candidate bodies read (quick 5, standard 10, deep 15); the check runs at every depth and quick never skips it.

## Phase 1: Candidate screening helper and the 702 and 723 fixture

## Task 1: Add the candidate screening script

Create `src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py`, a stdlib-only script run as `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <description file> --candidates <candidates json> [--limit N]`. The candidates file is a JSON list of objects with `number`, `title`, `state`, `url`, `id` and `body`. The script lowercases text, keeps alphanumeric words of four or more characters minus a short fixed stop list, and for each candidate prints one JSON object with `number`, `score`, `shared_terms` (sorted) and `shortlisted` (true when at least three distinct terms are shared between the description and the candidate's title plus body, or the score reaches a documented threshold), ordered by score descending and cut to `--limit`. It decides only which candidates get read and judged; it never assigns a kind. A one-line comment states the shortcut: term overlap, not semantic similarity, upgrade when a real miss shows up. Exit 2 with a one-line message on a missing or unreadable file or invalid JSON.

Acceptance criteria:
- Running the script on a description and a candidates file prints valid JSON with the five fields above for every candidate, ordered by score.
- A candidate with no shared distinctive term has `shortlisted: false`.
- Missing file or invalid JSON exits 2 without a traceback.
- The file contains no em dash, no en dash and no `src/superclaude/` text, so `test_no_source_tree_path_in_skill_files` and `test_no_brace_placeholder` still pass for it.

## Task 2: Add the 702 and 723 fixture and the script tests

Depends on: Task 1

Create the sanitized fixture directory `tests/skills/fixtures/issue_create/` with `issue-702.json` and `issue-723.json` (fields `number`, `title`, `state`, `url`, `id`, `body`; bodies shortened to the branch-protection facts: no direct push, no force push, no deletion, pull request required, GitHub ruleset; invented numeric ids; no secrets and no real person names), `issue-unrelated.json` (a sanitized issue about closeout and worktree cleanup, number 771) and `new-from-723.md` (the description of issue 723 as a new `--create` description). Add `tests/skills/test_issue_candidate_overlap.py` that loads the fixtures by path from `ROOT`, runs the script's function or CLI, and asserts: 702 is shortlisted against the 723 description with at least three shared terms; the titles of 702 and 723 alone share fewer than three distinctive terms (so a title-only check misses the pair); the unrelated issue is not shortlisted; the `--limit` cut keeps the highest scores; a missing file exits 2.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_candidate_overlap.py -v` passes.
- The test fails if `shortlisted` is computed from titles only (a mutated copy of the scoring in the test must flip the 702 assertion).
- The fixture files contain no em dash, en dash or secret-like text.

## Phase 2: Templates and the create reference

## Task 3: Extend the scout report create section

Edit `src/superclaude/skills/sc-issue-protocol/templates/scout-report.md`: in the create section replace `### Possible duplicates` with `### Related issue candidates`, with columns `Issue | Title | State | URL | Id | Found by | Shared terms | Body read`, one row per shortlisted candidate (`Id` is the numeric id the dependency write needs; `Found by` names the search that returned it; `Body read` is yes or no), and a `- Searches run: <count>` and `- Candidates found: <count>, shortlisted: <count>` line above the table. Keep the claim section and every other create heading unchanged.

Acceptance criteria:
- The create section has the headings `### Repo labels`, `### Repo issue types`, `### Complexity field` and `### Related issue candidates`, and no `### Possible duplicates`.
- `test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field` still passes, and no other test or file still names the removed heading (checked with Grep over `src/`, `tests/` and `docs/designs/`).

## Task 4: Add the related-issues record and the related-comment templates

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md` (the file `<D>/related-issues.md`): a `## Rulings` table with columns `Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue` where Kind is exactly one of Duplicate, Overlap, Related, Blocked by, Blocks or None and each evidence cell is a short quote; a `## Recommendation` section (one line for an Overlap: `post with the overlap stated` or `comment on #<M> instead`, with the reason; `None` otherwise); and a `## Dependencies` section listing each Blocked by and Blocks pair with the direction written out. Create `src/superclaude/skills/sc-issue-protocol/templates/related-comment.md` (the file `<D>/related-comment.md`, posted on an existing issue): a short plain-English comment that says which new work was described, what overlaps or duplicates, carries the new details, a `Source: /sc:issue --create draft <slug>` line, and ends with `<!-- sc:issue:create-related -->`.

Acceptance criteria:
- `related-issues.md` lists the five kinds and the `None` marker exactly once each in a comment line, and `related-comment.md` ends with the marker line.
- Both files contain no em dash or en dash and no `gh` line without `--repo`.

## Task 5: Rewrite create Wave 1 and add Wave 1b in the create reference

Depends on: Task 1, Task 3, Task 4

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`. In Wave 1 replace the single `--limit 10` search and the D11 sentence ("Possible duplicates do not stop the run ...") with the multi-search lookup: the worker runs the depth's number of searches (quick 3, standard 5, deep 8) built from the description's keywords, distinctive nouns, named paths and components and the labels it will carry, always with `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`; reads the numeric `id` and the body of each hit with a read-only `gh api repos/<R>/issues/<M>` GET; writes `<D>/candidates.json`; runs `scripts/candidate_overlap.py`; and records the shortlist in the `### Related issue candidates` section of `scout.md`. A failed search is recorded as `lookup failed: <reason>` and never stops the run, but a lookup that found nothing is stated as `no candidates` and the check still counts as run. Add `## Wave 1b: judge the related issues` after Wave 1: the depth's worker (quick `issue-worker-t3`, standard `issue-worker-t2`, deep `issue-worker-t1` with the T1 to T2 fallback already described in Wave 2) reads the bodies of at most the depth's budget of shortlisted candidates (quick 5, standard 10, deep 15) and writes `<D>/related-issues.md` from its template under these rules, which this task writes out in full: Duplicate (the existing issue already asks for the same outcome), Overlap (part of the new issue is already covered), Related (same area, no shared work), Blocked by (the new issue cannot be done until the existing one is done), Blocks (an existing issue would depend on the new one), None (not related). Every ruling above None carries a quoted evidence line from both texts; a ruling without both quotes is recorded as Related. Title similarity alone is never evidence.

Acceptance criteria:
- `refs/create.md` no longer contains the text "Possible duplicates do not stop the run" or "default D11" as a current rule, and Wave 1 names `candidate_overlap.py`, the three depth budgets for searches and for bodies read, and the `### Related issue candidates` heading.
- `## Wave 1b` exists, names the three judging workers by depth, and states the five kind rules and the evidence rule; "quick" does not skip it.
- Every `gh` line added carries `--repo <R>` and every `gh api` path starts with `repos/<R>/`; `test_every_gh_issue_pr_label_mention_carries_repo` passes for `create.md`.
- The ref's text for the T3 lookup still allows only the one `orgs/<owner of R>/issue-fields` GET among `orgs/` paths.

## Task 6: Update Wave 4 and the question rule in the create reference

Depends on: Task 5

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` Wave 4 and `### Contradiction prompt rule (default D14)`. Wave 4: the body worker receives `<D>/related-issues.md` and writes the body's related-issues section from it (Related issues linked by `#<M>` with the reason; an Overlap stated as "Overlaps #<M>: <what is already covered>" when the issue will be posted; each Blocked by and Blocks pair named in words). Question rule: keep the contradiction trigger and its four categories unchanged, and add exactly two more triggers to the same single question: a Duplicate ruling and an Overlap ruling. State that the run still asks at most one question, naming every item. For a Duplicate the choices are "comment on #<M> instead" (the orchestrator posts `related-comment.md` there and creates no issue) and "stop" (nothing is posted); there is no "post anyway". For an Overlap the question first states the recommendation and the reason, with the choices "follow the recommendation", "post with the overlap stated" and "comment on #<M> instead". With no person to ask (no AskUserQuestion available), a Duplicate stops with nothing posted and an Overlap follows its recommendation. Related, Blocked by, Blocks and every New material item ask nothing, and the rule that added material is kept without approval stays word for word. Apply the answer before Wave 5.

Acceptance criteria:
- The rule section still starts with the heading `### Contradiction prompt rule`, so `prompt_rule_section` in `tests/skills/test_issue_protocol.py` still finds it, and still contains the phrases the 834 scenario tests check (`test_rule_text_states_the_outcome_questions_for_implements`, `test_rule_outcome_check_passes_on_the_shipped_rule`).
- The rule names the three triggers, the one-question limit, the Duplicate choices without "post anyway", the Overlap choices, and the no-person behaviour.
- Wave 4 names `related-issues.md` as an input to the body worker.

## Task 7: Update Wave 5 and the output lines in the create reference

Depends on: Task 6

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` Wave 5, and its GitHub write sentence near the top (the list of orchestrator writes). Add, in order: step 0 for the no-issue paths (a Duplicate stop, or the chosen "comment on #<M> instead"): fill `<D>/related-comment.md`, post it with `gh issue comment <M> --repo <R> --body-file <D>/related-comment.md` (editing the earlier comment that carries the `<!-- sc:issue:create-related -->` marker and the same `Source:` line instead of posting a second), create no issue, keep `<D>` as the draft directory, print the comment URL and finish with the STOP code `E-DUPLICATE` or `E-OVERLAP-COMMENT`. A comment that fails to post is STOP `E-POST-FAILED`. After the Complexity step of the existing flow, add the dependency step: for each Blocked by pair write `<D>/dependency-<M>.json` as `{"issue_id": <id of #M from scout.md>}` and run `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <that file>`; for each Blocks pair read the new issue's id with `gh api repos/<R>/issues/<N>` and POST `{"issue_id": <new id>}` to `repos/<R>/issues/<M>/dependencies/blocked_by`; read each back with the GET of the same path and remember `not set: dependency blocked-by #<M>: <write failed (<first line of the gh error>) | not applied after create | not supported>` (and `blocks` for the reverse) on any refusal. A refused write never stops the run and the pair stays named in the body. Extend the final output with `related: #<M> (<kind>)` lines, `dependency recorded: #<N> blocked by #<M>` lines and the new `not set: dependency` lines, and add the format of those lines to `refs/labels.md` under `## Output lines`.

Acceptance criteria:
- Wave 5 documents the comment post with marker handling, the two dependency POSTs with their directions, the read-back and the three failure reasons; the orchestrator-only write sentence near the top of `create.md` lists the new `gh issue comment <M>` and dependency POST.
- `refs/labels.md` `## Output lines` lists the three new line formats, and `test_create_md_uses_the_output_line_prefixes_and_the_type_and_field_reasons` still passes.
- Every added `gh` command carries `--repo <R>` and every `gh api` path begins `repos/<R>/`.

## Phase 3: Skill, command, workers and design record

## Task 8: Align SKILL.md with the new create flow

Depends on: Task 7

Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md`: add the two new templates (`templates/related-issues.md`, `templates/related-comment.md`) and `scripts/candidate_overlap.py` to the Files table; change the create-mode steps (Wave 1 lookup now multi-search, new Wave 1b judge, Wave 5 comment, dependency writes and new outputs); extend the orchestrator write list in `## Repository and GitHub call rules` with the existing-issue comment and `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>`; change the "only user prompt" bullet so it names the one combined question for a contradiction, a Duplicate or an Overlap; add the create return-contract fields `duplicate_of`, `overlap_with`, `related_comment_url` and `dependencies_recorded` (all `null` or empty when they do not apply); add `E-DUPLICATE` and `E-OVERLAP-COMMENT` and the dependency `not set` reason to `## Error handling`; keep `Write any issue field other than Complexity.` in Will Not.

Acceptance criteria:
- `SKILL.md` stays under 500 lines (`test_skill_frontmatter_and_size`) and `test_every_named_path_exists_and_every_file_is_named` passes with the two templates and the script.
- The strings checked by `test_skill_md_states_the_create_rules_of_the_issue_type_and_field` and `test_command_and_skill_agree_on_the_new_create_boundaries` are still present.
- The "only user prompt" sentence agrees with Task 6's rule word for word on the three triggers.

## Task 9: Update the command source for the new create behaviour

Depends on: Task 8

Edit `src/superclaude/commands/issue.md` (the command source; its generated project copy is made by `make sync-dev`): change the sentence "it stops for exactly one question only when the draft contradicts your own description, instruction or flag, and never for added material" to name the three triggers (a contradiction, a Duplicate, an Overlap) while keeping "never for added material"; describe in the `--create` bullet that create checks existing issues first; add `related-issues.md` and `related-comment.md` to the create row of the Outputs table; add to Boundaries Will: records Blocked by and Blocks relationships through GitHub's dependency endpoint, and comments on an existing issue the person chooses; keep every existing Will Not line.

Acceptance criteria:
- `tests/commands/test_issue_command.py::test_command_and_skill_agree_on_the_create_question` still passes as it is (the sentence keeps its "The one exception is `--create`:" opening), and the create Outputs row still lists `create-review.md`.
- The command text and `SKILL.md` name the same three triggers.
- No em dash or en dash is added to the file.

## Task 10: Update the T3 lookup worker

Depends on: Task 7

Edit `src/superclaude/agents/issue-worker-t3.md`: replace the single-search sentence and "Duplicates never stop the run." in job 2 (create lookup) with the multi-search, body-read and `candidate_overlap.py` steps of Wave 1 (using only read-only `gh issue list --repo <R>` and `gh api repos/<R>/issues/<M>` GET calls; running the local script with Bash is allowed and writes nothing); add job 4 "Related-issue judgement at quick depth (create Wave 1b)" that reads at most five shortlisted candidate bodies and writes `<D>/related-issues.md` from its template under the ruling and evidence rules of `refs/create.md`; extend job 3 (quick body) so the body takes the related-issues section from `<D>/related-issues.md`; update the description line and the "files you write" list with `candidates.json` and `related-issues.md`.

Acceptance criteria:
- The worker file has no remaining "Duplicates never stop the run" text and no write-capable `gh` call; `tests/skills/test_issue_worker_agents.py::test_body_states_github_git_and_write_rules` and `test_every_gh_issue_pr_label_mention_carries_repo` pass.
- Its job list names the same three outputs as Wave 1 and Wave 1b of `refs/create.md`.

## Task 11: Update the T2 worker

Depends on: Task 7

Edit `src/superclaude/agents/issue-worker-t2.md`: add job 5 "Related-issue judgement at standard depth (create Wave 1b)" (at most ten candidate bodies, writes `<D>/related-issues.md` under the rules of `refs/create.md`); extend job 4 (standard body) and jobs 2 and 3 (flag choice and validation) so they read `<D>/related-issues.md` together with `scout.md`, and the body's related-issues section is built from it; add `related-issues.md` to the list of files written. The read-only rules stay as they are.

Acceptance criteria:
- Job list covers the judgement job and the body job reads `related-issues.md`; the rules section is unchanged.
- The worker-agent tests that check write boundaries and `--repo` still pass.

## Task 12: Update the T1 worker

Depends on: Task 7

Edit `src/superclaude/agents/issue-worker-t1.md`: add job 5 "Related-issue judgement at deep depth (create Wave 1b)" (at most fifteen candidate bodies, runs `/sc:analyze` only when a candidate's body names code the description also touches, writes `<D>/related-issues.md`); extend job 2 (flag choice) and job 4 (deep body) to read `<D>/related-issues.md`; keep job 3 (independent flag variant) without reading `flags-user.md` and add that it does not read `related-issues.md` either, so the independent variant stays independent of the ruling; add `related-issues.md` to the list of files written.

Acceptance criteria:
- Job 3 still states it does not read `flags-user.md`, and now also does not read `related-issues.md`.
- The T1 to T2 fallback text in `SKILL.md` and `refs/create.md` Wave 2 still names the judgement job as covered by the same fallback.

## Task 13: Record the superseded D11 rule in the design document

Depends on: Task 7

Edit `docs/designs/sc-issue-command.md`: in the defaults table, mark row D11 as superseded by a new row with the next unused default id (D28 today, after D27 in the table around line 473; re-read the table before writing), whose text is the new rule (several searches, bodies read, five kinds, Duplicate never posted, one combined question, dependency write through GitHub's endpoint, depth budgets). Do not rewrite the history of the other rows.

Acceptance criteria:
- Row D11 says it was replaced and by which id; the new row states the rule in one cell with no em dash or en dash.
- Grep over `docs/designs/sc-issue-command.md` finds no other statement that possible duplicates never stop the run as a current rule.

## Phase 4: Tests and sync

## Task 14: Update and extend test_issue_protocol.py

Depends on: Task 8, Task 10, Task 11, Task 12

Edit `tests/skills/test_issue_protocol.py`: update `test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field` for the `### Related issue candidates` heading; add contract tests that `refs/create.md` runs more than one search and names the three search budgets and the three body budgets, reads candidate bodies in Wave 1 or 1b before Wave 4, has a Wave 1b judged at every depth with the quick depth not skipping it, states the five kind rules and the evidence rule, writes the comment with the marker `<!-- sc:issue:create-related -->` and names both dependency directions with the `dependencies/blocked_by` path; assert each worker file names `related-issues.md`; add an assertion that the create files (`create.md`, the two new templates, the three worker files) contain no em dash or en dash and no secret-like token; keep `test_all_five_refs_exist` as it is.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes.
- Each new test fails on a mutated copy of its target text (at least the multi-search, Wave 1b, comment marker and dependency direction assertions use a mutated copy in `tmp_path` in the style of the existing `_mutated` helper).

## Task 15: Add the five-kind scenarios and the question rule scenarios

Depends on: Task 6, Task 14

Edit `tests/skills/test_issue_create_question_scenarios.py` and add `tests/skills/test_issue_create_kinds.py`. In the kinds test module build `related-issues.md` files from the real template and add a small reference function `decide(rulings, person_available)` that applies the rule text of `refs/create.md` (one function, in the same contract-test style as the 834 scenarios, with the same docstring warning that it does not prove a model follows the rule). One scenario per kind: Duplicate creates zero issues, offers the comment and, with no person, stops with nothing posted; Overlap shows the recommendation, accepts the overrule, and either posts with an explicit link or comments instead; Related only adds the link and asks nothing; Blocked by names the prerequisite and writes on the new issue; Blocks names the dependent and writes on the existing issue with the new issue's id; a dependency write refusal still leaves the pair named in the body and reports `not set: dependency`. Run the 702 and 723 fixture through the screening script and then through a `related-issues.md` ruling of Overlap with evidence quotes, asserting that a ruling with no quote is downgraded to Related. In the question scenarios file, extend the question counts: a Duplicate plus a contradiction ask one question naming both; an Overlap alone asks one; additions only still ask zero (`test_additions_only_notes_ask_no_question_and_keep_every_addition` and its neighbours stay as they are).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_create_kinds.py tests/skills/test_issue_create_question_scenarios.py -v` passes, including every existing test in the second file unchanged.
- Each kind scenario fails when its rule sentence is removed from a mutated copy of `refs/create.md`.
- All synthetic draft and comment strings in the fixtures pass a no-dash and no-secret check.

## Task 16: Update the worker-agent and command tests, then regenerate the mirrors

Depends on: Task 9, Task 15

Edit `tests/skills/test_issue_worker_agents.py` so the write-boundary and `--repo` tests cover the new jobs (no write-capable `gh` call in any worker file, `related-issues.md` named in each worker's file list) and `tests/commands/test_issue_command.py::test_command_and_skill_agree_on_the_create_question` so it requires the three triggers and the extended Outputs row (`related-issues.md`, `related-comment.md`, `create-review.md`), with `test_agreement_check_fails_when_the_create_row_loses_a_file` extended to the new row entries. Then run `make sync-dev` to regenerate the `.claude/` mirrors from `src/superclaude/`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py -v` passes.
- After `make sync-dev`, `make verify-sync` passes, `make lint` passes, and the full `uv run pytest` run passes with no failure that was not already failing on the base branch (a failure that exists on `origin/integration` is reported, not fixed).
- `git status --short` shows no file under `.claude/` staged and none that this plan asks to be committed.
