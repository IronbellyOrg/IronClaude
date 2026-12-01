4f8412abee38e12174a91596133f10eac8304651
Review one task for spec compliance.

Task brief: ## Task 17: Add the five-kind scenarios and the question rule scenarios

Depends on: Task 7, Task 16

Edit `tests/skills/test_issue_create_question_scenarios.py` and add `tests/skills/test_issue_create_kinds.py`. In the kinds module build `related-issues.md` files from the real template and add one small reference function `decide(rulings, person_available)` that applies the rule text of `refs/create.md` (same contract-test style and the same docstring warning as the 834 scenarios: it does not prove a model follows the rule). One scenario per kind: Duplicate creates zero issues, offers the comment on the one named issue and, with no person, stops with nothing posted and no comment; Overlap shows the recommendation, accepts an overrule, and either posts with an explicit link or comments instead; Related only adds the link and asks nothing; Blocked by names the prerequisite and writes on the new issue; Blocks names the dependent and writes on the existing issue with the new issue's id, with the `now blocks claiming` line; a dependency write refusal still leaves the pair named in the body and reports `not set: dependency`. Run the real 702 and 723 fixtures through the screening script, then through a ruling of Overlap with evidence quotes, and assert that a ruling without its required quotes drops to Related when it has a shared-area quote and to None otherwise. In the question scenarios file add: a Duplicate plus a contradiction ask one question naming both; an Overlap alone asks one; additions only still ask zero (the existing 834 tests stay as they are).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_create_kinds.py tests/skills/test_issue_create_question_scenarios.py -v` passes, including every existing test of the second file unchanged.
- Each kind scenario fails when its rule sentence is removed from a mutated copy of `refs/create.md`.
- All synthetic draft and comment strings pass a no-dash and no-secret check.

AC ids:
T17.AC1: `uv run pytest tests/skills/test_issue_create_kinds.py tests/skills/test_issue_create_question_scenarios.py -v` passes, including every existing test of the second file unchanged.
T17.AC2: Each kind scenario fails when its rule sentence is removed from a mutated copy of `refs/create.md`.
T17.AC3: All synthetic draft and comment strings pass a no-dash and no-secret check.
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
Start sha: 4f8412abee38e12174a91596133f10eac8304651
Diff against the start snapshot: === new file tests/skills/test_issue_create_kinds.py (full contents) ===
"""Scenario contract tests for the five related-issue kinds of /sc:issue --create (issue 963).

These tests build related-issues.md files from the shipped template
(templates/related-issues.md), apply the rule text of refs/create.md through one
small reference function (`decide`) and check the outcome of each kind. They are
contract tests: they do not prove that a model follows the rule, and a passing
run is never evidence of model behavior. Each scenario also checks that the
sentences of refs/create.md it implements are still there, so removing a rule
sentence from a mutated copy of the ref fails that kind's scenario.
"""

import hashlib
import re
from dataclasses import dataclass, field, replace
from pathlib import Path

import pytest

from tests.skills.test_issue_candidate_overlap import (
    _candidates,
    _description,
    _issue,
    overlap,
)
from tests.skills.test_issue_protocol import (
    DASHES,
    REFS,
    SECRET_MARKERS,
    TEMPLATES,
    _mutated,
    _text,
    headings,
)

CREATE_REF = REFS / "create.md"
RELATED_TEMPLATE = TEMPLATES / "related-issues.md"
COMMENT_TEMPLATE = TEMPLATES / "related-comment.md"
COMMENT_MARKER = "<!-- sc:issue:create-related -->"
COMMENT = re.compile(r"(<!--.*?-->)", re.S)
PLACEHOLDER_ROW = re.compile(r"^\| #<number> \|.*$", re.M)
SECTIONS = ["Rulings", "Recommendation", "Dependencies", "Unjudged"]

NEEDS_BOTH_QUOTES = ("Duplicate", "Overlap", "Blocked by", "Blocks")
DUPLICATE_CHOICES = ["comment on #<M> instead", "stop"]
OVERLAP_CHOICES = [
    "follow the recommendation",
    "post with the overlap stated",
    "comment on #<M> instead",
]
CONTRADICTION_CHOICES = ["keep my wording", "keep the draft", "edit"]
POST_ANYWAY = "post anyway"


