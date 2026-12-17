"""The text of the items the skill builds (design sections 5.2 and 15). Standard library and sibling ``lib`` modules.

The only files it reads are ``data/vocabulary.json`` and the stub head ``templates/texts.md``, once each, when the
module is imported.

``clean_title`` cleans the story titles of the plan projection once, so that the projection holds the title the item
text will show. ``render`` fills one of the two item templates (``templates/build/item-parent.md`` for a feature item,
``item-subtask.md`` for a person's task item) and returns the whole rendering. Nothing else in the skill builds item
text. ``make_stub`` builds the stub the one worker fills, ``check`` judges the filled stub, ``fill_prompt`` (with
``rules_text``, ``data_block`` and ``failure_notes``) fills the class P prompt, and ``worker_step`` runs the planning
skill's ``worker`` verb as a child process.

UNVERIFIED: the built ``worker`` verb of the planning skill does not accept the arguments of ``worker_step`` (it takes
``--wave`` and works only inside a planning run; design section 15, "What the planning design must expose"). The
argument names below are the request to the planning side, and ``worker_step`` is tested only against a fake driver
that records its argv. Whether the real driver takes them, and prints one line that is ``ok`` or a cause, is not
verified here.

``desired`` (what ``derive`` writes to ``desired.json`` and ``make_stub`` and ``check`` read; the design leaves its
shape open): ``items`` (a list in the order of the stub, each an item of ``render``'s shape: ``key``, ``feature``,
``stories`` with ``ref``, ``title`` and ``url``, and for a task ``person`` and ``parent``, for a feature
``person_counts``, plus ``name``, the item name that line 1 of its rendering holds) and ``total_issues`` (the number
of stories of the plan). ``people`` (``check``): person id to ``{"name": ..., "aliases": [...]}``, in the order of the
planning config's people.

The arguments of ``render`` (the design names them and leaves their shapes open):

* ``item``: ``key`` (``["feature", <feature id>]`` or ``["task", <feature id>, <person id>]``), ``feature`` (the
  feature's name), ``stories`` (each ``ref`` as ``Owner/Repo#N``, ``title`` already cleaned by the plan projection and
  ``url``; a task's stories, or all the stories of a feature item); a task item adds ``person`` and ``parent`` (the
  person's name and the feature item's name), a feature item adds ``person_counts`` (``[name, k]`` pairs in the order of
  the planning config's people). Any other key (a note that a story is closed on GitHub, for example) is ignored.
* ``block``: the worker's block: ``what_why`` (its sentences) and, for a task, ``acceptance`` (its lines without the
  leading ``- ``).
* ``facts``: ``team_slug``, ``iteration_key``, ``iteration_title``, ``item_prefix``, ``status_open``, ``priority`` (1 to
  4), ``tags`` (``common`` list, ``feature`` and ``task`` words), ``department`` (the name), and the due date as
  ``end`` (yyyy-mm-dd), ``due_local_time`` (HH:MM) and ``time_zone``.
* ``template``: the text of the template file.
"""

import datetime
import json
import os
import re
import subprocess
from pathlib import Path

from lib import clickup_api, journal, state
from lib import config as team_file

# The tags the published Iteration 4 push script dropped, in exactly these spellings (a lower-case `[bug]` or an
# upper-case `[DECISION]` is not one of them and stays in the title).
TITLE_TAGS = ("FEATURE", "Feature", "BUG", "Bug", "CHORE", "Other", "decision")
TITLE_LIMIT = 110
TITLE_CUT = 108
_TAG = re.compile(r"^\[(?:" + "|".join(TITLE_TAGS) + r")\]\s*:?\s*")

