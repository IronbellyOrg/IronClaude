9fe7acee6e9711731ede1b9bea12a9ea06114eda
Review one task for spec compliance.

Task brief: ## Task 9: Align SKILL.md with the new create flow

Depends on: Task 6, Task 8

Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md`: add `templates/related-issues.md`, `templates/related-comment.md` and `scripts/candidate_overlap.py` to the Files table; in the create steps change step 2 (lookup is now multi-search) and insert a step 2a for Wave 1b without renumbering the other steps; change step 5 so its question sentence names the three triggers instead of "only for a supported contradiction"; extend step 6 (the line that starts "6. **Wave 5, post.**") with the step 0 branches, the dependency step 6a and the new outputs while keeping its start words and the "kept without approval:" literal; extend the orchestrator write list in `## Repository and GitHub call rules` with the existing-issue comment, the PATCH edit and `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>`; change the "only user prompt" bullet to the three triggers, keeping the words "never shown for approval" in the line that starts "- Posts go up directly"; extend the third create block of `## Return contract` with `duplicate_of`, `overlap_with`, `related_comment_url` and `dependencies_recorded` and reword the sentence above it to "Create mode adds these seven fields after the claim block"; add `E-DUPLICATE`, `E-COMMENT-INSTEAD` and the `not set: dependency` reason to `## Error handling`, and name the Wave 1b judgement job in its T1 to T2 fallback row; keep `Write any issue field other than Complexity.` in Will Not.

Acceptance criteria:
- `SKILL.md` stays under 500 lines (`test_skill_frontmatter_and_size`) and `test_every_named_path_exists_and_every_file_is_named` passes with the two templates and the script.
- The strings checked by `test_skill_md_states_the_create_rules_of_the_issue_type_and_field` and `test_command_and_skill_agree_on_the_new_create_boundaries` are still present.
- The three triggers read the same in step 5, the "only user prompt" bullet and Task 7's rule; the line that starts "- Posts go up directly" still says "never shown for approval".

AC ids:
T9.AC1: `SKILL.md` stays under 500 lines (`test_skill_frontmatter_and_size`) and `test_every_named_path_exists_and_every_file_is_named` passes with the two templates and the script.
T9.AC2: The strings checked by `test_skill_md_states_the_create_rules_of_the_issue_type_and_field` and `test_command_and_skill_agree_on_the_new_create_boundaries` are still present.
T9.AC3: The three triggers read the same in step 5, the "only user prompt" bullet and Task 7's rule; the line that starts "- Posts go up directly" still says "never shown for approval".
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
Start sha: 9fe7acee6e9711731ede1b9bea12a9ea06114eda
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 48f775779..408e9751b 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -26,13 +26,14 @@ For issues filed through `/sc:issue --create`, its four templates replace the `I
 | Path (skill-relative) | Loaded or used |
 |---|---|
 | `refs/claim.md` | at the start of claim mode: Waves 0-8 in detail, the effort and complexity rubric, marker handling |
-| `refs/create.md` | at the start of create mode: Waves 0-5, flag-settling table, depth-to-worker table, contradiction prompt rule, the Priority rule set and the three required plan sections |
+| `refs/create.md` | at the start of create mode: Waves 0-5 with the related-issue lookup and Wave 1b, flag-settling table, depth-to-worker table, contradiction prompt rule, the Priority rule set and the three required plan sections |
 | `refs/chains.md` | claim Wave 5: the six default next-step chains and the `/sc:recommend` goal format |
 | `refs/labels.md` | create Wave 5: the mode labels, the issue type and Complexity field rules, the output lines and the maintainer's one-time label creation lines |
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`), Wave 7 (`worktree`) and Wave 8 (`launch`): the only file that calls `orca` |
+| `scripts/candidate_overlap.py` | create Wave 1: scores the fetched candidate issues against the description and shortlists them for the Wave 1b judge; never assigns a kind |
 | `templates/scout-report.md` | `scout.md` (both modes) |
 | `templates/accuracy-check-comment.md` | `accuracy-check.md` (claim, posted) |
 | `templates/issue-summary.md` | `issue-summary.md` (claim) |
