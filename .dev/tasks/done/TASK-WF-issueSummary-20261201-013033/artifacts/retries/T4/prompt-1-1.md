0396e50dca356c00b97762d4e4b6c3caa5296832
Review one task for spec compliance.

Task brief: ## Task 4: Add the related-issues record and the related-comment templates

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md` (the file `<D>/related-issues.md`): a `## Rulings` table with columns `Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue` where Kind is one of Duplicate, Overlap, Related, Blocked by, Blocks or None, each evidence cell a short quote; a `## Recommendation` section (for an Overlap one line, `post with the overlap stated` or `comment on #<M> instead`, with the reason; `None` otherwise); a `## Dependencies` section listing each Blocked by and Blocks pair with the direction written out; and a `## Unjudged` section listing shortlisted candidates beyond the budget. Create `src/superclaude/skills/sc-issue-protocol/templates/related-comment.md` (the file `<D>/related-comment.md`, posted on an existing issue): a short plain-English comment saying which new work was described, what overlaps or duplicates, carrying the new details, a `Source: /sc:issue --create <slug> <8 hex>` line, and ending with `<!-- sc:issue:create-related -->`.

Acceptance criteria:
- `related-issues.md` names each of the five kinds and the word None in its table guidance, and has the four headings above; `related-comment.md` ends with the marker line.
- Both files contain no em dash or en dash and no `gh` line without `--repo`.

AC ids:
T4.AC1: `related-issues.md` names each of the five kinds and the word None in its table guidance, and has the four headings above; `related-comment.md` ends with the marker line.
T4.AC2: Both files contain no em dash or en dash and no `gh` line without `--repo`.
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
Start sha: 0396e50dca356c00b97762d4e4b6c3caa5296832
Diff against the start snapshot: === new file src/superclaude/skills/sc-issue-protocol/templates/related-issues.md (full contents) ===
# Related issues

<!-- Written by the judging worker in create Wave 1b (issue-worker-t3 at quick depth, issue-worker-t2 at standard, issue-worker-t1 at deep, with the T1 to T2 fallback). When the T2 worker handled a deep job because tier1b is not available to this user, the first lines of this file say: Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.
One row per judged candidate. Kind is exactly one of: Duplicate, Overlap, Related, Blocked by, Blocks, None (not related; use None for a candidate with no shared work, so it is left out of the body).
Duplicate: the existing issue already asks for the same outcome. Overlap: part of the new issue is already covered by the existing one. Related: same area, no shared work. Blocked by: the new issue cannot be done until the existing one is done. Blocks: an existing issue would depend on the new one.
Evidence rule: Duplicate, Overlap, Blocked by and Blocks need a short quote from the new description AND a short quote from the existing issue. Related needs one quote naming the shared area. A ruling missing its required quotes drops to Related when it has a shared-area quote, else to None. Title similarity alone is never evidence.
A closed candidate may be ruled Duplicate; say that it is closed in the Why cell. -->

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #<number> | <Duplicate \| Overlap \| Related \| Blocked by \| Blocks \| None> | <one line, and "closed" when the candidate is closed> | "<short quote>" | "<short quote>" |

## Recommendation

<!-- For an Overlap, one line: `post with the overlap stated` or `comment on #<M> instead`, with the reason. Write None when there is no Overlap. -->

None

## Dependencies

<!-- One line per Blocked by and Blocks pair, with the direction written out, for example: `Blocked by #<M>: the new issue cannot be done until #<M> is done` or `Blocks #<M>: #<M> would depend on the new issue`. Write None when there is no pair. -->

None

## Unjudged

<!-- Shortlisted candidates that were beyond the judging budget (quick 5, standard 10, deep 15), one `unjudged: #<M>` line each. Write None when every shortlisted candidate was judged. -->

None

=== new file src/superclaude/skills/sc-issue-protocol/templates/related-comment.md (full contents) ===
New work was described with `/sc:issue --create` that <duplicates | overlaps with> this issue: <one sentence naming the new work>.

What the new description adds:

<the new details taken from the description, one short paragraph or a few bullets>

What this issue already covers:

<one or two sentences>

Source: /sc:issue --create <slug> <8 hex>

<!-- sc:issue:create-related -->


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: New template files; nothing reads them yet. SKILL.md's Files table must name them and scripts/candidate_overlap.py (Task 9), so test_every_named_path_exists_and_every_file_is_named is expected to fail between Task 1 and Task 9 (the only failure of tests/skills/test_issue_protocol.py now: 218 passed, 1 failed). Create Wave 1b and Wave 5 (Tasks 5 and 8) fill and post these templates.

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