# The markers each template kind holds, exactly (design section 15, "The parts of a rendering").
_SHARED = ("ITERATION", "FEATURE", "STATUS", "PRIORITY", "TAGS", "DEPARTMENT", "DUE")
_SHARED += ("WHAT_WHY", "ISSUE_COUNT", "ISSUES_WORD", "SYNC_REFERENCE")
MARKERS = {
    "task": frozenset(
        _SHARED + ("PERSON", "PARENT", "ISSUE_LINES", "ACCEPTANCE_LINES")
    ),
    "feature": frozenset(_SHARED + ("ITEM_PREFIX", "PERSON_COUNTS")),
}
_MARKER = re.compile(r"\{\{([^{}\n]*)\}\}")
UNEXPECTED = "unexpected"
MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)
with open(state.SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    _PRIORITY_WORDS = json.load(_fh)["priority_words"]


class TextError(ValueError):
    """``render`` refused its input; ``reason`` is a fixed word (``unexpected`` for a template that does not match)."""

    def __init__(self, reason, message):
        super().__init__(message)
        self.reason = reason


def clean_title(title):
    """The title without a leading tag and its optional colon, cut when it is over 110 characters.

    A title over ``TITLE_LIMIT`` characters is cut at the last space before character ``TITLE_CUT`` (at character
    108 itself when there is no space) and ends in ``...``.
    """
    text = _TAG.sub("", title.strip(), count=1).strip()
    if len(text) <= TITLE_LIMIT:
        return text
    head = text[:TITLE_CUT]
    space = head.rfind(" ")
    if space > 0:
        head = head[:space]
    return head.rstrip() + "..."


def _due_words(facts):
    """``20 December 2026 at 10:00 UTC``: the end date, the local time of day and the zone name as the team file has it."""
    day = datetime.date.fromisoformat(facts["end"])
    return f"{day.day} {MONTHS[day.month - 1]} {day.year} at {facts['due_local_time']} {facts['time_zone']}"


def _story_order(story):
    """Repository name (no owner), then issue number as a number, then owner so that equal names keep one order."""
    owner_repo, _, number = story["ref"].rpartition("#")
    owner, _, repo = owner_repo.partition("/")
    return (repo, int(number), owner)


def _issue_line(story):
    owner_repo, _, number = story["ref"].rpartition("#")
    repo = owner_repo.partition("/")[2]
    return f"- {repo} #{number}: {story['title']} - {story['url']}"


def _values(kind, item, block, facts):
    key = item["key"]
    count = len(item["stories"])
    values = {
        "ITERATION": facts["iteration_title"][:1].lower()
        + facts["iteration_title"][1:],
        "FEATURE": item["feature"],
        "ISSUE_COUNT": str(count),
        "ISSUES_WORD": "issue" if count == 1 else "issues",
        "STATUS": facts["status_open"],
        "PRIORITY": _PRIORITY_WORDS[str(facts["priority"])]["word"],
        "TAGS": ", ".join([*facts["tags"]["common"], facts["tags"][kind]]),
        "DEPARTMENT": facts["department"],
        "DUE": _due_words(facts),
        "WHAT_WHY": block["what_why"],
    }
    team, iteration_key = facts["team_slug"], facts["iteration_key"]
    if kind == "task":
        values["PERSON"] = item["person"]
        values["PARENT"] = item["parent"]
        stories = sorted(item["stories"], key=_story_order)
        values["ISSUE_LINES"] = "\n".join(_issue_line(s) for s in stories)
        values["ACCEPTANCE_LINES"] = "\n".join(
            f"- {line}" for line in block["acceptance"]
        )
        values["SYNC_REFERENCE"] = journal.recovery_line(
            team, iteration_key, "task", key[1], key[2]
        )
    else:
        values["ITEM_PREFIX"] = facts["item_prefix"]
        values["PERSON_COUNTS"] = ", ".join(
            f"{name} {k}" for name, k in item["person_counts"]
        )
        values["SYNC_REFERENCE"] = journal.recovery_line(
            team, iteration_key, "feature", key[1], None
        )
    return values


def render(item, block, facts, template):
    """Fill ``template`` for ``item`` and return ``{"text", "name", "markdown_description"}``.

    ``text`` is the whole rendering; ``name`` is line 1 after ``### ``; ``markdown_description`` is line 5 to the end
    without its final newline (lines 1 to 3 are the head that the preview prints and ClickUp does not get). A template
    whose markers are not exactly the set of the item's kind (one more, one fewer, one misspelt, or a stray brace) is
    refused with a ``TextError`` whose ``reason`` is ``unexpected``; the values are put in by one pass, so a value that
    holds ``{{NAME}}`` text is never filled again.
    """
    kind = item["key"][0]
    if kind not in MARKERS:
        raise TextError(UNEXPECTED, f"an item key of kind {kind!r} has no template")
    found = set(_MARKER.findall(template))
    stray = "{{" in _MARKER.sub("", template) or "}}" in _MARKER.sub("", template)
    if found != MARKERS[kind] or stray:
        extra = sorted(found - MARKERS[kind])
        missing = sorted(MARKERS[kind] - found)
        raise TextError(
            UNEXPECTED,
            f"the {kind} template markers differ from the set the code fills: extra {extra}, missing {missing}, stray braces {stray}",
        )
    values = _values(kind, item, block, facts)
    text = _MARKER.sub(lambda match: values[match.group(1)], template)
    head = text.split("\n", 4)
    if not head[0].startswith("### ") or len(head) < 5:
        raise TextError(
            UNEXPECTED,
            "a rendering starts with a '### ' line and has a description from line 5",
        )
    return {
        "text": text,
        "name": head[0][len("### ") :],
        "markdown_description": head[4].removesuffix("\n"),
    }


# ---------------------------------------------------------------- the stub
MARK_WHAT_WHY = "{{RF_PLACEHOLDER:what_why}}"
MARK_ACCEPTANCE = "{{RF_PLACEHOLDER:acceptance}}"
_FILL_MARKER = re.compile(r"\{\{RF_PLACEHOLDER:[a-z_]+\}\}")
with open(state.SKILL_BASE / "templates" / "texts.md", encoding="utf-8") as _fh:
    _STUB_TEMPLATE = _fh.read()


def make_stub(desired):
    """The stub: the head of ``templates/texts.md``, one block per item of ``desired`` in its order, and its last line.

    A block is ``## <item key as JSON>``, ``<!-- item: <name> -->`` and the two fill markers, each on its own line.
    An item name that would break the comment or the markers (a line break, ``-->`` or a brace pair) is refused.
    """
    lines = _STUB_TEMPLATE.rstrip("\n").split("\n")
    head, tail = lines[:-1], lines[-1]
    body = []
    for item in desired["items"]:
        name = item["name"]
        if "\n" in name or "-->" in name or "{{" in name:
            raise TextError(
                UNEXPECTED, "an item name holds a line break, '-->' or '{{'"
            )
        body += [
            f"## {json.dumps(item['key'])}",
            f"<!-- item: {name} -->",
            MARK_WHAT_WHY,
            MARK_ACCEPTANCE,
        ]
    return "\n".join(head + body + [tail]) + "\n"


def _fragments(filled, stub):
    """The text that stands in each fill marker of ``stub`` in ``filled``, or None when the rest is not byte-equal.

    The pieces of the stub between its markers are looked for one after the other from the left, the last one at the
    end, so each marker may be any text.
    """
    pieces = _FILL_MARKER.split(stub)
    if len(pieces) == 1:
        return [] if filled == stub else None
    if not filled.startswith(pieces[0]):
        return None
    pos, found = len(pieces[0]), []
    for piece in pieces[1:-1]:
        at = filled.find(piece, pos)
        if at < 0:
            return None
        found.append(filled[pos:at])
        pos = at + len(piece)
    last = pieces[-1]
    end = len(filled) - len(last)
    if end < pos or not filled.endswith(last):
        return None
    return [*found, filled[pos:end]]


# ---------------------------------------------------------------- texts --check
STUB_CHANGED, FORM, JARGON, LINKS, COUNTS, NAMES = (
    "stub-changed",
    "form",
    "jargon",
    "links",
    "counts",
    "names",
)
MAX_SENTENCE_WORDS = 35
MAX_TOTAL_WORDS = 90
MAX_ACCEPTANCE_WORDS = 25
_SENTENCE_BREAK = re.compile(r"(?<=[.?!])\s+")
_STRUCTURE_LINE = re.compile(r"(?m)^(?:#|<!--)")
_URL = re.compile(r"https?://|www\.", re.IGNORECASE)
_ISSUE_NUMBER = re.compile(r"#[0-9]")


def _fail(key, rule, detail):
    return {"key": key, "rule": rule, "detail": detail}


def _what_why_problems(text):
    body = text.strip()
    if not body:
        return ["the what and why is empty"]
    problems = []
    if text != body:
        problems.append("the what and why has blanks around it")
    if "\n" in body:
        return [*problems, "the what and why is not on one line"]
    sentences = _SENTENCE_BREAK.split(body)
    if body[-1] not in ".?!":
        problems.append("the last sentence has no end mark")
    if not 2 <= len(sentences) <= 3:
        problems.append(f"the sentence count is {len(sentences)}, not 2 or 3")
    words = [len(s.split()) for s in sentences]
    if max(words) > MAX_SENTENCE_WORDS:
        problems.append(f"a sentence has more than {MAX_SENTENCE_WORDS} words")
    if sum(words) > MAX_TOTAL_WORDS:
        problems.append(f"more than {MAX_TOTAL_WORDS} words in all")
    return problems


def _acceptance_problems(kind, text):
    if kind == "feature":
        return [] if text == "none" else ["a feature's acceptance is the word none"]
    lines = text.split("\n")
    if not 1 <= len(lines) <= 2:
        return [f"{len(lines)} acceptance lines, not 1 or 2"]
    problems = []
    for line in lines:
        body = line[2:]
        if not line.startswith("- ") or not body.strip() or line != line.rstrip():
            problems.append("an acceptance line does not start with '- ' and hold text")
        elif len(body.split()) > MAX_ACCEPTANCE_WORDS:
            problems.append(
                f"an acceptance line has more than {MAX_ACCEPTANCE_WORDS} words"
            )
        elif body.rstrip().endswith("."):
            problems.append("an acceptance line ends with a full stop")
    return problems


def _jargon_matchers(jargon):
    """``(label, compiled pattern)`` for every entry of ``data/jargon.json``."""
    found = []
    for entries in jargon.values():
        if not isinstance(entries, list):
            continue
        for entry in entries:
            if entry["kind"] in ("word", "phrase"):
                parts = r"\s+".join(re.escape(w) for w in entry["text"].split())
                rx = re.compile(
                    rf"(?<![A-Za-z0-9_]){parts}(?![A-Za-z0-9_])", re.IGNORECASE
                )
                found.append((f"{entry['kind']} '{entry['text']}'", rx))
            elif entry["kind"] == "regex":
                found.append((entry["name"], re.compile(entry["pattern"])))
            else:
                found.append((entry["name"], re.compile(re.escape(entry["char"]))))
    return found


def jargon_hits(text, jargon):
    """The labels of the entries of the closed jargon list that ``text`` holds (a label is the entry's name or text)."""
    return [label for label, rx in _jargon_matchers(jargon) if rx.search(text)]


def _terms(person):
    return [
        t.strip() for t in (person["name"], *person.get("aliases", [])) if t.strip()
    ]


def _names_rx(term):
    return re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)", re.IGNORECASE)