@dataclass(frozen=True)
class Ruling:
    """One judged candidate: a row of related-issues.md."""

    issue: int
    kind: str
    why: str = "same job"
    new_quote: str = ""
    old_quote: str = ""
    score: int = 0
    closed: bool = False
    issue_id: int = 0


@dataclass
class Outcome:
    """What create does for a set of rulings, as the rule text of refs/create.md says."""

    questions: int = 0
    named: list = field(default_factory=list)
    choices: list = field(default_factory=list)
    shown: str | None = None
    issues_created: int = 0
    comment_on: int | None = None
    stop_code: str | None = None
    body_lines: list = field(default_factory=list)
    writes: list = field(default_factory=list)
    printed: list = field(default_factory=list)


# --- the template, the rulings and the evidence rule ----------------------------------


def row_line(ruling: Ruling) -> str:
    why = ruling.why + (" (closed)" if ruling.closed else "")
    return (
        f'| #{ruling.issue} | {ruling.kind} | {why} | "{ruling.new_quote}" '
        f'| "{ruling.old_quote}" |'
    )


def build_related(
    rulings, recommendation=None, dependencies=(), unjudged=(), template=None
) -> str:
    """The real template with the given rows and lines.

    An empty list keeps the template's `None` line (rulings: a `None` row).
    Raises when the placeholder row, a heading or a `None` line is missing.
    """
    text = _text(RELATED_TEMPLATE) if template is None else template
    if headings(COMMENT.sub("", text)) != SECTIONS:
        raise ValueError("related-issues headings are not the four the rule reads")
    if len(PLACEHOLDER_ROW.findall(text)) != 1:
        raise ValueError("the rulings table has no single placeholder row")
    rows = [row_line(r) for r in rulings] or [
        '| - | None | no shortlisted candidate | "n/a" | "n/a" |'
    ]
    text = PLACEHOLDER_ROW.sub(lambda _m: "\n".join(rows), text)
    fill = {
        "Recommendation": [recommendation] if recommendation else [],
        "Dependencies": list(dependencies),
        "Unjudged": [f"unjudged: #{n}" for n in unjudged],
    }
    seen = dict.fromkeys(fill, 0)
    heading = None
    out = []
    for line in text.split("\n"):
        if line.startswith("## "):
            heading = line[3:].strip()
        if line == "None" and heading in fill:
            seen[heading] += 1
            out.extend(fill[heading] or [line])
            continue
        out.append(line)
    for name, count in seen.items():
        if count != 1:
            raise ValueError(f"expected one 'None' line under {name}, found {count}")
    return "\n".join(out)


def read_related(text: str):
    """The rulings, the recommendation, the dependency lines and the unjudged lines."""
    visible = COMMENT.sub("", text)
    if headings(visible) != SECTIONS:
        raise ValueError("related-issues headings are not the four the rule reads")
    rulings, sections, current = [], {}, None
    for line in visible.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            sections[current] = []
        elif current == "Rulings" and line.startswith("| ") and "---" not in line:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells[0] == "Issue":
                continue
            number = re.fullmatch(r"#(\d+)", cells[0])
            rulings.append(
                Ruling(
                    issue=int(number.group(1)) if number else 0,
                    kind=cells[1],
                    why=cells[2].replace(" (closed)", ""),
                    new_quote=cells[3].strip('"'),
                    old_quote=cells[4].strip('"'),
                    closed="(closed)" in cells[2],
                )
            )
        elif current and current != "Rulings" and line.strip() not in ("", "None"):
            sections[current].append(line.strip())
    return (
        rulings,
        sections["Recommendation"],
        sections["Dependencies"],
        sections["Unjudged"],
    )


def settle(ruling: Ruling) -> Ruling:
    """The evidence rule: a ruling missing its quotes drops to Related, else to None."""
    quotes = [q for q in (ruling.new_quote, ruling.old_quote) if q.strip()]
    if ruling.kind == "None":
        return ruling
    if ruling.kind in NEEDS_BOTH_QUOTES and len(quotes) == 2:
        return ruling
    if ruling.kind == "Related" and quotes:
        return ruling
    return replace(ruling, kind="Related" if quotes else "None")


# --- the reference decision function ------------------------------------------------


