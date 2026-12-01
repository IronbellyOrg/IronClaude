b595abcf5c5494e40f821c6de17c6478c1d67cb0
Review one task for spec compliance.

Task brief: ## Task 15: Update the write-verb classification table

Depends on: Task 9, Task 11, Task 12, Task 13

Edit `tests/skills/test_worker_contract.py`: `WRITE_VERB_CLASSIFICATION` is keyed on the exact text of every line containing `gh api` under the skill, command and agent folders. After all text edits of Tasks 5, 8, 9 and 11 to 13, delete the stale keys (the old `gh api` lines of `refs/create.md` Wave 1 and write sentence, `SKILL.md` write list and create step 6, and `issue-worker-t3.md` job 2) and add one row for every new or rewritten `gh api` line, classified never-worker for every POST or PATCH line and read-only only for GET lines, following the format of the neighbouring rows. List the missing and stale rows by running `uv run pytest tests/skills/test_worker_contract.py -k "classified or stale or read_only" -v`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes, including `test_every_write_verb_hit_is_classified`, `test_classification_table_has_no_stale_entries` and `test_read_only_entries_are_not_gh_api_posts`.
- The rows for `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by` and for the PATCH comment edit are never-worker.

AC ids:
T15.AC1: `uv run pytest tests/skills/test_worker_contract.py -v` passes, including `test_every_write_verb_hit_is_classified`, `test_classification_table_has_no_stale_entries` and `test_read_only_entries_are_not_gh_api_posts`.
T15.AC2: The rows for `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by` and for the PATCH comment edit are never-worker.
Global constraints: - Scope: only `--create` changes. `--claim`, the claim scripts (`clickup_claim.py`, `orca_worktree.py`), issue assignment and the issue-body templates (`issue-feature-*.md`, `issue-bug-*.md`) stay as they are, except that the body workers receive the classified findings. Design question 7 (claim reuse) is settled as out of scope, because the claim path shares no code with create classification.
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
Start sha: b595abcf5c5494e40f821c6de17c6478c1d67cb0
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 22612b1ef..d2fc1a983 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3354,68 +3354,92 @@ WRITE_VERB_CLASSIFICATION = {
         "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; it makes no write",
     ),
     (
-        "src/superclaude/agents/issue-worker-t3.md",
+        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        '2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R>/issue-types` (the issue types of the repo), `gh api orgs/<owner of R>/issue-fields` (GET only; `<owner>` is the part of `<R>` before the slash; look up the field named `Complexity` and record its id, data type and option names) and `gh issue list --repo <R> --state all --search "<keywords>" --json number,title,state,url --limit 10`. Write `<D>/scout.md` from the create section of the `scout-report.md` template: the repo\'s labels, `### Repo issue types`, `### Complexity field` and the possible duplicates. A read that fails is recorded as `lookup failed: <reason>` and you continue. Duplicates never stop the run.',
+        "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule).",
     ): (
         "read-only",
-        "a read: the T3 create lookup runs gh label list, GET gh api repos/<R>/issue-types, GET gh api orgs/<owner>/issue-fields and gh issue list",
+        "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; it makes no write",
     ),
     (
-        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
+        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule).",
+        "6. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value (`quick` = Simple, `standard` = Medium, `deep` = Complex), write `.dev/issues/<N>/complexity-field.json` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json` (body and error handling in `refs/labels.md`). A failed POST remembers `not set: field Complexity <value>: write failed (<first line of the gh error>)`. After a success, read the values back with `gh api repos/<R>/issues/<N>/issue-field-values` and remember `not set: field Complexity <value>: not applied after create` when the value is absent. A missing field remembers `not set: field Complexity <value>: field not found in org` (or `lookup failed`).",
+    ): (
+        "never-worker",
+        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
+    ),
+    (
+        "src/superclaude/skills/sc-issue-protocol/refs/labels.md",
+        "gh api",
+        '4. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value, write `.dev/issues/<N>/complexity-field.json` with the body `{"issue_field_values":[{"field_id":<id>,"value":"<option name>"}]}` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`. A POST adds a value; a PUT would replace every existing value, so it is not used. A non-zero exit remembers `not set: field Complexity <value>: write failed (<first line of the gh error>)`. After a success, read the values back with `gh api repos/<R>/issues/<N>/issue-field-values`; when the value is absent, remember `not set: field Complexity <value>: not applied after create`. When `scout.md` has no such field, remember `not set: field Complexity <value>: field not found in org`, or `lookup failed` when the lookup failed; when the field has no option equal to the value, remember `option not found`.',
+    ): (
+        "never-worker",
+        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
+    ),
+    (
+        "src/superclaude/agents/issue-worker-t3.md",
+        "gh api",
+        '2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R>/issue-types` (the issue types of the repo), `gh api orgs/<owner of R>/issue-fields` (GET only; `<owner>` is the part of `<R>` before the slash; look up the field named `Complexity` and record its id, data type and option names). Then run the related-issue lookup of Wave 1 in `~/.claude/skills/sc-issue-protocol/refs/create.md` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/refs/create.md`; read the installed copy first), for the depth the orchestrator passed: that many searches (quick 3, standard 5, deep 8), each `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`; unite the hits by number; fetch the body and numeric id of the hits in search-rank order up to the cap (quick 15, standard 30, deep 45) with read-only `gh api repos/<R>/issues/<M>` GET calls, marking the rest `not fetched`; write the fetched records to `<D>/candidates.json`; run `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py --new <D>/description.md --candidates <D>/candidates.json` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py`; read the installed copy first), which only prints and writes nothing. Write `<D>/scout.md` from the create section of the `scout-report.md` template: the repo\'s labels, `### Repo issue types`, `### Complexity field` and `### Related issue candidates` (the shortlisted rows with the counts). A read that fails is recorded as `lookup failed: <reason>` and you continue; when every search fails write `check did not run: <reason>` in that section. Candidates never stop the run.',
     ): (
         "read-only",
-        "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; it makes no write",
+        "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>` and `scripts/clickup_claim.py`. Workers never write to either.",
+        "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.",
     ): (
         "never-worker",
-        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
+        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        '6. **Wave 5, post.** Load `refs/labels.md`. Apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome. A failed type or field never stops the run once the issue exists. No ClickUp call (B6).',
+        '6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); record each Blocked by and Blocks pair with the dependency POSTs of step 6a (`refs/create.md`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome, the `related:`, `dependency recorded:`, `unjudged:` and `check did not run:` lines. A failed type, field or dependency never stops the run once the issue exists. No ClickUp call (B6).',
     ): (
         "never-worker",
-        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
+        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        "6. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value (`quick` = Simple, `standard` = Medium, `deep` = Complex), write `.dev/issues/<N>/complexity-field.json` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json` (body and error handling in `refs/labels.md`). A failed POST remembers `not set: field Complexity <value>: write failed (<first line of the gh error>)`. After a success, read the values back with `gh api repos/<R>/issues/<N>/issue-field-values` and remember `not set: field Complexity <value>: not applied after create` when the value is absent. A missing field remembers `not set: field Complexity <value>: field not found in org` (or `lookup failed`).",
+        '0. No issue is created when Wave 4 ended with a Duplicate stop or with the choice "comment on #<M> instead" (an unattended Overlap that follows a "comment on #<M> instead" recommendation counts as that choice). Branch stop (a Duplicate stop, chosen or by the no-person default): post nothing, create no issue, keep `<D>` as the draft directory, print the Duplicate issue numbers with their states and the line `nothing posted`, and finish with STOP `E-DUPLICATE`. Branch comment (the chosen "comment on #<M> instead" for the one issue the person named, or the unattended Overlap recommendation): fill `<D>/related-comment.md` from `templates/related-comment.md`; find this user\'s earlier comment on #<M> with a read-only `gh api repos/<R>/issues/<M>/comments` GET, matched by the marker `<!-- sc:issue:create-related -->` and by the `Source:` line (the slug and the first 8 hex characters of the sha256 of the text of `<D>/description.md`, never the draft directory name, which changes at each run); edit it with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<D>/related-comment.md` when one is found, otherwise post it with `gh issue comment <M> --repo <R> --body-file <D>/related-comment.md`; create no issue, print the comment URL, keep `<D>`, and finish with STOP `E-COMMENT-INSTEAD`. A comment that fails to post or to edit is STOP `E-POST-FAILED`. Steps 1 to 8 run only when no such branch applies.',
     ): (
         "never-worker",
-        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
+        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        "Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder, with one exception: the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash). No other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule. Only the orchestrator writes to GitHub: besides `gh issue create --repo <R>` and `gh issue comment <N> --repo <R>`, its only GitHub field write is the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values`). Create mode makes no ClickUp call and no self-assignment (B6).",
+        '6a. Dependencies, for each Blocked by and Blocks pair of `.dev/issues/<N>/related-issues.md`. For a Blocked by pair write `.dev/issues/<N>/dependency-<M>.json` as `{"issue_id": <id of #M from scout.md>}` and run `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input .dev/issues/<N>/dependency-<M>.json`. For a Blocks pair read the new issue\'s id with `gh api repos/<R>/issues/<N> --jq .id`, write `.dev/issues/<N>/dependency-blocks-<M>.json` as `{"issue_id": <new id>}` and POST it to `repos/<R>/issues/<M>/dependencies/blocked_by` in the same way. Read each relationship back with the GET of the same path (`gh api repos/<R>/issues/<N>/dependencies/blocked_by`, or `repos/<R>/issues/<M>/dependencies/blocked_by` for a Blocks pair). A refusal, or a read-back without the pair, remembers `not set: dependency blocked-by #<M>: <write failed (<first line of the gh error>) | not applied after create | not supported>` (`not set: dependency blocks #<M>: ...` for the reverse direction; `not supported` when the endpoint answers 404 or 410). A refused write never stops the run, and the pair stays named in the body. Every recorded Blocks write is printed with a line `now blocks claiming #<M>`, because the claim blocker check stops a claim of #<M> while the new issue is open, so a wrong ruling can be removed.',
     ): (
         "never-worker",
-        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
+        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
     ),
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        'Spawn `issue-worker-t3` with the job "create lookup", `<R>`, the description\'s keywords and `<D>`. The worker lists the repo\'s labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), searches for possible duplicates (`gh issue list --repo <R> --state all --search "<keywords>" --json number,title,state,url --limit 10`) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Possible duplicates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run. Possible duplicates do not stop the run; they go into the body\'s related-issues section (default D11).',
+        "Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder, with one exception: the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash). No other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule. Only the orchestrator writes to GitHub: besides `gh issue create --repo <R>` and `gh issue comment <N> --repo <R>`, its only GitHub field write is the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values`). The related comment goes up with `gh issue comment <M> --repo <R> --body-file <file>` on the existing issue, or is edited with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, and the dependency writes are the POSTs of Wave 5 step 6a (`gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>`). Create mode makes no ClickUp call and no self-assignment (B6).",
+    ): (
+        "never-worker",
+        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
+    ),
+    (
+        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
+        "gh api",
+        'Related-issue lookup. The worker runs the depth\'s number of searches (quick 3, standard 5, deep 8). They are built from the description\'s keywords, its distinctive nouns, the paths and components it names and the labels it will carry, and each is `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. The hits are united by issue number, and each keeps the first search that returned it (the `Found by` column). The worker fetches the body and the numeric id of the hits in search-rank order, with a read-only `gh api repos/<R>/issues/<M>` GET each, for at most quick 15, standard 30, deep 45 hits; a hit beyond that cap is recorded as `not fetched`. It writes the fetched records (`number`, `title`, `state`, `url`, `id`, `body`) to `<D>/candidates.json`, runs `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <D>/description.md --candidates <D>/candidates.json`, and records the rows with `shortlisted: true` under `### Related issue candidates` together with the search count and the found, fetched and shortlisted counts. When every search fails, the final output says `check did not run: <reason>` and the run goes on. A lookup that found nothing is recorded as `no candidates`, and the check still counts as run. Candidates never stop the run: what to do with them is decided in Wave 1b and Wave 4.',
     ): (
         "read-only",
-        "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; it makes no write",
+        "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
     ),
     (
-        "src/superclaude/skills/sc-issue-protocol/refs/labels.md",
+        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        '4. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value, write `.dev/issues/<N>/complexity-field.json` with the body `{"issue_field_values":[{"field_id":<id>,"value":"<option name>"}]}` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`. A POST adds a value; a PUT would replace every existing value, so it is not used. A non-zero exit remembers `not set: field Complexity <value>: write failed (<first line of the gh error>)`. After a success, read the values back with `gh api repos/<R>/issues/<N>/issue-field-values`; when the value is absent, remember `not set: field Complexity <value>: not applied after create`. When `scout.md` has no such field, remember `not set: field Complexity <value>: field not found in org`, or `lookup failed` when the lookup failed; when the field has no option equal to the value, remember `option not found`.',
+        "Spawn `issue-worker-t3` with the job \"create lookup\", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search count and the body-fetch cap below) and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), looks for related issues (below) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Related issue candidates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run.",
     ): (
-        "never-worker",
-        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
+        "read-only",
+        "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
     ),
     # /sc:closeout (issue 668): every `gh pr` and `gh api` line of its two scripts. All are
     # plain reads (GET); the writes of the skill are `gh issue comment`, `gh issue close`


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: Dependents not in the touched set: none outside the test file; the table is read only by tests/skills/test_worker_contract.py (test_every_write_verb_hit_is_classified, test_classification_table_has_no_stale_entries, test_read_only_entries_are_not_gh_api_posts). The keys are the exact text of lines in src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/create.md and agents/issue-worker-t3.md (Tasks 5, 8, 9, 11), so any later wording edit to those lines needs a matching key edit (Tasks 16 to 18 edit tests only; Task 18 re-runs the file). The rewrite was done with a one-off script that imported the module, removed the 5 keys no longer present and added 8 keys for the new or rewritten lines, then ruff format. Test run: tests/skills/test_worker_contract.py 811 passed. No em or en dashes in the diff.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