def _names_problems(key, text, people):
    """A task block may name its own person; no block names another person or an alias of one; a feature block none."""
    own = people.get(key[2]) if key[0] == "task" else None
    if key[0] == "task" and own is None:
        return ["the task's person is not in the team's people"]
    if own is not None:
        for term in _terms(own):
            text = _names_rx(term).sub(" ", text)
    problems = []
    for pid, person in people.items():
        if own is not None and pid == key[2]:
            continue
        if any(_names_rx(term).search(text) for term in _terms(person)):
            problems.append(f"the text names person {pid}")
    return problems


def _canonical_url(ref):
    owner_repo, _, number = ref.rpartition("#")
    return f"https://github.com/{owner_repo}/issues/{number}"


def _desired_problems(desired, people):
    """Links and counts of ``desired`` itself: what ``render`` will list must match the plan (design section 15)."""
    items = desired["items"]
    out = []
    tasks = [i for i in items if i["key"][0] == "task"]
    for item in tasks:
        refs = [s["ref"] for s in item["stories"]]
        if len(set(refs)) != len(refs):
            out.append(_fail(item["key"], LINKS, "a story is listed more than once"))
        if any(s["url"] != _canonical_url(s["ref"]) for s in item["stories"]):
            out.append(
                _fail(item["key"], LINKS, "a story has no GitHub issue link of its own")
            )
    order = list(people)
    for item in items:
        if item["key"][0] != "feature":
            continue
        mine = [t for t in tasks if t["key"][1] == item["key"][1]]
        if sorted(s["ref"] for s in item["stories"]) != sorted(
            s["ref"] for t in mine for s in t["stories"]
        ):
            out.append(
                _fail(
                    item["key"],
                    COUNTS,
                    "the feature's issues are not its tasks' issues",
                )
            )
        mine.sort(
            key=lambda t: (
                order.index(t["key"][2]) if t["key"][2] in order else len(order)
            )
        )
        if item["person_counts"] != [[t["person"], len(t["stories"])] for t in mine]:
            out.append(
                _fail(
                    item["key"], COUNTS, "the feature's person counts are not its tasks"
                )
            )
    for item in tasks:
        if not any(i["key"] == ["feature", item["key"][1]] for i in items):
            out.append(_fail(item["key"], COUNTS, "the task has no feature item"))
    total = sum(len(t["stories"]) for t in tasks)
    if desired.get("total_issues") != total:
        out.append(
            _fail(None, COUNTS, "the tasks' issues do not add up to the plan's total")
        )
    return out


