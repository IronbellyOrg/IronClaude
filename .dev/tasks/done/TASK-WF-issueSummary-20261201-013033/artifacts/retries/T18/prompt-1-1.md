bec8fdec24298290abeaa5683e04534dcdb4ba88
Review one task for spec compliance.

Task brief: ## Task 18: Update the worker-agent and command tests, sync the mirrors and run the gates

Depends on: Task 10, Task 15, Task 16, Task 17

Edit `tests/skills/test_issue_worker_agents.py`: update `_TOOL_INPUT_PARAGRAPH` and `_WORKER_FILES` to the new "files you write" list of Tasks 11 to 13 so `test_worker_states_its_files_are_tool_inputs` and `test_tool_input_check_fails_on_pre_fix_text` use it, and make the write-boundary and `--repo` tests cover the new jobs. Edit `tests/commands/test_issue_command.py`: make `test_command_and_skill_agree_on_the_create_question` require the three triggers and the extended Outputs row (`related-issues.md`, `related-comment.md`, `create-review.md`); extend `test_agreement_check_fails_when_the_create_row_loses_a_file` to the new row entries; update `test_agreement_check_fails_when_the_contradiction_exception_is_removed` so its exact-equality assertion expects the trigger problem as well as the removed exception, or keep the trigger check outside `agreement_problems`. Then run `make sync-dev` to regenerate the project mirrors and run the full gates.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py -v` passes.
- After `make sync-dev`, `make verify-sync` passes, `make lint` passes, and the full `uv run pytest` run passes with no failure that is not already failing on `origin/integration` (a failure that exists there is reported, not fixed).
- A search of `src/`, `tests/` and `docs/designs/` finds no file that still names `### Possible duplicates` or states that possible duplicates do not stop the run as a current rule.
- `git status --short` shows no path under `.claude/` staged, none of `.dev/issues/` staged, and every changed file under `src/`, `tests/`, `docs/designs/` and `docs/user-guide/` is listed in this plan.

