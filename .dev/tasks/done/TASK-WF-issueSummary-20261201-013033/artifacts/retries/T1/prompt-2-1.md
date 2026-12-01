2bad1fb8cfa68bec29581c2b9e3505e9a39e1fd8
Review one task for spec compliance.

Task brief: ## Task 1: Add the candidate screening script

Create `src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py`, a stdlib-only script run as `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <description file> --candidates <candidates json> [--limit N]`. The candidates file is a JSON list of objects with `number`, `title`, `state`, `url`, `id` and `body`. The script lowercases text, keeps alphanumeric words of four or more characters minus a fixed stop list, and for each candidate prints one JSON object with `number`, `score`, `shared_terms` (sorted) and `shortlisted` (true when at least three distinct terms are shared between the description and the candidate's title plus body), ordered by score descending and cut to `--limit`. The stop list holds common English words and the heading words of the issue templates (feature, summary, problem, statement, story, acceptance, criteria, priority, fix, approach, test, plan, issue, related), so template words alone never shortlist a candidate. It decides only which candidates get judged; it never assigns a kind. A one-line comment states the shortcut: term overlap, not semantic similarity, upgrade when a real miss shows up. Exit 2 with a one-line message on a missing or unreadable file or invalid JSON.

Acceptance criteria:
- Running the script on a description and a candidates file prints valid JSON with the five fields above for every candidate, ordered by score.
- A candidate with no shared distinctive term has `shortlisted: false`; a candidate whose only shared words are template heading words has `shortlisted: false`.
- A missing file or invalid JSON exits 2 without a traceback.
- The file contains no em dash, no en dash and no `src/superclaude/` text, so `test_no_source_tree_path_in_skill_files` and `test_no_brace_placeholder` still pass for it.

AC ids:
T1.AC1: Running the script on a description and a candidates file prints valid JSON with the five fields above for every candidate, ordered by score.
T1.AC2: A candidate with no shared distinctive term has `shortlisted: false`; a candidate whose only shared words are template heading words has `shortlisted: false`.
T1.AC3: A missing file or invalid JSON exits 2 without a traceback.
T1.AC4: The file contains no em dash, no en dash and no `src/superclaude/` text, so `test_no_source_tree_path_in_skill_files` and `test_no_brace_placeholder` still pass for it.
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
Start sha: 2bad1fb8cfa68bec29581c2b9e3505e9a39e1fd8
Diff against the start snapshot: === new file src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py (full contents) ===
#!/usr/bin/env python3
"""Screen the issues found by the /sc:issue --create lookup against a new description.

Standard library only. Create Wave 1 runs this script on the candidates it
fetched, so the choice of which candidates the Wave 1b judge reads is tested
code, not prose. It never assigns a kind (Duplicate, Overlap and so on): it only
says which candidates share enough distinctive words with the description to be
worth reading.

Usage:
    candidate_overlap.py --new <description file> --candidates <candidates json> [--limit N]

The candidates file is a JSON list of objects with ``number``, ``title``,
``state``, ``url``, ``id`` and ``body``. One JSON list is printed, best first,
holding for every candidate ``number``, ``score``, ``shared_terms`` (sorted) and
``shortlisted`` (true when at least three distinct terms are shared between the
description and the candidate's title plus body). ``--limit`` cuts the list.

Exit 2 with a one-line message on a missing or unreadable file or invalid JSON.

shortcut: shared distinctive terms, not semantic similarity; upgrade when a real
duplicate pair is missed by it.
"""

import argparse
import json
import re
import sys

MIN_SHARED = 3
MIN_WORD = 4

_COMMON = (
    "about above after again also another because been before being between both "
    "cannot could does done each either else even every from have having here "
    "into itself just like made make many more most much must never only other "
    "otherwise over same shall should since some such than that their them then "
    "there these they this those through under until upon used using very want "
    "were what when where whether which while will with within without would your"
)
# Heading words of the issue templates, so template text alone never shortlists.
_TEMPLATE = (
    "feature summary problem statement story proposed solution acceptance "
    "criteria priority approach plan test issue related issues affected "
    "components template fill placeholder heading known yet never invent fact "
    "write"
)
STOP = frozenset((_COMMON + " " + _TEMPLATE).split())

_WORD = re.compile(r"[a-z0-9][a-z0-9_-]*")


def terms(text: str) -> set[str]:
    """Distinctive words of a text: lower case, 4+ characters, not a stop word."""
    return {
        w
        for w in _WORD.findall(text.lower())
        if len(w) >= MIN_WORD and w not in STOP
    }


def screen(description: str, candidates: list[dict], limit: int | None = None) -> list[dict]:
    """Score every candidate against the description, best first."""
    wanted = terms(description)
    rows = []
    for cand in candidates:
        shared = sorted(wanted & terms(f"{cand.get('title', '')} {cand.get('body', '')}"))
        rows.append(
            {
                "number": cand.get("number"),
                "score": len(shared),
                "shared_terms": shared,
                "shortlisted": len(shared) >= MIN_SHARED,
            }
        )
    rows.sort(key=lambda r: (-r["score"], r["number"] if r["number"] is not None else 0))
    return rows[:limit] if limit is not None else rows


def _fail(message: str) -> None:
    print(f"candidate_overlap: {message}", file=sys.stderr)
    raise SystemExit(2)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--new", required=True, help="file holding the new description")
    parser.add_argument("--candidates", required=True, help="JSON list of candidates")
    parser.add_argument("--limit", type=int, default=None, help="keep the best N")
    args = parser.parse_args(argv)
    try:
        with open(args.new, encoding="utf-8") as handle:
            description = handle.read()
        with open(args.candidates, encoding="utf-8") as handle:
            candidates = json.load(handle)
    except UnicodeDecodeError:
        _fail("input is not valid UTF-8 text")
    except OSError as err:
        _fail(f"cannot read {err.filename or 'input'}: {err.strerror or err}")
    except json.JSONDecodeError as err:
        _fail(f"invalid JSON in {args.candidates}: {err}")
    if not isinstance(candidates, list) or not all(isinstance(c, dict) for c in candidates):
        _fail(f"{args.candidates} must hold a JSON list of objects")
    print(json.dumps(screen(description, candidates, args.limit)))
    return 0


if __name__ == "__main__":
    sys.exit(main())


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: New file; no existing caller. SKILL.md Files table must name it (test_every_named_path_exists_and_every_file_is_named); Task 9 of the plan does that, so that one test is expected to be red between Task 1 and Task 9.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T1.AC2 at=src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py:42 anchor="the heading words of the issue templates (feature, summary, problem, statement, story, acceptance, criteria, priority, fix, approach, test, plan, issue, related)" chk=n,n,n,y family=stop-list-incomplete fix=add `test` and `issue` to `_TEMPLATE` covers="The stop list holds common English words and the heading words of the issue templates": `_TEMPLATE` at lines 42-46 omits `test` and `issue`.
F1.2 ac=T1.AC3 at=src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py:96 anchor=src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py:96 chk=y,y,n,n family=unreadable-input-traceback fix=catch UnicodeDecodeError in its own branch with a fixed message: `UnicodeDecodeError` has no `.filename` or `.strerror`, so line 96 raises `AttributeError` inside the handler (traceback, exit 1 for a non-UTF-8 file).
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