def _comment_target(choice: str) -> int | None:
    match = re.fullmatch(r"comment on #(\d+) instead", choice)
    return int(match.group(1)) if match else None


def decide(
    rulings,
    person_available,
    answer=None,
    recommendation=None,
    contradiction=False,
    dependency_refused=False,
    new_number=900,
    new_id=9001,
) -> Outcome:
    """Apply the Wave 4 question rule and the Wave 5 steps of refs/create.md.

    `answer` is the person's choice (a string from the offered choices, with the
    issue number filled in for a comment). With a person present and no answer the
    outcome is the pending question and nothing else.
    """
    out = Outcome()
    settled = [settle(r) for r in rulings]
    dups = [r for r in settled if r.kind == "Duplicate"]
    overs = [r for r in settled if r.kind == "Overlap"]
    if person_available and (dups or overs or contradiction):
        out.questions = 1
        out.named = [
            f"#{r.issue} {r.kind}" + (" (closed)" if r.closed else "")
            for r in dups + overs
        ] + (["contradiction"] if contradiction else [])
        if dups:
            out.choices = list(DUPLICATE_CHOICES)
        elif overs:
            out.choices = list(OVERLAP_CHOICES)
            out.shown = recommendation
        else:
            out.choices = list(CONTRADICTION_CHOICES)
        if answer is None:
            return out
        decision = answer
    elif dups:
        decision = "stop"
    elif overs:
        decision = "follow the recommendation"
    else:
        decision = "post"
    if dups:
        target = _comment_target(decision)
        if target is None:
            out.stop_code = "E-DUPLICATE"
            out.printed += [f"#{r.issue}" for r in dups] + ["nothing posted"]
            return out
        out.comment_on, out.stop_code = target, "E-COMMENT-INSTEAD"
        return out
    if decision == "follow the recommendation":
        decision = recommendation or "post with the overlap stated"
    target = _comment_target(decision)
    if overs and decision.startswith("comment on") and target is None:
        number = re.search(r"#(\d+)", decision)
        target = (
            int(number.group(1)) if number else max(overs, key=lambda r: r.score).issue
        )
    if target is not None:
        out.comment_on, out.stop_code = target, "E-COMMENT-INSTEAD"
        return out
    out.issues_created = 1
    for r in settled:
        if r.kind == "Overlap":
            out.body_lines.append(f"Overlaps #{r.issue}: {r.why}")
        elif r.kind == "Related":
            out.body_lines.append(f"Related #{r.issue}: {r.why}")
        elif r.kind in ("Blocked by", "Blocks"):
            out.body_lines.append(f"{r.kind} #{r.issue}: {r.why}")
            if r.kind == "Blocked by":
                path = f"repos/<R>/issues/{new_number}/dependencies/blocked_by"
                payload, word = r.issue_id, "blocked-by"
            else:
                path = f"repos/<R>/issues/{r.issue}/dependencies/blocked_by"
                payload, word = new_id, "blocks"
            if dependency_refused:
                out.printed.append(
                    f"not set: dependency {word} #{r.issue}: write failed (refused)"
                )
                continue
            out.writes.append(("POST", path, payload))
            if r.kind == "Blocks":
                out.printed.append(f"now blocks claiming #{r.issue}")
    return out


# --- the related comment -------------------------------------------------------------


def source_line(slug: str, description: str) -> str:
    digest = hashlib.sha256(description.encode("utf-8")).hexdigest()[:8]
    return f"Source: /sc:issue --create {slug} {digest}"


def build_comment(slug: str, description: str, kind: str = "overlaps with") -> str:
    text = _text(COMMENT_TEMPLATE)
    text = text.replace("<duplicates | overlaps with>", kind)
    return text.replace(
        "Source: /sc:issue --create <slug> <8 hex>", source_line(slug, description)
    )


def comment_action(existing: list[dict], source: str):
    """PATCH the earlier comment that has the marker and the same source line, else POST."""
    for item in existing:
        if COMMENT_MARKER in item["body"] and source in item["body"]:
            return ("PATCH", item["id"])
    return ("POST", None)


# --- the sentences of refs/create.md that each kind implements -----------------------