def check(filled, stub, desired, people, jargon):
    """Judge the filled stub; return the failures, an empty list for a pass.

    Each failure is ``{"key": <item key or None>, "rule": <one of the six rule words>, "detail": <text>}``. A detail
    names the rule that failed and never repeats the worker's text. The six rules are the table of design section 15:
    ``stub-changed`` (the text outside the fill markers is not byte-equal to the stub, so nothing else is judged),
    ``form``, ``jargon``, ``links``, ``counts`` and ``names``. The install, foreign-change and job-ran checks belong to
    the verb. ``links`` and ``counts`` also judge ``desired``: after ``render`` each story of a task is listed once with
    its own link, and a feature's counts are the sums of its tasks.
    """
    items = desired["items"]
    headers = re.findall(r"(?m)^## (.*)$", stub)
    if [json.loads(h) for h in headers] != [i["key"] for i in items]:
        return [_fail(None, COUNTS, "the stub's blocks are not the items of desired")]
    frags = _fragments(filled, stub)
    if frags is None or len(frags) != 2 * len(items):
        return [
            _fail(
                None,
                STUB_CHANGED,
                "the text outside the fill markers is not the stub's",
            )
        ]
    failures = _desired_problems(desired, people)
    for item, (what_why, acceptance) in zip(items, zip(frags[::2], frags[1::2])):
        key = item["key"]
        block = what_why + "\n" + acceptance
        if _FILL_MARKER.search(block):
            failures.append(_fail(key, FORM, "a fill marker is left"))
            continue
        if _STRUCTURE_LINE.search(block):
            failures.append(_fail(key, FORM, "a line starts like the stub's own lines"))
        for problem in _what_why_problems(what_why) + _acceptance_problems(
            key[0], acceptance
        ):
            failures.append(_fail(key, FORM, problem))
        for label in jargon_hits(block, jargon):
            failures.append(_fail(key, JARGON, f"the text holds {label}"))
        if _URL.search(block) or _ISSUE_NUMBER.search(block):
            failures.append(
                _fail(key, LINKS, "the text holds a web address or an issue number")
            )
        for problem in _names_problems(key, block, people):
            failures.append(_fail(key, NAMES, problem))
    return failures


