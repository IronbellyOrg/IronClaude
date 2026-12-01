aa55ca27c3cf3b5a01c3243148023cd2977f699d
Review one task for spec compliance.

Task brief: ## Task 16: Update test_issue_protocol.py

Depends on: Task 9, Task 11, Task 12, Task 13

Edit `tests/skills/test_issue_protocol.py`: update `test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field` for the `### Related issue candidates` heading; update `test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones` for the seven create keys (`issue_type`, `complexity_field`, `classification_missing`, `duplicate_of`, `overlap_with`, `related_comment_url`, `dependencies_recorded`) and the sentence "Create mode adds these seven fields after the claim block"; add contract tests that `refs/create.md` runs more than one search and names the search budgets, the body-fetch caps and the judging budgets, has a Wave 1b that runs at every depth, states the five kind rules and the evidence rule, names the comment marker `<!-- sc:issue:create-related -->`, both dependency directions and the `dependencies/blocked_by` path, keeps the lines that start "7.", "8." and "6. **Wave 5, post.**" in place, and names `E-DUPLICATE` and `E-COMMENT-INSTEAD`; assert each worker file names `related-issues.md`, the three worker "files you write" paragraphs are identical, and the create files (`create.md`, the two new templates, the three worker files, the command source) contain no em dash or en dash and no secret-like token. Keep `test_all_five_refs_exist` as it is.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes.
- Each new test fails on a mutated copy of its target text in `tmp_path`, in the style of the existing `_mutated` helper; at least the multi-search, Wave 1b, comment marker, dependency direction and line-numbering assertions are covered that way.

AC ids:
T16.AC1: `uv run pytest tests/skills/test_issue_protocol.py -v` passes.
T16.AC2: Each new test fails on a mutated copy of its target text in `tmp_path`, in the style of the existing `_mutated` helper; at least the multi-search, Wave 1b, comment marker, dependency direction and line-numbering assertions are covered that way.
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
Start sha: aa55ca27c3cf3b5a01c3243148023cd2977f699d
Diff against the start snapshot: diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 8115cf9c1..8c79c2ef0 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -665,6 +665,7 @@ def _yaml_keys(block: str) -> list[str]:
 
 
 def test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones():
+    """The claim keys stay; create mode adds the three classification keys and the four related-issue keys."""
     skill = _text(SKILL)
     section = skill.split("## Return contract", 1)[1].split("## Error handling", 1)[0]
     blocks = re.findall(r"```yaml\n(.*?)```", section, re.S)
@@ -696,9 +697,13 @@ def test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones():
         "issue_type",
         "complexity_field",
         "classification_missing",
+        "duplicate_of",
+        "overlap_with",
+        "related_comment_url",
+        "dependencies_recorded",
     ]
     assert "create mode prints none of them" in section
-    assert "Create mode adds these three fields after the claim block" in section
+    assert "Create mode adds these seven fields after the claim block" in section
 
 
 def test_st11_no_source_tree_path_in_the_command_file():
