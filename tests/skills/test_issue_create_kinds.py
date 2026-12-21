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
import importlib.util
import json
import re
from dataclasses import dataclass, field, replace
from pathlib import Path

import pytest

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
SECTIONS = ["Rulings", "Recommendation", "Dependencies"]

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
# Sanitized bodies of issues 702 and 723 (the pair issue 963 says must be caught) and
# of eight other real templated issues of the repository as distractors.
FIX = ROOT / "tests/skills/fixtures/issue_create"
DISTRACTORS = (438, 721, 722, 771, 834, 848, 881, 899)


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _issue(number: int) -> dict:
    return json.loads((FIX / f"issue-{number}.json").read_text(encoding="utf-8"))


def _description() -> str:
    return (FIX / "new-from-723.md").read_text(encoding="utf-8")


NEEDS_BOTH_QUOTES = ("Duplicate", "Overlap", "Blocked by", "Blocks")
DUPLICATE_CHOICES = ["comment on #<M> instead", "stop"]
OVERLAP_CHOICES = [
    "follow the recommendation",
    "post with the overlap stated",
    "comment on #<M> instead",
]
CONTRADICTION_CHOICES = ["keep my wording", "keep the draft", "edit"]
DEPENDENCY_CHOICES = ["record the dependency", "name it in the body only"]
POST_ANYWAY = "post anyway"


@dataclass(frozen=True)
class Ruling:
    """One judged candidate: a row of related-issues.md."""

    issue: int
    kind: str
    why: str = "same job"
    new_quote: str = ""
    old_quote: str = ""
    closed: bool = False
    issue_id: int = 0


@dataclass
class Outcome:
    """What create does for a set of rulings, as the rule text of refs/create.md says."""

    questions: int = 0
    named: list = field(default_factory=list)
    quotes: list = field(
        default_factory=list
    )  # new-description quote of each ruling named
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


def build_related(rulings, recommendation=None, dependencies=(), template=None) -> str:
    """The real template with the given rows and lines.

    An empty list keeps the template's `None` line (rulings: a `None` row).
    Raises when the placeholder row, a heading or a `None` line is missing.
    """
    text = _text(RELATED_TEMPLATE) if template is None else template
    if headings(COMMENT.sub("", text)) != SECTIONS:
        raise ValueError("related-issues headings are not the three the rule reads")
    if len(PLACEHOLDER_ROW.findall(text)) != 1:
        raise ValueError("the rulings table has no single placeholder row")
    rows = [row_line(r) for r in rulings] or [
        '| - | None | no flagged issue | "n/a" | "n/a" |'
    ]
    text = PLACEHOLDER_ROW.sub(lambda _m: "\n".join(rows), text)
    fill = {
        "Recommendation": [recommendation] if recommendation else [],
        "Dependencies": list(dependencies),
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


def _quote_cell(cell: str) -> str:
    """The quote of a table cell; the merged file writes a dash for a quote it dropped."""
    return "" if cell == "-" else cell.strip('"')


def read_related(text: str):
    """The rulings, the recommendation and the dependency lines."""
    visible = COMMENT.sub("", text)
    if headings(visible) != SECTIONS:
        raise ValueError("related-issues headings are not the three the rule reads")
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
                    new_quote=_quote_cell(cells[3]),
                    old_quote=_quote_cell(cells[4]),
                    closed="(closed)" in cells[2],
                )
            )
        elif current and current != "Rulings" and line.strip() not in ("", "None"):
            sections[current].append(line.strip())
    return rulings, sections["Recommendation"], sections["Dependencies"]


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
    confirm=(),
    merged=False,
) -> Outcome:
    """Apply the Wave 4 question rule and the Wave 5 steps of refs/create.md.

    `answer` is the person's choice (a string from the offered choices, with the
    issue number filled in for a comment). With a person present and no answer the
    outcome is the pending question and nothing else. `confirm` holds the issue
    numbers of the Blocked by and Blocks pairs the person chose to record; nobody
    can confirm when no person is there, so an unattended run records none.

    `merged` marks rulings read from the joined related-issues.md: the judge reply
    was already settled by the evidence rule and the check script, and the join keeps
    no quote of an existing issue (issue 1080), so `settle` is not applied again and
    the body lines are written from the quote of the new description alone.
    """
    out = Outcome()
    settled = list(rulings) if merged else [settle(r) for r in rulings]
    dups = [r for r in settled if r.kind == "Duplicate"]
    overs = [r for r in settled if r.kind == "Overlap"]
    deps = [r for r in settled if r.kind in ("Blocked by", "Blocks")]
    confirmed = set(confirm) if person_available else set()
    if person_available and (dups or overs or deps or contradiction):
        out.questions = 1
        out.named = (
            [
                f"#{r.issue} {r.kind}" + (" (closed)" if r.closed else "")
                for r in dups + overs
            ]
            + (["contradiction"] if contradiction else [])
            + [f"#{r.issue} {r.kind}" for r in deps]
        )
        # The Wave 4 question rule names each ruling by the quote of the new description,
        # never a word of the existing issue.
        out.quotes = [r.new_quote for r in dups + overs + deps]
        if dups:
            out.choices = list(DUPLICATE_CHOICES)
        elif overs:
            out.choices = list(OVERLAP_CHOICES)
            out.shown = recommendation
        elif contradiction:
            out.choices = list(CONTRADICTION_CHOICES)
        else:
            out.choices = list(DEPENDENCY_CHOICES)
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
        if number:
            target = int(number.group(1))
        elif len(overs) == 1:
            target = overs[0].issue
        # more than one Overlap and no number named: post with every overlap stated
    if target is not None:
        out.comment_on, out.stop_code = target, "E-COMMENT-INSTEAD"
        return out
    out.issues_created = 1
    for r in settled:
        if r.kind == "Overlap":
            out.body_lines.append(f"Overlaps #{r.issue}: {r.new_quote}")
        elif r.kind in ("Blocked by", "Blocks"):
            out.body_lines.append(f"{r.kind} #{r.issue}: {r.new_quote}")
            if r.kind == "Blocked by":
                path = f"repos/<R>/issues/{new_number}/dependencies/blocked_by"
                payload, word = r.issue_id, "blocked-by"
            else:
                path = f"repos/<R>/issues/{r.issue}/dependencies/blocked_by"
                payload, word = new_id, "blocks"
            if r.issue not in confirmed:
                out.printed.append(
                    f"not set: dependency {word} #{r.issue}: not confirmed"
                )
                continue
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


