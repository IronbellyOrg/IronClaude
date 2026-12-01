84b8eb6698886bd09ed7779447986dd96de6e1d8
Review one task for spec compliance.

Task brief: ## Task 5: Rewrite create Wave 1, add Wave 1b and name the judging job in the Wave 2 fallback

Depends on: Task 1, Task 3, Task 4

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`. In Wave 1 replace the single `--limit 10` search and the D11 sentence ("Possible duplicates do not stop the run ...") with the multi-search lookup of the Constraints: the depth's number of searches, the union by number, the capped read-only `gh api repos/<R>/issues/<M>` GET for body and id, `<D>/candidates.json`, the run of `scripts/candidate_overlap.py`, and the shortlist recorded in `### Related issue candidates` of `scout.md`. A failed search is recorded as `lookup failed: <reason>` and never stops the run; when every search fails the final output says `check did not run: <reason>`; a lookup that found nothing is stated as `no candidates` and the check still counts as run. Add `## Wave 1b: judge the related issues` after Wave 1: the depth's worker (quick `issue-worker-t3`, standard `issue-worker-t2`, deep `issue-worker-t1`) reads at most the depth's body budget of shortlisted candidates and writes `<D>/related-issues.md` under the five kind rules (Duplicate: the existing issue already asks for the same outcome; Overlap: part of the new issue is already covered; Related: same area, no shared work; Blocked by: the new issue cannot be done until the existing one is done; Blocks: an existing issue would depend on the new one; None), the evidence rule, the closed-candidate rule and the `unjudged` listing of the Constraints. In Wave 2, extend the T1 to T2 fallback paragraph so that it covers every `issue-worker-t1` spawn including the Wave 1b judgement, and say that a T2 fallback for the judgement puts `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` in the first lines of `related-issues.md`.

Acceptance criteria:
- `refs/create.md` no longer contains "Possible duplicates do not stop the run" or "### Possible duplicates"; Wave 1 names `candidate_overlap.py`, the three search budgets, the three body-fetch caps and the `### Related issue candidates` heading.
- `## Wave 1b` exists, names the three judging workers by depth and the three judging budgets, states the five kind rules, the evidence rule and the `unjudged` listing, and quick does not skip it.
- The Wave 2 fallback paragraph names the Wave 1b judgement and the `related-issues.md` marker line.
- Every `gh` line added carries `--repo <R>` and every `gh api` path starts with `repos/<R>/`; `test_every_gh_issue_pr_label_mention_carries_repo` passes for `create.md`; the only `orgs/` path stays the one `orgs/<owner of R>/issue-fields` GET.

AC ids:
T5.AC1: `refs/create.md` no longer contains "Possible duplicates do not stop the run" or "### Possible duplicates"; Wave 1 names `candidate_overlap.py`, the three search budgets, the three body-fetch caps and the `### Related issue candidates` heading.
T5.AC2: `## Wave 1b` exists, names the three judging workers by depth and the three judging budgets, states the five kind rules, the evidence rule and the `unjudged` listing, and quick does not skip it.
T5.AC3: The Wave 2 fallback paragraph names the Wave 1b judgement and the `related-issues.md` marker line.
T5.AC4: Every `gh` line added carries `--repo <R>` and every `gh api` path starts with `repos/<R>/`; `test_every_gh_issue_pr_label_mention_carries_repo` passes for `create.md`; the only `orgs/` path stays the one `orgs/<owner of R>/issue-fields` GET.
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
Start sha: 84b8eb6698886bd09ed7779447986dd96de6e1d8
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index 1e851b80b..65ceccfca 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -17,7 +17,24 @@ Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; ev
 
 ## Wave 1: lookup (issue-worker-t3, B13)
 