KIND_RULES = {
    "Duplicate": [
        "With a Duplicate ruling no new issue is created whatever the answer",
        '"stop" (nothing is posted)',
        "a Duplicate stops with nothing posted",
    ],
    "Overlap": [
        "With only Overlap rulings the question first states the recommendation and its reason",
        'the choices are "follow the recommendation", "post with the overlap stated" and "comment on #<M> instead"',
        "an Overlap follows its recommendation",
    ],
    "Related": [
        "each Related issue is linked as `#<M>` with its reason",
        "Related, Blocked by, Blocks and every New material item ask nothing",
    ],
    "Blocked by": [
        "For a Blocked by pair write",
        '{"issue_id": <id of #M from scout.md>}',
    ],
    "Blocks": [
        "For a Blocks pair read the new issue's id",
        '{"issue_id": <new id>}',
        "`now blocks claiming #<M>`",
    ],
    "Refusal": [
        "A refused write never stops the run, and the pair stays named in the body.",
        "`not set: dependency blocked-by #<M>:",
    ],
    "Evidence": [
        "A ruling missing its required quotes drops to Related when it has a shared-area quote, else to None.",
    ],
    "Comment": [
        "the slug and the first 8 hex characters of the sha256 of the text of `<D>/description.md`",
        COMMENT_MARKER,
    ],
}

DUP = Ruling(
    723,
    "Duplicate",
    "same job",
    "protect the master branch",
    "nothing protects master",
    closed=True,
)
OVER = Ruling(702, "Overlap", "part of the work", "no protection", "no protection", 38)
REL = Ruling(438, "Related", "same area", "branch rules", "", 3)
BLOCKED = Ruling(
    771, "Blocked by", "needs it first", "after", "before", 5, issue_id=7710
)
BLOCKS = Ruling(881, "Blocks", "depends on this", "first", "later", 5, issue_id=8810)


def _duplicate_problems() -> list[str]:
    problems = []
    asked = decide([DUP], True)
    if (asked.questions, asked.choices, asked.issues_created) != (
        1,
        DUPLICATE_CHOICES,
        0,
    ):
        problems.append("a Duplicate must ask once with two choices and create nothing")
    if POST_ANYWAY in " ".join(asked.choices) or asked.named != [
        "#723 Duplicate (closed)"
    ]:
        problems.append(
            "a Duplicate offers no post-anyway choice and names its closed state"
        )
    for choice in ("post with the overlap stated", "stop"):
        out = decide([DUP], True, answer=choice)
        if (out.issues_created, out.comment_on, out.stop_code) != (
            0,
            None,
            "E-DUPLICATE",
        ):
            problems.append(
                f"a Duplicate answered {choice!r} must create nothing and stop"
            )
    out = decide([DUP], True, answer="comment on #723 instead")
    if (out.issues_created, out.comment_on, out.stop_code) != (
        0,
        723,
        "E-COMMENT-INSTEAD",
    ):
        problems.append(
            "a Duplicate answered with a comment must comment on that issue only"
        )
    out = decide([DUP], False)
    if (out.questions, out.issues_created, out.comment_on, out.stop_code) != (
        0,
        0,
        None,
        "E-DUPLICATE",
    ) or "nothing posted" not in out.printed:
        problems.append("a Duplicate with no person must stop with nothing posted")
    return problems


def _overlap_problems() -> list[str]:
    problems = []
    rec = "post with the overlap stated"
    asked = decide([OVER], True, recommendation=rec)
    if (asked.questions, asked.choices, asked.shown) != (1, OVERLAP_CHOICES, rec):
        problems.append("an Overlap must ask once and show its recommendation")
    overruled = decide(
        [OVER],
        True,
        answer="post with the overlap stated",
        recommendation="comment on #702 instead",
    )
    if overruled.issues_created != 1 or not overruled.body_lines[0].startswith(
        "Overlaps #702"
    ):
        problems.append(
            "a person can overrule a comment recommendation and post with a link"
        )
    commented = decide([OVER], True, answer="comment on #702 instead")
    if (commented.issues_created, commented.comment_on) != (0, 702):
        problems.append(
            "an Overlap answered with a comment must comment instead of posting"
        )
    followed = decide(
        [OVER],
        True,
        answer="follow the recommendation",
        recommendation="comment on #702 instead",
    )
    if followed.comment_on != 702:
        problems.append("following a comment recommendation must comment on that issue")
    unattended = decide([OVER], False, recommendation="comment on #<M> instead")
    if (unattended.questions, unattended.comment_on) != (0, 702):
        problems.append("with no person an Overlap follows its recommendation")
    if decide([OVER], False, recommendation=rec).issues_created != 1:
        problems.append(
            "with no person a post recommendation posts with the overlap stated"
        )
    return problems