@@ -48,6 +49,8 @@ For issues filed through `/sc:issue --create`, its four templates replace the `I
 | `templates/issue-bug-complex.md` | `issue-body.md` (create, bug, deep; ends with the required Priority, Fix approach and Test plan sections) |
 | `templates/draft-notes.md` | `draft-notes.md` (create) |
 | `templates/create-review-comment.md` | `create-review.md` (create, posted when needed) |
+| `templates/related-issues.md` | `related-issues.md` (create, Wave 1b: one ruling per judged candidate) |
+| `templates/related-comment.md` | `related-comment.md` (create, posted or edited on an existing issue when the person chose to comment there) |
 
 Every output file starts as a copy of its template (stub first) and is filled in place. `clickup.json` has no template: it is the script's machine output (default D15).
 
@@ -71,9 +74,9 @@ Every spawn prompt names each exact path the job must write under `.dev/issues/`
 
 - `<R>` is the `origin` repo, printed by `uv run --no-project python "<skill base>/scripts/origin_repo.py"`. Nothing else is consulted: not `gh repo set-default`, not gh's fork-parent default, not a `--repo` flag (B10). There is no `--repo` option on the command.
 - Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule).
-- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>` and `scripts/clickup_claim.py`. Workers never write to either.
+- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.
 - `git fetch origin` is the only fetch; no other remote is added or fetched.
-- Posts go up directly (B1); the full body or comment is never shown for approval. The only user prompt is one question for a supported contradiction of the user's own description, instruction or flag, never for added material (`refs/create.md`, default D14).
+- Posts go up directly (B1); the full body or comment is never shown for approval. The only user prompt is one combined question, for a supported contradiction of the user's own description, instruction or flag, for a Duplicate ruling or for an Overlap ruling, never for added material (`refs/create.md`, default D14).
 - `.dev/issues/` is never staged or committed by this skill (default D24).
 - `CLICKUP_API_TOKEN` is never printed, echoed or inlined.
 
@@ -96,11 +99,12 @@ Load `refs/claim.md` now. `<N>` is the issue number, `<D>` = `.dev/issues/<N>/`.
 Load `refs/create.md` now. `<D>` = `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/` until the issue exists, then `.dev/issues/<N>/` (default D10).
 
 1. **Wave 0, prerequisites.** `uv run --no-project python "<skill base>/scripts/origin_repo.py"` resolves `<R>` (STOP `E-NO-ORIGIN`); `gh auth status` (else STOP `E-GH-AUTH`); create `<D>`; write `<D>/description.md` from `templates/description.md`.
-2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13): repo labels, repo issue types, the Complexity field of the organization and possible duplicates into `<D>/scout.md`.
+2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13): repo labels, repo issue types, the Complexity field of the organization and the related-issue candidates into `<D>/scout.md`: several searches (quick 3, standard 5, deep 8), the bodies of the hits fetched up to a cap, and a shortlist from `scripts/candidate_overlap.py`; the spawn passes the depth.
+2a. **Wave 1b, judge the related issues.** The depth's worker (`issue-worker-t3` at quick, `issue-worker-t2` at standard, `issue-worker-t1` at deep with the T1 to T2 fallback) reads the shortlisted bodies up to the depth's budget (quick 5, standard 10, deep 15) and writes `<D>/related-issues.md`: one ruling per candidate (Duplicate, Overlap, Related, Blocked by, Blocks or None), each backed by quotes from both texts. The check runs at every depth.
 3. **Wave 2, settle the flags** by the depth table of `refs/create.md`; complexity follows depth and the `Issue type` row follows from the mode and the area; the result goes to `<D>/flags.md` from `templates/flags-decision.md`. Deep with all flags given runs `Skill sc:adversarial-protocol` with `--compare <D>/flags-user.md,<D>/flags-t1.md --depth quick`.
 4. **Wave 3, pick the template**: mode selects feature or bug; `quick`/`standard` select the simple template, `deep` the complex one.