# ---------------------------------------------------------------- the prompt
PROMPT_MARKERS = frozenset(
    {"STUB", "INPUTS", "ITEM_COUNT", "RULES", "TITLES", "REPLACEMENT"}
)
_PROMPT_MARKER = re.compile(r"@@([A-Z_]+)@@")
DATA_BEGIN = "<<<DATA-BEGIN issue titles>>>"
DATA_END = "<<<DATA-END issue titles>>>"


def fill_prompt(template, values):
    """Fill the class P prompt: every ``@@NAME@@`` is put in by one pass, and nothing is left unfilled.

    Refused with a ``TextError`` (reason ``unexpected``) when the template's markers are not exactly ``PROMPT_MARKERS``,
    when it holds another ``@@``, or when ``values`` does not hold exactly one value for each marker. A value that
    holds ``@@`` text is put in as it is and never filled again.
    """
    found = set(_PROMPT_MARKER.findall(template))
    if (
        found != PROMPT_MARKERS
        or "@@" in _PROMPT_MARKER.sub("", template)
        or set(values) != PROMPT_MARKERS
    ):
        raise TextError(
            UNEXPECTED,
            "the prompt markers or their values are not the set the code fills",
        )
    return _PROMPT_MARKER.sub(lambda m: values[m.group(1)], template)


def rules_text(jargon):
    """The rules of the jargon check, one line each, from ``data/jargon.json`` (a character is named, never printed)."""
    lines = []
    for entries in jargon.values():
        if not isinstance(entries, list):
            continue
        for entry in entries:
            if entry["kind"] in ("word", "phrase"):
                lines.append(f'- the {entry["kind"]} "{entry["text"]}"')
            elif entry["kind"] == "regex":
                lines.append(f"- a {entry['name']} (this pattern: {entry['pattern']})")
            else:
                lines.append(f"- the {entry['name']} character")
    return "\n".join(lines)