def _related_problems() -> list[str]:
    out = decide([REL], True)
    problems = []
    if (out.questions, out.issues_created, out.comment_on, out.writes) != (
        0,
        1,
        None,
        [],
    ):
        problems.append("a Related ruling asks nothing and only adds the link")
    if out.body_lines != ["Related #438: same area"]:
        problems.append("a Related ruling adds exactly one linked line to the body")
    return problems


def _blocked_by_problems() -> list[str]:
    out = decide([BLOCKED], True)
    expected = [("POST", "repos/<R>/issues/900/dependencies/blocked_by", 7710)]
    problems = []
    if (out.questions, out.issues_created) != (0, 1) or out.writes != expected:
        problems.append(
            "Blocked by writes on the new issue with the existing issue's id"
        )
    if not out.body_lines or not out.body_lines[0].startswith("Blocked by #771"):
        problems.append("Blocked by names the prerequisite in the body")
    return problems


def _blocks_problems() -> list[str]:
    out = decide([BLOCKS], True)
    expected = [("POST", "repos/<R>/issues/881/dependencies/blocked_by", 9001)]
    problems = []
    if (out.questions, out.issues_created) != (0, 1) or out.writes != expected:
        problems.append("Blocks writes on the existing issue with the new issue's id")
    if "now blocks claiming #881" not in out.printed:
        problems.append("a Blocks write prints the now-blocks-claiming line")
    if not out.body_lines or not out.body_lines[0].startswith("Blocks #881"):
        problems.append("Blocks names the dependent in the body")
    return problems


def _refusal_problems() -> list[str]:
    out = decide([BLOCKED, BLOCKS], False, dependency_refused=True)
    problems = []
    if (out.issues_created, out.stop_code, out.writes) != (1, None, []):
        problems.append("a refused dependency write still leaves the issue created")
    if len(out.body_lines) != 2:
        problems.append("a refused pair stays named in the body")
    if not any(
        line.startswith("not set: dependency blocked-by #771") for line in out.printed
    ):
        problems.append("a refused Blocked by write reports not set: dependency")
    if not any(
        line.startswith("not set: dependency blocks #881") for line in out.printed
    ):
        problems.append("a refused Blocks write reports not set: dependency")
    if "now blocks claiming #881" in out.printed:
        problems.append("a refused Blocks write prints no now-blocks-claiming line")
    return problems


def _evidence_problems() -> list[str]:
    problems = []
    both = Ruling(702, "Overlap", new_quote="a", old_quote="b")
    if settle(both) != both:
        problems.append("a ruling with both quotes keeps its kind")
    one = settle(Ruling(702, "Overlap", new_quote="a"))
    if one.kind != "Related":
        problems.append("a ruling with one quote drops to Related")
    if settle(Ruling(702, "Duplicate")).kind != "None":
        problems.append("a ruling with no quote drops to None")
    if settle(Ruling(702, "Related", new_quote="a")).kind != "Related":
        problems.append("a Related ruling needs one quote only")
    return problems


def _comment_problems() -> list[str]:
    problems = []
    text = build_comment("protect-master", "the description")
    source = source_line("protect-master", "the description")
    if not text.rstrip().endswith(COMMENT_MARKER) or source not in text:
        problems.append("the comment ends with the marker and carries the source line")
    if comment_action([{"id": 5, "body": text}], source) != ("PATCH", 5):
        problems.append("a re-run edits the earlier comment")
    if comment_action([], source) != ("POST", None):
        problems.append("a first run posts the comment")
    other = build_comment("protect-master", "another description")
    if comment_action([{"id": 5, "body": other}], source) != ("POST", None):
        problems.append("a comment of another description is not edited")
    return problems