-5. **Wave 4, draft the body** with the depth's worker into `<D>/issue-body.md` and `<D>/draft-notes.md`. At every depth the worker fills `## Priority`, `## Fix approach` and `## Test plan` from the `/sc:analyze` pass and never writes "Not known yet" there (rules in `refs/create.md`). Ask no question when `draft-notes.md` holds only additions or nothing; ask one combined question only for a supported contradiction of the user's own description, instruction or flag.
-6. **Wave 5, post.** Load `refs/labels.md`. Apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome. A failed type or field never stops the run once the issue exists. No ClickUp call (B6).
+5. **Wave 4, draft the body** with the depth's worker into `<D>/issue-body.md` and `<D>/draft-notes.md`. At every depth the worker fills `## Priority`, `## Fix approach` and `## Test plan` from the `/sc:analyze` pass and never writes "Not known yet" there (rules in `refs/create.md`). Ask no question when `draft-notes.md` holds only additions or nothing and `related-issues.md` holds no Duplicate or Overlap ruling; ask one combined question only for a supported contradiction of the user's own description, instruction or flag, a Duplicate ruling or an Overlap ruling.
+6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); record each Blocked by and Blocks pair with the dependency POSTs of step 6a (`refs/create.md`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome, the `related:`, `dependency recorded:`, `unjudged:` and `check did not run:` lines. A failed type, field or dependency never stops the run once the issue exists. No ClickUp call (B6).
 
 ## Return contract
 
@@ -139,12 +143,16 @@ For `--pipeline none` no worktree is created: `worktree_status` is `not_requeste
 
 Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
 
-Create mode adds these three fields after the claim block (claim mode prints none of them; on a STOP the fields that do not apply are `null`):
+Create mode adds these seven fields after the claim block (claim mode prints none of them; on a STOP the fields that do not apply are `null`):
 
 ```yaml
 issue_type: <name of the issue type read back from the issue, or null>
 complexity_field: <option name read back from the issue, or null>
 classification_missing: [<each "not set" line without its prefix>, ...]
+duplicate_of: [<issue numbers of the Duplicate rulings, or empty>]
+overlap_with: [<issue numbers of the Overlap rulings, or empty>]
+related_comment_url: <url of the related comment posted or edited on an existing issue, or null>
+dependencies_recorded: [<each recorded pair as "#<N> blocked by #<M>", or empty>]
 ```
 
 On a STOP, also print the STOP code and its message.
@@ -165,7 +173,7 @@ On a STOP, also print the STOP code and its message.
 | Number or URL is a pull request | STOP `E-NOT-AN-ISSUE` |
 | An open GitHub "blocked by" issue (Wave 2 blocker check) | STOP `E-BLOCKED` naming each open blocker by number and link, no writes |
 | The "blocked by" list cannot be read (Wave 2 blocker check) | Continue as today; the final output says `Blocker check: could not run (<reason>)` |
-| `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user | Retry the same job once with `issue-worker-t2` (T1 -> T2 fallback); the T2 file says `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` and the accuracy-check comment and `issue-summary.md` (claim) or `flags.md` or `draft-notes.md` (create) show it |
+| `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user | Retry the same job once with `issue-worker-t2` (T1 -> T2 fallback); the T2 file says `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` and the accuracy-check comment and `issue-summary.md` (claim) or `related-issues.md`, `flags.md` or `draft-notes.md` (create) show it |
 | `issue-worker-t3` or `issue-worker-t2` spawn fails because its picker ID is not served, or the T2 fallback run is not served | STOP `E-TIER-UNAVAILABLE` naming the agent file and picker ID; no alias fallback |
 | Worker returns no file, or an empty one | Retry that worker once; then STOP `E-WORKER-NO-OUTPUT` with the path expected |
 | `gh issue edit <N> --repo <R> --add-assignee @me` fails | STOP `E-ASSIGN-FAILED` before ClickUp and before any comment |
@@ -176,6 +184,9 @@ On a STOP, also print the STOP code and its message.
 | The mode label is missing in the repo | Skip it; list it as `not applied: label missing in repo: <name>` in the final output |
 | The wanted issue type is missing in the repo, the lookup failed, or the type is not applied after create | Create the issue without `--type` or keep it as created; continue and list `not set: issue type <name>: <reason>` in the final output |
 | The Complexity field or its option is missing, the lookup failed, the POST fails or the value is not applied after create | Keep the issue; continue and list `not set: field Complexity <value>: <reason>` in the final output |
+| A Duplicate ruling and a stop (chosen, or nobody to answer) | STOP `E-DUPLICATE`; nothing is posted and no issue is created |
+| The chosen "comment on #<M> instead" | The related comment is posted or edited on #<M>, no issue is created, STOP `E-COMMENT-INSTEAD`; a comment that fails to post is STOP `E-POST-FAILED` |
+| A Blocked by or Blocks write is refused, not supported or not applied after create | Keep the issue; continue and list `not set: dependency <blocked-by or blocks> #<M>: <reason>` in the final output; the pair stays named in the body |
 | codegraph or auggie unavailable for `/sc:analyze` | The worker continues on Grep, Glob and Read and records it in its file |
 
 ## Will


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: Dependents not in the touched set, changed by later tasks of the plan: the command source issue.md and docs/user-guide/commands.md (Task 10), the three worker agent files (Tasks 11 to 13), tests/skills/test_worker_contract.py WRITE_VERB_CLASSIFICATION keyed on old SKILL.md lines (Task 15, expected red), tests/skills/test_issue_protocol.py test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones, which pins exactly three create keys and the sentence 'these three fields' and which Task 16 updates (it is red now, expected; it is the only failure of test_issue_protocol.py, test_issue_create_question_scenarios.py, test_issue_worker_agents.py and tests/commands/test_issue_command.py: 394 passed, 1 failed). The Files-table test test_every_named_path_exists_and_every_file_is_named now passes, and SKILL.md is 210 lines (limit 500).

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
