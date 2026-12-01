30abcdc31733d58557203acc1b2bde9fec4cd425
Review one task for spec compliance.

Task brief: ## Task 14: Record the superseded D11 rule in the design document

Depends on: Task 8

Edit `docs/designs/sc-issue-command.md`: rewrite the section 8 create Wave 1 paragraph (line 201 today) to the new lookup and judge rule, and mark the defaults row D11 (line 457 today) as superseded by a new row with the next unused default id (D28 today, after D27 near line 473; re-read the table before writing) whose text is the new rule: several searches, bodies read, five kinds, Duplicate never posted, one combined question, dependency write through GitHub's endpoint, depth budgets. Do not rewrite the other rows.

Acceptance criteria:
- Row D11 says it was replaced and by which id; the new row states the rule in one cell with no em dash or en dash.
- A search of `docs/designs/sc-issue-command.md` for "do not stop the run" and for "never stop the run" finds no current statement of the old rule.

AC ids:
T14.AC1: Row D11 says it was replaced and by which id; the new row states the rule in one cell with no em dash or en dash.
T14.AC2: A search of `docs/designs/sc-issue-command.md` for "do not stop the run" and for "never stop the run" finds no current statement of the old rule.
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
Start sha: 30abcdc31733d58557203acc1b2bde9fec4cd425
Diff against the start snapshot: diff --git a/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index f7c071697..77e15137b 100644
--- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -198,7 +198,7 @@ Load `refs/create.md` at the start of this mode. Files are written to `<D>` = `.
 
 **Wave 0: prerequisites.** Same repo, auth and directory steps as claim Wave 0. Write the description to `<D>/description.md`.
 
-**Wave 1: lookup (issue-worker-t3, B13).** The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the repo's issue types (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` read; a failed lookup is recorded and never stops the run), searches for possible duplicates (`gh issue list --repo <R> --state all --search "<keywords>" --json number,title,state,url --limit 10`), and writes `<D>/scout.md` (same template as claim, create section). Possible duplicates do not stop the run; they go into the body's related-issues section (default D11).
+**Wave 1: lookup (issue-worker-t3, B13).** The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the repo's issue types (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` read; a failed lookup is recorded and never stops the run), then looks for related issues. It runs several searches (quick 3, standard 5, deep 8), each `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`, unites the hits by number, reads the body and numeric id of the hits with read-only `gh api repos/<R>/issues/<M>` calls up to a cap (quick 15, standard 30, deep 45), screens them with `candidate_overlap.py` by shared distinctive terms, and writes `<D>/scout.md` (same template as claim, create section). **Wave 1b: judge.** The worker of the depth (T3 at quick, T2 at standard, T1 at deep) reads the shortlisted bodies (up to 5, 10 and 15) and writes `<D>/related-issues.md`: one ruling per candidate (Duplicate, Overlap, Related, Blocked by, Blocks or None), each backed by a quote from the new description and a quote from the existing issue. A Duplicate is never posted, an Overlap is posted with the overlap stated or commented on the existing issue, Related issues are linked in the body's related-issues section, and Blocked by and Blocks are written through GitHub's issue dependency endpoint and named in the body. The check runs at every depth (default D28).
 
 **Wave 2: settle the flags.** "All flags given" means both `--mode` and `--type` were passed. When only one was passed, the given one is kept and the missing one is chosen as in the "missing" rows (default D12).
 
@@ -454,7 +454,7 @@ Each is a **design default**: a choice made where the issue and comments are sil
 | D8 | Claim accuracy check and summary run on T2, or T1 when the T3 lookup sizes the issue complex | The issue names no tier for this step; B14's split applied |
 | D9 | Comment links to `.dev/issues/<N>/...` are repo-relative paths; the command never commits or pushes them. Consequence: on GitHub the links do not open until someone commits and pushes those files; the claim comment says so in one line, and its overview carries the key facts (effort, complexity, verdict, first next step) inline so it is useful without the links | "path links" (issue body); committing is outside the command's job |
 | D10 | `--create` drafts in `.dev/issues/draft-<timestamp>-<slug>/`, renamed to `.dev/issues/<N>/` after the issue exists | B5 needs `<number>`, which exists only after creation |