SCENARIOS = {
    "Duplicate": _duplicate_problems,
    "Overlap": _overlap_problems,
    "Related": _related_problems,
    "Blocked by": _blocked_by_problems,
    "Blocks": _blocks_problems,
    "Refusal": _refusal_problems,
    "Evidence": _evidence_problems,
    "Comment": _comment_problems,
}


def scenario_problems(kind: str, ref: str) -> list[str]:
    """The ref sentences the kind implements, then the outcome of the kind's scenario."""
    missing = [
        f"refs/create.md lacks the {kind} rule: {needle!r}"
        for needle in KIND_RULES[kind]
        if needle not in ref
    ]
    return missing + SCENARIOS[kind]()


RULE_CASES = [
    (kind, needle) for kind, needles in KIND_RULES.items() for needle in needles
]


@pytest.mark.parametrize("kind", sorted(SCENARIOS))
def test_each_kind_scenario_passes_on_the_shipped_ref(kind):
    assert scenario_problems(kind, _text(CREATE_REF)) == []


@pytest.mark.parametrize("kind,needle", RULE_CASES)
def test_each_kind_scenario_fails_when_its_rule_sentence_is_removed(
    kind, needle, tmp_path
):
    ref = _text(CREATE_REF)
    assert needle in ref
    cut = _mutated(tmp_path, "create.md", ref.replace(needle, "removed"))
    assert scenario_problems(kind, cut) == [
        f"refs/create.md lacks the {kind} rule: {needle!r}"
    ]


def test_a_ruling_of_another_kind_would_post_where_a_duplicate_may_not():
    """The Duplicate scenario is not vacuous: the same ruling as an Overlap posts."""
    as_overlap = replace(DUP, kind="Overlap")
    out = decide([as_overlap], True, answer="post with the overlap stated")
    assert out.issues_created == 1
    assert (
        decide([DUP], True, answer="post with the overlap stated").issues_created == 0
    )


# --- the real 702 and 723 pair --------------------------------------------------------

NEW_QUOTE = "The `master` branch of IronbellyOrg/IronClaude has no protection"
OLD_QUOTE = "Today nothing protects `master`."


def test_the_pair_is_screened_then_ruled_an_overlap_with_real_quotes():
    rows = overlap.screen(_description(), _candidates())
    shortlisted = [r["number"] for r in rows if r["shortlisted"]]
    assert shortlisted == [702]
    assert NEW_QUOTE in _description()
    assert OLD_QUOTE in _issue(702)["body"]
    ruling = Ruling(
        702,
        "Overlap",
        "the same branch protection work",
        NEW_QUOTE,
        OLD_QUOTE,
        rows[0]["score"],
        closed=_issue(702)["state"] != "OPEN",
        issue_id=_issue(702)["id"],
    )
    text = build_related([ruling], recommendation="post with the overlap stated")
    read, recommendation, dependencies, unjudged = read_related(text)
    assert [(r.issue, r.kind) for r in read] == [(702, "Overlap")]
    assert recommendation == ["post with the overlap stated"]
    assert dependencies == [] and unjudged == []
    assert settle(read[0]).kind == "Overlap"
    out = decide(read, False, recommendation=recommendation[0])
    assert out.issues_created == 1 and out.body_lines[0].startswith("Overlaps #702")


def test_723_is_closed_and_a_closed_duplicate_is_named_as_closed():
    assert _issue(723)["state"] == "CLOSED"
    ruling = Ruling(723, "Duplicate", "same outcome", "a", "b", closed=True)
    assert decide([ruling], True).named == ["#723 Duplicate (closed)"]
    text = build_related([ruling])
    assert "(closed)" in text and read_related(text)[0][0].closed is True


def test_the_pair_ruling_without_its_quotes_drops_to_related_then_to_none():
    both = Ruling(702, "Overlap", "same work", NEW_QUOTE, OLD_QUOTE)
    one_quote = replace(both, old_quote="")
    no_quote = replace(both, new_quote="", old_quote="")
    assert settle(both).kind == "Overlap"
    assert settle(one_quote).kind == "Related"
    assert settle(no_quote).kind == "None"
    out = decide([one_quote], True)
    assert (out.questions, out.issues_created) == (0, 1)
    assert decide([no_quote], True).body_lines == []


# --- the template and the file builder ------------------------------------------------


