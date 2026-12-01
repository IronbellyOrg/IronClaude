---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261201-013033
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Make /sc:issue --create check existing issues before posting (issue 963)

Source: ./source.md
Goal: `/sc:issue --create` searches the repo's issues several ways, reads each candidate's body, sorts every candidate into Duplicate, Overlap, Related, Blocked by or Blocks, and acts on that kind before anything is posted, at quick, standard and deep depth, with the pair of issues 702 and 723 caught by a test fixture built from their real bodies and every existing create test still passing or deliberately updated.

## Constraints

- Scope: only `--create` changes. `--claim`, the claim scripts (`clickup_claim.py`, `orca_worktree.py`), issue assignment and the issue-body templates (`issue-feature-*.md`, `issue-bug-*.md`) stay as they are, except that the body workers receive the classified findings. Design question 7 (claim reuse) is settled as out of scope, because the claim path shares no code with create classification.
- Every worker stays read-only on GitHub. Only the orchestrator writes: `gh issue create`, `gh issue comment`, the comment edit, the Complexity field POST and the new dependency POST. Every `gh` line in the skill and agent files carries `--repo <R>`; every `gh api` path spells `repos/<R>/...`.
- No new file under `refs/`: `test_all_five_refs_exist` pins exactly five refs. New templates and the one new script are each named in the Files table of `SKILL.md` (`test_every_named_path_exists_and_every_file_is_named`).
- Edit only `src/superclaude/`, `tests/`, `docs/designs/sc-issue-command.md` and `docs/user-guide/commands.md`. Never hand-edit the generated project copies; `make sync-dev` regenerates them and they are not committed.
- No em dash, no en dash and no secret-like text in anything create writes or posts, nor in any file this plan changes. Skill and agent files never contain a source-tree path of the package (`test_no_source_tree_path_in_skill_files`).
- Numbering rule: tests pin the lines that start with "7. Standard or deep", "8. Print the issue URL" and "6. **Wave 5, post.**" and the text "Wave 5 step 7". New steps are therefore inserted without renumbering: step 0 and step 6a in create Wave 5 (in `refs/create.md`), step 2a in the create steps of `SKILL.md`.
- Design decisions settled here for the seven open questions of the source.
- Search (question 1): the lookup worker runs several searches, not one: the description's keywords, its distinctive nouns, the paths and components it names, and the labels it will carry. Searches run quick 3, standard 5, deep 8, each `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. Hits are unioned by number. The body and numeric id of each hit are fetched with a read-only `gh api repos/<R>/issues/<M>` GET, capped at quick 15, standard 30, deep 45 hits in search-rank order; hits beyond the cap are recorded as `not fetched`. A small stdlib script scores each fetched candidate against the description by shared distinctive terms in title and body and shortlists it, so a pair like 702 and 723 (different titles, same job) is found.
- Judge (question 2): after the lookup, the depth's worker reads the shortlisted bodies, at most quick 5, standard 10, deep 15, and writes one ruling per candidate: quick uses the T3 worker, standard T2, deep T1 with the existing T1 to T2 fallback. Shortlisted candidates beyond the budget are not ruled; the final output prints each as `unjudged: #<M>`. Evidence rule: Duplicate, Overlap, Blocked by and Blocks need a quote from the new description and a quote from the existing issue; Related needs one quote naming the shared area; a ruling missing its required quotes drops to Related when it has a shared-area quote, else to None. Title similarity alone is never evidence. A closed candidate may be ruled Duplicate, and the question states that it is closed.
- Asking (question 3): at most one combined question per run, for a contradiction (rule of issue 834, unchanged), a Duplicate or an Overlap, naming every ruling. Related, Blocked by, Blocks and ordinary additions never ask. A comment goes to exactly one existing issue per run. With a Duplicate ruling no new issue is created whatever the answer: the choices are "comment on #<M> instead" (the person names which duplicate) and "stop". With only Overlaps the choices are "follow the recommendation", "post with the overlap stated" and "comment on #<M> instead". "No person to ask" means an unattended run with nobody to answer: a Duplicate then stops with nothing posted and an Overlap follows its recommendation. When a person is present but the question tool cannot be used, the same single question is asked in plain chat.
- Comment (question 4): posted by the orchestrator from a new template ending with the marker `<!-- sc:issue:create-related -->` and a `Source:` line naming the slug and the first 8 hex characters of the sha256 of the text of `<D>/description.md`. A re-run finds this user's earlier comment on the existing issue with a read-only `gh api repos/<R>/issues/<M>/comments` GET, matched by the marker, the slug and the first 8 hex characters of the sha256 of the text of `<D>/description.md`, and edits it with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`; otherwise it posts with `gh issue comment <M> --repo <R> --body-file <file>`.
- Dependencies (question 5): GitHub's issue dependency REST endpoint `POST repos/<R>/issues/<N>/dependencies/blocked_by` with body `{"issue_id": <numeric id of the blocking issue>}`. Documentation check on 2026-12-01 at docs.github.com/en/rest/issues/issue-dependencies: the POST needs write access to Issues, answers 201, and 301, 403, 404, 410 or 422 on refusal; the same path answers GET. Live behaviour of the write is not verified by this plan. Blocked by writes on the new issue; Blocks writes on the existing issue with the new issue's id, and each Blocks write is printed with a line saying that it now blocks claiming that issue, so a wrong one can be removed. A refused or unsupported write never stops the run once the issue exists: the relationship stays named in the body and a `not set: dependency ...` line reports it.
- Depth budgets (question 6): the numbers above; the check runs at every depth and quick never skips it. If every search fails, the final output says `check did not run: <reason>` and the run goes on.
- Stop codes: `E-DUPLICATE` (a Duplicate stop, nothing posted, no issue created) and `E-COMMENT-INSTEAD` (a comment was posted or edited on an existing issue, no issue created). A failed comment is `E-POST-FAILED`.