-| D11 | Possible duplicates found on create are listed in the body's related-issues section; they do not stop the run | Not specified; B1 favours posting directly |
+| D11 | Superseded by D28 (issue 963). It said possible duplicates found on create were only listed in the body's related-issues section, without stopping the run | Not specified; B1 favoured posting directly |
 | D12 | One of `--mode` / `--type` given: keep it, choose the other as in the "flag missing" row | Not specified |
 | D13 | Create, deep, all flags given: two variants (user's flags, T1's independent choice) debated with `/sc:adversarial --compare ... --depth quick` | The issue's "parallel agents each invoke `/sc:adversarial --depth quick`" needs at least two variants to compare; this is the smallest form |
 | D14 | Create asks the user one question only when the drafter found a supported contradiction of the user's own description, instruction or flag; added material and assumptions never cause a question and are kept and printed; the full body is never previewed | The issue body requires confirmation of a contradiction; B1 forbids routine previews. The two do not conflict once the prompt is limited to a supported contradiction, because added material that contradicts nothing needs no approval |
@@ -471,6 +471,7 @@ Each is a **design default**: a choice made where the issue and comments are sil
 | D25 | Every brainstorm step in `next-steps.md` passes `--models opus,sonnet` | Removes the `haiku` alias (here `glm-5.3`) from proposals, keeping brainstorm work at T1/T2 class as far as aliases allow (B14). Superseded by #384: the chains use the default models; see `docs/reference/model-aliases.md` |
 | D26 | The command file and `SKILL.md` each state in one line that, for issues filed through `/sc:issue --create`, its four templates replace the `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md` instruction of rule 10 in the distributed `CLAUDE.md`; rule 10 itself is not edited | Without that line an agent sees two conflicting instructions; editing rule 10 would break `test_claude_md_has_exactly_one_issue_rule_line` and change behaviour outside `/sc:issue` |
 | D27 | Worker read-only behaviour on GitHub and code is enforced by the agent text and by giving workers no `Edit` tool; `Bash` is not narrowed further | Workers need `gh` and `git` reads and `/sc:analyze` tool runs; the orchestrator holds every write command. A static test checks the agent files carry no `Edit` and state the rule |
+| D28 | Create checks the repo's existing issues before it posts (replaces D11). The lookup worker runs several searches (quick 3, standard 5, deep 8), reads the bodies of the hits up to a cap (15, 30, 45) and screens them by shared distinctive terms; the worker of the depth rules each shortlisted candidate (up to 5, 10, 15) as Duplicate, Overlap, Related, Blocked by, Blocks or None, each ruling backed by a quote from both texts. A Duplicate is never posted. At most one combined question per run, for a contradiction (D14), a Duplicate or an Overlap. Blocked by and Blocks are written through GitHub's issue dependency endpoint and named in the body. The check runs at every depth | Issue 963: the old search read ten titles and no bodies, so two issues with different titles and the same job (702 and 723) were both filed. Reading bodies and ruling by kind catches them |
 
 ## 19. Flags cited, verified against the real command files
 


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: Dependents not in the touched set: no test reads docs/designs/sc-issue-command.md (grep of tests/ finds only a fixture body that quotes the file name). D14 (one question only for a contradiction) is extended by the new D28 row, which names D14; D14's own row was left unchanged as the task requires. refs/create.md and SKILL.md carry the same rules and are complete (Tasks 5 to 9). Search of the design file: no occurrence of "do not stop the run" or "never stop the run"; the only remaining "possible duplicates" is the past-tense text of the superseded D11 row. Test run (tests/skills/test_issue_protocol.py, tests/commands/test_issue_command.py): 269 passed, 1 failed (test_st10 claim return contract, Task 16, expected). No em or en dashes in the added lines.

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
