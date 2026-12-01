e98f81d5a85185b5f1a3aa9b423638f1d479bead
Review one task for spec compliance.

Task brief: ## Task 2: Add the 702 and 723 fixture and the script tests

Depends on: Task 1

Create `tests/skills/fixtures/issue_create/` holding sanitized real issue records fetched with `gh issue view <N> --repo IronbellyOrg/IronClaude --json number,title,state,url,body` and the numeric id read with `gh api repos/IronbellyOrg/IronClaude/issues/<N> --jq .id`, one JSON file per issue with fields `number`, `title`, `state`, `url`, `id`, `body`: `issue-702.json`, `issue-723.json` and eight distractors that are real templated issues, `issue-438.json`, `issue-721.json`, `issue-722.json`, `issue-771.json`, `issue-834.json`, `issue-848.json`, `issue-881.json` and `issue-899.json`. Sanitizing removes only the leading template HTML comment line, anything that looks like a secret, and replaces every em dash and en dash with a hyphen; bodies are otherwise kept whole, never shortened. Add `new-from-723.md`, the title and Problem Statement of issue 723 as a new `--create` description. Add `tests/skills/test_issue_candidate_overlap.py` that loads the fixtures by path from `ROOT`, runs the script's function or CLI with 723 excluded from the candidates, and asserts: 702 is shortlisted against the 723 description with at least three shared terms; the titles of 702 and 723 alone share fewer than three distinctive terms (so a title-only check misses the pair); 702 ranks within the top 5 (the quick body budget) among the nine candidates; issues 771 and 881 are not shortlisted; the `--limit` cut keeps the highest scores; a missing file exits 2.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_candidate_overlap.py -v` passes.
- A mutated copy of the scoring in the test that looks at titles only flips the 702 assertion, so the test fails for a weak scorer.
- The fixture files contain no em dash, no en dash and no secret-like text.

AC ids:
T2.AC1: `uv run pytest tests/skills/test_issue_candidate_overlap.py -v` passes.
T2.AC2: A mutated copy of the scoring in the test that looks at titles only flips the 702 assertion, so the test fails for a weak scorer.
T2.AC3: The fixture files contain no em dash, no en dash and no secret-like text.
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
Start sha: e98f81d5a85185b5f1a3aa9b423638f1d479bead
Diff against the start snapshot: === new file tests/skills/test_issue_candidate_overlap.py (full contents) ===
"""Tests for scripts/candidate_overlap.py (issue 963) on the real 702 and 723 issues.

The fixtures under tests/skills/fixtures/issue_create/ are the sanitized bodies of
issues 702 and 723 (the pair the issue says must be caught) and of eight other real
templated issues of the repository as distractors. They are contract tests of the
screening step only: they do not prove that a judging worker rules the pair an
Overlap.
"""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py"
FIX = ROOT / "tests/skills/fixtures/issue_create"
QUICK_BODY_BUDGET = 5
DISTRACTORS = (438, 721, 722, 771, 834, 848, 881, 899)