-Spawn `issue-worker-t3` with the job "create lookup", `<R>`, the description's keywords and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), searches for possible duplicates (`gh issue list --repo <R> --state all --search "<keywords>" --json number,title,state,url --limit 10`) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Possible duplicates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run. Possible duplicates do not stop the run; they go into the body's related-issues section (default D11).
+Spawn `issue-worker-t3` with the job "create lookup", `<R>`, the description's keywords and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), looks for related issues (below) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Related issue candidates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run.
+
+Related-issue lookup. The worker runs the depth's number of searches (quick 3, standard 5, deep 8). They are built from the description's keywords, its distinctive nouns, the paths and components it names and the labels it will carry, and each is `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. The hits are united by issue number, and each keeps the first search that returned it (the `Found by` column). The worker fetches the body and the numeric id of the hits in search-rank order, with a read-only `gh api repos/<R>/issues/<M>` GET each, for at most quick 15, standard 30, deep 45 hits; a hit beyond that cap is recorded as `not fetched`. It writes the fetched records (`number`, `title`, `state`, `url`, `id`, `body`) to `<D>/candidates.json`, runs `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <D>/description.md --candidates <D>/candidates.json`, and records the rows with `shortlisted: true` under `### Related issue candidates` together with the search count and the found, fetched and shortlisted counts. When every search fails, the final output says `check did not run: <reason>` and the run goes on. A lookup that found nothing is recorded as `no candidates`, and the check still counts as run. Candidates never stop the run: what to do with them is decided in Wave 1b and Wave 4.
+
+Worker returns no file or an empty one: retry once, then STOP `E-WORKER-NO-OUTPUT` naming the path.
+
+## Wave 1b: judge the related issues
+
+The check runs at every depth: quick does not skip it. The judging worker follows the depth (`quick`: `issue-worker-t3`, `standard`: `issue-worker-t2`, `deep`: `issue-worker-t1` with the T1 to T2 fallback of Wave 2). Spawn it with the job "related-issue judgement", `<R>`, `<D>` and the path `<D>/related-issues.md`. It reads the bodies of the shortlisted candidates, best score first, up to the depth's budget (quick 5, standard 10, deep 15), and writes `<D>/related-issues.md` from `templates/related-issues.md`: one ruling per judged candidate, Kind being exactly one of these:
+
+- Duplicate: the existing issue already asks for the same outcome.
+- Overlap: part of the new issue is already covered by the existing one.
+- Related: same area, no shared work.
+- Blocked by: the new issue cannot be done until the existing one is done.
+- Blocks: an existing issue would depend on the new one.
+- None: not related; it is left out of the body.
+
+Evidence rule: Duplicate, Overlap, Blocked by and Blocks need a short quote from the new description and a short quote from the existing issue. Related needs one quote naming the shared area. A ruling missing its required quotes drops to Related when it has a shared-area quote, else to None. Title similarity alone is never evidence. A closed candidate may be ruled Duplicate, and the Why cell says that it is closed. A shortlisted candidate beyond the budget is not ruled: it goes under `## Unjudged` and the final output prints `unjudged: #<M>` for it. With no shortlisted candidate the worker still writes the file, with a `None` row. The Overlap recommendation (`post with the overlap stated` or `comment on #<M> instead`, with the reason) goes under `## Recommendation`, and each Blocked by and Blocks pair under `## Dependencies`.
 
 Worker returns no file or an empty one: retry once, then STOP `E-WORKER-NO-OUTPUT` naming the path.
 
@@ -31,7 +48,7 @@ Worker returns no file or an empty one: retry once, then STOP `E-WORKER-NO-OUTPU
 | standard | `issue-worker-t2` runs a quick validation of the user's flags; differences become a pushback comment posted after the issue (Wave 5) | `issue-worker-t1` chooses |
 | deep | Two variants debated: the orchestrator writes `<D>/flags-user.md` (the user's flags) and `issue-worker-t1` writes `<D>/flags-t1.md` (an independent choice), then `Skill sc:adversarial-protocol` with `--compare <D>/flags-user.md,<D>/flags-t1.md --depth quick`; differences become the pushback comment (default D13) | `issue-worker-t1` runs `/sc:analyze` on the code the description touches, then chooses |
 
-Every `issue-worker-t1` spawn in this mode (the Wave 2 flag choices and the Wave 4 deep body) follows the T1 -> T2 fallback of `refs/tiers.md`: when `claude-gw-tier1b` is not served to this user, retry the same job once with `issue-worker-t2`, same inputs and output paths. The retry's spawn prompt tells the T2 worker to put `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` in the first lines of `flags.md` (or `flags-t1.md`) for a flag job and of `draft-notes.md` for a body job. Only a T2 fallback that is not served is STOP `E-TIER-UNAVAILABLE`; there is no alias fallback.
+Every `issue-worker-t1` spawn in this mode (the Wave 1b related-issue judgement, the Wave 2 flag choices and the Wave 4 deep body) follows the T1 -> T2 fallback of `refs/tiers.md`: when `claude-gw-tier1b` is not served to this user, retry the same job once with `issue-worker-t2`, same inputs and output paths. The retry's spawn prompt tells the T2 worker to put `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` in the first lines of `related-issues.md` for the judgement, of `flags.md` (or `flags-t1.md`) for a flag job and of `draft-notes.md` for a body job. Only a T2 fallback that is not served is STOP `E-TIER-UNAVAILABLE`; there is no alias fallback.
 
 Complexity follows depth, as the issue body pairs them (default D17): `quick` = Simple, `standard` = Medium, `deep` = Complex; the value is the option name of the Complexity field.
 


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: Dependents of the changed text that are not in this task's touched set and are changed by later tasks of the plan: SKILL.md create steps and Files table (Task 9), the worker agent files (Tasks 11 to 13), refs/tiers.md fallback text (Task 6), Wave 4 and the question rule in this same ref (Task 7), Wave 5 and refs/labels.md (Task 8), tests/skills/test_worker_contract.py WRITE_VERB_CLASSIFICATION keyed on the old Wave 1 gh api and gh issue list lines (Task 15, expected red now), tests/skills/test_issue_protocol.py (Task 16). Test run for this task: tests/skills/test_issue_protocol.py, test_issue_create_question_scenarios.py and test_issue_worker_agents.py give 343 passed and 1 failed; the one failure is test_every_named_path_exists_and_every_file_is_named, expected until Task 9 names the new script and templates in SKILL.md.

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