## Phase 1: Candidate screening helper and the 702 and 723 fixture

## Task 1: Add the candidate screening script

Create `src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py`, a stdlib-only script run as `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <description file> --candidates <candidates json> [--limit N]`. The candidates file is a JSON list of objects with `number`, `title`, `state`, `url`, `id` and `body`. The script lowercases text, keeps alphanumeric words of four or more characters minus a fixed stop list, and for each candidate prints one JSON object with `number`, `score`, `shared_terms` (sorted) and `shortlisted` (true when at least three distinct terms are shared between the description and the candidate's title plus body), ordered by score descending and cut to `--limit`. The stop list holds common English words and the heading words of the issue templates (feature, summary, problem, statement, story, acceptance, criteria, priority, fix, approach, test, plan, issue, related), so template words alone never shortlist a candidate. It decides only which candidates get judged; it never assigns a kind. A one-line comment states the shortcut: term overlap, not semantic similarity, upgrade when a real miss shows up. Exit 2 with a one-line message on a missing or unreadable file or invalid JSON.

Acceptance criteria:
- Running the script on a description and a candidates file prints valid JSON with the five fields above for every candidate, ordered by score.
- A candidate with no shared distinctive term has `shortlisted: false`; a candidate whose only shared words are template heading words has `shortlisted: false`.
- A missing file or invalid JSON exits 2 without a traceback.
- The file contains no em dash, no en dash and no `src/superclaude/` text, so `test_no_source_tree_path_in_skill_files` and `test_no_brace_placeholder` still pass for it.

## Task 2: Add the 702 and 723 fixture and the script tests

Depends on: Task 1

Create `tests/skills/fixtures/issue_create/` holding sanitized real issue records fetched with `gh issue view <N> --repo IronbellyOrg/IronClaude --json number,title,state,url,body` and the numeric id read with `gh api repos/IronbellyOrg/IronClaude/issues/<N> --jq .id`, one JSON file per issue with fields `number`, `title`, `state`, `url`, `id`, `body`: `issue-702.json`, `issue-723.json` and eight distractors that are real templated issues, `issue-438.json`, `issue-721.json`, `issue-722.json`, `issue-771.json`, `issue-834.json`, `issue-848.json`, `issue-881.json` and `issue-899.json`. Sanitizing removes only the leading template HTML comment line, anything that looks like a secret, and replaces every em dash and en dash with a hyphen; bodies are otherwise kept whole, never shortened. Add `new-from-723.md`, the title and Problem Statement of issue 723 as a new `--create` description. Add `tests/skills/test_issue_candidate_overlap.py` that loads the fixtures by path from `ROOT`, runs the script's function or CLI with 723 excluded from the candidates, and asserts: 702 is shortlisted against the 723 description with at least three shared terms; the titles of 702 and 723 alone share fewer than three distinctive terms (so a title-only check misses the pair); 702 ranks within the top 5 (the quick body budget) among the nine candidates; issues 771 and 881 are not shortlisted; the `--limit` cut keeps the highest scores; a missing file exits 2.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_candidate_overlap.py -v` passes.
- A mutated copy of the scoring in the test that looks at titles only flips the 702 assertion, so the test fails for a weak scorer.
- The fixture files contain no em dash, no en dash and no secret-like text.

## Phase 2: Templates and the create reference

## Task 3: Extend the scout report create section

Edit `src/superclaude/skills/sc-issue-protocol/templates/scout-report.md`: in the create section replace `### Possible duplicates` with `### Related issue candidates`, with columns `Issue | Title | State | URL | Id | Found by | Shared terms | Body fetched`, one row per shortlisted candidate (`Id` is the numeric id the dependency write needs; `Found by` names the search that returned it; `Body fetched` is yes or `not fetched`), and the lines `- Searches run: <count>` and `- Candidates found: <count>, fetched: <count>, shortlisted: <count>` above the table. Keep the claim section and every other create heading unchanged.

Acceptance criteria:
- The create section has the headings `### Repo labels`, `### Repo issue types`, `### Complexity field` and `### Related issue candidates`, and `scout-report.md` no longer contains `### Possible duplicates`.
- `test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field` still passes. Other files that still name the old heading (`refs/create.md`, `tests/skills/test_worker_contract.py`) are changed by Tasks 5 and 15, and the repo-wide check that none remains runs in Task 18.

## Task 4: Add the related-issues record and the related-comment templates

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md` (the file `<D>/related-issues.md`): a `## Rulings` table with columns `Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue` where Kind is one of Duplicate, Overlap, Related, Blocked by, Blocks or None, each evidence cell a short quote; a `## Recommendation` section (for an Overlap one line, `post with the overlap stated` or `comment on #<M> instead`, with the reason; `None` otherwise); a `## Dependencies` section listing each Blocked by and Blocks pair with the direction written out; and a `## Unjudged` section listing shortlisted candidates beyond the budget. Create `src/superclaude/skills/sc-issue-protocol/templates/related-comment.md` (the file `<D>/related-comment.md`, posted on an existing issue): a short plain-English comment saying which new work was described, what overlaps or duplicates, carrying the new details, a `Source: /sc:issue --create <slug> <8 hex>` line, and ending with `<!-- sc:issue:create-related -->`.

Acceptance criteria:
- `related-issues.md` names each of the five kinds and the word None in its table guidance, and has the four headings above; `related-comment.md` ends with the marker line.
- Both files contain no em dash or en dash and no `gh` line without `--repo`.

## Task 5: Rewrite create Wave 1, add Wave 1b and name the judging job in the Wave 2 fallback

Depends on: Task 1, Task 3, Task 4

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`. In Wave 1 replace the single `--limit 10` search and the D11 sentence ("Possible duplicates do not stop the run ...") with the multi-search lookup of the Constraints: the depth's number of searches, the union by number, the capped read-only `gh api repos/<R>/issues/<M>` GET for body and id, `<D>/candidates.json`, the run of `scripts/candidate_overlap.py`, and the shortlist recorded in `### Related issue candidates` of `scout.md`. A failed search is recorded as `lookup failed: <reason>` and never stops the run; when every search fails the final output says `check did not run: <reason>`; a lookup that found nothing is stated as `no candidates` and the check still counts as run. Add `## Wave 1b: judge the related issues` after Wave 1: the depth's worker (quick `issue-worker-t3`, standard `issue-worker-t2`, deep `issue-worker-t1`) reads at most the depth's body budget of shortlisted candidates and writes `<D>/related-issues.md` under the five kind rules (Duplicate: the existing issue already asks for the same outcome; Overlap: part of the new issue is already covered; Related: same area, no shared work; Blocked by: the new issue cannot be done until the existing one is done; Blocks: an existing issue would depend on the new one; None), the evidence rule, the closed-candidate rule and the `unjudged` listing of the Constraints. In Wave 2, extend the T1 to T2 fallback paragraph so that it covers every `issue-worker-t1` spawn including the Wave 1b judgement, and say that a T2 fallback for the judgement puts `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` in the first lines of `related-issues.md`.

Acceptance criteria:
- `refs/create.md` no longer contains "Possible duplicates do not stop the run" or "### Possible duplicates"; Wave 1 names `candidate_overlap.py`, the three search budgets, the three body-fetch caps and the `### Related issue candidates` heading.
- `## Wave 1b` exists, names the three judging workers by depth and the three judging budgets, states the five kind rules, the evidence rule and the `unjudged` listing, and quick does not skip it.
- The Wave 2 fallback paragraph names the Wave 1b judgement and the `related-issues.md` marker line.
- Every `gh` line added carries `--repo <R>` and every `gh api` path starts with `repos/<R>/`; `test_every_gh_issue_pr_label_mention_carries_repo` passes for `create.md`; the only `orgs/` path stays the one `orgs/<owner of R>/issue-fields` GET.

## Task 6: Name the judging job in the tier reference

Depends on: Task 5

Edit `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`: add the Wave 1b related-issue judgement to the "used for" job lists of the three tiers (T3 quick depth, T2 standard depth, T1 deep depth) and to the T1 to T2 fallback text at its lines about the fallback marker files, so the marker file `related-issues.md` is named beside `flags.md` and `draft-notes.md`. Keep the five-ref count and every existing sentence that tests read.

Acceptance criteria:
- `refs/tiers.md` names the judgement job for each tier and `related-issues.md` in the fallback text; `test_spawn_rule_text_present` and the other tests on `tiers.md` still pass.

## Task 7: Update create Wave 4 and the question rule

Depends on: Task 5

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` Wave 4 and `### Contradiction prompt rule (default D14)`. Wave 4: the body worker receives `<D>/related-issues.md` and writes the body's related-issues section from it (Related issues linked by `#<M>` with the reason; an Overlap stated as "Overlaps #<M>: <what is already covered>" when the issue will be posted; each Blocked by and Blocks pair named in words). Question rule: keep the contradiction trigger and its four categories word for word, and add exactly two triggers to the same single question: a Duplicate ruling and an Overlap ruling, with the choices, the one-comment-per-run rule, the closed-candidate statement, the no-person meaning ("an unattended run with nobody to answer") and the plain-chat fallback of the Constraints. The rule still asks at most one question, naming every ruling, and Related, Blocked by, Blocks and every New material item ask nothing. Apply the answer before Wave 5.

Acceptance criteria:
- The rule section still starts with the heading `### Contradiction prompt rule` and still contains "exactly one", "before Wave 5", "zero questions", the four category names and "never shown for approval", and neither `OLD_TRIGGER` nor `OLD_KEEP_ALL` of `tests/skills/test_issue_protocol.py` appears; `test_create_questions_only_for_contradictions` and `test_create_reports_additions_without_approval` pass.
- The rule names the three triggers, the one-question limit, the Duplicate choices without a "post anyway" choice, the Overlap choices, the no-person behaviour and the plain-chat fallback.
- Wave 4 names `related-issues.md` as an input to the body worker.

## Task 8: Update create Wave 5 and the output lines

Depends on: Task 7

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` Wave 5 and the write sentence near the top of the file, and `src/superclaude/skills/sc-issue-protocol/refs/labels.md` under `## Output lines`. Keep the numbering of the existing steps 1 to 8. Insert before step 1 a step 0 with two branches. Branch stop (a Duplicate stop, chosen or by the no-person default): post nothing, create no issue, keep `<D>` as the draft directory, print the Duplicate issue numbers with their states and the line `nothing posted`, and finish with STOP `E-DUPLICATE`. Branch comment (the chosen "comment on #<M> instead" for the one issue the person named): fill `<D>/related-comment.md`, find this user's earlier comment on #<M> with a read-only `gh api repos/<R>/issues/<M>/comments` GET matched by the marker `<!-- sc:issue:create-related -->`, the slug and the first 8 hex characters of the sha256 of the text of `<D>/description.md`, edit it with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<D>/related-comment.md` or else post it with `gh issue comment <M> --repo <R> --body-file <D>/related-comment.md`, create no issue, print the comment URL and finish with STOP `E-COMMENT-INSTEAD`; a comment that fails to post is STOP `E-POST-FAILED`. Insert after step 6 a step 6a: for each Blocked by pair write `<D>/dependency-<M>.json` as `{"issue_id": <id of #M from scout.md>}` and run `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <that file>`; for each Blocks pair read the new issue's id with a read-only `gh api repos/<R>/issues/<N>` GET and POST `{"issue_id": <new id>}` to `repos/<R>/issues/<M>/dependencies/blocked_by`; read each back with the GET of the same path; remember `not set: dependency blocked-by #<M>: <write failed (<first line of the gh error>) | not applied after create | not supported>` (and `blocks` for the reverse) on any refusal; a refused write never stops the run and the pair stays named in the body. Extend step 8 with `related: #<M> (<kind>)` lines, `dependency recorded: #<N> blocked by #<M>` lines, a line `now blocks claiming #<M>` for every recorded Blocks write, the `unjudged` lines, the `check did not run` line and the `not set: dependency` lines. Scope the closing sentence ("Only `gh issue create` (`E-CREATE-FAILED`) and the pushback comment (`E-POST-FAILED`) keep their STOP codes") to failures after the issue exists, and add the new codes to its list of stop codes for the no-issue branches. Add the new line formats to `refs/labels.md` under `## Output lines`.

Acceptance criteria:
- The lines of Wave 5 that start with "1." through "8." keep their numbers and their start words ("8. Print the issue URL" and "7. Standard or deep with all flags given" unchanged at their start), the "kept without approval:" literal stays in step 8, and the reference "Wave 5 step 7" in the question rule still points at the pushback comment.
- Wave 5 documents the two branches of step 0 with their codes, the comment edit by marker, the slug and the first 8 hex characters of the sha256 of the text of `<D>/description.md`, the two dependency POSTs with their directions, the read-back and the three failure reasons; the orchestrator-only write sentence near the top lists the new comment, PATCH and POST commands.
- `refs/labels.md` lists the new output line formats and `test_create_md_uses_the_output_line_prefixes_and_the_type_and_field_reasons` passes.
- Every added `gh` command carries `--repo <R>` and every `gh api` path begins `repos/<R>/`.

## Phase 3: Skill, command, workers and docs

## Task 9: Align SKILL.md with the new create flow

Depends on: Task 6, Task 8

Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md`: add `templates/related-issues.md`, `templates/related-comment.md` and `scripts/candidate_overlap.py` to the Files table; in the create steps change step 2 (lookup is now multi-search) and insert a step 2a for Wave 1b without renumbering the other steps; change step 5 so its question sentence names the three triggers instead of "only for a supported contradiction"; extend step 6 (the line that starts "6. **Wave 5, post.**") with the step 0 branches, the dependency step 6a and the new outputs while keeping its start words and the "kept without approval:" literal; extend the orchestrator write list in `## Repository and GitHub call rules` with the existing-issue comment, the PATCH edit and `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>`; change the "only user prompt" bullet to the three triggers, keeping the words "never shown for approval" in the line that starts "- Posts go up directly"; extend the third create block of `## Return contract` with `duplicate_of`, `overlap_with`, `related_comment_url` and `dependencies_recorded` and reword the sentence above it to "Create mode adds these seven fields after the claim block"; add `E-DUPLICATE`, `E-COMMENT-INSTEAD` and the `not set: dependency` reason to `## Error handling`, and name the Wave 1b judgement job in its T1 to T2 fallback row; keep `Write any issue field other than Complexity.` in Will Not.

Acceptance criteria:
- `SKILL.md` stays under 500 lines (`test_skill_frontmatter_and_size`) and `test_every_named_path_exists_and_every_file_is_named` passes with the two templates and the script.
- The strings checked by `test_skill_md_states_the_create_rules_of_the_issue_type_and_field` and `test_command_and_skill_agree_on_the_new_create_boundaries` are still present.
- The three triggers read the same in step 5, the "only user prompt" bullet and Task 7's rule; the line that starts "- Posts go up directly" still says "never shown for approval".

## Task 10: Update the command source and the user guide

Depends on: Task 9

Edit `src/superclaude/commands/issue.md` (the command source; its generated project copy is made by `make sync-dev`): keep the sentence's opening "The one exception is `--create`:" and extend it to the three triggers (a contradiction, a Duplicate, an Overlap) while keeping "never for added material"; describe in the `--create` bullet that create checks existing issues first; add `related-issues.md` and `related-comment.md` to the create row of the Outputs table, keeping `create-review.md`; add to Boundaries Will: records Blocked by and Blocks relationships through GitHub's dependency endpoint, and comments on an existing issue the person chooses; keep every Will Not line. Edit `docs/user-guide/commands.md` at the create-question sentence (line 357 today) so it states the three triggers.

Acceptance criteria:
- `tests/commands/test_issue_command.py::test_command_and_skill_agree_on_the_create_question` still passes without a change to its text, and the create Outputs row still lists `create-review.md`.
- The command text, `SKILL.md` and the user guide name the same three triggers; no em dash or en dash is added.

## Task 11: Update the T3 lookup worker

Depends on: Task 8

Edit `src/superclaude/agents/issue-worker-t3.md`: replace the single-search sentence and "Duplicates never stop the run." in job 2 with the multi-search, capped body-fetch and `candidate_overlap.py` steps of Wave 1 (read-only `gh issue list --repo <R>` and `gh api repos/<R>/issues/<M>` GET calls only; running the local script with Bash writes nothing); add a job "Related-issue judgement at quick depth (create Wave 1b)" that reads at most five shortlisted candidate bodies and writes `<D>/related-issues.md` from its template under the rules of `refs/create.md`; extend the quick body job so the body's related-issues section comes from `<D>/related-issues.md`; change the shared "files you write" paragraph to the new one of Task 18 (the old list plus `candidates.json` and `related-issues.md`, same sentence otherwise) and the description line.

Acceptance criteria:
- The worker file has no "Duplicates never stop the run" text and no write-capable `gh` call; `test_body_states_github_git_and_write_rules` passes for it once Task 18 has updated the paragraph constant.
- Its job list names the same outputs as Wave 1 and Wave 1b of `refs/create.md`.

## Task 12: Update the T2 worker

Depends on: Task 8

Edit `src/superclaude/agents/issue-worker-t2.md`: add a job "Related-issue judgement at standard depth (create Wave 1b)" (at most ten candidate bodies, writes `<D>/related-issues.md` under the rules of `refs/create.md`); extend the standard body job and the two flag jobs so they read `<D>/related-issues.md` together with `scout.md`, and the body's related-issues section is built from it; change the shared "files you write" paragraph exactly as in Task 11. The read-only rules stay as they are.

Acceptance criteria:
- The job list covers the judgement job; the body job reads `related-issues.md`; the rules section is unchanged.
- The paragraph is the new paragraph defined in Task 11 (the identity of the three worker paragraphs is asserted in Task 16).

## Task 13: Update the T1 worker

Depends on: Task 8

Edit `src/superclaude/agents/issue-worker-t1.md`: add a job "Related-issue judgement at deep depth (create Wave 1b)" (at most fifteen candidate bodies; runs `/sc:analyze` only when a candidate body names code the description also touches; writes `<D>/related-issues.md`, with the fallback marker line when handled by the T2 worker); extend the flag choice job and the deep body job to read `<D>/related-issues.md`; let the independent flag variant job read `<D>/related-issues.md` but still not read `<D>/flags-user.md`, stating that its independence is from the user's flags; change the shared "files you write" paragraph exactly as in Task 11.

Acceptance criteria:
- The independent variant job still states that it does not read `flags-user.md` and now also says it reads `related-issues.md`.
- The paragraph is the new paragraph defined in Task 11 (the identity of the three worker paragraphs is asserted in Task 16).

## Task 14: Record the superseded D11 rule in the design document

Depends on: Task 8

Edit `docs/designs/sc-issue-command.md`: rewrite the section 8 create Wave 1 paragraph (line 201 today) to the new lookup and judge rule, and mark the defaults row D11 (line 457 today) as superseded by a new row with the next unused default id (D28 today, after D27 near line 473; re-read the table before writing) whose text is the new rule: several searches, bodies read, five kinds, Duplicate never posted, one combined question, dependency write through GitHub's endpoint, depth budgets. Do not rewrite the other rows.

Acceptance criteria:
- Row D11 says it was replaced and by which id; the new row states the rule in one cell with no em dash or en dash.
- A search of `docs/designs/sc-issue-command.md` for "do not stop the run" and for "never stop the run" finds no current statement of the old rule.

## Phase 4: Tests and sync

## Task 15: Update the write-verb classification table

Depends on: Task 9, Task 11, Task 12, Task 13

Edit `tests/skills/test_worker_contract.py`: `WRITE_VERB_CLASSIFICATION` is keyed on the exact text of every line containing `gh api` under the skill, command and agent folders. After all text edits of Tasks 5, 8, 9 and 11 to 13, delete the stale keys (the old `gh api` lines of `refs/create.md` Wave 1 and write sentence, `SKILL.md` write list and create step 6, and `issue-worker-t3.md` job 2) and add one row for every new or rewritten `gh api` line, classified never-worker for every POST or PATCH line and read-only only for GET lines, following the format of the neighbouring rows. List the missing and stale rows by running `uv run pytest tests/skills/test_worker_contract.py -k "classified or stale or read_only" -v`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes, including `test_every_write_verb_hit_is_classified`, `test_classification_table_has_no_stale_entries` and `test_read_only_entries_are_not_gh_api_posts`.
- The rows for `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by` and for the PATCH comment edit are never-worker.

## Task 16: Update test_issue_protocol.py

Depends on: Task 9, Task 11, Task 12, Task 13

Edit `tests/skills/test_issue_protocol.py`: update `test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field` for the `### Related issue candidates` heading; update `test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones` for the seven create keys (`issue_type`, `complexity_field`, `classification_missing`, `duplicate_of`, `overlap_with`, `related_comment_url`, `dependencies_recorded`) and the sentence "Create mode adds these seven fields after the claim block"; add contract tests that `refs/create.md` runs more than one search and names the search budgets, the body-fetch caps and the judging budgets, has a Wave 1b that runs at every depth, states the five kind rules and the evidence rule, names the comment marker `<!-- sc:issue:create-related -->`, both dependency directions and the `dependencies/blocked_by` path, keeps the lines that start "7.", "8." and "6. **Wave 5, post.**" in place, and names `E-DUPLICATE` and `E-COMMENT-INSTEAD`; assert each worker file names `related-issues.md`, the three worker "files you write" paragraphs are identical, and the create files (`create.md`, the two new templates, the three worker files, the command source) contain no em dash or en dash and no secret-like token. Keep `test_all_five_refs_exist` as it is.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes.
- Each new test fails on a mutated copy of its target text in `tmp_path`, in the style of the existing `_mutated` helper; at least the multi-search, Wave 1b, comment marker, dependency direction and line-numbering assertions are covered that way.

## Task 17: Add the five-kind scenarios and the question rule scenarios

Depends on: Task 7, Task 16

Edit `tests/skills/test_issue_create_question_scenarios.py` and add `tests/skills/test_issue_create_kinds.py`. In the kinds module build `related-issues.md` files from the real template and add one small reference function `decide(rulings, person_available)` that applies the rule text of `refs/create.md` (same contract-test style and the same docstring warning as the 834 scenarios: it does not prove a model follows the rule). One scenario per kind: Duplicate creates zero issues, offers the comment on the one named issue and, with no person, stops with nothing posted and no comment; Overlap shows the recommendation, accepts an overrule, and either posts with an explicit link or comments instead; Related only adds the link and asks nothing; Blocked by names the prerequisite and writes on the new issue; Blocks names the dependent and writes on the existing issue with the new issue's id, with the `now blocks claiming` line; a dependency write refusal still leaves the pair named in the body and reports `not set: dependency`. Run the real 702 and 723 fixtures through the screening script, then through a ruling of Overlap with evidence quotes, and assert that a ruling without its required quotes drops to Related when it has a shared-area quote and to None otherwise. In the question scenarios file add: a Duplicate plus a contradiction ask one question naming both; an Overlap alone asks one; additions only still ask zero (the existing 834 tests stay as they are).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_create_kinds.py tests/skills/test_issue_create_question_scenarios.py -v` passes, including every existing test of the second file unchanged.
- Each kind scenario fails when its rule sentence is removed from a mutated copy of `refs/create.md`.
- All synthetic draft and comment strings pass a no-dash and no-secret check.

## Task 18: Update the worker-agent and command tests, sync the mirrors and run the gates

Depends on: Task 10, Task 15, Task 16, Task 17

Edit `tests/skills/test_issue_worker_agents.py`: update `_TOOL_INPUT_PARAGRAPH` and `_WORKER_FILES` to the new "files you write" list of Tasks 11 to 13 so `test_worker_states_its_files_are_tool_inputs` and `test_tool_input_check_fails_on_pre_fix_text` use it, and make the write-boundary and `--repo` tests cover the new jobs. Edit `tests/commands/test_issue_command.py`: make `test_command_and_skill_agree_on_the_create_question` require the three triggers and the extended Outputs row (`related-issues.md`, `related-comment.md`, `create-review.md`); extend `test_agreement_check_fails_when_the_create_row_loses_a_file` to the new row entries; update `test_agreement_check_fails_when_the_contradiction_exception_is_removed` so its exact-equality assertion expects the trigger problem as well as the removed exception, or keep the trigger check outside `agreement_problems`. Then run `make sync-dev` to regenerate the project mirrors and run the full gates.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py -v` passes.
- After `make sync-dev`, `make verify-sync` passes, `make lint` passes, and the full `uv run pytest` run passes with no failure that is not already failing on `origin/integration` (a failure that exists there is reported, not fixed).
- A search of `src/`, `tests/` and `docs/designs/` finds no file that still names `### Possible duplicates` or states that possible duplicates do not stop the run as a current rule.
- `git status --short` shows no path under `.claude/` staged, none of `.dev/issues/` staged, and every changed file under `src/`, `tests/`, `docs/designs/` and `docs/user-guide/` is listed in this plan.