def _data_line(text):
    one_line = " ".join(text.split())
    return re.sub(r"<{3,}|>{3,}", lambda m: " ".join(m.group()), one_line)


def data_block(desired):
    """Every issue title, grouped by item, inside one delimited data block (a title cannot close the block)."""
    lines = [DATA_BEGIN]
    for item in desired["items"]:
        lines.append(_data_line(item["name"]))
        for story in item["stories"]:
            owner_repo, _, number = story["ref"].rpartition("#")
            repo = owner_repo.partition("/")[2]
            lines.append(_data_line(f"- {repo} #{number}: {story['title']}"))
    return "\n".join([*lines, DATA_END])


def failure_notes(failures):
    """The prompt text of a replacement job: each failing block with its failing rule, from ``check``'s failures."""
    if not failures:
        return "This is the first job. No earlier block failed."
    lines = ["The earlier job failed these blocks. Fix each one."]
    lines += [f"- {json.dumps(f['key'])}: {f['rule']}: {f['detail']}" for f in failures]
    return "\n".join(lines)


# ---------------------------------------------------------------- the planning skill's worker verb
# The request to the planning side (design section 15): the names of the arguments, kept here and nowhere else.
RUNNER_PREFIX = ("uv", "run", "--no-project", "python")
WORKER_VERB = "worker"
ARG_STEP, ARG_ID, ARG_PROMPT, ARG_STUB = "--step", "--id", "--prompt", "--stub"
ARG_INPUT, ARG_ROOT = "--input", "--root"
ARG_CALLER_RUN, ARG_CALLER_BASE, ARG_CALLER_CONFIG = (
    "--caller-run",
    "--caller-base",
    "--caller-config",
)
ARG_END_CHECK, ARG_CLEANUP = "--end-check", "--cleanup"
MODES = ("prepare", "end", "cleanup")
WORKER_TIMEOUT_SECONDS = 120
CAUSE_DRIVER_MISSING = "driver-missing"
CAUSE_DRIVER_FAILED = "driver-failed"
CAUSE_DRIVER_TIMEOUT = "driver-timeout"
CAUSE_BAD_ANSWER = "bad-answer"
_STEP = re.compile(r"S[0-9]")
_CAUSE = re.compile(r"[a-z][a-z0-9-]{0,63}")


def find_driver(config, home=None, project_root=None):
    """The planning driver that ``config["planning_scripts"]`` names, or None when it is not installed.

    Looked for under ``<home>/.claude/skills/`` first and ``<project_root>/.claude/skills/`` second, never under a
    source tree. ``home`` defaults to the user's home folder and ``project_root`` to the folder the session runs in.
    """
    relative = config["planning_scripts"]
    if not team_file.RE_SCRIPTS.fullmatch(relative):
        raise ValueError("planning_scripts is not the shape the team file allows")
    roots = (
        Path(home) if home is not None else Path.home(),
        Path(project_root) if project_root is not None else Path(os.getcwd()),
    )
    for root in roots:
        candidate = root / ".claude" / "skills" / relative
        if candidate.is_file():
            return candidate
    return None


WORKER_FORM_FLAGS = (
    ARG_STEP,
    ARG_CALLER_RUN,
    ARG_CALLER_BASE,
    ARG_CALLER_CONFIG,
    ARG_CLEANUP,
)


def driver_speaks_worker_form(driver):
    """True when the driver's code holds every flag of the request this module makes (``WORKER_FORM_FLAGS``) as a
    quoted string, the way an argument parser declares it; a flag that only a comment or a bare word mentions does not
    count.

    A driver whose ``worker`` verb takes other flags (the planning skill's takes ``--run`` and ``--wave`` and runs in a
    planning run folder) would refuse every request with a usage error, so setup stops before a run starts. This is a
    reading of the file, not a run of the driver: it cannot prove the flags are parsed, only that they are declared."""
    try:
        lines = Path(driver).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return False
    code = "\n".join(ln for ln in lines if not ln.lstrip().startswith("#"))
    return all(
        re.search(r"[\"']" + re.escape(flag) + r"[\"']", code)
        for flag in WORKER_FORM_FLAGS
    )