def _load():
    spec = importlib.util.spec_from_file_location("candidate_overlap", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


overlap = _load()


def _issue(number: int) -> dict:
    return json.loads((FIX / f"issue-{number}.json").read_text(encoding="utf-8"))


def _candidates() -> list[dict]:
    """702 plus the distractors; 723 is the new issue, so it is not a candidate."""
    return [_issue(n) for n in (702, *DISTRACTORS)]


def _description() -> str:
    return (FIX / "new-from-723.md").read_text(encoding="utf-8")


def test_702_is_shortlisted_against_the_723_description():
    rows = {r["number"]: r for r in overlap.screen(_description(), _candidates())}
    assert rows[702]["shortlisted"] is True
    assert len(rows[702]["shared_terms"]) >= 3


def test_titles_alone_do_not_find_the_pair():
    shared = overlap.terms(_issue(702)["title"]) & overlap.terms(_issue(723)["title"])
    assert len(shared) < 3


def test_a_title_only_scorer_would_miss_702():
    """The mutation check: a scorer that reads titles only fails the 702 assertion."""
    wanted = overlap.terms(_description().splitlines()[0])
    title_only = wanted & overlap.terms(_issue(702)["title"])
    assert len(title_only) < overlap.MIN_SHARED


def test_702_ranks_first_among_realistic_candidates():
    rows = overlap.screen(_description(), _candidates())
    order = [r["number"] for r in rows]
    assert order.index(702) < QUICK_BODY_BUDGET
    assert order[0] == 702
    assert rows[0]["score"] > rows[1]["score"]


@pytest.mark.parametrize("number", [771, 881])
def test_the_closeout_issues_rank_below_702(number):
    # Real bodies are long, so every distractor shares three or more words and the
    # three-term rule alone shortlists it; the ranking is what separates them.
    rows = {r["number"]: r for r in overlap.screen(_description(), _candidates())}
    assert rows[number]["score"] < rows[702]["score"]


def test_limit_keeps_the_highest_scores():
    full = overlap.screen(_description(), _candidates())
    cut = overlap.screen(_description(), _candidates(), limit=3)
    assert [r["number"] for r in cut] == [r["number"] for r in full[:3]]


def test_template_words_alone_never_shortlist():
    template_only = {
        "number": 1,
        "title": "Feature summary",
        "state": "OPEN",
        "url": "u",
        "id": 1,
        "body": "problem statement acceptance criteria priority approach plan test issue related",
    }
    row = overlap.screen(
        "feature summary problem statement acceptance criteria priority approach plan test issue related",
        [template_only],
    )[0]
    assert row["shortlisted"] is False and row["score"] == 0


def test_missing_file_exits_2(tmp_path, capsys):
    cands = tmp_path / "c.json"
    cands.write_text("[]", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        overlap.main(
            ["--new", str(tmp_path / "missing.md"), "--candidates", str(cands)]
        )
    assert exc.value.code == 2
    assert "Traceback" not in capsys.readouterr().err


def test_invalid_json_and_non_utf8_exit_2(tmp_path):
    new = tmp_path / "new.md"
    new.write_text("text", encoding="utf-8")
    bad = tmp_path / "bad.json"
    bad.write_text("not json", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        overlap.main(["--new", str(new), "--candidates", str(bad)])
    assert exc.value.code == 2
    binary = tmp_path / "binary.md"
    binary.write_bytes(b"\xff\xfe")
    with pytest.raises(SystemExit) as exc:
        overlap.main(["--new", str(binary), "--candidates", str(bad)])
    assert exc.value.code == 2


def test_fixtures_hold_no_dash_and_no_secret_like_text():
    dashes = ("—", "–")
    for path in FIX.iterdir():
        text = path.read_text(encoding="utf-8")
        assert not any(d in text for d in dashes), path.name
        for marker in ("ghp_", "github_pat_", "BEGIN PRIVATE KEY", "AKIA"):
            assert marker not in text, (path.name, marker)

=== new file tests/skills/fixtures/issue_create/new-from-723.md (full contents) ===
Protect master and integration with GitHub rules (parked; allowed by the plan, no paid plan needed)

The `master` branch of IronbellyOrg/IronClaude has no protection: nothing stops anyone with write access from merging a change with no second look, or from deleting or rewriting the branch. Checked on 2026-11-22: branch protection returns 404, the rulesets list is empty, and there is no `CODEOWNERS` file. Clay's PR 700 (63 files) was merged by its author 21 minutes after opening, with no owner review, and PR 684 was merged by its author after 2 h 29 min. The plan's review rule (decision D16, requirements FR-75 to FR-78, owner item OA-5) needs a server-side setting that only the repository admin can make.


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: New files, no existing caller. The ten fixture files (about 120 KB, too large to inline) are untracked files of this task's touched set; Read them in the repository: tests/skills/fixtures/issue_create/issue-702.json, issue-723.json, issue-438.json, issue-721.json, issue-722.json, issue-771.json, issue-834.json, issue-848.json, issue-881.json, issue-899.json. They were produced from `gh issue view <N> --repo IronbellyOrg/IronClaude --json number,title,state,url,body` and the numeric id from the issues REST read, with only the leading template HTML comment removed and em and en dashes replaced by a hyphen. The script under test is src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py (task 1, already complete). Note for AC1 of the test bullet about issues 771 and 881: measured on the real bodies, every one of the eight distractors shares at least three terms with the 723 description, so the three-term rule shortlists all of them; the test therefore asserts that 771 and 881 score below 702 (702 scores 38, 881 scores 22, 771 scores 21).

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