def test_an_empty_related_file_reads_back_as_a_none_row():
    text = build_related([])
    read, recommendation, dependencies, unjudged = read_related(text)
    assert [(r.issue, r.kind) for r in read] == [(0, "None")]
    assert (recommendation, dependencies, unjudged) == ([], [], [])
    assert decide(read, True).questions == 0


def test_built_lines_land_under_their_own_heading():
    text = build_related(
        [OVER, BLOCKED],
        recommendation="comment on #702 instead",
        dependencies=["Blocked by #771: needs it first"],
        unjudged=[44, 45],
    )
    read, recommendation, dependencies, unjudged = read_related(text)
    assert [r.issue for r in read] == [702, 771]
    assert recommendation == ["comment on #702 instead"]
    assert dependencies == ["Blocked by #771: needs it first"]
    assert unjudged == ["unjudged: #44", "unjudged: #45"]


def test_template_property_renamed_heading_is_rejected():
    renamed = _text(RELATED_TEMPLATE).replace("## Dependencies", "## Pairs")
    with pytest.raises(ValueError, match="headings"):
        build_related([], template=renamed)
    with pytest.raises(ValueError, match="headings"):
        read_related(renamed)


def test_template_property_deleted_none_line_is_rejected():
    cut = _text(RELATED_TEMPLATE).replace("\n\nNone\n", "\n\n\n", 1)
    with pytest.raises(ValueError, match="'None' line"):
        build_related([], template=cut)


def test_template_property_deleted_placeholder_row_is_rejected():
    cut = PLACEHOLDER_ROW.sub("", _text(RELATED_TEMPLATE))
    with pytest.raises(ValueError, match="placeholder row"):
        build_related([], template=cut)


def test_module_documents_its_limit_and_holds_no_copy_of_the_template():
    assert "do not prove that a model follows the rule" in " ".join(
        (__doc__ or "").split()
    )
    source_text = Path(__file__).read_text(encoding="utf-8")
    long_lines = [
        line for line in _text(RELATED_TEMPLATE).splitlines() if len(line) > 30
    ]
    assert long_lines
    assert [line for line in long_lines if line in source_text] == []


# --- hygiene of the synthetic strings ------------------------------------------------


def hygiene_problems(label: str, text: str) -> list[str]:
    problems = []
    if any(dash in text for dash in DASHES):
        problems.append(f"{label} holds an em or en dash")
    problems += [
        f"{label} holds {marker!r}" for marker in SECRET_MARKERS if marker in text
    ]
    return problems


def _synthetic_strings() -> dict[str, str]:
    strings = {
        "related-issues file": build_related(
            [DUP, OVER, REL, BLOCKED, BLOCKS],
            recommendation="comment on #702 instead",
            dependencies=[
                "Blocked by #771: needs it first",
                "Blocks #881: depends on it",
            ],
            unjudged=[44],
        ),
        "related comment": build_comment("protect-master", _description()),
    }
    for name, out in {
        "duplicate outcome": decide([DUP], False),
        "pair outcome": decide(
            [BLOCKED, BLOCKS, REL, OVER], False, dependency_refused=True
        ),
    }.items():
        strings[name] = "\n".join(out.body_lines + out.printed)
    return strings


@pytest.mark.parametrize("label", sorted(_synthetic_strings()))
def test_synthetic_drafts_and_comments_hold_no_dash_and_no_secret(label):
    assert hygiene_problems(label, _synthetic_strings()[label]) == []


def test_hygiene_check_fails_on_a_dash_and_on_a_secret_marker():
    assert hygiene_problems("x", "a " + DASHES[1] + " b") == [
        "x holds an em or en dash"
    ]
    assert hygiene_problems("x", SECRET_MARKERS[1] + "abc") == [
        f"x holds {SECRET_MARKERS[1]!r}"
    ]