AC ids:
T18.AC1: `uv run pytest tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py -v` passes.
T18.AC2: After `make sync-dev`, `make verify-sync` passes, `make lint` passes, and the full `uv run pytest` run passes with no failure that is not already failing on `origin/integration` (a failure that exists there is reported, not fixed).
T18.AC3: A search of `src/`, `tests/` and `docs/designs/` finds no file that still names `### Possible duplicates` or states that possible duplicates do not stop the run as a current rule.
T18.AC4: `git status --short` shows no path under `.claude/` staged, none of `.dev/issues/` staged, and every changed file under `src/`, `tests/`, `docs/designs/` and `docs/user-guide/` is listed in this plan.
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
Start sha: bec8fdec24298290abeaa5683e04534dcdb4ba88
Diff against the start snapshot: diff --git a/tests/skills/test_issue_worker_agents.py b/tests/skills/test_issue_worker_agents.py
index 4a44866cf..0d9c2b147 100644
--- a/tests/skills/test_issue_worker_agents.py
+++ b/tests/skills/test_issue_worker_agents.py
@@ -237,7 +237,8 @@ def test_scan_helper_flags_mentions_without_repo(text, missing):
 SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol/SKILL.md"
 _TOOL_INPUT_HEADING = "## Your files are tool inputs, not reports"
 _TOOL_INPUT_PARAGRAPH = (
-    "The files you write under `.dev/issues/` (`scout.md`, `accuracy-check.md`, "
+    "The files you write under `.dev/issues/` (`scout.md`, `candidates.json`, "
+    "`related-issues.md`, `accuracy-check.md`, "
     "`issue-summary.md`, the reports under `analysis/` such as "
     "`analysis/analyze-<scope>.md`, `flags.md`, `flags-t1.md`, `issue-body.md`, "
     "`draft-notes.md`) are input files for the orchestrator's next tool calls "
@@ -262,6 +263,8 @@ _SPAWN_PROMPT_LINE = (
 )
 _WORKER_FILES = (
     "scout.md",
+    "candidates.json",
+    "related-issues.md",
     "accuracy-check.md",
     "issue-summary.md",
     "analysis/analyze-<scope>.md",
@@ -557,3 +560,133 @@ def test_plan_rule_check_fails_when_the_carve_out_is_removed(name, tmp_path):
     mutated.write_text(text.replace(_PLAN_CARVE_OUT, "applies to all sections"))
     problems = plan_rule_problems(mutated.read_text(encoding="utf-8"))
     assert problems == ['"No invented facts" does not carve out the plan sections']
+
+
+# --- the related-issue jobs and their read-only boundary (issue 963) ----------------
+
+_JUDGEMENT_JOB = re.compile(
+    r"^\d+\. \*\*Related-issue judgement at (?:quick|standard|deep) depth "
+    r"\(create Wave 1b\)\.\*\*"
+)
+_JUDGEMENT_BUDGET = {
+    "issue-worker-t3": "at most five",
+    "issue-worker-t2": "at most ten",
+    "issue-worker-t1": "at most fifteen",
+}
+_JUDGEMENT_NEEDLES = (
+    "`<D>/candidates.json`",
+    "`<D>/related-issues.md`",
+    "`## Unjudged`",
+    "With no shortlisted candidate still write the file",
+)
+
+
+def judgement_job_problems(name: str, text: str) -> list[str]:
+    """Problems with a worker's related-issue judgement job (create Wave 1b)."""
+    line = next((ln for ln in text.splitlines() if _JUDGEMENT_JOB.match(ln)), "")
+    if not line:
+        return ["no related-issue judgement job"]
+    needles = (_JUDGEMENT_BUDGET[name], *_JUDGEMENT_NEEDLES)
+    return [
+        f"the judgement job lacks {needle!r}"
+        for needle in needles
+        if needle not in line
+    ]
+
+
+_LOOKUP_NEEDLES = (
+    'gh issue list --repo <R> --state all --search "<terms>"',
+    "--json number,title,state,url --limit 30",
+    "quick 3, standard 5, deep 8",
+    "quick 15, standard 30, deep 45",
+    "read-only `gh api repos/<R>/issues/<M>` GET calls",
+    "candidate_overlap.py",
+    "`check did not run: <reason>`",
+)
+
+
+def t3_lookup_problems(text: str) -> list[str]:
+    """Problems with the T3 create lookup: several searches, capped read-only fetches."""
+    line = next(
+        (ln for ln in text.splitlines() if ln.startswith("2. **Create lookup")), ""
+    )
+    return [
+        f"the create lookup lacks {needle!r}"
+        for needle in _LOOKUP_NEEDLES
+        if needle not in line
+    ]
+
+
+def _agent_text(name: str) -> str:
+    return (AGENTS / f"{name}.md").read_text(encoding="utf-8")
+
+
+@pytest.mark.parametrize("name", sorted(WORKERS))
+def test_worker_has_its_related_issue_judgement_job(name):
+    assert judgement_job_problems(name, _agent_text(name)) == []
+
+
+@pytest.mark.parametrize("name", sorted(WORKERS))
+def test_judgement_check_fails_when_the_budget_or_a_rule_is_removed(name, tmp_path):
+    text = _agent_text(name)
+    for needle in (_JUDGEMENT_BUDGET[name], *_JUDGEMENT_NEEDLES):
+        assert text.count(needle) >= 1, needle
+        copy = tmp_path / f"{name}.md"
+        copy.write_text(text.replace(needle, "removed"), encoding="utf-8")
+        problems = judgement_job_problems(name, copy.read_text(encoding="utf-8"))
+        assert problems == [f"the judgement job lacks {needle!r}"]
+
+
+def test_t3_create_lookup_runs_several_capped_read_only_searches():
+    assert t3_lookup_problems(_agent_text("issue-worker-t3")) == []
+
+
+@pytest.mark.parametrize("needle", _LOOKUP_NEEDLES)
+def test_t3_lookup_check_fails_when_a_rule_is_removed(needle, tmp_path):
+    copy = tmp_path / "issue-worker-t3.md"
+    copy.write_text(
+        _agent_text("issue-worker-t3").replace(needle, "removed"), encoding="utf-8"
+    )
+    problems = t3_lookup_problems(copy.read_text(encoding="utf-8"))
+    assert problems == [f"the create lookup lacks {needle!r}"]
+
+
+_ORCHESTRATOR_ONLY = (
+    "-X POST",
+    "-X PATCH",
+    "dependencies/blocked_by",
+    "related-comment.md",
+    "gh issue comment <M>",
+)
+
+
+def orchestrator_only_leaks(text: str) -> list[str]:
+    """Write commands and files that only the orchestrator may name as its own."""
+    return [needle for needle in _ORCHESTRATOR_ONLY if needle in text]
+
+
+@pytest.mark.parametrize("name", sorted(WORKERS))
+def test_worker_text_names_no_dependency_or_comment_write(name):
+    assert orchestrator_only_leaks(_agent_text(name)) == []
+
+
+def test_write_boundary_check_fails_on_a_worker_that_posts_a_dependency(tmp_path):
+    copy = tmp_path / "issue-worker-t2.md"
+    copy.write_text(
+        _agent_text("issue-worker-t2")
+        + "\nRun `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by`.\n",
+        encoding="utf-8",
+    )
+    leaks = orchestrator_only_leaks(copy.read_text(encoding="utf-8"))
+    assert leaks == ["-X POST", "dependencies/blocked_by"]
+
+
+def test_repo_scan_fails_on_a_judgement_job_that_drops_repo(tmp_path):
+    copy = tmp_path / "issue-worker-t1.md"
+    copy.write_text(
+        _agent_text("issue-worker-t1") + "\nRead the body with `gh issue view 5`.\n",
+        encoding="utf-8",
+    )
+    assert gh_lines_missing_repo(copy.read_text(encoding="utf-8")) == [
+        "gh issue view 5"
+    ]

diff --git a/tests/commands/test_issue_command.py b/tests/commands/test_issue_command.py
index 00c0d17a7..284a7eac9 100644
--- a/tests/commands/test_issue_command.py
+++ b/tests/commands/test_issue_command.py
@@ -286,8 +286,18 @@ CREATE_FILES = [
     "flags.md",
     "issue-body.md",
     "draft-notes.md",
+    "related-issues.md",
+    "related-comment.md",
     "create-review.md",
 ]
+# The three things that stop `--create` for one question (issue 963): the
+# contradiction, checked by the exception needle in `agreement_problems`, a
+# Duplicate and an Overlap.
+COMMAND_TRIGGERS = (
+    "when an existing issue is a Duplicate of the new one",
+    "or when one overlaps it (an Overlap)",
+)
+SKILL_TRIGGERS = ("for a Duplicate ruling", "for an Overlap ruling")
 
 
 def agreement_problems(command: str, skill: str) -> list[str]:
@@ -307,6 +317,15 @@ def agreement_problems(command: str, skill: str) -> list[str]:
     for where, text in (("the command", command), ("SKILL.md", skill)):
         if OLD_TRIGGER in text:
             problems.append(f"{where} still carries the old broad trigger")
+    for where, text, triggers in (
+        ("the command", command, COMMAND_TRIGGERS),
+        ("SKILL.md", skill, SKILL_TRIGGERS),
+    ):
+        problems += [
+            f"{where} lacks the trigger {trigger!r}"
+            for trigger in triggers
+            if trigger not in text
+        ]
     row = next((ln for ln in command.splitlines() if ln.startswith("| create |")), "")
     problems += [
         f"the create Outputs row lacks {name}"
@@ -328,7 +347,10 @@ def test_agreement_check_fails_when_the_contradiction_exception_is_removed(tmp_p
     problems = agreement_problems(
         copy.read_text(encoding="utf-8"), SKILL.read_text(encoding="utf-8")
     )
-    assert problems == ["the command lacks the contradiction exception"]
+    assert problems == [
+        "the command lacks the contradiction exception",
+        *[f"the command lacks the trigger {t!r}" for t in COMMAND_TRIGGERS],
+    ]
 
 
 def test_agreement_check_fails_when_the_old_trigger_returns(tmp_path):
@@ -347,3 +369,31 @@ def test_agreement_check_fails_when_the_create_row_loses_a_file(tmp_path):
         copy.read_text(encoding="utf-8"), SKILL.read_text(encoding="utf-8")
     )
     assert problems == ["the create Outputs row lacks create-review.md"]
+
+
+@pytest.mark.parametrize("name", ["related-issues.md", "related-comment.md"])
+def test_agreement_check_fails_when_the_create_row_loses_a_related_file(name, tmp_path):
+    copy = tmp_path / "issue.md"
+    copy.write_text(_text().replace(f"`{name}`", "`other.md`"))
+    problems = agreement_problems(
+        copy.read_text(encoding="utf-8"), SKILL.read_text(encoding="utf-8")
+    )
+    assert problems == [f"the create Outputs row lacks {name}"]
+
+
+@pytest.mark.parametrize("trigger", COMMAND_TRIGGERS)
+def test_agreement_check_fails_when_the_command_loses_a_trigger(trigger, tmp_path):
+    copy = tmp_path / "issue.md"
+    copy.write_text(_text().replace(trigger, "removed"))
+    problems = agreement_problems(
+        copy.read_text(encoding="utf-8"), SKILL.read_text(encoding="utf-8")
+    )
+    assert problems == [f"the command lacks the trigger {trigger!r}"]
+
+
+@pytest.mark.parametrize("trigger", SKILL_TRIGGERS)
+def test_agreement_check_fails_when_the_skill_loses_a_trigger(trigger, tmp_path):
+    copy = tmp_path / "SKILL.md"
+    copy.write_text(SKILL.read_text(encoding="utf-8").replace(trigger, "removed"))
+    problems = agreement_problems(_text(), copy.read_text(encoding="utf-8"))
+    assert problems == [f"SKILL.md lacks the trigger {trigger!r}"]

diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index 3db0a04f9..1434d3845 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -19,7 +19,7 @@ Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; ev
 
 Spawn `issue-worker-t3` with the job "create lookup", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search count and the body-fetch cap below) and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), looks for related issues (below) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Related issue candidates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run.
 
-Related-issue lookup. The worker runs the depth's number of searches (quick 3, standard 5, deep 8). They are built from the description's keywords, its distinctive nouns, the paths and components it names and the labels it will carry, and each is `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. The hits are united by issue number, and each keeps the first search that returned it (the `Found by` column). The worker fetches the body and the numeric id of the hits in search-rank order, with a read-only `gh api repos/<R>/issues/<M>` GET each, for at most quick 15, standard 30, deep 45 hits; a hit beyond that cap is recorded as `not fetched`. It writes the fetched records (`number`, `title`, `state`, `url`, `id`, `body`) to `<D>/candidates.json`, runs `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <D>/description.md --candidates <D>/candidates.json`, and records the rows with `shortlisted: true` under `### Related issue candidates` together with the search count and the found, fetched and shortlisted counts. When every search fails, the final output says `check did not run: <reason>` and the run goes on. A lookup that found nothing is recorded as `no candidates`, and the check still counts as run. Candidates never stop the run: what to do with them is decided in Wave 1b and Wave 4.
+Related-issue lookup. The worker runs the depth's number of searches (quick 3, standard 5, deep 8). They are built from the description's keywords, its distinctive nouns, the paths and components it names and the labels it will carry, and each is `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. The hits are united by issue number, and each keeps the first search that returned it (the `Found by` column). The worker fetches the body and the numeric id of the hits in search-rank order, with a read-only `gh api repos/<R>/issues/<M>` GET each, for at most quick 15, standard 30, deep 45 hits; a hit beyond that cap is recorded as `not fetched`. It writes the fetched records (`number`, `title`, `state`, `url`, `id`, `body`) to `<D>/candidates.json`, runs `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <D>/description.md --candidates <D>/candidates.json`, and records the rows with `shortlisted: true` under `### Related issue candidates` together with the search count and the found, fetched and shortlisted counts. When every search fails, the final output says `check did not run: <reason>` and the run goes on. A lookup that found nothing is recorded as `no candidates`, and the check still counts as run. A failed or empty lookup never stops the run; what to do with the candidates is decided in Wave 1b and Wave 4.
 
 Worker returns no file or an empty one: retry once, then STOP `E-WORKER-NO-OUTPUT` naming the path.
 

diff --git a/src/superclaude/agents/issue-worker-t3.md b/src/superclaude/agents/issue-worker-t3.md
index c4c7efdbf..5318219e9 100644
--- a/src/superclaude/agents/issue-worker-t3.md
+++ b/src/superclaude/agents/issue-worker-t3.md
@@ -20,7 +20,7 @@ The files you write under `.dev/issues/` (`scout.md`, `candidates.json`, `relate
 The orchestrator names one job, the repo `<R>` (`owner/repo`, resolved from `origin`), and the directory `<D>` under `.dev/issues/`.
 
 1. **Claim lookup (claim Wave 1).** Run `gh issue view <N> --repo <R> --json number,title,body,state,assignees,labels,comments,createdAt,url,author` and `gh api user -q .login`. List pull requests merged since `createdAt` with `gh pr list --repo <R> --state merged --search "merged:>=<createdAt date>" --limit 200 --json number,title,mergedAt,files,url`, and record whether the result reached the 200 limit. Run `git fetch origin`, then `git log --since=<createdAt> --name-only origin/<default branch>`. Find this user's earlier comments whose body contains `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->` and record each comment ID. Write `<D>/scout.md` from the claim section of the `scout-report.md` template: state, `url`, `is_pull_request` (true when `url` contains `/pull/`), assignees, current login, earlier comment IDs, merged pull requests and changed files since creation, whether that list was truncated, and a first complexity guess (`simple|medium|complex`) and type guess (`feature|bug`), each with a one-line reason.
-2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R>/issue-types` (the issue types of the repo), `gh api orgs/<owner of R>/issue-fields` (GET only; `<owner>` is the part of `<R>` before the slash; look up the field named `Complexity` and record its id, data type and option names). Then run the related-issue lookup of Wave 1 in `~/.claude/skills/sc-issue-protocol/refs/create.md` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/refs/create.md`; read the installed copy first), for the depth the orchestrator passed: that many searches (quick 3, standard 5, deep 8), each `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`; unite the hits by number; fetch the body and numeric id of the hits in search-rank order up to the cap (quick 15, standard 30, deep 45) with read-only `gh api repos/<R>/issues/<M>` GET calls, marking the rest `not fetched`; write the fetched records to `<D>/candidates.json`; run `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py --new <D>/description.md --candidates <D>/candidates.json` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py`; read the installed copy first), which only prints and writes nothing. Write `<D>/scout.md` from the create section of the `scout-report.md` template: the repo's labels, `### Repo issue types`, `### Complexity field` and `### Related issue candidates` (the shortlisted rows with the counts). A read that fails is recorded as `lookup failed: <reason>` and you continue; when every search fails write `check did not run: <reason>` in that section. Candidates never stop the run.
+2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R>/issue-types` (the issue types of the repo), `gh api orgs/<owner of R>/issue-fields` (GET only; `<owner>` is the part of `<R>` before the slash; look up the field named `Complexity` and record its id, data type and option names). Then run the related-issue lookup of Wave 1 in `~/.claude/skills/sc-issue-protocol/refs/create.md` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/refs/create.md`; read the installed copy first), for the depth the orchestrator passed: that many searches (quick 3, standard 5, deep 8), each `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`; unite the hits by number; fetch the body and numeric id of the hits in search-rank order up to the cap (quick 15, standard 30, deep 45) with read-only `gh api repos/<R>/issues/<M>` GET calls, marking the rest `not fetched`; write the fetched records to `<D>/candidates.json`; run `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py --new <D>/description.md --candidates <D>/candidates.json` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py`; read the installed copy first), which only prints and writes nothing. Write `<D>/scout.md` from the create section of the `scout-report.md` template: the repo's labels, `### Repo issue types`, `### Complexity field` and `### Related issue candidates` (the shortlisted rows with the counts). A read that fails is recorded as `lookup failed: <reason>` and you continue; when every search fails write `check did not run: <reason>` in that section. A failed or empty lookup never stops the run.
 3. **Quick-depth body (create Wave 4, depth `quick`).** Run `/sc:analyze --depth quick` on the area the description touches, then fill the template the orchestrator chose into `<D>/issue-body.md`, building the related-issues section from `<D>/related-issues.md` as Wave 4 of `refs/create.md` describes, keeping every heading and writing "Not known yet" where the description and the codebase pass give nothing. At every depth (quick, standard and deep) the worker fills `## Priority`, `## Fix approach` and `## Test plan` from its `/sc:analyze` pass; "Not known yet" is not allowed in these three sections; where the pass leaves a gap, the worker states its assumption in the section and lists it in `draft-notes.md`; every other section keeps the "Not known yet" rule. Priority is exactly one of Urgent, High, Medium or Low with a one-line reason that names a trigger of the Priority rule set in `~/.claude/skills/sc-issue-protocol/refs/create.md` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/refs/create.md`; read the installed copy first). Write `<D>/draft-notes.md` from the `draft-notes.md` template: list every addition beyond the description and every assumption (as "Assumption: <text>") under New material, and list a contradiction under Contradictions only when it fits one of the four categories of the Contradiction prompt rule in the same `refs/create.md` named above (reversed choice, dropped requirement, changed flag, user-stated fact contradicted by verified code), with the user's own words and the conflicting evidence; a line missing either belongs under New material.
 4. **Related-issue judgement at quick depth (create Wave 1b).** Read the `### Related issue candidates` section of `<D>/scout.md` and `<D>/candidates.json`. Take the shortlisted candidates, best score first, at most five, read their bodies and write `<D>/related-issues.md` from the `related-issues.md` template (the rulings, the Overlap recommendation, the Blocked by and Blocks pairs and the unjudged candidates) under the five kind rules, the evidence rule, the closed-candidate rule and the `## Unjudged` listing of Wave 1b in `~/.claude/skills/sc-issue-protocol/refs/create.md` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/refs/create.md`; read the installed copy first). With no shortlisted candidate still write the file, with a `None` row.
 

diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index d2fc1a983..8b1ac05ea 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -3377,14 +3377,6 @@ WRITE_VERB_CLASSIFICATION = {
         "never-worker",
         "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
     ),
-    (
-        "src/superclaude/agents/issue-worker-t3.md",
-        "gh api",
-        '2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R>/issue-types` (the issue types of the repo), `gh api orgs/<owner of R>/issue-fields` (GET only; `<owner>` is the part of `<R>` before the slash; look up the field named `Complexity` and record its id, data type and option names). Then run the related-issue lookup of Wave 1 in `~/.claude/skills/sc-issue-protocol/refs/create.md` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/refs/create.md`; read the installed copy first), for the depth the orchestrator passed: that many searches (quick 3, standard 5, deep 8), each `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`; unite the hits by number; fetch the body and numeric id of the hits in search-rank order up to the cap (quick 15, standard 30, deep 45) with read-only `gh api repos/<R>/issues/<M>` GET calls, marking the rest `not fetched`; write the fetched records to `<D>/candidates.json`; run `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py --new <D>/description.md --candidates <D>/candidates.json` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py`; read the installed copy first), which only prints and writes nothing. Write `<D>/scout.md` from the create section of the `scout-report.md` template: the repo\'s labels, `### Repo issue types`, `### Complexity field` and `### Related issue candidates` (the shortlisted rows with the counts). A read that fails is recorded as `lookup failed: <reason>` and you continue; when every search fails write `check did not run: <reason>` in that section. Candidates never stop the run.',
-    ): (
-        "read-only",
-        "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
-    ),
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
@@ -3428,7 +3420,15 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        'Related-issue lookup. The worker runs the depth\'s number of searches (quick 3, standard 5, deep 8). They are built from the description\'s keywords, its distinctive nouns, the paths and components it names and the labels it will carry, and each is `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. The hits are united by issue number, and each keeps the first search that returned it (the `Found by` column). The worker fetches the body and the numeric id of the hits in search-rank order, with a read-only `gh api repos/<R>/issues/<M>` GET each, for at most quick 15, standard 30, deep 45 hits; a hit beyond that cap is recorded as `not fetched`. It writes the fetched records (`number`, `title`, `state`, `url`, `id`, `body`) to `<D>/candidates.json`, runs `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <D>/description.md --candidates <D>/candidates.json`, and records the rows with `shortlisted: true` under `### Related issue candidates` together with the search count and the found, fetched and shortlisted counts. When every search fails, the final output says `check did not run: <reason>` and the run goes on. A lookup that found nothing is recorded as `no candidates`, and the check still counts as run. Candidates never stop the run: what to do with them is decided in Wave 1b and Wave 4.',
+        "Spawn `issue-worker-t3` with the job \"create lookup\", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search count and the body-fetch cap below) and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), looks for related issues (below) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Related issue candidates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run.",
+    ): (
+        "read-only",
+        "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
+    ),
+    (
+        "src/superclaude/agents/issue-worker-t3.md",
+        "gh api",
+        '2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R>/issue-types` (the issue types of the repo), `gh api orgs/<owner of R>/issue-fields` (GET only; `<owner>` is the part of `<R>` before the slash; look up the field named `Complexity` and record its id, data type and option names). Then run the related-issue lookup of Wave 1 in `~/.claude/skills/sc-issue-protocol/refs/create.md` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/refs/create.md`; read the installed copy first), for the depth the orchestrator passed: that many searches (quick 3, standard 5, deep 8), each `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`; unite the hits by number; fetch the body and numeric id of the hits in search-rank order up to the cap (quick 15, standard 30, deep 45) with read-only `gh api repos/<R>/issues/<M>` GET calls, marking the rest `not fetched`; write the fetched records to `<D>/candidates.json`; run `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py --new <D>/description.md --candidates <D>/candidates.json` (the in-checkout copy is the project `.claude/skills/sc-issue-protocol/scripts/candidate_overlap.py`; read the installed copy first), which only prints and writes nothing. Write `<D>/scout.md` from the create section of the `scout-report.md` template: the repo\'s labels, `### Repo issue types`, `### Complexity field` and `### Related issue candidates` (the shortlisted rows with the counts). A read that fails is recorded as `lookup failed: <reason>` and you continue; when every search fails write `check did not run: <reason>` in that section. A failed or empty lookup never stops the run.',
     ): (
         "read-only",
         "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
@@ -3436,7 +3436,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
         "gh api",
-        "Spawn `issue-worker-t3` with the job \"create lookup\", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search count and the body-fetch cap below) and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), looks for related issues (below) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Related issue candidates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run.",
+        'Related-issue lookup. The worker runs the depth\'s number of searches (quick 3, standard 5, deep 8). They are built from the description\'s keywords, its distinctive nouns, the paths and components it names and the labels it will carry, and each is `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. The hits are united by issue number, and each keeps the first search that returned it (the `Found by` column). The worker fetches the body and the numeric id of the hits in search-rank order, with a read-only `gh api repos/<R>/issues/<M>` GET each, for at most quick 15, standard 30, deep 45 hits; a hit beyond that cap is recorded as `not fetched`. It writes the fetched records (`number`, `title`, `state`, `url`, `id`, `body`) to `<D>/candidates.json`, runs `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <D>/description.md --candidates <D>/candidates.json`, and records the rows with `shortlisted: true` under `### Related issue candidates` together with the search count and the found, fetched and shortlisted counts. When every search fails, the final output says `check did not run: <reason>` and the run goes on. A lookup that found nothing is recorded as `no candidates`, and the check still counts as run. A failed or empty lookup never stops the run; what to do with the candidates is decided in Wave 1b and Wave 4.',
     ): (
         "read-only",
         "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: Dependents not in the touched set: the generated project copies under .claude/ were regenerated by make sync-dev (gitignored, not staged). The rewording of "Candidates never stop the run" in refs/create.md and issue-worker-t3.md (found by the repo wide search for the old rule; it could be read as saying a Duplicate never stops the run) changed the exact text that tests/skills/test_worker_contract.py keys on, so two rows of WRITE_VERB_CLASSIFICATION were refreshed with the same script as Task 15. Gates: make sync-dev ok; make verify-sync "All components in sync"; make lint "All checks passed"; uv run pytest tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py gives 155 passed. Full uv run pytest: 27832 passed, 83 skipped, 2 xfailed, 2 failed. The 2 failures are tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module; both fail with "No module named ruff" from the project venv python, in files this plan does not touch (not compared against origin/integration here; reported, not fixed). Repo search of src/, tests/, docs/designs/ and docs/user-guide/ for the old heading and the old rule sentences: no hit. The working tree status: nothing staged, no path under .claude/ or .dev/issues/ staged; every changed file under src/, tests/, docs/designs/ and docs/user-guide/ is a file this plan names.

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