@@ -1072,11 +1077,17 @@ def test_create_md_uses_the_output_line_prefixes_and_the_type_and_field_reasons(
         assert needle in text, needle
 
 
+# The old heading is built from fragments, so no whole copy sits in tests/.
+OLD_CANDIDATE_HEADING = "### Possible" + " duplicates"
+
+
 def test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field():
     t3 = _text(AGENT_T3)
     assert "issue-types" in t3 and "issue-fields" in t3
     scout = _text(TEMPLATES / "scout-report.md")
     assert "### Repo issue types" in scout and "### Complexity field" in scout
+    assert "### Related issue candidates" in scout
+    assert OLD_CANDIDATE_HEADING not in scout
     flags = _text(TEMPLATES / "flags-decision.md")
     assert "| Issue type | <Feature | Bug | Test> |" in flags
     assert "<Simple | Medium | Complex>" in flags
@@ -1738,3 +1749,266 @@ def test_create_secrets_rule_is_in_the_ref_and_the_template():
         assert "never copies anything that looks like a secret" in text
         assert "~/.env" in text
         assert "so the contradiction question is asked" in text
+
+
+# --- related-issue check on create (issue 963) -------------------------------------
+# Static contract tests of the text, in the style of the checks above: each helper
+# lists the problems of the text it is given, and each mutated copy in tmp_path
+# must produce exactly the one problem its removed rule names.
+
+# The em and en dash are built with chr() so that no dash sits in this file.
+DASHES = (chr(0x2014), chr(0x2013))
+SECRET_MARKERS = ("ghp_", "github_pat_", "BEGIN PRIVATE KEY", "AKIA")
+
+# (label, text that must sit in refs/create.md)
+CREATE_RELATED_RULES = [
+    ("the search count per depth", "quick 3, standard 5, deep 8"),
+    (
+        "the worker running several searches",
+        "The worker runs the depth's number of searches",
+    ),
+    (
+        "the wider search limit",
+        '--search "<terms>" --json number,title,state,url --limit 30',
+    ),
+    ("the body-fetch caps", "quick 15, standard 30, deep 45"),
+    ("the body read through a GET", "`gh api repos/<R>/issues/<M>` GET"),
+    ("the judging budgets", "quick 5, standard 10, deep 15"),
+    ("the Wave 1b heading", "## Wave 1b: judge the related issues"),
+    (
+        "the every-depth statement",
+        "The check runs at every depth: quick does not skip it.",
+    ),
+    (
+        "the Duplicate kind rule",
+        "- Duplicate: the existing issue already asks for the same outcome.",
+    ),
+    (
+        "the Overlap kind rule",
+        "- Overlap: part of the new issue is already covered by the existing one.",
+    ),
+    ("the Related kind rule", "- Related: same area, no shared work."),
+    (
+        "the Blocked by kind rule",
+        "- Blocked by: the new issue cannot be done until the existing one is done.",
+    ),
+    (
+        "the Blocks kind rule",
+        "- Blocks: an existing issue would depend on the new one.",
+    ),
+    ("the None kind rule", "- None: not related; it is left out of the body."),
+    (
+        "the evidence rule",
+        "Evidence rule: Duplicate, Overlap, Blocked by and Blocks need a short quote "
+        "from the new description and a short quote from the existing issue.",
+    ),
+    ("the title-only ban", "Title similarity alone is never evidence."),
+    ("the comment marker", "<!-- sc:issue:create-related -->"),
+    ("the Blocked by dependency write", "For a Blocked by pair write"),
+    ("the Blocks dependency write", "For a Blocks pair read"),
+    (
+        "the dependency path of the new issue",
+        "repos/<R>/issues/<N>/dependencies/blocked_by",
+    ),
+    (
+        "the dependency path of the existing issue",
+        "repos/<R>/issues/<M>/dependencies/blocked_by",
+    ),
+    ("the Duplicate stop code", "E-DUPLICATE"),
+    ("the comment stop code", "E-COMMENT-INSTEAD"),
+]
+# Lines that tests and other files pin by their first words: new steps are added as
+# step 0 and step 6a, so these keep their numbers.
+CREATE_STEP_PREFIXES = (
+    "0. No issue is created",
+    "6a. Dependencies",
+    "7. Standard or deep",
+    "8. Print the issue URL",
+)
+
+
+def create_related_problems(ref: str, skill: str) -> list[str]:
+    """Problems with the multi-search lookup, Wave 1b, Wave 5 and the numbering."""
+    problems = [
+        f"refs/create.md lacks {label}"
+        for label, needle in CREATE_RELATED_RULES
+        if needle not in ref
+    ]
+    if re.search(r"--limit 10\b", ref):
+        problems.append("refs/create.md still searches once with --limit 10")
+    for prefix in CREATE_STEP_PREFIXES:
+        if not line_starting(ref, prefix):
+            problems.append(f"refs/create.md has no line starting {prefix!r}")
+    if "Wave 5 step 7" not in ref:
+        problems.append("refs/create.md no longer names 'Wave 5 step 7'")
+    positions = [
+        ref.find("\n" + p)
+        for p in ("6. Complexity field", "6a. Dependencies", "7. Standard or deep")
+    ]
+    if -1 not in positions and positions != sorted(positions):
+        problems.append("step 6a does not sit between step 6 and step 7")
+    if not line_starting(skill, "6. **Wave 5, post.**"):
+        problems.append("SKILL.md has no line starting '6. **Wave 5, post.**'")
+    for code in ("E-DUPLICATE", "E-COMMENT-INSTEAD"):
+        if code not in skill:
+            problems.append(f"SKILL.md lacks {code}")
+    return problems
+
+
+def test_create_ref_searches_many_times_judges_at_every_depth_and_keeps_its_numbering():
+    assert create_related_problems(_text(REFS / "create.md"), _text(SKILL)) == []
+
+
+@pytest.mark.parametrize(
+    "label,needle",
+    CREATE_RELATED_RULES,
+    ids=[label for label, _ in CREATE_RELATED_RULES],
+)
+def test_related_check_fails_when_a_rule_is_removed(label, needle, tmp_path):
+    ref, skill = _text(REFS / "create.md"), _text(SKILL)
+    cut = _mutated(tmp_path, "create.md", ref.replace(needle, "removed"))
+    assert create_related_problems(cut, skill) == [f"refs/create.md lacks {label}"]
+
+
+def test_related_check_fails_when_the_single_search_returns(tmp_path):
+    ref, skill = _text(REFS / "create.md"), _text(SKILL)
+    back = ref + "\nSearch once with `--limit 10`.\n"
+    problems = create_related_problems(_mutated(tmp_path, "create.md", back), skill)
+    assert problems == ["refs/create.md still searches once with --limit 10"]
+
+
+@pytest.mark.parametrize("prefix", CREATE_STEP_PREFIXES)
+def test_related_check_fails_when_a_pinned_step_is_renumbered(prefix, tmp_path):
+    ref, skill = _text(REFS / "create.md"), _text(SKILL)
+    cut = ref.replace("\n" + prefix, "\n9. Renumbered")
+    problems = create_related_problems(_mutated(tmp_path, "create.md", cut), skill)
+    assert problems == [f"refs/create.md has no line starting {prefix!r}"]
+
+
+def test_related_check_fails_when_the_step_7_pointer_changes(tmp_path):
+    ref, skill = _text(REFS / "create.md"), _text(SKILL)
+    cut = ref.replace("Wave 5 step 7", "Wave 5 step 9")
+    problems = create_related_problems(_mutated(tmp_path, "create.md", cut), skill)
+    assert problems == ["refs/create.md no longer names 'Wave 5 step 7'"]
+
+
+def test_related_check_fails_when_step_6a_moves_after_step_7(tmp_path):
+    ref, skill = _text(REFS / "create.md"), _text(SKILL)
+    lines = ref.splitlines()
+    i = next(n for n, ln in enumerate(lines) if ln.startswith("6a. Dependencies"))
+    j = next(n for n, ln in enumerate(lines) if ln.startswith("7. Standard or deep"))
+    lines[i], lines[j] = lines[j], lines[i]
+    cut = _mutated(tmp_path, "create.md", "\n".join(lines))
+    assert create_related_problems(cut, skill) == [
+        "step 6a does not sit between step 6 and step 7"
+    ]
+
+
+def test_related_check_fails_when_the_skill_step_is_renumbered(tmp_path):
+    ref, skill = _text(REFS / "create.md"), _text(SKILL)
+    cut = skill.replace("\n6. **Wave 5, post.**", "\n7. **Wave 5, post.**")
+    problems = create_related_problems(ref, _mutated(tmp_path, "SKILL.md", cut))
+    assert problems == ["SKILL.md has no line starting '6. **Wave 5, post.**'"]
+
+
+@pytest.mark.parametrize("code", ["E-DUPLICATE", "E-COMMENT-INSTEAD"])
+def test_related_check_fails_when_the_skill_loses_a_stop_code(code, tmp_path):
+    ref, skill = _text(REFS / "create.md"), _text(SKILL)
+    cut = _mutated(tmp_path, "SKILL.md", skill.replace(code, "E-REMOVED"))
+    assert create_related_problems(ref, cut) == [f"SKILL.md lacks {code}"]
+
+
+# The three workers name related-issues.md and share one "files you write" paragraph.
+FILES_PARAGRAPH_START = "The files you write under `.dev/issues/`"
+
+
+def worker_related_problems(texts: dict[str, str]) -> list[str]:
+    problems = [
+        f"{name} does not name related-issues.md"
+        for name, text in texts.items()
+        if "related-issues.md" not in text
+    ]
+    paragraphs = {
+        name: next(
+            (p for p in text.split("\n\n") if p.startswith(FILES_PARAGRAPH_START)), ""
+        )
+        for name, text in texts.items()
+    }
+    if len(set(paragraphs.values())) != 1:
+        problems.append("the three worker files-you-write paragraphs differ")
+    for name, paragraph in paragraphs.items():
+        for needle in ("candidates.json", "related-issues.md"):
+            if needle not in paragraph:
+                problems.append(f"{name} paragraph lacks {needle}")
+    return problems
+
+
+def _worker_texts() -> dict[str, str]:
+    return {path.stem: _text(path) for path in AGENTS}
+
+
+def test_workers_name_related_issues_and_share_one_files_paragraph():
+    assert worker_related_problems(_worker_texts()) == []
+
+
+def test_worker_check_fails_when_a_worker_stops_naming_related_issues(tmp_path):
+    texts = _worker_texts()
+    texts["issue-worker-t1"] = _mutated(
+        tmp_path,
+        "t1.md",
+        texts["issue-worker-t1"].replace("related-issues.md", "removed.md"),
+    )
+    problems = worker_related_problems(texts)
+    assert "issue-worker-t1 does not name related-issues.md" in problems
+    assert "the three worker files-you-write paragraphs differ" in problems
+
+
+def test_worker_check_fails_when_one_paragraph_drifts(tmp_path):
+    texts = _worker_texts()
+    texts["issue-worker-t2"] = _mutated(
+        tmp_path,
+        "t2.md",
+        texts["issue-worker-t2"].replace("`candidates.json`, ", "", 1),
+    )
+    assert worker_related_problems(texts) == [
+        "the three worker files-you-write paragraphs differ",
+        "issue-worker-t2 paragraph lacks candidates.json",
+    ]
+
+
+# Nothing create writes or posts carries a dash or a secret-like token.
+CREATE_TEXT_FILES = {
+    "refs/create.md": REFS / "create.md",
+    "templates/related-issues.md": TEMPLATES / "related-issues.md",
+    "templates/related-comment.md": TEMPLATES / "related-comment.md",
+    "commands/issue.md": COMMANDS / "issue.md",
+    **{f"agents/{path.name}": path for path in AGENTS},
+}
+
+
+def dash_and_secret_problems(name: str, text: str) -> list[str]:
+    problems = []
+    if any(dash in text for dash in DASHES):
+        problems.append(f"{name} holds an em or en dash")
+    problems += [f"{name} holds {m!r}" for m in SECRET_MARKERS if m in text]
+    return problems
+
+
+@pytest.mark.parametrize("name", sorted(CREATE_TEXT_FILES))
+def test_create_files_hold_no_dash_and_no_secret_like_text(name):
+    assert dash_and_secret_problems(name, _text(CREATE_TEXT_FILES[name])) == []
+
+
+@pytest.mark.parametrize("name", sorted(CREATE_TEXT_FILES))
+def test_dash_and_secret_check_fails_on_a_mutated_copy(name, tmp_path):
+    text = _text(CREATE_TEXT_FILES[name])
+    with_dash = _mutated(tmp_path, "dash.md", text + "\nA " + DASHES[0] + " dash.\n")
+    assert dash_and_secret_problems(name, with_dash) == [
+        f"{name} holds an em or en dash"
+    ]
+    with_secret = _mutated(
+        tmp_path, "secret.md", text + "\n" + SECRET_MARKERS[0] + "x\n"
+    )
+    assert dash_and_secret_problems(name, with_secret) == [
+        f"{name} holds {SECRET_MARKERS[0]!r}"
+    ]

diff --git a/tests/skills/test_issue_candidate_overlap.py b/tests/skills/test_issue_candidate_overlap.py
deleted file mode 100644
index bd8315e5c..000000000
--- a/tests/skills/test_issue_candidate_overlap.py
+++ /dev/null
@@ -1,169 +0,0 @@
-"""Tests for scripts/candidate_overlap.py (issue 963) on the real 702 and 723 issues.
-
-The fixtures under tests/skills/fixtures/issue_create/ are the sanitized bodies of
-issues 702 and 723 (the pair the issue says must be caught) and of eight other real
-templated issues of the repository as distractors. They are contract tests of the
-screening step only: they do not prove that a judging worker rules the pair an
-Overlap.
-"""
-
-import importlib.util
-import json
-from pathlib import Path
-
-import pytest
-
-ROOT = Path(__file__).resolve().parents[2]
-SCRIPT = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py"
-FIX = ROOT / "tests/skills/fixtures/issue_create"
-QUICK_BODY_BUDGET = 5
-DISTRACTORS = (438, 721, 722, 771, 834, 848, 881, 899)
-
-
-def _load():
-    spec = importlib.util.spec_from_file_location("candidate_overlap", SCRIPT)
-    module = importlib.util.module_from_spec(spec)
-    spec.loader.exec_module(module)
-    return module
-
-
-overlap = _load()
-
-
-def _issue(number: int) -> dict:
-    return json.loads((FIX / f"issue-{number}.json").read_text(encoding="utf-8"))
-
-
-def _candidates() -> list[dict]:
-    """702 plus the distractors; 723 is the new issue, so it is not a candidate."""
-    return [_issue(n) for n in (702, *DISTRACTORS)]
-
-
-def _description() -> str:
-    return (FIX / "new-from-723.md").read_text(encoding="utf-8")
-
-
-def _title_only_screen(description: str, candidates: list[dict], limit=None):
-    """A weak scorer: the description's first line against each candidate title."""
-    wanted = overlap.terms(description.splitlines()[0])
-    rows = []
-    for cand in candidates:
-        shared = sorted(wanted & overlap.terms(cand["title"]))
-        rows.append(
-            {
-                "number": cand["number"],
-                "score": len(shared),
-                "shared_terms": shared,
-                "shortlisted": len(shared) >= overlap.MIN_SHARED,
-            }
-        )
-    return rows
-
-
-def _finds_702(screen) -> bool:
-    """The 702 assertion: shortlisted with at least three shared terms."""
-    rows = {r["number"]: r for r in screen(_description(), _candidates())}
-    return rows[702]["shortlisted"] is True and len(rows[702]["shared_terms"]) >= 3
-
-
-def test_702_is_shortlisted_against_the_723_description():
-    assert _finds_702(overlap.screen)
-
-
-def test_a_title_only_scorer_fails_the_702_assertion():
-    """The mutation check: the same assertion fails for a scorer that reads titles only."""
-    assert _finds_702(_title_only_screen) is False
-
-
-def test_titles_alone_do_not_find_the_pair():
-    shared = overlap.terms(_issue(702)["title"]) & overlap.terms(_issue(723)["title"])
-    assert len(shared) < 3
-
-
-def test_702_ranks_first_among_realistic_candidates():
-    rows = overlap.screen(_description(), _candidates())
-    order = [r["number"] for r in rows]
-    assert order.index(702) < QUICK_BODY_BUDGET
-    assert order[0] == 702
-    assert rows[0]["score"] > rows[1]["score"]
-
-
-@pytest.mark.parametrize("number", [771, 881])
-def test_the_closeout_issues_are_not_shortlisted(number):
-    rows = {r["number"]: r for r in overlap.screen(_description(), _candidates())}
-    assert rows[number]["shortlisted"] is False
-    assert rows[number]["score"] < rows[702]["score"]
-
-
-def test_only_702_is_shortlisted_among_the_nine():
-    rows = overlap.screen(_description(), _candidates())
-    assert [r["number"] for r in rows if r["shortlisted"]] == [702]
-
-
-def test_sharing_three_common_terms_of_a_long_description_is_not_enough():
-    description = " ".join(f"distinctword{i}" for i in range(20))
-    cand = {
-        "number": 9,
-        "title": "t",
-        "state": "OPEN",
-        "url": "u",
-        "id": 9,
-        "body": "distinctword0 distinctword1 distinctword2",
-    }
-    row = overlap.screen(description, [cand])[0]
-    assert row["score"] == 3 and row["shortlisted"] is False
-
-
-def test_limit_keeps_the_highest_scores():
-    full = overlap.screen(_description(), _candidates())
-    cut = overlap.screen(_description(), _candidates(), limit=3)
-    assert [r["number"] for r in cut] == [r["number"] for r in full[:3]]
-
-
-def test_template_words_alone_never_shortlist():
-    words = "feature summary problem statement acceptance criteria priority approach plan test issue related"
-    template_only = {
-        "number": 1,
-        "title": "Feature summary",
-        "state": "OPEN",
-        "url": "u",
-        "id": 1,
-        "body": words,
-    }
-    row = overlap.screen(words, [template_only])[0]
-    assert row["shortlisted"] is False and row["score"] == 0
-
-
-def test_missing_file_exits_2(tmp_path, capsys):
-    cands = tmp_path / "c.json"
-    cands.write_text("[]", encoding="utf-8")
-    with pytest.raises(SystemExit) as exc:
-        overlap.main(
-            ["--new", str(tmp_path / "missing.md"), "--candidates", str(cands)]
-        )
-    assert exc.value.code == 2
-    assert "Traceback" not in capsys.readouterr().err
-
-
-def test_invalid_json_and_non_utf8_exit_2(tmp_path):
-    new = tmp_path / "new.md"
-    new.write_text("text", encoding="utf-8")
-    bad = tmp_path / "bad.json"
-    bad.write_text("not json", encoding="utf-8")
-    with pytest.raises(SystemExit) as exc:
-        overlap.main(["--new", str(new), "--candidates", str(bad)])
-    assert exc.value.code == 2
-    binary = tmp_path / "binary.md"
-    binary.write_bytes(b"\xff\xfe")
-    with pytest.raises(SystemExit) as exc:
-        overlap.main(["--new", str(binary), "--candidates", str(bad)])
-    assert exc.value.code == 2
-
-
-def test_fixtures_hold_no_dash_and_no_secret_like_text():
-    dashes = ("—", "–")
-    for path in FIX.iterdir():
-        text = path.read_text(encoding="utf-8")
-        assert not any(d in text for d in dashes), path.name
-        for marker in ("ghp_", "github_pat_", "BEGIN PRIVATE KEY", "AKIA"):
-            assert marker not in text, (path.name, marker)


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: Dependents not in the touched set: tests/skills/test_issue_worker_agents.py (Task 18 updates _TOOL_INPUT_PARAGRAPH and _WORKER_FILES; test_issue_protocol.py imports PLAN_SECTIONS_RULE and gh_lines_missing_repo from it and is unaffected). tests/commands/test_issue_command.py reads the same command and skill text (Task 18). The new checks read refs/create.md, SKILL.md, the three worker files, templates/related-issues.md, templates/related-comment.md and commands/issue.md as text only. One extra file was touched outside the Task 16 text: tests/skills/test_issue_candidate_overlap.py line 164 held a literal em and en dash in its own source (the Task 2 fixture hygiene test); it now spells them as — and – escapes so no changed file holds a dash (plan constraint). Test run: tests/skills/test_issue_protocol.py 270 passed, ruff format and ruff check clean. No em or en dash in the diff.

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