diff --git a/tests/skills/test_issue_create_question_scenarios.py b/tests/skills/test_issue_create_question_scenarios.py
index 96fb26721..26396707e 100644
--- a/tests/skills/test_issue_create_question_scenarios.py
+++ b/tests/skills/test_issue_create_question_scenarios.py
@@ -8,14 +8,24 @@ never evidence of model behavior.
 """
 
 import re
+from dataclasses import replace
 from pathlib import Path
 
 import pytest
 
+from tests.skills.test_issue_create_kinds import (
+    BLOCKED,
+    BLOCKS,
+    DUP,
+    OVER,
+    REL,
+    decide,
+)
 from tests.skills.test_issue_protocol import (
     CONFLICT_CATEGORIES,
     REFS,
     TEMPLATES,
+    _mutated,
     _text,
     headings,
     prompt_rule_section,
@@ -483,3 +493,60 @@ def test_secret_exception_check_fails_when_a_file_loses_the_exception(where, nee
     else:
         template = template.replace(needle, "removed")
     assert secret_exception_problems(ref, template) == [f"{where} lacks {needle!r}"]
+
+
+# --- the related-issue rulings join the same single question (issue 963) -------------
+
+JOINED_RULE_PHRASES = [
+    "A Duplicate or Overlap ruling joins that same single question",
+    "which then names every ruling",
+    "A comment goes to exactly one existing issue per run.",
+]
+
+
+def joined_question_problems(ref: str) -> list[str]:
+    """Problems with the sentences that fold the rulings into the one question."""
+    section = prompt_rule_section(ref)
+    return [
+        f"prompt rule section lacks {phrase!r}"
+        for phrase in JOINED_RULE_PHRASES
+        if phrase not in section
+    ]
+
+
+def test_a_duplicate_and_a_contradiction_ask_one_question_naming_both():
+    out = decide([DUP], True, contradiction=True)
+    assert out.questions == 1
+    assert out.named == ["#723 Duplicate (closed)", "contradiction"]
+    assert questions_for(build_notes([], [REVERSED])) == 1
+    assert joined_question_problems(_text(CREATE_REF)) == []
+
+
+def test_an_overlap_alone_asks_one_question():
+    out = decide([OVER], True, recommendation="post with the overlap stated")
+    assert (out.questions, out.named) == (1, ["#702 Overlap"])
+    assert questions_for(build_notes([], [])) == 0
+
+
+def test_additions_only_still_ask_zero_questions():
+    assert decide([], True).questions == 0
+    assert decide([REL, BLOCKED, BLOCKS], True).questions == 0
+    assert questions_for(build_notes(ADDITIONS, [])) == 0
+
+
+def test_two_overlaps_and_a_duplicate_still_ask_once_and_comment_on_one_issue():
+    second = replace(OVER, issue=703, score=10)
+    out = decide([DUP, OVER, second], True, answer="comment on #723 instead")
+    assert out.questions == 1
+    assert out.named == ["#723 Duplicate (closed)", "#702 Overlap", "#703 Overlap"]
+    assert out.comment_on == 723 and out.issues_created == 0
+
+
+@pytest.mark.parametrize("phrase", JOINED_RULE_PHRASES)
+def test_joined_question_check_fails_when_a_sentence_is_removed(phrase, tmp_path):
+    ref = _text(CREATE_REF)
+    section = prompt_rule_section(ref)
+    cut = ref.replace(section, section.replace(phrase, "removed"))
+    assert joined_question_problems(_mutated(tmp_path, "create.md", cut)) == [
+        f"prompt rule section lacks {phrase!r}"
+    ]


Codegraph context
index_state: stale
checked_at: 2026-12-01T00:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff: Dependents not in the touched set: none outside tests. The new module tests/skills/test_issue_create_kinds.py imports helpers from tests/skills/test_issue_protocol.py (DASHES, SECRET_MARKERS, _mutated, _text, headings, REFS, TEMPLATES, added in Task 16) and from tests/skills/test_issue_candidate_overlap.py (overlap, _candidates, _description, _issue); tests/skills/test_issue_create_question_scenarios.py now imports DUP, OVER, REL, BLOCKED, BLOCKS and decide from the new module. The scenarios read refs/create.md and templates/related-issues.md and templates/related-comment.md as text, so a later wording change to the sentences listed in KIND_RULES fails the matching scenario by design. Test run: tests/skills/test_issue_create_kinds.py 41 passed; with the question scenarios and test_issue_protocol.py 364 passed; every existing test of the question scenarios file is unchanged (no removed lines in its diff). ruff format and ruff check clean. No em or en dash in either file.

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