def _absolute(value, what):
    text = os.fspath(value)
    if not os.path.isabs(text) or "\n" in text or "\x00" in text:
        raise ValueError(f"{what} must be an absolute path on one line")
    return text


def _worker_args(mode, step, run_dir, worker_id, files):
    if mode not in MODES:
        raise ValueError(f"mode is one of {MODES}")
    run = _absolute(run_dir, "run_dir")
    if mode == "cleanup":
        return [ARG_CLEANUP, ARG_CALLER_RUN, run]
    if not _STEP.fullmatch(step):
        raise ValueError("step is S followed by one digit")
    if mode == "end":
        return [ARG_STEP, step, ARG_END_CHECK, ARG_CALLER_RUN, run]
    if not team_file.RE_WORKER.fullmatch(worker_id):
        raise ValueError("worker_id is not a plain worker name")
    inputs = [_absolute(p, "an input file") for p in files["inputs"]]
    if not inputs:
        raise ValueError("a worker has at least one input file")
    args = [
        ARG_STEP,
        step,
        ARG_ID,
        worker_id,
        ARG_PROMPT,
        _absolute(files["prompt"], "the prompt file"),
        ARG_STUB,
        _absolute(files["stub"], "the stub file"),
    ]
    for path in inputs:
        args += [ARG_INPUT, path]
    return args + [
        ARG_ROOT,
        _absolute(files["root"], "the root folder"),
        ARG_CALLER_RUN,
        run,
        ARG_CALLER_BASE,
        _absolute(files.get("base", state.SKILL_BASE), "the skill base"),
        ARG_CALLER_CONFIG,
        _absolute(
            files.get("config_copy", os.path.join(run, "config.lock.json")),
            "the team file copy",
        ),
    ]


def _answer(done):
    lines = [x.strip() for x in (done.stdout or "").splitlines() if x.strip()]
    if not lines:
        return {"ok": False, "cause": CAUSE_DRIVER_FAILED}
    if len(lines) != 1:
        return {"ok": False, "cause": CAUSE_BAD_ANSWER}
    line = lines[0]
    if line == "ok":
        good = done.returncode == 0
        return {"ok": good, "cause": "" if good else CAUSE_BAD_ANSWER}
    if _CAUSE.fullmatch(line):
        return {"ok": False, "cause": line}
    return {"ok": False, "cause": CAUSE_BAD_ANSWER}


def worker_step(
    mode,
    step,
    run_dir,
    worker_id,
    files,
    config,
    runner=subprocess.run,
    home=None,
    project_root=None,
):
    """Run the planning skill's ``worker`` verb once; return ``{"ok": bool, "cause": str}``.

    ``mode`` is ``prepare`` (start the guard for one worker: ``files`` holds ``prompt``, ``stub``, ``inputs`` (a list),
    ``root`` and, optionally, ``base`` (the skill base, default this skill's own) and ``config_copy`` (default
    ``<run_dir>/config.lock.json``)), ``end`` (the step's end check) or ``cleanup`` (remove what a crashed run left).
    The command is ``uv run --no-project python <driver> worker ...`` with an argv of constants and checked values, run
    by ``runner`` with no shell and with the environment ``clickup_api.env_without_token()`` returns; an argument that
    holds the token is refused. The driver prints one line, ``ok`` or a cause; anything else is ``bad-answer``. A driver
    that is not installed is ``driver-missing``, one that cannot run is ``driver-failed`` or ``driver-timeout``. This
    function starts no worker: the session does.
    """
    tail = _worker_args(mode, step, run_dir, worker_id, files)
    driver = find_driver(config, home, project_root)
    if driver is None:
        return {"ok": False, "cause": CAUSE_DRIVER_MISSING}
    argv = [*RUNNER_PREFIX, str(driver), WORKER_VERB, *tail]
    if clickup_api.holds_token("\n".join(argv)):
        raise ValueError("an argument of the worker verb holds the token")
    try:
        done = runner(
            argv,
            capture_output=True,
            text=True,
            shell=False,
            check=False,
            timeout=WORKER_TIMEOUT_SECONDS,
            env=clickup_api.env_without_token(),
        )
    except subprocess.TimeoutExpired:
        return {"ok": False, "cause": CAUSE_DRIVER_TIMEOUT}
    except OSError:
        return {"ok": False, "cause": CAUSE_DRIVER_FAILED}
    return _answer(done)