def source_line(description: str) -> str:
    """The source line holds a digest only: no slug and no word of the description."""
    digest = hashlib.sha256(description.encode("utf-8")).hexdigest()[:16]
    return f"Source: /sc:issue --create {digest}"


def build_comment(description: str, kind: str = "overlaps with") -> str:
    text = _text(COMMENT_TEMPLATE)
    text = text.replace("<duplicates | overlaps with>", kind)
    return text.replace("Source: /sc:issue --create <16 hex>", source_line(description))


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
        "With only Overlap rulings the question first states the recommendation (the merged file keeps no reason)",
        'the choices are "follow the recommendation", "post with the overlap stated" and "comment on #<M> instead"',
        "an Overlap follows its recommendation",
        "when more than one does, the issue is posted with every overlap stated",
    ],
    "Related": [
        "a Related, Duplicate or None ruling adds nothing to the body",
        "it is never put in the issue body, the related comment or the printed output",
        "Related and every New material item ask nothing",
    ],
    "Confirmation": [
        "A Blocked by or Blocks ruling joins the same single question",
        "no dependency is recorded without that answer: with no person to ask, every Blocked by and Blocks pair is named in the body only",
        "`not set: dependency <blocked-by or blocks> #<M>: not confirmed`",
    ],
    "Blocked by": [
        "For a Blocked by pair write",
        '{"issue_id": <id of #M from .dev/issues/<N>/shortlist.json>}',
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
        "the first 16 hex characters of the sha256 of the text of `<D>/description.md` and nothing else: no slug and no word of the description",
        "scripts/comment_scan.py",
        "STOP `E-COMMENT-SECRET`",
        COMMENT_MARKER,
        "taking its details from the drafted `<D>/issue-body.md` and never from the raw `<D>/description.md`",
        "apply the Secrets rule of Wave 4 to it",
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
OVER = Ruling(702, "Overlap", "part of the work", "no protection", "no protection")
REL = Ruling(438, "Related", "same area", "branch rules", "")
BLOCKED = Ruling(771, "Blocked by", "needs it first", "after", "before", issue_id=7710)
BLOCKS = Ruling(881, "Blocks", "depends on this", "first", "later", issue_id=8810)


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
    two = [OVER, replace(OVER, issue=703)]
    both = decide(two, False, recommendation="comment on #<M> instead")
    if (both.comment_on, both.issues_created, len(both.body_lines)) != (None, 1, 2):
        problems.append(
            "with no person and two Overlaps a comment recommendation posts "
            "with every overlap stated"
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
        problems.append("a Related ruling asks nothing and writes nothing")
    if out.body_lines != []:
        problems.append(
            "a Related ruling adds nothing to the body: a loose relation is never posted"
        )
    return problems


def _blocked_by_problems() -> list[str]:
    out = decide([BLOCKED], True, answer=DEPENDENCY_CHOICES[0], confirm={771})
    expected = [("POST", "repos/<R>/issues/900/dependencies/blocked_by", 7710)]
    problems = []
    if (out.questions, out.issues_created) != (1, 1) or out.writes != expected:
        problems.append(
            "a confirmed Blocked by writes on the new issue with the existing issue's id"
        )
    if not out.body_lines or not out.body_lines[0].startswith("Blocked by #771"):
        problems.append("Blocked by names the prerequisite in the body")
    return problems


def _blocks_problems() -> list[str]:
    out = decide([BLOCKS], True, answer=DEPENDENCY_CHOICES[0], confirm={881})
    expected = [("POST", "repos/<R>/issues/881/dependencies/blocked_by", 9001)]
    problems = []
    if (out.questions, out.issues_created) != (1, 1) or out.writes != expected:
        problems.append(
            "a confirmed Blocks writes on the existing issue with the new issue's id"
        )
    if "now blocks claiming #881" not in out.printed:
        problems.append("a Blocks write prints the now-blocks-claiming line")
    if not out.body_lines or not out.body_lines[0].startswith("Blocks #881"):
        problems.append("Blocks names the dependent in the body")
    return problems


def _confirmation_problems() -> list[str]:
    """No dependency is written on a judge's ruling alone: the person must choose it."""
    both = [BLOCKED, BLOCKS]
    pending = decide(both, True)
    problems = []
    if (pending.questions, pending.issues_created, pending.writes) != (1, 0, []):
        problems.append(
            "a Blocked by or Blocks ruling asks once and writes nothing yet"
        )
    if pending.choices != DEPENDENCY_CHOICES or pending.named != [
        "#771 Blocked by",
        "#881 Blocks",
    ]:
        problems.append(
            "the question names each pair and offers the two dependency choices"
        )
    declined = decide(both, True, answer=DEPENDENCY_CHOICES[1])
    if (declined.issues_created, declined.writes, len(declined.body_lines)) != (
        1,
        [],
        2,
    ):
        problems.append(
            "declining records nothing, posts, and names both pairs in the body"
        )
    if declined.printed != [
        "not set: dependency blocked-by #771: not confirmed",
        "not set: dependency blocks #881: not confirmed",
    ]:
        problems.append(
            "a pair that was not confirmed reports not set: ... not confirmed"
        )
    one = decide(both, True, answer=DEPENDENCY_CHOICES[0], confirm={771})
    if [w[1] for w in one.writes] != ["repos/<R>/issues/900/dependencies/blocked_by"]:
        problems.append("only the pair the person chose is written")
    alone = decide(both, False, confirm={771, 881})
    if (alone.questions, alone.issues_created, alone.writes) != (0, 1, []):
        problems.append(
            "with no person to ask nothing is recorded, and the issue posts"
        )
    return problems


def _refusal_problems() -> list[str]:
    out = decide(
        [BLOCKED, BLOCKS],
        True,
        answer=DEPENDENCY_CHOICES[0],
        confirm={771, 881},
        dependency_refused=True,
    )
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
    text = build_comment("the description")
    source = source_line("the description")
    if not text.rstrip().endswith(COMMENT_MARKER) or source not in text:
        problems.append("the comment ends with the marker and carries the source line")
    secret = "password hunter2 fails"
    leaked = [w for w in ("hunter2", "fails") if w in build_comment(secret)]
    if leaked or "<slug>" in text or "<8 hex>" in text:
        problems.append("the source line carries no word of the description")
    if comment_action([{"id": 5, "body": text}], source) != ("PATCH", 5):
        problems.append("a re-run edits the earlier comment")
    if comment_action([], source) != ("POST", None):
        problems.append("a first run posts the comment")
    other = build_comment("another description")
    if comment_action([{"id": 5, "body": other}], source) != ("POST", None):
        problems.append("a comment of another description is not edited")
    return problems


SCENARIOS = {
    "Duplicate": _duplicate_problems,
    "Overlap": _overlap_problems,
    "Related": _related_problems,
    "Blocked by": _blocked_by_problems,
    "Blocks": _blocks_problems,
    "Confirmation": _confirmation_problems,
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


def test_the_pair_flows_through_the_scripts_and_is_ruled_an_overlap_with_real_quotes(
    tmp_path,
):
    """The scripts of Waves 1, 1a and 1b on the real pair: every issue reaches an index
    part, a screen reply that flags 702 passes, 702 lands in a judge group with its
    whole body, a judgement quoting both real texts passes, and the joined file rules
    it. The screen and the judgement themselves are model steps this test stands in
    for; it does not prove that a model flags or rules the pair."""
    fetch, shortlist = _load("fetch_candidates"), _load("build_shortlist")
    check, merge = _load("validate_related_issues"), _load("merge_related_issues")
    records = [_issue(n) for n in (702, *DISTRACTORS)]
    (tmp_path / "candidates.json").write_text(json.dumps(records), encoding="utf-8")
    assert fetch.write_parts(records, tmp_path) == 1
    part = (tmp_path / "index-1.txt").read_text(encoding="utf-8")
    assert shortlist.part_numbers(part) == {702, *DISTRACTORS}
    (tmp_path / "screen-1.md").write_text("#702\n", encoding="utf-8")
    problems, counts = shortlist.build(tmp_path)
    assert problems == [] and counts == {"parts": 1, "flagged": 1, "groups": 1}
    group = json.loads((tmp_path / "group-1.json").read_text(encoding="utf-8"))
    assert [r["number"] for r in group] == [702]
    assert OLD_QUOTE in " ".join(
        (tmp_path / "group-1.md").read_text(encoding="utf-8").split()
    )
    assert NEW_QUOTE in _description()
    ruling = Ruling(
        702,
        "Overlap",
        "the same branch protection work",
        NEW_QUOTE,
        OLD_QUOTE,
        closed=_issue(702)["state"] != "OPEN",
        issue_id=_issue(702)["id"],
    )
    reply = build_related([ruling], recommendation="post with the overlap stated")
    sources = {r["number"]: f"{r['title']}\n{r['body']}" for r in group}
    assert check.problems_of(reply, set(sources), _description(), sources) == []
    found, joined = merge.merge([702], [reply])
    assert found == []
    read, recommendation, dependencies = read_related(joined)
    assert [(r.issue, r.kind) for r in read] == [(702, "Overlap")]
    assert recommendation == ["post with the overlap stated"] and dependencies == []
    # Issue 1080: the joined file keeps the quote of the new description and none of
    # the existing issue (a worker that holds a shell reads it).
    assert OLD_QUOTE not in joined and NEW_QUOTE in joined
    assert (read[0].new_quote, read[0].old_quote) == (NEW_QUOTE, "")
    out = decide(read, False, recommendation=recommendation[0], merged=True)
    assert out.issues_created == 1 and out.body_lines[0].startswith("Overlaps #702")
    assert NEW_QUOTE in out.body_lines[0] and OLD_QUOTE not in out.body_lines[0]


@pytest.mark.parametrize("kind", sorted(NEEDS_BOTH_QUOTES))
def test_a_merged_ruling_keeps_its_kind_through_the_question_rule(kind):
    """The joined file holds one quote, so the judge-level evidence rule (`settle`) is
    not applied to it again: each merged kind still reaches the person or the body."""
    merge = _load("merge_related_issues")
    ruling = Ruling(702, kind, "x", NEW_QUOTE, OLD_QUOTE, issue_id=7020)
    found, joined = merge.merge([702], [build_related([ruling])])
    assert found == [] and OLD_QUOTE not in joined
    read, _recommendation, _dependencies = read_related(joined)
    assert [(r.issue, r.kind) for r in read] == [(702, kind)]
    asked = decide(read, True, merged=True)
    assert asked.questions == 1 and asked.named == [f"#702 {kind}"]
    assert asked.quotes == [NEW_QUOTE] and OLD_QUOTE not in " ".join(
        asked.quotes + asked.named
    )
    unattended = decide(read, False, merged=True)
    if kind == "Duplicate":
        assert (unattended.issues_created, unattended.stop_code) == (0, "E-DUPLICATE")
    else:
        assert unattended.issues_created == 1
        assert NEW_QUOTE in unattended.body_lines[0]
        assert OLD_QUOTE not in "\n".join(unattended.body_lines + unattended.printed)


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
    read, recommendation, dependencies = read_related(text)
    assert [(r.issue, r.kind) for r in read] == [(0, "None")]
    assert (recommendation, dependencies) == ([], [])
    assert decide(read, True).questions == 0


def test_built_lines_land_under_their_own_heading():
    text = build_related(
        [OVER, BLOCKED],
        recommendation="comment on #702 instead",
        dependencies=["Blocked by #771: needs it first"],
    )
    read, recommendation, dependencies = read_related(text)
    assert [r.issue for r in read] == [702, 771]
    assert recommendation == ["comment on #702 instead"]
    assert dependencies == ["Blocked by #771: needs it first"]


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
        ),
        "related comment": build_comment(_description()),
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
